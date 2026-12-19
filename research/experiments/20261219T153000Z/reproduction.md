# 复现命令

- 回测：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261219T153000Z/run.py evaluate`（完整原始stdout与reserve/finish回执保存在本轮命令记录中）。
- 独立NAV审计：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261219T153000Z/audit.py`。
- 注册门禁：`python3 checks/strategy_registry.py`。
- 只读监控：`python3 research/monitor/snapshot.py`后运行`python3 checks/monitor_snapshot.py`。
- 结果、逐折数据和成本场景见`report.json`；完整曲线档案及SHA256见`results_manifest.json`。
