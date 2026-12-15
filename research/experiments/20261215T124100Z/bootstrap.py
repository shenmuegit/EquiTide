"""Read complete repository context and prepare only this round's evidence."""
import gzip,hashlib,importlib.util,json,subprocess,sys,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rel=lambda p:str(p.relative_to(ROOT))
put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
assert subprocess.check_output(['git','rev-parse','--show-toplevel'],cwd=ROOT,text=True).strip()==str(ROOT)
assert subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()=='main'
assert subprocess.check_output(['git','rev-parse','origin/main'],cwd=ROOT,text=True).strip()==head
prior=json.loads((ROOT/'research/experiments/20261215T103929Z/context.json').read_text())
events=reg.read_events(ROOT/'research/automation/registry.jsonl');records=reg.read_records(ROOT/'research/automation/registry.jsonl')
conclusions=[]
for p in sorted((ROOT/'research/experiments').glob('*/result.md')):
 if p.parent==R:continue
 text=p.read_text();conclusions.append({'path':rel(p),'bytes':p.stat().st_size,'sha256':sha(p),'paragraphs':len(text.split('\n\n')),'conclusion':text[:450]})
extra=[]
paths=[ROOT/'research/automation/publication_receipts/20261118T122939Z_runtime_note_erratum.json',ROOT/'research/automation/publication_receipts/20261118T122939Z_runtime_note_erratum.md',ROOT/'research/experiments/20261115T200222Z/signal_description_erratum.json',ROOT/'research/experiments/20261115T200222Z/signal_description_erratum.md',ROOT/'AGENTS.md',ROOT/'research/automation/task.md',ROOT/'research/automation/README.md',ROOT/'research/monitor/README.md',*[ROOT/'research/experiments/20261205T172120Z'/n for n in ['report.json','forward_report.json','forward_state.json','next_research_state.json','trial_counts.json']],ROOT/'research/automation/publication_receipts/20261114T175537Z_postrelease_path.json',ROOT/'research/automation/publication_receipts/20261114T115333Z_postrelease_count.json',ROOT/'research/experiments/20261113T174515Z/transport_count_erratum.json',ROOT/'research/experiments/20261113T174515Z/transport_count_erratum.md',*[ROOT/f'.agents/skills/{s}/SKILL.md' for s in ['walk-forward-validation','ml4t-sensitivity-analysis','ml4t-transaction-costs']],*sorted((ROOT/'checks').glob('*oos.py')),*sorted((ROOT/'freqtrade_trial/results').glob('*.json'))]
paths += [ROOT/'research/automation/publication_receipts'/('20261202T125834Z_broker_release143'+s) for s in ['.json','.md','_postrelease.py.txt']]
paths += [ROOT/'research/experiments/20261202T190034Z'/n for n in ['execution_lock_interruption.json','post_evaluation_lock_rebinding_binding.json','post_evaluation_lock_rebinding_verification.json','readonly_alias_count_correction.json','administrative_binding_scope_note.json']]
paths += [ROOT/'research/experiments/20261202T210110Z'/n for n in ['prior_boundary_negative_scope_note.json','funding_boundary_red.json','funding_boundary_red.log','saved_alias_count_verification.json','next_round_account_rebinding_requirements.json']]
paths += list((ROOT/'research/experiments/20261202T230211Z/pre_reserve_failures').glob('*'))+list((ROOT/'research/experiments/20261202T230211Z/post_evaluation_failures').glob('*'))
paths += [ROOT/'research/experiments/20261203T010409Z'/n for n in ['primary_source_access_scope_note.json','final_documentation_verification.json','next_round_account_rebinding_requirements.json']]
paths += [ROOT/'research/experiments/20261203T030415Z'/n for n in ['next_cap_admission_requirements.json','prior_postrelease_transport_commands.json','prior_postrelease_transport_recovery.json','next_round_account_rebinding_requirements.json']]
paths += [ROOT/'research/experiments/20261203T050516Z'/n for n in ['next_cap_admission_requirements.json','current_cap_admission_resolution.json','pre_reserve_recovery_verification.json','transport_receipt_scope_note.json','zero_activity_native_verification.json','next_round_account_rebinding_requirements.json']] + list((ROOT/'research/experiments/20261203T050516Z/pre_reserve_failures').glob('*'))
paths += [ROOT/'research/experiments/20261203T110750Z'/n for n in ['next_cap_admission_requirements.json','current_cap_admission_resolution.json','zero_activity_native_verification.json','next_round_account_rebinding_requirements.json','final_documentation_verification.json','readonly_handoff_evidence.py.txt']]
paths += list((ROOT/'research/experiments/20261203T090644Z/pre_reserve_failures').glob('*')) + [ROOT/'research/experiments/20261203T090644Z/transport_receipt_scope_note.json']
paths += [ROOT/'research/experiments/20261203T110750Z'/n for n in ['execution_interruption.json','next_first_source_count_transition.json']] + list((ROOT/'research/experiments/20261203T110750Z/execution_interruption').rglob('*'))
paths += [ROOT/'research/experiments/20261203T130751Z'/n for n in ['direction_exhaustion_note.json','source_count_metadata_recovery.json','next_first_source_count_transition.json','next_round_account_rebinding_requirements.json','transport_receipt_scope_note.json']] + list((ROOT/'research/experiments/20261203T130751Z/readonly_metadata_recovery').rglob('*')) + list((ROOT/'research/experiments/20261203T130751Z/pre_reserve_failures').rglob('*'))
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['current_hypothesis_interpretation.json','next_confirmation_admission_requirements.json','next_first_source_count_transition.json','next_round_account_rebinding_requirements.json','transport_receipt_scope_note.json','source_count_guard_before_reserve.json','final_documentation_verification.json']] + list((ROOT/'research/experiments/20261205T172120Z/pre_reserve_failures').rglob('*'))
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['current_hypothesis_interpretation.json','next_confirmation_admission_requirements.json','next_first_source_count_transition.json','next_round_account_rebinding_requirements.json','source_count_guard_before_reserve.json','final_documentation_verification.json']] + list((ROOT/'research/experiments/20261205T172120Z/pre_reserve_failures').rglob('*'))
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['lookup_axis_metadata_erratum.json','next_round_research_definition_metadata_requirements.json','combination_prior_lookup_corrected_axis_view.json','readonly_lookup_label_erratum_procedure.py.txt','transport_receipt_scope_note.json','next_round_account_rebinding_requirements.json','current_hypothesis_interpretation.json']] + list((ROOT/'research/experiments/20261205T172120Z/pre_reserve_failures').rglob('*'))
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['current_hypothesis_interpretation.json','next_confirmation_admission_requirements.json','next_round_account_rebinding_requirements.json','next_round_research_definition_metadata_requirements.json','final_documentation_verification.json','lookup_axis_labels_before_reserve.json']] + list((ROOT/'research/experiments/20261205T172120Z/pre_reserve_failures').rglob('*'))
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['startup_session_metadata_erratum.json','current_hypothesis_interpretation.json','next_round_account_rebinding_requirements.json','next_round_research_definition_metadata_requirements.json','next_confirmation_admission_requirements.json','final_documentation_verification.json']]
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['current_hypothesis_interpretation.json','next_round_account_rebinding_requirements.json','next_round_research_definition_metadata_requirements.json','next_confirmation_admission_requirements.json','pre_reserve_recovery_verification.json','exports/legacy_control_metadata_note.json','final_documentation_verification.json','prepare_summary_label_scope_note.json']] + list((ROOT/'research/experiments/20261205T172120Z/pre_reserve_failures').rglob('*'))
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['current_hypothesis_interpretation.json','next_round_account_rebinding_requirements.json','next_round_research_definition_metadata_requirements.json','declaration_redundant_metadata_resolution.json','next_future_direction_predeclaration_readonly_metadata_view.json','readonly_definition_metadata_handoff_verification.json','final_documentation_verification.json','next_first_source_count_transition.json']]
paths += [p for folder in ['pre_reserve_failures','post_evaluation_failures'] for p in (ROOT/'research/experiments/20261205T172120Z'/folder).rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.log','.py']]
paths += [p for round in ['20261204T051501Z','20261204T071432Z','20261205T172120Z'] for p in (ROOT/'research/experiments'/round).rglob('*') if p.is_file() and (p.parent.name in ['pre_reserve_failures','post_evaluation_failures'] or p.name in ['next_round_account_rebinding_requirements.json','next_round_research_definition_metadata_requirements.json','current_hypothesis_interpretation.json','pre_reserve_recovery_verification.json','transport_receipt_scope_note.json']) and p.suffix in ['.json','.md','.txt','.log','.py']]
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['prior_declaration_basis_erratum.json','next_round_account_rebinding_requirements.json','next_first_source_count_transition.json','next_round_research_definition_metadata_requirements.json','current_hypothesis_interpretation.json','next_funding_handoff_verification.json']]
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['execution_lock_interruption.json','registry_append_recovery_verification.json','post_evaluation_lock_rebinding_binding.json','post_evaluation_lock_rebinding_verification.json','recovery_integrity_initial_procedure.py.txt','administrative_lock_rebinding_procedure.py.txt','next_round_account_rebinding_requirements.json']]
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['workflow_transport_recovery_verification.json','native_workflow_completion_scope.json','readonly_collect_transport_retry_binding.json','next_funding_first_GET_provenance.json','research_design_warmup_metadata_erratum.json','older_named_grid_scope_note.json','next_round_account_rebinding_requirements.json','pre_reserve_recovery_verification.json']]
paths += [p for folder in ['pre_reserve_failures','post_evaluation_failures'] for p in (ROOT/'research/experiments/20261205T172120Z'/folder).rglob('*') if p.is_file()]
paths += [ROOT/'research/experiments/20261204T171709Z'/n for n in ['execution_lock_interruption.json','registry_append_recovery_verification.json','post_evaluation_lock_rebinding_binding.json','post_evaluation_lock_rebinding_verification.json','recovery_integrity_initial_procedure.py.txt','administrative_lock_rebinding_procedure.py.txt']]
paths += [ROOT/'research/experiments/20261205T172120Z'/n for n in ['next_round_account_rebinding_requirements.json','next_SMA_contract_pre_reserve_verification.json','cross_midnight_pre_reserve_adaptation.json','cross_midnight_metadata_procedure.py.txt','pre_reserve_administrative_read_failures.json','current_hypothesis_interpretation.json','next_confirmation_admission_requirements.json']]
paths += [p for p in (ROOT/'research/experiments/20261205T172120Z/pre_reserve_metadata_corrections').rglob('*') if p.is_file()]
paths += [p for p in (ROOT/'research/experiments/20261205T192320Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261205T212448Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261205T232548Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T012626Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T042343Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T062613Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T082843Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T102609Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T122614Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T143144Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T163144Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T183509Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T203709Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261206T223639Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T003340Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T023540Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T043945Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T063415Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T084345Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T104114Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T124345Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T144545Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T164046Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T184641Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T204611Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261207T224441Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T004439Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T024209Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T044946Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T065212Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T085017Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T105410Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T125417Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T145847Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log']]
paths += [p for p in (ROOT/'research/experiments/20261208T165817Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261208T172220Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261208T185342Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261208T205414Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261208T225341Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261209T010245Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261209T030245Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261209T050048Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261209T070048Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T070048Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T085649Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T085649Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T110349Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T110349Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T130749Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T130749Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T150648Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T150648Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T170912Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T170912Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T190614Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T190614Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T211046Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T211046Z*'))
paths += [p for p in (ROOT/'research/experiments/20261209T231318Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T010943Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T031720Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T051250Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T071950Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T091550Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T111615Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T131551Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T152321Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T171851Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T191916Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T212546Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261210T232950Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T012816Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T032822Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T052622Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T072722Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T092922Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T112752Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T133322Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T153623Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T173953Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T193848Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T213818Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261211T234220Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T014022Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T033922Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T054654Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T074223Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T094752Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T114954Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T134723Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T154524Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T175225Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T195450Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T215550Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261212T235050Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T015950Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T035955Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T060324Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T080756Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T100626Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T121026Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T141156Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T161226Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T181426Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T201051Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261213T221851Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T001355Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T021557Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T041550Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T061651Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T081427Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T102156Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T121858Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T142628Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T162458Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T183023Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T203123Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261214T223353Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261215T002856Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261215T023529Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261215T043657Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261215T064059Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261215T083859Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
paths += [p for p in (ROOT/'research/experiments/20261215T103929Z').rglob('*') if p.is_file() and p.suffix in ['.json','.md','.txt','.py','.log','.jsonl']]
for p in paths:
 if not p.is_file():continue
 raw=p.read_bytes();decoded=gzip.decompress(raw) if p.suffix=='.gz' else raw;content=decoded.decode('utf-8')
 if p.suffix=='.json' or p.name.endswith('.json.gz'):json.loads(content)
 extra.append({'path':rel(p),'bytes':p.stat().st_size,'sha256':sha(p),'decoded_bytes':len(decoded),'decoded_sha256':hashlib.sha256(decoded).hexdigest(),'gzip_decoded_before_UTF8':p.suffix=='.gz'})
zpath=ROOT/'freqtrade_trial/results/backtest-result-2026-09-29_02-15-46.zip'
with zipfile.ZipFile(zpath) as z:
 zipped=[{'member':n,'sha256':hashlib.sha256(z.read(n)).hexdigest(),'bytes':len(z.read(n))} for n in z.namelist()]
for fp,e in prior['initial_16_actual_evidence'].items():
 rec=records[fp]
 if e.get('result_available'):
  assert rec['result_available'] is True and rec['report_sha256']==e['report_sha256'] and sha(ROOT/e['report'])==e['report_sha256']
 else:
  assert rec['status']=='legacy-tested'
  for ev in e['actual_original_evidence']:assert sha(ROOT/ev['path'])==ev['sha256']
assert len(prior['initial_16_actual_evidence'])==16
protected_paths=[ROOT/p for p in subprocess.check_output(['git','ls-files','research/paper10'],cwd=ROOT,text=True).splitlines()]
protected_paths += [ROOT/f'research/experiments/{s}/{f}' for s,fs in [('20261026T170839Z',['report.json','forward_report.json','forward_state.json','next_research_state.json','plan.json','run.py']),('20261025T125437Z',['report.json','plan.json','engine.py','verification.json']),('20261025T065405Z',['report.json','plan.json','engine.py']),('20261024T184829Z',['report.json','plan.json']),('20261024T164729Z',['report.json','plan.json','engine.py']),('20261024T144658Z',['report.json','plan.json']),('20261024T124528Z',['report.json','plan.json']),('20261024T104557Z',['report.json','plan.json']),('20261024T084457Z',['report.json','plan.json']),('20261001T113250Z',['forward_plan.json'])] for f in fs]
protected_paths += [ROOT/'research/experiments/20261026T070542Z'/p for p in ['plan_corrected.json','candidate_validation.json','invalid_spec_report.json','data_manifest.json']]
protected_paths += [ROOT/'research/experiments/20261026T090537Z'/p for p in ['candidate_prospective_plan.json','data_manifest.json','candidate_validation.json']]
protected_paths += list((ROOT/'research/experiments/20261026T110637Z').glob('prospective*'))+[ROOT/'research/experiments/20261026T110637Z/observer_checks.json',ROOT/'research/experiments/20261026T110637Z/candidate_validation.json']
protected_paths += [ROOT/'research/experiments/20261026T130738Z'/p for p in ['data_manifest.json','candidate_validation.json','verification.json','plan.json','entry_threshold_comparison.json']]
protected_paths += [ROOT/'research/experiments/20261026T150838Z'/p for p in ['data_manifest.json','candidate_validation.json','verification.json','plan.json','lookback_comparison.json']]
protected_paths += [ROOT/'research/experiments/20261026T170839Z'/p for p in ['data_manifest.json','candidate_validation.json','verification.json','plan.json','joint_interaction_comparison.json']]
protected_paths += [ROOT/p for p in prior['account_hashes_before']]
protected_paths += [p for p in (ROOT/'research/experiments/20261207T204611Z').rglob('*') if p.is_file()]
protected_paths += [p for p in reg._ledger_paths(ROOT/'research/automation/registry.jsonl') if p.exists() and p!=ROOT/'research/automation/registry.jsonl']
protected_paths += [ROOT/p for p in subprocess.check_output(['git','ls-files','research/automation/publication_receipts'],cwd=ROOT,text=True).splitlines()]
protected_paths += [p for p in (ROOT/'research/experiments/20261207T224441Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T004439Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T024209Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T044946Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T065212Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T085017Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T105410Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T125417Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T145847Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T165817Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T172220Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T185342Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T205414Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261208T225341Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261209T010245Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261209T030245Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261209T050048Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261209T070048Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T070048Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T085649Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T085649Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T110349Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T110349Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T130749Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T130749Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T150648Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T150648Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T170912Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T170912Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T190614Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T190614Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T211046Z').rglob('*') if p.is_file()]
protected_paths += sorted((ROOT/'research/automation/publication_receipts').glob('20261209T211046Z*'))
protected_paths += [p for p in (ROOT/'research/experiments/20261209T231318Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T010943Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T031720Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T051250Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T071950Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T091550Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T111615Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T131551Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T152321Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T171851Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T191916Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T212546Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261210T232950Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T012816Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T032822Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T052622Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T072722Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T092922Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T112752Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T133322Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T153623Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T173953Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T193848Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T213818Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261211T234220Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T014022Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T033922Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T054654Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T074223Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T094752Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T114954Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T134723Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T154524Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T175225Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T195450Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T215550Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261212T235050Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T015950Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T035955Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T060324Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T080756Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T100626Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T121026Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T141156Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T161226Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T181426Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T201051Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261213T221851Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T001355Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T021557Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T041550Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T061651Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T081427Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T102156Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T121858Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T142628Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T162458Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T183023Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T203123Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261214T223353Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261215T002856Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261215T023529Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261215T043657Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261215T064059Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261215T083859Z').rglob('*') if p.is_file()]
protected_paths += [p for p in (ROOT/'research/experiments/20261215T103929Z').rglob('*') if p.is_file()]
protected={rel(p):sha(p) for p in protected_paths if p.is_file()}
canonical={reg.fingerprint(x['spec']) for x in records.values() if 'spec' in x and not (x['spec'].get('family')=='paper-live-portfolio-observation' or x['spec'].get('name','').startswith('forward_snapshot_') or 'observation_terminal_action' in x['spec'].get('parameters',{}))}
ctx={'registry_events':len(events),'registry_ids':len(records),'canonical_research_definitions_excluding_observations':len(canonical),'canonical_count_policy':'same is_observation predicate as readonly monitor; exclude paper observation and forward snapshot/terminal-action specs; canonical exact fingerprints kept','main_registry_sha256_before_reserve':sha(ROOT/'research/automation/registry.jsonl'),'ledger_fragments_before':{rel(p):sha(p) for p in reg._ledger_paths(ROOT/'research/automation/registry.jsonl') if p.exists()},'initial_16_missing_actual_results':0,'initial_16_actual_evidence':prior['initial_16_actual_evidence'],'initial_16_evidence_resolution':prior['initial_16_evidence_resolution'],'initial_16_original_ZIP_members':zipped,'prior_conclusions_read':conclusions,'additional_full_reads':extra,'account_hashes_before':protected,'reserved_other_owners':[{'fingerprint':fp,'owner':r.get('spec',{}).get('parameters',{}).get('owner_automation_id'),'name':r.get('spec',{}).get('name')} for fp,r in records.items() if r['status']=='reserved']}
put(R/'context.json',ctx)

print(json.dumps({'base':head,'events_read':len(events),'IDs':len(records),'conclusions_read':len(conclusions),'additional_full_reads':len(extra),'protected_files':len(protected),'reserved_other_owners':ctx['reserved_other_owners']},ensure_ascii=False),flush=True)
