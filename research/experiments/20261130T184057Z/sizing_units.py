"""Validate existing complete bank rules/sizes and actual independent two-axis parent geometry."""
import ast,json
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==p['expected_counts']['new_configs']==8 and p['expected_counts']['new_native']==2 and sum(c['scope']=='parent' for c in batch)==6;assert len(p['read_only_references'])==10
rows={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert core.START==33 and core.START-1-29>=0 and core.START-18-3>=0
baseB=rd(ROOT/rows[p['baseline_BTC_native_fingerprint']]['spec'])['parameters'];baseE=rd(ROOT/rows[p['baseline_native_fingerprint']]['spec'])['parameters']
for c in p['native_grid']:
 q=rd(ROOT/c['spec'])['parameters'];base=baseB if c['asset']=='BTC' else baseE;diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert q['initial_capital_usdt']==(3750 if c['asset']=='BTC' else 15000) and q['fixed_entry_notional_usdt']==(1000 if c['asset']=='BTC' else 4000)
 if c['asset']=='BTC':assert diff<= {'entry_volatility_window_days'} and q['entry_volatility_window_days']==c['W'] and q['entry_volatility_ceiling']==.0275 and q['entry_directional_confirmation_lookback_days']==5 and q['entry_directional_confirmation_hurdle']==.0025
 else:assert diff<= {'trend_lookback_days','trend_window_days','trend_decay_numerator','trend_decay_denominator'} and q['trend_lookback_days']==q['trend_window_days']==c['K'] and q['trend_decay_numerator']==c['K']-1 and q['trend_decay_denominator']==c['K']+1 and q['trend_slope_lag_days']==3
for row in batch:
 sp=rd(ROOT/row['spec']);q=sp['parameters'];assert reg.fingerprint(sp)==row['fingerprint']
 if row['scope']=='native':
  assert row['asset']=='BTC' and row['W'] in [7,13] and q['entry_volatility_window_days']==row['W'] and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==1000
  ns,d=neighbors(row,p,full);assert d==1 and row['fingerprint'] in [x['fingerprint'] for x in ns];continue
 assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
 for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
  ch=rd(ROOT/rows[fp]['spec'])['parameters'];assert q[asset+'_existing_actual_bank_reused']==rows[fp]['readonly'] and q[asset+'_new_native_quantity_and_impact_computed']==(not rows[fp]['readonly'])
  for k,v in q.items():
   if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
 assert q['BTC_entry_volatility_window_days']==row['W'] and q['BTC_entry_volatility_ceiling']==.0275 and q['BTC_lookback_days']==29 and q['BTC_return_hurdle']==.03 and q['BTC_exit_buffer_fraction']==.005 and q['BTC_entry_directional_confirmation_lookback_days']==5 and q['ETH_trend_lookback_days']==q['ETH_trend_window_days']==row['K'] and q['ETH_trend_decay_numerator']==row['K']-1 and q['ETH_trend_decay_denominator']==row['K']+1 and q['ETH_trend_slope_lag_days']==3 and q['ETH_entry_funding_settlement_count']==4 and q['ETH_entry_funding_volatility_ratio']==.0075 and q['ETH_entry_funding_budget_volatility_window_days']==9
 ns,d=neighbors(row,p,full);assert d==2 and row['fingerprint'] in [x['fingerprint'] for x in ns]
domain=rd(R/'domain_primitives_verification.json');assert domain['passed'] and domain['test_source_sha256']==sha(R/'domain_primitives.py') and domain['engine_extended_sha256']==sha(R/'engine_extended.py');assert (R/'engine_extended.py').read_text()==(R/'engine.py').read_text().replace('[6,8,9,10,11,12,14]','[6,7,8,9,10,11,12,13,14]')
tree=ast.parse((R/'audit.py').read_text());nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_ENTRY_VOL_WINDOW' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual independent parent-neighborhood expression>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,d=neighbors(c,p,full);assert d==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
put(R/'sizing_primitive_verification.json',{'passed':True,'all6_grid_source_bank_complete_rules_and_real_sizes_checked':True,'all6_new_parent_complete_params_checked':True,'both_new_BTC_complete_native_specs_checked':True,'both_actual_grid_axes_independently_checked_all9cells':True,'coupled_EWM_metadata_complete':True,'engine_money_code_unchanged_except_domain_guards':True,'warmup33_sufficient':True,'financial_or_account_calls':0});print('PASS2newBTC/6newparents/6gridbanks/fullparams/raw1_1/noqscale/independent9cellgrid;0financialcalls')
