# ETH 有限EWM记忆与 fastROC 观察期交互验证

预定有限归一EWM窗口M[15,16,17]日 × fastROC完成天数L[4,5,6]完整九格；每个M使用beta=(M-1)/(M+1)，参考lag3固定。代表M17/L4在本轮收益前固定。较长趋势记忆可能减少较快反转信号的噪声，也可能增加确认滞后；较短记忆可能提早确认但增加换手。不假定收益单调，不按本轮结果换代表、扩网格或调整失败判据。

完整读取53742条事件/26716个ID与738份历史结论，初始16项无缺真实回测项。复用5个旧组合点，本轮8份新spec逐项reserve成功后计算：新ETH组件4个、组合4个，原生成本模拟12次、组合成本场景12个，全部正负结果独审后finish。9个钱算模块字节不变。3个真实闭合价格的窗口/衰减/参考斜率公式核对、3个ROC公式检查及各391个固定strength/cap/H-E真实记录原语检查只是工程验证，不是额外回测或独立证据。

有限EWM_M按beta^j加权最近M个完整闭合价格并除以权重和；参考均值按同一M及beta向前lag3日计算。严格斜率门槛.0075固定：当前均值/参考均值-1>.0075为多方向、<-.0075为空方向，等号为0。固定H.02/E.0075：ROC>H做空、ROC<-H做多，否则原多仅ROC<E保留、原空仅ROC>-E保留，等号退出，入场优先。趋势、sample-logvol6cap.05625及成熟资金费仅筛选新/反向入场，原同方向仓位保留。固定budgetVW9 R.0075/M4age36/minlag1h；预算min(.0002,.0075*过去9日样本logvol*最近合格实际结算间隔小时/24)，不使用未来费率或固定8小时间隔推断。BTC固定ROC29 H.03/exit.005/confirm5H.0025/entryVW10cap.0275。

原始wholebank权重[1,1]完整保留：资本3750/15000合18750、初始资金占比20:80；入场目标875/3500合4375，占23.3333%。闲置现金保留，不归一化、不线性缩放数量/NAV、不转账、再平衡或交叉保证金；同时间轴相加真实银行美元NAV，不平均收益或Sharpe。同资本/额度持有及现金对照保留，未采用到原冻结账户。

- native_ETH_JointEWM15_FastROC4_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益11.98521974%/11.08737371%/10.19007861%；完整连续OOS整体DD3=3.95535126%；盈利完整30日折10/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointEWM15_FastROC6_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益3.89252125%/3.41546900%/2.93868401%；完整连续OOS整体DD3=6.30390565%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointEWM17_FastROC4_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益10.49791610%/9.56507154%/8.63272761%；完整连续OOS整体DD3=4.44845699%；盈利完整30日折9/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointEWM17_FastROC6_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益1.58139274%/1.03488965%/0.48865314%；完整连续OOS整体DD3=7.67409478%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_H003_ETH_JointEWM15_FastROC4_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍成本收益12.61594263%/11.68575830%/10.75603967%；完整连续OOS整体DD3=3.69057578%；盈利完整30日折10/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据[]。

- parent_BTC29_H003_ETH_JointEWM15_FastROC6_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益6.14178384%/5.54823453%/4.95492398%；完整连续OOS整体DD3=4.67869827%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointEWM17_FastROC4_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍成本收益11.42609972%/10.46791657%/9.51015886%；完整连续OOS整体DD3=4.37232681%；盈利完整30日折10/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据[]。

- parent_BTC29_H003_ETH_JointEWM17_FastROC6_H002_Exit0075_Lag3_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益4.29288103%/3.64377105%/2.99489929%；完整连续OOS整体DD3=5.75091450%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、预定两参数完整敏感性与1/2/3倍成本压力已实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01为反复使用开发历史：33日闭合背景、13×30日+1尾日；近期40日8×5、扩展21日5/5/5/6。无拟合/标签，只用当时闭合价格/ADV/波动及成熟过去资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤来自完整连续OOS净值。逐折/变体净收益、回撤、Sharpe、Calmar、交易、成本占比及基准见report/exports。旧历史不能称未触碰最终测试集；完整试验数量保留，多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过2、淘汰6，组合通过2、组件通过0。预定代表三倍成本累计收益9.51015886%，整体回撤4.37232681%。4个新组合形成4条完整三成本路径；预定共同中心/已存对照范围旧NAV别名2项、新有效路径6条；后验上一完整批次加既有对照范围旧匹配2项、新路径6条，并非全历史全局查重或独立alpha数量。通过门槛且三档成本四指标同步改善旧中心的升级0个；旧中心三成本四指标弱支配4/4个新组合。

完整九格和相邻边/边界极值/图保留，旧分类不重finish，局部近期比例不能替代整体资格；实际节点自己的入场、保留、退出、趋势/波动/资金费筛选及成交计数见ewm_fastroc_activation_diagnostic，不套用其他节点仓位或未登记反事实收益。组合九格三倍净正点数9/9、Sharpe正点数9/9仅为该固定历史的描述，不把单个最佳点称参数稳健。

成本包含5bp单边手续费假设、1bp半价差、2bp滑点、lot-floor/tick/minnotional、滞后20日quoteADV与波动平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立银行抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，成本容量模型不等于真实成交。

原candidate窗口['2026-12-10T16:30:00Z', '2026-12-10T18:30:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 3.5047328156144752, '2': 3.413638544954445, '3': 3.3224892081694213}。

原l4h02窗口['2026-12-10T18:10:00Z', '2026-12-10T20:10:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 2.900659218992363, '2': 2.80718399146922, '3': 2.713642176846087}。

原fewm窗口['2026-12-10T18:10:00Z', '2026-12-10T20:10:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 1.976577689278547, '2': 1.9338034716296582, '3': 1.8910257693940835}。

原SMA窗口['2026-12-10T16:30:00Z', '2026-12-10T18:30:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮四个原账户均只追加闭合分钟mark，资金费/日决策/新成交0；各自本金、现金、数量、desired、交易和已计成本保持连续，没有首笔重开、调仓或研究参数采用。三原永续Dec10_16真实1796918400001000000ns结算此前已各6行完整一次，本轮不重记；原08和00资金费/00:01日决策也各一次保留。C原BTC-.012/ETH-2.079，L4原BTC-.006/ETH-2.981，FEWM原BTC-.009/ETH0各自独立，不复制金额或数量。SMA原Float规则及旧累计亏损保留。

全部reserve前绑定53份首次来源、每个自身完整packet/state/report/原normalizer及真实SPOT92 exact91；full91/exact90和full89/full88/full87/full86/full85/full84逐条核对。16结算最早BTC GET=2026-12-11T14:03:00.436771Z、ETH GET=14:03:05.514734Z、原文档=14:03:05.516840Z；原NS/rate/mark/响应SHA及GET/文档UTC分别保留，后来的GET或空new_first_sources不能替代最早来源。三永续仍各1完整30日折、9项独审及3类故障拒绝，未达180天/六折，SMA也不足180天。此为延迟shadow重建，与十策略真实报价模拟分列，没有真实订单。

下一SMA/C ['2026-12-10T18:30:00Z', '2026-12-10T20:30:00Z']，LF ['2026-12-10T20:10:00Z', '2026-12-10T22:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，保留首次来源53份。任何下一reserve前重绑自身新完整分钟、当前state/report及原核，按实际完整GET确定事件和来源数量，不照抄本轮计数；16已完成不可重记，不复制金额或重开本金。SMA可复用真实92 exact91，仍须自身新输入绑定。

20个完成ID、40条事件归档。公共GET实际失败0次，非零原生准备阶段[]均按原退出码、响应及必要源码留档；未重新执行已完成模型或账户窗口。全部正负折/成本场景/变体、完整账本、冻结规则、登记、必要代码/实际命令/数据哈希保留；日NAV无损gzip、图实际查看。只读监控不回测、产生成交或改变冻结规则/本金/持仓，不重新部署网页或创建定时任务。

只读访问[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)，访问UTC/版本SHA/原响应见primary_source_access，下载代码未执行。下轮先读全登记和结论，以经济依据预定新配置，不精确重跑完成配置，不按当前收益修改门槛。

按已定义网格的同ROC中间EWM窗口对照，4个新组合中1个在三档成本下四指标均不差且至少一项更好。所有组的差值及月折数见same_horizon_ewm_comparison；这只是同一开发历史、已定义节点的只读解释，不是独立验证，也不代表超过全局旧中心。
