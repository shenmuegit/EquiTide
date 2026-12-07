# BTC退出缓冲敏感性及原SMA full88跨日执行清单

**Goal:** 固定BTC30入场H.0275和确认5日H.0025，检验对称退出缓冲.00375/.005/.00625 × ETH ROC4/5/6的成本及稳定性；真实续接SMA/C的Dec6跨日。

**Architecture:** 复用9个原字节核算内核、独立策略审计和12项旧结果；仅2个新BTC组件×3成本、6个新父组合×3成本。原SMA用真实SPOT full88和原87完整前缀，保持旧Float SMA65、对称1%、raw75:25和10bp，不重开现金。

**Tech Stack:** 现有Python/numpy/parquet/gzip/registry.py与main直接提交。

**Spec:** 完整plan/spec及各新spec在任何计算前保存并绑定，全部reserve成功才计算。

## Global Constraints

固定cwd /home/desktop/Documents/Codex/EquiTide；仅main，不委派或真实下单；实际原锁PID1527741。全391天是重复开发历史；13个30日折+1日尾段，近期40日/扩展21日，连续账本整体DD；不称未触碰最终测试或稳定实盘盈利。原始银行乘数[1,1]，资本3750/15000，总18750；入场目标875/3500，合计23.3333%，不归一化。ETH其余完整规则和实际净值复用，缺实际结果的BTC退出变体才新算。

## Review Focus

SMA/C本轮各一次Dec6_00:01日决策，C另有Dec6_00实际资金费6条；LF本轮资金费/日决策0，已记的6条不重复。先真实捕获SPOT完整88日（闭合Dec5）并核原87/86/85/84前缀、分钟重叠和日末close一致，禁止用拼接/合成日价替代。原每日SMA simulate/validate AST及独立回撤算法与旧日适配器一致，仅绑当前state/window/日期与88日数据。保留BTC28/31近期失败及完整12格50%旧结论，不借换参数轴擦除期限脆弱证据。

## Tasks

- [ ] root/main远端同步、完整登记与全部既往结论读取、初始16实际结果优先核对。
- [ ] inventory全配置查重；prepare真实full88/C资金费/LF已记来源39与原账户状态；capture_inputs只预处理；任何失败真实留档。
- [ ] freeze预定退出×ETH9格完整参数/失败门槛，signal_units与33日/Float实际源admission；bind源/数据/spec/账户，8项reserve成功。
- [ ] 实际6次原生成本仿真与18个父组合场景，audit/逐折逐变体exports/图目视核验及全部finish，不重复已有结果。
- [ ] 原L4/FEWM/C/SMA各当前两小时窗口续接一次并独立审计，SMA真实日决策而非mark-only；C按自己旧signed q计算资金费，不复制LF现金流。
- [ ] review/archive/registry/collect/nextfund/retain/transport/checks/final_review；保存下轮真正适用的full88 mark-only模板，首次来源39及正确事件计数；日NAV无损gzip。
- [ ] 同一原锁内系统python3监控两命令，核全部旧展示行及十账户不变；封存main正常fast-forward提交推送，核远端SHA/tree/六共享文件；真实释放锁后复核，只清理已提交字节相同的私有助手。

用户已授权自主执行；当前清单不包含结果，实际状态见原生命令回执与report/result。
