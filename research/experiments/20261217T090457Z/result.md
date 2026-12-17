# BTC/ETH 缓存真实银行新组合 20261217T090457Z

本轮实际评估4配置/12成本场景，全部先reserve、再真实对齐原银行完整美元NAV、独立审计并finish。历史通过0、淘汰4；新原生组件1个、实际模拟3成本场景，旧组件没有重跑。完整登记及804份既往结论已读；初始16项缺结果为0。

最高本轮V10/S26，3倍成本391天净收益13.92760213%，连续完整OOS回撤3.35386410%；事前固定V10/S16不变。

## 完整规则、权重与数据

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in predeclared8,10,12 filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

真实8份缓存及33天背景；连续OOS 2025-10-19T00:01Z至2026-11-14T00:01Z，右界不含，共391天。13个完整30日折+1日尾折，近期40日8×5日，延伸21日5/5/5/6日，全部逐折负收益和完整采样NAV回撤留档。固定规则无训练标签，标签purge/embargo不适用；33天是初始背景。历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明。

## 三项验证

按时间walk-forward、双轴BTC V[8, 10, 12]×ETH S[16, 25, 26]、1/2/3倍成本均实际完成。原9格中旧6格只读，新3格计算；收益、整体回撤、Sharpe、Calmar和全部相邻边见CSV及热图。突变边4，边界最优3/12；仅局部诊断，不改网格或preset。完整旧等价0、新路径4；全成本四指标改善参考0，其中新路径0。

费用5bp估计+半价差1bp+滑点2bp，过去20完成日ADV/样本log波动相关平方根冲击、参与率≤.001，真实tick/lot/minnotional及终止平仓成本。实际历史资金费支出按成本倍增、收入不倍增。线性永续不借现货，独立抵押及小时不利mark保证金代理。缺历史L2/TCA、完整档位及小时内路径；历史资金费1h可得仍是假设。原银行成本已扣，不重复扣或缩放数量/NAV；不转账、再平衡、净额或交叉保证金。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 15000 | None | 26 | 1 | 16.64810141 | 3.62394364 | 2.30275887 | 4.26599832 | rejected |
| native | 15000 | None | 26 | 2 | 15.33363420 | 3.72077842 | 2.12594304 | 3.82842502 | rejected |
| native | 15000 | None | 26 | 3 | 14.01991304 | 3.81875809 | 1.94809749 | 3.41196636 | rejected |
| parent | 18750 | 8 | 26 | 1 | 16.33254308 | 3.26630518 | 2.47778509 | 4.64382123 | rejected |
| parent | 18750 | 8 | 26 | 2 | 15.06029365 | 3.31282884 | 2.28930869 | 4.22356440 | rejected |
| parent | 18750 | 8 | 26 | 3 | 13.78866602 | 3.35964886 | 2.09989800 | 3.81452509 | rejected |
| parent | 18750 | 10 | 26 | 1 | 16.45479977 | 3.26121446 | 2.49974520 | 4.68571396 | rejected |
| parent | 18750 | 10 | 26 | 2 | 15.19089003 | 3.30739623 | 2.31236698 | 4.26701872 | rejected |
| parent | 18750 | 10 | 26 | 3 | 13.92760213 | 3.35386410 | 2.12402799 | 3.85944315 | rejected |
| parent | 18750 | 12 | 26 | 1 | 16.27740191 | 3.26121446 | 2.47547652 | 4.63544408 | rejected |
| parent | 18750 | 12 | 26 | 2 | 15.01472425 | 3.30739623 | 2.28809173 | 4.21775928 | rejected |
| parent | 18750 | 12 | 26 | 3 | 13.75266249 | 3.35386410 | 2.09974891 | 3.81116891 | rejected |

失败判据：{'native_ETH_EWMAS26_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs'], 'parent_BTC_EntryVW8_E00075_ETH_EWMAS26_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW10_E00075_ETH_EWMAS26_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct'], 'parent_BTC_EntryVW12_E00075_ETH_EWMAS26_FundingM2Age48_N875_3500_C18750_raw1_1_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct']}。

## 准入错误、预登记恢复与计算次数

ETH26第一次实际尝试在既有参数准入列表中被阻止，没有完成的回测报告；4项均finish为blocked/result_available=false。模拟器与独立策略审计器只增加S26准入，两个模块其余AST完全一致，8个原核算模块逐字节不变；完整旧源码、绑定与原始哈希见attempts/guard26_no_result和guard26_admission_verification.json。原规则、参数、权重、边界与失败判据未改。

重新绑定时的清单自引用又在市场加载前被拦截，4项再次finish为无结果blocked；只移除清单自身作为输入的错误，保留失败清单与原源码，再成功reserve后才实际计算。每个研究指纹6条历史事件：reserved/blocked/reserved/blocked/reserved/最终状态。实际完成回测1次，保留准入/绑定2次blocked尝试及空输出目录导致的计算前设置失败；空目录确认无文件后移除，以同一预登记继续，不把失败当收益结果，也不重算已完成模型。48条真实原始登记事件包含4项研究与12项账户观察，没有重复新增独立策略数。

## 四个原冻结账户实际续接

现货完整98日与原97日前缀、闭合分钟重叠均核对；SMA实际执行Dec16_00:01原日决策。原Float SMA65/±1%/raw75:25/10bp现金数量、全部历史成本与完整NAV前缀保留，不重开本金或强制末端平仓。验证模板的simulate函数AST逐字一致；SMA_daily_kernel_identity.json与独立审计保留。

永续3账户各用自己的原state/normalizer/reserve/advance/账本；只共享真实公开行情。68份首见资金费保留原NS/rate/mark/SHA及最早GET时间，源68为1797350400002000000ns（Dec15_16:00:00.002），原始最早BTC/ETH捕获UTC仍为02:17:13.906238Z/02:17:15.054056Z。C窗口截止14:30不覆盖，L4/FEWM各覆盖一次，各6条资产/成本记录；严格按各自原signed units计算，支出按1/2/3倍压力、收入不放大，零金额记录也保留。完整链按(kind,NS,asset,cost)去重，原67份及新68只在本账户覆盖时计款，不复制别人的现金流。

- SMA：['2026-12-15T22:30:00Z', '2026-12-16T00:30:00Z']；新增日事件1/资金费记录0/成交0；1/2/3倍累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，完整保存NAV回撤{'1': 9.864766427455752, '2': 9.893284426760296, '3': 9.921788867711822}%。
- candidate：['2026-12-15T12:30:00Z', '2026-12-15T14:30:00Z']；新增日事件0/资金费记录0/成交0；1/2/3倍累计净收益{'1': 3.698832520718298, '2': 3.5951464936683664, '3': 3.4915047247184194}%，完整保存NAV回撤{'1': 1.5748178932852186, '2': 1.5764823346629209, '3': 1.5781504711631422}%。
- l4h02：['2026-12-15T14:10:00Z', '2026-12-15T16:10:00Z']；新增日事件0/资金费记录6/成交0；1/2/3倍累计净收益{'1': 3.0593473691147954, '2': 2.9478173455890877, '3': 2.8362138786633517}%，完整保存NAV回撤{'1': 1.5494046204076017, '2': 1.550234820150187, '3': 1.5510691520466247}%。
- fewm：['2026-12-15T14:10:00Z', '2026-12-15T16:10:00Z']；新增日事件0/资金费记录6/成交0；1/2/3倍累计净收益{'1': 2.102809951494411, '2': 2.059974082721183, '3': 2.017134729361292}%，完整保存NAV回撤{'1': 1.2316407750690872, '2': 1.2319198364913797, '3': 1.2321989770776254}%。

此前12项blocked的同一未推进经济窗口均已实际恢复，旧false记录保留，逐项关联新真实报告、原始前态SHA和完全相同窗口；不是重放完成窗口。12项实际账户观察仍不足180天/六折，rejected表示原长期资格未成熟，不取消原2027-03-31计划。这些是延迟shadow行情重建，不能充当N01–N10真实报价模拟收益，未下真实订单。

## 下一窗口与证据收尾

下一SMA窗口Dec16_00:30至02:30，只增加闭合分钟mark，沿用本轮真实98日背景，下个原日决策Dec17_00:01；未来那一日决策需要真实99日及98日前缀，未知99来源保持空。C下一窗口Dec15_14:30至16:30将覆盖已准入源68；L4/FEWM下一窗口16:10至18:10已计过该源，不重复。下一资金费总数必须由本轮之后的独立只读查询确认，不把旧预期当新查询或把缺页补零；next_research_state保存完整首见来源和各自已计次数。

阶段失败4，预处理错误与HTTP失败均完整保存在actual_failure_ledger.json、administrative_preparation_failures.json、command_receipts及原始响应；成功、负收益折和无结果失败不丢弃。实际复现命令与环境见reproduction_commands.json、environment_versions.json；只有隔离复现副本才能恢复原登记/同SHA数据再次计算，生产中已完成配置只读。

context与重复daily_NAV.csv经核验后无损gzip，原字节SHA保留；全部账户账本、冻结规则、登记、完整结果与核验必要证据保留。只读监控在登记和检查后同main提交推送；不新造交易、不重新部署网页、不增加定时任务。历史反复使用，DSR/PBO及独立未来显著性未证明，正收益回测不代表稳定实盘盈利。

汇总失败计数说明：上文阶段数只计已生成内层command_receipts的失败；完整外层非零阶段为['evaluate', 'guard_units', 'admission_evaluate', 'final_evaluate', 'collect_resume']。guard_units在分派前退出，外层原始回执和源码仍保留。

## 只读监控与下一窗口实际查询

生成与检查均通过，汇总包含本轮4项真实研究结果；旧研究行和十策略账户保持。 没有新增回测、账户观察、成交、冻结规则/本金修改、网页部署或定时任务。

实际下一窗口资金费查询状态：actual_public_lookup_complete；各自待记记录数为{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}。这些只是未来原账户自己窗口的公开来源计数，没有计入本轮现金或重放已完成窗口；源68首次捕获证据及本轮C0/L4_6/FEWM6已计次数保持。
