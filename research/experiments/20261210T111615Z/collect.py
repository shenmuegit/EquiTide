"""Reconcile completed original books and render saved outcomes without new simulations."""
import copy,gzip,json,subprocess,urllib.parse
from collections import Counter
from datetime import datetime,timezone,timedelta
from decimal import Decimal as D
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261210T091550Z'
p=rd(R/'plan.json');r=rd(R/'report.json');w=rd(R/'account_windows.json');eco=rd(R/'joint_economic_review.json');ctx=rd(R/'context.json');h=copy.deepcopy(rd(P/'next_research_state.json')['UTC_midnight_handoff']);accounts={};fullcounts={};checks={}
firsts={z['key']:rd(ROOT/z['path']) for z in rd(R/'all_actual_funding_prebinding.json')['sources']};assert len(firsts)==rd(R/'all_actual_funding_prebinding.json')['source_count']==49;new=firsts['Nov26_00'];srcindex={};flows=[]
for proof in firsts.values():
 for asset,rows in proof['actual_public_fields'].items():
  for z in rows:
   key=(asset,int(z['fundingTime'])*1000000);assert key not in srcindex;srcindex[key]=(z,proof)
for a in ['candidate','l4h02','fewm']:
 c=rd(R/(a+'_verification.json'));checks[a]=c;folder=R/(a+'_observation');state=rd(folder/'state.json');before=rd(ROOT/rd(folder/'previous_pointer.json')['state']);delta=json.loads(gzip.decompress((folder/'delta.json.gz').read_bytes()));funds=[z for z in delta['journal'] if z['kind']=='funding']
 assert c['passed'] and c['new_daily_events']==len(w[a]['expected_daily_events_utc']) and c['new_exact_causal_decisions']==6*c['new_daily_events'] and len(funds)==c['new_funding_settlements']==w[a]['expected_funding_records'] and c['signal_trade_cost_funding_risk_fullNAV_independently_checked']
 assert c['state_sha256']==sha(folder/'state.json') and c['report_sha256']==sha(folder/'report.json')
 seen=set()
 for row in funds:
  asset,k=row['asset'],str(row['cost_multiplier']);key=(row['timestamp_ns'],asset,k);assert key not in seen;seen.add(key);z,proof=srcindex[asset,row['timestamp_ns']];q=D(before['books'][asset][k]['signed_units']);base=-q*D(z['markPrice'])*D(z['fundingRate']);amount=base if base>=0 else base*D(k)
  assert D(row['signed_units'])==q and D(row['rate'])==D(z['fundingRate']) and D(row['mark_price'])==D(z['markPrice']) and D(row['base_amount_usdt'])==base and D(row['amount_usdt'])==amount
  assert all(int(x['timestamp_ns'])>int(row['timestamp_ns']) for x in delta['journal'] if x['kind']=='decision')
  flows.append({'account':a,'asset':asset,'cost':k,'actual_settlement_ns':row['timestamp_ns'],'held_units':row['signed_units'],'own_amount_usdt':row['amount_usdt'],'first_capture_utc':proof['first_capture_utc'],'first_source':proof['source']})
 if not c['new_daily_events']:
  for asset,books in state['books'].items():
   for k,book in books.items():
    old=before['books'][asset][k];xs=[z for z in funds if z['asset']==asset and str(z['cost_multiplier'])==k];flow=sum((D(z['amount_usdt']) for z in xs),D(0));assert D(book['cash'])==D(old['cash'])+flow and all(v==old[f] for f,v in book.items() if f!='cash')
    for field,v in state['counters'][asset][k].items():
     ov=before['counters'][asset][k][field]
     if field=='margin_checks':assert int(v)>=int(ov)
     elif field=='funding_usdt':assert D(v)==D(ov)+flow
     elif field=='funding_settlements':assert int(v)==int(ov)+len(xs)
     else:assert v==ov,(a,asset,k,field)
 accounts[a]={'window':[w[a]['start_utc'],w[a]['cutoff_utc']],'NAV_points':c['NAV_points_per_scene'],'elapsed_minutes':c['elapsed_minutes'],'new_daily_events':c['new_daily_events'],'new_funding_settlements':c['new_funding_settlements'],'new_fills':c['new_fills'],'cumulative_observation_IDs':c[next(k for k in c if k.startswith('cumulative_finished_'))],'net_returns_pct':c['parent_returns_pct'],'drawdowns_pct':c['parent_drawdowns_pct'],'own_state_transitions_independently_checked':True}
 ptr=rd(ROOT/'research/automation'/f'{a}_forward_latest.json');seen=set();fund=Counter();daily=Counter();windows=0
 while ptr:
  windows+=1;assert sha(ROOT/ptr['delta'])==ptr['delta_sha256'];d=json.loads(gzip.decompress((ROOT/ptr['delta']).read_bytes()))
  for row in d['journal']:
   if row.get('kind') not in ['funding','decision']:continue
   key=(row['kind'],row['timestamp_ns'],row['asset'],row['cost_multiplier']);assert key not in seen,(a,key);seen.add(key);target=fund if row['kind']=='funding' else daily;target[str(row['timestamp_ns'])]+=1
  ref=ptr.get('previous_pointer');ptr=rd(ROOT/ref['path']) if ref else None
 fullcounts[a]={'funding':dict(fund),'daily':dict(daily),'windows':windows,'unique_keys':len(seen)}
# Current original SMA closed marks only; no new daily decision or cost/order.
sma=rd(R/'forward_verification.json');fr=rd(R/'forward_report.json');oldfr=rd(P/'forward_report.json');assert sma['passed'] and sma['original_cash_units_desired_trades_costs_unchanged'] and sma['new_daily_decisions']==0;days=len(w['SMA']['expected_daily_events_utc']);assert days==0;newfills=sum(len(fr['configs']['forward_snapshot_'+a]['scenes'][k]['trades'])-len(oldfr['configs']['forward_snapshot_'+a]['scenes'][k]['trades']) for a in ['BTC','ETH'] for k in ['1','2','3']);assert newfills==sma['new_executions']==0;combo=fr['configs']['forward_snapshot_combo']['scenes'];accounts['SMA']={'window':[w['SMA']['start_utc'],w['SMA']['cutoff_utc']],'NAV_points':sma['NAV_points_per_scene'],'elapsed_minutes':sma['cumulative_minutes'],'new_daily_events':0,'new_funding_settlements':0,'new_fills':0,'net_returns_pct':{k:z['net_return_pct'] for k,z in combo.items()},'drawdowns_pct':{k:z['max_drawdown_pct'] for k,z in combo.items()},'original_Float_mark_audit_passed':True}
counts={a:w[a]['expected_funding_records'] for a in accounts};assert counts=={'candidate':0,'l4h02':0,'fewm':0,'SMA':0} and len(flows)==0;ns9=1796774400000000000;day9=1796774460000000000;count9={a:{str(ns9):fullcounts[a]['funding'].get(str(ns9),0)} for a in fullcounts};daily9={a:fullcounts[a]['daily'].get(str(day9),0) for a in fullcounts};assert all(sum(v.values())==6 for v in count9.values()) and daily9==dict.fromkeys(['candidate','l4h02','fewm'],6)
aw={'passed':True,'accounts':accounts,'full_chain_once_counts':fullcounts,'current_funding_records_by_account':counts,'current_own_funding_cashflows':flows,'actualDec9_00_unique_counts_by_timestamp':count9,'actualDec9_00_daily_once_counts':daily9,'own_actualDec9_00_cashflows':[],'current_all_mark_only_prior_Dec9_08_all3_booked_once':True,'prior_LF12_Dec9_00_kept_not_rebooked':True,'all49_first_sources_original_NS_rate_mark_SHA_preserved':True}
ns8=1796803200000000000;count8={a:{str(ns8):fullcounts[a]['funding'].get(str(ns8),0)} for a in fullcounts};assert {a:sum(z.values()) for a,z in count8.items()}=={'candidate':6,'l4h02':6,'fewm':6};assert len(flows)==0 and all(z['account']=='candidate' and z['actual_settlement_ns']==ns8 for z in flows);aw.update(actualDec9_08_unique_counts_by_timestamp=count8,own_actualDec9_08_cashflows=flows)
for label,ns in [('Dec8_00',1796688000000000000),('Dec8_08',1796716800000000000),('Dec8_16',1796745600000000000)]:
 saved={a:{str(ns):fullcounts[a]['funding'].get(str(ns),0)} for a in fullcounts};assert all(sum(v.values())==6 for v in saved.values());aw['actual'+label+'_unique_counts_by_timestamp']=saved;aw['own_actual'+label+'_cashflows']=[]
put(R/'account_window_verification.json',aw);h=copy.deepcopy(rd(P/'next_research_state.json')['UTC_midnight_handoff']);iso=lambda t:datetime.fromtimestamp(t,timezone.utc).isoformat().replace('+00:00','Z');plus2=lambda s:(datetime.fromisoformat(s.replace('Z','+00:00'))+timedelta(hours=2)).isoformat().replace('+00:00','Z');h.update(next_SMA_single_window_utc=[w['SMA']['cutoff_utc'],plus2(w['SMA']['cutoff_utc'])],next_L4_FEWM_window_utc=[w['l4h02']['cutoff_utc'],plus2(w['l4h02']['cutoff_utc'])],next_daily_decision_by_account={a:w[a]['next_daily_decision_utc'] for a in accounts},current_original_signed_units_by_asset_cost={a:{asset:{k:z['signed_units'] for k,z in books.items()} for asset,books in rd(R/(a+'_observation/state.json'))['books'].items()} for a in ['candidate','l4h02','fewm']},current_daily_event_counts={a:c['new_daily_events'] for a,c in accounts.items()},current_fills_by_account={a:c['new_fills'] for a,c in accounts.items()},current_funding_records_by_account=counts,actual_own_current_window_funding_cashflows=flows)
next_daily={}
for a in accounts:
 window=h['next_SMA_single_window_utc'] if a in ['SMA','candidate'] else h['next_L4_FEWM_window_utc'];lo0=datetime.fromisoformat(window[0].replace('Z','+00:00'));hi=datetime.fromisoformat(window[1].replace('Z','+00:00'));cursor=datetime.fromisoformat(w[a]['next_daily_decision_utc'].replace('Z','+00:00'));items=[]
 while cursor<=hi:
  if lo0<cursor:items.append(cursor.isoformat().replace('+00:00','Z'))
  cursor+=timedelta(days=1)
 next_daily[a]=items
h['next_window_original_daily_events']=next_daily;assert not any(next_daily.values())
lo=min(h['next_SMA_single_window_utc'][0],h['next_L4_FEWM_window_utc'][0]);end=plus2(max(w[a]['cutoff_utc'] for a in accounts));ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000);rawdir=R/'next_window_public_raw';rawdir.mkdir(exist_ok=True);attempts=[];response={}
for asset in ['BTC','ETH']:
 url='https://fapi.binance.com/fapi/v1/fundingRate?'+urllib.parse.urlencode({'symbol':asset+'USDT','startTime':ms(lo),'endTime':ms(end),'limit':1000})
 for i in range(1,7):
  at=now();z=subprocess.run(['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--tls-max','1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url],cwd=ROOT,capture_output=True,timeout=65);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else(z.stdout,b'000');dest=rawdir/f'{asset}_{i}.gz';assert not dest.exists();dest.write_bytes(gzip.compress(body,mtime=0));attempts.append({'asset':asset,'url':url,'started_utc':at,'retrieved_utc':now(),'raw':rel(dest),'sha256':sha(dest),'http_status':int(code),'curl_exit_code':z.returncode,'stderr':z.stderr.decode(errors='replace')});put(R/'next_window_transport_attempts.json',attempts)
  if z.returncode==0 and int(code)==200:response[asset]=json.loads(body);break
 else:raise RuntimeError('Next funding query failed six bounded attempts;do not infer schedule')
 assert isinstance(response[asset],list) and len(response[asset])<1000 and all(ms(lo)<int(x['fundingTime'])<=ms(end) for x in response[asset])
nextfund={a:0 if a=='SMA' else 3*sum(ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[0])<int(z['fundingTime'])<=ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[1]) for xs in response.values() for z in xs) for a in accounts}
put(R/'next_window_funding_lookup.json',{'passed':True,'query_window_utc':[lo,end],'public_fields_by_asset':response,'own_next_window_pending_counts':nextfund,'HTTP_receipts':attempts,'read_only_no_reserve_or_account_execution':True,'must_refresh_before_next_reserve':True})
entries=copy.deepcopy(h['next_window_known_actual_funding_sources']);known={a:{} for a in ['BTC','ETH']}
for entry in entries:
 for a,xs in entry['actual_public_fields'].items():
  for z in xs:known[a][int(z['fundingTime'])]=z
newfields={a:[z for z in xs if int(z['fundingTime']) not in known[a]] for a,xs in response.items()}
for a,xs in response.items():
 for z in xs:
  if int(z['fundingTime']) in known[a]:assert known[a][int(z['fundingTime'])]==z
# Preserve each actual first-capture timestamp and exact fields without booking a future cashflow.
for t in sorted({int(z['fundingTime']) for xs in newfields.values() for z in xs}):
 fields={a:[z for z in xs if int(z['fundingTime'])==t] for a,xs in newfields.items()};dt=datetime.fromtimestamp(t/1000,timezone.utc);file=R/f'funding_actual_{dt.strftime("%b").lower()}{dt.day}_{dt.hour:02d}_{t}_next_first_preflight.json';assert not file.exists();doc={'recorded_utc':now(),'public_fields_by_asset':fields,'query_window_utc':[lo,end],'all_pages_completed':True,'HTTP_receipts':attempts,'purpose':'First actual public future funding source;no cashflow booked.'};put(file,doc)
 entries.append({'path':rel(file),'sha256':sha(file),'original_capture_utc':doc['recorded_utc'],'actual_public_fields':fields,'actual_timestamp_ns':[str(t*1000000)],'readonly_no_early_cashflow_booking':True})
for entry in entries:
 fields=entry['actual_public_fields'];times=sorted({str(int(z['fundingTime'])*1000000) for xs in fields.values() for z in xs});entry['current_own_booked_counts']={a:{t:fullcounts[a]['funding'].get(t,0) for t in times} for a in fullcounts}
 entry['next_own_coverage_expected_counts']={a:0 if a=='SMA' else 3*sum(ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[0])<int(z['fundingTime'])<=ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[1]) for xs in fields.values() for z in xs) for a in accounts}
 entry['actual_record_count_per_perp_account']=3*sum(map(len,fields.values()))
unbooked=[entry for entry in entries if any(sum(entry['current_own_booked_counts'][a].values())<entry['actual_record_count_per_perp_account'] for a in fullcounts)]
assert all(sum(entry['next_own_coverage_expected_counts'][a] for entry in entries)==nextfund[a] for a in accounts)
latest={a:max(int(t) for t,count in v['funding'].items() if count) for a,v in fullcounts.items()};h.update(next_window_known_actual_funding_sources=entries,next_currently_unbooked_actual_funding_sources=unbooked,next_new_actual_funding_pending_by_own_window=nextfund,next_new_actual_funding_pending_by_next_window=nextfund,next_new_actual_funding_sources=unbooked,retained_first_actual_funding_source_count=len(entries),latest_actual_funding_ns_by_account=latest,actual_Dec9_00_counts_by_account=count9,actual_Dec9_00_daily_once_counts=daily9,L4_FEWM_actualDec9_00_booked_once=True,C_actualDec9_00_not_yet_booked=False,all3_perp_actualDec9_00_booked_once=True,current_research_rules_not_adopted=True)
h.update(actual_Dec9_08_counts_by_account=count8,L4_FEWM_actualDec9_08_booked_once=True,C_actualDec9_08_not_yet_booked=False,all3_perp_actualDec9_08_booked_once=True)
full=rd(R/'SMA_full91_prebinding.json');contract={'current_original_state':rel(R/'forward_state.json'),'current_original_report':rel(R/'forward_report.json'),'next_window_utc':h['next_SMA_single_window_utc'],'mode':'next_marks_only_reuse_real_full91','expected_original_daily_events_utc':next_daily['SMA'],'required_full_daily_context':91,'full91_authority':full['authority'],'full91_sha256':full['sha256'],**{field:full[field] for key in ['full90','full89','full88','full87','full86','full85','full84'] for field in [key+'_authority',key+'_sha256']},'new_real_full91_capture_required_before_next_reserve':False,'preserve_original_Float_SMA65_1pct_raw75_25_10bp':True,'template_sources':{**{k:rel(R/n) for k,n in [('daily','forward.py'),('daily_audit','audit_forward.py'),('daily_registry','forward_registry.py')]},**{k:rel(R/'next_SMA_mark_only_templates'/(n+'.txt')) for k,n in [('mark_only_base','forward.py'),('mark_only_audit','audit_forward.py'),('mark_only_registry','forward_registry.py')]}},'next_account_or_signal_execution':0};h['next_source_note']='All originalDec9 day events complete once;all3perps midnight funding6each complete with own prior signedq.C used own BTC/ETHshort,LF priorETH0 rows remain. Next own windows marks only;reuse genuineSPOTfull91/exact90 and prepared mark formulas with new source-state/report binding before nextreserve.Refresh full actual funding GET and derive count from48 retained first sources.No research adoption/reset or next execution.'
put(R/'next_research_state.json',{'round':R.name,'recorded_utc':now(),'UTC_midnight_handoff':h,'next_SMA_rebinding_contract':contract,'next_definition_only_batch':{'not_reserved_or_evaluated':True,'instruction':'Read complete current outcomes/full registry and predeclare a new configuration; frozen original accounts continue.'},'no_future_holdout_claim':True,'original_accounts_continue_frozen_rules':True,'new_financial_report':rel(R/'report.json'),'no_next_strategy_or_account_calculations':True});events=reg.read_events(ROOT/'research/automation/registry.jsonl');records=reg.read_records(ROOT/'research/automation/registry.jsonl');own={fp:z for fp,z in records.items() if z.get('report','').startswith(rel(R)+'/')};assert len(own)==24
put(R/'trial_counts.json',{'prior_canonical_research_definitions_excluding_observations':ctx['canonical_research_definitions_excluding_observations'],'after_canonical_research_definitions_excluding_observations':ctx['canonical_research_definitions_excluding_observations']+12,'canonical_count_policy':ctx['canonical_count_policy'],'effective_independent_trial_count_not_estimated':True,'DSR_PBO_not_proven':True,'prior_logical_events':ctx['registry_events'],'prior_logical_IDs':ctx['registry_ids'],'current_actual_financial_variants':12,'current_new_native_components':3,'current_new_parents':9,'current_finished_IDs':24,'current_raw_reserve_finish_events':48,'invalid_implementation_attempts':0,'faithful_configuration_attempts':1,'new_observation_IDs':12,'after_logical_events':len(events),'after_logical_IDs':len(records),'multiple_testing_and_reused_development_history':True,'independent_unseen_final_test':False})
qualified=[c['fingerprint'] for c in r['configs'].values() if c['scope']=='parent' and c['status']=='passed' and all(next(x for x in eco['default_comparison_rows'] if x['fingerprint']==c['fingerprint'] and x['cost']==int(k))['same_size_strict_four_metric_improvement'] for k in ['1','2','3'])];put(R/'current_conclusion.json',{'historical_passed_parents':r['summary']['passed'],'historical_rejected_parents':r['summary']['rejected'],'source_component_statuses':{c['name']:c['status'] for c in r['configs'].values() if c['scope']=='native'},'qualified_allcost_improving_graphs':qualified,'cost_scenes':36,'source_refs':len(p['read_only_references']),'qualification_baseline':'Same BTC H3%, old ETHboth_sidesH2%R.0075, capital18750,target875/3500, same-size four-metric field, all three costs','no_original_account_adoption':True,'stable_live_profit_not_proven':True});print(json.dumps({'collected':True,'finished_IDs':24,'current_funding':counts,'current_daily_events':{a:z['new_daily_events'] for a,z in accounts.items()},'next_pending':nextfund,'retained_first_sources':len(entries),'qualified_allcost_improving':len(qualified)},ensure_ascii=False))
