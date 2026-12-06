# BTC主趋势期限邻域研究执行清单

**Goal:** 检验旧30日期限上边界，在391天重复开发历史上比较29/30/31日ROC与ETH4/5/6日组合，保留所有结果与失败。

**Architecture:** 复用现有真实数据、8个原字节核算内核及仅扩展31日允许列表的engine_extended、独立策略审计；新BTC组件先reserve再实际计算，旧BTC30/ETH/持有/强中心只读复用，组合对齐实际完整银行净值。

**Tech Stack:** 仓库现有Python研究解释器、numpy/parquet、标准gzip、registry.py、Git main。

**Spec:** plan.json/spec.json以及specs/中每个完整配置，须在reserve前生成并绑定；本文件不包含回测结果。

## Global Constraints

固定工作目录 /home/desktop/Documents/Codex/EquiTide；只允许main；本轮实际原锁PID1491014；无子代理或真实订单。保留他人文件和所有负收益；每项新配置独立reserve/finish；不重跑已有结果或已完成账户窗口。原始银行乘数[1,1]，本金3750+15000=18750USDT，BTC/ETH入场目标875/3500，总目标敞口23.3333%，不归一化。主ROC入场H.0275/退出.005、近期5日确认H.0025与其余完整参数固定，仅变BTC主ROC期限29/30/31与ETH ROC4/5/6。

## Review Focus

31日ROC需要32个已收盘日输入，当前33日真实上下文必须先核验；新原生组件只能变lookback_days。旧30日整行及原29/5强中心不重分类，旧确认窗口及宽期限失败保留。逐折继承现金数量，无测试集拟合或择优权重，所有391天为复用开发历史。当前四账户无日决策/资金费，下一窗口的日边界和资金费按各自精确时间及完整真实GET推导，禁止沿用过期零计数。监控只读，不改十策略账户。

## Task 1: 完整历史与配置定义

- [ ] 读取完整登记、全部既往中文结论与必要源；优先缺失初始16项，实际已全部有结果。
- [ ] inventory按完整参数和组合图查重；当前确认2个新BTC、6个新父组合。
- [ ] prepare与capture_inputs保存真实资金费/分钟响应、完整原87日SMA背景与精确账户窗口；失败原样留档。

## Task 2: 冻结及先登记

- [ ] freeze生成完整spec/plan及全部失败门槛；signal_units核对新期限、两轴邻域、时序和不可变内核。
- [ ] 保存trend_horizon_admission.json并bind全部源/数据/账户；成功执行8项reserve后才evaluate。

## Task 3: 实际计算与核验

- [ ] evaluate只运行2个新BTC组件×3成本，6父组合×3成本；旧12项只读。
- [ ] audit独立重算已保存决策/成交/资金费/保证金及指标；exports输出逐折、逐变体与整体回撤和二维图，视觉核验；全部finish。

## Task 4: 原冻结账户续接

- [ ] L4、FEWM、C及SMA当前两小时窗口各首次续接一次并完成独立只读审计，保留完整现金数量与旧NAV前缀。

## Task 5: 结论与下轮交接

- [ ] review/archive/registry/collect/nextfund/retain/transport/checks/final_review完成并保存原生退出码。读取实际下一窗口资金费及日边界，保留首次来源与完整账本。
- [ ] 保存中文结论、原始收益和局限，无损压缩日NAV，清理可重建副本。

## Task 6: 监控与发布

- [ ] 原同一锁内实际运行系统python3监控两个命令，核对全部旧展示行和十账户不变；失败恢复上次有效快照并保存失败。
- [ ] 封存manifest，正常Git main fast-forward提交推送，核对远端SHA/tree和六共享文件，原生释放锁后复核完整性；只删除与已提交源字节完全相同的本轮私有助手。

本清单为预先设计；实际完成状态由command_receipts、各verification及最终report/result.md记录。用户已授权本轮自主选择和执行，不另设等待批准步骤。
