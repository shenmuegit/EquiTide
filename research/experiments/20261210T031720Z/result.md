# ETH 只做空方向检验

本轮预定ETH short_only H[.0175,.02,.0225] × BTC29 primary H[.03,.030625,.03125]，代表BTC3%/ETH2%事前固定。经济假设是隔离ETH多头敞口贡献，检验只保留空头或现金能否改善收益/风险和近期一致性，不预设盈利。ETH ROC5、exit.0075、EWM16 lag3 strength.0075、VW6 cap.05625、M4 age36 minlag1h R.0075 BudgetVW9与BTC exit.005 confirm5H.0025 VW10cap.0275固定；资金费/趋势/波动门槛后把正方向变为现金，负方向不变。旧同H、同BTC、同资金和目标的双向12配置全部预先固定对照；当前H2%和旧H2%只差方向限制。

raw完整银行权重[1,1]，本金3750/15000共18750，初始20:80；目标875/3500共4375，占23.3333%。不归一化、不缩放旧数量/净值、不转账、不交叉保证金、不再平衡、不采用到任何冻结账户。8个钱算模块字节不变，全部成交/数量/费用/资金费/保证金/净值函数AST不变，仅活动方向派发新增short_only；独审用独立条件式验证非正方向。

首轮实现把过滤放在premium提前返回之后，实际没有执行约束，独审发现审计字段缺失及ETH正仓段。该轮虽完成实际数值计算，但不符合short_only规格，不能作为此配置有效结果。原代码42份、原报告、12个净值档案、原绑定和回执全部封存于invalid_implementation_attempt01，路径映射与SHA保留；12条以blocked/result_available=false关闭。未改网格、代表点、数据或失败门槛；修正活动路径并用实际派发的整数用例先红后绿，再绑定、逐条重新reserve，完成1次有效重试。总计2次数值执行，只有后一次为合格规格执行；没有已完成有效配置再回测。恢复中系统解释器缺NumPy导入即停、旧bind回执重名也分别留档，换用既有研究venv及保存旧回执后从断点继续，没有重做blocked登记或原账户计算。

有效重试实际9个ETH原生成本模拟和27个组合场景，独审/finish后0 passed/12 rejected。旧20项/60成本场景只读，父组合组件闭包事前完整。初轮不合规36场景也原样保留，不计为有效结果或独立alpha。

- native_ETH_short_only_H0.0175_N3500_391d：rejected；1/2/3倍成本净收益5.85957616%/5.46140470%/5.06293093%；连续整体DD3=3.92867886%；盈利完整30日折5/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_short_only_H0.02_N3500_391d：rejected；1/2/3倍成本净收益7.83369088%/7.47473648%/7.11562528%；连续整体DD3=2.60639818%；盈利完整30日折6/13；近期盈利5日折{'1': 1, '2': 1, '3': 1}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_short_only_H0.0225_N3500_391d：rejected；1/2/3倍成本净收益7.12742552%/6.85283662%/6.57809064%；连续整体DD3=2.08871839%；盈利完整30日折5/13；近期盈利5日折{'1': 0, '2': 0, '3': 0}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.0175_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益7.71542777%/7.18498309%/6.65432152%；连续整体DD3=2.80624287%；盈利完整30日折8/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.02_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益9.29471954%/8.79564851%/8.29647700%；连续整体DD3=1.74705303%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.0225_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益8.72970726%/8.29812863%/7.86644929%；连续整体DD3=1.74467214%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.0175_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益7.62217475%/7.09233355%/6.56227544%；连续整体DD3=2.80624287%；盈利完整30日折8/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.02_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益9.20146652%/8.70299898%/8.20443092%；连续整体DD3=1.74705303%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.030625_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.0225_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益8.63645423%/8.20547909%/7.77440321%；连续整体DD3=1.74467214%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.0175_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益7.62217475%/7.09233355%/6.56227544%；连续整体DD3=2.80624287%；盈利完整30日折8/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.02_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益9.20146652%/8.70299898%/8.20443092%；连续整体DD3=1.74705303%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

- parent_BTC29_PrimaryH0.03125_Exit005_ConfirmW5_H0025_ETHrocL5_ShortOnly_H0.0225_N875_3500_raw1_1_391d：rejected；1/2/3倍成本净收益8.63645423%/8.20547909%/7.77440321%；连续整体DD3=1.74467214%；盈利完整30日折9/13；近期盈利5日折{'1': 6, '2': 6, '3': 6}；失败判据['ten_of_thirteen_positive_complete30d_1x_folds']。

Walk-forward、双参数敏感性与1/2/3倍成本均实际执行并独立审计。391天为2025-10-19T00:01..2026-11-14T00:01复用开发历史，33日闭合背景；13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。无拟合/标签，闭合过去价格、ADV、波动及已成熟资金费后下一分钟OPEN执行；各折继承现金/数量，终止退出计成本，完整连续OOS净值计算整体DD。无未来数据、测试集调参或按本轮结果扩网格，不称未触碰最终测试集；多重选择、DSR/PBO、独立未来显著性与稳定实盘盈利未证。全变体收益/回撤/Sharpe/Calmar、邻接警示及边界见report、exports和metric_boundary_diagnostic。组件与组合分别按原门槛分类，正累计收益不能覆盖稳健性失败。

同H方向对照完整三成本NAV排重：旧路径别名0项、新路径9条，9父组合仅6条不同路径。对上一轮完整批次及预定旧对照作补充后验只读排重：旧匹配0项，扩展范围新路径9条；不是事前新增基准、不是独立试验数，没有改旧分类。相对旧双向H2%基准全成本四指标同步改善的历史通过组合为0个。

成本含5bp手续费假设、1bp半价差、2bp滑点、lot-floor数量、tick/minnotional、滞后20日quoteADV及波动平方根冲击、参与率<=.001；真实永续资金费支出按倍数压力、收入不放大，独立保证金/小时不利mark代理，无现货借币需求。缺历史L2/TCA、完整保证金档位及小时内完整路径，模型容量不等于实际成交能力。组合相加共同时间轴美元NAV，不平均收益或Sharpe；实际交易数、成本分项/占比、同资金和目标持有/现金比较均保存。

原candidate窗口['2026-12-09T00:30:00Z', '2026-12-09T02:30:00Z']：日事件0、资金费0、成交0；累计收益{'1': 3.9556867569642495, '2': 3.8663385113547166, '3': 3.7769351996202127}。

原l4h02窗口['2026-12-09T02:10:00Z', '2026-12-09T04:10:00Z']：日事件0、资金费0、成交0；累计收益{'1': 2.4141526256111545, '2': 2.340146907407914, '3': 2.2659186212796723}。

原fewm窗口['2026-12-09T02:10:00Z', '2026-12-09T04:10:00Z']：日事件0、资金费0、成交0；累计收益{'1': 1.9847942855684586, '2': 1.942061955571317, '3': 1.8993261409874895}。

原SMA窗口['2026-12-09T00:30:00Z', '2026-12-09T02:30:00Z']：日事件0、资金费0、成交0；累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

四个原窗口均仅追加闭合mark；Dec9午夜资金费和原日决策已由各自此前窗口完整各记一次，C的旧BTC/ETH空仓6行及LF12行含ETH零仓原样保留，不按新策略更改规则/本金/持仓，不重复结算。原Float SMA65/1%/75:25/10bp及真实full91/exact90、full89/full88/full87/full86/full85/full84前缀连续；新自身121分钟响应在任何当前reserve前预取，计算时只读原字节、真实取得UTC不改，现金/数量/desired/成本/交易和旧NAV前缀完整。三永续仍仅1完整30日折、9项独审/3类故障拒绝，未达180天/六折；SMA也不足180天。取得时刻晚于执行参考，均为延迟shadow，与十策略真实报价模拟分列；未下真实订单。

下一SMA/C ['2026-12-09T02:30:00Z', '2026-12-09T04:30:00Z']，LF ['2026-12-09T04:10:00Z', '2026-12-09T06:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，保留首次来源48份。仅mark时复用实际full91/exact90与准备的原mark源代码，先绑定新的自身前驱状态/报告与实际分钟输入，再reserve；刷新实际结算，来源数量/时间不假定8小时。没有提前执行下一窗口或采用short_only研究规则。

公开来源按实际回执核验；本轮公共GET失败0次，阶段非零['freeze_attempt01', 'recovery_interpreter_attempt01', 'audit_attempt01', 'bind_receipt_collision']；恢复环境/回执碰撞的额外原始输出也保留。48份最早资金费GET、稍晚文档UTC、NS/rate/mark/SHA均原样；新增来源若有另存真实首次时钟。24个唯一完成ID、72条原始reserve/blocked/reserve/finish及观察事件完整归档。所有正负结果和失败、完整账本/冻结规则/登记/必要代码与数据哈希保存，日NAV无损gzip，敏感性图实际查看。

本轮实际查阅[Binance资金费官方文档](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)与[Spot K线官方文档](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market)，访问2026-12-10；字段与源版本/SHA见official_browser_source、primary_source_access及真实GET，不用文档示例行情。后续先完整具体配置查重并固定有经济理由的新批次，优先复用已有组件净值；不重复本轮已完成有效配置，不按收益重写失败标准。
