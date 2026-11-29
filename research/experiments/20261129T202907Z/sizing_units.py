"""Check full native/parent parameter mapping, sizing and sensitivity geometry before reserve."""
import ast,json
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==8 and len(p['read_only_references'])==10
rows={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]}
assert core.START==33 and core.START-1-31>=0
base=rd(ROOT/rows['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec'])['parameters']
for row in batch:
 sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint']
 if row['scope']=='native':
  q=sp['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert diff=={'lookback_days'} and q['lookback_days'] in [27,31] and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==1000
 else:
  q=sp['parameters'];assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
  for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
   ch=rd(ROOT/rows[fp]['spec'])['parameters']
   for k,v in q.items():
    if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
 ns,d=neighbors(row,p,full);assert d==(1 if row['scope']=='native' else 2) and row['fingerprint'] in [x['fingerprint'] for x in ns]
for file in ['audit.py','engine_extended.py']:
 text=(R/file).read_text();pred=[n for n in ast.walk(ast.parse(text)) if isinstance(n,ast.Compare) and len(n.ops)==1 and isinstance(n.ops[0],ast.In) and isinstance(n.comparators[0],ast.List) and all(isinstance(e,ast.Constant) for e in n.comparators[0].elts) and ast.literal_eval(n.comparators[0])==[27,29,31]];assert len(pred)==1
 for L in [27,29,31]:assert eval(compile(ast.Expression(pred[0]),'<actualnativepredicate>','eval'),{'L':L,'p':{'lookback_days':L}})
 for L in [.02625,.0275,.02875,28,30]:assert not eval(compile(ast.Expression(pred[0]),'<rejectwrongunits>','eval'),{'L':L,'p':{'lookback_days':L}})
original=(R/'engine.py').read_text();assert (R/'engine_extended.py').read_text()==original.replace("p['lookback_days'] in [28,29,30]","p['lookback_days'] in [27,29,31]")
put(R/'sizing_primitive_verification.json',{'passed':True,'newnative2_parent6_complete_parameter_mapping':True,'actual_engine_and_independent_audit_predicate_checked':True,'invalid_caps_as_days_rejected':True,'warmup33_sufficient_for31':True,'no_financial_or_account_evaluations':True});print('PASS2native+6parent/actualpredicates/sizing/causalwarm33')
