# ETH 较长成熟资金费中位数与历史时限验证

经济假设：更长M4/5/6中位数可降低短时资金费噪声，较宽时限保证有足够真实已成熟结算。本轮固定ETH资金费M[4, 5, 6]、maxAge60h × BTC29 primary H[0.03, 0.030625, 0.03125]；ETH ROC5及1小时成熟延迟不变，available<=signal，不使用未来资金费。时限按预定60/48优先顺序，仅依完整配置可用性选择，无本轮收益选择。

BTC exit.005 confirm5H.0025 VW10cap.0275；ETH ROC5/H.02exit.0075 longonly EWM16lag3strength.0075 VW6cap.05625 minlag1h R.0075BudgetVW9固定。资金费预算仍按最新已知实际结算间隔，不假定8小时。旧M4age36同BTC四对照在reserve前固定；新网格同时改变M和固定max-age，不称只改变M的旧对照。本轮同ageM4参考也预先固定，M5/6相对它的保存结果对比见same_age_M4_saved_comparisons.json，未重新计算策略。

原始完整银行权重[1,1]，本金3750/15000共18750，初始20:80；目标875/3500共4375占23.3333%，闲置现金保留，不归一化、不缩放旧净值/数量、不转账、不交叉保证金、不再平衡、不采用到冻结账户。9个资金核算模块字节精确复用，仅策略spec参数改变。

12个新具体配置逐spec保存并reserve成功，实际执行9个ETH原生成本模拟、27个组合成本场景；独立审计并finish后9 passed/3 rejected。8项旧结果、24个旧成本场景只读。预定代表为M5/BTC3%，无按本轮结果重选；全部正负结果和失败判据保留，旧分类不改。

- native_ETH_entry_funding_settlement_count_4_age60_N3500_391d：rejected；成本1/2/3倍净收益6.17152127%/5.84284829%/5.51410175%，连续整体DD3 1.34651814%，盈利30日折7/13，近期40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_entry_funding_settlement_count_5_age60_N3500_391d：rejected；成本1/2/3倍净收益5.10254608%/4.81911841%/4.53571428%，连续整体DD3 1.34651814%，盈利30日折6/13，近期40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_entry_funding_settlement_count_6_age60_N3500_391d：rejected；成本1/2/3倍净收益5.87625675%/5.54338988%/5.21045041%，连续整体DD3 1.34651814%，盈利30日折7/13，近期40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_FundM4_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.96498386%/7.49013796%/7.01525817%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_FundM5_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.10980370%/6.67115406%/6.23254820%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_FundM6_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.72877224%/7.25057123%/6.77233710%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_FundM4_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.87173084%/7.39748843%/6.92321209%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_FundM5_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.01655068%/6.57850452%/6.14050212%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_FundM6_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.63551922%/7.15792170%/6.68029102%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_FundM4_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.87173084%/7.39748843%/6.92321209%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_FundM5_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.01655068%/6.57850452%/6.14050212%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_FundM6_Age60_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.63551922%/7.15792170%/6.68029102%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

Walk-forward、两参数敏感性与1/2/3倍成本压力均实际完成并独立审计。391天为复用开发历史2025-10-19T00:01..2026-11-14T00:01，33日闭合背景；13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。参数/权重/边界/失败门槛均预定，无本轮拟合或未来标签，不称未触碰最终测试集。各折继承现金数量，终止退出计成本，整体DD取完整连续NAV；逐折逐变体、邻接警示与边界极值见report/exports/图。旧宽期限失败保留，未在本轮结果上扩展网格；试验数不等于独立alpha试验数，DSR/PBO、独立未来显著性与稳定实盘盈利未证。

完整NAV哈希比较：预定旧对照下别名4项，新增不同全成本路径6条；9格父组合有6条不同路径，同一路径只计一份路径证据。旧M4age36四对照见previous_ETH_M4_controls.json；全成本收益/回撤/Sharpe/Calmar严格同步改善0项，旧对照弱支配8项。组件和组合按自身门槛独立分类，累计正收益不改写失败判据。

补充后验只读排重：对上一轮全部12项结果及已有旧对照比较三种成本的完整f64 NAV哈希，当前12项全部已有路径匹配，扩展范围新增经济路径0。它不是事前新增基准或新回测，也没有按收益挑选旧条目；原预登记对照范围的4个别名/6条相对新路径仍单列。详见previous_round_full_NAV_alias_verification.json，参数、权重、分类与report原字节不改。

成本包括5bp手续费假设、1bp半价差、2bp滑点、真实lot数量/滞后20日quoteADV与波动平方根冲击、tick/lot/minnotional及参与率<=.001。真实永续资金费支出按倍数压力、收入不放大，独立保证金及小时不利mark代理，无现货借币需求；缺历史L2/TCA与完整保证金档位，容量假设不等于实际成交能力。组合相加共同时间轴美元NAV，不平均收益或Sharpe；各成本交易数、费用分项/占比和同期持有/现金对照见report/exports，现金收益0。

原candidate窗口['2026-12-08T18:30:00Z', '2026-12-08T20:30:00Z']：日事件0、资金费0、成交0；累计收益{'1': 3.777835745082192, '2': 3.688487499472659, '3': 3.599084187738155}。

原l4h02窗口['2026-12-08T20:10:00Z', '2026-12-08T22:10:00Z']：日事件0、资金费0、成交0；累计收益{'1': 2.4169634694809705, '2': 2.342957751277708, '3': 2.2687294651495105}。

原fewm窗口['2026-12-08T20:10:00Z', '2026-12-08T22:10:00Z']：日事件0、资金费0、成交0；累计收益{'1': 1.9892916357601598, '2': 1.9465593057630182, '3': 1.9038234911791907}。

原SMA窗口['2026-12-08T18:30:00Z', '2026-12-08T20:30:00Z']：日事件0、资金费0、成交0；累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

四个原窗口本轮只追加闭合mark，日/资金费/成交0。原本金、各币种各成本现金/数量/desired/已付费用与完整NAV前缀连续。三永续Dec8_16各6行此前已记一次，priorC6按自身BTC/ETH空头，priorLF12保留ETH零仓，真实16费率/mark/NS和支出压力/收入不放大均复核，本轮不重结算。原Float SMA65/1%/75:25/10bp与full90/exact89/full88/full87/full86/full85/full84真实前缀不变，未来SMA原日事件先真实full91/exact90再reserve。仍仅1完整30日折、9项独审和3类故障拒绝，未达180天/六折；延迟shadow取得时间晚于执行参考，与十策略真实报价模拟分列，未下真实订单。

下轮SMA/C ['2026-12-08T20:30:00Z', '2026-12-08T22:30:00Z']，LF ['2026-12-08T22:10:00Z', '2026-12-09T00:10:00Z']；原日事件{'candidate': [], 'l4h02': ['2026-12-09T00:01:00Z'], 'fewm': ['2026-12-09T00:01:00Z'], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，首次来源48份。本轮绑定前47份最早GET/文档UTC、实际NS/rate/mark/响应SHA原样保留；新发现下一窗口结算的最早成功GET与稍晚文档UTC另存next_new_funding_first_GET_provenance.json，来源数由实际GET推导，未假定48或固定8小时。所有下轮信息只为元数据，未提前reserve或执行下一窗口。

下一轮LF跨Dec9午夜资金费及00:01原冻结日决策：先获取真实完整窗口输入、绑定各自原冻结日核，再单独reserve；按各自原仓位与实际事件时间/费率/mark记资金费，随后才做日决策，不能套用C仓位或旧金额。下一SMA/C仍仅mark，复用真实full90/exact89；未来SMA日决策需要真实full91/exact90后才reserve。本轮未产生下一窗口模拟成交，研究M/age不采用到原账户。

公共GET实际失败1次，非零阶段['collect_resume_attempt01', 'collect_attempt01']；真实响应、失败与命令回执保留。金融和每原账户窗口均仅执行一次；24个完成ID、48条原始事件已核验。23520行日NAV逐字节无损gzip，完整账本/冻结规则/登记/所有结果与SHA保留，敏感性图已实际查看。

本轮汇总在回测/账户全部完成后遇到旧的下一窗口空日事件断言，与预绑定LF0001日决策冲突；随后恢复脚本首次误用缺少numpy的系统解释器，导入即失败，未处理账本。两次失败原回执/源代码/完整输出均保留；之后用既有研究虚拟环境仅从已保存GET续写元数据，禁止新增请求或金融/账户执行，48份首次来源字节与时间戳不改，绑定collect.py原字节不改。恢复核验见collector_recovery/saved_only_resume_verification.json。

下一批依据：按完整盈利折、近期/扩展期、成本、敏感性和匹配M4age36/同ageM4对照判断较长窗口假设，不以累计正收益重写分类。后续先固定有经济理由的新约束或完整权重组合，完整配置查重并优先复用既有NAV，不重跑本轮精确配置。

本轮实际查阅[Binance官方资金费](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)与[现货K线](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market)，访问2026-12-09；字段、版本/SHA见official_browser_source.json、primary_source_access.json和真实捕获回执，不使用文档示例行情。
