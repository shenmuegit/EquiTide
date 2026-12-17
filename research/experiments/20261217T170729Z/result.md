# BTC/ETH 缓存真实银行新组合 20261217T170729Z

本轮实际评估4配置/12成本场景，全部先reserve、再真实对齐原银行完整美元NAV、独立审计并finish。历史通过0、淘汰4；新原生组件1个、实际模拟3成本场景，旧组件没有重跑。完整登记及808份既往结论已读；初始16项缺结果为0。

最高本轮V10/S28，3倍成本391天净收益14.02310332%，连续完整OOS回撤3.35386410%；事前固定V10/S16不变。

## 完整规则、权重与数据

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in predeclared8,10,12 filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

真实8份缓存及33天背景；连续OOS 2025-10-19T00:01Z至2026-11-14T00:01Z，右界不含，共391天。13个完整30日折+1日尾折，近期40日8×5日，延伸21日5/5/5/6日，全部逐折负收益和完整采样NAV回撤留档。固定规则无训练标签，标签purge/embargo不适用；33天是初始背景。历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明。

## 三项验证

按时间walk-forward、双轴BTC V[8, 10, 12]×ETH S[16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28]、1/2/3倍成本均实际完成。本轮33格中旧30格只读，新3格计算；收益、整体回撤、Sharpe、Calmar和全部相邻边见CSV及热图。突变边9，边界最优0/12；仅局部诊断，不改网格或preset。完整旧等价0、新路径4；全成本四指标改善参考0，其中新路径0。

费用5bp估计+半价差1bp+滑点2bp，过去20完成日ADV/样本log波动相关平方根冲击、参与率≤.001，真实tick/lot/minnotional及终止平仓成本。实际历史资金费支出按成本倍增、收入不倍增。线性永续不借现货，独立抵押及小时不利mark保证金代理。缺历史L2/TCA、完整档位及小时内路径；历史资金费1h可得仍是假设。原银行成本已扣，不重复扣或缩放数量/NAV；不转账、再平衡、净额或交叉保证金。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 15000 | None | 28 | 1 | 16.77981153 | 3.64415227 | 2.32296512 | 4.27573578 | rejected |
| native | 15000 | None | 28 | 2 | 15.45917335 | 3.74019413 | 2.14577275 | 3.83958729 | rejected |
| native | 15000 | None | 28 | 3 | 14.13928953 | 3.83730522 | 1.96745688 | 3.42426259 | rejected |
| parent | 18750 | 8 | 28 | 1 | 16.43791117 | 3.26630518 | 2.49327500 | 4.67363292 | rejected |
| parent | 18750 | 8 | 28 | 2 | 15.16072498 | 3.31282884 | 2.30469362 | 4.25160081 | rejected |
| parent | 18750 | 8 | 28 | 3 | 13.88416721 | 3.35964886 | 2.11509373 | 3.84083313 | rejected |
| parent | 18750 | 10 | 28 | 1 | 16.56016786 | 3.26121446 | 2.51524886 | 4.71557010 | rejected |
| parent | 18750 | 10 | 28 | 2 | 15.29132136 | 3.30739623 | 2.32777304 | 4.29509906 | rejected |
| parent | 18750 | 10 | 28 | 3 | 14.02310332 | 3.35386410 | 2.13925275 | 3.88579443 | rejected |
| parent | 18750 | 12 | 28 | 1 | 16.38277001 | 3.26121446 | 2.49096969 | 4.66530324 | rejected |
| parent | 18750 | 12 | 28 | 2 | 15.11515557 | 3.30739623 | 2.30348284 | 4.24584248 | rejected |
| parent | 18750 | 12 | 28 | 3 | 13.84816368 | 3.35386410 | 2.11495389 | 3.83752288 | rejected |

实际失败判据：{'native_ETH_EWMAS28_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs'], 'parent_BTC_EntryVW8_E00075_ETH_EWMAS28_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW10_E00075_ETH_EWMAS28_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW12_E00075_ETH_EWMAS28_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct']}。

## ETH28与完整既往邻域

本轮在模拟器和独立策略审计器的准入比较中仅新增28；八个其余核算模块逐字节不变，两份完整模块除该准入列表外AST一致。guard28_admission_verification.json保留证明。规则、成本、权重、边界及失败判据不改，33天真实背景恰满足28日窗口及5日滞后。ETH18全提案已有实际结果，原查重失败及只读诊断留档，未重测。

预定BTC8/10/12×ETH[16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28]，33组合格/14原生格；旧30格只读。所有新配置均先reserve再计算，已失败26/27保留，不按本轮结果删点；全部三档完整NAV与全旧目录对照，旧等价路径不计新增独立alpha。

## 原冻结账户续接和UTC午夜交接

SMA复用真实98日背景，追加120闭合分钟mark；原Float SMA65/±1%/raw75:25/10bp及状态/完整NAV前缀保持。C只处理自己的新窗口。L4与FEWM各按自己的冻结账户及持仓完成Dec16午夜：实际完成Dec15官方日线已在reserve前与1440个原闭合分钟累计核对；日线close精确一致、quote量仅允许事前0.00001440的分钟量化界，不改原核算量。

前68份首见来源不改、不重复计款。新源69在首次reserve前准入，保留1797379200001000000ns、原rate/mark、原始响应SHA和全保留来源比较出的最早BTC/ETH捕获UTC。源69落在L4/FEWM自己的窗口内，各自实际计6条（含真实零仓位记录）；C尚未覆盖该时点，未提前计款。资金费以各自原held q计算，在日决策前结算；原1h可得约束保持。新日决策/成交/净值由原冻结执行器及独立审计核对，不复制别人的现金流或仓位。

- SMA：['2026-12-16T06:30:00Z', '2026-12-16T08:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，完整保存NAV回撤{'1': 9.864766427455752, '2': 9.893284426760296, '3': 9.921788867711822}%。
- candidate：['2026-12-15T20:30:00Z', '2026-12-15T22:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.6953149533767604, '2': 3.5916289263268064, '3': 3.4879871573768817}%，完整保存NAV回撤{'1': 1.5748178932852186, '2': 1.5764823346629209, '3': 1.5781504711631422}%。
- l4h02：['2026-12-15T22:10:00Z', '2026-12-16T00:10:00Z']；新增日事件1/资金费记录6/成交0；1/2/3倍累计净收益{'1': 3.0836482133148158, '2': 2.972118189789086, '3': 2.8605147228633276}%，完整保存NAV回撤{'1': 1.5494046204076017, '2': 1.550234820150187, '3': 1.5510691520466247}%。
- fewm：['2026-12-15T22:10:00Z', '2026-12-16T00:10:00Z']；新增日事件1/资金费记录6/成交0；1/2/3倍累计净收益{'1': 2.141691302214399, '2': 2.0988554334411935, '3': 2.05601608008128}%，完整保存NAV回撤{'1': 1.2316407750690872, '2': 1.2319198364913797, '3': 1.2321989770776254}%。

四账户12项实际部分观察仍不足180天/六折，rejected只表示长期资格未成熟，不取消冻结计划。这些是延迟shadow真实历史行情重建，不是N01–N10真实报价模拟收益，未下真实订单；已完成窗口不重放。

下一各账户窗口：{'SMA': ['2026-12-16T08:30:00Z', '2026-12-16T10:30:00Z'], 'candidate': ['2026-12-15T22:30:00Z', '2026-12-16T00:30:00Z'], 'l4h02': ['2026-12-16T00:10:00Z', '2026-12-16T02:10:00Z'], 'fewm': ['2026-12-16T00:10:00Z', '2026-12-16T02:10:00Z']}；预期原日事件：{'candidate': ['2026-12-16T00:01:00Z'], 'l4h02': [], 'fewm': [], 'SMA': []}。SMA仍用真实98日背景，Dec17_00:01需真实99日及原前缀，未知authority留空。C下一跨Dec16午夜，先取得真实Dec15日线与原上下文及闭合下一分钟参考；69已准入但尚未在C入账，须按自己held q只计一次。L4/FEWM下一段为mark，没有重复午夜决策。

任何新实际资金费来源先保留最早GET、精确NS/rate/mark，再在自己的reserve前准入；已知来源不得因查询重复计款。原1h资金费可得约束保持，刚结算未成熟费率不得用于00:01信号。本轮后续只作只读来源/日历查询，不提前计算下一窗口信号、现金流或交易。

实际失败阶段2；行政准备故障及所有HTTP失败见actual_failure_ledger.json与transport_failure_verification.json，原始响应和真实退出码保留。逐折负收益、全部结果、数据SHA、复现命令/stdout和必要源码保存，完成配置/窗口保持只读。

核验后仅无损压缩context和重复daily_NAV.csv，保留原字节SHA；完整账本/冻结规则/登记和核验必需证据不删。同一main锁内生成/检查只读监控并提交推送，不重部署网页或新增定时任务。重复历史不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明；正收益不代表稳定实盘盈利。

## 中断恢复和图形核验

原执行进程退出143发生于SMA已保存实际结果之后，仅补做只读审计及原reserve的finish；forward_saved_completion_verification.json核对原报告/状态/输入SHA不变，未重放模型或窗口。

原敏感性图和绑定导出源码原样保留。另用已保存指标绘制[清晰敏感性图](exports/sensitivity_readable.png)，六面板/33格已实际目视核验，没有新增回测。

旧模板绑定stdout仍含S22/68提示文字，本轮实际guard28和69份来源以冻结spec、source SHA及独立核验为准；绑定后未改源码。

## 只读监控和下一窗口实际查询

生成和检查均通过，汇总包含本轮4项真实研究结果；旧研究行和十策略账户保持。 没有新增策略回测、账户观察或交易，没有改冻结规则/本金，也没有网页重部署或新增定时任务。

下一窗口独立资金费查询状态为actual_public_lookup_complete；按各自窗口待记记录数为{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}。这些只是公开来源计数，没有提前计入下一窗口现金。源68本轮后C/L4/FEWM都已恰好各记6条；新源69仅L4/FEWM各6、C尚未覆盖。下一C午夜须先核对真实日线、原持仓与闭合执行参考，再按自己held q计源69一次；不得因重复查询而重记。

下一策略探索依据：本轮四条新完整路径均未达稳健门槛，26–28日邻域近期合格率明显下降；已完成或等价的配置不重跑。下轮先读完整登记与本轮负折，再预定不等价的新参数/资金分配或另一个方向；已有组件净值优先复用，变化的组件仍须独立spec、reserve和真实成本验证。不能把同一反复使用的历史再次叫未触碰测试集。
