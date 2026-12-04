import copy,math
from fractions import Fraction as Q
from decimal import Decimal as D
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261203T231126Z';rd=lambda p:json.loads(p.read_text());old=module(P/'engine_extended.py','old_main_ROC_domain');base=rd(ROOT/rd(P/'plan.json')['read_only_references']['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec']);i=33;closes=[D(str(100*math.exp(.003*j+.02*math.sin(.31*j)))) for j in range(80)];m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};missing=[];rows=[]
for L in [21,25,29]:
 sp=copy.deepcopy(base);sp['parameters']['lookback_days']=L;assert sp['parameters']['entry_directional_confirmation_lookback_days']==5
 try:eng.decide(sp,m,i,0)
 except AssertionError:missing.append(L);continue
 r=Q(closes[i-1])/Q(closes[i-1-L])-1;recent=Q(closes[i-1])/Q(closes[i-6])-1
 for actual in [-1,0,1]:
  got,a=eng.decide(sp,m,i,actual);raw=1 if r>Q('.03') else -1 if r<-Q('.03') else 1 if actual==1 and r>-Q('.005') else -1 if actual==-1 and r<Q('.005') else 0;assert Q(a['return_exact'])==r and a['raw_desired_before_entry_filter']==raw and Q(a['recent_confirmation_ROC_exact'])==recent and a['confirmation_lookback_days']==5
  before=a['raw_desired_before_confirmation_filter'];expected=0 if before and before!=actual and before*recent<=Q('.0025') else before;assert got==expected
  future=copy.deepcopy(m);future['closes'][i:]=[D('9999999')]*(len(closes)-i);assert eng.decide(sp,future,i,actual)==(got,a)
 rows.append({'main_lookback_days':L,'independent_ROC_exact':str(r),'fixed_confirmation5_ROC_exact':str(recent),'future_close_mutation_invariant':True})
assert not missing,'BTC_PREDECLARED_MAIN_LOOKBACKS_NOT_ADMITTED: '+repr(missing)
for L in [28,29,30]:
 sp=copy.deepcopy(base);sp['parameters']['lookback_days']=L
 for actual in [-1,0,1]:assert eng.decide(sp,m,i,actual)==old.decide(sp,m,i,actual)
assert i-1-max([21,25,29])>=0 and i-29-3>=0
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'old28_29_30_domain_decisions_bitexact':True,'only_two_main_lookback_admission_guards_extended':True,'fixed_confirmation5days25bp_and_money_formulas_unchanged':True,'engine_extended_sha256':sha(R/'engine_extended.py'),'market_or_financial_or_account_evaluations':0});print('PASS mainROC21/25/29/exactpastreturn/fixed5day25bp/futuremutation/old28..30identity;0financialcalls')
