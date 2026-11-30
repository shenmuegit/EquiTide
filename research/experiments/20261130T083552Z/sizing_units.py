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
  q=sp['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert row['asset']=='BTC' and diff=={'entry_directional_confirmation_lookback_days'} and q['entry_directional_confirmation_lookback_days']==row['W'] and q['exit_buffer_fraction']==.005 and q['entry_directional_confirmation_hurdle']==.0025 and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==1000
 else:
  q=sp['parameters'];assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000] and [x['weight'] for x in sp['components']]==[1,1]
  for asset,fp in zip(['BTC','ETH'],row['source_fingerprints']):
   ch=rd(ROOT/rows[fp]['spec'])['parameters']
   for k,v in q.items():
    if k.startswith(asset+'_') and k[len(asset)+1:] in ch:assert ch[k[len(asset)+1:]]==v,k
  assert q['BTC_lookback_days']==29 and q['BTC_return_hurdle']==.03 and q['BTC_entry_volatility_ceiling']==.0275 and q['BTC_entry_directional_confirmation_lookback_days']==row['W'] and q['BTC_exit_buffer_fraction']==.005 and q['BTC_entry_directional_confirmation_hurdle']==.0025 and q['ETH_entry_funding_max_age_hours']==36 and q['ETH_entry_funding_settlement_count']==4 and q['ETH_entry_funding_volatility_ratio']==.0075 and q['ETH_trend_slope_lag_days']==row['K'] and q['ETH_lookback_days']==5 and q['ETH_trend_lookback_days']==16 and q['ETH_entry_funding_budget_volatility_window_days']==9
 ns,d=neighbors(row,p,full);assert d==(1 if row['scope']=='native' else 2) and row['fingerprint'] in [x['fingerprint'] for x in ns]
assert (R/'engine_extended.py').read_bytes()==(R/'engine.py').read_bytes()
tree=ast.parse((R/'audit.py').read_text());nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_CONFIRM_LOOKBACK' in ast.unparse(n)];assert len(nodes)==1
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual independent audit grid>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});want,d=neighbors(c,p,full);assert d==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in want]
from fractions import Fraction as F
import engine_extended as eg
eng=ast.parse((R/'engine_extended.py').read_text());aud=ast.parse((R/'audit.py').read_text())
engine_admission=[n for n in ast.walk(eng) if isinstance(n,ast.Compare) and isinstance(n.ops[0],ast.In) and ast.unparse(n.left)=='W'];assert len(engine_admission)==1
conditional=[n for n in ast.walk(aud) if isinstance(n,ast.If) and isinstance(n.test,ast.Name) and n.test.id=='hgate'];assert len(conditional)==1
independent_admission=[n for n in ast.walk(conditional[0]) if isinstance(n,ast.Compare) and isinstance(n.ops[0],ast.In) and ast.unparse(n.left)=='W'];assert len(independent_admission)==1
for pred in engine_admission+independent_admission:
 for v in [4,5,6]:assert eval(compile(ast.Expression(pred),'<actual confirmation lookback admission>','eval'),{'W':v})
 for v in [2,7,.0025,.005]:assert not eval(compile(ast.Expression(pred),'<wrong lookback units>','eval'),{'W':v})
closes=['100','101','103','102','109','107','111','115','112','117','119'];i=10
for window in [4,5,6]:
 want=F(1)
 for j in range(i-window,i):want*=F(closes[j])/F(closes[j-1])
 want-=1;actual=eg.btc_confirmation_return(closes,i,window);assert actual==want==F(closes[i-1])/F(closes[i-window-1])-1
 changed=closes[:];changed[i]='999999';changed+=['1','9999999'];assert eg.btc_confirmation_return(changed,i,window)==actual
put(R/'sizing_primitive_verification.json',{'passed':True,'two_new_BTC_and_all_new_parent_complete_params':True,'three_ETH_banks_reused':True,'actual_engine_and_conditional_audit_confirmation_lookback_predicates_exercised':True,'actual_audit_two_axis_expression_all9cells':True,'engine_money_code_byteexact':True,'synthetic_causal_window_ratio_and_future_bar_mutation_checked':True,'warmup33_sufficient':True,'financial_or_account_calls':0});print('PASS2newBTC+allnewparents/completeparams/actualconfirmationlookback_and_causality/independent9cellgrid;0financialcalls')
