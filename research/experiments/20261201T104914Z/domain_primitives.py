"""Synthetic ETH EWM admission and causality checks; no financial/account simulation."""
import ast,copy,json,math
from decimal import Decimal as D
from fractions import Fraction as F
import numpy as np
from common import *
import engine_extended as eng
rd=lambda p:json.loads(p.read_text())
P=ROOT/'research/experiments/20261201T084712Z'
plan=rd(P/'plan.json');base=rd(ROOT/plan['read_only_references'][plan['baseline_native_fingerprint']]['spec'])
original=module(P/'engine_extended.py','prior_admitted_EWM16_for_unit_check')
i=33;closes=[D(str(100*math.exp(.003*j+.025*math.sin(.31*j)))) for j in range(80)]
times=1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN;sn=int(times[i*1440-1])
funds=[{'settlement_ts':sn-(2+8*j)*HOUR,'available_ts':sn-(1+8*j)*HOUR,'realized_rate':D('.00001'),'entry_interval_hours':D(8),'source_index':j} for j in range(4)]
m={'asset':'ETH','closes':closes,'frame':{'available_ts':times},'signal_funds':funds}
def spec(s):
 x=copy.deepcopy(base);x['parameters'].update(trend_lookback_days=s,trend_window_days=s,trend_decay_numerator=s-1,trend_decay_denominator=s+1);return x
missing=[];rows=[]
for s in [3,16,29]:
 try:eng.decide(spec(s),m,i,0)
 except AssertionError:
  missing.append(s);continue
 beta=F(s-1,s+1);mass=sum(beta**j for j in range(s));level=sum(F(closes[i-1-j])*beta**j for j in range(s))/mass;ref=sum(F(closes[i-4-j])*beta**j for j in range(s))/mass
 for actual in [-1,0,1]:
  got,a=eng.decide(spec(s),m,i,actual);assert F(a['slow_mean_exact'])==level and F(a['slow_reference_mean_exact'])==ref and F(a['slow_distance_exact'])==level/ref-1
  future=copy.deepcopy(m);future['closes'][i:]=[D('999999999')]*(len(closes)-i);assert eng.decide(spec(s),future,i,actual)==(got,a)
  earlier=copy.deepcopy(m);first=min(i-s-3,i-int(base['parameters']['entry_funding_budget_volatility_window_days'])-1,i-int(base['parameters']['entry_volatility_window_days'])-1,i-int(base['parameters']['lookback_days'])-1);earlier['closes'][:first]=[D('999999999')]*first;assert eng.decide(spec(s),earlier,i,actual)==(got,a)
  used=copy.deepcopy(m);used['closes'][i-1]*=D('1.1');assert eng.decide(spec(s),used,i,actual)[1]['slow_mean_exact']!=a['slow_mean_exact']
  if s==16:assert original.decide(spec(s),m,i,actual)==(got,a)
 rows.append({'window':s,'decay':[s-1,s+1],'slope_lag':3,'independent_level_exact':str(level),'independent_reference_exact':str(ref),'past_only_mutations_verified_for_actual_directions':[-1,0,1]})
assert not missing, 'ETH_EWM3_29_not_admitted: '+repr(missing)
rejected=[]
for label,x,at in [('unsupported1',spec(1),33),('immature29',spec(29),31),('incoherent_decay',spec(13),33)]:
 if label=='incoherent_decay':x['parameters']['trend_decay_numerator']+=1
 try:eng.decide(x,m,at,0)
 except AssertionError:rejected.append(label)
assert rejected==['unsupported1','immature29','incoherent_decay']
old='S in [5,7,9,11,12,13,14,15,16,17,18,19,20,21,23,25,27]';new='S in [3,5,7,9,11,12,13,14,15,16,17,18,19,20,21,23,25,27,29]';assert (R/'engine_extended.py').read_text()==(P/'engine_extended.py').read_text().replace(old,new)
domains=[set(ast.literal_eval(z.comparators[0])) for z in ast.walk(ast.parse((R/'audit.py').read_text())) if isinstance(z,ast.Compare) and isinstance(z.left,ast.Name) and z.left.id=='S' and len(z.ops)==1 and isinstance(z.ops[0],ast.In) and isinstance(z.comparators[0],ast.List)]
assert set([3,5,7,9,11,12,13,14,15,16,17,18,19,20,21,23,25,27,29]) in domains
red=rd(R/'primitive_pre_admission_red.json');assert red['exit_code']==1 and red['expected_missing_domain_failure'] and sha(ROOT/red['log'])==red['log_sha256'] and sha(Path(__file__))==red['test_source_sha256']
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'default16_bitexact_to_prior_admitted_engine':True,'actual_engine_changed_only_one_ETH_domain_guard':True,'independent_auditor_domains_checked':True,'rejected_cases':rejected,'prior_BTC_admission_arithmetic_unchanged':True,'expected_pre_admission_red_receipt':rel(R/'primitive_pre_admission_red.json'),'test_source_sha256':sha(Path(__file__)),'engine_extended_sha256':sha(R/'engine_extended.py'),'market_or_financial_or_account_evaluations':0})
print('PASS synthetic EWM3/16/29 exact decay,maturity,past-only boundaries,default16identity;0 financial/account calls')
