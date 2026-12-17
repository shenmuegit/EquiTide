# BTC/ETH 缓存真实银行新组合 20261217T150728Z

本轮实际评估4配置/12成本场景，全部先reserve、再真实对齐原银行完整美元NAV、独立审计并finish。历史通过3、淘汰1；新原生组件1个、实际模拟3成本场景，旧组件没有重跑。完整登记及807份既往结论已读；初始16项缺结果为0。

最高本轮V10/S22，3倍成本391天净收益15.03306382%，连续完整OOS回撤3.00771105%；事前固定V10/S16不变。

## 完整规则、权重与数据

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in predeclared8,10,12 filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

真实8份缓存及33天背景；连续OOS 2025-10-19T00:01Z至2026-11-14T00:01Z，右界不含，共391天。13个完整30日折+1日尾折，近期40日8×5日，延伸21日5/5/5/6日，全部逐折负收益和完整采样NAV回撤留档。固定规则无训练标签，标签purge/embargo不适用；33天是初始背景。历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明。

## 三项验证

按时间walk-forward、双轴BTC V[8, 10, 12]×ETH S[16, 20, 21, 22, 23, 24, 25, 26, 27]、1/2/3倍成本均实际完成。本轮27格中旧24格只读，新3格计算；收益、整体回撤、Sharpe、Calmar和全部相邻边见CSV及热图。突变边9，边界最优0/12；仅局部诊断，不改网格或preset。完整旧等价4、新路径0；全成本四指标改善参考3，其中新路径0。

费用5bp估计+半价差1bp+滑点2bp，过去20完成日ADV/样本log波动相关平方根冲击、参与率≤.001，真实tick/lot/minnotional及终止平仓成本。实际历史资金费支出按成本倍增、收入不倍增。线性永续不借现货，独立抵押及小时不利mark保证金代理。缺历史L2/TCA、完整档位及小时内路径；历史资金费1h可得仍是假设。原银行成本已扣，不重复扣或缩放数量/NAV；不转账、再平衡、净额或交叉保证金。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 15000 | None | 22 | 1 | 17.80669484 | 3.56070381 | 2.66361243 | 4.64231766 | rejected |
| native | 15000 | None | 22 | 2 | 16.60405935 | 3.65557671 | 2.49259236 | 4.21795072 | rejected |
| native | 15000 | None | 22 | 3 | 15.40174016 | 3.75156465 | 2.31964446 | 3.81379457 | rejected |
| parent | 18750 | 8 | 22 | 1 | 17.25941782 | 2.95772092 | 2.87778440 | 5.41785117 | passed |
| parent | 18750 | 8 | 22 | 2 | 16.07663378 | 2.98441707 | 2.68897217 | 5.00319442 | passed |
| parent | 18750 | 8 | 22 | 3 | 14.89412771 | 3.01146226 | 2.49833242 | 4.59519699 | passed |
| parent | 18750 | 10 | 22 | 1 | 17.38167451 | 2.95452046 | 2.90269429 | 5.46193983 | passed |
| parent | 18750 | 10 | 22 | 2 | 16.20723016 | 2.98094522 | 2.71514606 | 5.04951379 | passed |
| parent | 18750 | 10 | 22 | 3 | 15.03306382 | 3.00771105 | 2.52574178 | 4.64365174 | passed |
| parent | 18750 | 12 | 22 | 1 | 17.20427666 | 2.95916668 | 2.87669420 | 5.39799216 | passed |
| parent | 18750 | 12 | 22 | 2 | 16.03106437 | 2.98563042 | 2.68908605 | 4.98705352 | passed |
| parent | 18750 | 12 | 22 | 3 | 14.85812418 | 3.01243586 | 2.49962400 | 4.58265736 | passed |

实际失败判据：{'native_ETH_EWMAS22_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']}。

## ETH22准入与完整既往邻域

预登记前只在模拟器和独立策略审计器的S准入列表新增22；其余模块AST完全一致，8个原核算模块逐字节不变。guard22_admission_verification.json记录原源码、当前源码SHA与唯一准入变更。成本、资金、权重、完整规则与失败判据未改，原冻结账户源码未改；33天真实背景足够22日窗口及5日滞后。

本轮BTC8/10/12×ETH16/20/21/22/23/24/25/26/27共27个组合格、12个原生网格点；旧24格只读，新3格实际计算，另补1个ETH22组件。保留已通过与已失败的既往对照，不按本轮收益删点；计数在首次reserve前由数组长度派生，grid_cardinality_verification.json核对27/12一致。

源组件有正收益不等于通过全部稳健门槛，组合通过也不改源组件的原结论。完整三档NAV路径与全部既往同资本/同目标银行比较，完全相同的旧路径单独标记，不计新增独立alpha；新参数仍逐项reserve、实际计算并finish。

## 原冻结账户续接和UTC午夜交接

SMA只复用真实98日背景，追加120闭合分钟mark，无日决策或成交；原Float SMA65/±1%/raw75:25/10bp、现金/数量/desired、成本/成交和完整NAV前缀保持，不重开本金、不强制末端平仓。三永续账户各用自己的前态、normalizer、reserve与账本，只共享真实公开行情，不复制别人的现金流或仓位。

68份已准入资金费首见来源保留准确NS/rate/mark/SHA与原首次捕获UTC；各自资产/成本场景均已计过源68。本轮完整查询与原normalizer确认三永续新增资金费都为0；全链按(kind,NS,asset,cost)查重，没有因再次查询到旧来源而重复计款。

- SMA：['2026-12-16T04:30:00Z', '2026-12-16T06:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，完整保存NAV回撤{'1': 9.864766427455752, '2': 9.893284426760296, '3': 9.921788867711822}%。
- candidate：['2026-12-15T18:30:00Z', '2026-12-15T20:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.688456953376762, '2': 3.584770926326808, '3': 3.481129157376883}%，完整保存NAV回撤{'1': 1.5748178932852186, '2': 1.5764823346629209, '3': 1.5781504711631422}%。
- l4h02：['2026-12-15T20:10:00Z', '2026-12-15T22:10:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.053698369114799, '2': 2.9421683455890912, '3': 2.8305648786633553}%，完整保存NAV回撤{'1': 1.5494046204076017, '2': 1.550234820150187, '3': 1.5510691520466247}%。
- fewm：['2026-12-15T20:10:00Z', '2026-12-15T22:10:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 2.0937715514944166, '2': 2.050935682721189, '3': 2.0080963293612974}%，完整保存NAV回撤{'1': 1.2316407750690872, '2': 1.2319198364913797, '3': 1.2321989770776254}%。

四账户12项实际部分观察仍不足180天/六折，rejected只表示长期资格未成熟，不取消冻结计划。这些是延迟shadow真实历史行情重建，不是N01–N10真实报价模拟收益，未下真实订单。以前blocked观察已有真实恢复链，本轮仅处理新窗口，不重放完成窗口。

下一SMA窗口Dec16_06:30至08:30仍只追加mark，沿用真实98日背景；Dec17_00:01才需真实99日和98日前缀，未知来源留空。C下一窗口Dec15_20:30至22:30，不含其日决策。L4/FEWM下一窗口Dec15_22:10至Dec16_00:10，会跨原Dec16_00:01日决策：必须先取得真实新完成日线、原上下文重叠与闭合的下一分钟执行参考，保留冻结信号/数量/成本合同后再reserve。

下一午夜若有新的真实资金费结算，先比对所有保留来源以保存最早GET和精确NS/rate/mark，再在下一次自己的reserve前准入；以各自原held q在结算点入账，再按冻结日信号处理。原1h资金费可得约束仍适用，刚结算但未成熟的费率不得用于00:01信号。本轮只作只读来源/日历查询，没有提前计算下一窗口信号、目标仓位、现金流或交易。

本轮实际失败阶段0。原始成功/失败GET、实际登记、逐折负收益、完整结果及必要源码全部保留。复现命令/stdout/环境与数据SHA见reproduction_commands.json、command_receipts、environment_versions.json和data_hashes.json；生产中的完成配置/经济窗口只读。

核验后仅无损压缩context和重复daily_NAV.csv，保留原字节SHA；完整账户账本、冻结规则、登记和核验必要证据不删。完成登记/检查后在同一main锁内生成只读监控并推送，不新造交易、不重部署网页、不增加定时任务。该历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明；正收益回测不代表稳定实盘盈利。

## 只读监控和下一窗口实际查询

生成和检查均通过，汇总包含本轮4项真实研究结果；旧研究行和十策略账户保持。 没有新增策略回测、账户观察或交易，没有改冻结规则/本金，也没有网页重部署或新增定时任务。

下一窗口独立资金费查询状态为actual_public_lookup_complete；按各自窗口待记记录数为{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}。这些只是公开来源计数，没有提前计入下一窗口现金。源68本轮后C/L4/FEWM都已恰好各记6条；不得因再查询到同一来源而重记。
