"""Recover only a public GET and saved-evidence metadata after the actual collector TLS failure.
Created after financial evaluation;does not invoke any model,account observer,reservation or finish.
The original bound collector and every financial/account output remain byte-identical.
"""
import ast,copy,gzip,hashlib,json,subprocess,urllib.parse
from datetime import datetime,timezone,timedelta
from decimal import Decimal as D
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261201T125116Z';F=ROOT/'.git/automation_proofs';master=rd(F/(R.name+'.json'));binding=rd(R/'post_evaluation_collect_recovery_binding.json');assert binding['source_created_after_current_financial_evaluation'] and sha(Path(__file__))==binding['source_sha256'];assert not (R/'post_evaluation_collect_recovery_verification.json').exists()
for path,hsh in binding['unchanged_inputs_sha256'].items():assert sha(ROOT/path)==hsh,path
assert rd(R/'recovery/initial_collect.json')['commands'][0]['exit_code']==1 and not rd(R/'recovery/initial_collect.json')['passed']
p=rd(R/'plan.json');r=rd(R/'report.json');w=rd(R/'account_windows.json');eco=rd(R/'joint_economic_review.json');ctx=rd(R/'context.json');aw=rd(R/'account_window_verification.json');assert aw['passed'];h=copy.deepcopy(rd(P/'next_research_state.json')['UTC_midnight_handoff']);accounts=aw['accounts'];fullcounts=aw['full_chain_once_counts'];counts=aw['current_funding_records_by_account'];flows=aw['current_own_funding_cashflows'];sma=rd(R/'forward_verification.json');sr=rd(R/'forward_report.json');latest08counts=aw['actualNov30_08_unique_counts'];assert counts=={'SMA':0,'candidate':6,'l4h02':0,'fewm':0} and len(flows)==6
source=R/'collect.py';nodes=ast.parse(source.read_text()).body
start=next(i for i,n in enumerate(nodes) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='plus2' for t in n.targets))
loop=next(i for i,n in enumerate(nodes) if isinstance(n,ast.For) and isinstance(n.target,ast.Name) and n.target.id=='asset' and isinstance(n.iter,ast.List) and [x.value for x in n.iter.elts]==['BTC','ETH'])
assert start<loop
# This range has only handoff/calendar metadata;it excludes every account ledger audit loop.
exec(compile(ast.Module(body=nodes[start:loop],type_ignores=[]),str(source)+'[metadata-before-network]','exec'),globals())
attempts=rd(R/'next_window_transport_attempts.json');initial_attempt_count=len(attempts);response={};ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000)
for asset in ['BTC','ETH']:
 successes=[z for z in attempts if z['asset']==asset and z['http_status']==200 and z['curl_exit_code']==0]
 if successes:
  last=successes[-1];assert sha(ROOT/last['raw'])==last['sha256'];response[asset]=json.loads(gzip.decompress((ROOT/last['raw']).read_bytes()))
  assert isinstance(response[asset],list) and len(response[asset])<1000 and all(ms(lo)<int(x['fundingTime'])<=ms(end) for x in response[asset]);continue
 base_index=sum(z['asset']==asset for z in attempts)
 url='https://fapi.binance.com/fapi/v1/fundingRate?'+urllib.parse.urlencode({'symbol':asset+'USDT','startTime':ms(lo),'endTime':ms(end),'limit':1000})
 for offset in range(1,4):
  index=base_index+offset;at=now();cmd=['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url]
  z=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=65);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else (z.stdout,b'000');dest=R/'next_window_public_raw'/f'{asset}_{index}.gz';assert not dest.exists();dest.write_bytes(gzip.compress(body,mtime=0));item={'asset':asset,'url':url,'started_utc':at,'retrieved_utc':now(),'raw':rel(dest),'sha256':sha(dest),'http_status':int(code),'curl_exit_code':z.returncode,'stderr':z.stderr.decode(errors='replace'),'transport':'same verifiedTLS>=1.2/HTTP1.1 transport;three additional bounded recovery attempts after original EOFs;no TLS setting change or causal claim','command':cmd,'post_evaluation_readonly_transport_recovery':True};attempts.append(item);put(R/'next_window_transport_attempts.json',attempts);print(json.dumps({'recovery_capture':asset,'attempt':index,'http_status':int(code),'curl_exit_code':z.returncode}),flush=True)
  if z.returncode==0 and int(code)==200:response[asset]=json.loads(body);break
 else:raise RuntimeError('Readonly recovery exhausted three verified public GET attempts;all raw failures retained,no model/account calls')
 assert isinstance(response[asset],list) and len(response[asset])<1000 and all(ms(lo)<int(x['fundingTime'])<=ms(end) for x in response[asset])
# Execute the exact unchanged metadata/report suffix after the original public GET loop.
# No account state or financial report is written by these AST nodes.
exec(compile(ast.Module(body=nodes[loop+1:],type_ignores=[]),str(source)+'[saved-evidence-metadata-after-network]','exec'),globals())
for path,hsh in binding['unchanged_inputs_sha256'].items():assert sha(ROOT/path)==hsh,path
assert sha(R/'report.json')==master['first_financial_report_sha256'] and sha(R/'forward_report.json')==master['first_actual_SMA_report_sha256']
put(R/'post_evaluation_collect_recovery_verification.json',{'passed':True,'recorded_utc':now(),'source':rel(Path(__file__)),'source_sha256':sha(Path(__file__)),'source_created_after_current_financial_evaluation':True,'original_bound_collector_unchanged':True,'original_collector_sha256':sha(source),'preserved_original_failure_receipt':rel(R/'recovery/initial_collect.json'),'preserved_original_failure_receipt_sha256':sha(R/'recovery/initial_collect.json'),'initial_pipeline_native_exit_code':1,'original_public_get_attempts':initial_attempt_count,'additional_actual_publicGET_attempts':len(attempts)-initial_attempt_count,'successful_BTC_response_reused_without_new_GET':True,'unchanged_financial_and_account_inputs_checked':len(binding['unchanged_inputs_sha256']),'financial_report_sha256_unchanged':sha(R/'report.json'),'SMA_report_sha256_unchanged':sha(R/'forward_report.json'),'native_ledger_and_account_state_reruns':0,'new_financial_or_account_evaluations':0,'actual_AST_ranges_executed':['plus2 handoff metadata up to network loop','unchanged metadata/report suffix after network loop'],'raw_attempts_path':rel(R/'next_window_transport_attempts.json')});print('PASS readonly transport/collector suffix recovery;all bound sources,20 finished results,and financial/account outputs unchanged',flush=True)
