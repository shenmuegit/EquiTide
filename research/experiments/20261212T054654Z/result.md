# ETH 资金费预算比例与 fastROC 验证

本轮预定预算比例R[.00625,.0075,.00875] × fastROC L[4,5,6]九格，代表R.00625/L4在看本轮收益前固定。上一轮波动窗口8/9/10多数沿用旧净值，本轮直接改变carry容忍比例，检验成熟实际资金费过滤的行为与费用差异；不预设单调收益，不按本轮结果换代表、扩网格或改门槛。完整读取54054条事件/26872个ID、743份完整既往结论；初始16配置缺实际结果0。旧完整真实配置只读，新配置逐项reserve/finish。

固定预算样本logvol窗口VW8、EWM16 beta15/17 lag5/rawstrength.0075、H.02/exit.00875（0.875%）、entrysamplelogvol6cap.05625、成熟过去M4结算age36/minlag1h。预算min(.0002,R*过去8个完整日收益的样本logvol*最近合格实际资金费间隔小时/24)，不用未来费率、不推断固定8h。ROC仅取i-1和i-1-L：ROC>H空、ROC<-H多，入场优先；否则原多仅ROC<exit保留，原空仅ROC>-exit保留，等号退出。趋势、波动、成熟资金费仅筛选新或反向入场，同向保留。有限归一EWM比值的rawstrength.0075不按lag归一化。BTC29H.03/exit.005/confirm5H.0025/entryVW10cap.0275不变；九个钱算模块字节不变。

独立银行3750/15000，总18750USDT，初始20:80；目标875/3500，总4375占初始23.3333%。raw wholebank权重[1,1]原值保留，不归一化、不缩放旧数量/NAV，不转账、再平衡、跨保证金或采用到原冻结账户。全局旧中心lag3/exit.0075/VW9/R.0075/L5；同ROC匹配对照则是当前固定lag5/exit.00875/VW8下的R.0075，两种比较不能混作孤立R效应。

- native_ETH_JointFundingR0.00625_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N3500_391d：rejected；1/2/3倍收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingR0.00625_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N3500_391d：rejected；1/2/3倍收益=[16.10044430203541, 15.09586315908602, 14.091589011670003]%；整体DD3=4.66394501%；完整正月折11/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingR0.00625_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N3500_391d：rejected；1/2/3倍收益=[7.965800293179948, 7.15633150876156, 6.347404099743148]%；整体DD3=7.27684018%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingR0.00875_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N3500_391d：rejected；1/2/3倍收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingR0.00875_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N3500_391d：rejected；1/2/3倍收益=[17.89865035649896, 16.78491011448482, 15.67148978690398]%；整体DD3=3.42519597%；完整正月折12/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingR0.00875_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N3500_391d：rejected；1/2/3倍收益=[9.499730966221897, 8.63972361451717, 7.780183540112429]%；整体DD3=7.18215048%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- parent_BTC29_H003_ETH_JointFundingR0.00625_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingR0.00625_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.9081222809607, 14.892549859215375, 13.87724798509673]%；整体DD3=4.42311973%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingR0.00625_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍收益=[9.400407073876327, 8.540924538955785, 7.681900055555246]%；整体DD3=5.04076744%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。
- parent_BTC29_H003_ETH_JointFundingR0.00875_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingR0.00875_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[17.346687124531535, 16.243787423534407, 15.141168605283916]%；整体DD3=3.33385908%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingR0.00875_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_VW8_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍收益=[10.627551612309905, 9.727638223560264, 8.828123607850657]%；整体DD3=4.98742814%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。

按时间walk-forward、两参数完整敏感性及1/2/3倍成本已实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01是反复使用开发历史：33日闭合背景、13×30日+1尾日，近期40日8×5、扩展21日5/5/5/6。无拟合或标签，信号仅用当时闭合价格/ADV/波动和成熟实际资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤计算完整连续OOS净值。逐折和全部变体收益/回撤/Sharpe/Calmar/交易/成本占比及持有现金基准保存report/exports。旧历史不能称未触碰最终测试集；多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过4、淘汰8，其中组合通过4。预定代表3倍成本收益13.48881243%，整体回撤3.26037616%。全局三档成本四指标升级0个。6个新组合形成5条完整三成本路径；预设对照范围旧NAV别名8、新有效路径4；追加完整前轮与既有对照范围旧匹配8、新路径4，并非全历史全局查重或独立alpha数量。同ROC中间资金费预算比例的6个匹配组有2个三档四指标局部改善，仅为同一开发历史的描述，不能代替资格门槛。九格3倍净正/Sharpe正点数分别9/9、9/9；边界和cliff保留，不把局部近期比例当整体通过率。

成本为单边手续费5bp假设、半价差1bp、滑点2bp、lot/tick/minnotional及滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力，收入不放大；独立抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位和小时内路径，不能称真实成交或完整清算证明。

原candidate窗口['2026-12-11T02:30:00Z', '2026-12-11T04:30:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': 3.6162692352368353, '2': 3.525174964576805, '3': 3.4340256277917813}。

原l4h02窗口['2026-12-11T04:10:00Z', '2026-12-11T06:10:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': 3.4143792288478414, '2': 3.320904001324698, '3': 3.2273621867015434}。

原fewm窗口['2026-12-11T04:10:00Z', '2026-12-11T06:10:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': 2.0266086372897396, '2': 1.983834419640873, '3': 1.9410567174052984}。

原SMA窗口['2026-12-11T02:30:00Z', '2026-12-11T04:30:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮四原账户仅增加闭合分钟mark，无新日决策、资金费或模拟成交；本金、现金、数量、desired、历史交易和成本连续，不重开首笔、不强制平仓、不复制其他账户金额、不采用研究参数。三永续原Dec11_00资金费及各自日决策均已各一次，原SMA当日决策亦已完成，不重复。54份最早来源的原NS/rate/mark、最早GET与文档UTC及原响应SHA均保持，Dec11_00实际NS1796947200000000000，BTC最早GET2026-12-11T22:07:07.248969Z、ETH22:07:08.291055Z、文档22:07:08.294692Z分别保留。真实SPOT93 exact92背景复用，full91/exact90/full89/full88/full87/full86/full85/full84逐项核对；所有当前reserve前已绑定每账户自己的完整新分钟、原state/report、冻结原核和最早实际源，不用永续日线拼造SMA背景。原Float SMA65/1%/raw75_25/10bp及2027-03-31终止计划不改。三永续仍各1完整30日折、9项独审、3类故障拒绝，SMA仅70完整日，均未成熟180天/六折。这是延迟shadow重建，不是十策略真实报价模拟，没有真实订单。

下一SMA/C ['2026-12-11T04:30:00Z', '2026-12-11T06:30:00Z']，LF ['2026-12-11T06:10:00Z', '2026-12-11T08:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，首次真实来源保留55份、新来源1份。LF次轮覆盖08时段，实际NS/rate/mark和最早成功GET/文档UTC单独保存，不以时钟推断结算，不提前把资金费写入当前现金，不生成下一交易。任何下一策略/账户reserve之前，都需刷新并绑定各自完整新分钟、当前state/report、原normalizer和资金费核、所有最早实际源，核对重叠/闭合/数量与去重；资金费金额只能使用各自真实结算前signed_units，不能复制别的账户金额。SMA/C次轮和LF次轮日历以当前state与原任务重新推导，不照抄旧零计数。空new_first_sources不能覆盖以前最早来源。真实full93可作背景复用，不拼造新日，不重置本金或采用研究参数。

18个新ETH成本场景中，实际波动特征路径变化0个、资金费过滤标记路径变化6个、完整净值路径变化6个；按已定义同ROC的R.0075节点逐项对比，见funding_ratio_effectiveness。下轮依据真实行为差异及旧路径别名优先选择新参数或预定组合，仍须完整查重/预登记，不把局部结果推广为整个策略族结论。

24个完成ID、48条登记事件归档；实际公开GET失败1次、非零原生阶段[]据原响应/源码/退出码留档。全部正负折、成本场景、参数变体、完整账本、冻结规则、登记、必要代码、实际复现命令和数据哈希保留，日NAV无损gzip，图实际查看。不同参数即使完整NAV相同也保留为真实已测，同时报告别名与新有效路径，不把配置数当独立alpha。只读监控只汇总已有报告/账户，不回测、产生成交或改冻结规则/本金/持仓，不重新部署或增加定时任务。[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)与[官方REST字段说明](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)的访问UTC/版本SHA/原响应见primary_source_access和official_browser_source，下载代码未执行。复用开发历史不代表稳定实盘盈利。
