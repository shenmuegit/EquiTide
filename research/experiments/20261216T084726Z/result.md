# BTC/ETH 研究 20261216T084726Z

本轮8个新配置（2新组件、6新组合）/24成本场景均独立先reserve、实际计算一次、独立审计并finish。历史通过6、淘汰2；86个旧真实结果只读。已读取完整登记、792份既往结论，初始16条仍无缺真实结果。

## 固定参数、数据与权重

结果前固定BTC入场sample-logvol窗口V[5, 10, 15]天 × ETH有限归一化EWMA记忆S[13, 16, 19]天。BTC ROC29/H.03/退出.01/J5Q.0025/cap.0275固定；ETH精确beta=(S-1)/(S+1)、S天归一化加权完成收盘均值、lag5斜率/.0075、ROC4/H.022/退出.0075/V6cap.05625、资金费M2/maxage48h/maturity1h/R.0075/B8/budgetcap.0002固定。preset V10/S16不按结果更换，完整公式和失败判据见plan.json与各spec。

原始whole-bank[1,1]不归一化：BTC3750+ETH15000=18750 USDT，初始资金20:80，固定目标875+3500=4375（初始总本金23.3333%）。缺参数的银行实际重算数量/成交/冲击/资金费，精确旧银行复用美元完整净值；按共同事件轴相加，无NAV/数量缩放、转账、再平衡、净额或交叉保证金。历史entry_side_policy描述字符串保留，实际entry_direction_mode=both_sides由原引擎及独立审计核对，不作为新配置差异。

## Walk-forward

8份真实缓存及原33天背景，OOS2025-10-19T00:01Z至2026-11-14T00:01Z（右界不含），连续391天；13个完整30日折+1日尾折、近期40日8×5日、延伸21日5/5/5/6日。现金/数量跨折连续，整体DD来自完整采样净值。无拟合标签，purge/标签embargo不适用；原warmup30/embargo3为开头33天背景，不是逐折拟合后偷看测试。历史反复研究，仅开发验证，不是未触碰最终测试；多重选择偏差、DSR/PBO和独立未来显著性未证。

## 敏感性

组合同时变BTC V与ETH S；各单币在联合邻域仅自身一条轴变动，其余规则固定，仅作局部诊断，不宣称全局稳健。逐变体收益/DD/Sharpe/Calmar及负收益折完整留存。相邻两倍标准差诊断边1条；完整旧目录{'native': 404, 'parent': 670, 'native_BTC': 158, 'native_ETH': 246}，当前完整三档NAV旧别名0、新路径8，不代表独立alpha数量。108合成工程用例及2负例不算真实回测。

## 1/2/3倍成本

手续费5bp估计、半价差1bp、滑点2bp，加严格过去20个完成日ADV和样本log波动相关平方根冲击、参与率≤.001；实际tick/lot/minnotional与终止退出成本保留。真实历史资金费支出按倍数、收入不放大；线性永续用现金抵押不借现货，独立银行/小时不利mark保证金代理保留。缺历史L2/TCA、完整档位/小时内路径与资金费历史首次可得证明，1h可得滞后是模型假设。三档交易数、成本占比与匹配持有/现金比较见report.json和exports。

| BTC V | ETH S | 3倍成本收益% | 完整OOS回撤% | 历史判定 |
|---:|---:|---:|---:|---|
| 5 | 13 | 11.940578 | 3.070768 | passed |
| 5 | 19 | 12.707619 | 3.055086 | passed |
| 10 | 13 | 13.624934 | 3.040473 | passed |
| 10 | 19 | 14.391974 | 3.025099 | passed |
| 15 | 13 | 13.306316 | 3.049278 | passed |
| 15 | 19 | 14.073357 | 3.033815 | passed |

组件实际失败判据：{'native_ETH_EWMAS13_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs'], 'native_ETH_EWMAS19_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']}。组合通过不重分类被拒源。预设及单轴匹配四指标全成本改善计数{'preset_V10_S16': 0, 'same_V_ETH_S16': 0, 'same_S_BTC_V10': 0, 'preset_ETH_S16': 0}，不按结果改网格、改代表或把同一OOS称独立验证。

## 原冻结账户与真实阻碍

原fapi资金费端点本轮真实HTTP451；同URL的已保存失败响应只复用校验，没有重试绕过地域、代理或其他永续域名。本轮准备原生保存HTTP451，独立SPOT输入成功；未把上轮的字段兼容错误冒充本轮失败。不能把上一轮已恢复的旧9项经济窗口再次重算，也不能把本轮未知资金费填零。

当前C/L4/FEWM的9个组件/组合新观察窗口全部先reserve再finish blocked，result_available=false；三账户原现金、数量、desired、成本、完整账本、冻结规则及最新指针逐字节保持，当前无新mark/决策/成交/资金费记账。原66份首见来源只读旧真实证据，不声称本轮fresh同字段核验；真实缓存历史研究不依赖缺少的当前窗口数据。

SMA独立官方SPOT服务取得自身120个新闭合分钟，真实97天背景与旧97及96..84前缀一致，不新取98；原Float SMA65/±1%/raw75:25/10bp按实际现金、units、desired、trades、cost和完整NAV前缀续至2026-12-15T06:30:00Z，0新决策/参考点/成交。1/2/3倍累计收益{'1': -6.982980184034638, '2': -7.226287404036402, '3': -7.468957811529354}%，负收益原样保存，3项实际部分观察rejected仅因不足180天/六折，不取消2027-03-31原计划、不强制截止平仓。延迟shadow不是十策略真实报价模拟，无真实订单。

## 留档、复现与下轮

所有实际变体与阻碍各自finish，旧状态和负收益保留。命令/退出码/stdout摘要见command_receipts，数据版本见data_hashes.json，精确42源码/9数值核版本见code_binding_before_evaluation.json。隔离副本还原同SHA数据与归档清单后，完整spec各先reserve再run.py evaluate一次，audit.py、exports.py独立核验再finish；生产已有结果与已完成窗口禁止重算。大可重建context和重复daily_NAV.csv核验后无损gzip留存，完整账本、冻结规则、登记和实际报告保留。

下轮先读next_research_state.json：SMA从当前新state续接，三个永续仍从本轮未推进的原latest指针恢复，必须补齐真实原输入再计算；pending funding为未知而不是零。旧BTC E.0075工程无结果仍归20261215T204100Z，保留机会；更早9项已恢复窗口仅历史链接，不是本轮待重跑窗口。

一手来源：[资金费历史](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Get-Funding-Rate-History)、[独立SPOT只读数据](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/general-api-information)，原数据/HTTP及数值代码SHA为复现版本，5bp为冻结模型估计。监控仅汇总已有真实证据，检查后同main推送，不新建回测、成交、部署或定时任务。正收益开发回测不代表稳定实盘盈利。

保存指标的收益/风险对照：本批3倍成本最高收益点V10/S19相对预设V10/S16，收益差0.38172727个百分点、完整回撤差0.00253976个百分点。收益提高不自动等于四指标同时改善，更不能称独立未来确认；预设与原冻结账户不改变。
