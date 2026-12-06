# BTC 方向确认期限 × ETH 资金费预算联合敏感性

BTC方向确认期限3/5/7个完整日，确认阈值固定.0025 × ETH资金费预算系数R=.005/.0075/.01。固定BTC N875 C3750,ROC29H.03 exit.005 VW10cap.0275；ETH N3500 C15000,ROC5H.02 exit.0075 EWM16lag3strength.0075 VW6cap.05625 M4age36 BudgetVW9 longonly。资金费预算使用过去成熟M4费率和最新实际结算间隔：min(.0002,R*pastVW9_sigma*actual_interval_hours/24)，不得预知资金费或改用名义8小时。仅新建/反转入场适用；原持仓保留与常规退出不受入场门槛强制平仓。完整参数冻结；精确旧配置只读。

BTC本金3750、ETH本金15000，总18750 USDT，完整银行原始权重[1,1]，初始资金20:80；入场目标固定875/3500 USDT，合计4375，占初始本金23.3333%。缺失参数组件重新计算实际lot数量、费用/价差/滑点/成交量冲击、资金费与独立保证金，不缩放旧数量/净值，不自动归一化，不产生父组合订单/转账/交叉保证金。
预定3×3网格：BTC方向确认期限W=3/5/7个完整日、确认阈值固定.0025；ETH预算系数R=.005/.0075/.01，预算=min(.0002,R*过去VW9样本日对数波动率*最新成熟实际结算间隔小时/24)。固定M4成熟费率、至少1小时滞后、最多36小时；不得使用未来费率或替换成名义8小时。仅新建/反转入场应用门槛，不强制退出原持仓。
其余完整规则固定：BTC ROC29H.03 exit.005 VW10cap.0275；ETH longonly、ROC5H.02 exit.0075 finiteEWM16lag3strength.0075 VW6cap.05625。完整具体配置查重后只复用已有真实结果，实际新配置与成本场景数见下表及trial_counts。
Walk-forward：391天复用开发历史2025-10-19T00:01Z..2026-11-14T00:01Z，13个30日折+1日尾段；最近40日8×5日、扩展21日5/5/5/6；33日已完成背景，固定规则不拟合本轮OOS，非未触碰最终测试集。各折继承现金/持仓，终止退出扣成本，整体回撤取完整连续净值。
敏感性：完整组合与组件邻域的净收益、整体回撤、Sharpe、Calmar、逐折与邻接变化见report、exports及图。所有实际评估的新参数变体各自reserve/finish，旧实际中心与基准只读。预定正收益、近期与局部门槛不根据当前结果改变；边界/Sharpe变化警示另报。
成本：1/2/3倍手续费5bp假设、半价差1bp、滑点2bp，实际订单量/滞后20日quoteADV与波动平方根冲击、tick/lot/minnotional、参与率<=.001；真实资金费支出放大、收入不放大，独立保证金及小时不利mark代理。线性永续无现货借币需求；缺真实L2/TCA及完整历史保证金档位。与同金额持有/现金及同规模原中心比较，多重检验/DSR/PBO与稳定实盘盈利未证。

|名称|类别|状态|净收益1/2/3x %|连续整体DD3x %|淘汰理由|
|---|---|---|---|---|---|
|native_BTC_entry_directional_confirmation_lookback_days_3_N875_391d|native/component|passed|13.24203148/12.03295548/10.82387297|4.94680158||
|native_BTC_entry_directional_confirmation_lookback_days_7_N875_391d|native/component|passed|13.81773998/12.64666683/11.47572068|5.26628434||
|native_ETH_entry_funding_volatility_ratio_0.005_N3500_391d|native/component|rejected|4.89669411/4.71908561/4.54151621|1.36539690|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native_ETH_entry_funding_volatility_ratio_0.01_N3500_391d|native/component|rejected|6.17152127/5.84284829/5.51410175|1.34651814|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent_BTCconfirmW3_ETHfundR0.005_N875_3500_raw1_1_391d|parent/candidate|passed|6.56576158/6.18185958/5.79798756|1.19637059||
|parent_BTCconfirmW3_ETHfundR0.0075_N875_3500_raw1_1_391d|parent/candidate|passed|7.58562332/7.08086973/6.57605599|1.19637059||
|parent_BTCconfirmW3_ETHfundR0.01_N875_3500_raw1_1_391d|parent/candidate|passed|7.58562332/7.08086973/6.57605599|1.19637059||
|parent_BTCconfirmW5_ETHfundR0.005_N875_3500_raw1_1_391d|parent/candidate|passed|6.94512213/6.59112782/6.23718974|1.19282672||
|parent_BTCconfirmW5_ETHfundR0.01_N875_3500_raw1_1_391d|parent/candidate|passed|7.96498386/7.49013796/7.01525817|1.19282672||
|parent_BTCconfirmW7_ETHfundR0.005_N875_3500_raw1_1_391d|parent/candidate|passed|6.68090328/6.30460185/5.92835710|1.19487689||
|parent_BTCconfirmW7_ETHfundR0.0075_N875_3500_raw1_1_391d|parent/candidate|passed|7.70076502/7.20361200/6.70642553|1.19487689||
|parent_BTCconfirmW7_ETHfundR0.01_N875_3500_raw1_1_391d|parent/candidate|passed|7.70076502/7.20361200/6.70642553|1.19487689||

新增策略父组合通过8、淘汰0。各成本相对固定875/3500、BTC确认5日/ETH资金费R.0075中心四指标改善并通过的组合0；这是一项比较诊断，不作事后最优选择或稳定实盘盈利声明。

逐配置折与敏感性证据：
- native_BTC_entry_directional_confirmation_lookback_days_3_N875_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_BTC_entry_directional_confirmation_lookback_days_7_N875_391d：月正折10/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_entry_funding_volatility_ratio_0.005_N3500_391d：月正折4/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- native_ETH_entry_funding_volatility_ratio_0.01_N3500_391d：月正折7/13；最近40日各成本正5日折{'1': 0, '2': 0, '3': 0}；局部严格比例0.000，维数1。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW3_ETHfundR0.005_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW3_ETHfundR0.0075_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW3_ETHfundR0.01_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW5_ETHfundR0.005_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW5_ETHfundR0.01_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW7_ETHfundR0.005_N875_3500_raw1_1_391d：月正折11/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW7_ETHfundR0.0075_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。
- parent_BTCconfirmW7_ETHfundR0.01_N875_3500_raw1_1_391d：月正折12/13；最近40日各成本正5日折{'1': 6, '2': 6, '3': 6}；局部严格比例1.000，维数2。逐折与逐成本数据见report.json，原生完整账本和父组合来源见results。

冻结原账户各续接一次，延续各自现金与数量记账、冻结规则和全NAV前缀：
- candidate：['2026-12-05T04:30:00Z', '2026-12-05T06:30:00Z']；新日决策0、资金费0、成交0，NAV点57846，累计收益{'1': 3.9326586493182214, '2': 3.8567100423861023, '3': 3.780701691579025}。
- l4h02：['2026-12-05T06:10:00Z', '2026-12-05T08:10:00Z']；新日决策0、资金费6、成交0，NAV点50585，累计收益{'1': 2.494238382259528, '2': 2.4205149352760413, '3': 2.3465689203675755}。
- fewm：['2026-12-05T06:10:00Z', '2026-12-05T08:10:00Z']；新日决策0、资金费6、成交0，NAV点44693，累计收益{'1': 2.112931496205861, '2': 2.070650800160334, '3': 2.0283666195281214}。
- SMA：['2026-12-05T04:30:00Z', '2026-12-05T06:30:00Z']；新日决策0、资金费0、成交0，NAV点92615，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

原37份真实资金费首次来源和唯一账目保留，本轮新增资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}；SMA只读复用真实SPOT full87及已验证full86/85/84前缀，本轮仅新抓取已闭合分钟mark。延迟SMA shadow单独标识，不等于十策略真实报价模拟。
下轮SMA/C ['2026-12-05T06:30:00Z', '2026-12-05T08:30:00Z']，LF ['2026-12-05T08:10:00Z', '2026-12-05T10:10:00Z']；下轮实际每日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，真实资金费待计{'candidate': 6, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，首次来源37份。下轮元数据不提前记账或推进当前游标。
完整读取49862事件/24792ID、671份结论；初始16条缺实际结果0。完成24个新ID的reserve/finish。多重检验、DSR/PBO与独立未来显著性未证。

本轮新配置10 passed、2 rejected，8个组合三倍成本391天净收益5.79798756%..7.01525817%，全路径回撤1.19282672%..1.19637059%。完整9格（含旧中心）只有6条不同的三成本净值路径；12个新配置合计10条路径，其中1个新组合与预定旧中心路径相同，配置数不等于独立统计验证次数。相邻16边有3条Sharpe差分超过2倍样本标准差警示，不按当前结果扩网或重选代表。

BTC确认3日、5日、7日产生不同路径；ETH R=.005收紧资金费预算后改变路径，R=.01与原.0075一致。原5日/.0075中心仍是本批净收益最高的预定点，未找到全成本四指标改善的新方案。ETH两个组件虽全年正收益，月度及近期仍不足：[{"name": "native_ETH_entry_funding_volatility_ratio_0.005_N3500_391d", "positive_months_1x": 4, "recent_positive_folds": {"1": 0, "2": 0, "3": 0}, "failed": ["ten_of_thirteen_positive_complete30d_1x_folds", "recent40_positive_all_costs", "recent40_six_of_eight_positive5d_all_costs", "local_recent6of8_allcost_gte60pct", "extension21_positive_all_costs", "extension21_three_of_four_positive_folds_all_costs"]}, {"name": "native_ETH_entry_funding_volatility_ratio_0.01_N3500_391d", "positive_months_1x": 7, "recent_positive_folds": {"1": 0, "2": 0, "3": 0}, "failed": ["ten_of_thirteen_positive_complete30d_1x_folds", "recent40_positive_all_costs", "recent40_six_of_eight_positive5d_all_costs", "local_recent6of8_allcost_gte60pct", "extension21_positive_all_costs", "extension21_three_of_four_positive_folds_all_costs"]}]。旧持有基准的负收益和旧分类保持，不冒充新测试；稳定实盘盈利、DSR/PBO与未来显著性未证。

原冻结账户本轮无日决策或新成交。L4/FEWM各在2026-12-05T08:00:00.003Z实际结算6条资金费，C/SMA本轮0条；BTC负资金费率对应原有空头支出，各账户按自身旧数量及1/2/3倍成本分别扣除，ETH零数量事件仍逐条留账。负支出压力放大、收入不放大；不复制其他账户现金流，不重置本金/现金/持仓。首次来源仍用上一轮原始获取UTC、精确毫秒/纳秒字段及哈希，无名义8小时取整。详见current_08_funding_verification。

已绑定37份历史首次来源，下轮仍保留37份；新增首次来源0份，按各自下一窗口待记{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}。当前08时唯一计账为C0/L4六/FEWM六；C将在下一覆盖窗口单独记账，不能重复计L4/FEWM。下轮仍需刷新公开GET和列表实际长度，保留首次UTC、rate、mark和SHA。

公共行情请求实际失败1次，原生研究阶段非零退出[]；开始时Git ls-remote发生一次真实TLS握手失败，经有界重试成功，原退出码/命令/输出及脚本保留于startup_remote_retry_evidence。没有策略或账户重跑，没有用结果改写规则。每日NAV CSV已无损gzip并校验原SHA；所有真实结果、完整账本、冻结规则、登记和必要输入保留。SMA维持原Float/full87，延迟shadow独立于十策略真实报价模拟；原三个永续账户仍各仅1个完整月折，未达180天/6折。
