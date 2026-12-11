"""Complete parameter and exact graph inventory, without financial calculations."""
import copy,itertools
from common import *
P=ROOT/'research/experiments/20261211T012816Z';p=json.loads((P/'plan.json').read_text());rs=reg.read_records(ROOT/'research/automation/registry.jsonl');axes={'BTC': [0.03, 0.030625, 0.03125], 'ETH': [.006875,.0075,.008125]};keys={'BTC':'return_hurdle','ETH':'entry_funding_volatility_ratio'};base={'BTC':'3b6729451be120a0eab4f2d161ef00701354d734eabf058e37a63ff2caddbe5a','ETH':'21f58648102bac0fe4ca394cf9c39450ace80908e5c7763a896d7054e93c529d'};requests=[];banks={a:{} for a in axes}
for a,values in axes.items():
 sp=rs[base[a]]['spec']
 for value in values:
  q=copy.deepcopy(sp['parameters']);q[keys[a]]=value
  if a=='ETH':q.update(lookback_days=5,trend_lookback_days=16,trend_window_days=16,trend_decay_numerator=15,trend_decay_denominator=17,trend_slope_lag_days=3,trend_slope_hurdle_fraction=.0075,entry_volatility_window_days=6,entry_volatility_ceiling=.05625,exit_buffer_fraction=.0075,entry_funding_budget_volatility_window_days=9,return_hurdle=.02,long_entry_return_hurdle=.02,short_entry_return_hurdle=.02,entry_direction_mode='both_sides',entry_funding_settlement_count=4,entry_funding_max_age_hours=36)
  q.update(fixed_entry_notional_usdt={'BTC':875,'ETH':3500}[a],raw_entry_notional_fraction_of_initial_capital={'BTC':875,'ETH':3500}[a]/q['initial_capital_usdt']);matches=[]
  for fp,z in rs.items():
   other=z.get('spec',{});old=copy.deepcopy(other.get('parameters',{}));old['entry_direction_mode']='both_sides' if old.get('entry_direction_mode') in [None,'both_sides','long_short','long_and_short'] else old.get('entry_direction_mode');candidate=copy.deepcopy(q);candidate['entry_direction_mode']='both_sides' if candidate.get('entry_direction_mode') in [None,'both_sides','long_short','long_and_short'] else candidate.get('entry_direction_mode')
   if other.get('universe')==sp['universe'] and all(candidate.get(k)==old.get(k) for k in set(candidate)|set(old) if k not in {'persistence','prior_370day_source_fingerprint'}):matches.append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report'),'report_sha256':z.get('report_sha256')})
  active=[z for z in matches if z['result_available'] or z['status']=='reserved'];assert len(active)<=1 and all(z['result_available'] for z in active)
  if active:assert sha(ROOT/active[0]['report'])==active[0]['report_sha256'];banks[a][value]=active[0]['fingerprint']
  requests.append({'asset':a,'value':value,'key':keys[a],'N':q['fixed_entry_notional_usdt'],'complete_parameters':q,'baseline_spec':sp,'complete_matches':matches,'actual_fingerprint':active[0]['fingerprint'] if active else None})
def graphkey(xs):return tuple(sorted((x['fingerprint'],str(core.D(str(x['weight'])).normalize())) for x in xs))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and q.get('initial_capital_usdt')==18750 and (z.get('result_available') or z['status']=='reserved'):index.setdefault(graphkey(sp['components']),[]).append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report')})
grid=[]
for w,k in itertools.product(axes['BTC'],axes['ETH']):
 components=[{'fingerprint':banks['BTC'][w],'weight':1},{'fingerprint':banks['ETH'][k],'weight':1}] if w in banks['BTC'] and k in banks['ETH'] else None;matches=index.get(graphkey(components),[]) if components else [];assert len(matches)<=1 and all(z['result_available'] for z in matches);grid.append({'W':w,'K':k,'components_if_actual':components,'exact_actual_graph_matches':matches})
out={'passed':True,'all_registry_IDs_read':len(rs),'axes':axes,'keys':keys,'native_requests':requests,'graph_grid':grid,'raw_bank_weights':[1,1],'bank_capitals_usdt':[3750,15000],'new_native':sum(not z['actual_fingerprint'] for z in requests),'new_parents':sum(not z['exact_actual_graph_matches'] for z in grid),'no_market_account_or_economic_calculations':True};put(R/'signal_inventory.json',out);print(json.dumps({k:out[k] for k in ['all_registry_IDs_read','new_native','new_parents']}),flush=True)
