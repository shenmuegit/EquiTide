"""Exact joint ETH definitions;complete ledger read,zero financial calculations."""
import copy,itertools
from common import *
P=ROOT/'research/experiments/20261213T121026Z';rs=reg.read_records(ROOT/'research/automation/registry.jsonl');axes={'ETH_FUNDING_BUDGET_RATIOS': [0.00625, 0.0075, 0.00875], 'ETH_FUNDING_BUDGET_VOLATILITY_DAYS': [7, 8, 9]};base={'BTC':'3b6729451be120a0eab4f2d161ef00701354d734eabf058e37a63ff2caddbe5a','ETH':'00f133e0f26ab3fb1e1d3abd9744b41d21143fba8d36ba14b3e81447ebb258b2'};requests=[];banks={'BTC':{},'ETH':{}}
for a,w,k in [('BTC',None,None),*[('ETH',w,k) for w,k in itertools.product(axes['ETH_FUNDING_BUDGET_RATIOS'],axes['ETH_FUNDING_BUDGET_VOLATILITY_DAYS'])]]:
 sp=rs[base[a]]['spec'];q=copy.deepcopy(sp['parameters']);value=.03 if a=='BTC' else str(w)+':'+str(k)
 if a=='ETH':q.update(trend_lookback_days=16,trend_window_days=16,trend_decay_numerator=15,trend_decay_denominator=17,entry_volatility_window_days=6,entry_volatility_ceiling=.05625,trend_slope_lag_days=5,exit_buffer_fraction=.0075,entry_funding_budget_volatility_window_days=k,entry_funding_volatility_ratio=w,entry_funding_settlement_count=5,entry_funding_max_age_hours=60,return_hurdle=.022,long_entry_return_hurdle=.022,short_entry_return_hurdle=.022,lookback_days=4)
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
for w,k in itertools.product(axes['ETH_FUNDING_BUDGET_RATIOS'],axes['ETH_FUNDING_BUDGET_VOLATILITY_DAYS']):
 value=str(w)+':'+str(k);components=[{'fingerprint':banks['BTC'][.03],'weight':1},{'fingerprint':banks['ETH'][value],'weight':1}] if value in banks['ETH'] else None;matches=index.get(graphkey(components),[]) if components else [];assert len(matches)<=1 and all(z['result_available'] for z in matches);grid.append({'W':w,'K':k,'components_if_actual':components,'exact_actual_graph_matches':matches})
put(R/'signal_inventory.json',{'passed':True,'all_registry_IDs_read':len(rs),'axes':axes,'native_requests':requests,'graph_grid':grid,'raw_bank_weights':[1,1],'bank_capitals_usdt':[3750,15000],'fixed_BTC_primary_H':.03,'new_native':sum(not z['actual_fingerprint'] for z in requests),'new_parents':sum(not z['exact_actual_graph_matches'] for z in grid),'no_market_account_or_economic_calculations':True});print(json.dumps({'all_registry_IDs_read':len(rs),'new_native':sum(not z['actual_fingerprint'] for z in requests),'new_parents':sum(not z['exact_actual_graph_matches'] for z in grid)}),flush=True)
