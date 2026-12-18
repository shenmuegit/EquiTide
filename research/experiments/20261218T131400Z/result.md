# BTC/ETH 391日联合参数批次结果

轮次 `20261218T131400Z`。正式结果文件 `report.json` 的SHA256为 `55b8124769baaa523239cbc9af6399c82d53754f334c28599089473658a4dd58`。

## 预先固定的配置与规则

BTC样本对数波动记忆 V={3,4,10}；ETH有限归一化EWMA记忆 S={16,20,24,26,27,28}。其余ROC、阈值、退出缓冲、确认规则、波动上限、资金费处理及执行规则按冻结spec。组件原始权重 `[1,1]` 表示BTC和ETH银行各按实际美元规模3750及15000运行，固定目标敞口875及3500。父账户初始资金18750美元，目标敞口4375美元。没有归一化、调拨、再平衡、交叉保证金或净额结算。

时间验证区间为2025-10-19 00:01 UTC至2026-11-14 00:01 UTC（终点不含），连续391天、13个完整30日折加1日尾折。该段历史被反复使用，属于开发/验证历史，不能称未触碰测试集。

执行时点为信号之后下一分钟开盘。核算包括手续费、半价差、滑点、基于过去20日成交量与波动率的平方根冲击、实际资金费流出、标记价格风险与保证金代理约束，参与率上限0.1%。报告覆盖1/2/3倍成本、完整连续净值、逐折结果、近期40日及21日扩展段。

## 所有14个新配置逐项结果

| 配置 | 391日净收益 1x / 2x / 3x | 最大回撤 1x / 2x / 3x | 1x完整30日正收益折 | 近期40日收益 1x / 2x / 3x | 结论 | 未通过条件 |
|---|---:|---:|---:|---:|---|---|
| `native_BTC_EntryVW3_Cap00275_ROC29H003_E00075_Confirm5Q00025_N875_C3750_391d` | 7.32% / 6.21% / 5.11% | 6.62% / 7.00% / 7.38% | 8/13 | 2.28% / 2.22% / 2.15% | rejected | ten_of_thirteen_positive_complete30d_1x_folds |
| `native_BTC_EntryVW4_Cap00275_ROC29H003_E00075_Confirm5Q00025_N875_C3750_391d` | 5.81% / 4.74% / 3.66% | 8.04% / 8.41% / 8.79% | 7/13 | 2.31% / 2.25% / 2.18% | rejected | ten_of_thirteen_positive_complete30d_1x_folds |
| `parent_BTC_EntryVW3_E00075_ETH_EWMAS16_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 14.58% / 13.42% / 12.26% | 3.00% / 3.03% / 3.05% | 11/13 | 2.23% / 2.17% / 2.11% | passed | 全部冻结门槛通过 |
| `parent_BTC_EntryVW3_E00075_ETH_EWMAS20_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 15.71% / 14.53% / 13.34% | 2.98% / 3.01% / 3.04% | 12/13 | 2.21% / 2.15% / 2.09% | passed | 全部冻结门槛通过 |
| `parent_BTC_EntryVW3_E00075_ETH_EWMAS24_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 15.76% / 14.57% / 13.39% | 3.03% / 3.05% / 3.08% | 11/13 | 2.21% / 2.15% / 2.09% | passed | 全部冻结门槛通过 |
| `parent_BTC_EntryVW3_E00075_ETH_EWMAS26_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 14.78% / 13.51% / 12.24% | 3.39% / 3.44% / 3.49% | 11/13 | 1.37% / 1.25% / 1.13% | rejected | recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct |
| `parent_BTC_EntryVW3_E00075_ETH_EWMAS27_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 15.38% / 14.07% / 12.76% | 3.39% / 3.44% / 3.49% | 11/13 | 1.36% / 1.24% / 1.13% | rejected | recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct |
| `parent_BTC_EntryVW3_E00075_ETH_EWMAS28_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 14.89% / 13.61% / 12.33% | 3.39% / 3.44% / 3.49% | 11/13 | 1.36% / 1.25% / 1.13% | rejected | recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct |
| `parent_BTC_EntryVW4_E00075_ETH_EWMAS16_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 14.28% / 13.12% / 11.97% | 3.01% / 3.03% / 3.06% | 11/13 | 2.24% / 2.18% / 2.11% | passed | 全部冻结门槛通过 |
| `parent_BTC_EntryVW4_E00075_ETH_EWMAS20_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 15.41% / 14.23% / 13.05% | 2.99% / 3.02% / 3.05% | 12/13 | 2.21% / 2.15% / 2.09% | passed | 全部冻结门槛通过 |
| `parent_BTC_EntryVW4_E00075_ETH_EWMAS24_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 15.46% / 14.28% / 13.10% | 3.03% / 3.06% / 3.09% | 11/13 | 2.21% / 2.15% / 2.09% | passed | 全部冻结门槛通过 |
| `parent_BTC_EntryVW4_E00075_ETH_EWMAS26_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 14.48% / 13.21% / 11.95% | 3.45% / 3.50% / 3.55% | 11/13 | 1.37% / 1.25% / 1.14% | rejected | recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct |
| `parent_BTC_EntryVW4_E00075_ETH_EWMAS27_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 15.08% / 13.78% / 12.47% | 3.45% / 3.50% / 3.55% | 11/13 | 1.36% / 1.25% / 1.13% | rejected | recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct |
| `parent_BTC_EntryVW4_E00075_ETH_EWMAS28_FundingM2Age48_N875_3500_C18750_raw1_1_391d` | 14.59% / 13.31% / 12.04% | 3.45% / 3.50% / 3.55% | 11/13 | 1.37% / 1.25% / 1.14% | rejected | recent40_six_of_eight_positive5d_all_costs, local_recent6of8_allcost_gte60pct |

## 参数敏感性

18个BTC-V × ETH-S理论网格点中6个配置与登记中已有完整结果的图完全相同，读取其原结果作对比；其余12个联合组合各自预登记并评估。两个新BTC银行V=3/4也各自独立预登记并执行。ETH S=16/20/24的六个联合组合通过既定历史规则。S=26/27/28的六个组合虽总收益为正，但近期40日八个5日子折的正收益比例未达门槛，故淘汰。独立BTC银行V=3/4各有7/13个完整30日折为正，未达10/13门槛，故不作为单银行候选。

独立审计通过：2346项新策略决策、256887项资金费记录、8310笔成交、0笔拒单及1366347项保证金代理检查。没有拒单或保证金代理违规。逐折与邻域结果保存在 `report.json`，逐时复算证据保存在 `verification.json`。

## 数据与复现

原始输入为BTC/ETH永续分钟行情、标记价格小时线、资金费结算与合约规则数据。大行情保留在Git忽略的 `data/`，未提交。逐文件SHA256见 `report.json` 中的 `input_data.assets`，来源清单哈希在 `input_data.provenance_manifest_sha256`。14份小型压缩结果档保留完整净值/成交证据，哈希见 `round_execution_summary.json`。

回测复现命令：`/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261218T131400Z/run.py evaluate`。独立审计命令：同一Python执行 `research/experiments/20261218T131400Z/audit.py`。各spec、fingerprint、reserve和finish记录见 `specs/`、`batch.json`、`reserve_batches/`、`finish_batches/`。

## 结论和局限

保留通过历史门槛的六个联合配置作为待前向影子验证候选；淘汰六个近期稳定性不足的配置及两个不满足折数门槛的BTC单银行。正历史净收益不表示稳定实盘盈利。所有配置复用相同开发历史，存在多重选择偏差，不声称有未触碰测试集或DSR/PBO证明。

SMA、candidate、L4和FEWM的原账户状态单独列在 `round_execution_summary.json`，各自按原始现金与持仓续接。这些延迟历史影子账户不是本轮策略配置收益，也不是实盘或paper10报价模拟。
