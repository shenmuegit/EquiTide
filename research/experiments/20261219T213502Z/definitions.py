"""Bind code and actual input hashes before reserving BTC V x exit-buffer configs."""
import json
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl');assert rd(R/'input_preflight.json')['passed']and rd(R/'parameter_identity_verification.json')['passed'];assert len(batch)==6 and p['expected_counts']['new_native']==6
for row in batch:
 spec=rd(ROOT/row['spec']);assert reg.fingerprint(spec)==row['fingerprint'] and row['fingerprint']not in records
immutable={}
for f in R.rglob('*'):
 if f.is_file()and f.suffix in['.json','.gz','.md','.py','.csv']and f.name!='code_binding_before_evaluation.json'and'command_receipts'not in f.parts:immutable[rel(f)]=sha(f)
for row in batch:immutable[row['spec']]=sha(ROOT/row['spec'])
for fp,z in p['read_only_references'].items():
 assert records[fp]['result_available']and records[fp]['report_sha256']==z['report_sha256']
 for key in ['spec','archive','report']:assert sha(ROOT/z[key])==z[key+'_sha256'];immutable[z[key]]=z[key+'_sha256']
for xs in p['data']['assets'].values():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];immutable[z['path']]=z['sha256']
for q in ['research/paper10/top10/plan.json','research/paper10/top10/state.json','research/automation/candidate_forward_latest.json','research/automation/l4h02_forward_latest.json','research/automation/fewm_forward_latest.json']:
 assert (ROOT/q).is_file();immutable[q]=sha(ROOT/q)
sources=['common.py','core391_tail_safe.py','engine.py','engine_extended.py','market.py','recent.py','audit_native.py','audit_helpers_complete.py','build_btc_exit_grid.py','pre_reserve_check.py','parameter_identity_check.py','reserve_btc_exit.py','definitions.py','btc_exit_run.py','audit_btc_exit.py','checks.py']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(R/n):sha(R/n)for n in sources},'immutable_source_sha256':immutable,'pre_reserve_registry_sha256':sha(ROOT/'research/automation/registry.jsonl'),'before_any_current_reserve_or_calculation':True,'new_native_configs':len(batch),'new_parent_configs':0,'BTC_capital_usdt':3750,'BTC_target_notional_usdt':875,'no_account_or_signal_calculations':True,'selection_uses_current_performance':False});print('PASS',len(sources),'source files and',len(immutable),'immutable inputs;6 specs,0 calculations')
