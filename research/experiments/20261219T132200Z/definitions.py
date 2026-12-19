"""Bind all new financial specs and source hashes before reserve or calculation."""
from common import *
rd=lambda p:json.loads(p.read_text())
p=rd(R/'plan.json');batch=rd(R/'batch.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl')
inv=rd(R/'signal_inventory.json');assert inv['passed'] and rd(R/'signal_primitive_verification.json')['passed']
assert p['expected_counts']['new_native']==0 and len(batch)==p['expected_counts']['new_configs']==p['expected_counts']['new_parents']
assert all(x['scope']=='parent' and x['raw_weights']==[1,1] for x in batch)
for z in batch:
 sp=rd(ROOT/z['spec']);assert reg.fingerprint(sp)==z['fingerprint']
 assert z['fingerprint'] not in rs or (not rs[z['fingerprint']].get('result_available') and rs[z['fingerprint']]['status'] in ['blocked','abandoned'])
 assert [c['weight'] for c in sp['components']]==[1,1]
assert all(sha(ROOT/k)==h for k,h in rd(R/'original_accounts_binding.json').get('sources_sha256',{}).items()) if (R/'original_accounts_binding.json').exists() else True
# Freeze immutable inputs and account pointers without running any model.
immutable={}
for f in R.rglob('*'):
 if f.is_file() and f.suffix in ['.json','.gz','.md','.py','.csv'] and 'command_receipts' not in f.parts and f.name!='code_binding_before_evaluation.json':immutable[rel(f)]=sha(f)
for z in batch:immutable[z['spec']]=sha(ROOT/z['spec'])
for fp,z in p['read_only_references'].items():
 assert rs[fp]['result_available'] and rs[fp]['report_sha256']==z['report_sha256']
 for key in ['spec','archive','report']:
  assert sha(ROOT/z[key])==z[key+'_sha256'];immutable[z[key]]=z[key+'_sha256']
for rows in p['data']['assets'].values():
 for z in rows:assert sha(ROOT/z['path'])==z['sha256'];immutable[z['path']]=z['sha256']
for q in ['research/automation/candidate_forward_latest.json','research/automation/l4h02_forward_latest.json','research/automation/fewm_forward_latest.json','research/automation/registry.jsonl','research/paper10/top10/state.json','research/paper10/top10/plan.json']:
 assert (ROOT/q).is_file();immutable[q]=sha(ROOT/q)
sources=['common.py','core391_tail_safe.py','engine.py','engine_extended.py','market.py','portfolio.py','recent.py','signal_inventory.py','freeze_signal.py','signal_units.py','definitions.py','run.py','audit.py','checks.py']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(R/x):sha(R/x) for x in sources},'immutable_source_sha256':immutable,'before_any_current_reserve':True,'new_native_models':0,'new_parent_models':len(batch),'read_only_reference_count':len(p['read_only_references']),'account_or_signal_calculations':0,'weights_unchanged':[1,1],'selection_uses_current_performance':False})
print(json.dumps({'bound_sources':len(sources),'immutable_inputs':len(immutable),'new_parent_specs':len(batch),'actual_evaluations':0}),flush=True)
