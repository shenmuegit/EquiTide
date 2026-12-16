# 下轮实现与状态交接

BTC V7/10/13日×持有退出缓冲E.005/.01/.015（L29/J5/Q.0025固定），cap.0275/ROC29/H.03/J5/Q.0025固定、退出E变量、ETH M2/年龄48h固定。W=V、K=E（小数），L29/J5/Q.0025固定；局部代表V10E.005L29Q.0025J5预定，旧资格基准V10E.005L29Q.0025J5保持。10新配置/30真实场景，历史通过10、拒绝0，失败判据{}；全部负折/拒绝保留。旧路径匹配6、新增有效路径4，悬崖/全成本改善见曲面解释，不等于独立alpha或未来盈利。

初始16项已有真实结果；仍完整读主簿/sidecar/结论。精确已有结果或执行中配置不能重跑，无结果blocked/abandoned可恢复；新参数/权重/币种/周期允许，不按family排除。每实际变体先reserve后计算再finish，本轮22ID/44原始事件在首reserve前计划。raw whole-bank[1,1]不归一化，本金3750/15000、目标875/3500、总18750/4375(23.3333%)，新参数真实重算，旧ETH银行美元NAV复用，不缩放旧数量/NAV、不转账/再平衡/交叉保证金/净额。391日是复用开发历史，不是未触碰最终测试集。

本轮原四账户fund{'candidate': 0, 'l4h02': 6, 'fewm': 6, 'SMA': 0}、day{'candidate': 0, 'l4h02': 1, 'fewm': 1, 'SMA': 0}、模拟成交{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，每窗只续接一次，原现金/数量/desired/费用、SMA65/对称1%/raw75:25/10bp与2027-03-31终止计划保持。真SPOT96复用并核对95及94..84，自己的闭合分钟/state/report/原Float估值核在ANYreserve前绑定，本轮当前不造97；下一SMA/C午夜必须先真实获取97、不重开现金、不重复首买或重跑已完成Dec14_00 funding/day。

下一SMA/C['2026-12-14T22:30:00Z', '2026-12-15T00:30:00Z']，下一LF['2026-12-15T00:10:00Z', '2026-12-15T02:10:00Z']；原日事件{'candidate': ['2026-12-15T00:01:00Z'], 'l4h02': [], 'fewm': [], 'SMA': ['2026-12-15T00:01:00Z']}，完整实际GET待记fund{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}。最早源66保留为66，新源0。按各自覆盖窗、真实资金费NS/rate/mark和旧数量结算，不推断固定8h、不提前记账、不套用别的账户现金流。原文档UTC/首次成功GET UTC/原响应SHA分开，空新源不覆盖旧源。下轮先读next_research_state与first_GET证据，再绑定新的闭合分钟/原核/state/report，不能重跑本轮窗口。

42根源码绑定后不改，9数值核逐字节复用；243合成域/3负例只是工程。既往监控失败及恢复保持原证据，上轮实际监控和收尾均通过；本轮准备期情况见auxiliary_precalculation_failures.json；完整30日折用duration_days字段，尾折不算完整折。下轮使用当前实际audit_forward.py的96/95/94守卫及next_SMA_mark_only_templates；只读collector指本轮实际collect.py，不引用不存在的旧collect_calendar_recovery归档，不把旧失败改成成功。

main唯一分支，共用branch.lock；snapshot/check只汇总已有10账户/报告，不新回测/模拟成交，不改冻结规则/本金/持仓，旧延迟shadow不冒充真实报价。监控与全部真实证据同轮非forcepush，不重部署/重复建任务。保留完整账本/规则/登记和核验必要证据，核验后仅删精确可重建副本，保留同伴修改。

更早20261215T204100Z的六项E0.75%工程blocked及其前置行政失败是历史；保留原结果、spec和回执，不执行上轮replan/register_blocked流程。原九数值核支持本轮V7/10/13和E.005/.01/.015。继续使用既有研究解释器与common.sha验证Git-backed原blob，不补造文件。

本轮登记总数=len(实际新金融配置)+12本轮原账户观察，没有继承上轮六项blocked。下轮按自身新增配置、观察及无结果受阻数量推导；见next_round_administrative_count_contract.json。本轮LF已按自己的Dec15_00:01日线和真实00资金费处理一次；下一轮SMA/C将跨各自午夜，必须在ANY下一reserve前获取真正SPOT97/exact96、新日线/分钟/funding与原Float/原C日线核，不能套用当前marks-only模板。

本轮五类预声明对照包括matched_V10E01；超过原V10/E.005资格基准不代表升级旧研究候选。实际原基准与当前网格ETH完全相同为H.022/M2/age48h，本轮绑定前已修正current_conclusion旧H2 caption，以实际ETH H.022完整参数和指纹为准，沿用精确指纹和完整参数核对，不改历史收益。见research_candidate_decision_verification.json。
