"""Bind complete sources/spec/data/accounts before every current reserve."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');assert rd(R/'signal_primitive_verification.json')['passed']
for z in batch:assert reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint'] and z['fingerprint'] not in rs
account=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==v for k,v in account['sources_sha256'].items())
imm={rel(R/n):sha(R/n) for n in ['startup.json','startup_remote_retry_evidence.json','context.json','plan.json','spec.json','batch.json','research_design.json','source_adaptation.json','source_copy_inventory.json','account_windows.json','original_accounts_binding.json','signal_inventory.json','holding_inventory.json','fewm_completed_fold_audit_plan.json','candidate_completed_fold_audit_plan.json','l4h02_completed_fold_audit_plan.json','SMA_full90_prebinding.json','sma65_prebinding_manifest.json','SMA_daily_kernel_identity.json','SMA_full90_prefix_verification.json','full90_reuse_admission.json','all_actual_funding_prebinding.json','registry_archive_plan.json','signal_primitive_verification.json','trend_horizon_admission.json','ETH_horizon_domain_verification.json','prior_Dec8_00_first_GET_provenance.json','current_Dec8_00_pre_reserve_admission.json','current_Dec8_08_pre_reserve_admission.json','current_Dec8_16_pre_reserve_admission.json','prior_Dec8_16_first_GET_provenance.json','prior_Dec8_08_first_GET_provenance.json','current_Dec8_08_pre_reserve_admission.json','current_Dec8_16_pre_reserve_admission.json','prior_Dec8_16_first_GET_provenance.json','prior_Dec8_08_first_GET_provenance.json','execution_plan.md','prior_confirmation_surface_reference.json','round_work_plan.json','prior_Dec7_08_first_GET_provenance.json','current_Dec7_16_pre_reserve_source_admission.json','prior_Dec7_16_first_GET_provenance.json','pre_reserve_domain_and_calendar_admission.json','prior_Dec7_00_first_GET_provenance.json','batch_admission_plan.json','novelty_admission_preselection.json','prebind_prior_corrections.json','prebind_current47_source_transition.json','prebind_fixes_procedure.py.txt','previous_BTC_H03_controls.json','official_browser_source.json','confirmation_path_procedure.py.txt']};imm.update(account['sources_sha256'])
imm.update({rel(q):sha(q) for q in (R/'next_SMA_mark_only_templates').glob('*.txt')})
priorH=rd(R/'previous_BTC_H03_controls.json')
for z in priorH['controls']:
 for k in ['spec','archive','report']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
P=ROOT/'research/experiments/20261209T130749Z'
for path,h in rd(P/'code_binding_before_evaluation.json')['immutable_source_sha256'].items():assert sha(ROOT/path)==h;imm[path]=h
for z in batch:imm[z['spec']]=sha(ROOT/z['spec'])
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available'] and rs[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for a,xs in p['data']['assets'].items():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];imm[z['path']]=z['sha256']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(f):sha(f) for f in R.glob('*.py')},'immutable_source_sha256':imm,'new_native_models':p['expected_counts']['new_native'],'new_parent_models':p['expected_counts']['new_parents'],'before_any_current_reserve':True,'no_financial_or_account_calculations_yet':True,'bound_first_actual_source_count':47,'all_transitive_previous_policy_inputs_reverified':True});print('PASS all sources/specs/data/full87/accounts bound before reserve')
