"""Bind cached real study data and blocked original authorities before any actual calculation or reservation."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl')
assert rd(R/'signal_primitive_verification.json')['passed'] and len(list(R.glob('*.py')))==42 and rd(R/'blocked_accounts_report.json')['result_available']is False
assert all(reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint'] and (z['fingerprint']not in rs or (not rs[z['fingerprint']].get('result_available')and rs[z['fingerprint']]['status']in ['blocked','abandoned']))for z in batch)
account=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==h for k,h in account['sources_sha256'].items())
imm={rel(f):sha(f)for f in R.rglob('*')if f.is_file()and f.suffix in ['.json','.gz']and 'command_receipts'not in f.parts};imm.update(account['sources_sha256'])
for row in [*batch,*rd(R/'blocked_account_batch.json')]:imm[row['spec']]=sha(ROOT/row['spec'])
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available']and rs[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','archive','report']:assert sha(ROOT/z[k])==z[k+'_sha256'];imm[z[k]]=z[k+'_sha256']
for xs in p['data']['assets'].values():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];imm[z['path']]=z['sha256']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(f):sha(f)for f in R.glob('*.py')},'immutable_source_sha256':imm,'before_any_current_reserve':True,'new_native_models':p['expected_counts']['new_native'],'new_parent_models':p['expected_counts']['new_parents'],'original_accounts_blocked_and_no_current_market_data_or_advance_claim':True,'no_current_funding_source68_admission':True,'no_strategy_or_account_calculations_yet':True});print('PASS42 sources,real cached inputs,exact specs and12 blocked original windows bound before reserve')
