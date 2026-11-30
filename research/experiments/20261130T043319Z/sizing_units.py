"""Exercise actual cap admissions, complete bank sizes and both independent grid coordinates."""
import ast,json
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==p['expected_counts']['new_configs'] and len(p['read_only_references'])==p['expected_counts']['read_only_unique_results']
rows={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert core.START==33 and core.START-1-29>=0
base=rd(ROOT/rows[p['baseline_BTC_native_fingerprint']]['spec'])['parameters']
for row in batch:
 sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint']
 if row['scope']=='native':
  q=sp['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert row['asset']=='BTC' and diff=={'entry_directional_confirmation_hurdle'} and q['entry_directional_confirmation_hurdle']==row['W'] and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==1000
 else:
  q=sp['parameters'];assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
  for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
   ch=rd(ROOT/rows[fp]['spec'])['parameters']
   for k,v in q.items():
    if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
  assert q['BTC_lookback_days']==29 and q['BTC_return_hurdle']==.03 and q['BTC_entry_volatility_ceiling']==.0275 and q['BTC_entry_directional_confirmation_hurdle']==row['W'] and q['ETH_entry_funding_max_age_hours']==36 and q['ETH_entry_funding_settlement_count']==4 and q['ETH_entry_funding_volatility_ratio']==.0075 and q['ETH_entry_funding_budget_volatility_window_days']==row['K']
 ns,d=neighbors(row,p,full);assert d==(1 if row['scope']=='native' else 2) and row['fingerprint'] in [x['fingerprint'] for x in ns]
orig=(R/'engine.py').read_text();expected=orig.replace('hurdle in [0,.0025,.005]','hurdle in [0,.0021875,.0025,.0028125,.005]').replace("h in [F(0),F('.0025'),F('.005')]","h in [F(0),F('.0021875'),F('.0025'),F('.0028125'),F('.005')]");assert (R/'engine_extended.py').read_text()==expected
tree=ast.parse((R/'audit.py').read_text());nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_CONFIRM_HURDLE' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual independent audit grid>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,d=neighbors(c,p,full);assert d==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
from fractions import Fraction as F
for name in ['engine_extended.py','audit.py']:
 predicates=[n for n in ast.walk(ast.parse((R/name).read_text())) if isinstance(n,ast.Compare) and isinstance(n.ops[0],ast.In) and ast.unparse(n.left) in ['hurdle','h','hgate'] and '.0021875' in ast.unparse(n)];assert len(predicates)==(2 if name=='engine_extended.py' else 1)
 for pred in predicates:
  for v in [.0021875,.0025,.0028125]:assert eval(compile(ast.Expression(pred),'<actual confirmation admission>','eval'),{'hurdle':v,'h':F(str(v)),'hgate':F(str(v)),'F':F})
  for v in [.03,5,.0275,.00625]:assert not eval(compile(ast.Expression(pred),'<wrong units>','eval'),{'hurdle':v,'h':F(str(v)),'hgate':F(str(v)),'F':F})
put(R/'sizing_primitive_verification.json',{'passed':True,'two_new_BTC_and_all_new_parent_complete_params':True,'three_ETH_banks_reused':True,'all3_confirmation_predicates_and_wrong_units_exercised':True,'actual_audit_two_axis_expression_all9cells':True,'engine_money_code_byteexact':True,'warmup33_sufficient':True,'financial_or_account_calls':0});print('PASS2newBTC+allnewparents/completeparams/actualconfirmationadmissions/independent9cellgrid;0financialcalls')
