# BTC/ETH 固定信号、实际入场金额敏感性

固定BTC主ROC29入场3%/退出.005、VW10cap.0275、确认5日且严格方向ROC>25bp；ETH主ROC5入场2%/退出.0075、有限正规化EWM16/lag3强度.0075、V6cap.05625、M4age36minlag1h/预算R.0075VW9/long-only。预定实际入场目标BTC500/1000/1500 × ETH2000/4000/6000 USDT；本金3750/15000不变，完整银行原权重[1,1]、资金20:80。初始总目标敞口2500..7500USDT，即本金13.333%..40%。缺失规模重新计算真实q/lot/tick/impact/funding/margin，不缩放旧NAV、q或成本，不归一化、不转账、不跨行保证金或父订单；同金额持有基准独立登记计算。该批次仅扩宽已知金额风险范围，不声称发现独立新信号。

固定 BTC 确认5日、ETH有限EWM16日；BTC本金3750、ETH本金15000 USDT；raw[1,1]，完整独立银行相加，总18750USDT。BTC入场目标500/1000/1500，ETH2000/4000/6000，逐次以过去完整收盘换算真实lot数量。总入场目标2500..7500 USDT，占初始资本13.333%..40%；保留原权重，不归一化，不缩放旧数量或NAV，不发生父订单、转账或交叉保证金。

Walk-forward：391天反复使用开发历史2025-10-19T00:01Z..2026-11-14T00:01Z，13个30日折+1日尾段、最近40日8个5日折、扩展21日5/5/5/6；33日完整过去成熟背景。固定规则与失败判据预先冻结，未拟合本轮OOS；历史并非未触碰最终测试集。
参数敏感性：完整3×3实际入场金额网格，邻接金额各自独立登记；已有3个策略原生银行和2个策略组合只读复用。另有4个新持有银行、8个新匹配持有组合及既有中心基准；基准敏感性不适用，不作为策略候选。
成本压力：1/2/3倍5bp手续费假设、1bp半价差、2bp滑点，订单量/滞后quoteADV和20日波动平方根冲击；tick/lot/minnotional、参与率<=.001、实际资金费支出放大而收入不放大；独立保证金与小时不利mark代理。线性永续空头无现货借币需求。不具备历史真实L2/TCA、全部保证金档位和逐tick强平证据。

新增实际配置22（策略10、基准12），原生7、组合15，66个成本场景；旧8个配置24场景只读。

|名称|类别|状态|净收益1/2/3x %|连续整体DD3x %|淘汰理由|
|---|---|---|---|---|---|
|native_strategy_BTC_entryN500_C3750_fixedsignals_391d|native/component|passed|8.44975914/7.85858477/7.26737842|2.85634877||
|native_strategy_ETH_entryN2000_C15000_fixedsignals_391d|native/component|rejected|3.52606516/3.33879316/3.15145531|0.78467629|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_strategy_ETH_entryN6000_C15000_fixedsignals_391d|native/component|rejected|10.58047802/10.01554425/9.45045028|2.23596110|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_BTC_entryN500_C3750_fixedsignals_391d|native/benchmark|rejected|-4.48394133/-4.90296912/-5.32201949|6.73183092|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_BTC_entryN1500_C3750_fixedsignals_391d|native/benchmark|rejected|-15.69390667/-17.16061598/-18.62736698|23.03610055|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_ETH_entryN2000_C15000_fixedsignals_391d|native/benchmark|rejected|-6.97287641/-7.35383401/-7.73482798|9.79933063|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_holding_ETH_entryN6000_C15000_fixedsignals_391d|native/benchmark|rejected|-20.93240098/-22.07632374/-23.22035580|28.75328981|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;composite_DD3_lte25pct;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_strategy_BTCN500_ETHN2000_raw1_1_C3750_15000_391d|parent/candidate|passed|4.51080395/4.24275148/3.97463993|0.69203878||
|parent_strategy_BTCN500_ETHN4000_raw1_1_C3750_15000_391d|parent/candidate|passed|7.33291805/6.91386413/6.49497187|1.29326367||
|parent_strategy_BTCN500_ETHN6000_raw1_1_C3750_15000_391d|parent/candidate|passed|10.15433424/9.58415236/9.01383591|1.87008942||
|parent_strategy_BTCN1000_ETHN2000_raw1_1_C3750_15000_391d|parent/candidate|passed|6.46689283/6.07134585/5.67575953|1.04046829||
|parent_strategy_BTCN1000_ETHN6000_raw1_1_C3750_15000_391d|parent/candidate|passed|12.11042312/11.41274673/10.71495550|1.93007298||
|parent_strategy_BTCN1500_ETHN2000_raw1_1_C3750_15000_391d|parent/candidate|passed|8.23018963/7.71182688/7.19340085|1.54352824||
|parent_strategy_BTCN1500_ETHN6000_raw1_1_C3750_15000_391d|parent/candidate|passed|13.87371992/13.05322775/12.23259682|1.98195087||
|parent_holding_BTCN500_ETHN2000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-6.47508940/-6.86366103/-7.25226628|9.15999262|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN500_ETHN4000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-12.06429816/-12.75833859/-13.45238700|16.86368831|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN500_ETHN6000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-17.64270905/-18.64165282/-19.64068854|24.41294572|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1000_ETHN2000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-7.59607953/-8.08941772/-8.58279037|10.79094503|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1000_ETHN6000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-18.76369919/-19.86740950/-20.97121262|25.97413260|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;composite_DD3_lte25pct;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1500_ETHN2000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-8.71708247/-9.31519041/-9.91333578|12.42161956|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1500_ETHN4000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-14.30629123/-15.20986797/-16.11345650|20.04392140|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_holding_BTCN1500_ETHN6000_raw1_1_C3750_15000_391d|parent/benchmark|rejected|-19.88470212/-21.09318219/-22.30175804|27.52892333|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;composite_DD3_lte25pct;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|

新增策略父组合通过7、淘汰0。各成本相对固定1000/4000中心四指标改善并通过的组合0；这是一项比较诊断，不作事后最优选择或稳定实盘盈利声明。

逐配置折与敏感性证据：
- native_strategy_BTC_entryN500_C3750_fixedsignals_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_strategy_ETH_entryN2000_C15000_fixedsignals_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_strategy_ETH_entryN6000_C15000_fixedsignals_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_BTC_entryN500_C3750_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_BTC_entryN1500_C3750_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_ETH_entryN2000_C15000_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_holding_ETH_entryN6000_C15000_fixedsignals_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN500_ETHN2000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN500_ETHN4000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN500_ETHN6000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1000_ETHN2000_raw1_1_C3750_15000_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1000_ETHN6000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1500_ETHN2000_raw1_1_C3750_15000_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_strategy_BTCN1500_ETHN6000_raw1_1_C3750_15000_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN500_ETHN2000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN500_ETHN4000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN500_ETHN6000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1000_ETHN2000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1000_ETHN6000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1500_ETHN2000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1500_ETHN4000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_holding_BTCN1500_ETHN6000_raw1_1_C3750_15000_391d：月正折6/13；最近40日各成本正5日折{'1': 1, '2': 1, '3': 1}；局部严格比例0.000，维数0。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。

冻结原账户各续接一次，保持现金/数量/规则及全NAV前缀：
- candidate：['2026-12-04T20:30:00Z', '2026-12-04T22:30:00Z']；新日决策0、资金费0、成交0，NAV点57353，累计收益{'1': 3.732679076093892, '2': 3.6567304691618174, '3': 3.5807221183547178}。
- l4h02：['2026-12-04T22:10:00Z', '2026-12-05T00:10:00Z']；新日决策1、资金费6、成交0，NAV点50095，累计收益{'1': 2.4919875476726805, '2': 2.4182932661023893, '3': 2.3443764166070746}。
- fewm：['2026-12-04T22:10:00Z', '2026-12-05T00:10:00Z']；新日决策1、资金费6、成交0，NAV点44203，累计收益{'1': 2.109330160866918, '2': 2.067096129482482, '3': 2.02485861351136}。
- SMA：['2026-12-04T20:30:00Z', '2026-12-04T22:30:00Z']；新日决策0、资金费0、成交0，NAV点92134，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原36份真实资金费首次来源和唯一账目保留，本轮新增资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}；SMA复用真实SPOT full86及85..76精确前缀。延迟SMA shadow单独标识，不等于十策略真实报价模拟。
下轮SMA/C ['2026-12-04T22:30:00Z', '2026-12-05T00:30:00Z']，LF ['2026-12-05T00:10:00Z', '2026-12-05T02:10:00Z']；下轮实际每日事件{'candidate': ['2026-12-05T00:01:00Z'], 'l4h02': [], 'fewm': [], 'SMA': ['2026-12-05T00:01:00Z']}，真实资金费待计{'candidate': 6, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，首次来源36份。下轮元数据不提前记账或推进当前游标。
完整读取49558事件/24640ID、667份结论；初始16条缺实际结果0。完成34个新ID的reserve/finish。多重检验、DSR/PBO与独立未来显著性未证。

本轮补充解释（仅读取已保存结果，未新增配置、重跑模型或改冻结规则）：
- 新增22配置实际结果：8通过、14淘汰，其中新策略父组合7通过/0淘汰。7个新组合391日3x净收益3.97463993%..12.23259682%，全路径3x最大回撤0.69203878%..1.98195087%。
- 金额敏感性预定16条相邻边中4条触发Sharpe变化统计警示；预定邻域比例和逐边变化均保留，不在本轮扩网或事后挑选。相对固定1000/4000中心，全部成本收益/回撤/Sharpe/Calmar同时不劣且有严格改善、并通过门槛的升级候选0个。
- BTC500 USDT原生策略通过；ETH2000及6000 USDT单策略虽全期正收益，月折、近期及扩展门槛未达，均rejected。12个新持有基准全期负收益完整保留。
- FEWM首次完整30日折已独立核验BTC、ETH、组合×三档成本共9项；截至2026-12-05T00:10:00Z累计43209分钟，完整月折1个。完整折统计见FEWM_first_month_saved_summary.json；这仍未达到180日/六折资格，不能称稳定实盘盈利。
- L4/FEWM本次各6条真实资金费记录发生在1796428800003000000ns，先于00:01日决策；按各自原持仓和成本场景独立记账，收入不放大、支出按成本档放大，未提前替C账户记账。两者新日决策和完整NAV前缀均已核验。
- 下轮真实日事件{'candidate': ['2026-12-05T00:01:00Z'], 'l4h02': [], 'fewm': [], 'SMA': ['2026-12-05T00:01:00Z']}，真实资金费待记{'candidate': 6, 'l4h02': 0, 'fewm': 0, 'SMA': 0}。SMA/C即将跨Dec5 00:01；SMA必须在下轮reserve前获得真实闭合SPOT full87，并核对本轮full86精确前缀，保留原Float/SMA65/75:25规则和原账本，不能用旧86冒充新日线。LF下轮不重算本次日决策或资金费。
- 日NAV导出CSV已逐字节无损压缩为exports/daily_NAV.csv.gz，解压SHA对照export_verification.json原值；完整账户账本、冻结规则、登记与结果核验必需证据保留。
- 本轮金额轴、全部spec与独立审计在计算前一致冻结。最初freeze stdout中只读网格数和旧代表坐标的描述性元数据已在reserve前改正并保存pre_reserve_metadata_corrections.json；没有在看当前结果后改规则、参数、权重或代表坐标。
