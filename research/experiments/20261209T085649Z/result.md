# ETH 反转周期与 BTC 原门槛组合验证

预定ETH反转ROC1/2/3日 × 已测试BTC29 primaryH0.03/0.030625/0.03125。BTC exit0.005、confirm5H0.0025、VW10cap0.0275固定；ETH H0.02、exit0.0075、longonly、finiteEWM16/lag3/strength0.0075、VW6cap0.05625、资金费M4/age36h/minlag1h/R0.0075BudgetVW9均固定。只新测ETH1原生组件与3父组合，其余实际结果只读。原始完整银行权重[1,1]，本金3750/15000共18750，初始20:80；固定目标875/3500合4375，占23.3333%，不归一化、不缩放旧数量/净值、不转账、不交叉保证金或账户采用。

4个新具体配置逐个spec保存并reserve成功，实际执行3个ETH原生成本模拟与9个新组合场景，独审finish后0 passed/4 rejected；16项旧结果只读，成功、负收益折和失败判据全存，旧分类不改。

- native_ETH_lookback_days_1_N3500_391d：rejected；成本1/2/3倍净收益1.40075751%/0.79182940%/0.18328561%，连续整体DD3 4.43262564%，月盈利折4/13，最近40日正5日折{'1': 0, '2': 0, '3': 0}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL1_N875_3500_raw1_1_391d：rejected；成本1/2/3倍净收益4.14837285%/3.44932285%/2.75060526%，连续整体DD3 3.54272294%，月盈利折9/13，最近40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL1_N875_3500_raw1_1_391d：rejected；成本1/2/3倍净收益4.05511983%/3.35667331%/2.65855918%，连续整体DD3 3.54272294%，月盈利折9/13，最近40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL1_N875_3500_raw1_1_391d：rejected；成本1/2/3倍净收益4.05511983%/3.35667331%/2.65855918%，连续整体DD3 3.54272294%，月盈利折9/13，最近40日正5日折{'1': 6, '2': 6, '3': 6}，失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

ETH1组件实际状态为rejected，所有盈利月折、近期、扩展期及局部门槛均按预先标准独立判定；累计收益符号不替代稳健性。组合通过仅表示完整组合达到其历史门槛，不改变组件实际分类，也不证明ETH1优于ETH2/3或ETH5。

Walk-forward、两参数敏感性与1/2/3倍成本均实际完成并独立审计。391天为复用开发历史2025-10-19T00:01..2026-11-14T00:01；33日已闭合背景，13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。无本轮拟合或未来标签，不称未触碰最终测试集；各折继承现金/数量，终止退出计成本，整体DD取完整连续NAV。逐折、逐变体、邻接警示及边界极值见report、exports和图；旧宽期限失败不抹去。试验数不等于独立alpha试验数，DSR/PBO、独立未来显著性和稳定实盘盈利未证。

预定旧对照下别名0项，新增不同全成本路径3条，完整9格父组合有6条不同路径（BTC3.0625%/3.125%既有路径相同不计独立收益证据）。额外四个ETH5对照在reserve前固定：native对同资本/目标ETH5，parent对同BTC完整组件、仅ETH5替换的旧组合；详见previous_ETH_L5_controls.json。相对该匹配ETH5对照，全成本收益/回撤/Sharpe/Calmar严格同步改善0项，旧对照弱支配4项；与原H3%/ETH5中心另列，不事后挑代表或改冻结规则。

成本包含5bp手续费假设、1bp半价差、2bp滑点、真实lot数量/滞后20日quoteADV与波动平方根冲击、tick/lot/minnotional和参与率<=.001；真实永续资金费负支出按倍数压力、收入不放大，独立保证金及小时不利mark代理，无现货借币需求。缺历史L2/TCA与完整保证金档位，不宣称实际成交能力。组合按共同时间轴求美元NAV之和，不平均收益或Sharpe。

原candidate窗口['2026-12-08T06:30:00Z', '2026-12-08T08:30:00Z']：日事件0、资金费6、成交0，累计收益{'1': 3.8202924881679534, '2': 3.7310610809531575, '3': 3.6417746076133684}。

原l4h02窗口['2026-12-08T08:10:00Z', '2026-12-08T10:10:00Z']：日事件0、资金费0、成交0，累计收益{'1': 2.411285888678316, '2': 2.3373385896724663, '3': 2.263168722741593}。

原fewm窗口['2026-12-08T08:10:00Z', '2026-12-08T10:10:00Z']：日事件0、资金费0、成交0，累计收益{'1': 1.9802075064759617, '2': 1.9375686471945874, '3': 1.8949263033265495}。

原SMA窗口['2026-12-08T06:30:00Z', '2026-12-08T08:30:00Z']：日事件0、资金费0、成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原C窗口含Dec8_08资金费6行，按其原BTC空头仓位收到正资金费收入不随成本倍数放大；原ETH空头仓位在负费率下产生支出，分别按1/2/3成本倍数压力。L4/FEWM该次资金费各6条已在上轮完成，本轮不重复，其旧ETH零行原样保留；不把C ETH空头仓位当旧午夜或LF零仓。SMA仅追加闭合mark，四账户日决策/成交均0，现金仅按本账户资金费变化，数量/desired/已付费用/完整NAV前缀不变。Dec8午夜与原日事件均已完成不重复。原Float SMA65/1%/raw75:25/10bp及本金不变，真实full90/full89/full88/full87/full86/full85/full84前缀核对，不新增日决策。三永续仅1完整30日折、各9项独审和3类故障拒绝，不达180天/六折。原账户取得时间晚于执行参考时刻，属于延迟shadow重建，与十策略实时报价模拟分列；未下真实订单。

下轮SMA/C ['2026-12-08T08:30:00Z', '2026-12-08T10:30:00Z']，LF ['2026-12-08T10:10:00Z', '2026-12-08T12:10:00Z']；日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，首次来源46份。全46既有来源的每资产最早成功GET UTC、稍晚文档UTC、NS/rate/mark/响应SHA原样保留；按实际GET刷新而非假定8小时，所有下轮信息只为元数据。次轮SMA marks-only复用真实full90/exact89prefix和预备模板；未来Dec9原日事件先真实full91/exact90prefix再reserve。

公共GET实际失败0次，非零阶段[]；原始响应、失败证据与真实回执全部保留，金融及每原账户窗口只执行一次。23520行日NAV CSV逐字节无损gzip，完整账本/规则/登记/所有结果和SHA保留，图已实际查看。

下一批依据：本轮ETH1实际通过/淘汰、全部失败判据与相对ETH5匹配对照均已留档，不按累计正收益或组合通过改写组件分类。全成本四指标严格改善0项；下一批在有预先经济假设的周期/资金费约束或完整权重组合上测试，按完整配置查重，优先复用已有组件NAV，不因族名排除新参数、不重跑ETH1精确配置。

本轮实际查阅[Binance官方资金费](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)与[现货K线](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market)，访问2026-12-09；字段、版本/SHA见official_browser_source.json、primary_source_access.json和实际捕获回执，不用文档示例行情。
