本轮固定BTC ROC29对称入场H.02/.03/.035 × ETH ROC4/5/6，退出.005、确认5日H.0025、VW10cap.0275及ETH其余完整规则保持。仅新增H.02原生组件及3父组合，14项既有网格/持有结果只读，额外H.0225四项已实际完成的对应配置只读比较。新阈值在第一次reserve前先通过引擎与独立审计纯准入、公式AST等价和日历检查，所有当前配置成功reserve才计算。
raw完整银行权重[1,1]，本金3750/15000，总18750、初始20:80；固定入场875/3500，总4375/18750=23.3333%。不归一化/转账/再平衡/交叉保证金，新原生组件实际lot数量、冲击/真实资金费和独立抵押核算，不缩放旧quantity/NAV，父组合共同时间轴相加美元NAV。
{
  "axes": {
    "BTC_primary_H": [
      0.02,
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
      "name": "native_BTC_return_hurdle_0.02_N875_391d",
      "spec": "research/experiments/20261207T224441Z/specs/native_BTC_return_hurdle_0.02_N875_391d.json",
      "fingerprint": "6db29ebfe9b889951582815e88430377764e7cc0ca401f15960f54dff6c84138"
    },
    {
      "name": "parent_BTC29_PrimaryH0.02_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T224441Z/specs/parent_BTC29_PrimaryH0.02_Exit005_ConfirmW5_H0025_ETHrocL4_N875_3500_raw1_1_391d.json",
      "fingerprint": "5fc1b5c58c5ca371a73539a72860ca49adf4b6212a5b0b785d1470b70c739a5d"
    },
    {
      "name": "parent_BTC29_PrimaryH0.02_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T224441Z/specs/parent_BTC29_PrimaryH0.02_Exit005_ConfirmW5_H0025_ETHrocL5_N875_3500_raw1_1_391d.json",
      "fingerprint": "d25aad0fc1d80174ff1306626639bd47b50bac6f71bf80127ba642e688d156e5"
    },
    {
      "name": "parent_BTC29_PrimaryH0.02_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d",
      "spec": "research/experiments/20261207T224441Z/specs/parent_BTC29_PrimaryH0.02_Exit005_ConfirmW5_H0025_ETHrocL6_N875_3500_raw1_1_391d.json",
      "fingerprint": "944fd8e60c4fe1e0850adcc49c361b37db62aa2c2b4aca87248c1003609dec49"
    }
  ]
}
391天为重复开发历史；13×30日+1日尾段、近期40日8×5日、扩展21日5/5/5/6，33日闭合背景、1/2/3成本和连续NAV整体DD。非未触碰留出；多重试验/DSR/PBO/独立未来显著性及稳定实盘盈利未证，既有负收益与历史门槛失败保持。所有实际新变体独立finish，失败与负收益同样保留。
原C/SMA Dec6_20:30→22:30 marks-only，full88背景和Float SMA65/对称1%/raw75:25/10bp保持。LF Dec6_22:10→Dec7_00:10，实际00:00:00.000资金费在00:01日决策前，按各自原持仓先记账、日决策再按原冻结政策执行；BTC正费率旧短仓为收入不放大，ETH零数量零记录保留，不复制账户间金额、不把旧负费率支出惯例套用。实际成交按执行结果披露，不预设0。42份原实际来源、每资产首GET UTC/原始响应SHA全部绑定于reserve前。
下轮SMA/C22:30→Dec7_00:30含Dec7_00:01原日事件，C有实际00:00待结算，LF00:10→02:10无同日日事件；只保存交接元数据，不提前执行。下轮SMA日事件reserve前必须新真实closedDec6 SPOT full89并核full88精确前缀，使用原Float日适配器/审计/登记模板；当前mark-only适配器不能直接套用跨日窗口。所有未来资金费按实际时刻和届时各自持仓排序，保留原最早GET记录，不能用名义8小时或日决策后数量代替之前数量。
原账户/研究规则不互相替换，不重置本金或持仓，全部完整账本与冻结规则保留。按原同锁完成真实金融/各原账户一次、registry归档/strategy_registry及必要检查、系统python3只读monitor快照与检查、main正常ff提交push，最后仅清理本轮可重建私有副本。
