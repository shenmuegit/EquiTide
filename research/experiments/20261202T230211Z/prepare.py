"""Prepare actual public metadata and original account windows before any reservation."""
import ast,copy,gzip,hashlib,json,subprocess,urllib.parse
from decimal import Decimal as D
from datetime import datetime,timezone,timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;P=ROOT/'research/experiments/20261202T210110Z';M=ROOT/'research/experiments/20261123T173139Z'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));rd=lambda p:json.loads(p.read_text());gz=lambda p:json.loads(gzip.decompress(p.read_bytes()));now=lambda:datetime.now(timezone.utc).isoformat().replace('+00:00','Z');put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
PID=rd(R/'startup.json')['branch_lock_broker_pid'];assert PID==195708 and any('FLOCK' in l and str(PID) in l.split() for l in Path('/proc/locks').read_text().splitlines());assert not (R/'plan.json').exists() and not (R/'reserve_batches').exists()
assert rd(R/'context.json')['initial_16_missing_actual_results']==0
windows={};h=rd(P/'next_research_state.json')['UTC_midnight_handoff'];sources={}
for a in ['SMA','candidate','l4h02','fewm']:
 if a=='SMA':state=rd(P/'forward_state.json');start=state['last_completed_mark_utc'];daily=state['next_daily_decision_utc'];sources.update({rel(P/n):sha(P/n) for n in ['forward_state.json','forward_report.json']})
 else:
  pt=ROOT/'research/automation'/f'{a}_forward_latest.json';point=rd(pt);start=datetime.fromtimestamp(point['cutoff_ns']/1e9,timezone.utc).isoformat().replace('+00:00','Z');daily=h['next_daily_decision_by_account'][a]
  for k in ['state','report','delta','complete']:assert sha(ROOT/point[k])==point[k+'_sha256'];sources[point[k]]=point[k+'_sha256']
 cut=(datetime.fromisoformat(start.replace('Z','+00:00'))+timedelta(hours=2)).isoformat().replace('+00:00','Z');events=[];d=daily
 while d<=cut:
  if start<d:events.append(d)
  d=(datetime.fromisoformat(d.replace('Z','+00:00'))+timedelta(days=1)).isoformat().replace('+00:00','Z')
 windows[a]={'start_utc':start,'cutoff_utc':cut,'expected_daily_events_utc':events,'next_daily_decision_utc':d}
lo=min(z['start_utc'] for z in windows.values());end=(datetime.fromisoformat(max(z['cutoff_utc'] for z in windows.values()).replace('Z','+00:00'))+timedelta(minutes=1)).isoformat().replace('+00:00','Z');ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000)
earliest_doc=rd(ROOT/h['actual_Nov23_08_source']);first_ms=min(int(z['fundingTime']) for xs in earliest_doc['public_fields_by_asset'].values() for z in xs);lo=datetime.fromtimestamp(min(ms(lo),first_ms-1)/1000,timezone.utc).isoformat().replace('+00:00','Z')
rawdir=R/'preflight_raw';rawdir.mkdir(exist_ok=True);attempts=rd(R/'preflight_transport_attempts.json') if (R/'preflight_transport_attempts.json').exists() else []
def get(name,url):
 for row in reversed(attempts):
  if row['name']==name and row['url']==url and row['http_status']==200 and row['curl_exit_code']==0:
   body=gzip.decompress((ROOT/row['raw']).read_bytes());assert sha(ROOT/row['raw'])==row['sha256'] and hashlib.sha256(body).hexdigest()==row['raw_body_sha256'];return body,row
 first=1+max([int(Path(z['raw']).stem.split('_')[-1]) for z in attempts if z['name']==name],default=0)
 for i in range(first,first+3):
  started=now();z=subprocess.run(['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--tls-max','1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url],cwd=ROOT,capture_output=True,timeout=65);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else(z.stdout,b'000');dest=rawdir/f'{name}_{i}.gz';assert not dest.exists();dest.write_bytes(gzip.compress(body,mtime=0));item={'name':name,'url':url,'started_utc':started,'retrieved_utc':now(),'http_status':int(code),'curl_exit_code':z.returncode,'raw':rel(dest),'sha256':sha(dest),'raw_body_sha256':hashlib.sha256(body).hexdigest(),'bytes':len(body),'stderr':z.stderr.decode(errors='replace'),'transport':'Certificate verified TLS1.2 exact/HTTP1.1,fresh pre-reserve read only'};attempts.append(item);put(R/'preflight_transport_attempts.json',attempts)
  if z.returncode==0 and int(code)==200:return body,item
 raise RuntimeError('Public preflight failed three bounded attempts;no reservation or model/account execution')
response={}
for a in ['BTC','ETH']:
 url='https://fapi.binance.com/fapi/v1/fundingRate?'+urllib.parse.urlencode({'symbol':a+'USDT','startTime':ms(lo),'endTime':ms(end),'limit':1000});body,item=get(a+'_funding',url);response[a]=json.loads(body);assert isinstance(response[a],list) and len(response[a])<1000 and all(ms(lo)<int(z['fundingTime'])<=ms(end) and z['symbol']==a+'USDT' and 'markPrice' in z and 'fundingRate' in z for z in response[a])
put(R/'window_funding_preflight.json',{'recorded_utc':now(),'query_window_utc':[lo,end],'public_fields_by_asset':response,'all_pages_completed':True,'HTTP_receipts':[z for z in attempts if z['name'].endswith('_funding')],'purpose':'Fresh complete actual timestamps including all saved retained first actual settlement sources;cashflow booking separately restricted to each own current window,before reserve.'})
for a,w in windows.items():
 fr={s:[z for z in response[s] if ms(w['start_utc'])<int(z['fundingTime'])<=ms(w['cutoff_utc'])] for s in ['BTC','ETH']} if a!='SMA' else {'BTC':[],'ETH':[]};times=sorted({int(z['fundingTime']) for xs in fr.values() for z in xs});w.update(expected_funding_by_asset=fr,expected_funding_records=3*sum(map(len,fr.values())),expected_funding_utc=[datetime.fromtimestamp(t/1000,timezone.utc).isoformat().replace('+00:00','Z') for t in times])
accounts=['SMA','candidate','l4h02','fewm'];assert {a:windows[a]['expected_funding_records'] for a in accounts}==h['next_new_actual_funding_pending_by_own_window']=={'SMA':0,'candidate':6,'l4h02':0,'fewm':0} and {a:len(windows[a]['expected_daily_events_utc']) for a in accounts}=={'SMA':1,'candidate':1,'l4h02':0,'fewm':0} and {a:windows[a]['next_daily_decision_utc'] for a in accounts}==dict.fromkeys(accounts,'2026-12-03T00:01:00Z')
windows.update(recorded_utc=now(),rules='Continue own frozen books once:SMA/C Dec1_22:30..Dec2_00:30 daily1 each;C alone6 actual Dec2_00 funding rows before daily00:01,SMA spotfund0. L4/FEWM Dec2_00:10..02:10 daily0/funding0 because both already booked Dec2_00 funding/daily. Retain27 first real sources;all26old6 each,Dec2_00 priorC0/LF6 incC6/LF0. Own signedq;stress only outflows,income unchanged. Fresh real SPOT84 exact83/82/81/80/79/78/77/76prefix before ANY reserve;original Float SMA65/symmetric1percent/10bp/raw75_25 daily accounting. No reset,researchadoption,transfer,rebalance,forcedexit,duplicate or early booking.')
put(R/'account_windows.json',windows)
priorcounts=rd(P/'account_window_verification.json')['full_chain_once_counts'];entries=h['next_window_known_actual_funding_sources'];assert len(entries)==h['retained_first_actual_funding_source_count']==27;proofs=[]
for entry in entries:
 origin=ROOT/entry['path'];doc=rd(origin);local=R/origin.name;assert not local.exists();local.write_bytes(origin.read_bytes());assert sha(local)==sha(origin)==entry['sha256'] and doc['recorded_utc']==entry['original_capture_utc'] and doc['public_fields_by_asset']==entry['actual_public_fields']
 times={str(int(z['fundingTime'])*1000000) for xs in doc['public_fields_by_asset'].values() for z in xs};dt=datetime.fromtimestamp(min(map(int,times))/1e9,timezone.utc);name=f'actual{dt.hour:02d}_{dt.strftime("%b").lower()}{dt.day}'+('' if (dt.year,dt.month)==(2026,11) else '_'+str(min(map(int,times))))+'_prebinding_source.json'
 old=P/name
 if old.exists():
  previous=rd(old);assert previous['sha256']==sha(origin) and previous['first_capture_utc']==doc['recorded_utc']
 for asset,fields in doc['public_fields_by_asset'].items():
  ids={int(z['fundingTime']) for z in fields};assert [z for z in response[asset] if int(z['fundingTime']) in ids]==fields
 for item in doc['HTTP_receipts']:
  assert sha(ROOT/item['raw'])==item['sha256'];sources[item['raw']]=item['sha256']
  if item['http_status']==200 and not item['curl_exit_code']:
   rows=gz(ROOT/item['raw'])
   for asset,fields in doc['public_fields_by_asset'].items():
    if 'symbol='+asset+'USDT' in item['url']:assert all(z in rows for z in fields)
 pc={a:{t:priorcounts[a]['funding'].get(t,0) for t in times} for a in ['candidate','l4h02','fewm']};inc={a:{t:sum(3 for xs in windows[a]['expected_funding_by_asset'].values() for z in xs if str(int(z['fundingTime'])*1000000)==t) for t in times} for a in pc};maximum={t:sum(3 for xs in doc['public_fields_by_asset'].values() for z in xs if str(int(z['fundingTime'])*1000000)==t) for t in times};assert pc==entry['current_own_booked_counts']
 for a in pc:
  for t in times:assert pc[a][t] in [0,maximum[t]] and inc[a][t] in [0,maximum[t]] and pc[a][t]+inc[a][t]<=maximum[t]
 proof=R/name;assert not proof.exists();put(proof,{'passed':True,'recorded_utc':now(),'source':rel(local),'sha256':sha(local),'original_source':rel(origin),'first_capture_utc':doc['recorded_utc'],'actual_public_fields':doc['public_fields_by_asset'],'prior_unique_counts':pc,'expected_current_increment_counts':inc,'maximum_once_counts_by_timestamp':maximum,'fresh_exact_source_fields_equal':True,'original_successful_HTTP_raw_bytes_verified':True,'before_any_current_reservation':True,'cashflow_calculations':0,'own_signed_q_and_cost_required_no_cashflow_copy':True});sources.update({rel(proof):sha(proof),rel(local):sha(local),rel(origin):sha(origin)});proofs.append({'key':f'{dt.strftime("%b")}{dt.day}_{dt.hour:02d}'+('' if (dt.year,dt.month)==(2026,11) else '@'+str(min(map(int,times)))),'path':rel(proof),'sha256':sha(proof)})
allproof=R/'all_actual_funding_prebinding.json';put(allproof,{'passed':True,'sources':proofs,'source_count':len(proofs),'before_any_current_reservation':True,'current_expected_records_by_account':{a:windows[a]['expected_funding_records'] for a in accounts},'cashflow_calculations':0});sources[rel(allproof)]=sha(allproof)
contract=rd(P/'next_research_state.json')['next_SMA_rebinding_contract'];assert contract['required_full_daily_context']==84 and contract['new_full84_capture_required_before_next_reserve'] and contract['preserve_original_full83_exact_prefix_in_full84'] and contract['expected_original_daily_events_utc']==windows['SMA']['expected_daily_events_utc']==['2026-12-02T00:01:00Z']
old83=ROOT/contract['full83_authority'];assert sha(old83)==contract['full83_sha256']=='13837d24ba7b0679f5f68ad347e0540e5bf5fae3c2227132a7c5f868659c8f12';prior83=gz(old83);old82=ROOT/contract['full82_authority'];assert sha(old82)==contract['full82_sha256'];assert all(len(prior83[a]['1d'])==83 and prior83[a]['1d'][:82]==gz(old82)[a]['1d'] for a in ['BTC','ETH']);sources.update({rel(old83):sha(old83),rel(old82):sha(old82)})
inputs={};provenance=[];begin=ms(windows['SMA']['start_utc']);cut=ms(windows['SMA']['cutoff_utc']);mid=ms('2026-12-02T00:00:00Z');minute=60000;day=86400000;oldreport=rd(P/'forward_report.json');previous_inputs=gz(ROOT/oldreport['source_inputs_path'])
for asset in ['BTC','ETH']:
 inputs[asset]={}
 for interval,params in [('1d',{'symbol':asset+'USDT','interval':'1d','startTime':prior83[asset]['1d'][0][0],'endTime':mid-1,'limit':1000}),('1m',{'symbol':asset+'USDT','interval':'1m','startTime':begin-minute,'endTime':cut-1,'limit':1000})]:
  url='https://data-api.binance.vision/api/v3/klines?'+urllib.parse.urlencode(params);body,item=get('SMA_'+asset+'_'+interval,url);bars=json.loads(body);assert isinstance(bars,list);inputs[asset][interval]=bars
  if interval=='1d':assert len(bars)==84 and bars[:83]==prior83[asset]['1d'] and [z[0] for z in bars]==list(range(bars[0][0],mid,day)) and all(z[6]+1==z[0]+day and z[6]+1<=mid for z in bars) and bars[-1][0]==ms('2026-12-01T00:00:00Z')
  else:
   oldminute=previous_inputs[asset];oldminute=oldminute['1m'] if isinstance(oldminute,dict) else oldminute;assert len(bars)==121 and bars[0]==oldminute[-1] and [z[0] for z in bars]==list(range(begin-minute,cut,minute)) and all(z[6]+1==z[0]+minute and z[6]+1<=cut for z in bars)
  assert all(0<float(z[3])<=float(z[4])<=float(z[2]) and float(z[3])<=float(z[1])<=float(z[2]) and float(z[7])>=0 for z in bars)
  provenance.append({'asset':asset,'interval':interval,'url':url,'status':200,'started_utc':item['started_utc'],'retrieved_utc':item['retrieved_utc'],'raw_response_sha256':item['raw_body_sha256'],'raw_gzip_path':item['raw'],'raw_gzip_sha256':item['sha256'],'bars':len(bars),'timestamp_unit':'milliseconds','closed_by_fixed_cutoff':True,'delayed_shadow_reconstruction':True});sources[item['raw']]=item['sha256']
 assert D(inputs[asset]['1d'][-1][4])==D(next(z[4] for z in inputs[asset]['1m'] if z[0]==mid-minute))
authority=R/'sma65_prebinding_inputs.json.gz';assert not authority.exists();authority.write_bytes(gzip.compress(json.dumps(inputs,separators=(',',':'),allow_nan=False).encode(),mtime=0));cur=inputs
paths=[ROOT/'research/experiments'/d/'sma65_prebinding_inputs.json.gz' for d in ['20261129T202907Z','20261128T202020Z','20261127T201157Z','20261126T195835Z','20261125T194819Z','20261124T194054Z']]
for path,count in zip(paths,[81,80,79,78,77,76]):
 old=gz(path);assert all(cur[a]['1d'][:count]==old[a]['1d'] and len(old[a]['1d'])==count for a in ['BTC','ETH']);sources[rel(path)]=sha(path)
full=R/'SMA_full84_prebinding.json';put(full,{'passed':True,'recorded_utc':now(),'authority':rel(authority),'sha256':sha(authority),'full83_authority':rel(old83),'full83_sha256':sha(old83),'full82_authority':rel(old82),'full82_sha256':sha(old82),'full84_exact_original83_prefix':True,'full83_exact_original82_prefix':True,'strict83_82_81_80_79_78_77_76prefixes_verified':True,'current_original_daily_event_count':1,'new_real_closed_SPOT_day_utc':'2026-12-01T00:00:00Z','real_SPOT_daily_context':84,'actual_closed_minutes_including_one_overlap':121,'before_any_current_reservation':True,'fresh_public_raw_and_previous_minute_overlap_verified':True,'prior_state_and_report_rebound':True})
identity=R/'SMA_daily_kernel_identity.json';put(identity,{'passed':True,'recorded_utc':now(),'before_any_current_reservation':True,'monetary_formulas_unchanged':True,'exact_source_transformations':rd(R/'source_adaptation.json'),'original_Float_SMA65_raw75_25_preserved':True})
meta=R/'sma65_prebinding_manifest.json';put(meta,{'recorded_utc':now(),'input_path':rel(authority),'input_sha256':sha(authority),'provenance':provenance,'fresh_real_full84_before_any_reserve':True,'prior_state':rel(P/'forward_state.json'),'prior_state_sha256':sha(P/'forward_state.json'),'prior_report':rel(P/'forward_report.json'),'prior_report_sha256':sha(P/'forward_report.json')})
for path in [authority,full,identity,meta]:sources[rel(path)]=sha(path)

for a in ['candidate','l4h02','fewm']:
 point=rd(ROOT/'research/automation'/f'{a}_forward_latest.json');state=rd(ROOT/point['state']);actual={asset:{k:z['signed_units'] for k,z in books.items()} for asset,books in state['books'].items()};assert actual==h['current_original_signed_units_by_asset_cost'][a] and priorcounts[a]['daily']['1795564860000000000']==6
for name in ['research/experiments/20261011T014626Z/forward.py','research/experiments/20261001T113625Z/signals.py','research/experiments/20261001T013355Z/evaluate.py','research/experiments/20261125T174746Z/forward_registry.py','research/experiments/20261125T174746Z/audit_forward.py']:sources[name]=sha(ROOT/name)
lp=copy.deepcopy(rd(P/'l4h02_resume_plan.json'));pt=ROOT/'research/automation/l4h02_forward_latest.json';lp.update(frozen_at_utc=now(),recorded_utc=now(),round=R.name,previous_pointer=rd(pt),previous_pointer_sha256=sha(pt),cutoff_utc=windows['l4h02']['cutoff_utc'],cutoff_ns=ms(windows['l4h02']['cutoff_utc'])*1000000,branch_lock_broker_pid=PID,rules=windows['rules']);put(R/'l4h02_resume_plan.json',lp);sources.update(lp['source_sha256'])
for name in ['research/experiments/20261104T201939Z/prospective_fewm','research/experiments/20261026T110637Z']:
 for q in (ROOT/name).glob('*.py'):sources[rel(q)]=sha(q)
for name in ['binding.json','plan.json']:
 q=ROOT/'research/experiments/20261104T201939Z/prospective_fewm'/name;sources[rel(q)]=sha(q)
oldhours=P/'l4h02_observation/input_manifest.json';sources[rel(oldhours)]=sha(oldhours)
for z in rd(oldhours)['provenance']:
 if '/fapi/v1/markPriceKlines?' in z['url']:assert sha(ROOT/z['raw'])==z['sha256'];sources[z['raw']]=z['sha256']
body,item=get('official_market_py','https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py');assert b'def funding_rate' in body and b'/fapi/v1/fundingRate' in body;put(R/'primary_source_access.json',{'recorded_utc':now(),'browser_reads':[{'url':'https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py','reference':'turn519view1','purpose':'Official publicGET implementation read only,not executed'}],'official_SDK_code':item,'source_code_version_sha256':hashlib.sha256(body).hexdigest(),'downloaded_code_not_executed':True})
put(R/'original_accounts_binding.json',{'recorded_utc':now(),'sources_sha256':sources,'source_pointers_before':{a:rd(ROOT/'research/automation'/f'{a}_forward_latest.json') for a in ['candidate','l4h02','fewm']},'SMA_current_original_daily_adapter':rel(R/'forward.py'),'SMA_current_full_daily_context':84,'all4windows_predeclared_before_reserve':True,'immutable_financial_kernels_unchanged':True,'no_financial_or_account_calculation_yet':True});print(json.dumps({'prepared':True,'windows':{a:[windows[a]['start_utc'],windows[a]['cutoff_utc']] for a in accounts},'current_funding_counts':{a:windows[a]['expected_funding_records'] for a in accounts},'current_daily_counts':{a:len(windows[a]['expected_daily_events_utc']) for a in accounts},'SMA_full84_exact83_82_81_80_79_78_77_76prefix_originalFloat_daily_template':True,'evaluations':0}),flush=True)
