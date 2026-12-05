# BTC/ETH 固定信号、实际入场金额敏感性

固定BTC主ROC29入场3%/退出.005、VW10cap.0275、确认5日且严格方向ROC>25bp；ETH主ROC5入场2%/退出.0075、有限正规化EWM16/lag3强度.0075、V6cap.05625、M4age36minlag1h/预算R.0075VW9/long-only。仅考察实际入场目标BTC750/1000/1250 × ETH3000/4000/5000 USDT；本金3750/15000不变，完整银行原权重[1,1]、资金20:80，初始目标总敞口随N变化。缺失规模重新计算真实q/lot/tick/impact/funding/margin，不缩放旧NAV、q或成本，不归一化、不转账、不跨行保证金或父订单。配套同目标买入持有也必须先登记后实算。

固定 BTC 确认5日、ETH有限EWM16日；BTC本金3750、ETH本金15000 USDT；raw[1,1]，完整独立银行相加，总18750USDT。BTC入场目标750/1000/1250，ETH3000/4000/5000，逐次以过去完整收盘换算真实lot数量。总入场目标3750..6250 USDT，占初始资本20%..33.333%；保留原权重，不归一化，不缩放旧数量或NAV，不发生父订单、转账或交叉保证金。

Walk-forward：391天反复使用开发历史2025-10-19T00:01Z..2026-11-14T00:01Z，13个30日折+1日尾段、最近40日8个5日折、扩展21日5/5/5/6；33日完整过去成熟背景。固定规则与失败判据预先冻结，未拟合本轮OOS；历史并非未触碰最终测试集。
参数敏感性：完整3×3实际入场金额网格，邻接金额各自独立登记；已有4个策略原生银行和3个策略组合只读复用。另有4个新持有银行、8个新匹配持有组合及既有中心基准；基准敏感性不适用，不作为策略候选。
成本压力：1/2/3倍5bp手续费假设、1bp半价差、2bp滑点，订单量/滞后quoteADV和20日波动平方根冲击；tick/lot/minnotional、参与率<=.001、实际资金费支出放大而收入不放大；独立保证金与小时不利mark代理。线性永续空头无现货借币需求。不具备历史真实L2/TCA、全部保证金档位和逐tick强平证据。

新增实际配置20（策略8、基准12），原生6、组合14，60个成本场景；旧10个配置30场景只读。

|名称|类别|状态|净收益1/2/3x %|连续整体DD3x %|淘汰理由|
|---|---|---|---|---|---|
|native_strategy_ETH_entryN3000_C15000_fixedsignals_391d|native/component|rejected|5.29008589/5.00858773/4.72732591|1.16167196|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_strategy_ETH_entryN5000_C15000_fixedsignals_391d|native/component|rejected|8.81714511/8.34677421/7.87641420|1.88695789|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_BTC_entryN750_C3750_fixedsignals_391d|native/benchmark|rejected|-7.84691600/-8.58025197/-9.31359013|11.70065656|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_BTC_entryN1250_C3750_fixedsignals_391d|native/benchmark|rejected|-12.33089732/-13.48331177/-14.63572967|18.22166797|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_ETH_entryN3000_C15000_fixedsignals_391d|native/benchmark|rejected|-10.45931462/-11.03080247/-11.60234477|14.61471821|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_ETH_entryN5000_C15000_fixedsignals_391d|native/benchmark|rejected|-17.44584272/-18.39923520/-19.35263292|24.09996851|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_strategy_BTCN750_ETHN3000_raw1_1_C3750_15000_391d|parent/candidate|passed|6.80656225/6.40539104/6.00440062|1.02441008||
|parent_strategy_BTCN750_ETHN5000_raw1_1_C3750_15000_391d|parent/candidate|passed|9.62820962/9.07594023/8.52367125|1.61110208||
|parent_strategy_BTCN1000_ETHN3000_raw1_1_C3750_15000_391d|parent/candidate|passed|7.87810942/7.40718151/6.93645601|1.08149954||
|parent_strategy_BTCN1000_ETHN5000_raw1_1_C3750_15000_391d|parent/candidate|passed|10.69975680/10.07773069/9.45572664|1.64686676||
|parent_strategy_BTCN1250_ETHN3000_raw1_1_C3750_15000_391d|parent/candidate|passed|8.77623653/8.23942173/7.70276754|1.32667876||
|parent_strategy_BTCN1250_ETHN5000_raw1_1_C3750_15000_391d|parent/candidate|passed|11.59788390/10.90997092/10.22203817|1.67397376||
|parent_holding_BTCN750_ETHN3000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-9.93683490/-10.54069237/-11.14459384|13.98673000|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN750_ETHN4000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-12.73689310/-13.49379516/-14.25070113|17.81912700|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN750_ETHN5000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-15.52605737/-16.43543856/-17.34482436|21.60188532|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1000_ETHN3000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-10.38523010/-11.03099248/-11.67680380|14.62848623|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1000_ETHN5000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-15.97445257/-16.92573867/-17.87703432|22.23151606|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1250_ETHN3000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-10.83363116/-11.52130433/-12.20902175|15.27444242|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1250_ETHN4000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-13.63368936/-14.47440712/-15.31512903|19.08935375|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1250_ETHN5000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-16.42285364/-17.41605052/-18.40925227|22.86010914|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|

新增策略父组合通过6、淘汰0。各成本相对固定1000/4000中心四指标改善并通过的组合0；这是一项比较诊断，不作事后最优选择或稳定实盘盈利声明。

逐配置折与敏感性证据：
- native_strategy_ETH_entryN3000_C15000_fixedsignals_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_strategy_ETH_entryN5000_C15000_fixedsignals_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_BTC_entryN750_C3750_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_BTC_entryN1250_C3750_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_ETH_entryN3000_C15000_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_ETH_entryN5000_C15000_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN750_ETHN3000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN750_ETHN5000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1000_ETHN3000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1000_ETHN5000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1250_ETHN3000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1250_ETHN5000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN750_ETHN3000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN750_ETHN4000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN750_ETHN5000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1000_ETHN3000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1000_ETHN5000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1250_ETHN3000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1250_ETHN4000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1250_ETHN5000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。

冻结原账户各续接一次，保持现金/数量/规则及全NAV前缀：
- candidate：['2026-12-04T18:30:00Z', '2026-12-04T20:30:00Z']；新日决策0、资金费0、成交0，NAV点57231，累计收益{'1': 3.756115076093902, '2': 3.6801664691618052, '3': 3.6041581183547278}。
- l4h02：['2026-12-04T20:10:00Z', '2026-12-04T22:10:00Z']；新日决策0、资金费0、成交0，NAV点49968，累计收益{'1': 2.383579761060539, '2': 2.3098854794902257, '3': 2.2359686299949333}。
- fewm：['2026-12-04T20:10:00Z', '2026-12-04T22:10:00Z']；新日决策0、资金费0、成交0，NAV点44076，累计收益{'1': 1.9358777022874696, '2': 1.8936436709030113, '3': 1.8514061549318894}。
- SMA：['2026-12-04T18:30:00Z', '2026-12-04T20:30:00Z']；新日决策0、资金费0、成交0，NAV点92014，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原35份真实资金费首次来源和唯一账目保留，本轮新增资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}；SMA复用真实SPOT full86及85..76精确前缀。延迟SMA shadow单独标识，不等于十策略真实报价模拟。
下轮SMA/C ['2026-12-04T20:30:00Z', '2026-12-04T22:30:00Z']，LF ['2026-12-04T22:10:00Z', '2026-12-05T00:10:00Z']；下轮实际每日事件{'candidate': [], 'l4h02': ['2026-12-05T00:01:00Z'], 'fewm': ['2026-12-05T00:01:00Z'], 'SMA': []}，真实资金费待计{'candidate': 0, 'l4h02': 6, 'fewm': 6, 'SMA': 0}，首次来源36份。下轮元数据不提前记账或推进当前游标。
完整读取49474事件/24598ID、666份结论；初始16条缺实际结果0。完成32个新ID的reserve/finish。多重检验、DSR/PBO与独立未来显著性未证。

补充解释（仅读取既有结果，未追加测试或修改冻结规则）：
- 新组合6个均通过，391日3x净收益6.00440062%..10.22203817%；连续全路径3x最大回撤1.02441008%..1.67397376%。6个均12/13正月折，各成本最近40日6/8正五日折；预定局部邻域严格通过比例均1。
- 相邻敏感性诊断共16条边，5条按已冻结的Sharpe变化统计规则标记；这是局部变化警示，逐边见exports/adjacent_sensitivity_edges.csv，不因收益为正而删除。边界的最高收益点不代表最优或独立未来稳健。
- 全部成本下相对固定1000/4000中心同时不劣且至少一项严格改善的收益/回撤/Sharpe/Calmar组合为0个；提高金额带来收益与回撤取舍，原冻结账户不采用新配置。
- ETH单策略两档金额虽391日全期正收益，但13月正折数、近期40日及21日扩展未达要求，均为真实结果rejected；12个新增持有基准全期负收益也完整保留。
- 冻结plan/spec的sensitivity.axes子字段继承了旧BTC确认/ETH EWM名称。真实冻结金额轴、完整spec、run.neighbors与独立audit在计算前均已采用BTC_ENTRY_N/ETH_ENTRY_N；旧描述原字节保留，更正见frozen_metadata_erratum.json，不修改结果或事后调参。
- FEWM当前累计43089分钟、完整30日折仍为0；下轮预计43209分钟，首个完整月折边界为Dec5 00:01。下轮执行前需绑定并独立核验首月折，详见next_FEWM_first_completed_fold_contract.json；本轮未提前计算。
- 日NAV导出CSV逐字节无损压缩为exports/daily_NAV.csv.gz；export_verification.json保留原CSV哈希，artifact_retention_verification.json核验解压等于原字节。完整原生账户账本和连续NAV重建必需证据保留。
