# BTC/ETH 缓存真实银行新组合 20261217T070357Z

本轮实际评估4配置/12成本场景，全部先reserve、再真实对齐原银行完整美元NAV、独立审计并finish。历史通过3、淘汰1；新原生组件1个、实际模拟3成本场景，旧组件没有重跑。完整登记及803份既往结论已读；初始16项缺结果为0。

最高本轮V10/S25，3倍成本391天净收益15.07669772%，连续完整OOS回撤3.04849599%；事前固定V10/S16不变。

## 完整规则、权重与数据

Joint BTC entry sample-logvol window V and ETH finite normalized EWMA memory S. BTC primaryROC29/H.03/holding exitE.0075/confirmationJ5Q.0025/cap.0275 fixed;V in predeclared8,10,12 filters new/reversed entries only. ETH S varies with exact beta(S-1)/(S+1),normalized finite S-day weighted close mean,slope lag5 strength.0075;ROC4/H.022/exit.0075/V6cap.05625/fundingM2/maxage48h/maturity1h/available<=signal/latest interval<=36h/R.0075/B8/budgetcap.0002 fixed. No trained parameters or current-result selection. Preset V10,S16 remains the old exact benchmark.

raw whole-bank weights[1,1],never normalized;BTC3750 target875 plus ETH15000 target3500;parent18750,initial20:80 capital,target4375=23.3333% initial capital.No NAV/quantity scaling,transfers,rebalance,crossmargin or netting. Different assets have separate original execution/impact accounting;no duplicate same-asset sleeves.

Completed past prices/volumes only;next-minute OPEN,actual tick/lot/minnotional,fee5bp+halfspread1bp+slip2bp plus strictly past20d ADV/sigma square-root impact,participation<=.001. Actual historical funding outflows stressed1/2/3 while income not amplified;isolated-bank hourly adverse-mark margin proxy and terminal exit costs. Existing exact banks reused from actual full-dollar NAV;only missing native parameter banks require actual new simulation.

真实8份缓存及33天背景；连续OOS 2025-10-19T00:01Z至2026-11-14T00:01Z，右界不含，共391天。13个完整30日折+1日尾折，近期40日8×5日，延伸21日5/5/5/6日，全部逐折负收益和完整采样NAV回撤留档。固定规则无训练标签，标签purge/embargo不适用；33天是初始背景。历史反复开发使用，不是未触碰最终测试集，DSR/PBO与独立未来显著性未证明。

## 三项验证

按时间walk-forward、双轴BTC V[8, 10, 12]×ETH S[16, 23, 25]、1/2/3倍成本均实际完成。原9格中旧6格只读，新3格计算；收益、整体回撤、Sharpe、Calmar和全部相邻边见CSV及热图。突变边4，边界最优12/12；仅局部诊断，不改网格或preset。完整旧等价0、新路径4；全成本四指标改善参考0，其中新路径0。

费用5bp估计+半价差1bp+滑点2bp，过去20完成日ADV/样本log波动相关平方根冲击、参与率≤.001，真实tick/lot/minnotional及终止平仓成本。实际历史资金费支出按成本倍增、收入不倍增。线性永续不借现货，独立抵押及小时不利mark保证金代理。缺历史L2/TCA、完整档位及小时内路径；历史资金费1h可得仍是假设。原银行成本已扣，不重复扣或缩放数量/NAV；不转账、再平衡、净额或交叉保证金。

| 范围 | 本金 | BTC V | ETH S | 成本倍数 | 净收益% | 整体回撤% | Sharpe | Calmar | 状态 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 15000 | None | 25 | 1 | 17.86561572 | 3.62315095 | 2.64148837 | 4.57732076 | rejected |
| native | 15000 | None | 25 | 2 | 16.66069365 | 3.71847062 | 2.47097378 | 4.16068168 | rejected |
| native | 15000 | None | 25 | 3 | 15.45628253 | 3.81484664 | 2.29881180 | 3.76374996 | rejected |
| parent | 18750 | 8 | 25 | 1 | 17.30655452 | 2.99942977 | 2.82265038 | 5.35702825 | passed |
| parent | 18750 | 8 | 25 | 2 | 16.12194121 | 3.02572474 | 2.63674623 | 4.94873033 | passed |
| parent | 18750 | 8 | 25 | 3 | 14.93776161 | 3.05234969 | 2.44929457 | 4.54686431 | passed |
| parent | 18750 | 10 | 25 | 1 | 17.42881121 | 2.99613847 | 2.84688371 | 5.40060095 | passed |
| parent | 18750 | 10 | 25 | 2 | 16.25253759 | 3.02215616 | 2.66221426 | 4.99451284 | passed |
| parent | 18750 | 10 | 25 | 3 | 15.07669772 | 3.04849599 | 2.47596953 | 4.59476312 | passed |
| parent | 18750 | 12 | 25 | 1 | 17.25141336 | 3.00091661 | 2.82118188 | 5.33740196 | passed |
| parent | 18750 | 12 | 25 | 2 | 16.07637181 | 3.02697191 | 2.63647892 | 4.93277676 | passed |
| parent | 18750 | 12 | 25 | 3 | 14.90175808 | 3.05334992 | 2.45020288 | 4.53446875 | passed |

失败判据：{'native_ETH_EWMAS25_ROC4H0022_E00075_Lag5_FundingM2Age48_N3500_C15000_391d': ['recent40_six_of_eight_positive5d_all_costs', 'local_recent6of8_allcost_gte60pct', 'extension21_three_of_four_positive_folds_all_costs']}。

## 原账户阻碍与恢复条件

原域名部分恢复：exchangeInfo及10个必要页中的7页返回HTTP200；ETH现货日线、BTC永续标记价、ETH永续分钟页仍为curl35/TLS EOF且正文为空。现货和永续均缺完整可准入packet；逐页成功/失败原始响应、参数与UTC均保留，没有更换域名、区域、代理或关闭证书。四原账户12个具体截止沿用上轮已登记的blocked/result_available=false，本轮没有重复reserve/finish；0账户调用、0新mark、0交易、0资金费、0原账户收益重算，不以旧报价冒充新观察。现金、持仓、desired、完整NAV前缀、冻结规则及本金均原样保留。
- SMA：待恢复2026-12-15T22:30:00Z至2026-12-16T00:30:00Z；原日事件['2026-12-16T00:01:00Z']；当前资金费总数未知，旧查询预期0仅作历史，不能当新查询。
- candidate：待恢复2026-12-15T12:30:00Z至2026-12-15T14:30:00Z；原日事件[]；当前资金费总数未知，旧查询预期0仅作历史，不能当新查询。
- l4h02：待恢复2026-12-15T14:10:00Z至2026-12-15T16:10:00Z；原日事件[]；当前资金费总数未知，旧查询预期6仅作历史，不能当新查询。
- fewm：待恢复2026-12-15T14:10:00Z至2026-12-15T16:10:00Z；原日事件[]；当前资金费总数未知，旧查询预期6仅作历史，不能当新查询。

SMA此窗口跨午夜，必须先取得真实98日日线并与原97日完整前缀核对，复用原Float SMA65/±1%/raw75:25/10bp信号和资金数量公式；本轮BTC98日日线已取得，但ETH日线失败，未取得双资产完整98日数据，没有未来窗口决策、没有强制末端平仓、没有重启本金。原2027-03-31计划不变。

当前已准入67份首见资金费来源保持；上轮已知但未准入/未记账的1797350400002000000ns（Dec15_16:00:00.002）来源仍引用原始NS/rate/mark/SHA与真实捕获UTC，不用本轮较晚请求取代首次捕获。旧查询L4/FEWM各6、C0仅为旧预期；取得完整新packet并先reserve后才能按各自signed units一次性计款。

账户没有本轮实际结果，12项既有blocked继续保留，不能passed/rejected；本轮原生组件及组合有实际结果，全部按各自真实通过/淘汰判据finish。十策略由另一任务维护，未触碰N账户持仓、规则和本金；这些旧SMA/永续账户是延迟shadow，不能充当N01–N10真实报价模拟收益。

## 失败、复现与收尾

实际失败阶段0，准备错误及恢复源码/回执见actual_failure_ledger.json。预登记后run.py evaluate仅一次，audit.py/exports.py独立核验后finish；禁止生产中重跑已完成配置。隔离复现需恢复同SHA真实缓存及本轮前登记，科学解释器见environment_versions.json，命令与stdout见command_receipts。

context及重复daily_NAV.csv核验后无损gzip，原字节SHA保留；全部账户账本、冻结规则、登记、成功/负收益/失败证据保留。只读监控在登记和检查后生成，若失败保留上次有效汇总，同main提交推送；不重部署、不新建定时任务、不新造交易。正收益回测不代表稳定实盘盈利。

## 只读监控实际收尾

生成和检查均通过，汇总文件已包含本轮已登记结果。 原始现金、持仓、本金、冻结规则及登记结果未因监控改写；未创建成交、重新部署网页或新增定时任务。

监控前的计算及研究检查失败阶段为0；监控后完整失败清单见actual_failure_ledger.json。本节仅补充实际监控收尾，4个已完成配置及12个成本场景的report.json原字节保持，未重算。
