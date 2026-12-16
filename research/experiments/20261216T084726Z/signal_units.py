"""Synthetic active-domain and joint-definition checks only; never load real prices or simulate performance."""
import ast,copy,math,statistics
from fractions import Fraction as F
from decimal import Decimal as D
from common import *
import engine_extended
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');inv=rd(R/'signal_inventory.json');assert p['axes']==inv['axes'] and p['representative_preset']=={'W':10,'K':16};assert p['expected_counts']['new_native']==inv['new_native'] and p['expected_counts']['new_parents']==inv['new_parents'] and inv['new_parents']>0
old=ROOT/'research/experiments/20261216T064155Z';policy=lambda f:ast.dump(next(n for n in ast.parse(f.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='policy'),include_attributes=False);assert policy(R/'audit.py')==policy(old/'audit.py');fixed=rd(R/'source_copy_inventory.json')['nine_monetary_modules_byte_exact'];assert all(sha(R/n)==sha(old/n)==h for n,h in fixed.items())
pol=next(n for n in ast.parse((R/'audit.py').read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='policy');guards=[]
for n in ast.walk(pol):
 if isinstance(n,ast.Assert) and any(isinstance(x,ast.Compare) and isinstance(x.left,ast.Name) and x.left.id=='S' and any(isinstance(op,ast.In) for op in x.ops) for x in ast.walk(n.test)):guards.append(copy.deepcopy(n))
assert len(guards)==1;domain=compile(ast.fix_missing_locations(ast.Module(body=guards,type_ignores=[])),'<unchanged independent ETH domain>','exec');i=33;sn=1000*HOUR;frame={'available_ts':[sn]*(i*1440)};funds=[{'settlement_ts':sn-j*8*HOUR,'available_ts':sn-j*8*HOUR+HOUR,'realized_rate':D('.00001'),'source_index':j,'entry_interval_hours':D(8)} for j in [1,2,3]];fixtures={'up':[D(100)*D('1.005')**j for j in range(50)],'down':[D(100)*D('.995')**j for j in range(50)],'pullback_up':[D(100)*D('1.015')**j*(D('.99')**max(0,j-28)) for j in range(50)],'bounce_down':[D(100)*D('.985')**j*(D('1.01')**max(0,j-28)) for j in range(50)],'noisy':[D(100)*D('1.001')**j*(D('1.05') if j%2 else D('.95')) for j in range(50)],'flat':[D(100) for j in range(50)]};cases=[]
for row in p['native_grid']:
 sp=rd(ROOT/row['spec']);q=sp['parameters'];assert reg.fingerprint(sp)==row['fingerprint']
 if row['asset']=='ETH':
  S=int(q['trend_lookback_days']);assert S==row['K'] and q['trend_decay_numerator']==S-1 and q['trend_decay_denominator']==S+1 and q['trend_window_days']==S and q['entry_direction_mode']=='both_sides';exec(domain,{'p':q,'F':F,'i':i,'S':S,'L':int(q['lookback_days']),'lag':int(q['trend_slope_lag_days']),'h':F(str(q['return_hurdle'])),'e':F(str(q['exit_buffer_fraction']))})
 else:assert q['exit_buffer_fraction']==.01 and q['entry_volatility_window_days']==row['W'] and q['lookback_days']==29 and q['entry_directional_confirmation_lookback_days']==5
 for label,closes in fixtures.items():
  m={'asset':row['asset'],'closes':closes,'frame':frame,'signal_funds':funds}
  for actual in [-1,0,1]:
   wanted,a=engine_extended.decide(sp,m,i,actual)
   if row['asset']=='ETH':
    beta=F(S-1,S+1);weights=[beta**j for j in range(S)];mass=sum(weights);level=sum(F(closes[i-1-j])*weights[j] for j in range(S))/mass;ref=sum(F(closes[i-1-5-j])*weights[j] for j in range(S))/mass;assert F(a['slow_mean_exact'])==level and F(a['slow_reference_mean_exact'])==ref and F(a['slow_distance_exact'])==level/ref-1 and a['slow_lookback_days']==S and 'allowed_direction' not in a
   else:assert a['volatility_window_days']==row['W'] and F(a['return_exact'])==F(closes[i-1])/F(closes[i-1-29])-1 and F(a['recent_confirmation_ROC_exact'])==F(closes[i-1])/F(closes[i-1-5])-1
   cases.append({'asset':row['asset'],'W':row['W'],'K':row['K'],'fixture':label,'actual_direction_fixture':actual,'desired_direction':wanted,'real_market_data_or_performance_calculated':False})
assert len(cases)==108;negative=[];seed=copy.deepcopy(rd(ROOT/next(z for z in p['native_grid'] if z['asset']=='ETH')['spec']))
for Sbad in [10,31]:
 sp=copy.deepcopy(seed);sp['parameters'].update(trend_lookback_days=Sbad,trend_window_days=Sbad,trend_decay_numerator=Sbad-1,trend_decay_denominator=Sbad+1)
 try:engine_extended.decide(sp,{'asset':'ETH','closes':fixtures['up'],'frame':frame,'signal_funds':funds},i,0)
 except AssertionError:negative.append(Sbad)
 else:raise AssertionError('Unsupported memory domain accepted')
assert negative==[10,31]
for g in p['grid']:
 sp=rd(ROOT/g['spec']);assert [z['weight'] for z in sp['components']]==[1,1] and sp['parameters']['initial_capital_usdt']==18750
put(R/'signal_primitive_verification.json',{'passed':True,'recorded_utc':now(),'active_synthetic_policy_calls':len(cases),'cases':cases,'unsupported_ETH_memory_negative_fixtures':negative,'unchanged_independent_policy_AST':True,'nine_numerical_modules_exact':True,'complete_joint_graphs_and_raw_weights_verified':True,'BTC_axis':'V5/10/15 with exit.01','ETH_axis':'Predeclared current S grid with exact normalized beta','engineering_only_no_real_returns_or_account_calls':True,'inherited_entry_side_policy_descriptive_string_not_active_control':'entry_direction_mode=both_sides controls actual engine;legacy descriptive string retained for exact definition matching;independent actual-policy audit checks both sides.'});print('PASS108 synthetic active policy/normalized-EWMA cases,2 negative domains,complete raw1,1 graph schema;0 backtests/account runs')
