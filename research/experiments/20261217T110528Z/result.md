# BTC/ETH 缓存真实银行新组合 20261217T110528Z

本轮实际评估4配置/12成本场景，全部先reserve、再真实对齐原银行完整美元NAV、独立审计并finish。历史通过0、淘汰4；新原生组件1个、实际模拟3成本场景，旧组件没有重跑。完整登记及805份既往结论已读；初始16项缺结果为0。

最高本轮V10/S27，3倍成本391天净收益14.45024607%，连续完整OOS回撤3.35386410%；事前固定V10/S16不变。

## 完整规则、权重与数据

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in predeclared8,10,12 filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

真实8份缓存及33天背景；连续OOS 2025-10-19T00:01Z至2026-11-14T00:01Z，右界不含，共391天。13个完整30日折+1日尾折，近期40日8×5日，延伸21日5/5/5/6日，全部逐折负收益和完整采样NAV回撤留档。固定规则无训练标签，标签purge/embargo不适用；33天是初始背景。历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明。

## 三项验证

按时间walk-forward、双轴BTC V[8, 10, 12]×ETH S[16, 25, 26, 27]、1/2/3倍成本均实际完成。本轮12格中旧9格只读，新3格计算；收益、整体回撤、Sharpe、Calmar和全部相邻边见CSV及热图。突变边4，边界最优3/12；仅局部诊断，不改网格或preset。完整旧等价0、新路径4；全成本四指标改善参考0，其中新路径0。

费用5bp估计+半价差1bp+滑点2bp，过去20完成日ADV/样本log波动相关平方根冲击、参与率≤.001，真实tick/lot/minnotional及终止平仓成本。实际历史资金费支出按成本倍增、收入不倍增。线性永续不借现货，独立抵押及小时不利mark保证金代理。缺历史L2/TCA、完整档位及小时内路径；历史资金费1h可得仍是假设。原银行成本已扣，不重复扣或缩放数量/NAV；不转账、再平衡、净额或交叉保证金。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 15000 | None | 27 | 1 | 17.39998898 | 3.62394364 | 2.38946345 | 4.45766543 | rejected |
| native | 15000 | None | 27 | 2 | 16.03616719 | 3.72077842 | 2.20764204 | 4.00298369 | rejected |
| native | 15000 | None | 27 | 3 | 14.67321797 | 3.81875809 | 2.02469449 | 3.57025084 | rejected |
| parent | 18750 | 8 | 27 | 1 | 16.93405314 | 3.26630518 | 2.55302346 | 4.81398176 | rejected |
| parent | 18750 | 8 | 27 | 2 | 15.62232004 | 3.31282884 | 2.36019344 | 4.38043880 | rejected |
| parent | 18750 | 8 | 27 | 3 | 14.31130997 | 3.35964886 | 2.16635058 | 3.95848168 | rejected |
| parent | 18750 | 10 | 27 | 1 | 17.05630983 | 3.26121446 | 2.57498544 | 4.85612824 | rejected |
| parent | 18750 | 10 | 27 | 2 | 15.75291642 | 3.30739623 | 2.38324583 | 4.42413898 | rejected |
| parent | 18750 | 10 | 27 | 3 | 14.45024607 | 3.35386410 | 2.19046649 | 4.00363636 | rejected |
| parent | 18750 | 12 | 27 | 1 | 16.87891197 | 3.26121446 | 2.55089801 | 4.80587559 | rejected |
| parent | 18750 | 12 | 27 | 2 | 15.57675064 | 3.30739623 | 2.35914836 | 4.37489549 | rejected |
| parent | 18750 | 12 | 27 | 3 | 14.27530644 | 3.35386410 | 2.16636142 | 3.95537682 | rejected |

实际失败判据：{'native_ETH_EWMAS27_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs'], 'parent_BTC_EntryVW8_E00075_ETH_EWMAS27_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW10_E00075_ETH_EWMAS27_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW12_E00075_ETH_EWMAS27_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct']}。

## 计数说明与保留已知失败邻域

本轮事先扩展为BTC V8/10/12×ETH S16/25/26/27，共12个组合格与7个原生网格点，旧9格只读、新3格实际计算，另有1个新ETH27组件。保留已知实际失败的S26作为最近邻，避免跳过失败点得到虚假的平台；所有当前结果出来前就已固定。旧冻结计数字段grid_points=9/native_grid_points=6只是未随轴长度更新的标签，实际数组和比较路径均为12/7，grid_count_scope_correction.json记录这一差异；不改report.json原字节或收益。9个核算模块及独立策略审计代码与上轮当前版本逐字节相同，27已在原准入域，33天背景足够，无新guard或公式改动。

## 原冻结账户实际续接

SMA只复用上轮真实98日背景并读取本次闭合分钟，追加120个mark；Dec16_00:01原日决策上轮已完成，本轮不重算。原Float SMA65/±1%/raw75:25/10bp、现金/数量/desired、历史成本/成交及完整NAV前缀保持，不重开本金或强制窗口末平仓。

68份首见资金费按原NS/rate/mark/SHA及最早真实捕获UTC保留。本轮C窗口覆盖1797350400002000000ns（Dec15_16:00:00.002），按C自己持仓记6条资产/成本记录；L4/FEWM上一窗口已经各记6条，本轮为0，未重复。支出按成本倍增、收入不放大，零金额也保留真实记录。完整链按(kind,NS,asset,cost)查重；源68本轮后C/L4/FEWM均恰好各6条。

- SMA：['2026-12-16T00:30:00Z', '2026-12-16T02:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，完整保存NAV回撤{'1': 9.864766427455752, '2': 9.893284426760296, '3': 9.921788867711822}%。
- candidate：['2026-12-15T14:30:00Z', '2026-12-15T16:30:00Z']；新增日事件0/资金费记录6/成交0；1/2/3倍累计净收益{'1': 3.7217149533767646, '2': 3.6180289263268106, '3': 3.514387157376886}%，完整保存NAV回撤{'1': 1.5748178932852186, '2': 1.5764823346629209, '3': 1.5781504711631422}%。
- l4h02：['2026-12-15T16:10:00Z', '2026-12-15T18:10:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.0402463691148185, '2': 2.9287163455890886, '3': 2.8171128786633304}%，完整保存NAV回撤{'1': 1.5494046204076017, '2': 1.550234820150187, '3': 1.5510691520466247}%。
- fewm：['2026-12-15T16:10:00Z', '2026-12-15T18:10:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 2.072248351494421, '2': 2.0294124827211935, '3': 1.986573129361302}%，完整保存NAV回撤{'1': 1.2316407750690872, '2': 1.2319198364913797, '3': 1.2321989770776254}%。

四账户12项实际部分观察仍不足180天/六折，rejected表示长期资格未成熟，不取消原冻结计划。所有原账户都是延迟shadow真实历史行情重建，不是N01–N10真实报价模拟收益；未下真实订单。上轮12项blocked的真实恢复关系保持在原报告，本轮没有重放那些已经完成的窗口。

## 下一窗口、失败及复现

下一SMA窗口Dec16_02:30至04:30只追加mark，沿用真实98日背景，下个日决策Dec17_00:01；将来该日决策才需真实99日及98日前缀，未知来源保持空。C下一窗口Dec15_16:30至18:30，L4/FEWM下一窗口18:10至20:10；源68都已记账，新资金费总数由独立只读完整查询确认，缺失时保持未知而不是补零，不提前计算下一窗口。

实际失败阶段1；原始成功/失败GET、原始登记、负收益折、完整结果和必要源码均保留。计数标签差异单独说明，未重新计算完成结果。复现命令、实际stdout、软件环境和数据SHA见reproduction_commands.json、command_receipts、environment_versions.json与data_hashes.json；生产中已完成配置/经济窗口不重跑。

核验后仅无损压缩context及重复daily_NAV.csv，保留原字节SHA；完整账户账本、冻结规则、登记、结果证据不删。登记和检查后在同一main锁内生成只读监控并提交推送，不新造交易、不重部署网页、不创建重复定时任务。反复使用的开发历史不是未触碰最终测试集；DSR/PBO及独立未来显著性未证明，正收益回测不代表稳定实盘盈利。

## 只读监控和下一窗口实际查询

生成和检查均通过，汇总包含本轮4项真实研究结果；旧研究行和十策略账户保持。 没有新增策略回测、账户观察或交易，没有改冻结规则/本金，也没有网页重部署或新增定时任务。

下一窗口独立资金费查询状态为actual_public_lookup_complete；按各自窗口待记记录数为{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}。这些只是公开来源计数，没有提前计入下一窗口现金。源68本轮后C/L4/FEWM都已恰好各记6条；不得因再查询到同一来源而重记。
