固定目录 /home/desktop/Documents/Codex/EquiTide；解释器 /home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B。实际命令及UTC/退出码见command_receipts。全部8配置先reserve，再run.py evaluate：2个新BTC原生策略先实际核算逐事件数量/成本/资金费/独立保证金，复用6个已有银行，各新父图按共同时间轴相加完整金额净值；逐一finish。audit.py独立重建，audit_forward.py核对原Float账户，不得重跑已有金融/账户窗口。registry_records.jsonl保存40条原字节事件；数据/源码/旧账户SHA见code_binding_before_evaluation.json；实际HTTP成功/失败见raw_evidence_index.json和read_failures.json。

以下为真实执行入口，UTC/退出码和stdout/stderr见command_receipts；已有真实结果只读，不能再次evaluate：
```bash
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py prepare  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py freeze  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py units_bound  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py calendar_green  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py future_lookup  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py bind  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py reserve  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py evaluate  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py audit  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py exports  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py finish  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py parameter_alias_review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py older_grid_paths  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py saved_sensitivity  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py l4  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py fewm  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py candidate  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py forward  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py retain  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py archive  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py registry  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py collect  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py transport  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py final_review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/commands.py checks  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/bootstrap.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/domain_primitives.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T165350Z/final_handoff_note.py  # actual exit 0
```
逐配置真实reserve/finish命令、spec与fingerprint见reserve_batches/batch_000.json、finish_batches/batch_000.json；12个原账户新窗口登记见各自收据。预期工程Red原命令/退出1与Green0见primitive_pre_admission_red.json及command_receipts/domain_green.json。新只读路径schema检查是units_bound正式命令之一，源码在当前金融结果之前绑定；没有事后诊断helper替换。
