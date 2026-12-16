"""Freeze actual source/spec/data/account inputs before current reservations."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');assert rd(R/'signal_primitive_verification.json')['passed'] and rd(R/'trend_horizon_admission.json')['passed'];assert all(reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint'] and (z['fingerprint'] not in rs or (not rs[z['fingerprint']].get('result_available') and rs[z['fingerprint']]['status'] in ['blocked','abandoned'])) for z in batch);account=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==v for k,v in account['sources_sha256'].items());_excluded={'prior_implementation_lessons.json','administrative_source_preparation.py.txt'};imm={rel(f):sha(f) for f in R.rglob('*') if f.is_file() and f.suffix in ['.json','.gz'] and 'command_receipts' not in f.parts and f.name not in _excluded};imm.update(account['sources_sha256']);P=ROOT/'research/experiments/20261216T004356Z'
_adopt=rd(R/'inherited_admin_note_version_adoption.json')['adoptions']
for path,h in rd(P/'code_binding_before_evaluation.json')['immutable_source_sha256'].items():
 if path in _adopt:assert h==_adopt[path]['bound_before_sha256'];h=_adopt[path]['actual_after_sha256']
 assert sha(ROOT/path)==h;imm[path]=h
for z in [*rd(R/'previous_ETH_reference_controls.json')['controls'],*rd(R/'previous_same_H_both_sides_controls.json')['controls']]:
 for k in ['spec','archive','report']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for z in batch:imm[z['spec']]=sha(ROOT/z['spec'])
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available'] and rs[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for a,xs in p['data']['assets'].items():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];imm[z['path']]=z['sha256']
assert len(list(R.glob('*.py')))==42;put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(f):sha(f) for f in R.glob('*.py')},'immutable_source_sha256':imm,'new_native_models':p['expected_counts']['new_native'],'new_parent_models':p['expected_counts']['new_parents'],'before_any_current_reserve':True,'no_financial_or_account_calculations_yet':True,'prior_original_states_protected':True,'fresh_account_inputs_bound':False,'three_perp_account_observations_blocked':True,'SMA_original_real97_ready':True,'historical_scope_exception_sha256':sha(R/'historical_scope_exception.json')});print('PASS all42 historical sources/spec/data and prior protected account states bound before reserve; current account inputs explicitly unavailable')
