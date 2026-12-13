{
  "recorded_utc": "2026-12-13T12:33:57.284899+00:00",
  "predeclared_before_current_outcomes": true,
  "hypothesis": "ETH有限EWM记忆S[16,17,18]日 × 入场samplelogvol上限C[.055,.05625,.0575]九格；代表S18/C.05625在任何本轮结果前固定。W=S绑定trend_lookback/window和beta=(S-1)/(S+1)，K=C是非年化sample logvol上限，不是波动窗口/ROC/退出/资金权重。固定entryVW6、H=.022、ROC4、退出E=.0075、trend lag5/rawstrength.0075、M5/age60/minlag1h、R.0075/BudgetVW8。EWM为最新S个闭合价有限归一化权重，参考窗口整体向过去移5日；波动为过去6个闭合log return的sample标准差(ddof1)。ROC>H空、ROC<-H多优先，否则原多仅ROC<E、原空仅ROC>-E保留，等号退出；趋势/波动/成熟费率仅筛新/反向入场。最近5个实际可得过去费率中项，缺失阻新入；预算min(.0002,.0075*past8day logvol*latest eligible actual intervalhours/24)，间隔上限36h与取样年龄60h分开，不假定固定8h或未来费率。BTC29H.03/exit.005/confirm5H.0025/VW10cap.0275固定真实旧银行；中心S16/C.05625和同C的S16/同S的C.05625控制仅用真实结果或先reserve实算finish，不按结果换代表/扩批。",
  "axes": {
    "ETH_TREND_MEMORY_DAYS": [
      16,
      17,
      18
    ],
    "ETH_ENTRY_VOLATILITY_CEILINGS": [
      0.055,
      0.05625,
      0.0575
    ]
  },
  "representative_preset": {
    "W": 18,
    "K": 0.05625
  },
  "fixed_H": 0.022,
  "fixed_ROC": 4,
  "fixed_exit_E": 0.0075,
  "fixed_entry_vol_window": 6,
  "W_is_finite_EWM_memory_S_K_is_entry_logvol_ceiling_fraction": true,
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
  "same_C_control_S": 16,
  "same_S_control_C": 0.05625,
  "all_missing_controls_reserved_before_evaluation": true,
  "current_funding_expected": {
    "SMA": 0,
    "candidate": 0,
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
  "no_original_account_research_adoption": true,
  "full_active_domain_probe_before_ANY_reserve": true
}
