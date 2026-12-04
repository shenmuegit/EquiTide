import copy,sys
from fractions import Fraction as Q
from decimal import Decimal as D
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261204T071432Z';rd=lambda p:json.loads(p.read_text());base=rd(ROOT/rd(P/'plan.json')['read_only_references']['41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89']['spec']);i=33;wrong='--stale-exit' in sys.argv;rows=[];old=module(P/'engine_extended.py','prior_unchanged_exit_policy')
for e in [0.,.005,.015]:
 for rawr in [-.035,-.03,-.029,-.015001,-.015,-.014999,-.01,-.005625,-.005,-.004375,-.0025,0,.0025,.004375,.005,.005625,.01,.014999,.015,.015001,.029,.03,.035]:
  closes=[D('100')]*80;closes[i-1]=D('100')*(D(1)+D(str(rawr)));m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};recent=Q(closes[i-1])/Q(closes[i-6])-1;r=Q(str(rawr))
  for actual in [-1,0,1]:
   sp=copy.deepcopy(base);sp['parameters']['exit_buffer_fraction']=.005 if wrong else e;wanted,a=eng.decide(sp,m,i,actual);raw=1 if r>Q('.03') else -1 if r<-Q('.03') else 1 if actual==1 and r>-Q(str(e)) else -1 if actual==-1 and r<Q(str(e)) else 0;expected=0 if raw and raw!=actual and raw*recent<=Q('.0025') else raw
   assert wanted==expected,('STALE_FIXED_EXIT_DECISION_MISMATCH',e,rawr,actual,wanted,expected)
   assert Q(a['return_exact'])==r and a['confirmation_lookback_days']==5 and Q(a['recent_confirmation_ROC_exact'])==recent
   future=copy.deepcopy(m);future['closes'][i:]=[D('9999999')]*(len(closes)-i);assert eng.decide(sp,future,i,actual)==(wanted,a)
   assert eng.decide(sp,m,i,actual)==old.decide(sp,m,i,actual)
   rows.append({'exit_buffer':e,'main_ROC':str(r),'actual_direction':actual,'desired':wanted,'future_mutation_invariant':True})
assert not wrong
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'strict_long_short_exit_equality_and_inside_band_persistence_checked':True,'entry_priority_volatility_confirmation_and_same_direction_quantity_policy_unchanged':True,'existing_engine_already_admits_requested_exit_values':True,'engine_extended_byteexact_to_immediate_prior':sha(R/'engine_extended.py')==sha(P/'engine_extended.py'),'engine_extended_sha256':sha(R/'engine_extended.py'),'guard_extension_sites':0,'market_or_financial_or_account_evaluations':0});print('PASS exit0/50/150bp/strictlongshortboundaries/entrypriority/futuremutation/unchangedengine;0financialcalls')
