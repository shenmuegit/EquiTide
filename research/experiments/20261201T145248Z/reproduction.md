固定目录 /home/desktop/Documents/Codex/EquiTide；解释器 /home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B。实际命令及UTC/退出码见command_receipts。全部8配置先reserve，再run.py evaluate：2个新BTC原生策略先实际核算逐事件数量/成本/资金费/独立保证金，复用6个已有银行，各新父图按共同时间轴相加完整金额净值；逐一finish。audit.py独立重建，audit_forward.py核对原Float账户，不得重跑已有金融/账户窗口。registry_records.jsonl保存40条原字节事件；数据/源码/旧账户SHA见code_binding_before_evaluation.json；实际HTTP成功/失败见raw_evidence_index.json和read_failures.json。

实际只读恢复命令：/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B research/experiments/20261201T145248Z/readonly_older_grid_BTC_schema_recovery.py；以及同一解释器执行 post_evaluation_collect_recovery.py。两者均在金融结果完成后创建并另行绑定，前者仅比较已保存净值/账本，后者仅补缺失公共GET与原汇总元数据后缀；原失败退出码/日志/源码及恢复绑定见post_evaluation_recovery_index.json。不得用它们重算已完成金融或账户窗口。

真实执行入口（完整UTC、退出码与stdout/stderr见对应command_receipts；已有真实结果仅只读，不能再次evaluate）：
```bash
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py prepare  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py freeze  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py units_bound  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py calendar_green  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py future_lookup  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py bind  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py reserve  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py evaluate  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py audit  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py exports  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py finish  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py parameter_alias_review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py older_grid_paths  # actual exit 1
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py saved_sensitivity  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py l4  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py fewm  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py candidate  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py forward  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py retain  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py archive  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py registry  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py collect  # actual exit 1
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py transport  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py final_review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/commands.py checks  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/bootstrap.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/domain_primitives.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/readonly_older_grid_BTC_schema_recovery.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/post_evaluation_collect_recovery.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T145248Z/final_handoff_note.py  # actual exit 0
```
每个原始配置的实际 reserve/finish 命令、spec 和 fingerprint 见 reserve_batches/batch_000.json、finish_batches/batch_000.json；12个原账户观测命令在各自窗口的登记收据中。工程预期Red的原命令、退出1与Green0见primitive_pre_admission_red.json及command_receipts/domain_green.json。
