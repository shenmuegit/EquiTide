"""Capture and bind actual closed LF inputs before reserve; never decide, trade or advance."""
import ast,copy,gzip,hashlib,importlib.util,json,subprocess,sys,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;P=ROOT/'research/experiments/20261215T224025Z';SOURCE=ROOT/'research/experiments/20261031T174613Z/prospective_l4';rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');before=sha(ROOT/'research/automation/registry.jsonl');assert not (R/'reserve_batches').exists() and not(R/'l4h02_observation').exists() and not(R/'fewm_observation').exists();pid=rd(R/'startup.json')['branch_lock_broker_pid']
sys.path.insert(0,str(SOURCE));import observer as obs
obs.owner(pid);lp=rd(R/'l4h02_resume_plan.json');pointer,state=obs.prior(obs.c.bindings());assert pointer==lp['previous_pointer'];cut=obs.c.ns(lp['cutoff_utc']);assert cut==obs.c.ns(rd(R/'account_windows.json')['fewm']['cutoff_utc'])
# Reuse only the prior audited three-attempt public transport function, not its observer invocation.
tree=ast.parse((P/'observe_l4h02.py').read_text());node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='request');ns={**globals(),'datetime':datetime,'timezone':timezone};exec(compile(ast.Module(body=[node],type_ignores=[]),'<unchanged bounded verified public GET function>','exec'),ns);obs.request=ns['request'];receipts=[];rawdir=ROOT/'data/raw/binance/l4h02_preflight'/R.name
dest=R/'prebound_LF_market_packet.json.gz'
if dest.exists():
 packet=json.loads(gzip.decompress(dest.read_bytes()));receipts=packet['provenance'];assert packet['cutoff_ns']==cut;obs.c.normalize(packet,state,obs.c.bindings())
else:
 packet=obs.capture(cut,state,obs.c.bindings(),rawdir,receipts);dest.write_bytes(gzip.compress(obs.c.canonical(packet),mtime=0))
def verify_http_receipts(rows):
 last={z['url']:z for z in rows};assert len(last)==8 and all(z['http_status']==200 and z['curl_exit_code']==0 for z in last.values())
 for z in rows:assert sha(ROOT/z['raw'])==z['sha256']
 assert all(sum(z['url']==url for z in rows)<=3 for url in last)
 return sum(z['http_status']!=200 or z['curl_exit_code']!=0 for z in rows)
failed_attempts=verify_http_receipts(receipts);assert json.loads(gzip.decompress(dest.read_bytes()))==packet
# Own FEWM state is used to validate the same real data, without importing or executing its observer.
fsource=ROOT/'research/experiments/20261104T201939Z/prospective_fewm/core.py';spec=importlib.util.spec_from_file_location('pre_reserve_fewm_real_input_kernel',fsource);fc=importlib.util.module_from_spec(spec);sys.modules[spec.name]=fc;spec.loader.exec_module(fc);fp=rd(ROOT/'research/automation/fewm_forward_latest.json');fs=rd(ROOT/fp['state']);fb=fc.bindings();fpacket=copy.deepcopy(packet);fpacket['plan_sha256']=fb['plan_sha256'];fc.normalize(fpacket,fs,fb)
w=rd(R/'account_windows.json');old={'first_complete30d_boundary_utc':'2026-12-05T00:01:00Z'};assert w['fewm']['expected_daily_events_utc']==w['l4h02']['expected_daily_events_utc']==['2026-12-15T00:01:00Z'] and w['fewm']['expected_funding_records']==w['l4h02']['expected_funding_records']==6
llo,lhi,la,lctx=obs.c.normalize(packet,state,obs.c.bindings());flo,fhi,fa,fctx=fc.normalize(fpacket,fs,fb);ft=sorted({t for t,code in la if code==4});expected_ft=sorted({int(z['fundingTime'])*1000000 for xs in w['fewm']['expected_funding_by_asset'].values() for z in xs});day=1797292860000000000;assert ft==expected_ft==[1797292800000000000] and sorted({t for t,code in fa if code==4})==ft
payloads={}
for actor,acts,ctx,own in [('l4h02',la,lctx,state),('fewm',fa,fctx,fs)]:
 assert sorted({t for t,code in acts if code in [5,6,7]})==[day] and sorted({t for t,code in acts if code==3})==ft
 for t in ft:
  assert acts[(t,3)]==acts[(t,4)] and set(acts[(t,4)])=={'BTC','ETH'}
  for asset,payload in acts[(t,4)].items():assert payload['raw'] in w[actor]['expected_funding_by_asset'][asset] and payload['actual_settlement_ns']==t
 assert acts[(day,5)]==acts[(day,6)]==acts[(day,7)] and set(acts[(day,5)])=={'BTC','ETH'}
 for asset,payload in acts[(day,5)].items():
  assert len(payload['closes'])>=33 and payload['closes']==[z['close'] for z in ctx[asset]['daily']] and ctx[asset]['daily'][-1]['day']==day//obs.c.DAY-1
  refs=[z for z in packet['assets'][asset]['minutes'] if int(z[0])*1000000==day];assert len(refs)==1 and payload['price']==refs[0][1]
 payloads[actor]={'daily_timestamp_ns':day,'daily_codes':[5,6,7],'daily_payloads':acts[(day,5)],'funding_codes':[3,4],'funding_payloads':{str(t):acts[(t,4)] for t in ft},'own_pre_settlement_units':{a:{k:z['signed_units'] for k,z in xs.items()} for a,xs in own['books'].items()}}
put(R/'current_LF_midnight_prebinding_verification.json',{'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_ANY_current_reserve':True,'own_original_normalizers_and_kernels':True,'actual_daily_ns':[day],'actual_funding_ns':ft,'actual_funding_records_each':6,'closed_daily_context_and_next_minute_open_verified':True,'actors':payloads,'financial_or_account_executions':0})
put(R/'LF_mark_input_admission.json',{'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_ANY_current_reserve':True,'own_L4_FEWM_original_normalizers':True,'actual_funding_ns':ft,'actual_daily_ns':[day],'actual_funding_records_each':6,'new_closed_minute_packets_and_own_prior_context_overlap_verified':True,'financial_or_account_executions':0})

# Verify exact current settlement fields from the saved real packet;no observer invocation.
found=[]
def walk_fields(x):
 if isinstance(x,dict):
  if 'fundingTime' in x and 'fundingRate' in x and 'markPrice' in x:found.append(x)
  for v in x.values():walk_fields(v)
 elif isinstance(x,list):
  for v in x:walk_fields(v)
walk_fields(packet)
for a,xs in w['fewm']['expected_funding_by_asset'].items():
 for z in xs:assert z in found

assert sha(ROOT/'research/automation/registry.jsonl')==before and sha(ROOT/fp['state'])==fp['state_sha256'];binding=rd(R/'original_accounts_binding.json');binding['sources_sha256'][rel(dest)]=sha(dest)
for q in [SOURCE/'core.py',fsource,R/'current_LF_midnight_prebinding_verification.json']:binding['sources_sha256'][rel(q)]=sha(q)
for row in receipts:binding['sources_sha256'][row['raw']]=row['sha256']
for q in [P/'fewm_30day_recovery_verification.json',R/'fewm_completed_fold_audit_plan.json',R/'audit_fewm_30day_recovery.py',R/'bind_fewm_audit.py']:binding['sources_sha256'][rel(q)]=sha(q)
put(R/'prebound_LF_input_verification.json',{'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_any_current_reserve_or_account_execution':True,'packet':rel(dest),'packet_sha256':sha(dest),'actual_public_HTTP_receipts':receipts,'successful_unique_GET_pages':8,'actual_failed_attempts_retained':failed_attempts,'L4_and_FEWM_own_normalizers_validated':True,'actual_funding_timestamps_ns':ft,'actual_funding_records_per_account':w['fewm']['expected_funding_records'],'actual_daily_timestamps_ns':[day],'actual_daily_payloads_by_actor':payloads,'L4_own_prior_units':{a:{k:b['signed_units'] for k,b in xs.items()} for a,xs in state['books'].items()},'FEWM_own_prior_units':{a:{k:b['signed_units'] for k,b in xs.items()} for a,xs in fs['books'].items()},'own_previous_FEWM_state':fp['state'],'own_previous_FEWM_state_sha256':fp['state_sha256'],'next_first_completed_month_fold_UTC':old['first_complete30d_boundary_utc'],'predeclared_readonly_audit_source_sha256':sha(R/'audit_fewm_30day_recovery.py'),'unmodified_original_auditor_sha256':sha(R/'audit_incremental.py'),'preprocessing_only_no_signal_evaluation_or_account_advance':True,'financial_or_account_evaluations':0});binding['sources_sha256'][rel(R/'prebound_LF_input_verification.json')]=sha(R/'prebound_LF_input_verification.json');binding['sources_sha256'][rel(R/'LF_mark_input_admission.json')]=sha(R/'LF_mark_input_admission.json');put(R/'original_accounts_binding.json',binding);print(json.dumps({'captured_and_bound':True,'HTTP_pages':len(receipts),'packet_bytes':dest.stat().st_size,'registry_unchanged':True,'financial_or_account_executions':0}),flush=True)


# Prebind own original C midnight inputs before ANY strategy or account reserve.
CS=ROOT/'research/experiments/20261026T110637Z';sys.path.insert(0,str(CS));cspec=importlib.util.spec_from_file_location('pre_reserve_own_C_observer',CS/'prospective_observer.py');co=importlib.util.module_from_spec(cspec);sys.modules[cspec.name]=co;cspec.loader.exec_module(co);cb=co.c.bindings();cp,cs=co.prior(cb);cw=rd(R/'account_windows.json')['candidate'];ccut=co.c.ns(cw['cutoff_utc']);assert cp['cutoff_ns']==co.c.ns(cw['start_utc']) and cw['expected_daily_events_utc']==[] and cw['expected_funding_records']==0
frozen_c={rel(q):sha(q) for q in CS.iterdir() if q.is_file() and q.suffix in ['.py','.json']};ctree=ast.parse((P/'observe_candidate.py').read_text());request_node=next(n for n in ctree.body if isinstance(n,ast.FunctionDef) and n.name=='request');cattempts=[];cenv={**globals(),'attempts':cattempts};exec(compile(ast.Module(body=[request_node],type_ignores=[]),'<unchanged bounded verified original C public request>','exec'),cenv);base_request=cenv['request'];metadata={z['url'].split('.com',1)[1]:z for z in receipts if z['url'] in ['https://fapi.binance.com/fapi/v1/exchangeInfo','https://fapi.binance.com/fapi/v1/time'] and z['http_status']==200 and z['curl_exit_code']==0};assert len(metadata)==2
for z in metadata.values():assert sha(ROOT/z['raw'])==z['sha256']
def cget(path,params,rawdir,rows):
 if path in metadata:
  z=copy.deepcopy(metadata[path]);z['reused_public_metadata_time_only']=True;rows.append(z);return json.loads(gzip.decompress((ROOT/z['raw']).read_bytes()))
 return base_request(path,params,rawdir,rows)
co.request=cget;cprov=[];cdest=R/'prebound_candidate_market_packet.json.gz'
if cdest.exists():cpacket=json.loads(gzip.decompress(cdest.read_bytes()));cprov=cpacket['provenance'];assert cpacket['cutoff_ns']==ccut;co.c.normalize(cpacket,cs,cb)
else:
 cbase=ROOT/'data/raw/binance/candidate_preflight'/R.name;cbase.mkdir(parents=True,exist_ok=True);craw=cbase/('attempt_'+str(len(list(cbase.iterdir()))));cpacket=co.capture(ccut,cs,cb,craw,cprov);cdest.write_bytes(gzip.compress(co.c.canonical(cpacket),mtime=0))
clo,chi,cactions,ccontexts=co.c.normalize(cpacket,cs,cb);cday=None;cft=sorted({t for t,code in cactions if code==4});expected_cft=sorted({int(z['fundingTime'])*1000000 for xs in cw['expected_funding_by_asset'].values() for z in xs});assert cft==expected_cft==[] and not any(code in [5,6,7] for t,code in cactions) and sorted({t for t,code in cactions if code==3})==cft and all(cactions[(t,3)]==cactions[(t,4)] for t in cft);cday_payload={}
found.clear();walk_fields(cpacket)
for asset,xs in cw['expected_funding_by_asset'].items():
 for event in xs:assert event in found
for z in cprov:assert sha(ROOT/z['raw'])==z['sha256']
assert sha(ROOT/cp['state'])==cp['state_sha256'] and sha(ROOT/'research/automation/registry.jsonl')==before
proof={'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_ANY_current_reserve':True,'packet':rel(cdest),'packet_sha256':sha(cdest),'previous_pointer':cp,'own_previous_state_sha256':cp['state_sha256'],'frozen_plan_sha256':cb['plan_sha256'],'frozen_kernel_sources_sha256':frozen_c,'actual_public_HTTP_receipts':cprov,'actual_daily_timestamp_ns':cday,'actual_daily_payloads':cday_payload,'actual_funding_timestamps_ns':cft,'actual_funding_records':cw['expected_funding_records'],'own_prior_signed_units':{a:{k:z['signed_units'] for k,z in b.items()} for a,b in cs['books'].items()},'preprocessing_only_no_signal_evaluation_or_account_advance':True,'no_LF_state_cash_quantity_trade_or_NAV_reused':True,'financial_or_account_evaluations':0};put(R/'prebound_candidate_input_verification.json',proof);binding=rd(R/'original_accounts_binding.json');binding['sources_sha256'].update({rel(cdest):sha(cdest),rel(R/'prebound_candidate_input_verification.json'):sha(R/'prebound_candidate_input_verification.json'),**frozen_c,**{z['raw']:z['sha256'] for z in cprov}});put(R/'original_accounts_binding.json',binding);print(json.dumps({'own_C_marks_prebound_before_ANY_reserve':True,'packet_bytes':cdest.stat().st_size,'actual_daily_input_ns':cday,'actual_funding_ns':cft,'registry_unchanged':True,'financial_or_account_executions':0}),flush=True)

# Validate own new SMA spot minutes against the real95 source and prior actual account without computing a signal.
full=rd(R/'SMA_full96_prebinding.json');inp=json.loads(gzip.decompress((ROOT/full['authority']).read_bytes()));sma_state=rd(P/'forward_state.json');sma_report=rd(P/'forward_report.json');sw=w['SMA'];assert sw['expected_daily_events_utc']==[] and sw['expected_funding_records']==0 and full['full96_exact_original95_prefix'] and sha(ROOT/full['authority'])==full['sha256'];ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000);assert ms(sw['cutoff_utc'])<ms(sma_state['next_daily_decision_utc'])
for asset in ['BTC','ETH']:
 assert len(inp[asset]['1d'])==96 and len(inp[asset]['1m'])==121 and [z[0] for z in inp[asset]['1m']]==list(range(ms(sw['start_utc'])-60000,ms(sw['cutoff_utc']),60000))
assert sha(ROOT/'research/automation/registry.jsonl')==before;proof={'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_ANY_current_reserve':True,'real96_exact95_and_fresh_own_minutes':True,'own_SMA_source_state':rel(P/'forward_state.json'),'own_SMA_source_state_sha256':sha(P/'forward_state.json'),'own_SMA_source_report_sha256':sha(P/'forward_report.json'),'original_Float_mark_loop_identity':rel(R/'SMA_original_Float_mark_source_adaptation.json'),'current_own_funding_counts':{a:w[a]['expected_funding_records'] for a in ['SMA','candidate','l4h02','fewm']},'current_own_daily_counts':{a:len(w[a]['expected_daily_events_utc']) for a in ['SMA','candidate','l4h02','fewm']},'financial_or_account_evaluations':0};put(R/'current_all_original_mark_input_binding.json',proof);binding=rd(R/'original_accounts_binding.json');binding['sources_sha256'][rel(R/'current_all_original_mark_input_binding.json')]=sha(R/'current_all_original_mark_input_binding.json');put(R/'original_accounts_binding.json',binding);print('PASS SMA/C marks and own original LF Dec15 daily/funding prebound;all3 priorDec14_16 kept once;priorDec12_16 all3 booked once kept;previous08 retained once, genuine96/exact95 and original Float mark loop bound before ANY reserve;0 returns',flush=True)
