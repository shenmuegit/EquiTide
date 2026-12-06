# BTC 趋势入场阈值 × ETH 快速反转入场阈值

BTC固定25日核心趋势ROC的对称入场阈值.025/.03/.035 × ETH固定5日快速反转ROC的入场阈值.0175/.02/.0225。检验更短BTC期限能否通过入场幅度控制减少噪声，不把29日期限边界的旧盈利视为稳健。固定BTC N875 C3750,exit.005 VW10cap.0275 Confirm5H.0025；ETH N3500 C15000,exit.0075 longonly,finiteEWM16lag3strength.0075 VW6cap.05625 M4age36R.0075BudgetVW9。除return_hurdle外全部完整参数保持；确认/波动率/趋势/资金费只约束新建或反转入场，常规退出和同向保留按原规则。资金费仅用已成熟过去费率和实际间隔。25日阈值中心的历史rejected、较强29日中心历史passed及上一轮期限脆弱性全部只读保留，当前网格不能证明跨所有核心期限稳健。

BTC本金3750、ETH本金15000，总18750 USDT；原始完整银行权重[1,1]，初始资金20:80。入场目标固定875/3500 USDT，合计4375，占初始本金23.3333%。新参数组件重新计算实际lot数量、手续费/价差/滑点/成交量冲击、真实资金费及独立保证金，不缩放旧数量/净值，不归一化，不产生父组合订单/转账/交叉保证金。
预定3×3网格：BTC核心趋势ROC期限25日、入场阈值.025/.03/.035、退出.005；ETH快速反转ROC期限5日、入场阈值.0175/.02/.0225、退出.0075。BTC确认5日H.0025、波动率VW10cap.0275固定；ETH longonly、finiteEWM16lag3strength.0075、VW6cap.05625、成熟M4/最多36小时/最少1小时滞后、R.0075BudgetVW9固定。所有特征仅用当时已完成数据，不知未来价格或资金费。
完整具体配置按参数、币种、周期和原始组件/权重查重。新组件和新组合先reserve再计算；已有实际25日阈值中心、较强29日旧中心及匹配持有结果只读复用，原负收益与分类保持。所有实际敏感性新变体独立finish，报告中配置数不等于独立统计试验数。
Walk-forward：391天复用开发历史2025-10-19T00:01Z..2026-11-14T00:01Z，13个30日折+1日尾段；最近40日8×5日，扩展21日5/5/5/6；33日已完成背景足够覆盖全部预定期限。固定规则不拟合本轮OOS，非未触碰最终测试集；各折继承真实现金/数量，终止退出扣成本，整体回撤取完整连续净值。
敏感性：完整组合和组件邻域的净收益、整体回撤、Sharpe、Calmar、逐折及邻接变化见report、exports和图。预先固定正收益、月折、近期、成本安全边际和局部稳定性门槛，警示与边界诊断另报，不按结果再扩网或选择代表。
成本：1/2/3倍手续费5bp假设、半价差1bp、滑点2bp、实际订单量/滞后20日quoteADV及波动平方根冲击、tick/lot/minnotional、参与率<=.001；资金费支出放大而收入不放大，独立保证金及小时不利mark代理。线性永续无现货借币需求；缺真实L2/TCA和完整历史保证金档位。与同金额持有/现金和原29日/5日中心比较，多重检验、DSR/PBO与稳定实盘盈利未证。

|名称|类别|状态|净收益1/2/3x %|连续整体DD3x %|淘汰理由|
|---|---|---|---|---|---|
|native_BTC_return_hurdle_0.025_N875_391d|native/component|rejected|8.18257802/7.12989958/6.07722364|6.23827659|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|native_BTC_return_hurdle_0.035_N875_391d|native/component|rejected|9.82484835/8.96690345/8.10890819|4.85683754|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|native_ETH_return_hurdle_0.0175_N3500_391d|native/component|rejected|6.17152127/5.84284829/5.51410175|1.34651814|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_ETH_return_hurdle_0.0225_N3500_391d|native/component|rejected|0.65824008/0.54714945/0.43616208|1.74734085|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_BTC25_H0.025_ETH5_H0.0175_N875_3500_raw1_1_391d|parent/candidate|rejected|6.57373262/6.10025855/5.62672612|1.31063112|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.025_ETH5_H0.02_N875_3500_raw1_1_391d|parent/candidate|rejected|6.57373262/6.10025855/5.62672612|1.31063112|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.025_ETH5_H0.0225_N875_3500_raw1_1_391d|parent/candidate|rejected|2.16310767/1.86369947/1.56437439|1.52402354|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.03_ETH5_H0.0175_N875_3500_raw1_1_391d|parent/candidate|rejected|6.48897745/6.01556858/5.54210720|1.31167940|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.03_ETH5_H0.0225_N875_3500_raw1_1_391d|parent/candidate|rejected|2.07835250/1.77900951/1.47975547|1.60690705|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.035_ETH5_H0.0175_N875_3500_raw1_1_391d|parent/candidate|rejected|6.90218669/6.46765932/6.03306304|1.19355459|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.035_ETH5_H0.02_N875_3500_raw1_1_391d|parent/candidate|rejected|6.90218669/6.46765932/6.03306304|1.19355459|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTC25_H0.035_ETH5_H0.0225_N875_3500_raw1_1_391d|parent/candidate|rejected|2.49156173/2.23110025/1.97071131|1.22333001|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|

新增策略父组合通过0、淘汰8。各成本相对固定875/3500、BTC趋势29日/ETH反转5日中心四指标改善并通过的组合0；这是一项比较诊断，不作事后最优选择或稳定实盘盈利声明。

逐配置折与敏感性证据：
- native_BTC_return_hurdle_0.025_N875_391d：月正折8/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_BTC_return_hurdle_0.035_N875_391d：月正折9/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_return_hurdle_0.0175_N3500_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_return_hurdle_0.0225_N3500_391d：月正折2/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.025_ETH5_H0.0175_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.025_ETH5_H0.02_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.025_ETH5_H0.0225_N875_3500_raw1_1_391d：月正折8/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.03_ETH5_H0.0175_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.03_ETH5_H0.0225_N875_3500_raw1_1_391d：月正折8/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.035_ETH5_H0.0175_N875_3500_raw1_1_391d：月正折10/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.035_ETH5_H0.02_N875_3500_raw1_1_391d：月正折10/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTC25_H0.035_ETH5_H0.0225_N875_3500_raw1_1_391d：月正折9/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。

冻结原账户各续接一次，延续各自现金与数量记账、冻结规则和全NAV前缀：
- candidate：['2026-12-05T08:30:00Z', '2026-12-05T10:30:00Z']；新日决策0、资金费0、成交0，NAV点58092，累计收益{'1': 4.001918318491882, '2': 3.925911380733438, '3': 3.8498446990999913}。
- l4h02：['2026-12-05T10:10:00Z', '2026-12-05T12:10:00Z']；新日决策0、资金费0、成交0，NAV点50829，累计收益{'1': 2.548127382259513, '2': 2.4744039352760483, '3': 2.4004579203675602}。
- fewm：['2026-12-05T10:10:00Z', '2026-12-05T12:10:00Z']；新日决策0、资金费0、成交0，NAV点44937，累计收益{'1': 2.199153896205841, '2': 2.1568732001603363, '3': 2.1145890195281236}。
- SMA：['2026-12-05T08:30:00Z', '2026-12-05T10:30:00Z']；新日决策0、资金费0、成交0，NAV点92855，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原37份真实资金费首次来源和唯一账目保留，本轮新增资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}；SMA只读复用真实SPOT full87及已验证full86/85/84前缀，本轮仅新抓取已闭合分钟mark。延迟SMA shadow单独标识，不等于十策略真实报价模拟。
下轮SMA/C ['2026-12-05T10:30:00Z', '2026-12-05T12:30:00Z']，LF ['2026-12-05T12:10:00Z', '2026-12-05T14:10:00Z']；下轮实际每日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，真实资金费待计{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，首次来源37份。下轮元数据不提前记账或推进当前游标。
完整读取49998事件/24860ID、673份结论；初始16条缺实际结果0。完成24个新ID的reserve/finish。多重检验、DSR/PBO与独立未来显著性未证。

## 本轮保存证据复核

本批12个新配置为0 passed/12 rejected，含4个组件和8个组合。8组合三倍成本391天净收益1.47975547%..6.03306304%，连续整体回撤1.19355459%..1.60690705%；全年度盈利没有抵消预定月折/近期/局部门槛的失败。

完整9格含1个既有阈值中心，共6条不同三成本组合净值路径；12个新配置合计10条不同三成本路径，2个新配置的路径与预先固定的旧对照相同（其中1个父组合）。ETH阈值.0175与.02在此数据及其他门槛约束下完全同路径，这不是额外独立alpha证据。16条邻接边中4条Sharpe差分警示，特别是ETH.02→.0225的收益与Sharpe下降；不依据结果临时扩网或更换预定代表，BTC.035仍在网格边界，不宣称最优。

全部9个组合最近40日各成本均只有5/8个正收益5日折，低于6/8，当前局部严格合格比例均0%。BTC两个新组件月正折8/13与9/13，近期各5/8；ETH新组件近期均0/8，其中.0225的平仓次数也不足。逐配置失败条目、13个完整月折+1日尾段、8个近期折、4个扩展折及1/2/3倍成本见report和全部CSV。

原25日阈值中心的历史rejected保留；原29日较强中心的历史passed亦保留。本轮额外只读加入29日BTC组件与该父组合用于三成本经济对照，comparison_control_only=true且位于当前网格之外，其dimension0占位诊断不能解释为新敏感性验证通过。上一轮29日核心期限邻域仅50%近期合格的证据完整保留，本轮入场阈值网格未解决该问题，不可宣称跨期限稳健或稳定实盘盈利。

登记前曾发现ETH的long/short派生入场阈值仍为旧中心值；原定义、旧检查和实际失败exit1原样存于pre_reserve_corrections及command_receipts/hurdle_alias_red。修正派生别名与补充独立一致性断言后，实际green exit0，再绑定、reserve并执行唯一一次金融批次；没有在失配定义上回测或推进账户，也没有调整任何货币核算内核或独立policy AST。此项预登记定义负例不属于已计算失败的回测。

原四个冻结账户各续接一次，本轮均无新日决策、成交或资金费；现金/数量/desired/已记成本按各自原状态继承。实际2026-12-05T08:00:00.003Z三种永续账户此前已各计6条唯一资金费，本轮不重复计账、不互相复制现金流，原数量和规则不变。三个永续账户仅各1个完整30日折，各9项币种×成本核验及3项故障注入拒绝，不属于180天/6折资格。旧SMA延迟shadow与十策略真实报价模拟保持独立。

当前/下轮首次真实资金费来源37/37份，下轮各自实际待记{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，所有首次UTC、精确毫秒/纳秒、rate、mark和原始SHA保持。SMA继续同一真实full87和完整86/85/84前缀，未来日边界须先捕获真实full88并校验全部87前缀。完整规则、账本、登记、负收益持有基准和必要核验证据保留；日NAV无损gzip并核对原字节SHA。

真实公共GET失败0次；原生阶段非零退出['hurdle_alias_red']（预登记派生字段的预期负例单列，金融和账户批次均一次）；Git启动失败尝试0次，原回执保留。历史反复使用，多重检验、DSR/PBO、独立未来显著性及稳定实盘盈利未证。
