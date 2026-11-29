"""Capture real SPOT inputs before reserve; execute the exact original monetary kernel once after reserve."""
import copy,gzip,hashlib,importlib.util,json,subprocess,sys,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'research/automation'));import registry
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');now=lambda:datetime.now(timezone.utc).isoformat();ms=lambda x:int(datetime.fromisoformat(x.replace('Z','+00:00')).timestamp()*1000)
def guard(outputs,states,counts):
 assert not any(outputs.values()),'Never replay a completed or partially written account window'
 assert states==['reserved']*3 and counts==[1]*3,'Exactly three preexisting single reservations required'
def validate(asset,item,plan):
 assert item['asset']==asset and item['http_status']==200 and item['curl_exit_code']==0 and sha(ROOT/item['raw'])==item['sha256'];body=gzip.decompress((ROOT/item['raw']).read_bytes());bars=json.loads(body);begin,cut=ms(plan['start_utc']),ms(plan['cutoff_utc']);q=urllib.parse.parse_qs(urllib.parse.urlparse(item['url']).query)
 assert q['symbol']==[asset+'USDT'] and q['interval']==['1m'] and int(q['startTime'][0])==begin-60000 and int(q['endTime'][0])==cut-1
 assert len(bars)==121 and [z[0] for z in bars]==list(range(begin-60000,cut,60000)) and all(z[6]+1==z[0]+60000<=cut and float(z[3])<=float(z[4])<=float(z[2]) for z in bars)
 old=rd(ROOT/plan['previous_report']);oldinputs=json.loads(gzip.decompress((ROOT/old['source_inputs_path']).read_bytes()))[asset];oldinputs=oldinputs['1m'] if isinstance(oldinputs,dict) else oldinputs;assert bars[0]==oldinputs[-1]
 return body
def prefetch():
 p=rd(R/'planned_SMA_capture_plan.json');assert p['before_any_current_reserve'] and sha(Path(__file__))==p['adapter_source_sha256'];assert not(R/'reserve_batches').exists() and not(R/'forward_batch.json').exists();assert sha(ROOT/p['previous_report'])==p['previous_report_sha256'] and sha(ROOT/p['previous_state'])==p['previous_state_sha256'];assert p['cutoff_utc']<rd(ROOT/p['previous_state'])['next_daily_decision_utc'];folder=R/'planned_SMA_raw';folder.mkdir(exist_ok=True);logs=[];items={}
 for asset in ['BTC','ETH']:
  url='https://data-api.binance.vision/api/v3/klines?'+urllib.parse.urlencode({'symbol':asset+'USDT','interval':'1m','startTime':ms(p['start_utc'])-60000,'endTime':ms(p['cutoff_utc'])-1,'limit':1000})
  for attempt in range(1,4):
   raw=folder/f'{asset}_{attempt}.json.gz';assert not raw.exists();start=now();z=subprocess.run(['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url],cwd=ROOT,capture_output=True,timeout=45);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else(z.stdout,b'000');raw.write_bytes(gzip.compress(body,mtime=0));item={'asset':asset,'url':url,'started_utc':start,'retrieved_utc':now(),'http_status':int(code),'curl_exit_code':z.returncode,'raw':rel(raw),'sha256':sha(raw),'bytes':len(body),'stderr':z.stderr.decode(errors='replace'),'transport':'verified certificate; TLS minimum1.2 with version negotiation; HTTP1.1; original exact public URL'};logs.append(item);put(R/'planned_SMA_transport_attempts.json',logs)
   if z.returncode==0 and int(code)==200:validate(asset,item,p);items[asset]=item;break
  else:raise RuntimeError('Bounded pre-reserve SPOT capture failed; no reservation or account calculation completed')
 put(R/'planned_SMA_input_manifest.json',{'passed':True,'recorded_utc':now(),'items':items,'real_closed_rows_per_asset':121,'original_overlap_and_minute_axis_verified':True,'before_any_current_reserve':True,'new_financial_or_account_calculations':0});print('PASS pre-reserve real SPOT121bars each;original overlap;0 account calls')
def binding():
 b=rd(R/'planned_SMA_adapter_binding.json');assert b['bound_before_any_reserve'] and sha(Path(__file__))==b['adapter_source_sha256']
 for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
 return b
def units():
 binding();empty={n:False for n in ['forward_report.json','forward_state.json','forward_inputs.json.gz','forward_verification.json','forward_finish.json']};guard(empty,['reserved']*3,[1]*3);cases=[]
 for n in empty:
  bad=copy.deepcopy(empty);bad[n]=True
  try:guard(bad,['reserved']*3,[1]*3)
  except AssertionError:cases.append(n)
  else:raise AssertionError('Completed monetary output accepted')
 for s,c in [(['rejected','reserved','reserved'],[1]*3),(['reserved']*3,[2,1,1])]:
  try:guard(empty,s,c)
  except AssertionError:cases.append('terminal_status_or_duplicate_reserve')
  else:raise AssertionError('Unsafe registry state accepted')
 put(R/'planned_SMA_guard_verification.json',{'passed':True,'before_any_current_reserve':True,'completed_output_or_registry_corruption_cases_rejected':cases,'new_financial_or_account_calculations':0});print('PASS7 unsafe account-replay/reservation cases rejected before reserve')
def execute():
 b=binding();assert rd(R/'planned_SMA_guard_verification.json')['passed'];batch=rd(R/'forward_batch.json');records=registry.read_records(ROOT/'research/automation/registry.jsonl');events=registry.read_events(ROOT/'research/automation/registry.jsonl');guard({n:(R/n).exists() for n in ['forward_report.json','forward_state.json','forward_inputs.json.gz','forward_verification.json','forward_finish.json']},[records[z['fingerprint']]['status'] for z in batch],[sum(e['fingerprint']==z['fingerprint'] and e['status']=='reserved' for e in events) for z in batch]);p=rd(R/'planned_SMA_capture_plan.json');fr=rd(R/'forward_resume_plan.json')['forward_resume'];assert fr['resume_utc']==p['start_utc'] and fr['cutoff_utc']==p['cutoff_utc'] and fr['source_report']==p['previous_report'] and fr['source_state']==p['previous_state'];manifest=rd(R/'planned_SMA_input_manifest.json');assert manifest['passed'];before_registry=sha(ROOT/'research/automation/registry.jsonl');before_finance=sha(R/'report.json');code=rd(R/'code_binding_before_evaluation.json');assert all(sha(ROOT/p)==h for p,h in code['source_sha256'].items())
 spec=importlib.util.spec_from_file_location('unchanged_original_forward',R/'forward.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);calls=[]
 def cached(asset,url):
  item=manifest['items'][asset];assert item['url']==url;raw=validate(asset,item,p);calls.append(asset);return raw,ROOT/item['raw'],item
 m.capture_raw=cached;m.main();assert calls==['BTC','ETH'] and sha(ROOT/'research/automation/registry.jsonl')==before_registry and sha(R/'report.json')==before_finance
 put(R/'planned_SMA_adapter_verification.json',{'passed':True,'recorded_utc':now(),'planned_before_any_current_reserve':True,'actual_account_calculations':1,'completed_account_window_replays':0,'new_reservations_by_adapter':0,'original_monetary_source_sha256':sha(R/'forward.py'),'adapter_source_sha256':sha(Path(__file__)),'only_capture_callback_replaced_with_bound_real_bytes':True,'report_sha256':sha(R/'forward_report.json'),'state_sha256':sha(R/'forward_state.json'),'financial_report_sha256_unchanged':before_finance,'registry_unchanged_during_calculation':True});print('PASS original monetary kernel once;prebound real data;no live network or replay')
if __name__=='__main__':globals()[sys.argv[1]]()
