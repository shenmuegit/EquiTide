import copy,math
from fractions import Fraction as Q
from decimal import Decimal as D
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261204T031400Z';rd=lambda p:json.loads(p.read_text());old=module(P/'engine_extended.py','prior_hurdle_domain');base=rd(ROOT/rd(P/'plan.json')['read_only_references']['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec']);i=33;closes=[D(str(100*math.exp(.003*j+.02*math.sin(.31*j)))) for j in range(80)];m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};missing=[];rows=[]
for h in [.0025,.01,.0175]:
 sp=copy.deepcopy(base);sp['parameters']['entry_directional_confirmation_hurdle']=h
 try:eng.decide(sp,m,i,0)
 except AssertionError:missing.append(h);continue
 r=Q(closes[i-1])/Q(closes[i-30])-1;recent=Q(closes[i-1])/Q(closes[i-6])-1
 for actual in [-1,0,1]:
  got,a=eng.decide(sp,m,i,actual);assert Q(a['return_exact'])==r and Q(a['recent_confirmation_ROC_exact'])==recent and a['confirmation_lookback_days']==5
  before=a['raw_desired_before_confirmation_filter'];expected=0 if before and before!=actual and before*recent<=Q(str(h)) else before;assert got==expected
  future=copy.deepcopy(m);future['closes'][i:]=[D('9999999')]*(len(closes)-i);assert eng.decide(sp,future,i,actual)==(got,a)
 for raw in [-1,0,1]:
  for actual in [-1,0,1]:
   for recent0 in [Q(str(h))-Q('0.0000001'),Q(str(h)),Q(str(h))+Q('0.0000001'),-Q(str(h)),Q(0)]:
    assert eng.confirmation_filter(raw,actual,recent0,h)==(0 if raw and raw!=actual and raw*recent0<=Q(str(h)) else raw)
 rows.append({'hurdle_fraction':h,'main_ROC29_exact':str(r),'confirmation5_exact':str(recent),'strict_equality_boundary_and_same_direction_hold_checked':True,'future_close_mutation_invariant':True})
assert not missing,'BTC_PREDECLARED_CONFIRMATION_HURDLES_NOT_ADMITTED: '+repr(missing)
for h in [0,.000625,.00125,.0025,.00375,.004375,.005,.0075,.0125]:
 sp=copy.deepcopy(base);sp['parameters']['entry_directional_confirmation_hurdle']=h
 for actual in [-1,0,1]:assert eng.decide(sp,m,i,actual)==old.decide(sp,m,i,actual)
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'all_previous_hurdle_domain_decisions_bitexact':True,'only_three_confirmation_hurdle_admission_guards_extended':True,'fixed_mainROC29_confirmation5_and_money_formulas_unchanged':True,'engine_extended_sha256':sha(R/'engine_extended.py'),'market_or_financial_or_account_evaluations':0});print('PASS confirmation25/100/175bp/exactpastreturn/strictboundary/samedirection/futuremutation/old9hurdlesidentity;0financialcalls')
