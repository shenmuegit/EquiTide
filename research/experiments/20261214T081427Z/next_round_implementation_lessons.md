# 下轮实现与窗口交接

本轮原冻结元数据先因在M1/2/3九格寻找M5/A60而StopIteration，首次修正又误用了未定义rd，两次真实失败均保留；最终以模板实际json.loads读取旧计划、显式复用网格外真实对照，并在收集全部只读引用后计算引用计数。所有修正均在第一次reserve与任何金融/账户执行前完成。下轮优先复用本轮实际freeze_signal.py，不应从旧scaffold重新引入“对照必须在当前网格”的假设。仅为本轮这两个已知失败设置严格恢复门禁，不把期待失败的门禁照搬到无失败的新轮次。

只读敏感性比较的初版也仅查当前grid，实际退出1；修正版saved_diagnostics_procedure.py.txt同时查预定只读refs，保留完整参数差异和三档全净值哈希检查，实际退出0，无回测/账户重放。初版private_helper_diagnostics.py.txt作为绑定时历史源码保留，代表后续实际版本的是saved_diagnostics_procedure.py.txt。

原execution_plan.md沿用的“四账户marks only”文字已过时；权威的计算前account_windows.json、输入绑定和活动引擎证明一直明确SMA/C资金费0、L4/FEWM各6。原文字保留作为来源，本说明纠正其表述。所有9个金融数值模块逐字节保持，未改原本金、仓位、冻结规则或费用。

本轮L4/FEWM各只执行06:10..08:10 UTC一次，真实Dec13_08资金费各6条按自身旧数量入账；SMA/C只执行04:30..06:30 UTC估值。下一C窗口06:30..08:30将覆盖同一真实结算；必须在下一次reserve前刷新公共GET并核对自身未入账状态，不在本轮提前入账。下一L4/FEWM窗口08:10..10:10没有该结算。原日事件均无；继续用真实SPOT95及完整94..84前缀、各自新分钟/state/report和原Float估值核，不造96、不重开首笔、不采用本轮研究参数。最终实际计数及下轮状态以本轮核验后的next_research_state.json为准。
