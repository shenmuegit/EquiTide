# 十策略实盘行情＋模拟资金

当前运行 [N01–N10](top10/plan.json)，对应用户选定的历史通过榜前十项。来源固定为提交 `c3a626f6582a46adf26e9225707a6bd437e37fd0` 中的榜单，筛选 2026-03-18 至 2026-09-14、2,000 USDT 的历史合格组合，按 3 倍成本净收益降序，平手沿用榜单顺序。N01–N02 在该历史区间产生相同净值，N03–N10 也产生相同净值。前向账户仍按十项原参数各自记账。原 [P01–P10](plan.json) 已归档，冻结计划、最后状态和全部观察留在本目录。

新组每组主账户初始 2,000 USDT，另有同本金的 2 倍和 3 倍成本副本。`top10/plan.json` 固定源配置、代码哈希及原权重，`top10/state.json` 保存跨轮账户，`top10/observations/` 保存逐轮证据。使用已闭合 UTC 日线产生信号，现货公开买卖报价用于虚拟成交。第一次从空仓开始，以首个成功观察的报价收取时间起算，历史日线用于指标暖机。

每轮在 `/home/desktop/Documents/Codex/EquiTide` 的 `main` 执行以下命令。先处理上轮未提交或未推送的证据。

```sh
python3 research/paper10/validation/launch_curl_transport.py --sync
```

命令会先取得共享锁并同步远端 `main`。Binance 请求限于已有的五个公开 GET 路径，连接故障会重试，逐请求凭证留在对应观察目录。报价或日线校验失败时按 blocked 留档，保留最后有效账户状态。

看到PAPER10_READY_LOCK_HELD后，保留该进程持有的research/automation/branch.lock，完成必要检查、相关证据提交和非强制push。API上传亦在该锁的保护期内。确认远端完整树和SHA后，向原执行会话stdin发送release及换行释放锁；EOF也会安全释放。取不到锁时等待，不能覆盖并行任务。不要为新的轮询再次创建账户或改plan。

日线信号仅在出现新闭合UTC日线时处理一次。真实未闭合日线只作为原信号函数的未使用尾部输入，不进入决策；EMA从2025-09-16真实数据首日递推。首次所有账户从现金和desired-cash开始，不回放历史持仓。虚拟成交用本轮实际买卖报价，记录报价收取/模拟执行/信号可用时间及延迟，不用过去分钟开盘补单。

费用为每侧10bp，另计实际点差、2bp滑点与前20个闭合日波动率/quoteADV相关冲击；数量、tick和当前交易所规则检查保持。成交是即刻全额IOC模型，不能证明真实交易所接单或容量。每个策略资金独立，不合并虚拟订单冲击，也不把各策略当一只真实组合基金。

不足180天/6个30天窗口时，观察登记rejected只表示未成熟，状态继续运行。报价失败用blocked，账户不变；这些缺实际结果的paper观察不能冒充历史策略失败或被研究任务强制补成有结果。180天依据冻结门槛评估，回撤仅为实际报价快照采样口径，非分钟/逐tick风险。

恢复只提升已完整记录且审计通过的state_after；新的状态必须匹配最新完成账本。损坏或冲突时停止保留证据，不能回到新现金账户。未完成的旧报价捕获不补做订单。每轮保留真实原始响应、来源/哈希、状态前后、交易、失败、零交易及负收益。

检查与离线重放：

```sh
python3 research/paper10/check.py
python3 checks/paper10_top10.py
python3 research/paper10/run.py --reproduce <观察目录名>
python3 checks/strategy_registry.py
```

check.py默认仅运行明确标注的合成账务/时序夹具，不是业绩证据；--reproduce只核对已有真实输入/成交/状态，不HTTP、不写登记、不生成新成交。改执行器后必须保留旧版本及既有账本，先通过必要检查，不得静默重写历史。

## 公开只读网页监控

每轮账户、观察登记和检查完成后，保留执行会话的分支锁，在提交push前运行 `python3 research/monitor/snapshot.py` 与 `python3 checks/monitor_snapshot.py`；将生成的 `research/monitor/latest.json` 和 `research/monitor/configs.json.gz` 同本轮轻量证据一起提交推送。详见 `research/monitor/README.md`。该步骤只读账户，不是一次新的观察，不生成交易或登记新策略。网页市场报价独立实时刷新，账户业绩仍以已完成的真实观察账本为准；不能为网页更新而重置账户、补造交易或改变冻结参数。
