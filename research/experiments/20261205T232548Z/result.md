# BTC/ETH 退出阈值与趋势强度联合敏感性

BTC退出buffer37.5/50/62.5bp × ETH有限EWM16斜率强度62.5/75/87.5bp。固定BTC N875 C3750,ETH N3500 C15000,其余完整规则保持。先登记9格及6原生邻域，精确旧配置只读。

BTC本金3750、ETH本金15000，总18750 USDT，原始权重[1,1]，资金20:80。固定入场目标BTC875/ETH3500，合计4375 USDT，占初始本金23.3333%；以过去完整收盘换算各次实际lot数量，重新计算冲击、资金费与保证金。不缩放旧数量或净值，不自动归一化。
原定N1000/4000的9格全部已有结果，仅查阅。按预定备选金额875/3500进行新研究，18个配置包括6个策略原生、9个策略父组合、2个持有原生、1个匹配持有组合。旧中心与其2个子银行共3个配置只读。
Walk-forward：真实391天反复使用开发历史2025-10-19T00:01Z..2026-11-14T00:01Z，13个30日折+1日尾段；最近40日8×5日、扩展21日5/5/5/6；33日已完成背景，不拟合本轮OOS，不称未触碰最终测试集。
敏感性：BTC退出37.5/50/62.5bp × ETH EWM16斜率强度62.5/75/87.5bp，全部9格及6组件独立登记。收益、全路径回撤、Sharpe、Calmar、邻接差分与平台判据均见report与exports；原生控制仅按一维适用轴，持有基准不调参。
成本：1/2/3倍手续费5bp假设、半价差1bp、滑点2bp、实际订单量/滞后20日quoteADV及波动平方根冲击，tick/lot/minnotional，参与率<=.001；真实资金费支出放大、收入不放大，独立保证金与小时不利mark代理。线性永续无现货借币需求。缺少真实L2/TCA和完整历史保证金档位。
比较同时保留旧N1000/4000中心与同金额875/3500中心；前者包含金额与信号联合变化，不当作纯信号效果。未按本轮结果改变网格。

|名称|类别|状态|净收益1/2/3x %|连续整体DD3x %|淘汰理由|
|---|---|---|---|---|---|
|native_BTC_exit_buffer_fraction_0.00375_N875_391d|native/component|passed|15.13883420/14.07929666/13.01988388|5.03650260||
|native_BTC_exit_buffer_fraction_0.005_N875_391d|native/component|passed|15.13883420/14.07929666/13.01988388|5.03650260||
|native_BTC_exit_buffer_fraction_0.00625_N875_391d|native/component|passed|15.13883420/14.07929666/13.01988388|5.03650260||
|native_ETH_trend_slope_hurdle_fraction_0.00625_N3500_391d|native/component|rejected|4.92832813/4.54304950/4.15769695|3.59991287|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_ETH_trend_slope_hurdle_fraction_0.0075_N3500_391d|native/component|rejected|6.17152127/5.84284829/5.51410175|1.34651814|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_ETH_trend_slope_hurdle_fraction_0.00875_N3500_391d|native/component|rejected|6.17152127/5.84284829/5.51410175|1.34651814|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_BTC_N875_C3750_391d|native/benchmark|rejected|-8.96790400/-9.80600226/-10.64410300|13.34195934|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_ETH_N3500_C15000_391d|native/benchmark|rejected|-12.20937671/-12.87648317/-13.54365321|17.01103277|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN875_ETHN3500_C3750_15000_raw1_1_391d|parent/benchmark|rejected|-11.56108217/-12.26238699/-12.96374317|16.22680650|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_BTCexit0.00375_ETHstrength0.00625_N875_3500_raw1_1_391d|parent/candidate|passed|6.97042934/6.45029893/5.93013434|3.39956992||
|parent_BTCexit0.00375_ETHstrength0.0075_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||
|parent_BTCexit0.00375_ETHstrength0.00875_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||
|parent_BTCexit0.005_ETHstrength0.00625_N875_3500_raw1_1_391d|parent/candidate|passed|6.97042934/6.45029893/5.93013434|3.39956992||
|parent_BTCexit0.005_ETHstrength0.0075_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||
|parent_BTCexit0.005_ETHstrength0.00875_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||
|parent_BTCexit0.00625_ETHstrength0.00625_N875_3500_raw1_1_391d|parent/candidate|passed|6.97042934/6.45029893/5.93013434|3.39956992||
|parent_BTCexit0.00625_ETHstrength0.0075_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||
|parent_BTCexit0.00625_ETHstrength0.00875_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||

新增策略父组合通过9、淘汰0。各成本相对固定1000/4000中心四指标改善并通过的组合0；这是一项比较诊断，不作事后最优选择或稳定实盘盈利声明。

逐配置折与敏感性证据：
- native_BTC_exit_buffer_fraction_0.00375_N875_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_BTC_exit_buffer_fraction_0.005_N875_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_BTC_exit_buffer_fraction_0.00625_N875_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_trend_slope_hurdle_fraction_0.00625_N3500_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_trend_slope_hurdle_fraction_0.0075_N3500_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_trend_slope_hurdle_fraction_0.00875_N3500_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_BTC_N875_C3750_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_ETH_N3500_C15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN875_ETHN3500_C3750_15000_raw1_1_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.00375_ETHstrength0.00625_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.00375_ETHstrength0.0075_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.00375_ETHstrength0.00875_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.005_ETHstrength0.00625_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.005_ETHstrength0.0075_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.005_ETHstrength0.00875_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.00625_ETHstrength0.00625_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.00625_ETHstrength0.0075_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCexit0.00625_ETHstrength0.00875_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。

冻结原账户各续接一次，延续各自现金与数量记账、冻结规则及全NAV前缀：
- candidate：['2026-12-04T22:30:00Z', '2026-12-05T00:30:00Z']；新日决策1、资金费6、成交0，NAV点57480，累计收益{'1': 3.907152649318224, '2': 3.831204042386127, '3': 3.7551956915790274}。
- l4h02：['2026-12-05T00:10:00Z', '2026-12-05T02:10:00Z']；新日决策0、资金费0、成交0，NAV点50217，累计收益{'1': 2.5201335476727094, '2': 2.446439266102396, '3': 2.3725224166071035}。
- fewm：['2026-12-05T00:10:00Z', '2026-12-05T02:10:00Z']；新日决策0、资金费0、成交0，NAV点44325，累计收益{'1': 2.1543637608669286, '2': 2.1121297294824704, '3': 2.0698922135113484}。
- SMA：['2026-12-04T22:30:00Z', '2026-12-05T00:30:00Z']；新日决策1、资金费0、成交0，NAV点92255，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原36份真实资金费首次来源和唯一账目保留，本轮新增资金费{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}；SMA新抓取真实SPOT full87并核对full86/85/84精确前缀。延迟SMA shadow单独标识，不等于十策略真实报价模拟。
下轮SMA/C ['2026-12-05T00:30:00Z', '2026-12-05T02:30:00Z']，LF ['2026-12-05T02:10:00Z', '2026-12-05T04:10:00Z']；下轮实际每日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，真实资金费待计{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，首次来源36份。下轮元数据不提前记账或推进当前游标。
完整读取49646事件/24684ID、668份结论；初始16条缺实际结果0。完成30个新ID的reserve/finish。多重检验、DSR/PBO与独立未来显著性未证。

公共行情请求有1次真实TLS握手失败（curl35），随后成功重试；失败响应、退出码和成功输入均保留于read_failures及原始响应。

敏感性解释：9个组合仅有2条不同的三成本净值路径（3格/6格），18个新配置合计8条路径。BTC退出37.5/50/62.5bp在该历史中没有改变实际成交；ETH 75与87.5bp亦相同。62.5bp仍符合预定组合门槛，但三倍成本收益5.9301%、回撤3.3996%，收益较75与87.5bp的7.0153%低，回撤较其1.1928%高；16条相邻边有4条Sharpe差分超过2倍样本标准差警示。局部平台与边界警示同时保留，不将9个配置称9次独立验证，不事后扩网。

本轮18个真实结果共12 passed、6 rejected：3个BTC组件与9个组合通过；3个ETH单币组件因月正折7/13、近期无符合门槛的交易表现及扩展21日为零而不通过，3个匹配持有基准为负收益。负收益与正收益未达标结果全部留档。ETH近期空仓并不等于价格源缺失。

运行恢复：保留两个预登记准备失败，以及首次只读审计因依赖文件缺失而未能启动的真实退出码。恢复上一轮字节一致的只读依赖后独立审计通过；首次实际report及全部冻结核算代码未修改，策略和四个账户均未重跑。另仅修正汇总中历史Dec4_16的冗余现金流标签，真实本轮Dec5资金费与账本不变，修正前后哈希单独保存。

保留全账本、规则、登记和验证证据；每日NAV CSV已无损gzip，原CSV SHA与解压逐字节验证见retention_verification.json。延迟shadow仍不代表稳定实盘盈利。
