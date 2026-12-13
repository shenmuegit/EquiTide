"""Exact joint ETH definitions;complete ledger read,zero financial calculations."""
import copy,itertools
from common import *
P=ROOT/'research/experiments/20261213T201051Z';rs=reg.read_records(ROOT/'research/automation/registry.jsonl');axes={'BTC_PRIMARY_LOOKBACK_DAYS': [28, 29, 30], 'BTC_PRIMARY_RETURN_HURDLES': [0.02875, 0.03, 0.03125]};base={'BTC':json.loads((P/'plan.json').read_text())['baseline_BTC_native_fingerprint'],'ETH':json.loads((P/'plan.json').read_text())['baseline_native_fingerprint']};requests=[];banks={'BTC':{},'ETH':{}}
for a,w,k in [('ETH',None,None),*[('BTC',w,k) for w,k in itertools.product(axes['BTC_PRIMARY_LOOKBACK_DAYS'],axes['BTC_PRIMARY_RETURN_HURDLES'])]]:
 sp=rs[base[a]]['spec'];q=copy.deepcopy(sp['parameters']);value='fixed' if a=='ETH' else str(w)+':'+str(k)
 if a=='BTC':q.update(lookback_days=w,return_hurdle=k,exit_buffer_fraction=.005,entry_volatility_window_days=10,entry_volatility_ceiling=.0275,entry_directional_confirmation_lookback_days=5,entry_directional_confirmation_hurdle=.0025,entry_directional_confirmation_scope='new_or_reversed_position_only',entry_directional_confirmation_rule='strict_direction_times_completed_recent_ROC_above_hurdle')
 matches=[]
 for fp,z in rs.items():
  other=z.get('spec',{});old=copy.deepcopy(other.get('parameters',{}));candidate=copy.deepcopy(q)
  for v in [old,candidate]:v['entry_direction_mode']='both_sides' if v.get('entry_direction_mode') in [None,'both_sides','long_short','long_and_short'] else v.get('entry_direction_mode')
  if other.get('kind')=='strategy' and other.get('universe')==sp['universe'] and all(candidate.get(t)==old.get(t) for t in set(candidate)|set(old) if t not in {'persistence','prior_370day_source_fingerprint'}):matches.append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report'),'report_sha256':z.get('report_sha256')})
 active=[z for z in matches if z['result_available'] or z['status']=='reserved'];assert len(active)<=1 and all(z['result_available'] for z in active)
 if active:assert sha(ROOT/active[0]['report'])==active[0]['report_sha256'];banks[a][value]=active[0]['fingerprint']
 requests.append({'asset':a,'value':value,'W':w,'K':k,'N':q['fixed_entry_notional_usdt'],'complete_parameters':q,'baseline_spec':sp,'complete_matches':matches,'actual_fingerprint':active[0]['fingerprint'] if active else None})
def graphkey(xs):return tuple(sorted((x['fingerprint'],str(core.D(str(x['weight'])).normalize())) for x in xs))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and q.get('initial_capital_usdt')==18750 and (z.get('result_available') or z['status']=='reserved'):index.setdefault(graphkey(sp['components']),[]).append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report')})
grid=[]
for w,k in itertools.product(axes['BTC_PRIMARY_LOOKBACK_DAYS'],axes['BTC_PRIMARY_RETURN_HURDLES']):
 value=str(w)+':'+str(k);components=[{'fingerprint':banks['BTC'][value],'weight':1},{'fingerprint':banks['ETH']['fixed'],'weight':1}] if value in banks['BTC'] else None;matches=index.get(graphkey(components),[]) if components else [];assert len(matches)<=1 and all(z['result_available'] for z in matches);grid.append({'W':w,'K':k,'components_if_actual':components,'exact_actual_graph_matches':matches})
put(R/'signal_inventory.json',{'passed':True,'all_registry_IDs_read':len(rs),'axes':axes,'native_requests':requests,'graph_grid':grid,'raw_bank_weights':[1,1],'bank_capitals_usdt':[3750,15000],'fixed_BTC_primary_H':.03,'new_native':sum(not z['actual_fingerprint'] for z in requests),'new_parents':sum(not z['exact_actual_graph_matches'] for z in grid),'no_market_account_or_economic_calculations':True});print(json.dumps({'all_registry_IDs_read':len(rs),'new_native':sum(not z['actual_fingerprint'] for z in requests),'new_parents':sum(not z['exact_actual_graph_matches'] for z in grid)}),flush=True)
