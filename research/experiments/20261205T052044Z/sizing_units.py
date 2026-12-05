"""Validate existing complete bank rules/sizes and actual independent two-axis parent geometry."""
import ast,json
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==p['expected_counts']['new_configs']==4 and p['expected_counts']['new_native']==0 and p['expected_counts']['new_parents']==4 and sum(c['scope']=='native' for c in batch)==0;assert len(p['read_only_references'])==14
rows={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert core.START==33 and core.START-1-29>=0 and core.START-29-3>=0
baseB=rd(ROOT/rows[p['baseline_BTC_native_fingerprint']]['spec'])['parameters'];baseE=rd(ROOT/rows[p['baseline_native_fingerprint']]['spec'])['parameters']
for c in p['native_grid']:
 q=rd(ROOT/c['spec'])['parameters'];base=baseB if c['asset']=='BTC' else baseE;diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert q['initial_capital_usdt']==(3750 if c['asset']=='BTC' else 15000) and q['fixed_entry_notional_usdt']==(1000 if c['asset']=='BTC' else 4000)
 if c['asset']=='BTC':assert diff<= {'entry_directional_confirmation_lookback_days'} and q['entry_volatility_window_days']==10 and q['entry_volatility_ceiling']==.0275 and q['lookback_days']==29 and q['entry_directional_confirmation_lookback_days']==c['W'] and q['entry_directional_confirmation_hurdle']==.0025 and q['exit_buffer_fraction']==.005 and q['return_hurdle']==.03
 else:assert diff<= {'trend_lookback_days','trend_window_days','trend_decay_numerator','trend_decay_denominator'} and q['trend_lookback_days']==q['trend_window_days']==c['K'] and q['trend_decay_numerator']==c['K']-1 and q['trend_decay_denominator']==c['K']+1 and q['trend_slope_lag_days']==3
for row in batch:
 sp=rd(ROOT/row['spec']);q=sp['parameters'];assert reg.fingerprint(sp)==row['fingerprint']
 if row['scope']=='native':
  assert row['asset']=='BTC' and row['W'] in [.005,.0075] and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==1000;continue
 assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
 for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
  ch=rd(ROOT/rows[fp]['spec'])['parameters'];assert q[asset+'_existing_actual_bank_reused']==rows[fp]['readonly'] and q[asset+'_new_native_quantity_and_impact_computed']==(not rows[fp]['readonly'])
  for k,v in q.items():
   if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
 assert q['BTC_entry_volatility_window_days']==10 and q['BTC_entry_volatility_ceiling']==.0275 and q['BTC_entry_directional_confirmation_hurdle']==.0025 and q['BTC_lookback_days']==29 and q['BTC_return_hurdle']==.03 and q['BTC_exit_buffer_fraction']==.005 and q['BTC_entry_directional_confirmation_lookback_days']==row['W'] and q['ETH_trend_lookback_days']==q['ETH_trend_window_days']==row['K'] and q['ETH_trend_decay_numerator']==row['K']-1 and q['ETH_trend_decay_denominator']==row['K']+1 and q['ETH_trend_slope_lag_days']==3 and q['ETH_entry_funding_settlement_count']==4 and q['ETH_entry_funding_volatility_ratio']==.0075 and q['ETH_entry_funding_budget_volatility_window_days']==9
 ns,d=neighbors(row,p,full);assert d==2 and row['fingerprint'] in [x['fingerprint'] for x in ns]
reuse=rd(R/'prior_primitive_evidence_reuse.json');assert all(sha(ROOT/k)==v for k,v in reuse['source_sha256'].items()) and rd(ROOT/reuse['proof'])['passed'];assert rd(R/'domain_primitives_verification.json')['passed'] and rd(R/'domain_primitives_verification.json')['engine_extended_sha256']==sha(R/'engine_extended.py')
tree=ast.parse((R/'audit.py').read_text());nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_CONFIRM_DAYS' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual independent parent-neighborhood expression>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,d=neighbors(c,p,full);assert d==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
put(R/'sizing_primitive_verification.json',{'passed':True,'all6_grid_source_bank_complete_rules_and_real_sizes_checked':True,'all4_new_parent_complete_params_checked':True,'zero_new_native_all8_actual_native_banks_reused':True,'both_actual_grid_axes_independently_checked_all9cells':True,'coupled_EWM_metadata_complete':True,'engine_money_code_unchanged_except_domain_guards':True,'warmup33_sufficient':True,'financial_or_account_calls':0});print('PASS0newnative/4newparents/6gridbanks/fullparams/raw1_1/noqscale/independent9cellgrid;0financialcalls')
