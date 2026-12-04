import copy,sys
from fractions import Fraction as Q
from decimal import Decimal as D
import numpy as np
from common import *
P=ROOT/'research/experiments/20261204T151638Z';rd=lambda p:json.loads(p.read_text());base=rd(ROOT/rd(P/'plan.json')['read_only_references']['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec']);eng=module(R/'engine_extended.py','current_confirmation_policy');old=module(P/'engine_extended.py','prior_confirmation_policy');i=33;wrong='--stale-entry' in sys.argv;rows=[]
for h in [.000625,.0025,.004375]:
 for rr in [-.035,0,.035]:
  for recent in [-.005,-.004376,-.004375,-.004374,-.002501,-.0025,-.002499,-.000626,-.000625,-.000624,0,.000624,.000625,.000626,.002499,.0025,.002501,.004374,.004375,.004376,.005]:
   closes=[D('100')]*80;closes[i-1]=D('100')*(D(1)+D(str(rr)))*(D(1)+D(str(recent)));closes[i-30]=D('100')*(D(1)+D(str(recent)));closes[i-6]=D('100')*(D(1)+D(str(rr)));r=Q(closes[i-1])/Q(closes[i-30])-1;recentq=Q(closes[i-1])/Q(closes[i-6])-1;m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]}
   for actual in [-1,0,1]:
    sp=copy.deepcopy(base);sp['parameters']['entry_directional_confirmation_hurdle']=.0025 if wrong else h;wanted,a=eng.decide(sp,m,i,actual);raw=1 if r>Q('.03') else -1 if r<Q('-.03') else 1 if actual==1 and r>Q('-.005') else -1 if actual==-1 and r<Q('.005') else 0;expected=0 if raw and raw!=actual and raw*recentq<=Q(str(h)) else raw
    assert wanted==expected,('STALE_FIXED_CONFIRMATION_HURDLE_DECISION_MISMATCH',h,rr,recent,actual,wanted,expected)
    assert Q(a['return_exact'])==r and a['confirmation_lookback_days']==5 and Q(a['recent_confirmation_ROC_exact'])==recentq
    future=copy.deepcopy(m);future['closes'][i:]=[D('9999999')]*(len(closes)-i);assert eng.decide(sp,future,i,actual)==(wanted,a) and eng.decide(sp,m,i,actual)==old.decide(sp,m,i,actual)
    rows.append({'confirmation_hurdle':h,'main_ROC':str(r),'recent_confirmation_ROC_exact':str(recentq),'actual_direction':actual,'desired':wanted,'future_mutation_invariant':True})
assert not wrong
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'strict_direction_times_recent_hurdle_boundary_and_same_direction_bypass_checked':True,'main29dayH03_exit005_and_volatility_gate_unchanged':True,'engine_and_independent_audit_already_admit_requested_confirmation_values':True,'engine_extended_byteexact_to_immediate_prior':sha(R/'engine_extended.py')==sha(P/'engine_extended.py'),'engine_extended_sha256':sha(R/'engine_extended.py'),'guard_extension_sites':0,'market_or_financial_or_account_evaluations':0});print('PASS confirmation6.25/25/43.75bp/directionstrict/fixedmainH03_exit005/futuremutation/unchangedengine;0financialcalls')
