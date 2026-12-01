"""Synthetic BTC volatility admission,independent sample variance and causality;no financial/account simulation."""
import ast,copy,json,math,statistics
from decimal import Decimal as D
import numpy as np
from common import *
import engine_extended as eng
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261201T165350Z';plan=rd(P/'plan.json');base=rd(ROOT/plan['read_only_references'][plan['baseline_BTC_native_fingerprint']]['spec']);original=module(P/'engine_extended.py','prior_BTC10_default_identity');i=33
closes=[D(str(100*math.exp(.003*j+.025*math.sin(.31*j)))) for j in range(80)];times=1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN;m={'asset':'BTC','closes':closes,'frame':{'available_ts':times},'signal_funds':[]}
def spec(v):
 x=copy.deepcopy(base);x['parameters']['entry_volatility_window_days']=v;return x
rows=[];missing=[]
for v in [2,10,18]:
 try:eng.decide(spec(v),m,i,0)
 except AssertionError:missing.append(v);continue
 xs=[math.log(float(closes[j])/float(closes[j-1])) for j in range(i-v,i)];mean=math.fsum(xs)/v;want=math.sqrt(math.fsum((x-mean)**2 for x in xs)/(v-1));assert abs(eng.btc_entry_sigma(closes,i,v)-want)<1e-15
 for actual in [-1,0,1]:
  got,a=eng.decide(spec(v),m,i,actual);assert abs(a['observed_sample_logvol']-want)<1e-15
  future=copy.deepcopy(m);future['closes'][i:]=[D('999999999')]*(len(closes)-i);assert eng.decide(spec(v),future,i,actual)==(got,a)
  earlier=copy.deepcopy(m);first=min(i-v-1,i-1-base['parameters']['lookback_days'],i-base['parameters']['entry_directional_confirmation_lookback_days']-1);earlier['closes'][:first]=[D('999999999')]*first;assert eng.decide(spec(v),earlier,i,actual)==(got,a)
  used=copy.deepcopy(m);used['closes'][i-1]*=D('1.1');assert eng.decide(spec(v),used,i,actual)[1]['observed_sample_logvol']!=a['observed_sample_logvol']
  if v==10:assert original.decide(spec(v),m,i,actual)==(got,a)
 rows.append({'window':v,'independent_sample_log_sigma':want,'past_only_mutations_verified_for_directions':[-1,0,1]})
assert not missing,'BTC_VOL2_18_not_admitted: '+repr(missing)
rejected=[]
for label,fn in [('unsupported1',lambda:eng.decide(spec(1),m,i,0)),('immature18',lambda:eng.btc_entry_sigma(closes,18,18))]:
 try:fn()
 except AssertionError:rejected.append(label)
assert rejected==['unsupported1','immature18']
for raw in [-1,0,1]:
 for actual in [-1,0,1]:
  for sigma in [.02749,.0275,.02751]:assert eng.entry_filter(raw,actual,sigma,.0275)==(0 if raw and raw!=actual and sigma>.0275 else raw)
old='[3,4,5,6,7,8,9,10,11,12,13,14,15,16,17]';new='[2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]';assert (P/'engine_extended.py').read_text().count(old)==2 and (R/'engine_extended.py').read_text()==(P/'engine_extended.py').read_text().replace(old,new);assert (R/'audit.py').read_text()==(P/'audit.py').read_text().replace(old,new)
red=rd(R/'primitive_pre_admission_red.json');assert red['exit_code']==1 and red['expected_missing_domain_failure'] and sha(ROOT/red['log'])==red['log_sha256'] and sha(Path(__file__))==red['test_source_sha256']
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'default10_bitexact_to_prior_admitted_engine':True,'only_two_BTC_admission_guards_changed_in_extended_engine':True,'only_one_BTC_admission_guard_changed_in_independent_auditor':True,'independent_sample_variance_and_gate_equality_checked':True,'rejected_cases':rejected,'ETH_money_and_domain_unchanged':True,'expected_pre_admission_red_receipt':rel(R/'primitive_pre_admission_red.json'),'test_source_sha256':sha(Path(__file__)),'engine_extended_sha256':sha(R/'engine_extended.py'),'market_or_financial_or_account_evaluations':0});print('PASS synthetic BTC2/10/18 independent samplevol,maturity,past-only/equality/default10;0 financial/account calls')
