# ETH 趋势参考间隔与 fastROC 观察期交互验证

预定有限归一EWM16 beta15/17的参考间隔D[2,3,4]完整日 × fastROC完成天数L[4,5,6]完整九格；代表D4/L4在本轮收益前固定。参考间隔改变趋势比值累计跨度和确认滞后，ROC改变反转偏离跨度，可能减少噪声或漏掉机会；不假定收益单调，不按当前结果换代表、扩网格或调整失败门槛。原始斜率门槛.0075保留，不除以D作日均化。

完整读取53802条事件/26746个ID与739份历史结论，初始16项无缺真实回测项。复用5个旧组合点，本轮8份新spec逐项reserve成功后计算：新ETH组件4个、组合4个，原生成本模拟12次、组合成本场景12个，全部结果独审并finish。9个钱算模块字节不变。3个真实闭合价格的参考间隔/加权斜率公式核对、3个ROC公式检查和各391个固定strength/cap/H-E真实记录原语检查只是工程验证，不是额外策略回测或独立证据。

有限EWM16按beta^j加权最近16个完整闭合价格并除以权重和；参考均值按同一窗口和beta向前D日计算。当前均值/参考均值-1>.0075为多方向、<-.0075为空方向，等号为0，保持原始比值门槛不按D缩放。固定H.02/E.0075：ROC>H做空、ROC<-H做多，否则原多仅ROC<E保留、原空仅ROC>-E保留，等号退出、入场优先；趋势、sample-logvol6cap.05625与成熟资金费只筛选新或反向入场，同方向仓位保留。固定budgetVW9 R.0075/M4age36/minlag1h；预算min(.0002,.0075*过去9日样本logvol*最近合格实际结算间隔小时/24)，不用未来费率或固定8小时间隔推断。BTC固定ROC29 H.03/exit.005/confirm5H.0025/entryVW10cap.0275。

原始wholebank权重[1,1]保留：资本3750/15000合18750、初始资金占比20:80；入场目标875/3500合4375占23.3333%。闲置现金保留，不归一化、不线性缩放数量/NAV、不转账、再平衡或交叉保证金；同时间轴相加真实银行美元NAV，不平均收益或Sharpe。同资本/额度持有及现金对照保留，不采用到任何原冻结账户。

- native_ETH_JointLag2_FastROC4_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益2.29854165%/1.74849570%/1.19898231%；完整连续OOS整体DD3=5.55635822%；盈利完整30日折4/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointLag2_FastROC6_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益-2.46217337%/-2.67262228%/-2.88272124%；完整连续OOS整体DD3=6.33624035%；盈利完整30日折4/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['positive_all_costs', 'ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'gross_plus_funding_to_cost1_gte2_5', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointLag4_FastROC4_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益13.79914858%/12.66871049%/11.53862105%；完整连续OOS整体DD3=3.80517457%；盈利完整30日折10/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointLag4_FastROC6_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍成本收益1.22166194%/0.61482602%/0.00825657%；完整连续OOS整体DD3=7.59733053%；盈利完整30日折7/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_H003_ETH_JointLag2_FastROC4_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益4.86660016%/4.21465590%/3.56316262%；完整连续OOS整体DD3=4.37889066%；盈利完整30日折8/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointLag2_FastROC6_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益1.05802814%/0.67776150%/0.29779978%；完整连续OOS整体DD3=4.84949571%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_H003_ETH_JointLag4_FastROC4_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍成本收益14.06708570%/12.95082773%/11.83487362%；完整连续OOS整体DD3=3.26037616%；盈利完整30日折11/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据[]。

- parent_BTC29_H003_ETH_JointLag4_FastROC6_H002_Exit0075_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍成本收益4.00509639%/3.30772015%/2.61058203%；完整连续OOS整体DD3=5.21937286%；盈利完整30日折8/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、预定两参数完整敏感性与1/2/3倍成本压力已实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01为反复使用开发历史：33日闭合背景、13×30日+1尾日；近期40日8×5、扩展21日5/5/5/6。无拟合/标签，只用当时闭合价格/ADV/波动及成熟过去资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤来自完整连续OOS净值。逐折/变体净收益、回撤、Sharpe、Calmar、交易、成本占比及基准见report/exports。旧历史不能称未触碰最终测试集；完整试验数量保留，多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过1、淘汰7，组合通过1、组件通过0。预定代表三倍成本累计收益11.83487362%，整体回撤3.26037616%。4个新组合形成4条完整三成本路径；预定共同中心/已存对照范围旧NAV别名0项、新有效路径8条；后验上一完整批次加既有对照范围旧匹配0项、新路径8条，并非全历史全局查重或独立alpha数量。通过门槛且三档成本四指标同步改善旧中心的升级0个；旧中心三成本四指标弱支配4/4个新组合。

完整九格和相邻边/边界极值/图保留，旧分类不重finish，局部近期比例不能替代整体资格；实际节点自己的入场、保留、退出、趋势/波动/资金费筛选及成交计数见lag_fastroc_activation_diagnostic，不套用其他节点仓位或未登记反事实收益。组合九格三倍净正点数9/9、Sharpe正点数9/9仅为该固定历史的描述，不把单个最佳点称参数稳健。

成本包含5bp单边手续费假设、1bp半价差、2bp滑点、lot-floor/tick/minnotional、滞后20日quoteADV与波动平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立银行抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，成本容量模型不等于真实成交。

原candidate窗口['2026-12-10T18:30:00Z', '2026-12-10T20:30:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 3.4577414156144792, '2': 3.366647144954449, '3': 3.2754978081694475}。

原l4h02窗口['2026-12-10T20:10:00Z', '2026-12-10T22:10:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 3.1033870689923804, '2': 3.009911841469215, '3': 2.91637002684606}。

原fewm窗口['2026-12-10T20:10:00Z', '2026-12-10T22:10:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': 1.9868640892785505, '2': 1.9440898716296617, '3': 1.901312169394087}。

原SMA窗口['2026-12-10T18:30:00Z', '2026-12-10T20:30:00Z']：日事件0、资金费记录0、模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮四个原账户均只追加闭合分钟mark，资金费/日决策/新成交0；各自本金、现金、数量、desired、交易和已计成本连续，没有首笔重开、调仓或研究参数采用。三原永续Dec10_16真实1796918400001000000ns结算此前已各6行一次，本轮不重记，原08/00资金费和00:01日决策也各一次保留。C原BTC-.012/ETH-2.079，L4原BTC-.006/ETH-2.981，FEWM原BTC-.009/ETH0各自独立，不复制金额或数量。SMA原Float规则及旧累计亏损保留。

所有reserve前已绑定53份最早来源、各自完整packet/state/report/原normalizer和真实SPOT92 exact91，full91/exact90及full89/full88/full87/full86/full85/full84逐条核对。16结算最早BTC GET=2026-12-11T14:03:00.436771Z、ETH GET=14:03:05.514734Z，文档=14:03:05.516840Z；原NS/rate/mark/原响应SHA和GET/文档UTC分别保留。后来的GET或空new_first_sources不能覆盖既有最早来源。三个原永续仍各1完整30日折、9项独审及3类故障拒绝，未达180天/六折，SMA也不足180天；这是延迟shadow重建，与十策略真实报价模拟分列，没有真实订单。

下一SMA/C ['2026-12-10T20:30:00Z', '2026-12-10T22:30:00Z']，LF ['2026-12-10T22:10:00Z', '2026-12-11T00:10:00Z']；原日事件{'candidate': [], 'l4h02': ['2026-12-11T00:01:00Z'], 'fewm': ['2026-12-11T00:01:00Z'], 'SMA': []}，真实待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，保留首次来源54份。下一LF窗口跨UTC午夜和原00:01决策；所有新增实际结算NS/rate/mark、最早GET与文档UTC及响应SHA已保存，当前不计入现金，也没有提前运行该决策。任何下一reserve前必须绑定L4/FEWM各自完整新分钟、当前state/report/原核、真实资金费源、闭合日累积与00:01执行参考，并验证旧上下文衔接，不能把其他账户的金额、数量或日信号复制过去。下一C/SMA窗口不跨午夜，仍可复用真实92 exact91及各自新分钟输入；之后若跨原SMA日决策，须按当时任务要求取得独立真实SPOT背景，不拼造新日。不照抄本轮零计数，不重记已完成16结算，不重开本金。

20个完成ID、40条事件归档；公开GET实际失败1次，非零原生阶段[]按原生退出码/响应/源码留档；没有重跑已完成模型或账户窗口。全部正负折/成本场景/变体、完整账本、冻结规则、登记、必要代码/实际命令/数据哈希保留，日NAV无损gzip、图实际查看。只读监控只汇总已有报告和账户，不回测、产生成交或改冻结规则/本金/持仓，不重新部署或创建重复定时任务。

只读访问[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)，访问UTC/版本SHA/原响应见primary_source_access，下载代码未执行。下轮先读全登记和结论，以经济依据预定新配置，不精确重跑已完成配置，不按当前收益改门槛。

按已定义网格的同ROC中间参考间隔对照，4个新组合中1个在三档成本下四指标均不差且至少一项更好。所有组的差值及月折数见same_horizon_lag_comparison；这只是同一开发历史、已定义节点的只读解释，不是独立验证，也不代表超过全局旧中心。
