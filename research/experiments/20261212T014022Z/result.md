# ETH 退出缓冲与 fastROC 的固定lag5交互验证

本轮预定退出缓冲E[.00625,.0075,.00875]（0.625%/0.75%/0.875%）× fastROC L[4,5,6]完整九格，代表E.00625/L4在看本轮结果之前固定。前轮lag5两组合历史通过但未实现全局四指标升级；本轮检验退出持仓延续与换手成本的交互，不按本轮收益换代表、扩网格或改门槛。完整读取53918条事件/26804个ID、741份既往完整结论；初始16具体配置缺实际结果0。全部既有真实配置只读复用，新参数分别reserve/finish。

固定ETH EWM16 beta15/17、参考lag5完整日、rawstrength.0075（不按lag归一化），H.02、entrysamplelogvol6cap.05625、budgetVW9R.0075/M4age36/minlag1h。ROC仅取i-1与i-1-L；ROC>H空、ROC<-H多，入场优先；否则原多仅ROC<E保留、原空仅ROC>-E保留，等号退出。趋势/波动/成熟过去资金费仅筛选新或反向入场，同向保留。EWM按有限16个闭合价格的beta权重归一、与同窗口前lag5均值比值确认方向；资金费预算min(.0002,.0075*过去9日样本logvol*最近合格实际间隔小时/24)，不用未来费率或固定8小时预算。BTC固定ROC29 H.03/exit.005/confirm5H.0025/entryVW10cap.0275。九个钱算/核算模块字节不变。

独立银行3750/15000，总18750USDT，初始20:80；单次目标875/3500，总4375占23.3333%。raw wholebank权重[1,1]保留原值，不归一化，不缩放旧数量/NAV，不转账、再平衡、跨保证金或采用到原冻结账户。全局旧中心明确为lag3/E.0075/L5；同ROC的lag5/E.0075轴线另作匹配比较，两种解释分开。

- native_ETH_JointExit0.00625_FastROC4_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍收益=[15.464043409536998, 14.259323585564388, 13.055049118358465]%；整体DD3=3.70496107%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointExit0.00625_FastROC5_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍收益=[15.933389748203798, 14.864571509533908, 13.795812336697356]%；整体DD3=4.84484804%；完整正月折12/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointExit0.00625_FastROC6_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍收益=[10.08845180167064, 9.28376947700067, 8.479484035230712]%；整体DD3=5.34627454%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointExit0.00875_FastROC4_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointExit0.00875_FastROC5_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍收益=[16.285507920757404, 15.215121679653265, 14.145042520615835]%；整体DD3=4.66394501%；完整正月折12/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointExit0.00875_FastROC6_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N3500_391d：rejected；1/2/3倍收益=[7.965800293179948, 7.15633150876156, 6.347404099743148]%；整体DD3=7.27684018%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- parent_BTC29_H003_ETH_JointExit0.00625_FastROC4_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.399001566961967, 14.223318200398062, 13.048016070447478]%；整体DD3=3.26037616%；完整正月折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointExit0.00625_FastROC5_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.774478637895406, 14.707516539573673, 13.64062664511858]%；整体DD3=4.56774242%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointExit0.00625_FastROC6_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍收益=[11.098528280668884, 10.242874913547094, 9.387564003945293]%；整体DD3=3.41075394%；完整正月折8/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。
- parent_BTC29_H003_ETH_JointExit0.00875_FastROC4_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointExit0.00875_FastROC5_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[16.056173175938284, 14.987956675669167, 13.920010792253379]%；整体DD3=4.42311973%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointExit0.00875_FastROC6_H002_Lag5_EWM16_Strength0075_Cap005625_R0075_VW9_M4_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍收益=[9.400407073876327, 8.540924538955785, 7.681900055555246]%；整体DD3=5.04076744%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。

按时间walk-forward、两参数完整敏感性及1/2/3倍成本已实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01是反复使用开发历史：33日闭合背景、13×30日+1尾日，近期40日8×5、扩展21日5/5/5/6。无拟合或标签，信号仅用当时闭合价格/ADV/波动和成熟实际资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤计算完整连续OOS净值。逐折和全部变体收益/回撤/Sharpe/Calmar/交易/成本占比及持有现金基准保存report/exports。旧历史不能称未触碰最终测试集；多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过4、淘汰8，其中组合通过4。预定代表3倍成本收益13.04801607%，整体回撤3.26037616%。全局三档成本四指标升级0个。6个新组合形成6条完整三成本路径；预设对照范围旧NAV别名0、新有效路径12；追加完整前轮与既有对照范围旧匹配0、新路径12，并非全历史全局查重或独立alpha数量。同ROC中间退出缓冲的6个匹配组有4个三档四指标局部改善，仅为同一开发历史的描述，不能代替资格门槛。九格3倍净正/Sharpe正点数分别9/9、9/9；边界和cliff保留，不把局部近期比例当整体通过率。

成本为单边手续费5bp假设、半价差1bp、滑点2bp、lot/tick/minnotional及滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力，收入不放大；独立抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位和小时内路径，不能称真实成交或完整清算证明。

原candidate窗口['2026-12-10T22:30:00Z', '2026-12-11T00:30:00Z']：原日事件1，资金费记录6，新模拟成交0，累计收益{'1': 3.707385535236818, '2': 3.6162912645767875, '3': 3.525141927791764}。

原l4h02窗口['2026-12-11T00:10:00Z', '2026-12-11T02:10:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': 3.328395228847847, '2': 3.2349200013247037, '3': 3.141378186701549}。

原fewm窗口['2026-12-11T00:10:00Z', '2026-12-11T02:10:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': 2.013043837289752, '2': 1.9702696196408631, '3': 1.9274919174052885}。

原SMA窗口['2026-12-10T22:30:00Z', '2026-12-11T00:30:00Z']：原日事件1，资金费记录0，新模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮C按自己的冻结规则计入Dec11_00资金费6行与00:01日事件1；L4/FEWM之前各6行结算和原日事件保持一次，本轮只mark。C现金流用其自己结算前signed_units、原rate/mark和成本倍数核对，不复制LF金额。SMA用真实SPOT93 exact92，full91/exact90/full89/full88/full87/full86/full85/full84全部逐条前缀核对；从原现金/数量/desired/交易/成本续接，原Float每日simulate AST完全相同，完成1个UTC日事件、2个资产日决策（各成本共6个），不重开本金或强制平仓。任何研究或账户reserve前即绑定54份最早来源、各自完整新分钟/state/report/原核，以及C自己的闭合日和0001执行参考；不是套用LF日信号或价格。Dec11_00实际NS1796947200000000000，最早BTC GET2026-12-11T22:07:07.248969Z、ETH22:07:08.291055Z、文档22:07:08.294692Z分别保留，后来GET或空new_first_sources不能覆盖。三永续各1完整30日折、9项独审及3类故障拒绝，仍未成熟180天/六折；SMA也不足180天。这是延迟shadow重建，与十策略真实报价模拟分列，没有真实订单。

下一SMA/C ['2026-12-11T00:30:00Z', '2026-12-11T02:30:00Z']，LF ['2026-12-11T02:10:00Z', '2026-12-11T04:10:00Z']，均只mark；实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，保留最早来源54份、当前无新增最早源。真实full93 exact92可复用背景，任何下一reserve仍须另绑自身完整新分钟、当前state/report、原核和所有最早实际响应，核对重叠与闭合；不能重复已完成午夜、照抄旧计数、重置本金或采用研究参数。

24个完成ID、48条登记事件归档。实际公开GET失败0次，非零原生阶段['exit_activation_initial', 'confirmation_path_initial']逐项保留。两项附加只读断言迁移错误已按各自原生失败源码/回执修正并通过，首份真实回测和42份绑定源码保持原哈希，没有重跑模型或账户窗口。全部正负折/成本场景/变体、完整账本、冻结规则、登记、必要代码、原生命令及哈希保留；日NAV无损gzip，图实际查看。只读监控只汇总已有报告/账户，按同一主分支锁执行系统python3 snapshot/check，不回测、产生成交或改规则/本金/持仓，不重新部署或新增定时任务。[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)和[官方REST字段说明](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)访问UTC/源版本SHA/实际响应见primary_source_access及official_browser_source，下载代码未执行。
