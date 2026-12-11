# ETH 对称入场门槛与 fastROC 观察期交互验证

预定ETH对称入场H[.0175,.02,.0225] × fastROC完成观察天数L[4,5,6]完整九格，退出缓冲固定E.0075；代表H.0225/L6在本轮结果前固定。观察期改变累计偏离尺度与信号滞后，门槛改变选择性，两者可能共同影响噪声反转与换手成本；不能由单轴结果推断，不假定收益单调，不按当前结果换代表、扩网格或改失败判据。固定BTC29 H.03和其余ETH规则。

完整读取53554条登记事件/26622个ID与735份历史结论，核验初始16项实际原始证据，无缺真实回测项待补。精确中心及轴线优先复用，共复用5个组合点。8份新spec逐项reserve成功后计算，新ETH组件4个/父组合4个，实际原生成本模拟12次、组合成本场景12个，全部正负结果独审并finish。9个钱算模块字节不变；1173个真实记录夹具上的固定退出/H入场优先与保留原语检查、3个L基于真实闭合价格的独立ROC公式核对只是工程核验，不冒充回测或新变体收益。

ROC>H做空、ROC<-H做多；否则原多头仅ROC<E保留，原空头仅ROC>-E保留，等号退出，入场优先且E<H。新/反向入场继续经过原趋势/波动/成熟资金费门槛，同方向数量保持。ETH fastROC各节点实际L4/5/6、固定E.0075、有限归一EWM16beta15/17 lag3 strength.0075、entryVW6cap.05625、budgetVW9 R.0075/M4age36minlag1h固定；资金费预算min(.0002,.0075*过去9日样本logvol*最近可用真实结算间隔小时/24)，无未来资金费或研究固定8小时间隔推断。BTC exit.005/confirm5H.0025/entryVW10cap.0275固定。

原始wholebank权重[1,1]完整保留，资本3750/15000合18750、初始资金占比20:80，实际入场目标875/3500合4375占23.3333%。闲置现金保留，不归一化、不缩放数量/NAV、不转账、不再平衡、不交叉保证金，不采用到原冻结账户。父组合共同时间轴相加真实美元NAV，不平均收益或Sharpe；同资本/额度持有及现金对照保留。

- native_ETH_JointH0.0175_FastROC4_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益10.58616488%/9.65262422%/8.71969306%；完整连续OOS整体DD3=4.44845699%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointH0.0175_FastROC6_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益5.48694576%/4.93011928%/4.37335948%；完整连续OOS整体DD3=6.22575099%；盈利完整30日折8/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointH0.0225_FastROC4_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益10.78857640%/10.03663251%/9.28529771%；完整连续OOS整体DD3=3.88384578%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointH0.0225_FastROC6_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益3.89252125%/3.41546900%/2.93868401%；完整连续OOS整体DD3=6.30390565%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_H003_ETH_JointH0.0175_FastROC4_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍成本收益11.49669875%/10.53795871%/9.57973123%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折10/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据[]。

- parent_BTC29_H003_ETH_JointH0.0175_FastROC6_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益7.41732344%/6.75995475%/6.10266436%；完整连续OOS整体DD3=4.63200689%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointH0.0225_FastROC4_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益11.65862796%/10.84516534%/10.03221495%；完整连续OOS整体DD3=3.09573778%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointH0.0225_FastROC6_Exit0075_EWM16_Lag3_Slope0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益6.14178384%/5.54823453%/4.95492398%；完整连续OOS整体DD3=4.67869827%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、预定两参数完整敏感性与1/2/3倍成本压力实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01为反复使用开发历史：33日闭合背景、13×30日+1尾日；近期40日8×5、扩展21日5/5/5/6。无拟合/标签，只用当时闭合价格/ADV/波动及成熟过去资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤来自完整连续OOS净值。逐折/变体收益、DD、Sharpe、Calmar、交易及成本见report/exports。旧历史不得称未触碰最终测试集；全试验数量保留，多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

实际新配置通过1、淘汰7；父组合通过1、组件通过0。事前代表三倍成本累计收益4.95492398%，整体回撤4.67869827%。4个新组合形成4条完整三成本NAV路径。预定共同中心及已有轴线范围，旧NAV别名2项/新有效路径6条；后验只读上一完整批次加既有对照范围，旧匹配2项/新路径6条，不是全历史全局查重或独立alpha数量。通过门槛且三档成本四指标同步改善共同中心的升级0个。

共同中心在三档成本下四指标支配4/4个新组合，另0个与中心完整三成本NAV相同。完整九格保留新角点和只读旧中心/轴线，旧分类不重新finish；局部近期比例仅为诊断，不能替代整体资格。相邻边、路径哈希及边界极值见exports/confirmation_path_verification/metric_boundary_diagnostic；实际每节点自己的入场优先、原方向保留/退出、反向、趋势/波动/资金费筛选及成交数见entry_fastroc_activation_diagnostic，不套用别节点持仓或未登记反事实策略。

成本含5bp单边手续费假设、1bp半价差、2bp滑点、lot-floor/tick/minnotional、滞后20日quoteADV和波动平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立银行抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位和小时内路径，成本容量模型不等于真实成交。

原candidate窗口['2026-12-10T10:30:00Z', '2026-12-10T12:30:00Z']：日事件0、资金费记录0、模拟成交0；累计收益{'1': 3.407490593206708, '2': 3.3166638501389123, '3': 3.2257820409461457}。

原l4h02窗口['2026-12-10T12:10:00Z', '2026-12-10T14:10:00Z']：日事件0、资金费记录0、模拟成交0；累计收益{'1': 2.971728043927735, '2': 2.8786337413399643, '3': 2.785472851652182}。

原fewm窗口['2026-12-10T12:10:00Z', '2026-12-10T14:10:00Z']：日事件0、资金费记录0、模拟成交0；累计收益{'1': 1.9470695789769454, '2': 1.9042976510264653, '3': 1.8615222384893437}。

原SMA窗口['2026-12-10T10:30:00Z', '2026-12-10T12:30:00Z']：日事件0、资金费记录0、模拟成交0；累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

当前四原账户均只mark，资金费/日决策/新成交0；各自原现金、数量、desired、交易和已计成本保持连续，没有重开本金或首笔。三个原永续对Dec10_08结算1796889600001000000ns已各自6行完整一次（BTC/ETH×1/2/3成本场景），当前不重记。旧00资金费与00:01日决策也各一次保留；C原BTC-0.012/ETH-2.079、L4原BTC-0.006/ETH-2.981、FEWM原BTC-0.009/ETH0各自独立，不能互抄资金费金额或持仓。SMA原Float规则和旧累计亏损保留，不采用本轮H/L参数。

所有reserve前绑定52份最早来源、各自完整闭合packet/state/report/原normalizer与真实SPOT92；逐条核对full91/exact90及full89/full88/full87/full86/full85/full84。原rate/mark/实际NS/原响应SHA、最早GET UTC及稍后文档UTC分列保留：08最早BTC GET为2026-12-11T06:01:47.019896Z、ETH为06:01:50.916002Z、原文档为06:01:50.918035Z。当前更晚GET或新发现结算都不能替代08最早来源；各结算的来源分别留存，旧00来源同样保留。三永续仍各1完整30日折和9项独审/3类故障拒绝，未达180天/六折；SMA不足180天。此为延迟shadow重建，与十策略真实报价模拟分列，没有真实订单。

下一SMA/C ['2026-12-10T12:30:00Z', '2026-12-10T14:30:00Z']，LF ['2026-12-10T14:10:00Z', '2026-12-10T16:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，最早来源53份。未来任何reserve前仍须绑定各自新完整输入、当前state/report和原核，按真实来源确定事件，不能照抄本轮零计数。08已完成不得再记，未提前执行下一窗口；SMA背景可复用真实92 exact91但自身分钟状态仍须重新绑定，无原规则/本金/持仓/成本重开。

20个完成ID、40条reserve/finish及观察事件完整归档。公共GET失败0次，非零阶段['documentation_attempt1']，真实失败保留。本轮没有重启已完成模型或账户窗口，所有真实失败依原始退出码与响应留存。报告器首轮因继承旧轴名而KeyError，失败源码及原生exit1保留在failed_documentation_attempt1.py.txt和command_receipts/documentation_attempt1.json；只修正只读坐标字段后重生成，不修改参数、回测或账户结果。全部正负折/变体、完整账本、冻结规则、登记和必要代码/命令/哈希保留；日净值无损gzip、图实际查看。只读监控仅汇总已有账户/报告，不回测/产生成交/改冻结规则或本金持仓，不重部署网页或新建定时任务。

实际只读访问[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)，访问UTC/版本SHA/原响应见primary_source_access/preflight，下载代码不执行。下轮先读全登记/结论，优先复用真实组件净值，以经济理由预定新配置，不精确重跑已有结果，不按当前收益修改失败门槛。
