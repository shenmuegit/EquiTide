# BTC28日下边界与原LF跨日续接执行清单

**Goal:** 补测主趋势28日，完整展示BTC28/29/30/31×ETH4/5/6，保留31日既有失败行；实际验证新配置并续接原冻结账户的Dec6跨日。

**Architecture:** 复用9个原字节核算内核、原独立策略审计及已有20项实际结果；只算1个新BTC组件×3成本及3新父组合×3成本。完整12格网格先固定，不因结果缩小或扩展。

**Tech Stack:** 现有Python/numpy/parquet/gzip/registry.py；main直接提交。

**Spec:** spec.json/plan.json及specs/完整配置，先绑定并成功reserve，后计算。

## Global Constraints

固定cwd /home/desktop/Documents/Codex/EquiTide，仅main；实际原锁PID1511755，不委派或下真实订单。旧配置只读、不重分类。原银行乘数[1,1]，资本3750/15000=18750，资金20:80；目标875/3500，总4375/18750=23.3333%，不归一化。BTC入场H.0275/退出.005，确认5日H.0025、VW10cap.0275固定；ETH4/5/6及其他完整参数保持原样。391天复用开发历史、13×30日加1日尾段，近期40日/扩展21日，全部折继承现金数量，不称最终留出。

## Review Focus

本轮四账户资金费SMA0/C0/L4_6/FEWM6，LF各一次Dec6_00:01原日决策，不能复制上轮全零假设。真实39份首次来源、精确UTC/rate/mark及各自旧signed q要先核验；先资金费再日决策，资金费收入不放大、支出按成本倍数压力。SMA本轮仍仅full87 mark-only，下一轮SMA/C将跨Dec6日边界，必须对SMA先新抓真实full88并核原87完整前缀，不能提前处理下一窗口。旧31日近期5/8失败、宽期限/阈值/确认失败不能被当前窄邻域擦除。

## Tasks

- [ ] 完整读取远端main、全部登记和既往结论；初始16均已有实际结果，保留其他任务状态。
- [ ] inventory完整参数/图查重；prepare/capture_inputs真实公共GET绑定当前LF跨日、39首次来源和SMA旧87日数据；失败回执原样留档。
- [ ] freeze完整12格规则/门槛，signal_units与真实33日时序admission通过，bind全部代码/数据/账户/spec；4新配置逐项reserve成功。
- [ ] evaluate只3次新原生仿真、9个新父组合成本场景，独立audit、逐折/逐变体exports与图、全部finish。
- [ ] 原L4/FEWM/C/SMA各续接一次，独立审核事件、成交、资金费、完整NAV和首个月折；不重跑完成窗口。
- [ ] review/archive/registry/collect/nextfund/retain/transport/checks/final_review；保存完整当前Dec6实际现金流和下一轮C/SMA跨日/full88约束；日NAV无损gzip。
- [ ] 原同一锁内系统python3监控两个命令，核全部旧行和十账户；封存、main正常fast-forward提交推送、六共享文件核验，真实释放锁后复核；只清理与已提交源字节相同的私有助手。

用户已授权自主执行；此为预定清单，实际状态以command_receipts与report/result为准。
