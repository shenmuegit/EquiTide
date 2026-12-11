# ETH 快速反转窗口与退出缓冲完整交互验证

预定ETH完成日线ROC窗口L[4,5,6] × 退出缓冲E[.00625,.0075,.00875]九格，代表L6/E.00625在本轮结果前固定。较长/较短窗口和较早/较晚退出可能共同改变反转回升完成、持有期、换手及资金费；不假定更宽或更窄必然更好。固定BTC29 primary H.03及其余ETH门槛，复用已测中心/轴线，只计算精确缺结果的角点，不按当前结果换代表、扩网格或改失败判据。

完整读取53374条登记事件/26532个ID与732份历史结论，核验初始16项原始实际证据，无缺实际回测项待补。复用5个组合点；本轮8份新spec逐项reserve成功后计算，新ETH组件4个/父组合4个，实际原生成本模拟12次、组合成本场景12个。正负结果均实际独审并finish。9个钱算模块字节不变；真实闭合价格与原记录ROC/持仓上的独立原语检查仅为工程核验，不冒充回测。

ETH ROC>H.02做空、ROC<-H.02做多；否则原多头在ROC<E保留，原空头在ROC>-E保留，等号退出，入场优先条件不变。ETH有限归一EWM16beta15/17 lag3 strength.0075、entryVW6/cap.05625、budgetVW9/R.0075/M4age36minlag1h固定；预算min(.0002,.0075*过去9日样本logvol*最近可用真实结算间隔小时/24)，仅用成熟的过去真实结算，无未来资金费或研究固定8小时间隔假设。BTC exit.005/confirm5H.0025/entryVW10cap.0275固定。

原始wholebank权重[1,1]，资本3750/15000合18750，初始资金占比20:80，实际入场目标875/3500合4375占23.3333%。闲置现金保留，不归一化、不缩放数量/NAV、不转账、不再平衡、不交叉保证金，不采用到原冻结账户。父组合共同时间轴相加真实美元NAV，不平均收益或Sharpe；同资本/额度持有与现金对照完整保留。

- native_ETH_JointFastROC4_Exit0.00625_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益10.13204174%/9.25164890%/8.37186538%；完整连续OOS整体DD3=4.44845699%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointFastROC4_Exit0.00875_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益10.55652267%/9.66684407%/8.77763597%；完整连续OOS整体DD3=4.44845699%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointFastROC6_Exit0.00625_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益6.01739015%/5.54512369%/5.07297999%；完整连续OOS整体DD3=4.31980444%；盈利完整30日折6/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointFastROC6_Exit0.00875_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益3.89252125%/3.41546900%/2.93868401%；完整连续OOS整体DD3=6.30390565%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_H003_ETH_JointFastROC4_Exit0.00625_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益11.13340023%/10.21717845%/9.30146908%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointFastROC4_Exit0.00875_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益11.47298497%/10.54933459%/9.62608555%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointFastROC6_Exit0.00625_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益7.84167896%/7.25195828%/6.66236076%；完整连续OOS整体DD3=3.02043925%；盈利完整30日折8/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointFastROC6_Exit0.00875_H002_Slope0075_Cap005625_EWM16_Lag3_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益6.14178384%/5.54823453%/4.95492398%；完整连续OOS整体DD3=4.67869827%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、预定两参数完整敏感性及1/2/3倍成本压力实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01为反复使用的开发历史：33日闭合背景、13×30日+1尾日；近期40日8×5、扩展21日5/5/5/6。无拟合/标签，只有当时已闭合价格/ADV/波动/成熟资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤来自完整连续OOS净值。逐折/变体收益、DD、Sharpe、Calmar、交易和成本见report/exports。旧历史不得称未触碰最终测试集；完整试验数量保留，多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置实际通过0、淘汰8；父组合通过0，组件通过0。事前代表三倍成本收益6.66236076%，整体回撤3.02043925%。4个新组合形成4条完整三成本NAV路径。预定共同中心/已有轴线范围，旧路径别名2项/新有效路径6条；后验只读上一完整批次加既有对照范围，旧匹配2项/新路径6条，不是全历史全局查重或独立alpha数。通过门槛且三成本四指标同步改善旧共同中心的升级0个。

共同中心在三档成本下四指标支配4/4个新组合，另0个与中心三成本完整NAV相同。完整九格保留新角点和只读旧中心/轴线，旧分类不重新finish；局部近期比例仅为诊断，不能替代整体门槛。相邻边、路径哈希、边界极值见exports和诊断；每个真实节点自己的入场优先触发、原方向保留/退出、反向、趋势/波动/资金费筛选及成交数见fast_exit_activation_diagnostic，不套用别的节点持仓或未登记反事实策略。

同为L6时，事前代表exit.00625相对已登记exit.0075的三倍成本收益差1.70743678个百分点、整体DD差-1.65825902个百分点。较早退出改善了这一固定窗口的结果，但仍未满足盈利月份要求，也未超过L5/exit.0075共同中心；此为完整预定九格上的事后只读解释，不是按当前收益重新选代表或新增变体。

成本含5bp单边手续费假设、1bp半价差、2bp滑点、lot-floor/tick/minnotional、滞后20日quoteADV和波动平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立银行抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位和小时内路径，成本容量模型不等于真实成交。

原candidate窗口['2026-12-10T04:30:00Z', '2026-12-10T06:30:00Z']：日事件0、资金费0、模拟成交0；累计收益{'1': 3.2547864129141013, '2': 3.164428981805978, '3': 3.0740164845728613}。

原l4h02窗口['2026-12-10T06:10:00Z', '2026-12-10T08:10:00Z']：日事件0、资金费6、模拟成交0；累计收益{'1': 2.8043196939277593, '2': 2.7112253913399664, '3': 2.618064501652184}。

原fewm窗口['2026-12-10T06:10:00Z', '2026-12-10T08:10:00Z']：日事件0、资金费6、模拟成交0；累计收益{'1': 1.9384439789769559, '2': 1.8956720510264757, '3': 1.852896638489332}。

原SMA窗口['2026-12-10T04:30:00Z', '2026-12-10T06:30:00Z']：日事件0、资金费0、模拟成交0；累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮当前LF跨过真实Dec10_08结算1796889600001000000ns，L4/FEWM各6行（BTC/ETH×1/2/3成本场景），没有新日决策或入场。所有reserve前绑定52份原始来源、完整闭合LF packet、各自原冻结normalizer与持仓；用自身事件前数量计算资金费，BTC正费率下空头收入不放大，L4自身ETHshort遇负费率支出按成本倍数，FEWM原ETH0保留零金额记录，不能复制给L4或C。原账本现金仅增加自身资金费，数量、desired、交易与已计执行成本不变。C原BTC/ETHshort因自身当前窗口未跨08而不提前记账；SMA仅增加闭合mark，原Float规则、现金/数量/desired/累计成本不重开。旧Dec10_00资金费/00:01日决策均各一次保留，不重跑首笔。

真实SPOT92逐条核对full91/exact90及full89/full88/full87/full86/full85/full84，配合各自新分钟与前驱state/report绑定。52份来源rate/mark/实际NS/原响应SHA、最早GET UTC与稍后文档UTC分列保留：Dec10_08最早BTC GET为2026-12-11T06:01:47.019896Z，ETH为06:01:50.916002Z，原文档为06:01:50.918035Z；当前更晚GET不替代它们。旧Dec10_00最早GET和原文档同样保留，不把空new_first_sources覆盖旧来源。三永续仍各1完整30日折、9项独审/3类故障拒绝，未达180天/六折；SMA不足180天且旧亏损保留。这是延迟shadow重建，与十策略真实报价模拟分列，没有真实订单。

下一SMA/C ['2026-12-10T06:30:00Z', '2026-12-10T08:30:00Z']，LF ['2026-12-10T08:10:00Z', '2026-12-10T10:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，真实待记资金费{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}，保留首次来源52份。下一C若跨同一08结算，须在ANY下轮reserve前绑定新完整packet及C自身原BTC/ETHshort，不能复制L4/FEWM金额；已完成LF08不重记。SMA背景可复用真实92 exact91，但各自新分钟/state/report/原核仍须重新绑定。下一窗口未执行，不照抄本轮LF6计数，不换研究参数或重开本金/持仓/成本。

预登记前signal_units首次实际退出1：生成的日决策计数断言混入LF资金费6行。真实窗口/冻结计划均为日决策0，源数据、规则、参数、权重、spec未变；仅修正工程断言为日0，保留原源码、失败回执和日志后成功重试。当时没有reserve或金融/账户计算，金融评估仅一次。该工程失败不冒标成策略淘汰。

文档源码生成器初次静态解析因字符串换行转义失败，原脚本、工具退出1和日志保留于pre_documentation_failures/source_quoting；只修正后续保存结果报告的源码生成，未执行文档、金融模型或账户，数值规则/spec/结果不改。

20个完成ID、40条reserve/finish及观察事件完整归档；公共GET失败2次、非零阶段['documentation_builder_initial_failure', 'signal_units_initial_failure']，真实失败保留。全部正负折/变体、完整账户账本、冻结规则、登记和必要代码/命令/哈希保留；日净值无损gzip且图实际查看。只读监控仅汇总已有报告/账户，不回测、产生成交、改冻结规则/本金/持仓，不部署网页或新建定时任务。

实际只读访问[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)，访问UTC/版本SHA/原响应见primary_source_access/preflight，下载代码不执行。下轮先读完整登记和结论，优先复用真实组件净值，以经济理由预定新配置，不精确重跑有效结果，不按当前结果修改门槛。
