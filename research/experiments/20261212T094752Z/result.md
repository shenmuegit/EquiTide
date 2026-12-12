# ETH 较长成熟资金费序列与 fastROC 验证

本轮预定最大年龄60小时、M[4,5,6] × fastROC L[4,5,6]九格，代表M5/L5在结果前固定。假设较长的成熟费率序列可降低短期carry噪声，收益方向不预设。固定60小时用于容纳更多实际成熟结算，不保证每次都有M条，不以固定8h补造；不足仍阻止新/反向入场，同向保留。完整读取54190条事件/26940个ID、745份既往完整结论；初始16配置缺实际结果0。18个新配置各自先reserve后计算并finish，旧完整真实结果只读。

完整规则：ETH成熟资金费M[4,5,6] × fastROC L[4,5,6]九格，固定最大年龄60小时，代表M5/L5在结果前固定。固定R.0075/VW8、EWM16 beta15/17 lag5/rawstrength.0075、H.02/exit.00875、entrylogvol6cap.05625。仅取可得且真实结算年龄1..60小时内最新M个实际费率，奇中偶均，缺记录阻止新/反向入场，同向保留。60小时允许检查较长成熟序列，不保证每次有M条，不以固定8h补造。预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，实际间隔合法上限36小时与预算公式不改；不用未来费率。检验较长M5/6平滑相对M4的行为/成本差异，不按本轮收益换代表、扩网格、改失败判据。ROC>H空、ROC<-H多，入场优先；否则原多仅ROC<exit、原空仅ROC>-exit保留，等号退出；趋势/波动/资金费只筛新或反向入场。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定复用；旧完整配置只读。

固定R.0075/VW8、EWM16 beta15/17 lag5/rawstrength.0075、H.02/exit.00875、entrysamplelogvol6cap.05625；仅过去可得、年龄1..60h的最新M个真实费率，奇中偶均。预算仍min(.0002,.0075*过去8个完整日收益的样本logvol*最新合格实际资金费间隔小时/24)，预算实际间隔合法上限36h不改；60h是费率选样年龄上限，两者不能混同。BTC29H.03/exit.005/confirm5H.0025/entryVW10cap.0275不变。九个钱算模块及全部执行AST与前轮相同；reserve前用实际1273行资金费全表、真实信号时刻核对18个M4/5/6原函数例，纯算术边界例与真实数据例另行区分，均未模拟收益。

银行3750/15000，总18750USDT，初始20:80；目标875/3500，总4375占初始23.3333%。raw wholebank权重[1,1]保留原值，不归一化、不缩放旧数量/NAV、不转账/再平衡/跨保证金、不采用到冻结账户。全局旧中心lag3/exit.0075/VW9/R.0075/M4/age36/L5，仅作多参数描述对照；预先加入同ROC的M4age36真结果，与本轮M4age60只比较年龄；M5/6则与本轮同ROC的实际M4age60只比较样本数。

- native_ETH_JointFundingM4_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM4_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[16.10044430203541, 15.09586315908602, 14.091589011670003]%；整体DD3=4.66394501%；完整正月折11/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM4_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[7.965800293179948, 7.15633150876156, 6.347404099743148]%；整体DD3=7.27684018%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM5_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM5_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.031469108911555, 14.072133280238308, 13.113201541531772]%；整体DD3=4.66394501%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM5_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[6.797075396352392, 6.129158388988554, 5.46169285132474]%；整体DD3=7.05890494%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM6_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM6_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.805179778985812, 14.796404746653536, 13.787937675254568]%；整体DD3=4.66394501%；完整正月折11/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM6_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[7.406260388708774, 6.651218246685886, 5.896631428463017]%；整体DD3=7.27684018%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- parent_BTC29_H003_ETH_JointFundingM4_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM4_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.9081222809607, 14.892549859215375, 13.87724798509673]%；整体DD3=4.42311973%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM4_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：rejected；1/2/3倍净收益=[9.400407073876327, 8.540924538955785, 7.681900055555246]%；整体DD3=5.04076744%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。
- parent_BTC29_H003_ETH_JointFundingM5_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM5_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.052942126461621, 14.073565956137202, 13.094538008986124]%；整体DD3=4.42311973%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM5_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：rejected；1/2/3倍净收益=[8.465427156414274, 7.719186043137394, 6.973331056820498]%；整体DD3=4.86398063%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。
- parent_BTC29_H003_ETH_JointFundingM6_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM6_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.671910662521027, 14.652983129269392, 13.63432691596438]%；整体DD3=4.42311973%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM6_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：rejected；1/2/3倍净收益=[8.952775150299397, 8.136833929295273, 7.3212819185311195]%；整体DD3=5.04076744%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。

按时间walk-forward、二维完整敏感性及1/2/3倍成本已实算并独审。391日2025-10-19T00:01..2026-11-14T00:01是反复研究的开发历史，不能称未触碰最终测试集：33日闭合背景、13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。无拟合或标签，价格/ADV/波动和成熟实际资金费仅使用当时可得信息，下一分钟OPEN执行；折间现金/数量连续、终止退出计成本，整体回撤来自完整连续OOS净值。逐折/变体净收益、回撤、Sharpe、Calmar、执行与成本占比、同期持有/现金比较见report/exports。多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过6、淘汰12，组合通过6。预定M5/L5三倍成本净收益13.09453801%，整体回撤4.42311973%。全局三档成本四指标升级0个。9个新组合形成7条完整三成本路径；预定对照旧NAV别名10、新有效路径8；追加完整前轮与已有对照范围旧匹配12、新路径6，不是全历史全局查重或独立alpha数量。3个年龄配对、6个样本数配对，三档四指标局部改善合计0，只属同一开发历史描述，不替代资格门槛。九格3倍净正/Sharpe正分别9/9、9/9；全部边界和cliff保留，不用局部近期比例代替整体资格，不按结果换代表或扩批。

成本为单边手续费5bp假设、半价差1bp、滑点2bp、lot/tick/minnotional与滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立抵押和小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，不称真实成交或完整清算证明。

原candidate窗口['2026-12-11T06:30:00Z', '2026-12-11T08:30:00Z']：日事件0，资金费记录6，新增模拟成交0，累计收益{'1': 3.8002950982347627, '2': 3.7092008275747546, '3': 3.618051490789731}。

原l4h02窗口['2026-12-11T08:10:00Z', '2026-12-11T10:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 3.1847243402318703, '2': 3.091249112708727, '3': 2.9977072980855723}。

原fewm窗口['2026-12-11T08:10:00Z', '2026-12-11T10:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 2.0094810448630707, '2': 1.9667068272141819, '3': 1.9239291249786072}。

原SMA窗口['2026-12-11T06:30:00Z', '2026-12-11T08:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮SMA/LF仅续闭合分钟mark，candidate覆盖实际Dec11_08资金费6行，无日决策或模拟成交。C金额逐币种/成本按自身结算前signed_units与原rate/mark核对，收入不放大、支出按cost；不复制前轮LF金额。实际NS1796976000001000000保留原1ms，首次文档UTC2026-12-12T06:17:32.150291Z与BTC/ETH最早GET06:17:26.115151Z/06:17:32.148130Z及原SHA保持。三永续08资金费现均各一次，前轮LF08与全部更早资金费/日决策不重复；本金、数量、desired、历史成交和执行成本连续，不重开首笔、不强平或采用研究规则。

55份最早实际来源、真实SPOT93 exact92及full91/full90/full89/full88/full87/full86/full85/full84均核对；当前ANYreserve前已绑定各自完整新分钟、state/report、原normalizer/资金费核，不用永续日线拼造SMA背景。原Float SMA65/1%/raw75_25/10bp与2027-03-31终止计划不改。三永续仍各1完整30日折、9项独审、3类故障拒绝，SMA70完整日，均未成熟180天/六折。这是延迟shadow重建，与十策略真实报价模拟分开，无真实订单。

下一SMA/C ['2026-12-11T08:30:00Z', '2026-12-11T10:30:00Z']、LF ['2026-12-11T10:10:00Z', '2026-12-11T12:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，最早来源保留55份、新来源0份。仅按实际GET保存NS/rate/mark及最早GET/文档UTC，不推断固定时钟结算，不提前记下一窗口现金或生成交易。任何下一策略/账户reserve前均需刷新绑定各自新分钟、当前state/report、原核和全部最早源，核对重叠、闭合、数量和去重；空new_first_sources不覆盖旧最早源。

27个新ETH成本场景中，记录的成熟费率路径变化18个、波动路径变化0个、资金费标记路径变化12个、完整净值路径变化12个。M4age60与旧age36、M5/6与本轮M4age60分别配对，均为各自已登记真实状态，不作未登记反事实收益模拟。下轮依据实际行为差异及别名预定新参数/组合，仍须完整查重、预登记，不推广为策略族结论。

30个完成ID、60条登记事件归档。实际公开GET失败0次、非零原生阶段['final_review']依原响应/源码/退出码保留。辅助脚本首次写入前AST检查出现嵌套引号SyntaxError；尚无该辅助程序执行、无reserve/回测/账户执行，实际失败片段和修正后的完整源码已保存。本轮输入绑定按原核合法code3估值/code4资金费配对验证，未改冻结钱算核。完整正负折、成本变体、账本、冻结规则、登记、必要代码、实际命令、数据哈希保留；日NAV无损gzip、敏感性图实际查看。参数不同但净值相同仍保存真实已测并报告别名，不把配置数当独立alpha。

只读监控仅汇总已有账户/报告，不回测、不产生成交、不改冻结规则/本金/持仓，不重部署或新建定时任务。[Binance官方SDK源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)与[官方REST说明](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)的访问UTC、版本SHA与原响应见primary_source_access和official_browser_source，下载代码未执行。复用历史不能证明稳定实盘盈利。

最终只读文本复核初次因术语限定不完整失败一次，原意已说明复用历史；保留初稿与实际非零退出码，措辞补全为“不能称未触碰最终测试集”后，原冻结复核器恢复通过。金融/账户报告与42个冻结源均未改，无模型或账户窗口重跑。
