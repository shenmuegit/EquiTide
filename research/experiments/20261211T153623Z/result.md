# ETH 入场波动率上限与 fastROC 观察期交互验证

预定入场sample-logvol6上限C[.0525,.05625,.06] × fastROC完成天数L[4,5,6]完整九格；代表C.0525/L6在本轮收益前固定。波动门槛改变噪声入场选择，观察期改变偏离尺度和滞后，两者也可能错过反转，不假定收益单调，不按当前结果换代表、扩网格或更改失败判据。最初定义设想含.0625，读取原核与独立审计器后确认其不受支持，在任何reserve/收益计算前改为对称支持域；原设想仅定义、无登记或实际回测，见initial_domain_concept。

完整读取53614条事件/26652个ID与736份历史结论，初始16项无缺真实回测项。复用3个旧组合点，本轮12份新spec逐项reserve成功后计算：新ETH组件6个、组合6个，实际原生成本模拟18次、组合成本场景18个；全部结果独审后finish。9个钱算模块字节不变。1173个真实记录fixture的三上限entry_filter核对、391个固定H/E原语和3个实际闭合ROC公式检查只是工程验证，不是额外回测或独立证据。

固定H.02/E.0075：ROC>H做空、ROC<-H做多，否则原多仅ROC<E保留、原空仅ROC>-E保留，等号退出，入场优先。sample-logvol只用过去6个完整日收益的样本标准差，sigma>C仅阻止新/反向入场，原同方向仓位保留。固定ETH有限归一EWM16 beta15/17、lag3、strength.0075、budgetVW9 R.0075/M4age36/minlag1h；资金费预算min(.0002,.0075*过去9日样本logvol*最近合格实际结算间隔小时/24)，不推断固定8小时间隔或用未来费率。BTC固定ROC29 H.03/exit.005/confirm5H.0025/entryVW10cap.0275。

原始wholebank权重[1,1]完整保留：资本3750/15000合18750，初始资金占比20:80；入场目标875/3500合4375，占23.3333%。闲置现金保留，不归一化、不线性缩放数量/NAV、不转账、不再平衡或交叉保证金；同时间轴相加真实银行美元NAV，不平均收益或Sharpe。同资本/额度持有及现金对照保留。未采用到任何原冻结账户。

- native_ETH_JointCap0.0525_FastROC4_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益10.21985480%/9.33047476%/8.44163929%；完整连续OOS整体DD3=4.45179764%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointCap0.0525_FastROC5_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益13.92733254%/13.23965851%/12.55168930%；完整连续OOS整体DD3=2.62815212%；盈利完整30日折11/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointCap0.0525_FastROC6_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益3.89252125%/3.41546900%/2.93868401%；完整连续OOS整体DD3=6.30390565%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointCap0.06_FastROC4_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益8.67187061%/7.73955605%/6.80778881%；完整连续OOS整体DD3=4.51332814%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointCap0.06_FastROC5_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益13.30143059%/12.61201434%/11.92222374%；完整连续OOS整体DD3=3.26317985%；盈利完整30日折11/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointCap0.06_FastROC6_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益3.88575949%/3.32684798%/2.76820372%；完整连续OOS整体DD3=6.31395963%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_H003_ETH_JointCap0.0525_FastROC4_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益11.20365068%/10.28023914%/9.35728821%；完整连续OOS整体DD3=4.37495282%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointCap0.0525_FastROC5_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍成本收益14.16963287%/13.40758614%/12.64532822%；完整连续OOS整体DD3=1.79061741%；盈利完整30日折11/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据[]。

- parent_BTC29_H003_ETH_JointCap0.0525_FastROC6_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益6.14178384%/5.54823453%/4.95492398%；完整连续OOS整体DD3=4.67869827%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointCap0.06_FastROC4_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益9.96526332%/9.00750417%/8.05020783%；完整连续OOS整体DD3=4.41009155%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointCap0.06_FastROC5_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍成本收益13.66891131%/12.90547081%/12.14175577%；完整连续OOS整体DD3=2.30567605%；盈利完整30日折11/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据[]。

- parent_BTC29_H003_ETH_JointCap0.06_FastROC6_H002_Exit0075_EWM16_Lag3_Slope0075_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益6.13637443%/5.47733771%/4.81853975%；完整连续OOS整体DD3=4.68468819%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、预定两参数完整敏感性与1/2/3倍成本压力已实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01为反复使用开发历史：33日闭合背景、13×30日+1尾日；近期40日8×5、扩展21日5/5/5/6。无拟合/标签，只用当时闭合价格/ADV/波动及成熟过去资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤来自完整连续OOS净值。逐折/变体净收益、回撤、Sharpe、Calmar、交易、成本占比及基准见report/exports。旧历史不能称未触碰最终测试集；完整试验数量保留，多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过2、淘汰10，组合通过2、组件通过0。预定代表三倍成本累计收益4.95492398%，整体回撤4.67869827%。6个新组合形成6条完整三成本路径；预定共同中心/已存对照范围旧NAV别名2项、新有效路径10条；后验上一完整批次加既有对照范围旧匹配2项、新路径10条，并非全历史全局查重或独立alpha数量。通过门槛且三档成本四指标同步改善旧中心的升级0个；旧中心三成本四指标弱支配6/6个新组合。

完整九格和相邻边/边界极值/图保留，旧分类不重finish，局部近期比例不能替代整体资格；实际节点自己的入场、保留、退出、趋势/波动/资金费筛选及成交计数见cap_fastroc_activation_diagnostic，不套用其他节点仓位或未登记反事实收益。所有三倍净正点数9/9、Sharpe正点数9/9仅为该固定历史的描述，不把单个最佳点称参数稳健。

成本包含5bp单边手续费假设、1bp半价差、2bp滑点、lot-floor/tick/minnotional、滞后20日quoteADV与波动平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立银行抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，成本容量模型不等于真实成交。

原candidate窗口['2026-12-10T12:30:00Z', '2026-12-10T14:30:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 3.384510443206712, '2': 3.2936837001389385, '3': 3.2028018909461498}。

原l4h02窗口['2026-12-10T14:10:00Z', '2026-12-10T16:10:00Z']：日事件0、资金费记录6、模拟成交0，累计收益{'1': 3.127419368992368, '2': 3.0339441414692248, '3': 2.94040232684607}。

原fewm窗口['2026-12-10T14:10:00Z', '2026-12-10T16:10:00Z']：日事件0、资金费记录6、模拟成交0，累计收益{'1': 1.9904976892785475, '2': 1.9477234716296588, '3': 1.904945769394084}。

原SMA窗口['2026-12-10T12:30:00Z', '2026-12-10T14:30:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮L4/FEWM在Dec10_16真实1796918400001000000ns结算各6行，12行均按各自旧q、原rate/mark及成本场景独立核验，FEWM ETH0也保留零金额记录。C/SMA当前窗口仅mark；原本金、数量、desired、交易及已计成本连续，只有LF资金费实际现金变化，没有首笔重开、调仓、复制金额或参数采用。L4原BTC-.006/ETH-2.981，FEWM原BTC-.009/ETH0，C原BTC-.012/ETH-2.079；C当前未覆盖16结算，其计数0、LF各6。原08和00资金费/00:01日决策各一次保留，不能重记。SMA原Float规则及旧累计亏损保留。

全部reserve前已绑定53份首次来源、各自完整packet/state/report/原normalizer及真实SPOT92 exact91；full91/exact90及full89/full88/full87/full86/full85/full84也逐条核对。最早16结算BTC GET=2026-12-11T14:03:00.436771Z、ETH GET=14:03:05.514734Z，原文档UTC=14:03:05.516840Z，原NS/rate/mark/响应SHA及GET与文档时间分列保留，后来的GET或空new_first_sources不能覆盖既有最早来源。当前三个原永续仍各1完整30日折、9项独审及3类故障拒绝，未达180天/六折；SMA不足180天。此为延迟shadow重建，与十策略真实报价模拟分列，没有真实订单。

下一SMA/C ['2026-12-10T14:30:00Z', '2026-12-10T16:30:00Z']，LF ['2026-12-10T16:10:00Z', '2026-12-10T18:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}，保留首次来源53份。C的16结算只能待其实际覆盖窗口reserve后按自身当时持仓核算，不复制LF金额；LF已完成不得重记。未来任何reserve前重新绑定自身新分钟/state/report/原核，事件与来源数量由实际完整GET确定，不照抄本轮计数；SMA可复用真实92 exact91，仍须自身新输入绑定。

24个完成ID、48条事件归档；公共GET失败0次，实际非零准备阶段['capture_inputs_attempt1']留档。准备阶段预检误排原normalizer合法code3结算mark（随后code4资金费），在任何reserve/收益或账户计算前修正；失败源码、原生exit1及系统Python缺numpy的只读诊断错误均见pre_reserve_capture_recovery/failures。复用已保存真实packet，科学诊断改用已有venv，未重启完成模型或账户窗口。全部正负折/变体、完整账本、冻结规则、登记、必要源码/实际命令/数据哈希保留，日NAV无损gzip、图实际查看；只读监控不回测、产生成交、改变规则/本金/持仓，不重新部署或创建定时任务。

只读访问[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)，访问UTC/版本SHA/原响应见primary_source_access，下载代码未执行。下轮先读全登记与结论，按经济依据预定新配置，不精确重跑完成配置，不按当前收益修改门槛。
