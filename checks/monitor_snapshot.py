"""Read-only dashboard evidence checks; run from the repository root."""
import importlib.util
import copy
import gzip
import json
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
module_spec = importlib.util.spec_from_file_location("monitor_snapshot", ROOT / "research/monitor/snapshot.py")
snapshot = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(snapshot)


def main():
    label = snapshot.indicator({"kind": "strategy", "family": "daily-close-range-relative-quote-volume", "universe": ["BTC/USDT"], "parameters": {"entry_lookback_days": 15, "exit_lookback_days": 30, "volume_lookback_days": 20, "minimum_volume_ratio": 1.25}}, {})
    assert "成交额/均额20" in label and "≥1.25×" in label, "quote-volume indicator parameters missing"
    protected = [ROOT / p for p in (
        "research/paper10/plan.json", "research/paper10/state.json",
        "research/automation/registry.jsonl", "research/paper10/run.py",
    )]
    base = snapshot.paper_base(ROOT)
    if base.name == "top10":
        protected.extend(base / name for name in ("plan.json", "state.json"))
    before = {p: snapshot.sha(p.read_bytes()) for p in protected}
    data = snapshot.build_snapshot(ROOT)
    assert data["source_repository"] == "https://github.com/shenmuegit/EquiTide/tree/main"
    assert before == {p: snapshot.sha(p.read_bytes()) for p in protected}, "monitor changed trading/research inputs"
    paper = data["paper"]
    assert paper["status"] == "ready", paper.get("errors")
    assert len(paper["accounts"]) == 10
    assert len({a["id"] for a in paper["accounts"]}) == 10
    if base.name == "top10":
        plan = snapshot.load(base / "plan.json")
        assert len(plan["selection"]["ranks"]) == 10
        assert [(a["id"], a["source_fingerprint"]) for a in paper["accounts"]] == [
            (f"N{p['rank']:02}", p["fingerprint"]) for p in plan["selection"]["ranks"]
        ]
    assert paper["observation_count"] == len(paper["history"])
    assert sum(Decimal(a["capital_usdt"]) for a in paper["accounts"]) == Decimal("20000")
    for cost in ("1", "2", "3"):
        total = sum(Decimal(a["scenes"][cost]["nav"]) for a in paper["accounts"])
        assert total == Decimal(paper["totals"][cost]["nav"])
        assert total == Decimal(paper["history"][-1]["totals"][cost]["nav"])
    ids = [r["fingerprint"] for r in data["research"]["configs"]]
    assert len(ids) == len(set(ids)), "equivalent configurations counted twice"
    # Finished structured evidence may use a component-specific report filename.
    registry = snapshot.registry_module(ROOT)
    records = registry.read_records(ROOT / "research/automation/registry.jsonl")
    legacy_fp = "537f5a8fc4b6e58511fabbde15096659e072be117d9a365d3827ac178134c70e"
    legacy_report = ROOT / "research/experiments/20261013T073340Z/report.json"
    assert snapshot.sha(legacy_report.read_bytes()) == records[legacy_fp]["report_sha256"]
    assert legacy_fp in ids, "hash-matching local copy of legacy absolute report was omitted"
    for record in records.values():
        report_path = ROOT / record.get("report", "")
        params = record["spec"].get("parameters", {})
        if (record.get("result_available") and params.get("oos_start_utc")
                and params.get("oos_end_exclusive_utc") and report_path.is_file()
                and report_path.resolve().is_relative_to((ROOT / "research/experiments").resolve())
                and snapshot.sha(report_path.read_bytes()) == record.get("report_sha256")):
            fp = registry.fingerprint(record["spec"])
            configs = snapshot.load(report_path).get("configs", {})
            cfg = next((c for c in configs.values() if isinstance(c, dict) and c.get("fingerprint") == fp), {})
            scenes = cfg.get("scenes", cfg.get("scenarios", {}))
            if any(snapshot.metric_scene(s) for s in scenes.values()):
                assert fp in ids, f"OOS result with an exclusive end missing from dashboard: {fp}"
        if (not record.get("result_available") or snapshot.is_observation(record["spec"])
                or report_path.name == "report.json" or report_path.suffix != ".json"
                or not report_path.is_file() or not params.get("start_utc") or not params.get("end_utc")):
            continue
        if snapshot.sha(report_path.read_bytes()) != record.get("report_sha256"):
            continue
        fp = registry.fingerprint(record["spec"])
        configs = snapshot.load(report_path).get("configs", {})
        if not isinstance(configs, dict):
            continue
        cfg = next((c for c in configs.values() if isinstance(c, dict) and c.get("fingerprint") == fp), {})
        if any(snapshot.metric_scene(s) for s in cfg.get("scenes", {}).values()):
            assert fp in ids, f"finished report absent from dashboard: {report_path.name} {fp}"
    assert len({r["id"] for r in data["research"]["rounds"]}) == len(data["research"]["rounds"])
    for run in data["research"]["rounds"]:
        results = [c for c in data["research"]["configs"] if c["report"] == run["report"]]
        if len(results) == run["new_configs"]:
            for status in ("passed", "rejected"):
                actual = sum(c["status"] == status for c in results)
                assert run[status] == actual, f"round {run['id']} {status}: summary {run[status]} omits verified config outcomes {actual}"
    assert all(not snapshot.is_observation({"family": r["family"], "name": r["name"]})
               for r in data["research"]["configs"])
    assert any(r["status"] == "rejected" for r in data["research"]["configs"])
    assert any(s["return_pct"] < 0 for r in data["research"]["configs"] for s in r["scenes"].values()), "negative results disappeared"
    assert data["research"]["counts"]["observation_records_excluded"] > 0
    assert all(r["start_utc"] and r["end_utc"] for r in data["research"]["configs"])
    assert snapshot.is_observation({"name": "forward_snapshot_BTC", "parameters": {}})
    assert snapshot.is_observation({"family": "paper-live-portfolio-observation"})
    assert snapshot.is_observation({"parameters": {"observation_terminal_action": "mark only"}})
    # A torn journal must never become the latest valuation.
    original = base / "observations" / paper["observation_id"]
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for name in ("report.json", "state_after.json", "complete.json"):
            (folder / name).write_bytes((original / name).read_bytes())
        snapshot.read_journal(folder, paper["plan_sha256"])
        (folder / "report.json").write_text('{"mode":"live_public_quotes"}\n')
        try:
            snapshot.read_journal(folder, paper["plan_sha256"])
        except ValueError:
            pass
        else:
            raise AssertionError("torn report accepted")
    with TemporaryDirectory() as tmp:
        target = Path(tmp) / "latest.json"
        payload = copy.deepcopy(data)
        configs = payload["research"].pop("configs")
        config_raw = json.dumps(configs, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
        config_gzip = snapshot.compress_configs(config_raw)
        assert gzip.decompress(config_gzip) == config_raw, "monitor gzip changed JSON bytes"
        assert config_gzip == snapshot.compress_configs(config_raw), "monitor gzip is not deterministic"
        payload["research"].update({"configs_sha256": snapshot.sha(config_raw), "configs_path": "configs.json.gz"})
        snapshot.atomic_bytes(target.with_name("configs.json.gz"), config_gzip)
        snapshot.atomic_write(target, payload)
        restored = json.loads(target.read_text())
        assert restored["paper"]["state_sha256"] == paper["state_sha256"]
        assert len(gzip.compress(target.read_bytes(), mtime=0)) < 1_000_000, "monitor feed contains bulky raw evidence"
        assert len(config_gzip) < 6_000_000, "compressed monitor configs exceed size limit"
        assert restored["research"]["configs_sha256"] == snapshot.sha(config_raw)
    print(json.dumps({"ok": True, "paper_accounts": 10, "observations": len(paper["history"]),
                      "research_configs": len(ids), "protected_inputs_unchanged": True}))


if __name__ == "__main__":
    main()
