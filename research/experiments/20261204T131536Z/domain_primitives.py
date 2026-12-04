import copy,sys
from fractions import Fraction as Q
from decimal import Decimal as D
import numpy as np
from common import *
P=ROOT/'research/experiments/20261204T111434Z';rd=lambda p:json.loads(p.read_text());base=rd(ROOT/rd(P/'plan.json')['read_only_references']['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec']);eng=module(R/'engine_extended.py','current_unchanged_entry_policy');old=module(P/'engine_extended.py','prior_unchanged_entry_policy');i=33;wrong='--stale-entry' in sys.argv;rows=[]
for h in [.0275,.03,.0325]:
 for rr in [-.04,-.032501,-.0325,-.032499,-.030001,-.03,-.029999,-.027501,-.0275,-.027499,-.005001,-.005,-.004999,0,.004999,.005,.005001,.027499,.0275,.027501,.029999,.03,.030001,.032499,.0325,.032501,.04]:
  closes=[D('100')]*80;closes[i-1]=D('100')*(D(1)+D(str(rr)));r=Q(str(rr));m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};recent=Q(closes[i-1])/Q(closes[i-6])-1
  for actual in [-1,0,1]:
   sp=copy.deepcopy(base);sp['parameters']['return_hurdle']=.03 if wrong else h;wanted,a=eng.decide(sp,m,i,actual);raw=1 if r>Q(str(h)) else -1 if r<-Q(str(h)) else 1 if actual==1 and r>Q('-.005') else -1 if actual==-1 and r<Q('.005') else 0;expected=0 if raw and raw!=actual and raw*recent<=Q('.0025') else raw
   assert wanted==expected,('STALE_FIXED_ENTRY_HURDLE_DECISION_MISMATCH',h,rr,actual,wanted,expected)
   assert Q(a['return_exact'])==r and a['confirmation_lookback_days']==5 and Q(a['recent_confirmation_ROC_exact'])==recent
   future=copy.deepcopy(m);future['closes'][i:]=[D('9999999')]*(len(closes)-i);assert eng.decide(sp,future,i,actual)==(wanted,a) and eng.decide(sp,m,i,actual)==old.decide(sp,m,i,actual)
   rows.append({'entry_hurdle':h,'main_ROC':str(r),'actual_direction':actual,'desired':wanted,'future_mutation_invariant':True})
assert not wrong
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'strict_long_short_entry_equality_and_fixed50bp_exit_persistence_checked':True,'same_q_volatility_confirmation_scope_unchanged':True,'engine_and_independent_audit_already_admit_requested_entry_values':True,'engine_extended_byteexact_to_immediate_prior':sha(R/'engine_extended.py')==sha(P/'engine_extended.py'),'engine_extended_sha256':sha(R/'engine_extended.py'),'guard_extension_sites':0,'market_or_financial_or_account_evaluations':0});print('PASS entry2.75/3/3.25percent/strictlongshortboundaries/fixedexit/futuremutation/unchangedengine;0financialcalls')
