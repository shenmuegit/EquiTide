# BTC 趋势收益期限 × ETH 快速反转收益期限

BTC核心趋势ROC期限21/25/29个完整日 × ETH快速反转ROC期限4/5/6个完整日。固定BTC N875 C3750,H.03 exit.005 VW10cap.0275 Confirm5H.0025；ETH N3500 C15000,H.02 exit.0075 longonly,finiteEWM16lag3strength.0075 VW6cap.05625 M4age36R.0075BudgetVW9。确认/波动率/趋势/资金费门槛保持原新建或反转入场作用域，常规退出和同方向保留按完整原规则执行。资金费仅用已成熟过去费率和实际间隔，不知未来。完整参数冻结；精确旧配置只读。

BTC本金3750、ETH本金15000，总18750 USDT；原始完整银行权重[1,1]，初始资金20:80。入场目标固定875/3500 USDT，合计4375，占初始本金23.3333%。新参数组件重新计算实际lot数量、手续费/价差/滑点/成交量冲击、真实资金费及独立保证金，不缩放旧数量/净值，不归一化，不产生父组合订单/转账/交叉保证金。
预定3×3网格：BTC核心趋势ROC期限21/25/29日，阈值.03、退出.005；ETH快速反转ROC期限4/5/6日，阈值.02、退出.0075。BTC确认5日H.0025、波动率VW10cap.0275固定；ETH longonly、finiteEWM16lag3strength.0075、VW6cap.05625、成熟M4/最多36小时/最少1小时滞后、R.0075BudgetVW9固定。所有特征仅用当时已完成数据，不知未来价格或资金费。
完整具体配置按参数、币种、周期和原始组件/权重查重。新组件和新组合先reserve再计算；已有真实中心及匹配持有结果只读复用，原负收益与分类保持。所有实际敏感性新变体独立finish，报告中配置数不等于独立统计试验数。
Walk-forward：391天复用开发历史2025-10-19T00:01Z..2026-11-14T00:01Z，13个30日折+1日尾段；最近40日8×5日，扩展21日5/5/5/6；33日已完成背景足够覆盖全部预定期限。固定规则不拟合本轮OOS，非未触碰最终测试集；各折继承真实现金/数量，终止退出扣成本，整体回撤取完整连续净值。
敏感性：完整组合和组件邻域的净收益、整体回撤、Sharpe、Calmar、逐折及邻接变化见report、exports和图。预先固定正收益、月折、近期、成本安全边际和局部稳定性门槛，警示与边界诊断另报，不按结果再扩网或选择代表。
成本：1/2/3倍手续费5bp假设、半价差1bp、滑点2bp、实际订单量/滞后20日quoteADV及波动平方根冲击、tick/lot/minnotional、参与率<=.001；资金费支出放大而收入不放大，独立保证金及小时不利mark代理。线性永续无现货借币需求；缺真实L2/TCA和完整历史保证金档位。与同金额持有/现金和原29日/5日中心比较，多重检验、DSR/PBO与稳定实盘盈利未证。

|名称|类别|状态|净收益1/2/3x %|连续整体DD3x %|淘汰理由|
|---|---|---|---|---|---|
|native_BTC_lookback_days_21_N875_391d|native/component|rejected|9.73225804/8.74069794/7.74911147|6.99893664|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|native_BTC_lookback_days_25_N875_391d|native/component|rejected|7.75880217/6.70644976/5.65412902|6.26272226|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|native_ETH_lookback_days_4_N3500_391d|native/component|rejected|3.59758329/3.15082172/2.70439215|3.48243386|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_ETH_lookback_days_6_N3500_391d|native/component|rejected|2.72554224/2.49594743/2.26643662|0.98311243|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_BTCrocL21_ETHrocL4_N875_3500_raw1_1_391d|parent/candidate|rejected|4.82451824/4.26879696/3.71333602|4.00553228|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTCrocL21_ETHrocL5_N875_3500_raw1_1_391d|parent/candidate|rejected|6.88366863/6.42241822/5.96110369|1.46150916|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTCrocL21_ETHrocL6_N875_3500_raw1_1_391d|parent/candidate|rejected|4.12688540/3.74489753/3.36297159|1.46067262|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTCrocL25_ETHrocL4_N875_3500_raw1_1_391d|parent/candidate|rejected|4.42982706/3.86194733/3.29433953|3.71596381|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTCrocL25_ETHrocL5_N875_3500_raw1_1_391d|parent/candidate|rejected|6.48897745/6.01556858/5.54210720|1.31167940|recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTCrocL25_ETHrocL6_N875_3500_raw1_1_391d|parent/candidate|rejected|3.73219423/3.33804789/2.94397510|1.16061581|ten_of_thirteen_positive_complete30d_1x_folds;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct|
|parent_BTCrocL29_ETHrocL4_N875_3500_raw1_1_391d|parent/candidate|rejected|5.90583347/5.33651671/4.76749050|3.79606997|local_recent6of8_allcost_gte60pct|
|parent_BTCrocL29_ETHrocL6_N875_3500_raw1_1_391d|parent/candidate|rejected|5.20820063/4.81261727/4.41712607|1.04782020|local_recent6of8_allcost_gte60pct|

新增策略父组合通过0、淘汰8。各成本相对固定875/3500、BTC趋势29日/ETH反转5日中心四指标改善并通过的组合0；这是一项比较诊断，不作事后最优选择或稳定实盘盈利声明。

逐配置折与敏感性证据：
- native_BTC_lookback_days_21_N875_391d：月正折7/13；最近40日各成本正5日折{'1': 4, '2': 4, '3': 4}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_BTC_lookback_days_25_N875_391d：月正折8/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.333，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_lookback_days_4_N3500_391d：月正折6/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_lookback_days_6_N3500_391d：月正折3/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL21_ETHrocL4_N875_3500_raw1_1_391d：月正折8/13；最近40日各成本正5日折{'1': 4, '2': 4, '3': 4}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL21_ETHrocL5_N875_3500_raw1_1_391d：月正折10/13；最近40日各成本正5日折{'1': 4, '2': 4, '3': 4}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL21_ETHrocL6_N875_3500_raw1_1_391d：月正折7/13；最近40日各成本正5日折{'1': 4, '2': 4, '3': 4}；局部严格比例0.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL25_ETHrocL4_N875_3500_raw1_1_391d：月正折9/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.333，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL25_ETHrocL5_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.333，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL25_ETHrocL6_N875_3500_raw1_1_391d：月正折8/13；最近40日各成本正5日折{'1': 5, '2': 5, '3': 5}；局部严格比例0.333，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL29_ETHrocL4_N875_3500_raw1_1_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例0.500，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCrocL29_ETHrocL6_N875_3500_raw1_1_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例0.500，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。

冻结原账户各续接一次，延续各自现金与数量记账、冻结规则和全NAV前缀：
- candidate：['2026-12-05T06:30:00Z', '2026-12-05T08:30:00Z']；新日决策0、资金费6、成交0，NAV点57970，累计收益{'1': 3.9160883184918838, '2': 3.8400813807334178, '3': 3.7640146991000156}。
- l4h02：['2026-12-05T08:10:00Z', '2026-12-05T10:10:00Z']；新日决策0、资金费0、成交0，NAV点50707，累计收益{'1': 2.4946343822595196, '2': 2.4209109352760327, '3': 2.346964920367567}。
- fewm：['2026-12-05T08:10:00Z', '2026-12-05T10:10:00Z']；新日决策0、资金费0、成交0，NAV点44815，累计收益{'1': 2.1135650962058383, '2': 2.0712844001603337, '3': 2.029000219528121}。
- SMA：['2026-12-05T06:30:00Z', '2026-12-05T08:30:00Z']；新日决策0、资金费0、成交0，NAV点92735，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原37份真实资金费首次来源和唯一账目保留，本轮新增资金费{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}；SMA只读复用真实SPOT full87及已验证full86/85/84前缀，本轮仅新抓取已闭合分钟mark。延迟SMA shadow单独标识，不等于十策略真实报价模拟。
下轮SMA/C ['2026-12-05T08:30:00Z', '2026-12-05T10:30:00Z']，LF ['2026-12-05T10:10:00Z', '2026-12-05T12:10:00Z']；下轮实际每日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，真实资金费待计{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，首次来源37份。下轮元数据不提前记账或推进当前游标。
完整读取49930事件/24826ID、672份结论；初始16条缺实际结果0。完成24个新ID的reserve/finish。多重检验、DSR/PBO与独立未来显著性未证。

本轮12个新配置全部rejected（0 passed/12 rejected），含4个组件和8个组合。组合三倍成本391天净收益虽为2.94397510%..5.96110369%，但全路径回撤为1.04782020%..4.00553228%，收益为正不能替代预定稳健性门槛。完整9格（含旧中心）有9条不同三成本净值路径，12个新配置合计12条；相邻16边有5条Sharpe差分警示。所有新参数按真实结果finish，不因全年度盈利改成passed。

BTC21日/25日组件月正折分别7/13、8/13，最近40日各成本正5日折分别4/8、5/8，均低于要求；ETH4日/6日组件月正折6/13、3/13，近期均0/8且扩展期为零。组合BTC21日行近期4/8、BTC25日行5/8；BTC29日的两个新组合虽近期6/8，但局部近期合格比例仅50%，低于事前60%要求，因此同样淘汰。具体每折、每成本与失败条目见report/exports。

对原中心的新增诊断：其历史passed和原报告原字节保留，不重算/改写历史分类；但在本轮核心收益期限邻域中，近期严格合格比例为50%，低于60%，其他行仅0%或33.3%。这与较早调节门槛的小邻域验证不是同一稳健性问题，暴露出更重要期限参数上的敏感性，不能再把此前passed解释成普遍稳健或稳定实盘证据。原中心仍在BTC期限上边界，不宣称全局最优，不依据当前结果临时扩网择优。详见core_horizon_robustness_diagnostic.json。

原冻结账户本轮无新日决策或成交。C在2026-12-05T08:00:00.003Z按自身原BTC空头数量和各成本倍数记入6条资金费；BTC负费率对应支出，支出按1/2/3倍放大、收入不放大，ETH零数量事件保留。L4/FEWM上一轮已各记6条，本轮0条，不重复扣款，不复制其现金流。至此08时三种永续账户各自均有6条唯一计账，原本金/持仓/规则保持，C只按实际结算改变应有现金。

当前与下轮均保留37/37份历史首次来源，下轮按各自窗口待记{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}。所有首次UTC、精确毫秒/纳秒时间、rate、mark与SHA保持；SMA继续原Float/full87背景，下一日边界仍须先捕获真实full88且验证全部87前缀。原三个永续账户仍仅1个完整月折，未达180天/6折；延迟shadow独立于十策略实时报价模拟。

公共行情请求实际失败1次，原生研究阶段非零退出[]，Git启动传输失败尝试0次，均保存真实回执与原始字节。策略和每个账户均只执行一次。每日NAV CSV已无损gzip并校验原字节SHA；全部实际淘汰结果、原负收益基准、完整账本、冻结规则、登记及必要输入保留。既有历史反复使用，多重检验、DSR/PBO和未来显著性未证，仍需新的规则或独立前向证据，不能用更多相同数据调参代替。
