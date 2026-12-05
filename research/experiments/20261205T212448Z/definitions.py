"""Bind complete code/spec/data/old-account inputs before any current reservation."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');assert len(batch)==22 and len(p['read_only_references'])==8
for z in batch:assert reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint'] and z['fingerprint'] not in rs
proofs=['sizing_primitive_verification.json','parent_primitive_verification.json','boundary_unit_verification.json','mark_input_verification.json','calendar_primitives_verification.json','next_SMA_contract_pre_reserve_verification.json','domain_primitives_verification.json','alias_schema_verification.json','metadata_label_verification.json','collector_event_scope_pre_reserve_verification.json','prebound_LF_input_verification.json']
for n in proofs:assert rd(R/n)['passed']
account=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==v for k,v in account['sources_sha256'].items())
imm={rel(R/n):sha(R/n) for n in ['startup.json','context.json','plan.json','spec.json','batch.json','research_design.json','source_adaptation.json','source_copy_inventory.json','account_windows.json','original_accounts_binding.json','initial_sizing_inventory.json','fewm_completed_fold_audit_plan.json','candidate_completed_fold_audit_plan.json','l4h02_completed_fold_audit_plan.json','legacy_readonly_parent_metadata_compatibility.json','SMA_full86_prebinding.json','sma65_prebinding_manifest.json','SMA_daily_kernel_identity.json','all_actual_funding_prebinding.json','registry_archive_plan.json','next_future_direction_predeclaration.json','pre_reserve_edit_attempts.json','startup_transport_record.json',*proofs]};imm.update(account['sources_sha256'])
P=ROOT/'research/experiments/20261205T192320Z';prior=rd(P/'code_binding_before_evaluation.json')
for path,h in prior['immutable_source_sha256'].items():assert sha(ROOT/path)==h,path;imm[path]=h
for z in batch:imm[z['spec']]=sha(ROOT/z['spec'])
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available'] and rs[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for a,xs in p['data']['assets'].items():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];imm[z['path']]=z['sha256']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(f):sha(f) for f in R.glob('*.py')},'immutable_source_sha256':imm,'new_native_models':7,'new_parent_models':15,'before_any_current_reserve':True,'no_financial_or_account_calculations_yet':True,'bound_first_actual_source_count':36,'all_transitive_previous_policy_inputs_reverified':True})
put(R/'definition_check.json',{'passed':True,'new_configs':22,'new_native':7,'new_parents':15,'read_only_actual_refs':8,'complete_registry_and_actual_size_lookup':True})
print('PASS complete source/spec/market/accounts/transitive inputs bound before reserve')
