# BTC退出缓冲敏感性复现

- 实际回测：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261219T193625Z/btc_exit_run.py`。
- 独立重算账务与信号：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261219T193625Z/audit_btc_exit.py`。
- Registry门禁：`python3 checks/strategy_registry.py`。
- 监控：`python3 research/monitor/snapshot.py`及`python3 checks/monitor_snapshot.py`。
- 全部spec、cost场景、结果档和数据SHA在本轮目录。
