# ETH 成熟资金费样本数与 fastROC 验证

本轮预定M[2,3,4] × fastROC L[4,5,6]九格，代表M2/L4在看本轮收益前固定。上一轮预算比例变化出现真实过滤及净值差异，本轮固定R.0075、VW8，只改变成熟费率的样本数量，比较近期carry与M4平滑的行为及成本差异；不预设改善，不按本轮结果换代表、扩网格或改门槛。完整读取54122条事件/26906个ID、744份完整既往结论；初始16配置缺实际结果0。旧真实完整配置只读，12个新配置逐项reserve/finish。

仅取source available<=signal且实际结算年龄1..36小时内的最新M个真实费率；奇数取中项，偶数取两中项均值，缺记录阻止新/反向入场，同向保留。固定预算min(.0002,.0075*过去8个完整日收益的样本logvol*最新合格实际资金费间隔小时/24)，不推断8h，不用未来费率。固定EWM16 beta15/17 lag5/rawstrength.0075、H.02/exit.00875（0.875%）、entrysamplelogvol6cap.05625。ROC仅取i-1和i-1-L，ROC>H空、ROC<-H多，入场优先；否则原多仅ROC<exit保留、原空仅ROC>-exit保留，等号退出。趋势、波动、成熟资金费只筛新或反向入场，同向保留。BTC29H.03/exit.005/confirm5H.0025/entryVW10cap.0275固定复用，九个钱算模块与全部执行AST不变；真实成熟费率的18个M2/3/4原函数例已在reserve前独立核对，无收益模拟。

独立银行3750/15000，总18750USDT，初始20:80；目标875/3500，总4375占初始23.3333%。raw wholebank权重[1,1]原值保留，不归一化、不缩放旧数量/NAV、不转账/再平衡/跨保证金、不采用到原冻结账户。全局旧中心lag3/exit.0075/VW9/R.0075/M4/L5；同ROC匹配对照为固定lag5/exit.00875/VW8/R.0075的M4，只有后者可用于孤立M的描述比较。

- native_ETH_JointFundingM2_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N3500_391d：rejected；1/2/3倍收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM2_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N3500_391d：rejected；1/2/3倍收益=[15.805179778985812, 14.796404746653536, 13.787937675254568]%；整体DD3=4.66394501%；完整正月折11/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM2_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N3500_391d：rejected；1/2/3倍收益=[7.670535770130371, 6.8568730963290525, 6.043752763327737]%；整体DD3=7.27684018%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM3_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N3500_391d：rejected；1/2/3倍收益=[16.038905869562157, 14.822321955725926, 13.606044571456376]%；整体DD3=3.72786334%；完整正月折10/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM3_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N3500_391d：rejected；1/2/3倍收益=[15.223212440353695, 14.352861786002569, 13.483161917351438]%；整体DD3=4.13452954%；完整正月折8/13；近期正5日折{'1': 2, '2': 2, '3': 2}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- native_ETH_JointFundingM3_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N3500_391d：rejected；1/2/3倍收益=[6.896825100056092, 6.132601629913825, 5.369016629604917]%；整体DD3=7.27684018%；完整正月折9/13；近期正5日折{'1': 1, '2': 1, '3': 1}；失败['ten_of_thirteen_positive_complete30d_1x_folds', 'recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']。
- parent_BTC29_H003_ETH_JointFundingM2_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM2_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.671910662521027, 14.652983129269392, 13.63432691596438]%；整体DD3=4.42311973%；完整正月折12/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM2_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍收益=[9.164195455436651, 8.30135780900978, 7.438978986422895]%；整体DD3=5.04076744%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。
- parent_BTC29_H003_ETH_JointFundingM3_FastROC4_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.8588915349821, 14.6737168965273, 13.48881243292579]%；整体DD3=3.26037616%；完整正月折11/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM3_FastROC5_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N875_3500_raw1_1_391d：passed；1/2/3倍收益=[15.206336791615339, 14.298148760748596, 13.39050630964187]%；整体DD3=3.99093983%；完整正月折10/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败[]。
- parent_BTC29_H003_ETH_JointFundingM3_FastROC6_H002_Exit00875_Lag5_EWM16_Strength0075_Cap005625_R0075_VW8_A36_N875_3500_raw1_1_391d：rejected；1/2/3倍收益=[8.545226919377246, 7.721940635877611, 6.8991900794446614]%；整体DD3=5.04076744%；完整正月折9/13；近期正5日折{'1': 6, '2': 6, '3': 6}；失败['ten_of_thirteen_positive_complete30d_1x_folds']。

按时间walk-forward、两参数完整敏感性及1/2/3倍成本已实际执行并独审。391日2025-10-19T00:01..2026-11-14T00:01是反复使用开发历史：33日闭合背景、13×30日+1尾日，近期40日8×5、扩展21日5/5/5/6。无拟合或标签，信号只用当时已闭合价格/ADV/波动和成熟实际资金费，下一分钟OPEN成交；折间现金/数量连续，终止退出计成本，整体回撤来自完整连续OOS净值。逐折/逐变体收益、回撤、Sharpe、Calmar、成交、成本占比及匹配持有/现金基准保存report/exports。已有历史不称未触碰最终测试集；多重选择、DSR/PBO、独立未来显著性与稳定实盘盈利未证。

新配置通过4、淘汰8，其中组合通过4。预定代表3倍成本收益13.48881243%，整体回撤3.26037616%。全局三档成本四指标升级0个。6个新组合形成5条完整三成本路径；预定对照范围旧NAV别名4、新有效路径8；追加完整前轮与已有对照范围旧匹配4、新路径8，不是全历史全局查重或独立alpha数量。同ROC的6个M4匹配组有0个三档四指标局部改善，只是同一开发历史的描述，不能替代资格门槛。九格3倍净正/Sharpe正点数分别9/9、9/9；全部边界/cliff保留，不把局部邻域比例当整体通过率。

成本为单边手续费5bp假设、半价差1bp、滑点2bp、lot/tick/minnotional和滞后20日quoteADV/波动相关平方根冲击，参与率<=.001。真实永续资金费支出按1/2/3倍压力、收入不放大；独立抵押与小时不利mark保证金代理，永续空头无需现货借币。缺历史L2/TCA、完整保证金档位及小时内路径，不称真实成交或完整清算证明。

原candidate窗口['2026-12-11T04:30:00Z', '2026-12-11T06:30:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': 3.799149385236822, '2': 3.7080551145768137, '3': 3.61690577779179}。

原l4h02窗口['2026-12-11T06:10:00Z', '2026-12-11T08:10:00Z']：原日事件0，资金费记录6，新模拟成交0，累计收益{'1': 3.5267087902318695, '2': 3.4332335627087263, '3': 3.3396917480855715}。

原fewm窗口['2026-12-11T06:10:00Z', '2026-12-11T08:10:00Z']：原日事件0，资金费记录6，新模拟成交0，累计收益{'1': 2.0346234448630485, '2': 1.991849227214182, '3': 1.9490715249786073}。

原SMA窗口['2026-12-11T04:30:00Z', '2026-12-11T06:30:00Z']：原日事件0，资金费记录0，新模拟成交0，累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}。

本轮SMA/C仅续闭合分钟mark，LF各6行实际Dec11_08资金费，无日决策或模拟成交。LF金额逐币种/成本按各自结算前signed_units和原rate/mark核对，收入不放大、支出按cost；现金只改变各自真实应记金额。C未覆盖该结算，当前不早记。actual NS1796976000001000000保留原1ms，首次文档UTC2026-12-12T06:17:32.150291Z与BTC/ETH最早GET分别06:17:26.115151Z/06:17:32.148130Z及原响应SHA分别保留；55份最早来源均完整核对。原Dec11_00及所有更早资金费/日决策仍各一次；本金、数量、desired、历史成交及执行成本连续，不重开首笔、不强平、不复制其他账户金额、不采用研究参数。

真实SPOT93 exact92背景复用，full91/exact90/full89/full88/full87/full86/full85/full84逐项核对；所有当前reserve前已绑各自完整新分钟、state/report、原normalizer/资金费核和最早实际源，不用永续日线拼造SMA背景。原Float SMA65/1%/raw75_25/10bp及2027-03-31终止计划不改。三永续仍各1完整30日折、9项独审、3类故障拒绝，SMA仅70完整日，均未成熟180天/六折。这是延迟shadow重建，不是十策略真实报价模拟，无真实订单。

下一SMA/C ['2026-12-11T06:30:00Z', '2026-12-11T08:30:00Z']、LF ['2026-12-11T08:10:00Z', '2026-12-11T10:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}、实际待记资金费{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}，最早真实来源保留55份、新来源0份。只按实际GET保留NS/rate/mark和最早GET/文档UTC，不按时钟推断结算，不提前写下一窗口现金或生成交易。任何下一策略/账户reserve前均需刷新、绑定各自完整新分钟、当前state/report、原normalizer/资金费核与所有最早源，并核对重叠、闭合、数量和去重。空new_first_sources不覆盖已有最早来源；真实full93可作背景，不拼造新日、不重置本金。

18个新ETH成本场景中，记录的成熟费率路径变化18个、波动路径变化0个、资金费过滤标记路径变化12个、完整净值路径变化12个；全用各自已登记的真实状态与M4同ROC节点比较，不作未登记反事实收益模拟。下轮依据真实行为差异和旧路径别名预定新参数或组合，仍需完整查重/预登记，不推广成策略族结论。

24个完成ID、48条登记事件归档。实际公开GET失败0次，非零原生阶段['capture_inputs']保留源码/日志/原响应/退出码。初次输入检查误拒原核合法code3资金费估值与code4记费配对；在reserve前保留失败原源码和真实红例，仅修正这一guard，复用已捕获packet的恢复绑定通过，九个钱算核不变；此失败未运行回测或账户。全部正负折、完整账本、冻结规则、登记、必要代码、实际复现命令与数据哈希保留，日NAV无损gzip，图实际查看。不同参数即使净值相同也保留为真实已测并报告别名，不把配置数当独立alpha。

只读监控只汇总已有报告/账户，不回测、不产生成交、不改冻结规则/本金/持仓，不重部署或新增定时任务。[Binance官方SDK资金费源码](https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py)及[官方REST字段说明](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data)的访问UTC、版本SHA和原响应见primary_source_access与official_browser_source，下载代码未执行。复用历史不能证明稳定实盘盈利。
