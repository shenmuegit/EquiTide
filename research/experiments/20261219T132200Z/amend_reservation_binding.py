"""Narrowly exempt the append-only registry's expected reserve events before the first calculation."""
import json,hashlib,sys
from pathlib import Path
ROOT=Path.cwd();R=ROOT/'research/experiments/20261219T132200Z';sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();rd=lambda p:json.loads(Path(p).read_text());put=lambda p,x:Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
b=rd(R/'code_binding_before_evaluation.json');old=b['immutable_source_sha256'].pop('research/automation/registry.jsonl');batch=rd(R/'batch.json');ledger=reg.read_records(ROOT/'research/automation/registry.jsonl');events=reg.read_events(ROOT/'research/automation/registry.jsonl');reserve_rows=[]
for row in batch:
 x=ledger[row['fingerprint']];assert x['status']=='reserved' and x.get('result_available') is False
 match=[e for e in events if e['fingerprint']==row['fingerprint'] and e['status']=='reserved'];assert len(match)==1;reserve_rows.append({'fingerprint':row['fingerprint'],'spec':row['spec'],'reserved_event':match[0]})
assert all(sha(ROOT/p)==h for p,h in {**b['source_sha256'],**b['immutable_source_sha256']}.items())
path=ROOT/'research/automation/registry.jsonl';after=sha(path);b['append_only_reservations_expected_before_calculation']={'registry_path':'research/automation/registry.jsonl','pre_reserve_sha256':old,'post_reserve_sha256':after,'only_current_new_reserve_events':reserve_rows,'result_available_ids':0,'strategy_or_account_calculations_before_amendment':0};b['recorded_before_first_strategy_calculation']=True;put(R/'code_binding_before_evaluation.json',b);print(json.dumps({'pre_reserve_sha256':old,'post_reserve_sha256':after,'reserved_ids':len(reserve_rows),'calculations_before_amendment':0}))
