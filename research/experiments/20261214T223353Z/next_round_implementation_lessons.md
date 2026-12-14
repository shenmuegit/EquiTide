# 下轮实现与状态交接

本轮固定BTC entry sample-logvol V6/8/10日×未年化日cap .0275/.03/.0325；主ROC29/H.03/E.005/确认5Q.0025固定。ETH为精确既有M2/最大年龄48h银行。预定旧中心V10/.0275不换，不据边界扩网格或把复用391日当未触碰最终测试。原始whole-bank权重[1,1]不归一化；本金3750+15000=18750，目标875+3500=4375(初始23.3333%)。新参数BTC实际重算；旧ETH银行按完整时间轴美元NAV相加，不缩放旧数量/净值、不转账/再平衡/交叉保证金/净额。

实际新配置6、新BTC组件3、新父组合3，三档场景18，全部先reserve后计算并finish。真实结果如下，所有负折/负收益保留；父组合通过不重分类旧/新被拒绝组件：
[
  {
    "scope": "native",
    "V": 6,
    "cap": 0.0325,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "native",
    "V": 8,
    "cap": 0.0325,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "native",
    "V": 10,
    "cap": 0.0325,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 6,
    "cap": 0.0325,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 8,
    "cap": 0.0325,
    "status": "passed",
    "failed": []
  },
  {
    "scope": "parent",
    "V": 10,
    "cap": 0.0325,
    "status": "passed",
    "failed": []
  }
]

完整三档NAV旧别名6，在预定目录中有效新增路径0，不当独立alpha。局部比较{'same_C_V10': {'native': 0, 'parent': 0}, 'same_V_C0275': {'native': 1, 'parent': 1}, 'matched_V10C0275': {'native': 0, 'parent': 0}}，匹配旧中心没有全成本四指标改善则不升级。具体敏感性悬崖、各折及连续OOS回撤见exports/report。DSR/PBO及独立未来稳定盈利仍未证明。精确已完成配置不能重跑；不同参数、权重、币种/周期可新测，不按family排除。初始16项结果已补齐，仍须重读完整registry及sidecars和全部既往结论。

本轮42根源码绑定、9数值核与即时父轮逐字节不变；81合成调用与3负例仅工程准入。前轮旧LFfund6核验/ETH-memory-K列/图题问题已在本轮绑定前改正，使用当前根checks.py(按本窗与预绑定期望严格核验)、当前documentation.py.txt；不能从更早失败原型盲拷。全新原生参数仍须实际回测，不把工程检查当结果。 本轮collect.py仍继承空的下轮日事件断言，实际exit1完整留档；有效只读汇总源为collect_calendar_recovery.py.txt，使用独立整数UTC日历核对各自窗口。恢复准备的自检夹具曾误把recorded_utc/rules元数据键当账户，实际exit1亦留档，已改为四账户；实际有效collector及首次未来窗GET仅执行一次，所有模型和账户未重跑。下轮不能复制旧根collect.py，应从next_readonly_summary_rebinding_contract读取当前有效源码，再在ANYreserve前核对自己的当前fund/day/分钟/原日线输入。登记归档方案在首个reserve前固定18ID/36原始事件。

四原账户本轮各续接一次：资金费{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}，原日事件{'candidate': 0, 'l4h02': 0, 'fewm': 0, 'SMA': 0}。此前Dec13_16各6条和更早事件保持一次，不改冻结规则/本金/持仓，不采用研究参数。原SMA65/对称1%/raw75:25/10bp及2027-03-31计划、原Float循环不变；真实SPOT95及94..84前缀与自己新分钟/state/report在ANYreserve前绑定，不造96或重开首笔。延迟shadow与十策略真实公开报价账户分开。

下一SMA/C['2026-12-13T20:30:00Z', '2026-12-13T22:30:00Z']，下一LF['2026-12-13T22:10:00Z', '2026-12-14T00:10:00Z']；实际GET待记资金费{'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6}，原日事件{'candidate': [], 'l4h02': ['2026-12-14T00:01:00Z'], 'fewm': ['2026-12-14T00:01:00Z'], 'SMA': []}。最早源62保留为63，新源1；每个首次GET UTC/原字段/响应SHA与文档UTC分开。下轮LF将按自身窗口跨原日线与真实资金费边界，必须用自己的数量、成本场景和新真实日线/分钟输入独审；当前没有提前记账。SMA/C下一窗仍只估值、真实95复用，直到它自己的日事件才需真实96。严禁把本轮全0守卫套用下轮LF、把LF新日线当SMA新日线，或重跑既有窗。空新源不能覆盖旧最早源，以next_research_state.json/next_funding_handoff_verification.json为准。

main唯一分支，同原branch.lock内完成只读snapshot/check并与全部真实证据非force推送。网页自动读main，不重部署或新增定时任务。保留同伴paper工作、完整账本/规则/登记及核验必需证据，仅清理已核对可重建的中间文件。
