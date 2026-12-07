本轮固定BTC ROC29对称入场H.0225/.03/.035 × ETH ROC4/5/6；退出.005、确认5日H.0025、VW10cap.0275及ETH完整规则保持。仅新增H.0225原生组件及3父组合，共4配置；14项既有网格/持有结果只读复用，额外H.025四项旧对应配置只读比较，保留旧BTC组件rejected状态。每项当前配置先成功reserve，再实际计算，原门槛不随结果改。
raw完整银行权重[1,1]，本金3750/15000，总18750，初始20:80；入场目标875/3500合计4375，占初始本金23.3333%，不归一化/转账/再平衡/交叉保证金。新组件重新核算真实lot数量、实际资金费和冲击，父组合按共同时间轴相加美元净值，不平均Sharpe或缩放旧数量。
{
  "axes": {
    "BTC_primary_H": [
      0.0225,
      0.03,
      0.035
    ],
    "ETH_ROC_L": [
      4,
      5,
      6
    ]
  },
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
  "failure_criteria": {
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
  "batch": [
    {
      "name": "native_BTC_return_hurdle_0.0225_N875_391d",
      "spec": "research/experiments/20261207T204611Z/specs/native_BTC_return_hurdle_0.0225_N875_391d.json",
      "fingerprint": "2f3b3dae0e31cbf75c60e3c4f9a3f20d36b5830ed264c0f8d00dfbedf81be21d"
    },
    {
      "name": "parent_BTC29_PrimaryH0.0225_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T204611Z/specs/parent_BTC29_PrimaryH0.0225_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d.json",
      "fingerprint": "2d04a25e354917782b132aef856fb69dc5591a427dd0942ba1f72d6603c50593"
    },
    {
      "name": "parent_BTC29_PrimaryH0.0225_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T204611Z/specs/parent_BTC29_PrimaryH0.0225_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d.json",
      "fingerprint": "afd25fec0718ac1dbec7727807a63093295e2011b4dda7cab60ca61b53627327"
    },
    {
      "name": "parent_BTC29_PrimaryH0.0225_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T204611Z/specs/parent_BTC29_PrimaryH0.0225_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d.json",
      "fingerprint": "89ac8471df7cf1ee064c245f724301685ca15fcc7acaac00f4adffaf777bd3e6"
    }
  ]
}
391天为反复使用的开发历史；13×30日+1日尾段，近期40日8×5日，扩展21日5/5/5/6，33日闭合背景，1/2/3倍成本与连续全路径DD。不同参数配置不等于独立alpha，多重选择偏差/DSR/PBO/独立未来显著性与稳定实盘盈利未证。所有实际变体独立finish，负收益和淘汰同样保留。
原C/SMA本轮Dec6_18:30→20:30，LF20:10→22:10，四账户当前日决策/资金费均0，原现金、数量、desired、已计成本和全NAV前缀保留，资金费Dec6_16三永续各6已记禁止重复，原真实full88/exact87/86/85/84前缀保持。reserve前绑定41份实际首次来源。
下轮SMA/C20:30→22:30仍marks-only/full88；LF22:10→Dec7_00:10将包含Dec7_00:01原日事件，仅为交接元数据，不提前决策/交易/记资金费。下轮结算时刻/rate/mark由本轮collect实际GET确认，首次来源数量按不同真实结算时刻动态增加并保留每资产最早成功GET UTC与响应SHA；不能假定8小时或整点。下一轮LF reserve前必须刷新真实完整数据、重绑日事件/资金费归属及原数量/现金。SMA到其未来Dec7_00:01日事件前另需新真实closedDec6 full89/exact88prefix，下一轮SMA尚不需要full89。
同一原排他锁完成金融与各原账户一次、登记归档、strategy_registry和必要检查、系统python3只读monitor生成与检查、main正常ff提交push；保留所有账本/冻结规则/登记及必要证据，最后仅清理本轮可重建私有副本。
