# ETH 更快成熟资金费中位数与 BTC 趋势组合验证

经济假设：最新1/2/3笔已成熟结算的资金费中位数可能更快响应资金费支出上升，改善新开仓成本约束。本轮预定ETH资金费中位数M[1, 2, 3] × BTC29 primary H[0.03, 0.030625, 0.03125]；ETH反转ROC固定5日，其余完整规则固定，同BTC仅ETH改回M4的四项旧对照在reserve前固定。1小时成熟延迟和available<=signal始终保持，未使用未来资金费。

BTC exit.005 confirm5H.0025 VW10cap.0275；ETH ROC5/H.02 exit.0075 longonly EWM16lag3strength.0075 VW6cap.05625 age36minlag1h R.0075BudgetVW9。资金费预算仍按最新已知实际结算间隔小时数计算，不假定8小时。原始完整银行权重[1,1]，本金3750/15000共18750，初始20:80；目标875/3500共4375占23.3333%，保留闲置现金，不归一化、不缩放旧净值或仓位、不转账、不交叉保证金、不再平衡、不采用到冻结账户。

12个新具体配置逐spec保存并reserve成功，实际执行9个ETH原生成本模拟及27个新组合场景；独立审计并finish后9 passed/3 rejected。8项旧结果、24个旧成本场景只读，旧分类不改；全部正负结果和失败判据保留。预定代表仅为M2/BTC3%，无按本轮结果重选。

- native_ETH_entry_funding_settlement_count_1_N3500_391d：rejected；成本1/2/3倍净收益5.87625675%/5.54338988%/5.21045041%，连续整体DD3 1.34651814%，盈利30日折7/13，近期40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_entry_funding_settlement_count_2_N3500_391d：rejected；成本1/2/3倍净收益5.10254608%/4.81911841%/4.53571428%，连续整体DD3 1.34651814%，盈利30日折6/13，近期40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_entry_funding_settlement_count_3_N3500_391d：rejected；成本1/2/3倍净收益4.77686236%/4.53342003%/4.29024779%，连续整体DD3 1.34651814%，盈利30日折5/13，近期40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_FundM1_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.72877224%/7.25057123%/6.77233710%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_FundM2_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.10980370%/6.67115406%/6.23254820%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_FundM3_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益6.84925673%/6.44259536%/6.03617500%，连续整体DD3 1.19282672%，盈利30日折11/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_FundM1_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.63551922%/7.15792170%/6.68029102%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_FundM2_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.01655068%/6.57850452%/6.14050212%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_FundM3_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益6.75600370%/6.34994582%/5.94412892%，连续整体DD3 1.19282672%，盈利30日折11/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_FundM1_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.63551922%/7.15792170%/6.68029102%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_FundM2_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益7.01655068%/6.57850452%/6.14050212%，连续整体DD3 1.19282672%，盈利30日折12/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_FundM3_N875_3500_raw1_1_391d：passed；成本1/2/3倍净收益6.75600370%/6.34994582%/5.94412892%，连续整体DD3 1.19282672%，盈利30日折11/13，近期40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据[]。

Walk-forward、两参数敏感性与1/2/3倍成本压力均实际完成并独立审计。391天为复用开发历史2025-10-19T00:01..2026-11-14T00:01，33日已闭合背景；13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。参数、权重、边界和失败门槛均预定，无本轮拟合或未来标签，不称未触碰最终测试集。各折继承现金数量，终止退出计成本，整体DD取连续完整NAV；逐折、逐变体、邻接警示和边界极值见report/exports/图。旧宽期限失败仍保留，未在本轮结果上扩展网格；试验数不等于独立alpha试验数，DSR/PBO、独立未来显著性及稳定实盘盈利未证。

完整净值哈希比较：预定旧对照下别名0项，新增不同全成本路径9条；9格父组合有6条不同路径，同一路径只计一份路径证据。同BTC ETH M4四对照见previous_ETH_M4_controls.json；全成本收益/回撤/Sharpe/Calmar严格同步改善0项，旧对照弱支配12项。原BTC H3%/ETH ROC5M4中心另列；组件和父组合按自身门槛独立分类，累计正收益不覆盖失败判据。

成本包括5bp手续费假设、1bp半价差、2bp滑点、实际lot数量/滞后20日quoteADV与波动平方根冲击、tick/lot/minnotional及参与率<=.001；真实永续资金费支出按倍数压力、收入不放大，独立保证金及小时不利mark代理，无现货借币需求。缺历史L2/TCA与完整保证金档位，容量假设不等于实际成交能力。组合按共同时间轴相加美元NAV，不平均收益或Sharpe；每配置各成本的交易数、费用分项、成本占比及同期持有/现金对照见report与exports，现金收益0。

原candidate窗口['2026-12-08T16:30:00Z', '2026-12-08T18:30:00Z']：日事件0、资金费0、成交0；累计收益{'1': 3.8427561950821865, '2': 3.7534079494726758, '3': 3.6640046377381497}。

原l4h02窗口['2026-12-08T18:10:00Z', '2026-12-08T20:10:00Z']：日事件0、资金费0、成交0；累计收益{'1': 2.403169469480959, '2': 2.329163751277741, '3': 2.254935465149499}。

原fewm窗口['2026-12-08T18:10:00Z', '2026-12-08T20:10:00Z']：日事件0、资金费0、成交0；累计收益{'1': 1.9672212357601637, '2': 1.9244889057630221, '3': 1.8817530911791946}。

原SMA窗口['2026-12-08T16:30:00Z', '2026-12-08T18:30:00Z']：日事件0、资金费0、成交0；累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

四个原窗口本轮均只增加闭合mark，日事件/资金费/成交均0；原本金、每币种每成本现金/数量/desired/已付费用和完整NAV前缀连续。三永续Dec8_16各6行此前已记一次，priorC6使用自身BTC/ETH空头，priorLF12保留ETH零仓行；真实16费率、mark、NS及负支出压力/收入不放大已逐行复核，本轮不再结算，不套用旧08金额。原Float SMA65/1%/75:25/10bp与full90/exact89/full88/full87/full86/full85/full84真实前缀不变，未来日事件先真实full91/exact90再reserve。仍仅1完整30日折、9项独审和3类故障拒绝，未达180天/六折；取得时间晚于执行参考的延迟shadow与十策略真实报价模拟分列，未下真实订单。

下轮SMA/C ['2026-12-08T18:30:00Z', '2026-12-08T20:30:00Z']，LF ['2026-12-08T20:10:00Z', '2026-12-08T22:10:00Z']；日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，首次来源47份。全47既有来源最早成功GET UTC、稍晚文档UTC、实际NS/rate/mark/响应SHA原样保留，按实际GET刷新而非假定8小时；下轮信息仅为元数据，未执行下一窗口。SMA仅mark时复用真实full90/exact89prefix与预备模板，未来Dec9原日事件先真实full91/exact90prefix再reserve。

公共GET实际失败4次，非零阶段['prepare_attempt01']；原始响应、失败回执和源代码均留存。预检ETH曾连续3次TLS35，无reserve或金融/账户计算；仅固定TLS1.2上下限并保留证书校验后成功，已有成功BTC响应复用，随后才绑定代码和逐spec reserve。金融与每原账户窗口均仅执行一次。23520行日NAV逐字节无损gzip，完整账本/规则/登记/全部结果和哈希保留，图已实际查看。

登记及检查实际核验24个完成ID、48条原始事件；checks旧控制台文字仍写16，仅属历史提示常量，真实断言、validation_gate和trial_counts均为24。原stdout与绑定检查器不改，见check_console_count_clarification.json。

下一批依据：按全部变体盈利折、近期/扩展期、成本、敏感性及匹配M4对照判断快资金费窗口假设，不以累计正收益重写失败判据；下一批先固定有经济理由的新资金费约束或完整权重组合，完整配置查重，优先复用已有净值，不重跑本轮精确配置。

本轮实际查阅[Binance官方资金费](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)与[现货K线](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market)，访问2026-12-09；字段、版本/SHA见official_browser_source.json、primary_source_access.json及实际捕获回执，不使用文档示例行情。
