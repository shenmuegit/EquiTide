"""Keep actual successful and failed public GET bytes without new requests or account calls."""
import json
from common import *
rd=lambda p:json.loads(p.read_text());index=rd(R/'raw_evidence_index.json');rows=index['artifacts'];seen={z['original_path'] for z in rows};attempts=[];failed=[]
def visit(x,origin):
 if isinstance(x,list):
  for z in x:visit(z,origin)
 elif isinstance(x,dict):
  if 'http_status' in x and ('curl_exit_code' in x or 'exit_code' in x or 'transport' in x) and 'raw' in x:
   attempts.append({'receipt':origin,**x})
   if x['http_status']!=200 or x.get('curl_exit_code',x.get('exit_code',0)):failed.append({'receipt':origin,**x})
   path=ROOT/x['raw'];assert path.exists() and sha(path)==x['sha256']
   if x['raw'] not in seen:
    target=R/'retained_raw'/(x['sha256']+'.gz')
    if not target.exists():target.write_bytes(path.read_bytes())
    assert sha(target)==x['sha256'];rows.append({'original_path':x['raw'],'committed_copy':rel(target),'sha256':x['sha256'],'bytes':path.stat().st_size,'actual_attempt_evidence':True});seen.add(x['raw'])
  for z in x.values():
   if isinstance(z,(list,dict)):visit(z,origin)
for f in [*sorted(R.glob('*transport_attempts.json')),*[R/(a+'_observation/input_manifest.json') for a in ['l4h02','fewm','candidate']]]:visit(rd(f),rel(f))
index.update(artifacts=rows,distinct_copies=len({z['committed_copy'] for z in rows}),total_distinct_bytes=sum(f.stat().st_size for f in (R/'retained_raw').iterdir()),all_actual_failed_publicGET_bytes_retained=True);put(R/'raw_evidence_index.json',index)
unique={(z['raw'],z.get('started_utc'),z.get('url')):z for z in attempts if R.name in z['raw']};attempts=list(unique.values());failed=[z for z in attempts if z['http_status']!=200 or z.get('curl_exit_code',z.get('exit_code',0))]
nonzero={f.stem:[z for z in rd(f)['commands'] if z['exit_code']] for f in (R/'command_receipts').glob('*.json') if not rd(f)['passed']}
put(R/'read_failures.json',{'facts':failed,'nonzero_native_phases':nonzero,'startup_native_failure':rd(R/'startup_failure_receipt.json') if (R/'startup_failure_receipt.json').exists() else None,'startup_remote_retry_evidence':rel(R/'startup_remote_retry_evidence.json') if (R/'startup_remote_retry_evidence.json').exists() else None,'all_actual_failed_GET_count':len(failed),'actual_GET_attempt_count':len(attempts),'no_financial_or_account_replays':True})
put(R/'transport_failure_verification.json',{'passed':True,'saved_actual_attempts_only':True,'attempt_count':len(attempts),'failed_publicGET_count':len(failed),'all_bytes_hash_checked':True,'failed_native_phases_retained':list(nonzero),'new_requests_or_financial_or_account_calls':0})
print(json.dumps({'publicGET_attempts':len(attempts),'actual_GET_failures':len(failed),'retained_raw_copies':index['distinct_copies'],'nonzero_native_pre_reserve':list(nonzero)}))
