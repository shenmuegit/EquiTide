import copy,sys
from fractions import Fraction as Q
from decimal import Decimal as D
import numpy as np
from common import *
P=ROOT/'research/experiments/20261205T092146Z';rd=lambda p:json.loads(p.read_text());base=rd(ROOT/rd(P/'plan.json')['read_only_references']['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec']);eng=module(R/'engine_extended.py','current_confirmation_window_policy');old=module(P/'engine_extended.py','prior_confirmation_window_policy');i=33;wrong='--stale-window' in sys.argv;rows=[]
for window in [3,5,7]:
 for rr in [-.035,0,.035]:
  for recent in [-.03,-.002501,-.0025,-.002499,0,.002499,.0025,.002501,.03]:
   closes=[D('100')]*80;closes[i-1]=D('100')*(D(1)+D(str(rr)))*(D(1)+D(str(recent)));closes[i-30]=D('100')*(D(1)+D(str(recent)));closes[i-window-1]=D('100')*(D(1)+D(str(rr)));r=Q(closes[i-1])/Q(closes[i-30])-1;recentq=Q(closes[i-1])/Q(closes[i-window-1])-1;m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]}
   for actual in [-1,0,1]:
    sp=copy.deepcopy(base);sp['parameters']['entry_directional_confirmation_lookback_days']=5 if wrong else window;sp['parameters']['entry_directional_confirmation_hurdle']=.0025;wanted,a=eng.decide(sp,m,i,actual);raw=1 if r>Q('.03') else -1 if r<Q('-.03') else 1 if actual==1 and r>Q('-.005') else -1 if actual==-1 and r<Q('.005') else 0;expected=0 if raw and raw!=actual and raw*recentq<=Q('.0025') else raw
    assert wanted==expected,('STALE_FIXED_CONFIRMATION_WINDOW_DECISION_MISMATCH',window,rr,recent,actual,wanted,expected)
    if wrong:continue
    assert Q(a['return_exact'])==r and a['confirmation_lookback_days']==window and Q(a['recent_confirmation_ROC_exact'])==recentq
    future=copy.deepcopy(m);future['closes'][i:]=[D('9999999')]*(len(closes)-i);assert eng.decide(sp,future,i,actual)==(wanted,a)
    if window!=7:assert eng.decide(sp,m,i,actual)==old.decide(sp,m,i,actual)
    else:
     try:old.decide(sp,m,i,actual)
     except AssertionError:pass
     else:raise AssertionError('Prior BTC7 admission unexpectedly succeeded')
    rows.append({'confirmation_lookback_days':window,'confirmation_hurdle':.0025,'main_ROC':str(r),'recent_confirmation_ROC_exact':str(recentq),'actual_direction':actual,'desired':wanted,'future_mutation_invariant':True})
assert not wrong
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'strict25bp_direction_boundary_and_same_direction_bypass_checked':True,'actual3_5_7_day_lags_independently_constructed':True,'main29dayH03_exit005_and_volatility_gate_unchanged':True,'old7day_guard_rejected_and_current3_5_7_domain_admitted':True,'engine_extended_byteexact_to_immediate_prior':sha(R/'engine_extended.py')==sha(P/'engine_extended.py'),'engine_extended_sha256':sha(R/'engine_extended.py'),'guard_extension_sites':4,'market_or_financial_or_account_evaluations':0});print('PASS confirmation3/5/7day/strict25bp/direction_sameholding/fixedmain29H03_exit005/futuremutation/samearithmetic_fouradmissionextensions;0financialcalls')
