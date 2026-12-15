# 下轮实现与状态交接

BTC V8/10/12日×确认门槛Q.0025/.0075/.01（J5固定），cap.0275/ROC29/H.03/E.005/J5固定、Q变量、ETH M2/年龄48h固定。W=V、K=Q（小数），J固定5日；局部代表V10Q.0025J5预定，旧资格基准V10Q.0025J5保持。11新配置/33真实场景，历史通过9、拒绝2，失败判据{'ten_of_thirteen_positive_complete30d_1x_folds': 2}；全部负折/拒绝保留。旧路径匹配5、新增有效路径6，悬崖/全成本改善见曲面解释，不等于独立alpha或未来盈利。

初始16项已有真实结果；仍完整读主簿/sidecar/结论。精确已有结果或执行中配置不能重跑，无结果blocked/abandoned可恢复；新参数/权重/币种/周期允许，不按family排除。每实际变体先reserve后计算再finish，本轮23ID/46原始事件在首reserve前计划。raw whole-bank[1,1]不归一化，本金3750/15000、目标875/3500、总18750/4375(23.3333%)，新参数真实重算，旧ETH银行美元NAV复用，不缩放旧数量/NAV、不转账/再平衡/交叉保证金/净额。391日是复用开发历史，不是未触碰最终测试集。

本轮原四账户fund{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}、day{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}、模拟成交{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，每窗只续接一次，原现金/数量/desired/费用、SMA65/对称1%/raw75:25/10bp与2027-03-31终止计划保持。真SPOT96复用并核对95及94..84，自己的闭合分钟/state/report/原Float估值核在ANYreserve前绑定，不造97、不重开现金、不重复首买或重跑已完成Dec14_00 funding/day。

下一SMA/C['2026-12-14T10:30:00Z', '2026-12-14T12:30:00Z']，下一LF['2026-12-14T12:10:00Z', '2026-12-14T14:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，完整实际GET待记fund{'SMA': 0, 'candidate': 0, 'l4h02': 0, 'fewm': 0}。最早源64保留为64，新源0。按各自覆盖窗、真实资金费NS/rate/mark和旧数量结算，不推断固定8h、不提前记账、不套用别的账户现金流。原文档UTC/首次成功GET UTC/原响应SHA分开，空新源不覆盖旧源。下轮先读next_research_state与first_GET证据，再绑定新的闭合分钟/原核/state/report，不能重跑本轮窗口。

42根源码绑定后不改，9数值核逐字节复用；135合成域/3负例只是工程。历史行政失败按原证据保留。本轮只读检查语法错误见auxiliary_precalculation_failures.json，临时尾折计数更正见readonly_fold_count_correction.json；数值报告与登记未改。下轮使用当前实际audit_forward.py的96/95/94守卫及next_SMA_mark_only_templates；只读collector指本轮实际collect.py，不引用不存在的旧collect_calendar_recovery归档，不把旧失败改成成功。

main唯一分支，共用branch.lock；snapshot/check只汇总已有10账户/报告，不新回测/模拟成交，不改冻结规则/本金/持仓，旧延迟shadow不冒充真实报价。监控与全部真实证据同轮非forcepush，不重部署/重复建任务。保留完整账本/规则/登记和核验必要证据，核验后仅删精确可重建副本，保留同伴修改。

本轮最终只读报告检查因遗漏full87标签失败1次。真实96/95/full94..84前缀核验原已通过，补齐真实说明后仅恢复原冻结只读检查，原失败回执/日志与exit0恢复分别保留，见readonly_wording_recovery.json；首份金融/SMA报告、42根源码和全部账本未改，不能重跑已完成模型或账户窗口。下轮报告生成器须保留实际前缀标签。
