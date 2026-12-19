# 复现

工作目录必须为 `/home/desktop/Documents/Codex/EquiTide`，分支为 `main`。本轮启动计划、每项配置spec、运行代码、结果档案、数据SHA、预留/完成收据及独立审核均随实验目录保存。

```bash
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261219T213502Z/run.py
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261219T213502Z/audit_btc_confirmation.py
python3 research/automation/registry.py finish <spec.json> rejected research/experiments/20261219T213502Z/report.json
python3 checks/strategy_registry.py
python3 checks/monitor_snapshot.py
```

实际16条finish凭据保存在`finish_receipts.json`。`duplicate_center_finish_receipts.json`解释了为何两个已预留但未计算的重复中心被记为可恢复`abandoned`。资金费及行情文件留在忽略的数据目录中，SHA见`data_hashes.json`。

最终报告由已保存的16个gzip回测档案重新汇总，并通过`registry_records.jsonl`追加式报告哈希修正事件关联最终报告。此前`registry.py finish`原始事件均保留在主JSONL中；中心点的误预留随后通过`abandoned`记录保留，未运行回测。初始16项实际结果证据核验保存在`initial16_backlog_verification.json`。

复现命令记录表示本轮首次实际执行的命令。回测spec已完成并被登记表封锁，之后再次直接运行`run.py`会因所有配置已有结果而失败，这是防止跨轮精确重复的预期行为；历史量化结果可从档案重算核验，而不重复回测。
