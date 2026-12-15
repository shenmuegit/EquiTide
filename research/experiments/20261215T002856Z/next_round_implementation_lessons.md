# 下轮实现与状态交接

本轮BTC V6/8/10日×cap .02625/.0275/.02875，固定主ROC29/H.03/E.005/确认5Q.0025，ETH精确M2/年龄48h银行；旧中心V10/.0275固定。原始whole-bank权重[1,1]不归一化，本金3750+15000=18750，目标875+3500=4375/23.3333%。实际新BTC2个与新父组合6个，共8配置24成本场景，均先reserve后实际计算并finish。6组合历史通过、2BTC组件正月折8/13、9/13低于10/13而拒绝，完整负折保留；组合通过不重分类旧/新拒绝组件。
[
  {
    "scope": "native",
    "V": 6,
    "cap": 0.02625,
    "status": "rejected",
    "failed": [
      "ten_of_thirteen_positive_complete30d_1x_folds"
    ]
  },
  {
    "scope": "native",
    "V": 6,
    "cap": 0.02875,
    "status": "rejected",
    "failed": [
      "ten_of_thirteen_positive_complete30d_1x_folds"
    ]
  },
  {
    "scope": "parent",
    "V": 6,
    "cap": 0.02625,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 6,
    "cap": 0.02875,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 8,
    "cap": 0.02625,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 8,
    "cap": 0.02875,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 10,
    "cap": 0.02625,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 10,
    "cap": 0.02875,
    "status": "passed",
    "failed": []
  }
]

本轮8项完整三档NAV全部旧别名，有效新增路径0；预定目录587父组合、100BTC组件，不能当8个独立alpha。2原生边界悬崖保留；同cap.02875的V8新父组合相对V10有条件四指标弱改善1项，匹配预定旧中心全成本改善0，不换中心/追网格。391日仍是反复开发历史，DSR/PBO及独立未来显著性未证明。新参数/权重/币种/周期允许，不能按family排除；精确有真实结果/正在运行配置不重复。初始16项已补齐，仍须完整重读registry和sidecars及全部结论。

42根源码绑定，9数值核与即时父轮逐字节相同；81合成调用和3负例仅工程检查。准备时生成转义和归档脚本命名访问失败的真实记录见auxiliary_precalculation_failures.json，均未启动金融/账户运算。不得把未成功启动的脚本或工程检查登记为实际回测。使用当前实际归档文件名private_helper_catalog.py.txt和最终documentation.py.txt，不盲拷更早原型。所有新实际配置，包括敏感性变体，先reserve再计算再finish，负收益同样已测试。归档方案首个reserve前固定20ID/40原始事件。

本轮四原账户各续接一次：资金费{'candidate': 0, 'l4h02': 6, 'fewm': 6, 'SMA': 0}，日事件{'candidate': 0, 'l4h02': 1, 'fewm': 1, 'SMA': 0}，新模拟成交{'candidate': 0, 'l4h02': 3, 'fewm': 0, 'SMA': 0}。LF按各自旧数量与成本场景记录真实Dec14_00资金费各6条，随后原冻结日线00:01决策各1次，交易只由原规则产生；SMA/C只估值。C自己的Dec14_00还未记账，严禁挪用LF旧数量或重记LF资金费。此前全3永续Dec13_16和更早fund/day事件保持一次。与十策略真实报价账户分开，不采用研究参数，不下真实订单。

下一SMA/C['2026-12-13T22:30:00Z', '2026-12-14T00:30:00Z']，下一LF['2026-12-14T00:10:00Z', '2026-12-14T02:10:00Z']；实际GET待记资金费{'SMA': 0, 'candidate': 6, 'l4h02': 0, 'fewm': 0}，原日事件{'candidate': ['2026-12-14T00:01:00Z'], 'l4h02': [], 'fewm': [], 'SMA': ['2026-12-14T00:01:00Z']}。最早来源63保留为63，新源0；原字段、文档UTC、首次成功GET UTC/原响应SHA分别保留，空新源不覆盖旧源，不提前执行下一窗。

关键：下一SMA/C跨自己的Dec14_00:01，ANY下一轮策略或账户reserve前必须取得真实SPOT96完整背景并逐条核对当前真实95及94..84前缀，自己的新分钟/state/report与原Float日线核都先绑定；C还需自己的真实永续日线/分钟/原funding字段，按其旧单位及成本在原日决策前记实际00资金费6条。不能把LF刚处理过午夜当SMA/C已经处理，不能套本轮C0/LF6守卫。当前没有新造/捕获96，只有真实95与参考日线模板；使用next_SMA_rebinding_contract.requirements，参考next_SMA_daily_reference_templates只用于保持原Float核，不可当新96输入。原SMA65/对称1%/raw75:25/10bp及2027-03-31计划不改，不现金重开/重买首笔。

下轮从当前有效collect.py的整数UTC日历逻辑继续；按新的当前fund/day窗口和原核预绑定，不再硬编码空日事件。新LF下一窗自身只估值，但仍完整GET按自己窗口验证实际funding，不从固定8h推断。main唯一分支，同原branch.lock下完成只读snapshot/check并与所有实际结果非forcepush；保留同伴paper工作，不重部署网页、不增定时任务，不把延迟shadow当十策略真实报价。完整账本/冻结规则/登记/核验必需证据保留，核验后仅清理精确可重建副本。

保存标签勘误：本轮真实SPOT背景为95且逐条等于94前缀，旧午夜报告模板两处描述仍写94/93，已仅更正为95/94，原JSON和可逆映射证明保留于saved_spot_annotation_originals及saved_spot_annotation_correction.json。所有现金流、来源UTC、金融报告、原账本均未改；下轮以真实数据计数及96绑定契约为准，不能从旧模板数字推断。
