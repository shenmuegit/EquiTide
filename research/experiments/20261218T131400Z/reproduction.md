# 复现说明

- Python: `/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B`
- 回测: `research/experiments/20261218T131400Z/run.py evaluate`
- 独立逐时审计: `research/experiments/20261218T131400Z/audit.py`
- registry检查: `python3 checks/strategy_registry.py`
- 监控检查: `python3 research/monitor/snapshot.py` 与 `python3 checks/monitor_snapshot.py`
- 每个实际评估配置的spec/fingerprint/reserve/finish记录见 `specs/`、`batch.json`、`reserve_batches/`、`finish_batches/`。结果曲线在 `results/*.json.gz`。原始行情保留于Git忽略的 `data/`，哈希与manifest见 `data_hashes.json`。

完整逐时审计会从 `context.json.gz` 临时解压预评估文件哈希清单，运行原始审计脚本，然后清除临时文件：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261218T131400Z/materialize_audit_context.py`。压缩上下文解压后的SHA256应与 `code_binding_before_evaluation.json` 中预评估绑定一致。
