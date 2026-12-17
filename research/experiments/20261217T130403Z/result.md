# BTC/ETH 缓存真实银行新组合 20261217T130403Z

本轮实际评估4配置/12成本场景，全部先reserve、再真实对齐原银行完整美元NAV、独立审计并finish。历史通过3、淘汰1；新原生组件1个、实际模拟3成本场景，旧组件没有重跑。完整登记及806份既往结论已读；初始16项缺结果为0。

最高本轮V10/S24，3倍成本391天净收益15.07669772%，连续完整OOS回撤3.04849599%；事前固定V10/S16不变。

## 完整规则、权重与数据

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in predeclared8,10,12 filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

真实8份缓存及33天背景；连续OOS 2025-10-19T00:01Z至2026-11-14T00:01Z，右界不含，共391天。13个完整30日折+1日尾折，近期40日8×5日，延伸21日5/5/5/6日，全部逐折负收益和完整采样NAV回撤留档。固定规则无训练标签，标签purge/embargo不适用；33天是初始背景。历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明。

## 三项验证

按时间walk-forward、双轴BTC V[8, 10, 12]×ETH S[16, 23, 24, 25, 26, 27]、1/2/3倍成本均实际完成。本轮18格中旧15格只读，新3格计算；收益、整体回撤、Sharpe、Calmar和全部相邻边见CSV及热图。突变边4，边界最优3/12；仅局部诊断，不改网格或preset。完整旧等价4、新路径0；全成本四指标改善参考0，其中新路径0。

费用5bp估计+半价差1bp+滑点2bp，过去20完成日ADV/样本log波动相关平方根冲击、参与率≤.001，真实tick/lot/minnotional及终止平仓成本。实际历史资金费支出按成本倍增、收入不倍增。线性永续不借现货，独立抵押及小时不利mark保证金代理。缺历史L2/TCA、完整档位及小时内路径；历史资金费1h可得仍是假设。原银行成本已扣，不重复扣或缩放数量/NAV；不转账、再平衡、净额或交叉保证金。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 15000 | None | 24 | 1 | 17.86561572 | 3.62315095 | 2.64148837 | 4.57732076 | rejected |
| native | 15000 | None | 24 | 2 | 16.66069365 | 3.71847062 | 2.47097378 | 4.16068168 | rejected |
| native | 15000 | None | 24 | 3 | 15.45628253 | 3.81484664 | 2.29881180 | 3.76374996 | rejected |
| parent | 18750 | 8 | 24 | 1 | 17.30655452 | 2.99942977 | 2.82265038 | 5.35702825 | passed |
| parent | 18750 | 8 | 24 | 2 | 16.12194121 | 3.02572474 | 2.63674623 | 4.94873033 | passed |
| parent | 18750 | 8 | 24 | 3 | 14.93776161 | 3.05234969 | 2.44929457 | 4.54686431 | passed |
| parent | 18750 | 10 | 24 | 1 | 17.42881121 | 2.99613847 | 2.84688371 | 5.40060095 | passed |
| parent | 18750 | 10 | 24 | 2 | 16.25253759 | 3.02215616 | 2.66221426 | 4.99451284 | passed |
| parent | 18750 | 10 | 24 | 3 | 15.07669772 | 3.04849599 | 2.47596953 | 4.59476312 | passed |
| parent | 18750 | 12 | 24 | 1 | 17.25141336 | 3.00091661 | 2.82118188 | 5.33740196 | passed |
| parent | 18750 | 12 | 24 | 2 | 16.07637181 | 3.02697191 | 2.63647892 | 4.93277676 | passed |
| parent | 18750 | 12 | 24 | 3 | 14.90175808 | 3.05334992 | 2.45020288 | 4.53446875 | passed |

ETH24与对应ETH25的完整1/2/3倍成本NAV哈希全部相同（组件及3组合共4条），不是只有期末收益巧合；S24_S25_saved_path_equality.json逐项核对。配置参数确实不同并已实际独立reserve/计算/finish，但没有新增独立收益路径，不把相同历史轨迹计作新alpha。

实际失败判据：{'native_ETH_EWMAS24_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']}。

## ETH24准入、完整邻域和原账户

预登记前只在模拟器与独立策略审计器的S准入列表新增24，两个模块其余AST完全一致，8个原核算模块逐字节不变；guard24_admission_verification.json及source_copy_inventory.json保留原源码SHA、当前SHA和核验。完整参数、权重、成本、边界和失败判据未改，原冻结账户源码也未改；33天背景足够24日窗口及5日斜率滞后。

本轮BTC8/10/12×ETH16/23/24/25/26/27共18格，9个原生网格点。旧15格只读复用；保留失败26/27，也保留23/25附近的真实对照，不按本轮收益删点。计数字段在首次reserve前已由实际数组长度派生，grid_cardinality_verification.json核对18/9与冻结值一致。

SMA沿用真实98日背景，仅追加120个闭合分钟mark；Dec16_00:01日决策已在更早轮完成，本轮无新日决策/成交。原Float SMA65/±1%/raw75:25/10bp、现金/数量/desired、成本、历史成交及完整NAV前缀保持，不重开本金或强制平仓。

68份首见资金费保留原NS/rate/mark/SHA及最早真实捕获UTC。源68在上轮后C/L4/FEWM都已按各自asset/cost恰好各记6条；本轮实际完整查询和原normalizer确认三账户新资金费均0，未重复计款。完整链按(kind,NS,asset,cost)查重，所有原持仓/现金从自己的实际前态连续继承，不复制别人的账本。

- SMA：['2026-12-16T02:30:00Z', '2026-12-16T04:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，完整保存NAV回撤{'1': 9.864766427455752, '2': 9.893284426760296, '3': 9.921788867711822}%。
- candidate：['2026-12-15T16:30:00Z', '2026-12-15T18:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.6861829533767487, '2': 3.582496926326817, '3': 3.47885515737687}%，完整保存NAV回撤{'1': 1.5748178932852186, '2': 1.5764823346629209, '3': 1.5781504711631422}%。
- l4h02：['2026-12-15T18:10:00Z', '2026-12-15T20:10:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.0471613691148036, '2': 2.9356313455890737, '3': 2.8240278786633377}%，完整保存NAV回撤{'1': 1.5494046204076017, '2': 1.550234820150187, '3': 1.5510691520466247}%。
- fewm：['2026-12-15T18:10:00Z', '2026-12-15T20:10:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 2.083312351494415, '2': 2.0404764827211874, '3': 1.997637129361296}%，完整保存NAV回撤{'1': 1.2316407750690872, '2': 1.2319198364913797, '3': 1.2321989770776254}%。

四账户12项实际部分观察仍不足180天/六折，rejected只表示长期资格未成熟，不取消原冻结计划。这些是延迟shadow真实历史行情重建，不是N01–N10真实报价模拟收益；未下真实订单。过去blocked观察的实际恢复链保持在原报告，本轮仅推进新窗口，没有重放完成窗口。

## 下一窗口、失败与复现

下一SMA窗口Dec16_04:30至06:30继续使用真实98日背景，仅追加mark，下个日决策Dec17_00:01才需真实99日及98日前缀，未知来源留空。C下一窗口Dec15_18:30至20:30，L4/FEWM下一窗口20:10至22:10；新资金费计数须用独立只读完整查询确认，缺失时保持未知，不补零、不提前计算下一窗口。

本轮实际失败阶段0；所有实际成功/失败回执、原始GET、登记、逐折负收益及必要源码保留。复现命令、stdout、软件环境和数据SHA见reproduction_commands.json、command_receipts、environment_versions.json与data_hashes.json；生产中已完成配置/窗口只读，不能重跑。

核验后仅无损压缩context及重复daily_NAV.csv并保留原字节SHA；完整账户账本、冻结规则、登记和结果证据保留。登记和检查后在同一main锁内生成只读监控并推送，不新造交易、不重部署网页、不创建重复定时任务。历史已反复开发使用，不是未触碰最终测试集；DSR/PBO及独立未来显著性未证明，正收益回测不代表稳定实盘盈利。

汇总之后环境版本JSON的时间戳被重复写入，首次最终检查因哈希不符拒绝；两次版本均保留，并以预绑定SHA256匹配证明恢复了原始字节。未改绑定哈希、任何金融源码、参数、收益、登记或账本；只读检查重新通过。失败检查原日志、原检查源码及恢复证明保留。

## 只读监控和下一窗口实际查询

生成和检查均通过，汇总包含本轮4项真实研究结果；旧研究行和十策略账户保持。 没有新增策略回测、账户观察或交易，没有改冻结规则/本金，也没有网页重部署或新增定时任务。

下一窗口独立资金费查询状态为actual_public_lookup_complete；按各自窗口待记记录数为{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}。这些只是公开来源计数，没有提前计入下一窗口现金。源68本轮后C/L4/FEWM都已恰好各记6条；不得因再查询到同一来源而重记。
