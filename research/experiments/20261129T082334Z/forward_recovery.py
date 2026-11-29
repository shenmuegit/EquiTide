"""Resume an uncomputed reserved SMA window after a captured TLS failure; never replay a completed window."""
import copy,gzip,hashlib,importlib.util,json,subprocess,sys,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'research/automation'));import registry
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');now=lambda:datetime.now(timezone.utc).isoformat()
def bound():
 b=rd(R/'forward_recovery_binding.json')
 assert b['bound_before_recovery_execution'] and b['initial_SMA_account_calculation_completed'] is False
 for p,h in {**b['sources_sha256'],**b['immutable_inputs_sha256']}.items():assert sha(ROOT/p)==h,p
 assert sha(R/'report.json')==b['financial_report_sha256']
 return b
def precondition(completed,states,reserve_counts):
 assert not any(completed.values()),'A completed or partially written monetary output forbids another calculation'
 assert states==['reserved']*3 and reserve_counts==[1]*3,'Resume only the three already-reserved IDs, without another reserve'
def reserved_uncomputed():
 batch=rd(R/'forward_batch.json');rs=registry.read_records(ROOT/'research/automation/registry.jsonl');ev=registry.read_events(ROOT/'research/automation/registry.jsonl')
 files={n:(R/n).exists() for n in ['forward_report.json','forward_state.json','forward_inputs.json.gz','forward_verification.json','forward_finish.json']};states=[rs[z['fingerprint']]['status'] for z in batch];counts=[sum(e['fingerprint']==z['fingerprint'] and e['status']=='reserved' for e in ev) for z in batch];precondition(files,states,counts)
 assert len(batch)==3 and sha(ROOT/rd(R/'forward_resume_plan.json')['forward_resume']['source_state'])==rd(R/'forward_resume_plan.json')['forward_resume']['state_sha256']
 return {'monetary_outputs_absent':files,'statuses':states,'reserve_events_per_ID':counts,'registry_sha256':sha(ROOT/'research/automation/registry.jsonl')}
def validate(asset,item,plan):
 assert item['asset']==asset and item['http_status']==200 and item['curl_exit_code']==0 and sha(ROOT/item['raw'])==item['sha256']
 raw=gzip.decompress((ROOT/item['raw']).read_bytes());bars=json.loads(raw);fr=plan['forward_resume'];ms=lambda x:int(datetime.fromisoformat(x.replace('Z','+00:00')).timestamp()*1000);begin,cut=ms(fr['resume_utc']),ms(fr['cutoff_utc']);q=urllib.parse.parse_qs(urllib.parse.urlparse(item['url']).query)
 assert q['symbol']==[asset+'USDT'] and q['interval']==['1m'] and int(q['startTime'][0])==begin-60000 and int(q['endTime'][0])==cut-1
 assert len(bars)==121 and [z[0] for z in bars]==list(range(begin-60000,cut,60000)) and all(z[6]+1==z[0]+60000<=cut and float(z[3])<=float(z[4])<=float(z[2]) for z in bars)
 old=rd(ROOT/fr['source_report']);previous=json.loads(gzip.decompress((ROOT/old['source_inputs_path']).read_bytes()))[asset];previous=previous['1m'] if isinstance(previous,dict) else previous;assert bars[0]==previous[-1]
 return raw,bars
def capture():
 b=bound();before=reserved_uncomputed();plan=rd(R/'forward_resume_plan.json');items={'BTC':rd(R/'forward_tls_negotiated_probe.json')};validate('BTC',items['BTC'],plan);fr=plan['forward_resume'];ms=lambda x:int(datetime.fromisoformat(x.replace('Z','+00:00')).timestamp()*1000);url='https://data-api.binance.vision/api/v3/klines?'+urllib.parse.urlencode({'symbol':'ETHUSDT','interval':'1m','startTime':ms(fr['resume_utc'])-60000,'endTime':ms(fr['cutoff_utc'])-1,'limit':1000});logs=[items['BTC']]
 for attempt in range(1,4):
  p=R/'forward_recovery_raw'/f'ETH_tls_negotiated_{attempt}.json.gz';assert not p.exists();start=now();z=subprocess.run(['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url],cwd=ROOT,capture_output=True,timeout=45);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else(z.stdout,b'000');p.write_bytes(gzip.compress(body,mtime=0));item={'asset':'ETH','url':url,'started_utc':start,'retrieved_utc':now(),'http_status':int(code),'curl_exit_code':z.returncode,'raw':rel(p),'sha256':sha(p),'bytes':len(body),'stderr':z.stderr.decode(errors='replace'),'transport':'verified TLS minimum1.2, negotiated maximum, HTTP1.1; same exact original URL'};logs.append(item);put(R/'forward_recovery_transport_attempts.json',logs)
  if z.returncode==0 and int(code)==200:items['ETH']=item;validate('ETH',item,plan);break
 else:raise RuntimeError('Recovery data capture failed bounded attempts; no SMA account calculation executed')
 assert reserved_uncomputed()==before;put(R/'forward_recovery_input_manifest.json',{'passed':True,'recorded_utc':now(),'items':items,'before_account':before,'all121_real_closed_bars_per_asset_and_original_overlap_verified':True,'new_account_or_financial_evaluations':0});print('PASS recovery public data capture only; both121 real bars, original overlap; no account calculation')
def units():
 bound();real=reserved_uncomputed();precondition(real['monetary_outputs_absent'],real['statuses'],real['reserve_events_per_ID']);rejections=[]
 for name in real['monetary_outputs_absent']:
  bad=copy.deepcopy(real['monetary_outputs_absent']);bad[name]=True
  try:precondition(bad,real['statuses'],real['reserve_events_per_ID'])
  except AssertionError:rejections.append(name)
  else:raise AssertionError('Completed output accepted')
 for states,counts in [(['rejected','reserved','reserved'],[1,1,1]),(['reserved']*3,[2,1,1])]:
  try:precondition(real['monetary_outputs_absent'],states,counts)
  except AssertionError:rejections.append('terminal_status_or_duplicate_reserve')
  else:raise AssertionError('Unsafe registry state accepted')
 put(R/'forward_recovery_guard_verification.json',{'passed':True,'actual_uncomputed_reserved_state_verified':real,'completed_output_and_registry_fault_cases_rejected':rejections,'before_any_SMA_account_calculation':True,'new_financial_or_account_executions':0});print('PASS7 completed-output/registry corruption cases rejected;0 account calls')
def resume():
 b=bound();before=reserved_uncomputed();assert rd(R/'forward_recovery_guard_verification.json')['passed'];manifest=rd(R/'forward_recovery_input_manifest.json');assert manifest['passed'];plan=rd(R/'forward_resume_plan.json')
 for asset,item in manifest['items'].items():validate(asset,item,plan)
 put(R/'forward_recovery_before_account.json',{'recorded_utc':now(),'passed':True,**before,'first_failed_capture_receipt_sha256':sha(R/'command_receipts/forward.json'),'completed_window_execution_count_before':0})
 spec=importlib.util.spec_from_file_location('unchanged_original_forward',R/'forward.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);calls=[]
 def cached(asset,url):
  item=manifest['items'][asset];assert item['url']==url;raw,_=validate(asset,item,plan);calls.append(asset);return raw,ROOT/item['raw'],item
 m.capture_raw=cached;m.main();assert calls==['BTC','ETH'];assert sha(ROOT/'research/automation/registry.jsonl')==before['registry_sha256'];assert sha(R/'report.json')==b['financial_report_sha256'];out={'passed':True,'recorded_utc':now(),'account_calculation_executions':1,'completed_window_replays':0,'original_forward_source_sha256':sha(R/'forward.py'),'only_capture_function_replaced_with_bound_verified_real_bytes':True,'SMA_report_sha256':sha(R/'forward_report.json'),'SMA_state_sha256':sha(R/'forward_state.json'),'original_registry_unchanged_during_account_calculation':True};put(R/'forward_recovery_calculation_verification.json',out)
 private=ROOT/'.git/automation_proofs'/(R.name+'.json');d=rd(private);assert 'first_actual_SMA_report_sha256' not in d;d['first_actual_SMA_report_sha256']=out['SMA_report_sha256'];put(private,d);print('PASS original unchanged SMA calculation executed once using captured real bytes; no reserve or network replay')
if __name__=='__main__':globals()[sys.argv[1]]()
