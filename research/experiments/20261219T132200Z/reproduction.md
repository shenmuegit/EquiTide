# 复现说明

- 使用Python：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B`。
- 组合计算：`research/experiments/20261219T132200Z/run.py evaluate`。
- 独立组合审计：`research/experiments/20261219T132200Z/audit.py`。
- Registry检查：`python3 checks/strategy_registry.py`。
- 只读监控：`python3 research/monitor/snapshot.py`及`python3 checks/monitor_snapshot.py`。
- 结果文件、10份新组合净值档和精确输入哈希均在本轮目录。原始市场文件保留于忽略的`data/`。
