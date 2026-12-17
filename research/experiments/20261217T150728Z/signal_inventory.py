"""Read full registry and locate exact native banks and genuinely new joint graphs; no performance calculation."""
import copy,itertools
from common import *
P=ROOT/'research/experiments/20261217T130403Z';old=json.loads((P/'plan.json').read_text());rs=reg.read_records(ROOT/'research/automation/registry.jsonl');base={'BTC':old['baseline_BTC_native_fingerprint'],'ETH':old['baseline_native_fingerprint']};proposed=json.loads((R/'round_work_plan.json').read_text());attempted=[]
def key(xs):return tuple(sorted((x['fingerprint'],str(core.D(str(x['weight'])).normalize())) for x in xs))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and q.get('initial_capital_usdt')==18750 and (z.get('result_available') or z['status']=='reserved'):index.setdefault(key(sp['components']),[]).append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report')})
for Saxis in [proposed['primary_axes']['ETH_TREND_WINDOWS'],*proposed['novelty_only_fallback_ETH_windows']]:
 axes={'BTC_ENTRY_VOL_WINDOWS':proposed['primary_axes']['BTC_ENTRY_VOL_WINDOWS'],'ETH_TREND_WINDOWS':Saxis};requests=[];banks={'BTC':{},'ETH':{}}
 for a,w,k in [*[('BTC',v,None) for v in axes['BTC_ENTRY_VOL_WINDOWS']],*[('ETH',None,s) for s in Saxis]]:
  sp=rs[base[a]]['spec'];q=copy.deepcopy(sp['parameters']);value=str(w if a=='BTC' else k)
  if a=='BTC':q.update(lookback_days=29,return_hurdle=.03,exit_buffer_fraction=.0075,entry_volatility_window_days=w,entry_volatility_ceiling=.0275,entry_directional_confirmation_lookback_days=5,entry_directional_confirmation_hurdle=.0025,entry_directional_confirmation_scope='new_or_reversed_position_only',entry_directional_confirmation_rule='strict_direction_times_completed_recent_ROC_above_hurdle')
  else:q.update(trend_lookback_days=k,trend_window_days=k,trend_decay_numerator=k-1,trend_decay_denominator=k+1)
  matches=[]
  for fp,z in rs.items():
   other=z.get('spec',{});candidate=copy.deepcopy(q);past=copy.deepcopy(other.get('parameters',{}))
   for x in [candidate,past]:x['entry_direction_mode']='both_sides' if x.get('entry_direction_mode') in [None,'both_sides','long_short','long_and_short'] else x.get('entry_direction_mode')
   if other.get('kind')=='strategy' and other.get('universe')==sp['universe'] and other.get('market')==sp['market'] and other.get('timeframe')==sp['timeframe'] and all(candidate.get(t)==past.get(t) for t in set(candidate)|set(past) if t not in {'persistence','prior_370day_source_fingerprint'}):matches.append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report'),'report_sha256':z.get('report_sha256')})
  active=[z for z in matches if z['result_available'] or z['status']=='reserved'];assert len(active)<=1 and all(z['result_available'] for z in active)
  if active:assert sha(ROOT/active[0]['report'])==active[0]['report_sha256'];banks[a][value]=active[0]['fingerprint']
  requests.append({'asset':a,'value':value,'W':w,'K':k,'N':q['fixed_entry_notional_usdt'],'complete_parameters':q,'baseline_spec':sp,'complete_matches':matches,'actual_fingerprint':active[0]['fingerprint'] if active else None})
 grid=[]
 for w,k in itertools.product(axes['BTC_ENTRY_VOL_WINDOWS'],axes['ETH_TREND_WINDOWS']):
  components=[{'fingerprint':banks['BTC'][str(w)],'weight':1},{'fingerprint':banks['ETH'][str(k)],'weight':1}] if str(w) in banks['BTC'] and str(k) in banks['ETH'] else None;matches=index.get(key(components),[]) if components else [];assert len(matches)<=1 and all(z['result_available'] for z in matches);grid.append({'W':w,'K':k,'components_if_actual':components,'exact_actual_graph_matches':matches})
 newnative=sum(not z['actual_fingerprint'] for z in requests);newparents=sum(not z['exact_actual_graph_matches'] for z in grid);attempted.append({'axes':axes,'new_native':newnative,'new_parents':newparents})
 eth_paths=set()
 for req in requests:
  if req['asset']=='ETH' and req['actual_fingerprint']:
   saved=json.loads((ROOT/rs[req['actual_fingerprint']]['report']).read_text());bank=next(c for c in saved['configs'].values()if c['fingerprint']==req['actual_fingerprint']);eth_paths.add(tuple(bank['scenes'][str(k)]['NAV_sha256_f64le']for k in [1,2,3]))
 attempted[-1]['distinct_complete_actual_ETH_paths']=len(eth_paths)
 if newparents and newnative<=1 and len(eth_paths)>=3-newnative:break
assert newparents>0 and newnative<=1 and len(eth_paths)>=3-newnative and all(z['actual_fingerprint'] for z in requests if z['asset']=='BTC');put(R/'signal_inventory.json',{'passed':True,'all_registry_IDs_read':len(rs),'axes':axes,'novelty_only_attempted_batches':attempted,'native_requests':requests,'graph_grid':grid,'raw_bank_weights':[1,1],'bank_capitals_usdt':[3750,15000],'new_native':newnative,'new_parents':newparents,'no_market_account_or_economic_calculations':True});print(json.dumps({'all_registry_IDs_read':len(rs),'selected_axes':axes,'new_native':newnative,'new_parents':newparents,'exact_actual_native_banks_reused':sum(bool(z['actual_fingerprint']) for z in requests)}),flush=True)
