固定目录 /home/desktop/Documents/Codex/EquiTide；解释器 /home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B。实际命令及UTC/退出码见command_receipts。全部8配置先reserve，再run.py evaluate：2个新BTC原生策略先实际核算逐事件数量/成本/资金费/独立保证金，复用6个已有银行，各新父图按共同时间轴相加完整金额净值；逐一finish。audit.py独立重建，audit_forward.py核对原Float账户，不得重跑已有金融/账户窗口。registry_records.jsonl保存40条原字节事件；数据/源码/旧账户SHA见code_binding_before_evaluation.json；实际HTTP成功/失败见raw_evidence_index.json和read_failures.json。

实际阶段命令（均固定workdir，时间和原始stdout/stderr见对应command_receipts；失败初次调用原样保留，不作为金融重跑）：

- 2026-12-01T21:04:53.053832+00:00 → 2026-12-01T21:04:53.188962+00:00，exit=1，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py prepare
- 2026-12-01T21:05:34.529278+00:00 → 2026-12-01T21:05:46.517148+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py prepare
- 2026-12-01T21:05:46.517631+00:00 → 2026-12-01T21:05:50.603806+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py freeze
- 2026-12-01T21:05:50.604278+00:00 → 2026-12-01T21:05:51.171266+00:00，exit=1，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py units_bound
- 2026-12-01T21:06:34.270240+00:00 → 2026-12-01T21:06:35.356728+00:00，exit=1，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py units_bound
- 2026-12-01T21:07:35.796814+00:00 → 2026-12-01T21:07:38.052013+00:00，exit=1，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py units_bound
- 2026-12-01T21:09:17.763489+00:00 → 2026-12-01T21:09:19.980969+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py units_bound
- 2026-12-01T21:09:19.981687+00:00 → 2026-12-01T21:09:20.336670+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py calendar_green
- 2026-12-01T21:09:20.337068+00:00 → 2026-12-01T21:09:23.520182+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py future_lookup
- 2026-12-01T21:09:23.520615+00:00 → 2026-12-01T21:09:27.247158+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py bind
- 2026-12-01T21:09:51.159308+00:00 → 2026-12-01T21:10:32.615611+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py reserve
- 2026-12-01T21:10:32.616136+00:00 → 2026-12-01T21:10:41.919240+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py evaluate
- 2026-12-01T21:10:41.933569+00:00 → 2026-12-01T21:10:59.972237+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py audit
- 2026-12-01T21:10:59.972722+00:00 → 2026-12-01T21:11:03.404801+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py exports
- 2026-12-01T21:11:03.405308+00:00 → 2026-12-01T21:11:46.106670+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py finish
- 2026-12-01T21:11:46.107183+00:00 → 2026-12-01T21:11:46.711843+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py parameter_alias_review
- 2026-12-01T21:11:46.712679+00:00 → 2026-12-01T21:11:47.765169+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py older_grid_paths
- 2026-12-01T21:11:47.765740+00:00 → 2026-12-01T21:11:48.043412+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py saved_sensitivity
- 2026-12-01T21:11:48.043992+00:00 → 2026-12-01T21:11:49.353525+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py review
- 2026-12-01T21:11:49.354109+00:00 → 2026-12-01T21:15:08.594274+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py l4
- 2026-12-01T21:15:08.594911+00:00 → 2026-12-01T21:17:51.928821+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py fewm
- 2026-12-01T21:17:51.929463+00:00 → 2026-12-01T21:20:47.426461+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py candidate
- 2026-12-01T21:20:47.427132+00:00 → 2026-12-01T21:21:35.035201+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py forward
- 2026-12-01T21:21:35.079571+00:00 → 2026-12-01T21:21:35.406144+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py retain
- 2026-12-01T21:21:35.406853+00:00 → 2026-12-01T21:21:55.136375+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py archive
- 2026-12-01T21:21:55.137105+00:00 → 2026-12-01T21:21:56.314444+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py registry
- 2026-12-01T21:21:56.315179+00:00 → 2026-12-01T21:22:15.394633+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py collect
- 2026-12-01T21:22:15.395372+00:00 → 2026-12-01T21:22:15.706926+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py transport
- 2026-12-01T21:22:15.707683+00:00 → 2026-12-01T21:22:16.506549+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py final_review
- 2026-12-01T21:22:16.507278+00:00 → 2026-12-01T21:24:30.151135+00:00，exit=0，/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T205448Z/commands.py checks

`report.json`首次完成SHA256：047a70c6bc0f9e3361c7612f6527ec1c94527f4b01a73182369558960bb876a8；SMA首次完成SHA256：ce5fec5bbbe7ccb991d786f1f59931022799e7d3529334e85def266785bbb8ce。先只读审计既有证据；同一真实配置/截止已finish，不再次运行金融或观察窗口。

最后实际运行的只读系统监控命令（同一FLOCK）：

- 2026-12-01T21:25:42.934951+00:00 → 2026-12-01T21:26:21.382081+00:00，exit=0，python3 -B research/monitor/snapshot.py
- 2026-12-01T21:26:21.382279+00:00 → 2026-12-01T21:27:08.703390+00:00，exit=0，python3 -B checks/monitor_snapshot.py

归档失败命令的原始日志定位与SHA见pre_reserve_failure_log_map.json；完整失败回执原字节不改。
