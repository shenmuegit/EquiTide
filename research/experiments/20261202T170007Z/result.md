# BTC入场波动上限 × ETH有限EWM窗口：实际组合结果

结果前固定BTC入场波动上限0.0125/0.0275/0.0425（样本窗口固定10日）× ETH有限EWM窗口3/16/29日。仅计算完整查重后真正新的BTC上限0.0125/0.0425两个银行及六父组合，默认BTC与全部ETH银行只读复用。资本3750/15000、目标1000/4000、原始[1,1]和其余完整规则固定，不归一化或缩放旧数量/净值。

本轮实际新计算2个BTC原生组件和6个父组合，共24个成本场景；复用6个旧原生组件（含2个匹配持有银行）和4个旧父组合。父组合历史通过3，淘汰3。

Walk-forward：2025-10-19T00:01Z至2026-11-14T00:01Z共391天；13×30天完整折+1天尾段，最近40天8×5、延伸21天5/5/5/6。33天成熟背景；固定因果规则，无标签拟合或事后选参。每一折及连续OOS整体回撤、日线和完整账本保留。这是反复研究的开发历史，未验证独立最终留出；DSR/PBO未证。
Sensitivity：BTC入场样本波动上限0.0125/0.0275/0.0425、窗口固定10日 × ETH有限EWM均线窗口3/16/29日、斜率滞后3日/强度0.0075；BTC ROC29入场3%/退出0.5%/确认5日门槛0.0025、ETH ROC5入场2%/退出0.75%/波动6日上限5.625%/成熟4/年龄36小时/预算比0.0075/预算波动窗口9日固定，代表低角与默认中心均在结果前固定；原生组件一维邻域、父组合二维邻域。输出全部变体净收益、回撤、Sharpe、Calmar及警告，不在OOS改网或择优。
Costs：1/2/3倍手续费、半价差、滑点、过去20日波动和实际数量/滞后quoteADV平方根冲击；资金费仅支出放大，收入不放大。5bp+1bp+2bp是假设，LOT/tick/minnotional、参与率<=.001、独立保证金与小时不利mark代理。线性永续不需现货借币。缺历史真实L2/TCA、经验容量、完整保证金档位和逐tick强平验证。
资金：原始权重[1,1]表示两个完整独立银行相加，3750+15000=18750 USDT，资金20:80；固定初始目标1000+4000=5000，初始目标敞口26.667%（实际以独立银行量化成交账本为准）。无自动归一化、线性缩放旧数量、父订单、转账、再平衡或交叉保证金。

|类别|BTC波动上限|ETH EWM窗口日|状态|净收益1/2/3x %|整体DD3x %|失败标准|
|---|---|---|---|---|---|---|
|native|0.0125|None|rejected|-2.81924399/-3.14160971/-3.46404823|4.49057539|positive_all_costs;ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_positive3_gte60pct;local_recent6of8_allcost_gte60pct;gross_plus_funding_to_cost1_gte2_5;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|native|0.0425|None|rejected|16.06536142/14.69414590/13.32289792|5.93727393|ten_of_thirteen_positive_complete30d_1x_folds|
|parent|0.0125|3|rejected|3.38817445/3.13735826/2.88673403|0.97276777|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent|0.0125|16|rejected|5.07911743/4.71382524/4.34868654|1.36238172|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent|0.0125|29|rejected|3.25055834/2.78553547/2.32077867|3.01767058|ten_of_thirteen_positive_complete30d_1x_folds;recent40_positive_all_costs;recent40_six_of_eight_positive5d_all_costs;local_recent6of8_allcost_gte60pct;extension21_positive_all_costs;extension21_three_of_four_positive_folds_all_costs|
|parent|0.0425|3|passed|7.16509554/6.70450939/6.24412326|1.27028490||
|parent|0.0425|16|passed|8.85603851/8.28097636/7.70607577|1.36417849||
|parent|0.0425|29|passed|7.02747942/6.35268659/5.67816790|3.92637661||

同ETH EWM窗口下，较BTC默认波动上限0.0275对照（若是当前新图，比较行标明）四指标改善0条成本行；相对旧默认中心三个成本均改善且通过的父图0个。通过仅为历史门槛，不代表稳定实盘盈利，不调整原账户。

原冻结账户按各自状态只续接一个新窗口：

- candidate：['2026-12-01T16:30:00Z', '2026-12-01T18:30:00Z']；新增每日事件0、资金费行0、成交0；完整NAV点52690，净收益{'1': 2.9900077009777704, '2': 2.914059094045651, '3': 2.8380507432385738}。
- l4h02：['2026-12-01T18:10:00Z', '2026-12-01T20:10:00Z']；新增每日事件0、资金费行0、成交0；完整NAV点45427，净收益{'1': 2.0210040735024526, '2': 1.9473097919321614, '3': 1.873392942436869}。
- fewm：['2026-12-01T18:10:00Z', '2026-12-01T20:10:00Z']；新增每日事件0、资金费行0、成交0；完整NAV点39535，净收益{'1': 1.3557566021945577, '2': 1.3135225708100995, '3': 1.2712850548389776}。
- SMA：['2026-12-01T16:30:00Z', '2026-12-01T18:30:00Z']；新增每日事件0、资金费行0、成交0；完整NAV点87571，净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

26份真实资金费首次来源原SHA/首次UTC/time/rate/mark保留；本轮账户实际资金费记录{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，Dec1_08全链唯一键{'candidate': 6, 'l4h02': 6, 'fewm': 6}，按原signed q和成本场景核算，无重复或提前入账。SMA复用真实83日背景和原Float/SMA65/1%/10bp/raw75:25，只追加闭合分钟，Dec2日事件不提前；原四账户为延迟shadow，不是paper10真实报价模拟。
下一窗口SMA/C['2026-12-01T18:30:00Z', '2026-12-01T20:30:00Z']、LF['2026-12-01T20:10:00Z', '2026-12-01T22:10:00Z']；每日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}、真实资金费待计{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}均由实际数据和各自游标推导。SMA继续重绑定本轮状态和真实full83，未来Dec2每日事件再要求真实闭合full84。
完整读取47378事件/23550ID、629份既往结论，初始16缺实际结果0；本轮全部20ID finish。

6个新父图共有6条不同的完整成本净值路径；BTC入场波动上限与ETH EWM窗口轴是否有效见joint_economic_review.json的真实决策/资金费机制比较，定义数量不当作独立试验数。
规范研究定义数（排除观察）：12512→12520；含无结果定义，不当作已完成或独立试验数。多重选择偏差、DSR/PBO和独立未来显著性未证。
各新配置的月折、最近40天五日折和局部邻域比例：

- native_BTC_ROC29H003_E0005_V10Cap0.0125_Confirm5H00025_N1000C3750_391d：月折0/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- native_BTC_ROC29H003_E0005_V10Cap0.0425_Confirm5H00025_N1000C3750_391d：月折9/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。
- parent_BTCVol10Cap0.0125_Confirm5H00025_ETHEWMS3D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折4/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- parent_BTCVol10Cap0.0125_Confirm5H00025_ETHEWMS16D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折7/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- parent_BTCVol10Cap0.0125_Confirm5H00025_ETHEWMS29D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折6/13（要求10）；近期正收益折{'1': 2, '2': 2, '3': 2}（各成本要求6/8）；局部严格比例0.500（要求0.6）。
- parent_BTCVol10Cap0.0425_Confirm5H00025_ETHEWMS3D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折12/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。
- parent_BTCVol10Cap0.0425_Confirm5H00025_ETHEWMS16D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折11/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。
- parent_BTCVol10Cap0.0425_Confirm5H00025_ETHEWMS29D3K00075_N1000_4000_raw1_1_C3750_15000_391d：月折10/13（要求10）；近期正收益折{'1': 6, '2': 6, '3': 6}（各成本要求6/8）；局部严格比例1.000（要求0.6）。

下一批依据：next_future_direction_predeclaration.json在当前结果前按完整定义覆盖顺序固定BTC入场波动上限[0.01125, 0.0275, 0.04375]（固定10日窗口） × ETH有限EWM均线窗口3/16/29日（其窗口与衰减元数据明确联动）；BTC确认5日/门槛0.0025、ETH斜率滞后3日/强度0.0075固定；完整固定其余参数、资本及原始[1,1]，已有真实组件优先复用。每个真正新配置仍须下轮按完整登记查重、保存spec、成功reserve后再运行；本轮没有计算下轮信号/现金流。

最终只读复核：本轮8个研究配置全部实际完成并finish，父图历史通过3、淘汰3；6个父图有6条不同的完整成本净值路径，8配置共有8条路径。与同ETH EWM窗口下默认BTC波动上限0.0275（窗口10日）对照比较（可能含本轮新控制，标识见比较行），四指标改善成本行0、旧控制弱支配10；三成本均改善且历史通过的配置0个。只保留原规则，不将任何新回测采用到冻结账户。
公共GET实际尝试19次，失败0次；完整原始provenance及成功/失败压缩响应已保留，共享公行情响应按同原路径/UTC/URL去重计数。没有已完成金融或账户窗口重跑，网络捕获重试不代表重复成交。监控只读取已有证据。

补充只读敏感性与下轮交接核验：全部已登记网格正Sharpe比例、近期合格比例及真实路径数见saved_sensitivity_review.json；全期正Sharpe不能代替近期一致性。全体16条相邻边的绝对Sharpe变化样本标准差为0.7499442230038861，保留1处超过2倍标准差的警告。这里只验证预定局部邻域，完整路径数与变化机制见保存结果，定义数量不是独立试验数；固定BTC/ETH结论不推广至其他或退市资产。
下一批仍为本轮结果前固定的BTC入场波动上限 × ETH EWM均线窗口。结束时完整登记只读复查发现2项已有真实组件匹配，须复用；其他请求下轮先刷新查重、保存完整spec并reserve。本轮26份既往真实资金费首次来源均保留，下一状态保留26份真实首次来源，本轮各账户实际资金费行数{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}；既往Nov29_08:00:00.002 UTC全链唯一键数{'candidate': 6, 'l4h02': 6, 'fewm': 6}，下轮待计{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，按原账户边界继续，禁止提前入账或重复。

本轮最终证据披露：8配置实际状态{'rejected': 5, 'passed': 3}。六父组合3倍成本全期净收益范围2.320778667%至7.706075768%，连续OOS整体最大回撤范围0.972767775%至3.926376615%；范围包含淘汰项，不代替逐配置判据。负收益折、亏损原账户和完整账本均保留。
淘汰native_BTC_ROC29H003_E0005_V10Cap0.0125_Confirm5H00025_N1000C3750_391d：['positive_all_costs', 'ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_positive3_gte60pct', 'local_recent6of8_allcost_gte60pct', 'gross_plus_funding_to_cost1_gte2_5', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']；1倍成本完整30日盈利折0/13，门槛10/13。
淘汰native_BTC_ROC29H003_E0005_V10Cap0.0425_Confirm5H00025_N1000C3750_391d：['ten_of_thirteen_positive_complete30d_1x_folds']；1倍成本完整30日盈利折9/13，门槛10/13。
淘汰parent_BTCVol10Cap0.0125_Confirm5H00025_ETHEWMS3D3K00075_N1000_4000_raw1_1_C3750_15000_391d：['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']；1倍成本完整30日盈利折4/13，门槛10/13。
淘汰parent_BTCVol10Cap0.0125_Confirm5H00025_ETHEWMS16D3K00075_N1000_4000_raw1_1_C3750_15000_391d：['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']；1倍成本完整30日盈利折7/13，门槛10/13。
淘汰parent_BTCVol10Cap0.0125_Confirm5H00025_ETHEWMS29D3K00075_N1000_4000_raw1_1_C3750_15000_391d：['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_positive_all_costs', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_positive_all_costs', 'extension21_three_of_four_positive_folds_all_costs']；1倍成本完整30日盈利折6/13，门槛10/13。
预声明双轴敏感性保留1处相邻Sharpe变化警告。相对直接上一轮三成本完整路径相同配置4/8，相对16个具名保护旧网格相同配置4/8。这里只是有限保存路径比对，不是全历史新颖性、独立试验数或显著性证明。相对同ETH窗口旧对照四指标同时改善成本行0，默认中心严格改善成本行0；全面改善且历史通过候选0，冻结账户不采用本轮参数。
当前26份真实资金费首次来源在三原永续账户中都已按(asset,cost,time)唯一计过，本轮新查询确认四账户资金费/日决策均0；只追加各自闭合分钟及必要风险mark，现金、原数量、desired和既有成本不重置，不重做首单或重复结算。Dec1_16:00:00.007 UTC全链三账户唯一计数仍各6；原首次UTC 2026-12-02T11:24:34.265877Z及SHA e7941e19bcc51fc97830be9b5d46c8e341da8de7ab5e058d3daa50a34972dd29不变。
下轮实际资金费待计{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，保留26份首次来源、新增0份；下轮必须从保存状态和新GET重新推导，不能照搬当前全零断言。下一批BTC上限[0.01125, 0.0275, 0.04375]、ETH窗口3/16/29在当前reserve/结果前按完整定义覆盖顺序固定。已有实际组件优先复用，其他请求仍先查重、保存完整spec和reserve。
七项参数/来源/边界/真实renderer元数据读取检查在本轮绑定前通过；旧错误描述、缺rd、旧边界断言和上轮换行匹配失败/恢复仅以原SHA历史证据保留，不冒充本轮失败。两个新BTC cap只在engine_extended及独立audit各一处准入枚举经真实合成Red→Green扩展；原八计价核心及SMA Float源码原字节。旧只读父spec冗余cap0.04原文保留，实际子spec0.0275及保存源指纹为准，不把当前上限0.0425改写进历史。ETH始终ROC5H0.02，图题从实际复用参数生成，真实读取RHS在renderer导入环境中提前验证。
原SMA保持真实full83及严格full82/81/80/79/78/77/76前缀，自己的窗口跨过Dec2_00:01才获取/使用真实闭合full84；长期终止计划不改。391天为复用开发历史，13×30天完整折及1天尾段，另保留近期40天/延伸21天；无标签拟合，使用33日成熟背景、因果下一可执行分钟成交及终止平仓成本，不称未触碰最终测试。原始[1,1]表示3750+15000两完整独立银行，目标1000+4000、初始目标敞口26.667%，不归一化、缩放旧数量、转账、再平衡或交叉保证金。1/2/3倍成本包括5bp费用、1bp半价差、2bp滑点、数量/滞后20日quoteADV平方根冲击、实际资金费及独立保证金/小时不利mark代理，收入不放大。真实历史L2/TCA、经验容量/完整保证金、DSR/PBO和独立未来盈利尚未验证，正收益回测不代表稳定实盘盈利。

只读网页最终实际汇总：原branch.lock内系统python3执行snapshot.py和checks/monitor_snapshot.py均原生退出0；12,079研究配置、10个paper账户及582次既有观察。仅汇总已有账本/报告，无新回测、模拟成交、规则或本金变化，不重部署网页或增加定时任务。全部真实结果（包括三档亏损BTC组件和淘汰项）、负收益折、网络/工程证据和监控文件一并提交main，实际commit与远端哈希由原生发布回执核对。
