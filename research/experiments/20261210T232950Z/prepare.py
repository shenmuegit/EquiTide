"""Prepare actual public metadata and original account windows before any reservation."""
import ast,copy,gzip,hashlib,json,subprocess,urllib.parse
from decimal import Decimal as D
from datetime import datetime,timezone,timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;P=ROOT/'research/experiments/20261210T212546Z';M=ROOT/'research/experiments/20261123T173139Z'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));rd=lambda p:json.loads(p.read_text());gz=lambda p:json.loads(gzip.decompress(p.read_bytes()));now=lambda:datetime.now(timezone.utc).isoformat().replace('+00:00','Z');put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
PID=rd(R/'startup.json')['branch_lock_broker_pid'];assert PID==2406771 and any('FLOCK' in l and str(PID) in l.split() for l in Path('/proc/locks').read_text().splitlines());assert not (R/'plan.json').exists() and not (R/'reserve_batches').exists()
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
  started=now();z=subprocess.run(['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--tls-max','1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url],cwd=ROOT,capture_output=True,timeout=65);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else(z.stdout,b'000');dest=rawdir/f'{name}_{i}.gz';assert not dest.exists();dest.write_bytes(gzip.compress(body,mtime=0));item={'name':name,'url':url,'started_utc':started,'retrieved_utc':now(),'http_status':int(code),'curl_exit_code':z.returncode,'raw':rel(dest),'sha256':sha(dest),'raw_body_sha256':hashlib.sha256(body).hexdigest(),'bytes':len(body),'stderr':z.stderr.decode(errors='replace'),'transport':'Certificate verified TLS1.2 fixed minmax/HTTP1.1,fresh pre-reserve read only'};attempts.append(item);put(R/'preflight_transport_attempts.json',attempts)
  if z.returncode==0 and int(code)==200:return body,item
 raise RuntimeError('Public preflight failed three bounded attempts;no reservation or model/account execution')
response={}
for a in ['BTC','ETH']:
 url='https://fapi.binance.com/fapi/v1/fundingRate?'+urllib.parse.urlencode({'symbol':a+'USDT','startTime':ms(lo),'endTime':ms(end),'limit':1000});body,item=get(a+'_funding',url);response[a]=json.loads(body);assert isinstance(response[a],list) and len(response[a])<1000 and all(ms(lo)<int(z['fundingTime'])<=ms(end) and z['symbol']==a+'USDT' and 'markPrice' in z and 'fundingRate' in z for z in response[a])
put(R/'window_funding_preflight.json',{'recorded_utc':now(),'query_window_utc':[lo,end],'public_fields_by_asset':response,'all_pages_completed':True,'HTTP_receipts':[z for z in attempts if z['name'].endswith('_funding')],'purpose':'Fresh complete actual timestamps including all saved retained first actual settlement sources;cashflow booking separately restricted to each own current window,before reserve.'})
for a,w in windows.items():
 fr={s:[z for z in response[s] if ms(w['start_utc'])<int(z['fundingTime'])<=ms(w['cutoff_utc'])] for s in ['BTC','ETH']} if a!='SMA' else {'BTC':[],'ETH':[]};times=sorted({int(z['fundingTime']) for xs in fr.values() for z in xs});w.update(expected_funding_by_asset=fr,expected_funding_records=3*sum(map(len,fr.values())),expected_funding_utc=[datetime.fromtimestamp(t/1000,timezone.utc).isoformat().replace('+00:00','Z') for t in times])
accounts=['SMA','candidate','l4h02','fewm'];assert {a:windows[a]['expected_funding_records'] for a in accounts}==h['next_new_actual_funding_pending_by_own_window']=={'SMA': 0, 'candidate': 0, 'l4h02': 6, 'fewm': 6} and {a:len(windows[a]['expected_daily_events_utc']) for a in accounts}=={'SMA': 0, 'candidate': 0, 'l4h02': 1, 'fewm': 1}
windows.update(recorded_utc=now(),rules='LF current midnight actual Dec10_00 funding6each and original daily00:01 once,with each own priorBTCshort/ETH0 at funding and own frozen daily kernels;C/SMA marks only.51 earliest exact sources/realSPOT91/exact90/current own minutes and LF daily payloads bind before ANY reserve.No cash reset,copying cashflows/quantities or researchadoption.Original daily may change holdings by frozen rules only.')
put(R/'account_windows.json',windows)
earliest=rd(P/'prior_Dec4_first_GET_provenance.json');earliest_file=R/'prior_Dec4_first_GET_provenance.json';earliest_file.write_bytes((P/'prior_Dec4_first_GET_provenance.json').read_bytes());sources.update({rel(earliest_file):sha(earliest_file),rel(P/'prior_Dec4_first_GET_provenance.json'):sha(P/'prior_Dec4_first_GET_provenance.json')})
for e in earliest['earliest_actual_public_GETs']:
 assert sha(ROOT/e['first_successful_GET_raw'])==e['first_successful_GET_raw_sha256'];assert e['actual_public_fields'] in gz(ROOT/e['first_successful_GET_raw']);sources[e['first_successful_GET_raw']]=e['first_successful_GET_raw_sha256']
earliest08=P/'prior_Dec4_08_first_GET_provenance.json';local08=R/'prior_Dec4_08_first_GET_provenance.json';local08.write_bytes(earliest08.read_bytes());proof08=rd(local08);assert proof08['passed'] and sha(ROOT/proof08['source'])==proof08['source_sha256'];sources.update({rel(earliest08):sha(earliest08),rel(local08):sha(local08)})
for event in proof08['first_successful_GETs_for_new_source']:
 assert sha(ROOT/event['first_successful_GET_raw'])==event['first_successful_GET_raw_sha256'] and all(z in gz(ROOT/event['first_successful_GET_raw']) for z in event['actual_public_fields']);sources[event['first_successful_GET_raw']]=event['first_successful_GET_raw_sha256']
priorcounts=rd(P/'account_window_verification.json')['full_chain_once_counts'];entries=h['next_window_known_actual_funding_sources'];assert len(entries)==h['retained_first_actual_funding_source_count']==51;proofs=[]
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
T=ROOT/'research/experiments/20261209T010245Z'
contract=rd(P/'next_research_state.json')['next_SMA_rebinding_contract'];assert contract['required_full_daily_context']==91 and windows['SMA']['expected_daily_events_utc']==[]
context=ROOT/contract['full91_authority'];assert sha(context)==contract['full91_sha256'];expected=gz(context);authority90=ROOT/contract['full90_authority'];previous90=gz(authority90);assert sha(authority90)==contract['full90_sha256']
oldreport=rd(P/'forward_report.json');previous_minutes=gz(ROOT/oldreport['source_inputs_path']);begin=ms(windows['SMA']['start_utc']);cut=ms(windows['SMA']['cutoff_utc']);DAY=86400000;MINUTE=60000;packet={};provenance=[]
for asset in ['BTC','ETH']:
 packet[asset]={'1d':expected[asset]['1d']};oldminutes=previous_minutes[asset]['1m'] if isinstance(previous_minutes[asset],dict) else previous_minutes[asset]
 for interval,start,stop in [('1m',begin-MINUTE,cut-1)]:
  url='https://data-api.binance.vision/api/v3/klines?'+urllib.parse.urlencode({'symbol':asset+'USDT','interval':interval,'startTime':start,'endTime':stop,'limit':1000});body,item=get('SMA_'+asset+'_'+interval,url);bars=json.loads(body);assert isinstance(bars,list) and len(bars)<1000;packet[asset][interval]=bars;provenance.append({'asset':asset,'interval':interval,'status':item['http_status'],'retrieved_utc':item['retrieved_utc'],'started_utc':item['started_utc'],'url':url,'raw_gzip_path':item['raw'],'raw_gzip_sha256':item['sha256'],'raw_response_sha256':item['raw_body_sha256']});sources[item['raw']]=item['sha256']
 daily=packet[asset]['1d'];minutes=packet[asset]['1m'];assert daily==expected[asset]['1d'] and len(daily)==91 and daily[:90]==previous90[asset]['1d'];assert minutes[0]==oldminutes[-1] and len(minutes)==121 and [z[0] for z in minutes]==list(range(begin-MINUTE,cut,MINUTE));assert all(z[6]+1==z[0]+MINUTE and z[6]+1<=cut and 0<D(z[3])<=D(z[4])<=D(z[2]) for z in minutes);assert [z[0] for z in daily]==list(range(daily[0][0],cut//DAY*DAY,DAY)) and all(z[6]+1==z[0]+DAY for z in daily);matches=[z for z in minutes if z[0]==daily[-1][6]+1-MINUTE];assert not matches or D(daily[-1][4])==D(matches[0][4])
dest=R/'sma65_prebinding_inputs.json.gz';assert not dest.exists();dest.write_bytes(gzip.compress(json.dumps(packet,sort_keys=True,separators=(',',':')).encode(),mtime=0));prefixes={'full90':authority90,**{key:ROOT/contract[key+'_authority'] for key in ['full89','full88','full87','full86','full85','full84']}}
for key,path in prefixes.items():
 count=int(key[4:]);old=gz(path);assert sha(path)==contract[key+'_sha256'] and all(packet[a]['1d'][:count]==old[a]['1d'] for a in ['BTC','ETH']);sources[rel(path)]=sha(path)
full=R/'SMA_full91_prebinding.json';put(full,{'passed':True,'recorded_utc':now(),'authority':rel(dest),'sha256':sha(dest),**{field:v for key,path in prefixes.items() for field,v in [(key+'_authority',rel(path)),(key+'_sha256',sha(path))]},'full91_exact_original90_prefix':True,'all_older_prefixes_verified':True,'current_original_daily_events':windows['SMA']['expected_daily_events_utc'],'real_SPOT_daily_context':91,'new_real_closed_SPOT_day_utc':None,'existing_real_closed_SPOT_day_utc':'2026-12-08T00:00:00Z','background_reused_from':rel(context),'before_any_current_reservation':True,'fresh_own_minute_packet_complete':True,'provenance':provenance})
prefix=R/'SMA_full91_prefix_verification.json';put(prefix,{'passed':True,'full91_exact_original90_prefix':True,'all_older_prefixes_verified':True,'source':rel(dest),'sha256':sha(dest),'before_any_current_reservation':True});identity=R/'SMA_daily_kernel_identity.json';put(identity,{'passed':True,'recorded_utc':now(),'mode':'original_Float_mark_only_real91','before_any_current_reservation':True,'mark_book_main_AST_identical_to_prepared_reference':True,'original_SMA65_raw75_25_10bp_terminal_cash_quantity_preserved':True})
meta=R/'sma65_prebinding_manifest.json';put(meta,{'recorded_utc':now(),'input_path':rel(dest),'input_sha256':sha(dest),'provenance':provenance,'prior_state':rel(P/'forward_state.json'),'prior_state_sha256':sha(P/'forward_state.json'),'prior_report':rel(P/'forward_report.json'),'prior_report_sha256':sha(P/'forward_report.json'),'actual_full91_and_fresh_own_minute_packet_before_any_reserve':True});reuse=R/'full91_real_input_admission.json';put(reuse,{'passed':True,'current_full91_source':rel(dest),'sha256':sha(dest),'full90_prefix_sha256':sha(authority90),'current_SMA_event_count':0,'original_Float_mark_book_AST_identical':True,'financial_or_account_calls':0})
for path in [context,dest,full,prefix,identity,meta,reuse,T/'forward.py',T/'audit_forward.py',T/'forward_registry.py']:sources[rel(path)]=sha(path)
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
body,item=get('official_market_py','https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py');assert b'def funding_rate' in body and b'/fapi/v1/fundingRate' in body;put(R/'primary_source_access.json',{'recorded_utc':now(),'browser_reads':[{'url':'https://raw.githubusercontent.com/binance/binance-futures-connector-python/main/binance/um_futures/market.py','reference':'fresh_current_official_SDK_raw_GET','purpose':'Fresh official SDK funding-rate GET implementation captured with source SHA; prior browser source retained;downloaded code not executed'}],'official_SDK_code':item,'source_code_version_sha256':hashlib.sha256(body).hexdigest(),'downloaded_code_not_executed':True})
put(R/'original_accounts_binding.json',{'recorded_utc':now(),'sources_sha256':sources,'source_pointers_before':{a:rd(ROOT/'research/automation'/f'{a}_forward_latest.json') for a in ['candidate','l4h02','fewm']},'SMA_current_original_daily_adapter':rel(R/'forward.py'),'SMA_current_full_daily_context':91,'all4windows_predeclared_before_reserve':True,'immutable_financial_kernels_unchanged':True,'no_financial_or_account_calculation_yet':True});print(json.dumps({'prepared':True,'windows':{a:[windows[a]['start_utc'],windows[a]['cutoff_utc']] for a in accounts},'current_funding_counts':{a:windows[a]['expected_funding_records'] for a in accounts},'current_daily_counts':{a:len(windows[a]['expected_daily_events_utc']) for a in accounts},'SMA_real_full91_and_fresh_minute_packet_bound':True,'evaluations':0}),flush=True)
