{
  "recorded_utc": "2026-12-13T10:21:58.534596+00:00",
  "predeclared_before_current_outcomes": true,
  "hypothesis": "ETH有限EWM记忆S[15,16,17]日 × 入场samplelogvol窗口V[5,6,7]日九格；代表S17/V6固定于任何本轮结果前。固定对称入场H=.022、完整ROC4日、退出E=.0075、trend lag5 rawstrength.0075、vol cap.05625、M5/age60/minlag1h、R.0075/BudgetVW8。W=S同时绑定trend_lookback/window和beta=(S-1)/(S+1)，K=入场波动样本V，不是ROC天数、退出E或资本权重。EWM为最新S个闭合价有限归一化权重，参考窗口整体向过去移5日；入场波动为过去V个闭合log return的sample标准差，不年化。闭合i-1/i-5价格ROC>H空、ROC<-H多优先，否则原多仅ROC<E、原空仅ROC>-E保留，等号退出；趋势/波动/成熟资金费仅筛新/反向入场。最近5个实际可得过去结算费率中项，缺失阻新入；预算min(.0002,.0075*past8day samplelogvol*latest eligible actual intervalhours/24)，间隔上限36h与取样年龄60h分开，不假设固定8h或使用未来费率。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定并复用真实旧银行。中心S16/V6和同V的S16/同S的V6控制均只用实际已完成或先reserve后实算的九格；不因本轮结果更换代表或追加搜索。",
  "axes": {
    "ETH_TREND_MEMORY_DAYS": [
      15,
      16,
      17
    ],
    "ETH_ENTRY_VOLATILITY_DAYS": [
      5,
      6,
      7
    ]
  },
  "representative_preset": {
    "W": 17,
    "K": 6
  },
  "fixed_entry_H": 0.022,
  "fixed_fast_ROC_days": 4,
  "fixed_exit_E": 0.0075,
  "W_is_finite_EWM_memory_S_K_is_entry_vol_sample_V": true,
  "EWM_beta_rule": "(S-1)/(S+1),finite normalized over S completed prices;reference lag5",
  "fixed_funding_count": 5,
  "fixed_funding_max_age_hours": 60,
  "unchanged_budget_max_actual_interval_hours": 36,
  "raw_bank_weights": [
    1,
    1
  ],
  "bank_capitals_usdt": [
    3750,
    15000
  ],
  "entry_targets_usdt": [
    875,
    3500
  ],
  "no_normalization": true,
  "same_V_control_memory_S": 16,
  "same_S_control_vol_V": 6,
  "all_missing_controls_reserved_before_evaluation": true,
  "current_funding_expected": {
    "SMA": 0,
    "candidate": 6,
    "l4h02": 0,
    "fewm": 0
  },
  "current_daily_expected": {
    "SMA": 0,
    "candidate": 0,
    "l4h02": 0,
    "fewm": 0
  },
  "current_bound_first_sources": 58,
  "actual_current_C_funding_ns": 1797062400002000000,
  "no_original_account_research_adoption": true,
  "full_active_engine_and_independent_domain_probe_required_before_ANY_reserve": true
}
