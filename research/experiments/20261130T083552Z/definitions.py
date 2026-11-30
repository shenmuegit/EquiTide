"""Bind complete source, specs, data and original accounts before current reservations."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');assert len(batch)==p['expected_counts']['new_configs'] and len(p['read_only_references'])==p['expected_counts']['read_only_unique_results']
for z in batch:assert reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint'] and z['fingerprint'] not in rs
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available'] and rs[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256']
for z in [rd(R/'sizing_primitive_verification.json'),rd(R/'boundary_unit_verification.json'),rd(R/'parent_primitive_verification.json')]:assert z['passed']
account=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==h for k,h in account['sources_sha256'].items())
imm={rel(R/n):sha(R/n) for n in ['startup.json','context.json','plan.json','spec.json','batch.json','account_windows.json','original_accounts_binding.json','research_design.json','next_direction_predeclaration.json','source_adaptation.json','candidate_completed_fold_audit_plan.json','registry_archive_plan.json','combination_prior_lookup.json','SMA_full81_prebinding.json','sma65_prebinding_manifest.json','SMA_markonly_kernel_identity.json','all_actual_funding_prebinding.json','sizing_primitive_verification.json','boundary_unit_verification.json','parent_primitive_verification.json','mark_input_verification.json','next_future_direction_predeclaration.json','future_native_definition_lookup.json']};imm.update({z['spec']:sha(ROOT/z['spec']) for z in batch});imm.update(account['sources_sha256'])
for a,xs in p['data']['assets'].items():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];imm[z['path']]=z['sha256']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(f):sha(f) for f in R.glob('*.py')},'immutable_source_sha256':imm,'new_native_models':2,'new_parent_models':p['expected_counts']['new_parents'],'before_any_current_reserve':True,'no_financial_or_account_calculations_yet':True,'all19_first_sources_bound':True});put(R/'definition_check.json',{'passed':True,'new_configs':len(batch),'new_native':2,'new_parents':p['expected_counts']['new_parents'],'read_only_actual_refs':len(p['read_only_references']),'complete_registry_and_parameter_graph_lookup':True});print('PASS source/spec/data/oldaccounts bound before anyreserve')
