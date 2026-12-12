# ETH 对称入场阈值与 fastROC 验证

本轮预定H[.0175,.02,.0225] × ROC L[4,5,6]九格，代表H.0175/L5在结果前固定。前轮成熟样本/年龄多有净值别名且无四指标升级，本轮固定M5/age60，检验入场激活强度与实际交易/成本的变化，不预设收益方向。完整读取54270条事件/26980个ID、746份完整既往结论；初始16配置缺实际结果0。12个新配置逐项reserve后实算并finish，旧H.02同ROC和BTC完整结果只读。

完整规则：ETH对称入场阈值H[.0175,.02,.0225] × fastROC L[4,5,6]九格，代表H.0175/L5在结果前固定。固定M5/age60/minlag1h、R.0075/VW8、EWM16beta15/17lag5/rawstrength.0075、exit.00875、entrysamplelogvol6cap.05625。H=1.75%/2%/2.25%同时写入return_hurdle及long/short字段，检验较低/较高激活阈值对交易、费用与回撤的影响；不预设改善，不按结果换代表、扩网格或改门槛。ROC仅i-1与i-1-L；ROC>H空、ROC<-H多，入场优先；否则原多仅ROC<exit、原空仅ROC>-exit保留，等号退出；同向保留，趋势/波动/成熟资金费只筛新或反向入场。可得且实际年龄1..60h的最新5费率取中项，缺失阻新入；预算min(.0002,.0075*过去8日样本logvol*最新合格实际间隔小时/24)，预算间隔上限36h不变、不推断8h、不用未来费率。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定复用。

H=1.75%/2%/2.25%同时写入return_hurdle、long_entry_return_hurdle、short_entry_return_hurdle，退出buffer固定.00875（0.875%），不按ROC周期归一化阈值。只取i-1与i-1-L闭合价格；ROC>H空、ROC<-H多优先，否则原多仅ROC<exit、原空仅ROC>-exit保留，等号退出。同向保留，趋势/波动/成熟资金费仅筛新或反向入场。固定EWM16 beta15/17 lag5/rawstrength.0075、entrysamplelogvol6cap.05625；可得且实际年龄1..60h内最新5个费率取中项，缺失阻新入；预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，预算间隔上限36h与60h选样年龄不能混同，不推断固定8h。BTC29H.03/exit.005/confirm5H.0025/entryVW10cap.0275不变。九个钱算模块与全部执行AST不变；reserve前核对1173个实际ROC/持仓原函数H/E例、6个真实全表M5例与数学边界例，均非策略收益模拟。

银行3750/15000，总18750USDT，初始20:80；目标875/3500，总4375占初始23.3333%。raw wholebank权重[1,1]保留原值，不归一化、不缩放旧数量/NAV、不转账/再平衡/跨保证金、不采用到冻结账户。全局旧中心H.02/M4/age36/lag3/exit.0075/VW9/L5，仅作多参数描述对照；同ROC的H.02/M5age60固定其余相同参数，才用于隔离H的描述比较。

- native_ETH_JointPrimaryH0.0175_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.940805393210855, 14.671081279902687, 13.40189407722785]%；整体DD3=3.72494130%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.0175_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.427641843975382, 14.408408493162561, 13.389222052049776]%；整体DD3=4.14518999%；完整正月折9/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.0175_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[7.8740728444047114, 7.077381782268777, 6.280941457999489]%；整体DD3=7.01247153%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.0225_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[16.65219026304503, 15.47775699809064, 14.30357381470293]%；整体DD3=3.70429845%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.0225_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[10.17229427230757, 9.424824051903213, 8.677837481498884]%；整体DD3=4.72214464%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.0225_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[6.797075396352392, 6.129158388988554, 5.46169285132474]%；整体DD3=7.05890494%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- parent_BTC29_H003_ETH_JointPrimaryH0.0175_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.780411153901053, 14.552724355868696, 13.325492037542986]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.0175_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.369880314512674, 14.342586126476608, 13.315354417400549]%；整体DD3=3.17154194%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.0175_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[9.327025114856147, 8.477764757761562, 7.628729942160306]%；整体DD3=4.83799417%；完整正月折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.0225_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[16.349519049768404, 15.198064930419065, 14.046835827523063]%；整体DD3=3.02786198%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.0225_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[11.165602257178442, 10.35571857346913, 9.546246760959809]%；整体DD3=4.57551328%；完整正月折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.0225_FastROC6_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：rejected；1/2/3倍净收益=[8.465427156414274, 7.719186043137394, 6.973331056820498]%；整体DD3=4.86398063%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。

按时间walk-forward、二维完整敏感性和1/2/3倍成本已实算并独审。391日2025-10-19T00:01..2026-11-14T00:01是反复研究的开发历史，不能称未触碰最终测试集：33日闭合背景、13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。无拟合或标签，只用当时可得闭合价格/ADV/波动与成熟实际资金费，下一分钟OPEN执行；折间现金/数量连续、终止退出计成本，整体回撤使用完整连续OOS净值。逐折/变体净收益、回撤、Sharpe、Calmar、交易及成本占比、同期持有/现金比较见report/exports。多重选择、DSR/PBO、独立未来显著性及稳定实盘盈利未证。

新配置通过5、淘汰7，组合通过5。预定H.0175/L5三倍成本净收益13.31535442%，整体回撤3.17154194%。全局三档成本四指标升级0个。6个新组合形成6条完整三成本路径；预定对照旧NAV别名2、新有效路径10；追加完整前轮及已有对照范围旧匹配2、新路径10，不是全历史全局查重或独立alpha数量。同ROC的6个H.02配对中，三档四指标局部改善2个，只属同一开发历史描述，不替代资格门槛。九格3倍净正/Sharpe正分别9/9、9/9；边界与cliff均保留，不以局部近期比例代替整体资格，不依本轮结果换代表或扩批。

成本为单边手续费5bp假设、半价差1bp、滑点2bp、lot/tick/minnotional与滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。实际永续资金费支出按1/2/3倍压力、收入不放大；独立抵押和小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，不称真实成交或完整清算证明。

原candidate窗口['2026-12-11T08:30:00Z', '2026-12-11T10:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 3.6558617482347566, '2': 3.5647674775747484, '3': 3.473618140789725}。

原l4h02窗口['2026-12-11T10:10:00Z', '2026-12-11T12:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 3.160422390231865, '2': 3.066947162708722, '3': 2.973405348085567}。

原fewm窗口['2026-12-11T10:10:00Z', '2026-12-11T12:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 2.008516244863068, '2': 1.965742027214179, '3': 1.9229643249786044}。

原SMA窗口['2026-12-11T08:30:00Z', '2026-12-11T10:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮四原账户仅续闭合分钟mark，无新日决策、资金费或模拟成交。本金、现金、数量、desired、历史成交及成本连续，不重开首笔、不强平、不复制其他账户金额、不采用研究参数。三永续的Dec11_08实际资金费均已各一次，原NS1796976000001000000保留1ms；首次文档UTC2026-12-12T06:17:32.150291Z与BTC/ETH最早GET06:17:26.115151Z/06:17:32.148130Z及原SHA保持，全部更早资金费/日决策不重复。

55份最早实际来源、真实SPOT93 exact92与full91/full90/full89/full88/full87/full86/full85/full84均核对；当前ANYreserve前已绑各自完整新分钟、state/report、原normalizer/资金费核，不用永续日线拼造SMA背景。原Float SMA65/1%/raw75_25/10bp与2027-03-31终止计划不改。三永续仍各1完整30日折、9项独审、3类故障拒绝，SMA70完整日，均未成熟180天/六折。此为延迟shadow重建，与十策略真实报价模拟分开，无真实订单。

下一SMA/C ['2026-12-11T10:30:00Z', '2026-12-11T12:30:00Z']、LF ['2026-12-11T12:10:00Z', '2026-12-11T14:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}，最早来源保留55份、新来源0份。只按实际GET保存NS/rate/mark及最早GET/文档UTC，不推断结算时钟，不提前写下一窗口现金或生成交易。任何下一策略/账户reserve前需刷新绑定各自新分钟、当前state/report、原核与全部最早源，核对重叠、闭合、数量与去重；空new_first_sources不覆盖旧最早源。

18个新ETH成本场景中，记录的base_desire路径变化18个、成熟费率记录路径变化0个、波动路径变化0个、资金费标记路径变化15个、完整净值路径变化15个。每个H节点与同ROC实际H.02/M5age60节点分别比较，全部使用自身已登记真实状态，不构造未登记反事实收益。

24个完成ID、48条登记事件归档。实际公开GET失败0次、非零原生阶段['freeze']按原响应/源码/退出码保留。首次定义生成因family含大写M5被schema拒绝，尚无reserve、回测或账户执行；保留失败定义与原生成源码，仅统一family元数据小写后恢复，经济规则/参数/权重与九钱算核不变。完整正负折、成本变体、账本、冻结规则、登记、必要代码、实际命令及数据哈希保留，日NAV无损gzip、图实际查看。不同参数但净值相同仍保留真实已测并报告别名，不把配置数当独立alpha。

只读监控只汇总已有账户/报告，不回测、不产生成交、不改冻结规则/本金/持仓，不重部署或新建定时任务。[Binance官方SDK源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)与[官方REST说明](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)的访问UTC、版本SHA及原响应见primary_source_access与official_browser_source，下载代码未执行。复用历史不能证明稳定实盘盈利。
