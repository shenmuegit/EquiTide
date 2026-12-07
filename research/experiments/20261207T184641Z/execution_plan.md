本轮固定BTC ROC29入场H.025/.03/.035 × ETH ROC4/5/6；退出.005、确认5日H.0025、VW10cap.0275及ETH其余完整规则保持。仅新增H.025原生组件与3父组合，共4个金融配置；14个已有网格/持有结果只读复用，额外H.0275四个对应配置只读路径/经济比较。每个当前配置先reserve再计算，不按本轮结果改参数。
raw完整银行权重[1,1]，本金3750/15000，总18750，初始20:80；入场固定875/3500合计4375，占总本金23.3333%。不归一化、不转账/再平衡/交叉保证金；新参数以实际lot数量、冲击、真实资金费和独立银行核算，不缩放旧quantity/NAV。
{
  "axes": {
    "BTC_primary_H": [
      0.025,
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
      "name": "native_BTC_return_hurdle_0.025_N875_391d",
      "spec": "research/experiments/20261207T184641Z/specs/native_BTC_return_hurdle_0.025_N875_391d.json",
      "fingerprint": "fbc8c24ad4e46afb71464db150dab34cce3f85c3e40de19ebccfd622dde44bb7"
    },
    {
      "name": "parent_BTC29_PrimaryH0.025_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T184641Z/specs/parent_BTC29_PrimaryH0.025_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d.json",
      "fingerprint": "574193f47014ba6d1f3f85132f93afe3a2be108075e9d3892cc9d8896ef45efe"
    },
    {
      "name": "parent_BTC29_PrimaryH0.025_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T184641Z/specs/parent_BTC29_PrimaryH0.025_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d.json",
      "fingerprint": "ccd1a0e7c546b494cdaf8e55bdfe81333e92a8d46c7bad7df9aa57a225f8a94b"
    },
    {
      "name": "parent_BTC29_PrimaryH0.025_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T184641Z/specs/parent_BTC29_PrimaryH0.025_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d.json",
      "fingerprint": "c06e62593a27434ca9be19fae2c290e83aec3a7f20cae207784d98cffa515ab9"
    }
  ]
}
391天为重复开发历史，13×30日+1日尾段、最近40日8×5日、扩展21日5/5/5/6，连续NAV整体DD与1/2/3成本，非未触碰测试集，不称独立未来显著或稳定实盘盈利。所有实际变体独立finish，负收益/失败同样保留；历史25/29邻域失败、旧27格确认面及已完成H.0275/.03/.0325/.035结果保留不重跑。
原C/SMA Dec6_16:30→18:30，LF18:10→20:10，均仅闭合分钟mark、日事件/资金费0；Dec6_16精确1796572800001000000ns已由三永续各记6条，禁止重复。保留41份首次真实来源和原UTC/rate/mark/响应SHA、真实SPOT full88及87/86/85/84前缀，未来Dec7日事件前必须新full89。上轮行政误判已解决，collect本已刷新正确窗口叙述，本轮不作无必要修复。
同一原排他锁完成真实金融/原账户各一次、归档、strategy_registry与必要检查、系统python3只读快照+检查、main正常ff提交push；保留所有账本/冻结计划/登记与核验必需证据，最后仅清理本轮可重建私有副本。
