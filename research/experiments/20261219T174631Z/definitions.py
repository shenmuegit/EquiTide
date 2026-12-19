"""Bind BTC native specs, source code, and actual data hashes before any reserve."""
import json
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl')
assert rd(R/'input_preflight.json')['passed'] and rd(R/'parameter_identity_verification.json')['passed']
assert len(batch)==p['expected_counts']['new_native']==6 and all(z['scope']=='native' for z in batch)
for z in batch:
 sp=rd(ROOT/z['spec']);assert reg.fingerprint(sp)==z['fingerprint'];assert z['fingerprint'] not in records or(not records[z['fingerprint']].get('result_available') and records[z['fingerprint']]['status']in['blocked','abandoned'])
immutable={}
for f in R.rglob('*'):
 if f.is_file() and f.suffix in ['.json','.gz','.md','.py','.csv'] and f.name!='code_binding_before_evaluation.json' and 'reserve_receipts.json' not in f.name:immutable[rel(f)]=sha(f)
for z in batch:immutable[z['spec']]=sha(ROOT/z['spec'])
for fp,z in p['read_only_references'].items():
 assert records[fp]['result_available'] and records[fp]['report_sha256']==z['report_sha256']
 for k in ['spec','archive','report']:assert sha(ROOT/z[k])==z[k+'_sha256'];immutable[z[k]]=z[k+'_sha256']
for assets in p['data']['assets'].values():
 for z in assets:assert sha(ROOT/z['path'])==z['sha256'];immutable[z['path']]=z['sha256']
for q in ['research/paper10/top10/plan.json','research/paper10/top10/state.json','research/automation/candidate_forward_latest.json','research/automation/l4h02_forward_latest.json','research/automation/fewm_forward_latest.json']:
 assert (ROOT/q).is_file();immutable[q]=sha(ROOT/q)
sources=['common.py','core391_tail_safe.py','engine.py','engine_extended.py','market.py','recent.py','audit_native.py','audit_helpers_complete.py','build_btc_volcap.py','pre_reserve_check.py','parameter_identity_check.py','reserve_btc_volcap.py','definitions.py','btc_volcap_run.py','audit_btc_volcap.py','checks.py']
put(R/'code_binding_before_evaluation.json',{'recorded_utc':now(),'source_sha256':{rel(R/n):sha(R/n)for n in sources},'immutable_source_sha256':immutable,'pre_reserve_registry_sha256':sha(ROOT/'research/automation/registry.jsonl'),'before_any_current_reserve_or_calculation':True,'new_native_configs':len(batch),'new_parent_configs':0,'fixed_native_capital_usdt':3750,'fixed_native_entry_notional_usdt':875,'no_account_or_signal_calculations':True,'selection_uses_current_performance':False});print('PASS bound',len(sources),'source files and',len(immutable),'immutable inputs;6 native specs,0 calculations')
