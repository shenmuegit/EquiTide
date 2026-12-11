# ETH 快速反转ROC窗口验证与原SMA/C午夜续接

本轮预定ETH快速反转ROC窗口L[4,5,6]日 × BTC29 primary H[.03,.030625,.03125]，代表BTC3%/L4事前固定。较短ROC侧重更近价格变化，较长ROC累积更久移动，相同2%反转门槛下可能同时改变入场频率和时机；不假定收益单调，不按当前结果换代表或扩网格。

完整读取登记与729份历史结论，逐项核验初始16项实际原始证据，无缺实际结果待补项。精确L5中心优先复用，旧分类不改。

ETH双向H.02/exit.0075、EWM16 beta15/17 lag3 strength.0075、entryVW6/cap.05625、M4age36、资金费预算R.0075/VW9/minlag1h固定，仅lookback_days变化；快ROC为最新完成close除以L日前完成close减1，反向触发，非年化收益。仅新入场/反向换仓受确认过滤，既有同向数量按原退出规则延续。BTC exit.005 confirm5H.0025 VW10cap.0275固定。9研究钱算模块逐字节不变；真实33日闭合价下三档活动快ROC赋值与独立差额/旧价公式精确相等，索引均在决策前；固定EWM16赋值、门槛与同向保留/入场过滤器真实存档案例、预算9及资金费时间单位另核对。工程检查不当回测结果。

继承spec的entry_side_policy旧说明仍有负方向映射措辞，真实执行由entry_direction_mode=both_sides和绑定代码决定，不因文案差异重算等价配置。完整BTC3×ETH快ROC3敏感性网格包含只读旧中心，全部新组件/组合分别按预定门槛判断。

raw完整银行权重[1,1]，本金3750/15000共18750、初始20:80；目标875/3500共4375占23.3333%。不归一化、不缩放数量/净值、不转账、不交叉保证金、不再平衡，不采用研究参数到冻结账户。本轮8份新spec先reserve再计算，新原生成本模拟6次、组合成本场景18个，复用3个精确组合点，全部实际正负独审并finish。

- native_ETH_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC4_EWM16_Slope0075_Lag3_VolW6_Cap005625_N3500_391d：rejected；1/2/3倍成本净收益10.29773442%/9.40840102%/8.51967702%；完整连续OOS整体DD3=4.44845699%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC6_EWM16_Slope0075_Lag3_VolW6_Cap005625_N3500_391d：rejected；1/2/3倍成本净收益3.89252125%/3.41546900%/2.93868401%；完整连续OOS整体DD3=6.30390565%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC4_EWM16_Slope0075_Lag3_VolW6_Cap005625_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益11.26595438%/10.34258015%/9.41971839%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC6_EWM16_Slope0075_Lag3_VolW6_Cap005625_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益6.14178384%/5.54823453%/4.95492398%；完整连续OOS整体DD3=4.67869827%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC4_EWM16_Slope0075_Lag3_VolW6_Cap005625_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益11.17270135%/10.24993061%/9.32767231%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC6_EWM16_Slope0075_Lag3_VolW6_Cap005625_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益6.04853082%/5.45558500%/4.86287790%；完整连续OOS整体DD3=4.76499246%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC4_EWM16_Slope0075_Lag3_VolW6_Cap005625_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益11.17270135%/10.24993061%/9.32767231%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_BothSides_H002_R0075_VW9_M4_A36_E0075_FastROC6_EWM16_Slope0075_Lag3_VolW6_Cap005625_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益6.04853082%/5.45558500%/4.86287790%；完整连续OOS整体DD3=4.76499246%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、预定双参数敏感性与1/2/3倍成本实际执行并独审。391日为2025-10-19T00:01..2026-11-14T00:01复用开发历史，33日闭合背景，13×30日+1尾日；近期40日8×5，扩展21日5/5/5/6。无拟合/标签或未成熟特征，过去close/ADV/波动/成熟资金费后下一分钟OPEN成交，折间现金/数量连续，终止退出计成本，整体DD来自完整连续OOS净值。逐折/变体收益、DD、Sharpe、Calmar、交易数、成本占比及现金/持有对照见report/exports。已有历史不称未触碰最终测试集；全部试验计数保留，多重选择、DSR/PBO、独立未来显著性与稳定实盘盈利未证。

新配置实际历史通过0、淘汰8；父组合通过0，组件通过0。事前L4代表3倍成本收益9.41971839%，整体回撤4.37232681%。6个新组合有4条完整三成本NAV路径；事前对照旧路径别名0项、新路径6条；上一完整批次加旧对照的后验只读范围旧匹配0项、新路径6条，不当全历史全局查重或独立alpha数。同BTC旧L5中心三档成本四指标均更优的配对6/6；满足门槛并全成本四指标同步改善的升级0个。完整九格、相邻警示和边界见图/sensitivity_interpretation/metric_boundary_diagnostic，不凭累计正收益或近期局部比例忽略失败判据。

成本含5bp手续费假设、1bp半价差、2bp滑点、lot-floor/tick/minnotional、滞后20日quoteADV与波动平方根冲击，参与率<=.001。真实永续资金费支出按倍数压力、收入不放大；独立银行保证金/小时不利mark代理，无现货借币需求。缺历史L2/TCA、完整保证金档位和小时内完整路径，容量模型不等于真实成交。组合共同时间轴相加美元NAV，不平均收益或Sharpe。

原candidate窗口['2026-12-09T22:30:00Z', '2026-12-10T00:30:00Z']：日事件1、资金费6、模拟成交0；累计收益{'1': 2.9772852129140936, '2': 2.88692778180597, '3': 2.7965152845728536}。

原l4h02窗口['2026-12-10T00:10:00Z', '2026-12-10T02:10:00Z']：日事件0、资金费0、模拟成交0；累计收益{'1': 2.8271754015903205, '2': 2.734754027791242, '3': 2.642266066892196}。

原fewm窗口['2026-12-10T00:10:00Z', '2026-12-10T02:10:00Z']：日事件0、资金费0、模拟成交0；累计收益{'1': 1.9131240251751391, '2': 1.870352097224659, '3': 1.8275766846875152}。

原SMA窗口['2026-12-09T22:30:00Z', '2026-12-10T00:30:00Z']：日事件1、资金费0、模拟成交0；累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮在所有reserve前已获取真实SPOTfull92，逐条核对旧full91/exact90以及full89/full88/full87/full86/full85/full84前缀，核对新闭合Dec9日线与23:59分钟close一致，绑定自身新分钟和前驱state/report。原Float SMA65/1%raw75:25/10bp日核simulate/evaluate/validate/verify/finish AST与最后真实日决策参考逐项一致，仅日期/context/前驱绑定改变；SMA在Dec10_00:01按原规则执行。C独立真实午夜packet及原冻结核同样先于ANY reserve绑定，用自身事件前BTC-0.012/ETH-2.079处理1796860800000000000ns资金费，支出按1/2/3倍、收入不放大，不能复制LF旧ETH0金额。随后C原日规则执行一次；资金费与日决策、数量/成本/全NAV/账本均独审。旧LF午夜fund/day各一次完整保留，本轮LF只mark，无重记，无本金重开或研究参数采用；实际模拟成交数量见上表。51份最早来源NS/rate/mark/SHA与最早GET/稍后文档UTC分列原样保留。三永续仍各只有1完整30日折及9项独审/3类故障拒绝；SMA不足180天。取得晚于执行参考，属延迟shadow，与十策略真实报价观察分列，未下真实订单。

下一SMA/C ['2026-12-10T00:30:00Z', '2026-12-10T02:30:00Z']，LF ['2026-12-10T02:10:00Z', '2026-12-10T04:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，真实待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，首次来源51份。下一全窗口只mark，可复用实际SPOT92 exact91背景，但所有下轮reserve前仍须绑定各自新分钟、当前真实state/report和原冻结规则；不重记Dec10午夜fund/day，不重复首笔买入或重开现金，不用空new_first_sources覆盖最早来源，未提前执行下一窗口。

预登记前freeze初次实际退出1：新family ID含大写ROC，登记规范拒绝，原不合法未登记定义、源码和native回执保留于pre_reserve_failures/family_id_case。仅把family ID改为稳定小写后重试成功，规则、参数、权重、数据边界、钱算核未改；当时没有reserve或回测，金融评估仅一次。

20个完成ID、40条原始reserve/finish及观察事件完整归档。公共GET失败1次，非零阶段['freeze_initial_failure']，真实失败保留。全部正负折/变体、完整账本、冻结规则、登记和必要代码/命令/数据哈希保留；日NAV无损gzip，图实际查看，旧封存目录不改。只读监控只汇总已有账户/报告，不做新回测或模拟成交，不改冻结计划/本金/持仓，不部署或创建定时任务。

本轮实际GET读取[Binance资金费官方SDK源](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)，访问UTC/版本SHA/原响应见primary_source_access/preflight，下载代码不执行，不用示例价格。下轮先读全登记/结论，按经济理由预定新批次、优先复用组件净值，不精确重跑有效配置，不按当前表现改失败门槛。
