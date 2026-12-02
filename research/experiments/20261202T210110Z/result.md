# BTC入场波动上限 × ETH有限EWM窗口：实际组合结果

结果前固定BTC入场波动上限0.01/0.0275/0.045（样本窗口固定10日）× ETH有限EWM窗口3/16/29日。仅计算完整查重后真正新的BTC上限0.01/0.045两个银行及六父组合，默认BTC与全部ETH银行只读复用。资本3750/15000、目标1000/4000、原始[1,1]和其余完整规则固定，不归一化或缩放旧数量/净值。

本轮实际新计算2个BTC原生组件和6个父组合，共24个成本场景；复用6个旧原生组件（含2个匹配持有银行）和4个旧父组合。父组合历史通过3，淘汰3。

Walk-forward：2025-10-19T00:01Z至2026-11-14T00:01Z共391天；13×30天完整折+1天尾段，最近40天8×5、延伸21天5/5/5/6。33天成熟背景；固定因果规则，无标签拟合或事后选参。每一折及连续OOS整体回撤、日线和完整账本保留。这是反复研究的开发历史，未验证独立最终留出；DSR/PBO未证。
Sensitivity：BTC入场样本波动上限0.01/0.0275/0.045、窗口固定10日 × ETH有限EWM均线窗口3/16/29日、斜率滞后3日/强度0.0075；BTC ROC29入场3%/退出0.5%/确认5日门槛0.0025、ETH ROC5入场2%/退出0.75%/波动6日上限5.625%/成熟4/年龄36小时/预算比0.0075/预算波动窗口9日固定，代表低角与默认中心均在结果前固定；原生组件一维邻域、父组合二维邻域。输出全部变体净收益、回撤、Sharpe、Calmar及警告，不在OOS改网或择优。
Costs：1/2/3倍手续费、半价差、滑点、过去20日波动和实际数量/滞后quoteADV平方根冲击；资金费仅支出放大，收入不放大。5bp+1bp+2bp是假设，LOT/tick/minnotional、参与率<=.001、独立保证金与小时不利mark代理。线性永续不需现货借币。缺历史真实L2/TCA、经验容量、完整保证金档位和逐tick强平验证。
资金：原始权重[1,1]表示两个完整独立银行相加，3750+15000=18750 USDT，资金20:80；固定初始目标1000+4000=5000，初始目标敞口26.667%（实际以独立银行量化成交账本为准）。无自动归一化、线性缩放旧数量、父订单、转账、再平衡或交叉保证金。

|类别|BTC波动上限|ETH EWM窗口日|状态|净收益1/2/3x %|整体DD3x %|失败标准|
|---|---|---|---|---|---|---|
|native|0.01|None|rejected|-1.00586913/-1.13538413/-1.26495803|2.16640638|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;four_underlying_native_closes1;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native|0.045|None|rejected|16.06536142/14.69414590/13.32289792|5.93727393|ten_of_thirteen_positive_complete30d_1x_folds|
|parent|0.01|3|rejected|3.75084943/3.53860338/3.32655207|0.97160995|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent|0.01|16|rejected|5.44179240/5.11507035/4.78850458|1.23700918|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent|0.01|29|rejected|3.61323331/3.18678058/2.76059671|2.85540770|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent|0.045|3|passed|7.16509554/6.70450939/6.24412326|1.27028490||
|parent|0.045|16|passed|8.85603851/8.28097636/7.70607577|1.36417849||
|parent|0.045|29|passed|7.02747942/6.35268659/5.67816790|3.92637661||

同ETH EWM窗口下，较BTC默认波动上限0.0275对照（若是当前新图，比较行标明）四指标改善0条成本行；相对旧默认中心三个成本均改善且通过的父图0个。通过仅为历史门槛，不代表稳定实盘盈利，不调整原账户。

原冻结账户按各自状态只续接一个新窗口：

- candidate：['2026-12-01T20:30:00Z', '2026-12-01T22:30:00Z']；新增每日事件0、资金费行0、成交0；完整NAV点52934，净收益{'1': 3.0029257009777544, '2': 2.9269770940456574, '3': 2.8509687432385578}。
- l4h02：['2026-12-01T22:10:00Z', '2026-12-02T00:10:00Z']；新增每日事件1、资金费行6、成交0；完整NAV点45676，净收益{'1': 2.0436736137867673, '2': 1.9699793322164538, '3': 1.8960624827211614}。
- fewm：['2026-12-01T22:10:00Z', '2026-12-02T00:10:00Z']；新增每日事件1、资金费行6、成交0；完整NAV点39784，净收益{'1': 1.3920278666494479, '2': 1.3497938352649896, '3': 1.3075563192938677}。
- SMA：['2026-12-01T20:30:00Z', '2026-12-01T22:30:00Z']；新增每日事件0、资金费行0、成交0；完整NAV点87811，净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

27份真实资金费首次来源原SHA/首次UTC/time/rate/mark保留；本轮账户实际资金费记录{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，Dec1_08全链唯一键{'candidate': 6, 'l4h02': 6, 'fewm': 6}，按原signed q和成本场景核算，无重复或提前入账。SMA复用真实83日背景和原Float/SMA65/1%/10bp/raw75:25，只追加闭合分钟，Dec2日事件不提前；原四账户为延迟shadow，不是paper10真实报价模拟。
下一窗口SMA/C['2026-12-01T22:30:00Z', '2026-12-02T00:30:00Z']、LF['2026-12-02T00:10:00Z', '2026-12-02T02:10:00Z']；每日事件{'candidate': ['2026-12-02T00:01:00Z'], 'l4h02': [], 'fewm': [], 'SMA': ['2026-12-02T00:01:00Z']}、真实资金费待计{'candidate': 6, 'l4h02': 0, 'fewm': 0, 'SMA': 0}均由实际数据和各自游标推导。SMA下一窗口将跨Dec2_00:01；必须在下轮reserve前获取真实闭合full84并验证原83日精确前缀，采用原Float每日适配；本轮不生成或提前采用full84。
完整读取47498事件/23610ID、631份既往结论，初始16缺实际结果0；本轮全部20ID finish。

6个新父图共有6条不同的完整成本净值路径；BTC入场波动上限与ETH EWM窗口轴是否有效见joint_economic_review.json的真实决策/资金费机制比较，定义数量不当作独立试验数。
规范研究定义数（排除观察）：12528→12536；含无结果定义，不当作已完成或独立试验数。多重选择偏差、DSR/PBO和独立未来显著性未证。
各新配置的月折、最近40天五日折和局部邻域比例：

- native_BTC_ROC29H003_E0005_V10Cap0.01_Confirm5H00025_N1000C3750_391d：月折0/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- native_BTC_ROC29H003_E0005_V10Cap0.045_Confirm5H00025_N1000C3750_391d：月折9/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。
- parent_BTCVol10Cap0.01_Confirm5H00025_ETHEWMS3D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折4/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- parent_BTCVol10Cap0.01_Confirm5H00025_ETHEWMS16D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折7/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- parent_BTCVol10Cap0.01_Confirm5H00025_ETHEWMS29D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折6/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- parent_BTCVol10Cap0.045_Confirm5H00025_ETHEWMS3D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折12/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。
- parent_BTCVol10Cap0.045_Confirm5H00025_ETHEWMS16D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折11/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。
- parent_BTCVol10Cap0.045_Confirm5H00025_ETHEWMS29D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折10/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。

下一批依据：next_future_direction_predeclaration.json在当前结果前按完整定义覆盖顺序固定BTC入场波动上限[0.00875, 0.0275, 0.04625]（固定10日窗口） × ETH有限EWM均线窗口3/16/29日（其窗口与衰减元数据明确联动）；BTC确认5日/门槛0.0025、ETH斜率滞后3日/强度0.0075固定；完整固定其余参数、资本及原始[1,1]，已有真实组件优先复用。每个真正新配置仍须下轮按完整登记查重、保存spec、成功reserve后再运行；本轮没有计算下轮信号/现金流。

最终只读复核：本轮8个研究配置全部实际完成并finish，父图历史通过3、淘汰3；6个父图有6条不同的完整成本净值路径，8配置共有8条路径。与同ETH EWM窗口下默认BTC波动上限0.0275（窗口10日）对照比较（可能含本轮新控制，标识见比较行），四指标改善成本行0、旧控制弱支配9；三成本均改善且历史通过的配置0个。只保留原规则，不将任何新回测采用到冻结账户。
公共GET实际尝试19次，失败0次；完整原始provenance及成功/失败压缩响应已保留，共享公行情响应按同原路径/UTC/URL去重计数。没有已完成金融或账户窗口重跑，网络捕获重试不代表重复成交。监控只读取已有证据。

补充只读敏感性与下轮交接核验：全部已登记网格正Sharpe比例、近期合格比例及真实路径数见saved_sensitivity_review.json；全期正Sharpe不能代替近期一致性。全体16条相邻边的绝对Sharpe变化样本标准差为0.5767923704068526，保留1处超过2倍标准差的警告。这里只验证预定局部邻域，完整路径数与变化机制见保存结果，定义数量不是独立试验数；固定BTC/ETH结论不推广至其他或退市资产。
下一批仍为本轮结果前固定的BTC入场波动上限 × ETH EWM均线窗口。结束时完整登记只读复查发现2项已有真实组件匹配，须复用；其他请求下轮先刷新查重、保存完整spec并reserve。本轮27份既往真实资金费首次来源均保留，下一状态保留27份真实首次来源，本轮各账户实际资金费行数{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}；既往Nov29_08:00:00.002 UTC全链唯一键数{'candidate': 6, 'l4h02': 6, 'fewm': 6}，下轮待计{'candidate': 6, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，按原账户边界继续，禁止提前入账或重复。

保存结果复核：全部8配置状态{'passed': 3, 'rejected': 5}；六父组合3倍成本收益2.760596707%–7.706075768%，连续OOS整体最大回撤0.971609955%–3.926376615%。负收益、失败折与全部已执行变体均保留。8条上轮实际配置比较行中，只有4条具有非空完整3成本NAV匹配；相对上轮完整指定网格匹配4项，两个范围分别披露，不将比较行数当作匹配数。另对18个指定旧网格的查重见older_grid_path_review.json，未做全历史NAV签名搜索。历史通过不等于独立新方法，无合格对照改善时不调整原冻结账户。
淘汰配置的月折数（1倍成本完整13折）及失败标准：

- native_BTC_ROC29H003_E0005_V10Cap0.01_Confirm5H00025_N1000C3750_391d：0/13；positive_all_costs, ten_of_thirteen_positive_complete30d_1x_folds, recent40_positive_all_costs, recent40_six_of_eight_positive5d_all_costs, local_positive3_gte60pct, local_recent6of8_allcost_gte60pct, four_underlying_native_closes1, gross_plus_funding_to_cost1_gte2_5, extension21_positive_all_costs, extension21_three_of_four_positive_folds_all_costs。
- native_BTC_ROC29H003_E0005_V10Cap0.045_Confirm5H00025_N1000C3750_391d：9/13；ten_of_thirteen_positive_complete30d_1x_folds。
- parent_BTCVol10Cap0.01_Confirm5H00025_ETHEWMS3D3K00075_N1000_4000_raw1_1_C3750_15000_391d：4/13；ten_of_thirteen_positive_complete30d_1x_folds, recent40_positive_all_costs, recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct, extension21_positive_all_costs, extension21_three_of_four_positive_folds_all_costs。
- parent_BTCVol10Cap0.01_Confirm5H00025_ETHEWMS16D3K00075_N1000_4000_raw1_1_C3750_15000_391d：7/13；ten_of_thirteen_positive_complete30d_1x_folds, recent40_positive_all_costs, recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct, extension21_positive_all_costs, extension21_three_of_four_positive_folds_all_costs。
- parent_BTCVol10Cap0.01_Confirm5H00025_ETHEWMS29D3K00075_N1000_4000_raw1_1_C3750_15000_391d：6/13；ten_of_thirteen_positive_complete30d_1x_folds, recent40_positive_all_costs, recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct, extension21_positive_all_costs, extension21_three_of_four_positive_folds_all_costs。

本轮L4/FEWM各计入Dec2_00:00实际资金费6行，再在00:01执行原每日决策，严格按自身旧持仓、实际rate/mark及成本场景核算；候选账户和SMA未跨此事件。本轮来源27份均保留原SHA/首次UTC，不拷贝账户现金流。下一窗口SMA/候选['2026-12-01T22:30:00Z', '2026-12-02T00:30:00Z']会跨Dec2_00:01，下一L4/FEWM['2026-12-02T00:10:00Z', '2026-12-02T02:10:00Z']不跨每日事件；实际资金费待计{'candidate': 6, 'l4h02': 0, 'fewm': 0, 'SMA': 0}。SMA必须在下轮reserve前获取真实闭合full84（新增Dec1现货日线）并核对原full83精确前缀，使用原Float每日适配及原状态，保持SMA65/1%/10bp/raw75:25；本轮仍为full83 mark-only，没有提前生成full84或推进事件。完整交接见next_round_account_rebinding_requirements.json。
上轮工程负对照范围更正：原负对照实际因account_windows.json不存在抛出FileNotFoundError，原退出1不能证明边界断言有效；原报告/日志保留，并在prior_boundary_negative_scope_note.json说明。本轮等真实预备输入齐备后，运行原全零假设，确实触发AssertionError且无FileNotFoundError；随后27份来源、各账户边界和事件顺序的正向检查通过。更正未改变既往或本轮金融结果、账本和登记状态。原生完成回执、复现命令和真实HTTP成功/失败见reproduction_actual.json。

公开只读监控：同一原始分支排他锁内实际运行 python3 research/monitor/snapshot.py 与 python3 checks/monitor_snapshot.py 均退出0。只汇总已有报告和账本，未新增回测、成交或账户重估；旧SMA延迟shadow与十策略真实报价模拟分开。证据与两份监控汇总一同提交main，真实push回执由发布程序核验。
