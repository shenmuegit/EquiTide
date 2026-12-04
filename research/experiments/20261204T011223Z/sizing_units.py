from common import *
from run import neighbors
import ast
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==p['expected_counts']['new_configs']==4 and p['expected_counts']['new_native']==0 and p['expected_counts']['new_parents']==4 and len(p['read_only_references'])==14
full={x['fingerprint']:x for x in [*p['native_grid'],*p['grid']]};refs={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]}
for c in p['native_grid']:
 q=rd(ROOT/c['spec'])['parameters'];assert c['readonly'] and q['initial_capital_usdt']==(3750 if c['asset']=='BTC' else 15000) and q['fixed_entry_notional_usdt']==(1000 if c['asset']=='BTC' else 4000)
 if c['asset']=='BTC':assert q['entry_directional_confirmation_lookback_days']==c['W'] and q['entry_directional_confirmation_hurdle']==.0025 and q['entry_volatility_ceiling']==.0275 and q['exit_buffer_fraction']==.005
 else:assert q['exit_buffer_fraction']==c['K'] and q['trend_lookback_days']==q['trend_window_days']==16 and q['trend_slope_lag_days']==3 and q['lookback_days']==5 and q['return_hurdle']==.02
for c in batch:
 sp=rd(ROOT/c['spec']);q=sp['parameters'];assert c['scope']=='parent' and reg.fingerprint(sp)==c['fingerprint'] and q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
 for asset,fp in zip(['BTC','ETH'],c['source_fingerprints']):
  ch=rd(ROOT/refs[fp]['spec'])['parameters'];assert q[asset+'_existing_actual_bank_reused'] and not q[asset+'_new_native_quantity_and_impact_computed']
  for k,v in q.items():
   if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
 ns,dim=neighbors(c,p,full);assert dim==2 and c['fingerprint'] in [x['fingerprint'] for x in ns]
nodes=[n for n in ast.walk(ast.parse((R/'audit.py').read_text())) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_CONFIRM_WINDOW' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual independent neighborhood>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,dim=neighbors(c,p,full);assert dim==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
assert rd(R/'domain_primitives_verification.json')['passed'];put(R/'sizing_primitive_verification.json',{'passed':True,'new_parent_models':4,'new_native_models':0,'all6_existing_bank_rules_and_capitals_checked':True,'both_actual_axes_independent_all9cells':True,'new_parent_parameters_complete':True,'raw1_1_no_scaling_transfer_rebalance':True,'financial_or_account_calls':0});print('PASS0native/4newparents/6oldbanks/fullparams/raw1_1/independent9cellgrid')
