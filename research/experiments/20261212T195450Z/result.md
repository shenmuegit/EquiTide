# ETH 中间阈值与4–6日 ROC 验证

预定H[.018,.019,.02] × fastROC L[4,5,6]九格，代表H.019/L5在本轮任何结果前固定。前轮ROC4处于边界且代表ROC3与旧路径匹配，本轮延长周期检验持有、成本与盈利折的变化，不按新收益换代表/扩批/调资格。完整读取54550条登记事件/27120个ID和750份完整结论；初始16配置缺实际结果0。精确旧参数只读；新具体定义分别reserve后实算并finish。完整规则：ETH对称入场H[.018,.019,.02] × fastROC L[4,5,6]九格，代表H.019/L5在本轮任何结果前固定。前轮ROC4处于网格边界、代表ROC3与旧路径匹配；本轮预定延长至4/5/6日，检验中间阈值对持有周期、成本和盈利折的影响，不按新结果换代表/扩批/改资格。H同时写入return及long/short入场字段，不按L归一化。固定M5/age60/minlag1h、R.0075/VW8、EWM16beta15/17lag5/rawstrength.0075、exit.00875、entrysamplelogvol6cap.05625；闭合i-1/i-1-L价格，ROC>H空、ROC<-H多优先；否则原多仅ROC<exit、原空仅ROC>-exit保留，等号退出，同向保留，趋势/波动/成熟资金费仅筛新或反向入场。过去可得且年龄1..60h最新5实际费率中项，缺失阻新入；预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，预算实际间隔上限36h与60h选样年龄分开，不推断8h。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定复用；精确旧节点只读，新定义先reserve。

H=1.8%/1.9%/2%同时进入return/long/short入场字段，不按L归一化。M5age60/minlag1h、R.0075/VW8、EWM16beta15/17lag5/rawstrength.0075、exit.00875、entry samplelogvol6cap.05625固定；预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，预算实际间隔上限36h与60h取样年龄分开，不推断8h。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定复用。银行3750/15000，总18750USDT、初始20:80；目标875/3500，总4375占初始23.3333%。raw wholebank权重[1,1]保留原值，不归一化，不缩放旧数量/NAV，不转账、再平衡、跨保证金或采用到冻结账户。

九个金融模块字节不变；reserve前用真实闭合33日价格检验ROC4/5/6、1173个真实H/E原函数例、6个全真实1273行资金费表M5例及4个纯算术预算边界例，均非策略收益回测。历史旧结算guard修复在本轮ANYreserve前采用并绑定，当前空资金费窗口通过，注入旧Dec10_16记录仍拒绝；原失败历史保留。

- native_ETH_JointPrimaryH0.018_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[13.642777521681616, 12.68252344430838, 11.722391092401828]%；连续OOS整体DD3=4.66394501%；正完整30日折9/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointPrimaryH0.018_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[7.8740728444047114, 7.077381782268777, 6.280941457999489]%；连续OOS整体DD3=7.01247153%；正完整30日折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointPrimaryH0.019_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[13.642777521681616, 12.68252344430838, 11.722391092401828]%；连续OOS整体DD3=4.66394501%；正完整30日折9/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。

- native_ETH_JointPrimaryH0.019_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[7.8740728444047114, 7.077381782268777, 6.280941457999489]%；连续OOS整体DD3=7.01247153%；正完整30日折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。

- parent_BTC29_H003_ETH_JointPrimaryH0.018_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[13.941988856677657, 12.961878087393263, 11.981889649682165]%；连续OOS整体DD3=4.42311973%；正完整30日折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。

- parent_BTC29_H003_ETH_JointPrimaryH0.018_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[9.327025114856147, 8.477764757761562, 7.628729942160306]%；连续OOS整体DD3=4.83799417%；正完整30日折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。

- parent_BTC29_H003_ETH_JointPrimaryH0.019_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[13.941988856677657, 12.961878087393263, 11.981889649682165]%；连续OOS整体DD3=4.42311973%；正完整30日折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。

- parent_BTC29_H003_ETH_JointPrimaryH0.019_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[9.327025114856147, 8.477764757761562, 7.628729942160306]%；连续OOS整体DD3=4.83799417%；正完整30日折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。

Walk-forward、二维完整敏感性及1/2/3倍成本均实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01反复研究，不能称未触碰最终测试集。33日闭合背景、13×30日+1尾日；近期40日8×5、延伸21日5/5/5/6。无拟合/标签，purge/embargo不适用；只用当时可得闭合价格、滞后20日ADV/波动和成熟实际资金费，下一分钟OPEN执行。折间现金/数量连续，终止退出计成本，整体回撤由完整连续OOS NAV计算。逐折/变体收益、DD、Sharpe、Calmar、成交、成本占比、同期持有/现金比较均在report/exports。DSR/PBO、多重选择后的独立显著性与稳定实盘盈利未证。

新配置通过4、淘汰4；其中组合通过4、淘汰0。预定H.019/L5三倍成本净收益11.98188965%，连续OOS整体回撤4.42311973%。相对全局同规模旧中心三档四指标升级0个，该中心其他参数不同仅作描述。H的隔离比较用同L实际H.02节点：4组中自对照0、非自对照4，三档四指标局部改善2个，自对照不计改善。4个新组合形成2条完整三成本路径；预定对照范围旧匹配0、新有效路径4；追加完整前轮及既有控制范围旧匹配0、新路径4，不是全历史全局查重或独立alpha数量。九格三倍净正/Sharpe正9/9、9/9；全体边界/cliff保留，局部近期比例不代替整体资格门槛。

费用为单边手续费5bp假设、半价差1bp、滑点2bp、真实lot/tick/minnotional、滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力，收入不放大；独立抵押与小时不利mark保证金代理；永续空头无现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，不称真实成交或完整清算证明。预定代表1/2/3倍执行费USDT[149.56384203, 298.80688802, 448.02699684]，资金费支出[34.52772325082745, 69.0554465016549, 103.58316975248235]，收入[45.3728159078905, 45.3728159078905, 45.3728159078905]；毛价格PnL/执行费比[18.478308093360653, 9.13352114300513, 6.014439587705735]只描述相同实际持仓的价格毛PnL/执行费，不能替代全成本或证明未来安全边际。

原candidate窗口['2026-12-11T16:30:00Z', '2026-12-11T18:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计净收益{'1': 3.766320269704626, '2': 3.6751772377070724, '3': 3.5839791395845255}。

原l4h02窗口['2026-12-11T18:10:00Z', '2026-12-11T20:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计净收益{'1': 3.452608239585464, '2': 3.3590630950121936, '3': 3.2654513633389337}。

原fewm窗口['2026-12-11T18:10:00Z', '2026-12-11T20:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计净收益{'1': 2.025159791108977, '2': 1.9823855734601104, '3': 1.9396078712245357}。

原SMA窗口['2026-12-11T16:30:00Z', '2026-12-11T18:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计净收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

当前四原账户仅续闭合分钟mark，无新日决策、资金费或成交；此前Dec11_16各账户6条保留且不重复。原NS1797004800001000000保留1ms，首次文档UTC2026-12-12T14:25:39.801638Z，BTC/ETH最早GET14:25:35.226661Z/14:25:39.798567Z及原raw SHA、rate/mark不改写；所有更早资金费/日决策亦各一次。各账户延续自身现金、数量、desired和成本，不重开首笔、不强平、不重置本金/持仓、不复制其他账户金额或采用研究规则。ANYreserve前56最早真实来源、各自完整新分钟/state/report与原normalizer/资金费核已绑定。真实SPOT93 exact92及full91/full90/full89/full88/full87/full86/full85/full84核对，不以永续日线替造SMA背景。原Float SMA65/1%/raw75_25/10bp及2027-03-31终止计划不改。三永续各1完整30日折、9项独审、3类故障拒绝，SMA70完整日，仍未成熟180天/六折。属于延迟shadow重建，与十策略真实报价模拟分开，无真实订单。

下一SMA/C ['2026-12-11T18:30:00Z', '2026-12-11T20:30:00Z']、LF ['2026-12-11T20:10:00Z', '2026-12-11T22:10:00Z']；日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}、实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}。保留最早来源56份、新来源0份；空new_first_sources不覆盖旧最早GET。下一reserve前刷新各自新分钟、当前state/report、原核和全部最早源，按实际窗口更新guard、数量和去重并绑定；不按时钟推断结算，不提前写下一现金。

12个新ETH成本场景含0个自对照，实际base_desire/成熟费率/波动/资金费标记/完整NAV变化12/0/0/12/12个；只比较各自登记后的真实状态与同L实际H.02控制，不计算未登记反事实收益。20个完成ID、40条reserve/finish事件归档。实际GET失败0次、非零原生阶段[]按原URL/UTC/响应SHA/退出码/stderr保存。全部正负结果、逐折/变体、完整账本、冻结规则、登记、必要代码、复现命令与数据哈希保留，日NAV无损gzip，敏感性图实际查看。

只读监控汇总已有报告，不回测/产生成交/改本金或持仓，不重部署或新增定时任务。[官方SDK源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)和[官方REST文档](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)本轮访问UTC、版本SHA、原响应见primary_source_access/official_browser_source；下载代码未执行。复用历史不能证明稳定实盘盈利。
