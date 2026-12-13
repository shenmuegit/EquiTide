"""Freeze actual source/spec/data/account inputs before current reservations."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');assert rd(R/'signal_primitive_verification.json')['passed'] and rd(R/'trend_horizon_admission.json')['passed'];assert all(reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint'] and (z['fingerprint'] not in rs or (not rs[z['fingerprint']].get('result_available') and rs[z['fingerprint']]['status'] in ['blocked','abandoned'])) for z in batch);account=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==v for k,v in account['sources_sha256'].items());imm={rel(f):sha(f) for f in R.rglob('*') if f.is_file() and f.suffix in ['.json','.gz','.txt','.md'] and 'command_receipts' not in f.parts};imm.update(account['sources_sha256']);P=ROOT/'research/experiments/20261213T035955Z'
for path,h in rd(P/'code_binding_before_evaluation.json')['immutable_source_sha256'].items():assert sha(ROOT/path)==h;imm[path]=h
for z in [*rd(R/'previous_ETH_reference_controls.json')['controls'],*rd(R/'previous_same_H_both_sides_controls.json')['controls']]:
 for k in ['spec','archive','report']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for z in batch:imm[z['spec']]=sha(ROOT/z['spec'])
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available'] and rs[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for a,xs in p['data']['assets'].items():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];imm[z['path']]=z['sha256']
assert len(list(R.glob('*.py')))==42;put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(f):sha(f) for f in R.glob('*.py')},'immutable_source_sha256':imm,'new_native_models':p['expected_counts']['new_native'],'new_parent_models':p['expected_counts']['new_parents'],'before_any_current_reserve':True,'no_financial_or_account_calculations_yet':True,'bound_first_actual_source_count':rd(R/'all_actual_funding_prebinding.json')['source_count'],'SMA_actual94_and_fresh_own_minute_packet_bound_before_all_reservations':True});print('PASS all42 sources/spec/data/real92fullSPOT/current frozen accounts bound before reserve')
