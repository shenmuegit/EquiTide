"""Check complete requested next parameters against the full logical registry without evaluation."""
from common import *
d=json.loads((R/'next_future_direction_predeclaration.json').read_text());rs=reg.read_records(ROOT/'research/automation/registry.jsonl');rows=[]
for request in d['complete_native_requests']:
 q=request['complete_parameters'];matches=[]
 for fp,z in rs.items():
  old=z.get('spec',{});p=old.get('parameters',{})
  if old.get('universe')==request['universe'] and all(p.get(k)==q.get(k) for k in set(p)|set(q) if k not in ['persistence','prior_370day_source_fingerprint']):matches.append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False)})
 rows.append({'asset':request['asset'],'axis':request['axis'],'value':request['value'],'matching_definitions':matches,'active_or_actual_matches':[z for z in matches if z['result_available'] or z['status']=='reserved']})
put(R/'future_native_definition_lookup.json',{'passed':True,'recorded_utc':now(),'declaration_sha256':sha(R/'next_future_direction_predeclaration.json'),'complete_registry_IDs_read':len(rs),'rows':rows,'before_any_current_reserve_or_outcomes':True,'financial_or_account_or_policy_evaluations':0});print(json.dumps({'passed':True,'metadata_requests':len(rows),'existing_active_or_actual_matches':sum(len(z['active_or_actual_matches']) for z in rows),'financial_or_account_evaluations':0}))
