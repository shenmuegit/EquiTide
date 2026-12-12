# ETH 较高入场阈值邻域与较短 fastROC 验证

本轮预定H[.02,.021,.022,.0225] × ROC L[3,4,5]十二格，代表H.022/L4在结果前固定。上轮H.0225/L4及H.0175/L6出现匹配局部改善，本轮固定较高H邻域并加入ROC3，检验平台、边界和实际成本，不预设方向，不按本轮结果换代表或扩批。完整读取54338条事件/27014个ID、747份完整既往结论；初始16配置缺实际结果0。旧4个网格节点及BTC实际组件只读；其余16个新配置各自先reserve再计算、finish，其中新H.02/L3对照也独立登记实算，不能冒充旧结果。

完整规则：ETH对称入场阈值H[.02,.021,.022,.0225] × fastROC L[3,4,5]十二格，代表H.022/L4在结果前固定。上轮H.0225/L4和H.0175/L6对匹配H.02出现局部改善，本轮预定较高阈值邻域并加入较短ROC3，不按新结果换代表/扩批/改门槛。H=2%/2.1%/2.2%/2.25%同时写入return及long/short入场字段，不按L归一化。固定M5/age60/minlag1h、R.0075/VW8、EWM16beta15/17lag5/rawstrength.0075、exit.00875、entrysamplelogvol6cap.05625。只取i-1/i-1-L闭合价格，ROC>H空、ROC<-H多优先；否则原多仅ROC<exit、原空仅ROC>-exit保留，等号退出；同向保留，趋势/波动/成熟资金费只筛新或反向入场。过去可得且年龄1..60h最新5费率取中项，缺失阻新入；预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，间隔合法上限36h不变，不推断8h、不用未来费率。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定复用；H.02/L3如无旧结果也先reserve实算，不能充作已验证对照。

H=2%/2.1%/2.2%/2.25%同时写入return、long、short入场字段；退出buffer.00875（0.875%）固定，不按L归一化。ROC只用i-1/i-1-L闭合价格，入场优先，严格同向保留/退出，等号退出。固定M5/age60/minlag1h、R.0075/VW8、EWM16beta15/17lag5/rawstrength.0075、entrysamplelogvol6cap.05625；过去可得且年龄1..60h内最新5费率取中项，缺失阻新入；预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，预算间隔合法上限36h与60h选样年龄不可混同，不推断8h、不用未来费率。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定。九个钱算模块和全部执行AST不变，reserve前核对1564个真实ROC/持仓H/E原函数例、6个实际资金费全表M5例及纯算术边界例，均非策略收益模拟。

银行3750/15000，总18750USDT，初始20:80；目标875/3500，总4375占初始23.3333%。raw wholebank权重[1,1]原值保留，不归一化、不缩放旧数量/NAV、不转账/再平衡/跨保证金，不采用到冻结账户。全局旧中心H.02/M4age36/lag3/exit.0075/VW9/L5只作多参数描述对照；隔离H使用同ROC的实际H.02/M5age60节点，新的H.02/L3自身不是独立配对改善。

- native_ETH_JointPrimaryH0.02_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.370981351212931, 13.967932251561322, 12.565053095143043]%；整体DD3=3.60459975%；完整正月折10/13；近期正5日折{'1': 3, '2': 3, '3': 3}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.021_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.370981351212931, 13.967932251561322, 12.565053095143043]%；整体DD3=3.60459975%；完整正月折10/13；近期正5日折{'1': 3, '2': 3, '3': 3}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.021_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[17.11746702352446, 15.90451696551658, 14.691758520975352]%；整体DD3=3.69145441%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.021_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[12.063409306500205, 11.230066629046377, 10.397068214359217]%；整体DD3=4.72214464%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.022_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.296515498542472, 13.89357164625753, 12.490508292405922]%；整体DD3=3.67448429%；完整正月折10/13；近期正5日折{'1': 3, '2': 3, '3': 3}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.022_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[16.65219026304503, 15.47775699809064, 14.30357381470293]%；整体DD3=3.70429845%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.022_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[9.79363903267705, 9.043607776144324, 8.294060060544961]%；整体DD3=4.72214464%；完整正月折8/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointPrimaryH0.0225_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N3500_391d：rejected；1/2/3倍净收益=[15.296515498542472, 13.89357164625753, 12.490508292405922]%；整体DD3=3.67448429%；完整正月折10/13；近期正5日折{'1': 3, '2': 3, '3': 3}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- parent_BTC29_H003_ETH_JointPrimaryH0.02_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.32455192030271, 13.990205133195598, 12.656019251875161]%；整体DD3=3.06509156%；完整正月折11/13；近期正5日折{'1': 7, '2': 7, '3': 7}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.021_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.32455192030271, 13.990205133195598, 12.656019251875161]%；整体DD3=3.06509156%；完整正月折11/13；近期正5日折{'1': 7, '2': 7, '3': 7}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.021_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[16.721740458151956, 15.539472904359798, 14.357383592540973]%；整体DD3=3.23349379%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.021_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[12.678494284532537, 11.799912635183652, 10.921631347248105]%；整体DD3=4.57551328%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.022_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.264979238166365, 13.930716648952579, 12.596383409685451]%；整体DD3=2.92435010%；完整正月折11/13；近期正5日折{'1': 7, '2': 7, '3': 7}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.022_FastROC4_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[16.349519049768404, 15.198064930419065, 14.046835827523063]%；整体DD3=3.02786198%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.022_FastROC5_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[10.862678065474007, 10.050745552862006, 9.2392248241967]%；整体DD3=4.57551328%；完整正月折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointPrimaryH0.0225_FastROC3_M5_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A60_N875_3500_raw1_1_391d：passed；1/2/3倍净收益=[15.264979238166365, 13.930716648952579, 12.596383409685451]%；整体DD3=2.92435010%；完整正月折11/13；近期正5日折{'1': 7, '2': 7, '3': 7}；失败[]。

按时间walk-forward、二维完整敏感性及1/2/3倍成本已实算并独审。391日2025-10-19T00:01..2026-11-14T00:01是反复研究的开发历史，不能称未触碰最终测试集：33日闭合背景、13×30日+1尾日、近期40日8×5、扩展21日5/5/5/6。无拟合或标签，只用当时可得闭合价格/ADV/波动和成熟实际资金费，下一分钟OPEN执行；折间现金/数量连续、终止退出计成本，整体回撤由完整连续OOS净值计算。逐折/变体净收益、回撤、Sharpe、Calmar、成交、成本占比及持有/现金比较保存report/exports。多重选择、DSR/PBO、独立未来显著性与稳定实盘盈利未证。

新配置通过8、淘汰8，组合通过8。预定H.022/L4三倍成本净收益14.04683583%，整体回撤3.02786198%。全局三档成本四指标升级0个。8个新组合形成6条完整三成本路径；预定对照旧NAV别名2、新有效路径10；追加完整前轮及既有对照范围旧匹配2、新路径10，不是全历史全局查重或独立alpha数量。8组中含1个新H.02/L3自对照、7个参数配对，三档四指标局部改善2个；自对照不算改善，这些均是复用历史描述，不替代资格门槛。十二格3倍净正/Sharpe正分别12/12、12/12；边界/cliff全部保留，不以局部近期比例代替整体资格，不依收益换代表/扩网格。

成本为单边手续费5bp假设、半价差1bp、滑点2bp、lot/tick/minnotional及滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。实际永续资金费支出按1/2/3倍压力、收入不放大；独立抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位与小时内路径，不称真实成交或完整清算证明。

原candidate窗口['2026-12-11T10:30:00Z', '2026-12-11T12:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 3.6847883482347576, '2': 3.5936940775747495, '3': 3.502544740789726}。

原l4h02窗口['2026-12-11T12:10:00Z', '2026-12-11T14:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 3.516086940231844, '2': 3.422611712708723, '3': 3.329069898085568}。

原fewm窗口['2026-12-11T12:10:00Z', '2026-12-11T14:10:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': 2.035991444863061, '2': 1.9932172272141724, '3': 1.95043952497862}。

原SMA窗口['2026-12-11T10:30:00Z', '2026-12-11T12:30:00Z']：日事件0，资金费记录0，新增模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮四原账户仅续闭合分钟mark，无新日决策、资金费或模拟成交，本金、现金、数量、desired、历史成交与成本连续，不重开首笔、不强平、不复制其他账户金额或采用研究规则。三永续Dec11_08实际资金费均各一次，原NS1796976000001000000保留1ms，首次文档UTC2026-12-12T06:17:32.150291Z及BTC/ETH最早GET06:17:26.115151Z/06:17:32.148130Z、原响应SHA保持，所有更早资金费/日决策亦不重复。

55份最早实际来源、真实SPOT93 exact92与full91/full90/full89/full88/full87/full86/full85/full84均核对；当前ANYreserve前已绑定各自完整新分钟、state/report、原normalizer/资金费核，不用永续日线拼造SMA背景。原Float SMA65/1%/raw75_25/10bp与2027-03-31终止计划不改。三永续各1完整30日折、9项独审、3类故障拒绝，SMA70完整日，均未成熟180天/六折。此为延迟shadow重建，与十策略真实报价模拟分开，无真实订单。

下一SMA/C ['2026-12-11T12:30:00Z', '2026-12-11T14:30:00Z']、LF ['2026-12-11T14:10:00Z', '2026-12-11T16:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，实际待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，最早来源保留56份、新来源1份。下一LF覆盖16时段，仅按实际GET记录结算NS/rate/mark与最早GET/文档UTC，不按时钟推断，不提前写当前/下一现金或生成交易。任何下一策略/账户reserve前必须刷新绑定各自新分钟、当前state/report、原核与全部最早源，核对重叠、闭合、数量和去重；资金费金额仅用各自真实结算前signed_units，不能复制其他账户。空new_first_sources不能覆盖旧最早源。

24个新ETH成本场景中包含3个新H.02/L3自对照场景；记录base_desire路径变化21个、成熟费率路径变化0个、波动路径变化0个、资金费标记路径变化18个、完整净值路径变化18个。仅用各自已登记真实状态与对应实际H.02节点比较，不构造未登记反事实收益。

28个完成ID、56条登记事件归档；实际公开GET失败0次、非零原生阶段[]按原响应/源码/退出码保存。完整正负折、成本变体、账本、冻结规则、登记、必要代码、实际命令及数据哈希保留，日NAV无损gzip、敏感性图实际查看。不同参数即便净值相同也保留真实已测并报告别名，不把配置数当独立alpha。

额外只读源码引用检索时rg不可用，实际退出127，已用stdlib Python完整文本扫描替代（原退出码、命令及实际成功回执见auxiliary_search_fallback.json），未重跑模型或账户。

只读监控仅汇总已有账户/报告，不回测、不产生成交、不改冻结规则/本金/持仓，不重部署或新建定时任务。[Binance官方SDK源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)和[官方REST说明](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)的访问UTC、版本SHA及原响应见primary_source_access和official_browser_source，下载代码未执行。复用历史不能证明稳定实盘盈利。
