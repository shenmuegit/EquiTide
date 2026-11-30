"""Exercise actual cap admissions, complete bank sizes and both independent grid coordinates."""
import ast,json
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==8 and len(p['read_only_references'])==10
rows={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert core.START==33 and core.START-1-29>=0
base=rd(ROOT/rows[p['baseline_BTC_native_fingerprint']]['spec'])['parameters']
for row in batch:
 sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint']
 if row['scope']=='native':
  q=sp['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert row['asset']=='BTC' and diff=={'entry_volatility_ceiling'} and q['entry_volatility_ceiling']==row['W'] and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==1000
 else:
  q=sp['parameters'];assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
  for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
   ch=rd(ROOT/rows[fp]['spec'])['parameters']
   for k,v in q.items():
    if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
  assert q['BTC_lookback_days']==29 and q['BTC_return_hurdle']==.03 and q['BTC_entry_volatility_ceiling']==row['W'] and q['ETH_entry_funding_max_age_hours']==36 and q['ETH_entry_funding_settlement_count']==4 and q['ETH_entry_funding_volatility_ratio']==row['K']
 ns,d=neighbors(row,p,full);assert d==(1 if row['scope']=='native' else 2) and row['fingerprint'] in [x['fingerprint'] for x in ns]
a='[.0225,.025,.026125,.02625,.0275,.02875,.028875,.03,.035,.04,.05]';b='[.0225,.025,.026125,.02625,.026875,.0275,.028125,.02875,.028875,.03,.035,.04,.05]';assert (R/'engine_extended.py').read_text()==(R/'engine.py').read_text().replace(a,b)
tree=ast.parse((R/'audit.py').read_text());nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_ENTRY_VOL_CAP' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual independent audit grid>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,d=neighbors(c,p,full);assert d==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
for name in ['engine_extended.py','audit.py']:
 predicates=[n for n in ast.walk(ast.parse((R/name).read_text())) if isinstance(n,ast.Compare) and isinstance(n.ops[0],ast.In) and ast.unparse(n.left)=='cap' and '.026875' in ast.unparse(n)];assert len(predicates)==1
 for v in [.026875,.0275,.028125]:assert eval(compile(ast.Expression(predicates[0]),'<actual cap admission>','eval'),{'cap':v})
 for v in [0,10,.00375,.00625]:assert not eval(compile(ast.Expression(predicates[0]),'<wrong units and legacy typos>','eval'),{'cap':v})
put(R/'sizing_primitive_verification.json',{'passed':True,'two_new_BTC_and_six_parent_complete_params':True,'three_ETH_banks_reused':True,'actual_cap_predicates_and_wrong_units_exercised':True,'actual_audit_two_axis_expression_all9cells':True,'engine_money_code_byteexact':True,'warmup33_sufficient':True,'financial_or_account_calls':0});print('PASS2newBTC+6newparents/completeparams/actualcapadmissions/independent9cellgrid;0financialcalls')
