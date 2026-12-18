# BTC/ETH BTC入场波动窗口研究 20261218T011328Z

本轮实际评估7配置/21成本场景，先spec/reserve、再计算和独立审计、最后finish。历史通过4、淘汰3；新增原生组件1个、组合6个，已完成组件不重跑。完整登记及812份结论已读，初始16项缺实际结果0。

本轮较高组合V13/S24，三倍成本391天净收益14.77654167%，连续完整OOS回撤3.05683371%。旧预设V10/S16不变。

## 完整规则、权重与来源

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in the frozen predeclared BTC-axis values filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

原始whole-bank权重[1,1]不归一化；BTC本金3750/目标875、ETH本金15000/目标3500，组合本金18750，资本20:80、初始目标占组合23.3333%。组件真实美元NAV/数量/冲击/资金费原值使用，不线性缩放、不转账、不再平衡、不净额或交叉保证金。变化的BTC参数组件按自己的资金规模重新实算。

九个核算模块及独立策略审计器逐字节保持；现有BTC入场V准入范围支持本轮预定窗口，不改冻结账户规则或成本公式。existing_domain_verification.json和source_copy_inventory.json给出SHA证明。33个真实背景日足够BTC ROC29/确认5及全部已完成ETH窗口；无训练标签，purge不适用，原33日背景保持。

真实8份缓存的连续OOS为2025-10-19T00:01Z至2026-11-14T00:01Z（右界不含）共391天，13×30日+1日尾折；近期40日8×5日、延伸21日5/5/5/6日，逐折负收益、连续NAV和全路径回撤留档。该历史反复使用，不是未触碰最终测试集；DSR/PBO和独立未来显著性未证明。

## 三项验证

Walk-forward、双轴BTC V[10, 12, 13]×ETH S[16, 20, 24, 26, 27, 28]、1/2/3倍成本均实际完成。18个组合格/9原生格中，旧12组合格只读，实际新6格；保留26/27/28失败邻域，不按本轮收益删点。所有变体净收益、整体回撤、Sharpe、Calmar、4条突变边及边界诊断见CSV和敏感性图。

完整旧目录对照：旧路径等价0、新完整三档路径7；四指标全成本联合改善1，其中新增路径改善1。新路径不等于统计独立alpha，局部平台不等于全局或未来稳健。

手续费5bp估计+半价差1bp+滑点2bp，加严格过去20个完成日ADV/样本log波动和成交量相关平方根冲击，参与率≤.001；真实tick/lot/minnotional、终止平仓成本，资金费支出1/2/3倍、收入不放大。线性永续用独立现金抵押，不借现货；原小时不利mark保证金代理保持。缺历史L2/TCA、完整档位和小时内路径；历史资金费1h可得仍是假设。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 3750 | 13 | None | 1 | 14.26112615 | 4.69411555 | 1.59839630 | 2.82325301 | passed |
| native | 3750 | 13 | None | 2 | 13.15928995 | 4.88770692 | 1.47909337 | 2.50278049 | passed |
| native | 3750 | 13 | None | 3 | 12.05757827 | 5.08167735 | 1.35945961 | 2.20645532 | passed |
| parent | 18750 | 13 | 16 | 1 | 15.96694684 | 2.97756178 | 2.69589068 | 4.98066325 | passed |
| parent | 18750 | 13 | 16 | 2 | 14.80730915 | 3.00482776 | 2.50713303 | 4.57861839 | passed |
| parent | 18750 | 13 | 16 | 3 | 13.64800755 | 3.03245588 | 2.31682541 | 4.18316963 | passed |
| parent | 18750 | 13 | 20 | 1 | 17.09758110 | 2.96196819 | 2.85136319 | 5.35961217 | passed |
| parent | 18750 | 13 | 20 | 2 | 15.91510547 | 2.98872245 | 2.66257457 | 4.94603039 | passed |
| parent | 18750 | 13 | 20 | 3 | 14.73290778 | 3.01582686 | 2.47195998 | 4.53909975 | passed |
| parent | 18750 | 13 | 24 | 1 | 17.14471780 | 3.00379776 | 2.79659860 | 5.29947230 | passed |
| parent | 18750 | 13 | 24 | 2 | 15.96041291 | 3.03015021 | 2.61074089 | 4.89223036 | passed |
| parent | 18750 | 13 | 24 | 3 | 14.77654167 | 3.05683371 | 2.42333659 | 4.49141223 | passed |
| parent | 18750 | 13 | 26 | 1 | 16.17070636 | 3.26630518 | 2.45370575 | 4.59802944 | rejected |
| parent | 18750 | 13 | 26 | 2 | 14.89876535 | 3.31282884 | 2.26528292 | 4.17846874 | rejected |
| parent | 18750 | 13 | 26 | 3 | 13.62744608 | 3.35964886 | 2.07592596 | 3.77010995 | rejected |
| parent | 18750 | 13 | 27 | 1 | 16.77221642 | 3.26630518 | 2.52906161 | 4.76820569 | rejected |
| parent | 18750 | 13 | 27 | 2 | 15.46079174 | 3.31282884 | 2.33628583 | 4.33535777 | rejected |
| parent | 18750 | 13 | 27 | 3 | 14.15009003 | 3.35964886 | 2.14249710 | 3.91408008 | rejected |
| parent | 18750 | 13 | 28 | 1 | 16.27607445 | 3.26630518 | 2.46915408 | 4.62784389 | rejected |
| parent | 18750 | 13 | 28 | 2 | 14.99919667 | 3.31282884 | 2.28062425 | 4.20650777 | rejected |
| parent | 18750 | 13 | 28 | 3 | 13.72294728 | 3.35964886 | 2.09107567 | 3.79642047 | rejected |

实际未通过判据：{'parent_BTC_EntryVW13_E00075_ETH_EWMAS26_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW13_E00075_ETH_EWMAS27_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW13_E00075_ETH_EWMAS28_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct']}。

## 原冻结账户续接

SMA只追加120个闭合分钟mark，真实98日背景及Float SMA65/±1%/raw75:25/10bp、现金/数量/desired和成本前缀保持。L4/FEWM本段按各自原held q结算源70并各保留6条真实资金费记录，同时追加自己的mark；不重复午夜决策或源69资金费。C本段也只按自己的原仓位追加mark，不重复Dec16午夜日决策或源69资金费。各币种/成本场景除本段自己的源70资金费现金变动外，数量、desired、成交和费用保持，不复制别人的仓位或现金流。

69份既有来源及新增第70份首见来源的原rate/mark/NS、首次实际捕获UTC、原始响应SHA保持；源69已经准入不重复；源70以原首次GET时间和原始SHA在本轮reserve前准入。本轮没有新的原日事件，不补造或重算已完成日线/成交。自己的闭合分钟数据及原参考bar重叠在reserve前核对；原可得时间和成本合同保持。
- SMA：['2026-12-16T14:30:00Z', '2026-12-16T16:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，完整保存NAV回撤{'1': 9.864766427455752, '2': 9.893284426760296, '3': 9.921788867711822}%。
- candidate：['2026-12-16T04:30:00Z', '2026-12-16T06:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.746376641776772, '2': 3.642690614726818, '3': 3.539048845776871}%，完整保存NAV回撤{'1': 1.5748178932852186, '2': 1.5764823346629209, '3': 1.5781504711631422}%。
- l4h02：['2026-12-16T06:10:00Z', '2026-12-16T08:10:00Z']；新增日事件0/资金费记录6/成交0；1/2/3倍累计净收益{'1': 3.076037565189216, '2': 2.964507541663486, '3': 2.85290407473775}%，完整保存NAV回撤{'1': 1.5494046204076017, '2': 1.550234820150187, '3': 1.5510691520466247}%。
- fewm：['2026-12-16T06:10:00Z', '2026-12-16T08:10:00Z']；新增日事件0/资金费记录6/成交0；1/2/3倍累计净收益{'1': 2.129514265213439, '2': 2.0866783964402336, '3': 2.04383904308032}%，完整保存NAV回撤{'1': 1.2316407750690872, '2': 1.2319198364913797, '3': 1.2321989770776254}%。

四账户12项实际部分观察未达180天/六折资格，rejected不取消长期冻结计划。这些是延迟shadow真实历史行情重建，不是N01–N10真实报价模拟收益；没有真实订单，没有重放完成窗口或重开本金。

下一窗口：{'SMA': ['2026-12-16T16:30:00Z', '2026-12-16T18:30:00Z'], 'candidate': ['2026-12-16T06:30:00Z', '2026-12-16T08:30:00Z'], 'l4h02': ['2026-12-16T08:10:00Z', '2026-12-16T10:10:00Z'], 'fewm': ['2026-12-16T08:10:00Z', '2026-12-16T10:10:00Z']}，原日事件：{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}。源69已在C/L4/FEWM各计6条，源70当前C0/L4与FEWM各6条；下段C须在自己的窗口结算源70，L4/FEWM不得重复。SMA仍用98日，Dec17_00:01前须取得真实99日并核对原前缀，未知authority留空。后续实际资金费查询只存来源/日历，不提前计算下一段信号或现金流。

输入准备源码拼接曾出现一次 AssertionError（实际退出码1），发生在该准备程序首次GET、reserve及策略/账户计算之前；修正后真实输入采集成功。失败源码组装记录见 input_assembly_failure.json，失败和修正均保留。

一次元数据补充链接误写入已绑定管理文件，已按原SHA精确恢复；补充证据独立保存，行情/spec/报告/核算源码未改，无回测或已完成窗口重放。

实际失败阶段0；成功/失败GET、命令真实退出码、全部负折、数据SHA、spec和复现源码留档。下一研究先读完整登记，只选择不等价的新配置，旧组件优先复用，参数变化重新reserve和实算，不从当前OOS改门槛。

完成核验后只无损压缩可重建context和重复CSV，保留完整账户账本、冻结规则、登记和必要证据。同一main排他锁内生成/检查只读监控并提交推送，不重部署网页、不新增定时任务。正收益回测不能称稳定实盘盈利。

## 只读监控和下一窗口实际查询

生成和检查均通过，汇总包含本轮全部真实研究结果；旧研究行和十策略账户保持。 没有新增策略回测、账户观察或交易，没有改冻结规则/本金，也没有网页重部署或新增定时任务。

下一窗口独立资金费查询状态为actual_public_lookup_complete；按各自窗口待记记录数为{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}。这些只是公开来源计数，没有提前计入下一窗口现金。源68和源69本轮后C/L4/FEWM均已各记6条；新增源70本轮C0/L4与FEWM各6条，下轮C须在自己覆盖的窗口按原held q计款；下一窗口不得重复旧日决策或旧资金费；若只读查询发现新结算，须在下轮自己的reserve前准入，并按自己的held q计款，本轮不提前入账。BTC13当前新配置仍只用于历史研究，不改原冻结账户。
