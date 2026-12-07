本轮固定BTC主趋势ROC29入场H.0275/.03/.035 × ETH ROC4/5/6；BTC退出.005、确认5日H.0025、VW10cap.0275，ETH其余完整参数见各spec。完整参数查重新增4项：1个BTC H.035组件、3个父组合；14项既有结果只读。raw整银行权重[1,1]，独立本金3750/15000（20:80），固定目标875/3500，总18750，合计目标23.3333%，不归一化/转账/再平衡/交叉保证金。
时间、成本及失败判据均在查看当前结果前固定：
{
  "time_boundaries": {
    "oos_start_utc": "2025-10-19T00:01:00Z",
    "oos_end_exclusive_utc": "2026-11-14T00:01:00Z",
    "continuous_oos_days": 391,
    "complete_30day_folds": 13,
    "tail_fold_days": 1,
    "recent40_start_utc": "2026-10-05T00:01:00Z",
    "extension21_start_utc": "2026-10-24T00:01:00Z",
    "source_context_days": 33,
    "purge_horizon": 0,
    "causality": "No fit/labels;completedclose/priorADV/sigma andmatureactualfundingonly;newnextminuteOPEN execution;allfoldcash/qinherited,terminalcostatnewendonly."
  },
  "gates": {
    "positive_all_costs": true,
    "positive_complete30d_1x_min": 10,
    "complete30d_fold_count": 13,
    "recent40_positive_all_costs": true,
    "recent40_positive5d_eachcost_min": 6,
    "max_DD3_pct": 25,
    "local_positive3_min": 0.6,
    "local_recent_strict_min": 0.6,
    "underlying_closes1_min": 4,
    "gross_plus_funding_to_cost1_min": 2.5,
    "no_native_violations": true,
    "terminal_flat": true,
    "min_days": 180,
    "extension21_positive_all_costs": true,
    "extension21_positive_fold_eachcost_min": 3
  },
  "axes": {
    "BTC_primary_H": [
      0.0275,
      0.03,
      0.035
    ],
    "ETH_ROC_L": [
      4,
      5,
      6
    ]
  },
  "batch": [
    {
      "name": "native_BTC_return_hurdle_0.035_N875_391d",
      "spec": "research/experiments/20261207T164046Z/specs/native_BTC_return_hurdle_0.035_N875_391d.json",
      "fingerprint": "1e5c803e644bd8d52bca22bddafaa4f4977036994fca55e3e219aa46c73ba3ec"
    },
    {
      "name": "parent_BTC29_PrimaryH0.035_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T164046Z/specs/parent_BTC29_PrimaryH0.035_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d.json",
      "fingerprint": "26d56b74a00b05532e39c3b60b5eef8c9debf5a8676b86d45e061a8682ff9967"
    },
    {
      "name": "parent_BTC29_PrimaryH0.035_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T164046Z/specs/parent_BTC29_PrimaryH0.035_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d.json",
      "fingerprint": "9ec8e5825a596c9b3b0ae9aaae97df6262713401c4a8d7df21099a46fd4eab10"
    },
    {
      "name": "parent_BTC29_PrimaryH0.035_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T164046Z/specs/parent_BTC29_PrimaryH0.035_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d.json",
      "fingerprint": "79b73a650cab914e8940137229e77f0356024584eae7d52cbad9714e1da5538a"
    }
  ]
}
先逐项reserve成功再计算；新组件实际lot数量/冲击/资金费/保证金只算一次，老组件只读；13个30日折+1日尾段、最近40日8×5日、扩展21日5/5/5/6，连续NAV整体回撤，1/2/3倍成本。391天为重复开发历史，未触碰留出、独立未来显著性和稳定实盘盈利未证。
预先保留额外H.0325的4个旧配置作为只读路径对照，与当前网格旧对照的别名范围分开披露，不重跑。原C/SMA Dec6_14:30→16:30，LF Dec6_16:10→18:10；本轮C真实负资金费6条，LF/SMA0，无日决策或成交；精确1796572800001000000ns，不重复LF已记项目，各自原数量/现金独立核算。真实首次来源41份/full88精确87/86/85/84前缀；下轮只读元数据不提前记账。
按原锁完成登记归档、checks/strategy_registry.py、原4账户一次续接、全部必要核验、只读系统python3快照与检查、main提交push；保留失败及负收益，最后核验后仅清理本轮可重建私有副本。
