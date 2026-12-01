固定目录 /home/desktop/Documents/Codex/EquiTide；解释器 /home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B。实际命令及UTC/退出码见command_receipts。全部8配置先reserve，再run.py evaluate：2个新BTC原生策略先实际核算逐事件数量/成本/资金费/独立保证金，复用6个已有银行，各新父图按共同时间轴相加完整金额净值；逐一finish。audit.py独立重建，audit_forward.py核对原Float账户，不得重跑已有金融/账户窗口。registry_records.jsonl保存40条原字节事件；数据/源码/旧账户SHA见code_binding_before_evaluation.json；实际HTTP成功/失败见raw_evidence_index.json和read_failures.json。

以下为真实执行入口，完整UTC、退出码、stdout/stderr见command_receipts；已有真实结果只读，不能再次evaluate：
```bash
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py prepare  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py freeze  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py units_bound  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py calendar_green  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py future_lookup  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py bind  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py reserve  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py evaluate  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py audit  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py exports  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py finish  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py parameter_alias_review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py older_grid_paths  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py saved_sensitivity  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py l4  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py fewm  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py candidate  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py forward  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py retain  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py archive  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py registry  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py collect  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py transport  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py final_review  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/commands.py checks  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/bootstrap.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/domain_primitives.py  # actual exit 0
/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B /home/desktop/Documents/Codex/EquiTide/research/experiments/20261201T185417Z/final_handoff_note.py  # actual exit 0
```
逐配置实际reserve/finish、spec与fingerprint见reserve_batches/batch_000.json和finish_batches/batch_000.json；原账户各窗口登记见对应收据。预期工程Red原命令和退出1/Green0见primitive_pre_admission_red.json与command_receipts/domain_green.json。48份源码、跨月格式/日线、BTC/ETH字段检查在reserve之前绑定；当前未执行下一窗口观察、日线或资金费现金流。
