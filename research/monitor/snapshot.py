"""Publish a compact, read-only view of committed research and paper evidence.

No prices are downloaded, no strategies evaluated, and no account state is changed.
Run under research/automation/branch.lock before each research/paper evidence push.
"""
import argparse
import csv
import gzip
import hashlib
import importlib.util
import json
import os
import subprocess
import zlib
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def compress_configs(raw):
    """Deterministic gzip; a larger deflate table preserves exact JSON bytes."""
    compressor = zlib.compressobj(9, zlib.DEFLATED, 31, 9, zlib.Z_DEFAULT_STRATEGY)
    return compressor.compress(raw) + compressor.flush()


def load(path):
    return json.loads(path.read_bytes())


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def is_observation(spec):
    return (spec.get("family") == "paper-live-portfolio-observation"
            or spec.get("name", "").startswith("forward_snapshot_")
            or "observation_terminal_action" in spec.get("parameters", {}))


def registry_module(root):
    spec = importlib.util.spec_from_file_location("monitor_registry", root / "research/automation/registry.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def indicator(spec, records, depth=0):
    """Labels are derived from exact registered parameters, never from rankings."""
    if depth > 3:
        return "组合"
    if spec.get("kind") == "combination":
        return " · ".join(indicator(records.get(c["fingerprint"], {}).get("spec", {}), records, depth + 1)
                          for c in spec.get("components", []))
    p, family = spec.get("parameters", {}), spec.get("family", "")
    asset = "/".join(s.split("/")[0] for s in spec.get("universe", []))
    percent = lambda value: f"{float(value) * 100:g}%"
    if "channel" in family or "close-range" in family:
        text = f"收盘通道 {p.get('channel_entry_lookback_days', p.get('entry_lookback_days', '?'))}/{p.get('channel_exit_lookback_days', p.get('exit_lookback_days', '?'))}"
        if "cmf_lookback_days" in p:
            text += f" + CMF{p['cmf_lookback_days']}>{p.get('cmf_entry_threshold', '?')}"
        if "volume_lookback_days" in p and "minimum_volume_ratio" in p:
            text += f" + 成交额/均额{p['volume_lookback_days']}≥{float(p['minimum_volume_ratio']):g}×"
        if "EMA_span_days" in p:
            if "EMA_entry_band_fraction" in p and "EMA_exit_band_fraction" in p:
                text += f" + EMA{p['EMA_span_days']} +{percent(p['EMA_entry_band_fraction'])}/−{percent(p['EMA_exit_band_fraction'])}"
            else:
                text += f" + EMA{p['EMA_span_days']} ±{percent(p['EMA_symmetric_band'])}"
    elif "sma" in family or "ema" in family:
        kind = "OBV SMA" if "obv" in family else "EMA" if "ema" in family else "SMA"
        text = f"{kind}{p.get('lookback_days', p.get('span_days', p.get('lookback', '?')))}"
        if "entry_band_fraction" in p:
            text += f" +{percent(p['entry_band_fraction'])}/−{percent(p.get('exit_band_fraction', 0))}"
        elif "symmetric_band_fraction" in p:
            text += f" ±{percent(p['symmetric_band_fraction'])}"
        if "confirmation_days" in p:
            text += f" 连续{p['confirmation_days']}日"
        if "annual_volatility_ceiling" in p:
            text += f" 波动率≤{percent(p['annual_volatility_ceiling'])}"
    elif "compression-breakout" in family:
        text = (f"波动压缩突破 E{p.get('entry_breakout_lookback_days', '?')}日/"
                f"X{p.get('exit_close_channel_lookback_days', '?')}日/Q{p.get('compression_percentile', '?')}%")
    elif "failed-breakdown-reclaim" in family:
        text = (f"前{p.get('breakdown_lookback_days', '?')}日低点跌破收复"
                f" K{p.get('reclaim_window_days', '?')}日/H{p.get('fixed_holding_days', '?')}日")
    elif family in ("buy-hold", "buy-hold-daily-comparator", "daily-buy-hold-reference",
                    "spot-4h-hold-reference", "spot-hold-comparator", "spot-hold-equal-capital-comparator",
                    "spot-intraday-hold-reference", "spot-ratio-mean-reversion-hold-reference",
                    "spot-rotation-hold-reference"):
        text = "买入持有基准"
    else:
        text = family or "组件规则见源配置"
    return f"{asset} {text}".strip()


def read_journal(folder, plan_hash):
    report_raw, state_raw = (folder / "report.json").read_bytes(), (folder / "state_after.json").read_bytes()
    complete, report, state = load(folder / "complete.json"), json.loads(report_raw), json.loads(state_raw)
    if (complete.get("report_sha256") != sha(report_raw)
            or complete.get("state_after_sha256") != sha(state_raw)
            or report.get("state_after_sha256") != sha(state_raw)
            or report.get("plan_sha256") != plan_hash
            or state.get("plan_sha256") != plan_hash
            or report.get("mode") != "live_public_quotes"
            or report.get("real_orders") != 0
            or report.get("observation_id") != state.get("last_observation_id")):
        raise ValueError(f"Inconsistent paper journal: {folder.name}")
    return report, state, sha(state_raw)


def paper_scene(scene):
    return {"nav": scene["NAV_usdt"], "pnl": scene["net_PnL_usdt"],
            "return_pct": scene["net_return_pct"], "drawdown_pct": scene["observed_sample_max_drawdown_pct"],
            "cost": scene["cost_usdt"], "cost_parts": scene["cost_parts"],
            "executions": scene["executions"], "round_trips": scene["round_trips"],
            "positions": {asset: {k: sleeve[k] for k in ("units", "cash_usdt", "desired_long", "last_signal_open_ms")}
                          for asset, sleeve in scene["sleeves"].items()}}


def paper_totals(accounts):
    result = {}
    capital = sum(Decimal(a["capital_usdt"]) for a in accounts)
    for cost in ("1", "2", "3"):
        scenes = [a["scenes"][cost] for a in accounts]
        nav = sum(Decimal(s["nav"]) for s in scenes)
        result[cost] = {"nav": str(nav), "pnl": str(nav - capital),
                        "return_pct": float((nav / capital - 1) * 100),
                        "cost": str(sum(Decimal(s["cost"]) for s in scenes)),
                        "fee": str(sum(Decimal(s["cost_parts"]["fee"]) for s in scenes)),
                        "executions": sum(s["executions"] for s in scenes),
                        "round_trips": sum(s["round_trips"] for s in scenes)}
    return result


def paper_base(root):
    legacy = root / "research/paper10"
    top10 = legacy / "top10"
    # Switch the public feed only after the new executor promotes its first complete journal.
    return top10 if (top10 / "state.json").is_file() else legacy


def build_paper(root):
    base = paper_base(root)
    plan_raw = (base / "plan.json").read_bytes()
    plan, plan_hash = json.loads(plan_raw), sha(plan_raw)
    journals, operations, errors = [], [], []
    for folder in sorted((base / "observations").iterdir()):
        if not folder.is_dir():
            continue
        report_path = folder / "report.json"
        if (folder / "complete.json").exists():
            try:
                report, state, state_hash = read_journal(folder, plan_hash)
                journals.append((folder, report, state, state_hash))
                operations.append({"id": folder.name, "at": report["observed_at_utc"], "mode": "success",
                                   "virtual_orders": report["new_filled_virtual_orders"],
                                   "report": report_path.relative_to(root).as_posix()})
            except (ValueError, OSError, KeyError) as error:
                errors.append(str(error))
        elif report_path.exists():
            report = load(report_path)
            operations.append({"id": folder.name, "at": report.get("observed_at_utc", report.get("created_at_utc")),
                               "mode": "failed", "error": str(report.get("error", report.get("reason", "观察未完成")))[:500],
                               "virtual_orders": 0, "report": report_path.relative_to(root).as_posix()})
    if not journals:
        return {"status": "unavailable", "errors": errors or ["尚无完整真实行情观察"], "operations": operations}
    folder, latest, state, state_hash = journals[-1]
    if any(op["mode"] == "failed" and op["id"] > folder.name for op in operations):
        errors.append("最新一轮观察失败；继续显示最后完整账户，等待执行器恢复")
    current_raw = (base / "state.json").read_bytes()
    if sha(current_raw) != state_hash:
        errors.append("当前账户与最后完整观察不一致；显示最后校验通过的观察，等待下一轮核对")
    configs = {p["id"]: p for p in plan["portfolios"]}
    components = {fp: {"spec": spec} for fp, spec in plan["components"].items()}
    accounts = []
    for account_id, cfg in sorted(latest["configs"].items()):
        source = configs[account_id]
        accounts.append({"id": account_id, "label": source["label"], "capital_usdt": str(source["capital_usdt"]),
                         "source_spec": source["source_path"], "source_fingerprint": source["source_fingerprint"],
                         "weights": [{"asset": c["asset"], "weight": c["weight"],
                                      "indicator": indicator(components[c["source_fingerprint"]]["spec"], components)}
                                     for c in source["components"]],
                         "coverage_fraction": cfg["observation_coverage_fraction"],
                         "scenes": {cost: paper_scene(scene) for cost, scene in cfg["scenes"].items()},
                         "criteria": cfg["criteria"]})
    history, trades = [], []
    for journal_folder, report, _, _ in journals:
        rows = [{"capital_usdt": str(configs[key]["capital_usdt"]),
                 "scenes": {cost: paper_scene(scene) for cost, scene in cfg["scenes"].items()}}
                for key, cfg in report["configs"].items()]
        history.append({"at": report["observed_at_utc"], "totals": paper_totals(rows),
                        "returns": {key: {cost: scene["net_return_pct"] for cost, scene in cfg["scenes"].items()}
                                    for key, cfg in report["configs"].items()}})
        for trade in load(journal_folder / "trade_ledger.json"):
            trades.append({k: trade[k] for k in ("trade_id", "portfolio", "asset", "side", "cost_multiplier", "status",
                                                "quantity", "execution", "cost_usdt", "cost_parts", "simulated_at_utc",
                                                "quote_observed_at_utc", "signal_available_at_utc") if k in trade})
    if len({t["trade_id"] for t in trades}) != len(trades):
        raise ValueError("Duplicate paper trade IDs")
    if len(history) != state["observations"]:
        errors.append("完整观察数量与账户记录不一致")
    market = load(folder / "market.json")
    return {"status": "degraded" if errors else "ready", "errors": errors,
            "plan": (base / "plan.json").relative_to(root).as_posix(),
            "observation_id": folder.name, "observed_at_utc": latest["observed_at_utc"],
            "start_utc": state["cohort_started_at_utc"], "end_utc": state["cohort_end_utc"],
            "elapsed_seconds": max(c["observed_elapsed_seconds"] for c in latest["configs"].values()),
            "duration_days": plan["duration_days"], "fold_days": plan["fold_days"],
            "observation_count": len(history), "maximum_gap_seconds": plan["maximum_observation_gap_seconds"],
            "coverage_gaps": state["coverage_gaps"], "plan_sha256": plan_hash, "state_sha256": state_hash,
            "report_sha256": sha((folder / "report.json").read_bytes()), "quotes_at_valuation": market["quotes"],
            "decisions": [d for d in latest["decisions"] if d["cost_multiplier"] == 1],
            "accounts": accounts, "totals": paper_totals(accounts), "history": history,
            "trades": trades[-500:], "trade_count": len(trades), "operations": operations[-100:],
            "report": (folder / "report.json").relative_to(root).as_posix()}


def metric_scene(scene):
    if not isinstance(scene, dict) or "net_return_pct" not in scene:
        return None
    display = lambda value: round(float(value), 6) if value is not None else None
    drawdown = scene.get("max_drawdown_pct", scene.get("max_drawdown_1m_sampled_pct", scene.get("sampled_1m_nav_drawdown_pct", scene.get("daily_nav_drawdown_pct"))))
    if drawdown is None:
        return None
    return {"return_pct": display(scene["net_return_pct"]), "drawdown_pct": display(drawdown),
            "sharpe": display(scene.get("sharpe_365", scene.get("sharpe_annualized_daily", scene.get("daily_sharpe_annualized", scene.get("sharpe_annualized"))))),
            "cost": display(scene.get("cost_usdt", scene.get("cost"))),
            "executions": scene.get("executions"), "round_trips": scene.get("round_trips"),
            "nav_hash": scene.get("NAV_sha256_f64le", scene.get("minute_nav_sha256_f64le", scene.get("minute_nav_sha256", scene.get("daily_nav_sha256_f64le", scene.get("daily_nav_sha256"))))),
            "fold_returns_pct": [display(f["net_return_pct"]) for f in scene.get("folds", [])],
            "fold_drawdowns_pct": [display(f.get("max_drawdown_pct")) for f in scene.get("folds", [])],
            "first_five_return_pct": display(scene.get("first_five_fold_return_pct"))}


def build_research(root):
    registry = registry_module(root)
    ledger_path = root / "research/automation/registry.jsonl"
    records = registry.read_records(ledger_path)
    canonical, aliases, excluded = {}, {}, 0
    for old_fp, record in records.items():
        fp = registry.fingerprint(record["spec"])
        aliases[old_fp] = fp
        if is_observation(record["spec"]):
            excluded += 1
            continue
        reference = Path(record.get("report", ""))
        if reference.is_absolute() and reference.parts[-4:-2] == ("research", "experiments"):
            local = root.joinpath(*reference.parts[-4:])
            if local.is_file() and sha(local.read_bytes()) == record.get("report_sha256"):
                record = {**record, "report": local.relative_to(root).as_posix()}
        prior = canonical.get(fp)
        if prior is None or (record.get("result_available") and not prior.get("result_available")):
            canonical[fp] = record
    reports, matches, cross, report_folds = {}, {}, set(), {}
    rounds = []
    experiments = root / "research/experiments"
    report_paths = set(experiments.glob("*/report.json"))
    for record in canonical.values():
        if record.get("result_available") and record.get("report"):
            path = (root / record["report"]).resolve()
            if path.is_relative_to(experiments.resolve()) and path.suffix == ".json" and path.is_file():
                report_paths.add(path)
    for path in sorted(report_paths):
        report, relative = load(path), path.relative_to(root).as_posix()
        digest = sha(path.read_bytes())
        reports[relative] = (report, digest)
        fold_lookup = {}
        fold_archive = report.get("artifacts", {}).get("fold_results_csv_gz")
        if fold_archive:
            fold_path = root / fold_archive
            if fold_path.is_file():
                with gzip.open(fold_path, "rt", encoding="utf-8", newline="") as source:
                    for fold in csv.DictReader(source):
                        key = (fold["name"], str(fold["cost_multiplier"]))
                        fold_lookup.setdefault(key, []).append({
                            "fold": int(fold["fold"]),
                            "net_return_pct": float(fold["net_return_pct"]),
                            "max_drawdown_pct": float(fold["max_drawdown_pct"]),
                        })
                for values in fold_lookup.values():
                    values.sort(key=lambda value: value["fold"])
        report_folds[relative] = fold_lookup
        cfgs = report.get("configs", {})
        if not isinstance(cfgs, dict):
            continue
        verified_round_outcomes = {}
        for name, cfg in cfgs.items():
            if not isinstance(cfg, dict):
                continue
            fp = aliases.get(cfg.get("fingerprint"), cfg.get("fingerprint"))
            record = canonical.get(fp)
            if record and relative == record.get("report") and digest == record.get("report_sha256"):
                matches[fp] = (name, cfg, report, relative)
                if record.get("result_available"):
                    verified_round_outcomes[fp] = record["status"]
            other = cfgs.get(cfg.get("other_period_config"), {})
            if (cfg.get("both_periods_meet_full_gates") is True
                    and cfg.get("status") == "passed" and other.get("status") == "passed"
                    and len(cfg.get("scenes", {})) >= 3 and len(other.get("scenes", {})) >= 3):
                cross.add(fp)
        summary = report.get("summary", {})
        new_count = summary.get("new_configs", summary.get("candidate_configs",
                            len([c for c in cfgs.values() if isinstance(c, dict) and c.get("is_new")])))
        if new_count and path.name == "report.json":
            passed, rejected = summary.get("passed", summary.get("candidate_passed", [])), summary.get("rejected", summary.get("candidate_rejected", []))
            # Some report summaries count parents while new_configs also includes native components.
            if len(verified_round_outcomes) == new_count:
                round_counts = Counter(verified_round_outcomes.values())
                passed, rejected = round_counts["passed"], round_counts["rejected"]
            rounds.append({"id": path.parent.name, "at": report.get("evaluation_started_utc", report.get("created_at_utc")),
                           "new_configs": new_count, "passed": len(passed) if isinstance(passed, list) else passed,
                           "rejected": len(rejected) if isinstance(rejected, list) else rejected,
                           "new_cross_period_pairs": len(summary.get("new_both_periods_passed_combination_pairs", [])),
                           "report": relative, "result": str(path.parent.relative_to(root) / "result.md")})
    rows, unranked = [], []
    for fp, record in canonical.items():
        if not record.get("result_available") or fp not in matches:
            unranked.append({"fingerprint": fp, "family": record["spec"]["family"], "status": record["status"],
                             "result_available": record.get("result_available", False), "report": record.get("report")})
            continue
        name, cfg, report, relative = matches[fp]
        fold_lookup = report_folds.get(relative, {})
        raw_scenes = cfg.get("scenes", cfg.get("scenarios", cfg.get("cost_scenarios", {})))
        enriched_scenes = {}
        for cost, scene in raw_scenes.items():
            if not isinstance(scene, dict):
                continue
            if "folds" not in scene and report.get("artifacts", {}).get("fold_results_csv_gz"):
                scene = {**scene, "folds": fold_lookup.get((name, str(cost)), [])}
            enriched_scenes[str(cost)] = metric_scene(scene)
        scenes = enriched_scenes
        scenes = {cost: scene for cost, scene in scenes.items() if scene is not None}
        spec, params = record["spec"], record["spec"].get("parameters", {})
        start = params.get("start_utc", params.get("oos_start_utc", report.get("oos_start_utc")))
        end = params.get("end_utc", params.get("end_exclusive_utc",
                         params.get("oos_end_exclusive_utc",
                         params.get("terminal_execution_utc", report.get("terminal_exit_utc")))))
        if not scenes or not start or not end:
            unranked.append({"fingerprint": fp, "family": spec["family"], "status": record["status"],
                             "result_available": True, "report": relative})
            continue
        weights = [{"asset": "/".join(a.split("/")[0] for a in records.get(c["fingerprint"], {}).get("spec", {}).get("universe", [])),
                    "weight": c["weight"]} for c in spec.get("components", [])]
        if not weights and params.get("raw_asset_weights") and len(params["raw_asset_weights"]) == len(spec.get("universe", [])):
            weights = [{"asset": asset.split("/")[0], "weight": weight}
                       for asset, weight in zip(spec["universe"], params["raw_asset_weights"])]
        elif not weights and isinstance(params.get("raw_initial_weights"), dict):
            weights = [{"asset": asset.split("/")[0], "weight": params["raw_initial_weights"].get(asset.split("/")[0])}
                       for asset in spec.get("universe", [])]
        criteria = cfg.get("criteria", cfg.get("gates", cfg.get("sensitivity", {}).get("gates", {})))
        rows.append({"fingerprint": fp, "name": name, "family": spec["family"], "kind": spec["kind"],
                     "indicator": indicator(spec, records), "weights": weights, "capital_usdt": params.get("initial_capital_usdt", params.get("capital_usdt")),
                     "start_utc": start, "end_utc": end, "status": record["status"], "cross_period_passed": fp in cross,
                     "scenes": scenes, "criteria": criteria,
                     "failed_criteria": cfg.get("failed_criteria", [k for k, v in criteria.items() if v is False]),
                     "positive_folds_1x": cfg.get("positive_folds_1x", cfg.get("positive_1x_folds", raw_scenes.get("1", {}).get("positive_1x_folds", raw_scenes.get("1", {}).get("positive_folds")))), "report": relative,
                     "validation": {"walk_forward_folds": len(scenes.get("1", {}).get("fold_returns_pct", [])),
                                    "cost_scenarios": sorted(scenes), "sensitivity_recorded": bool(report.get("sensitivity") or cfg.get("sensitivity"))},
                     "spec_path": cfg.get("spec", cfg.get("spec_path"))})
    counts = Counter(record["status"] for record in canonical.values())
    period_pairs = sorted(set((r["start_utc"], r["end_utc"]) for r in rows), reverse=True)
    return {"last_run": rounds[-1] if rounds else None, "registry_sha256": sha(ledger_path.read_bytes()),
            "counts": {"registered": len(canonical), "results": sum(bool(r.get("result_available")) for r in canonical.values()),
                       "passed": counts["passed"], "rejected": counts["rejected"], "blocked": counts["blocked"],
                       "legacy_tested": counts["legacy-tested"], "ranked": len(rows), "unranked": len(unranked),
                       "observation_records_excluded": excluded, "canonical_aliases_merged": len(records) - excluded - len(canonical)},
            "configs": rows, "unranked": unranked, "rounds": rounds[-60:],
            "periods": [{"start_utc": start, "end_utc": end} for start, end in period_pairs]}


def build_snapshot(root):
    # Fail closed on malformed registry/JSON. Keep the previous atomic feed intact.
    return {"schema_version": 1, "generated_at_utc": utc_now(),
            "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "source_repository": "https://github.com/shenmuegit/EquiTide/tree/main",
            "refresh": {"paper_seconds": 7200, "feed_seconds": 30, "quote_seconds": 10},
            "paper": build_paper(root), "research": build_research(root)}


def atomic_write(path, data):
    atomic_bytes(path, (json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n").encode())


def atomic_bytes(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("wb") as output:
        output.write(raw)
        output.flush()
        os.fsync(output.fileno())
    os.replace(temporary, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path, default=Path("research/monitor/latest.json"))
    args = parser.parse_args()
    root = args.root.resolve()
    data = build_snapshot(root)
    path = args.output if args.output.is_absolute() else root / args.output
    configs = data["research"].pop("configs")
    raw = json.dumps(configs, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    compressed = compress_configs(raw)
    config_path = path.with_name("configs.json.gz")
    atomic_bytes(config_path, compressed)
    data["research"].update({"configs_sha256": sha(raw), "configs_path": "configs.json.gz"})
    atomic_write(path, data)
    print(json.dumps({"output": str(path), "bytes": path.stat().st_size, "paper_status": data["paper"]["status"],
                      "research_configs": len(configs), "compressed_research_bytes": len(compressed)}))


if __name__ == "__main__":
    main()
