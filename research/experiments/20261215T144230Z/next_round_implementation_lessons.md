# 下轮实现与状态交接

BTC V8/10/12日×主ROC记忆L28/29/30日（J5/Q.0025固定），cap.0275/主ROC L变量/H.03/E.005/J5/Q.0025固定、ETH M2/年龄48h固定。W=V、K=L（日），J5/Q.0025固定；局部代表V10L29Q.0025J5预定，旧资格基准V10L29Q.0025J5保持。8新配置/24真实场景，历史通过4、拒绝4，失败判据{'recent40_six_of_eight_positive5d_all_costs': 2, 'local_recent6of8_allcost_gte60pct': 2, 'ten_of_thirteen_positive_complete30d_1x_folds': 3}；全部负折/拒绝保留。旧路径匹配0、新增有效路径8，悬崖/全成本改善见曲面解释，不等于独立alpha或未来盈利。

初始16项已有真实结果；仍完整读主簿/sidecar/结论。精确已有结果或执行中配置不能重跑，无结果blocked/abandoned可恢复；新参数/权重/币种/周期允许，不按family排除。每实际变体先reserve后计算再finish，本轮20ID/40原始事件在首reserve前计划。raw whole-bank[1,1]不归一化，本金3750/15000、目标875/3500、总18750/4375(23.3333%)，新参数真实重算，旧ETH银行美元NAV复用，不缩放旧数量/NAV、不转账/再平衡/交叉保证金/净额。391日是复用开发历史，不是未触碰最终测试集。

本轮原四账户fund{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}、day{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}、模拟成交{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，每窗只续接一次，原现金/数量/desired/费用、SMA65/对称1%/raw75:25/10bp与2027-03-31终止计划保持。真SPOT96复用并核对95及94..84，自己的闭合分钟/state/report/原Float估值核在ANYreserve前绑定，不造97、不重开现金、不重复首买或重跑已完成Dec14_00 funding/day。

下一SMA/C['2026-12-14T12:30:00Z', '2026-12-14T14:30:00Z']，下一LF['2026-12-14T14:10:00Z', '2026-12-14T16:10:00Z']；原日事件{'candidate': [], 'l4h02': [], 'fewm': [], 'SMA': []}，完整实际GET待记fund{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}。最早源64保留为65，新源1。按各自覆盖窗、真实资金费NS/rate/mark和旧数量结算，不推断固定8h、不提前记账、不套用别的账户现金流。原文档UTC/首次成功GET UTC/原响应SHA分开，空新源不覆盖旧源。下轮先读next_research_state与first_GET证据，再绑定新的闭合分钟/原核/state/report，不能重跑本轮窗口。

42根源码绑定后不改，9数值核逐字节复用；216合成域/3负例只是工程。上轮只读文字检查失败及恢复保留为历史，本轮准备期真实情况见auxiliary_precalculation_failures.json；完整30日折用duration_days字段，尾折不算完整折。下轮使用当前实际audit_forward.py的96/95/94守卫及next_SMA_mark_only_templates；只读collector指本轮实际collect.py，不引用不存在的旧collect_calendar_recovery归档，不把旧失败改成成功。

main唯一分支，共用branch.lock；snapshot/check只汇总已有10账户/报告，不新回测/模拟成交，不改冻结规则/本金/持仓，旧延迟shadow不冒充真实报价。监控与全部真实证据同轮非forcepush，不重部署/重复建任务。保留完整账本/规则/登记和核验必要证据，核验后仅删精确可重建副本，保留同伴修改。

主ROC记忆L同时影响方向信号与原持有退出判据r_L；退出缓冲E=.005和判据形式固定，实际退出时点可随L改变。V/J/Q筛选仍仅作用于新入场或反向入场。 原始spec、42根执行源码、数值结果与状态均未修改，参见primary_ROC_rule_semantics.json。
