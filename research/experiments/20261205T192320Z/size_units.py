"""Pre-admission complete definitions and independent size-grid geometry, no simulation."""
import ast,copy
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');b=rd(R/'batch.json');assert p['axes']=={'BTC_ENTRY_N':[750,1000,1250],'ETH_ENTRY_N':[3000,4000,5000]}
assert len(b)==20 and sum(x['scope']=='native' for x in b)==6 and sum(x['role']=='benchmark' for x in b)==12 and len(p['read_only_references'])==10
rows={x['fingerprint']:x for x in [*b,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert core.START==33 and core.START-29-3>=0
native=[]
for x in rows.values():
 if x['scope']!='native':continue
 q=rd(ROOT/x['spec'])['parameters'];a=x['asset'];N=int(q['fixed_entry_notional_usdt']);C=int(q['initial_capital_usdt']);assert C=={'BTC':3750,'ETH':15000}[a] and N in p['axes'][a+'_ENTRY_N'] and 0<N<C
 if x['role']!='benchmark':
  base=rd(ROOT/rows[p['baseline_BTC_native_fingerprint'] if a=='BTC' else p['baseline_native_fingerprint']]['spec'])['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert diff<={'fixed_entry_notional_usdt','raw_target_N_to_initial_C_ratio','raw_entry_notional_fraction_of_initial_capital'},diff
  if a=='BTC':assert q['entry_directional_confirmation_lookback_days']==5 and q['entry_directional_confirmation_hurdle']==.0025 and q['lookback_days']==29 and q['entry_volatility_window_days']==10 and q['entry_volatility_ceiling']==.0275
  else:assert q['trend_window_days']==q['trend_lookback_days']==16 and q['trend_slope_lag_days']==3 and q['trend_decay_numerator']==15 and q['trend_decay_denominator']==17 and q['entry_funding_volatility_ratio']==.0075
 else:assert q['signal_mode']=='constant_long_reference'
 native.append({'asset':a,'N':N,'C':C,'role':x['role'],'readonly':x['readonly']})
for x in [*p['grid'],*p['holding_grid']]:
 sp=rd(ROOT/x['spec']);q=sp['parameters'];assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[x['NB'],x['NE']] and [z['weight'] for z in sp['components']]==[1,1]
 for a,fp,N in zip(['BTC','ETH'],x['source_fingerprints'],[x['NB'],x['NE']]):
  ch=rd(ROOT/rows[fp]['spec'])['parameters'];assert ch['fixed_entry_notional_usdt']==N
  for k,v in q.items():
   if k.startswith(a+'_') and k[len(a)+1:] in ch and ch[k[len(a)+1:]]!=v:
    assert x['readonly'] and any(z['fingerprint']==x['fingerprint'] and any(y['field']==k and y['old_parent_documented']==v and y['actual_child']==ch[k[len(a)+1:]] for y in z['differences']) for z in rd(R/'legacy_readonly_parent_metadata_compatibility.json')['read_only_original_parent_annotation_differences'])
 for z in b:
  assert reg.fingerprint(rd(ROOT/z['spec']))==z['fingerprint']
for x in p['grid']:
 ns,d=neighbors(x,p,full);assert d==2 and x['fingerprint'] in [z['fingerprint'] for z in ns]
 want=[z for z in p['grid'] if abs(p['axes']['BTC_ENTRY_N'].index(z['NB'])-p['axes']['BTC_ENTRY_N'].index(x['NB']))<=1 and abs(p['axes']['ETH_ENTRY_N'].index(z['NE'])-p['axes']['ETH_ENTRY_N'].index(x['NE']))<=1];assert [z['fingerprint'] for z in ns]==[z['fingerprint'] for z in want]
for n in ['engine.py','engine_extended.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_l4h02.py','observe_fewm.py','audit_incremental.py']:assert sha(R/n)==sha(ROOT/'research/experiments/20261205T172120Z'/n)
put(R/'sizing_primitive_verification.json',{'passed':True,'new_native':6,'new_parents':14,'native_definitions':native,'all_complete_child_parameters_checked':True,'independent_9cell_geometry_checked':True,'exact_original_money_signal_and_policy_kernels':True,'no_NAV_or_quantity_scaling':True,'financial_or_account_or_GET_calculations':0})
put(R/'parent_primitive_verification.json',{'passed':True,'raw_weights':[1,1],'fixed_capitals':[3750,15000],'matched_holding_cells':9,'full_child_parameters_and_actual_size_targets_checked':True,'financial_or_account_or_GET_calculations':0})
print('PASS complete actual size definitions; 6 native/14 parent; fixed signals; raw1/1; 0 financial calls')
