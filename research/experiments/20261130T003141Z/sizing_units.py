"""Exercise full native/parent sizing, both actual axes and independent audit geometry before reserve."""
import ast,json
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert len(batch)==12 and len(p['read_only_references'])==6
rows={x['fingerprint']:x for x in [*batch,*p['read_only_references'].values()]};full={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert core.START==33 and core.START-1-29>=0
bases={a:rd(ROOT/rows[fp]['spec'])['parameters'] for a,fp in [('BTC',p['baseline_BTC_native_fingerprint']),('ETH',p['baseline_native_fingerprint'])]}
for row in batch:
 sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint']
 if row['scope']=='native':
  q=sp['parameters'];a=row['asset'];base=bases[a];axis='return_hurdle' if a=='BTC' else 'entry_funding_volatility_ratio';diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert diff=={axis};assert q[axis]==(row['W'] if a=='BTC' else row['K']) and q['initial_capital_usdt']==(3750 if a=='BTC' else 15000) and q['fixed_entry_notional_usdt']==(1000 if a=='BTC' else 4000)
 else:
  q=sp['parameters'];assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
  for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
   ch=rd(ROOT/rows[fp]['spec'])['parameters']
   for k,v in q.items():
    if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
  assert q['BTC_lookback_days']==29 and q['BTC_return_hurdle']==row['W'] and q['ETH_entry_funding_max_age_hours']==36 and q['ETH_entry_funding_settlement_count']==4 and q['ETH_entry_funding_volatility_ratio']==row['K']
 ns,d=neighbors(row,p,full);assert d==(1 if row['scope']=='native' else 2) and row['fingerprint'] in [x['fingerprint'] for x in ns]
# The only engine source change is extending the original BTC hurdle domain; actual money code stays byte exact.
orig=(R/'engine.py').read_text();assert (R/'engine_extended.py').read_text()==orig.replace("p['return_hurdle'] in [.025,.0275,.03,.0325,.035]","p['return_hurdle'] in [.025,.0275,.02875,.03,.03125,.0325,.035]")
text=(R/'audit.py').read_text();nodes=[n for n in ast.walk(ast.parse(text)) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_RETURN_HURDLE' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual audit axes>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,d=neighbors(c,p,full);assert d==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
# Domain test evaluates only the exact admission predicates, never the policy.
for file in ['engine_extended.py','audit.py']:
 tree=ast.parse((R/file).read_text());pred=[n for n in ast.walk(tree) if isinstance(n,ast.Compare) and isinstance(n.ops[0],ast.In) and '.02875' in ast.unparse(n) and ("return_hurdle" in ast.unparse(n.left) or ast.unparse(n.left)=='h')];assert len(pred)==1
 from fractions import Fraction as F
 for H in [.02875,.03,.03125]:assert eval(compile(ast.Expression(pred[0]),'<actual admission>','eval'),{'p':{'return_hurdle':H},'h':F(str(H)),'F':F})
 for H in [.0075,29,0]:assert not eval(compile(ast.Expression(pred[0]),'<wrong units>','eval'),{'p':{'return_hurdle':H},'h':F(str(H)),'F':F})
put(R/'sizing_primitive_verification.json',{'passed':True,'four_native_and_eight_parent_complete_params':True,'only_requested_axis_changes':True,'raw_bank_weights_and_real_amounts_checked':True,'actual_audit_two_axis_expression_exercised_all9_cells':True,'actual_hurdle_admission_predicates_and_wrong_units_checked':True,'engine_money_code_byteexact':True,'warmup33_sufficient':True,'financial_or_account_calls':0});print('PASS4native+8parent/fullparams/sizing/actualpredicates/two-axisgeometry;0financialcalls')
