"""Synthetic window admission,exact directional-return arithmetic,hold protection and future mutation."""
import copy,math
from decimal import Decimal as D
from fractions import Fraction as Q
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261203T211025Z';rd=lambda p:json.loads(p.read_text());plan=rd(P/'plan.json');base=rd(ROOT/plan['read_only_references'][plan['baseline_BTC_native_fingerprint']]['spec']);old=module(P/'engine_extended.py','old_confirm_window_policy');i=33
closes=[D(str(100*math.exp(.003*j+.025*math.sin(.31*j)))) for j in range(80)];m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};missing=[];rows=[]
for window in [1,5,9]:
 spec=copy.deepcopy(base);spec['parameters']['entry_directional_confirmation_lookback_days']=window
 try:eng.decide(spec,m,i,0)
 except AssertionError:missing.append(window);continue
 recent=Q(closes[i-1])/Q(closes[i-window-1])-1;assert eng.btc_confirmation_return(closes,i,window)==recent
 for actual in [-1,0,1]:
  got,audit=eng.decide(spec,m,i,actual);assert Q(audit['recent_confirmation_ROC_exact'])==recent and audit['confirmation_lookback_days']==window and Q(audit['confirmation_hurdle_fraction'])==Q('.0025')
  raw= audit['raw_desired_before_confirmation_filter'];expected=0 if raw and raw!=actual and raw*recent<=Q('.0025') else raw;assert got==expected
  future=copy.deepcopy(m);future['closes'][i:]=[D('99999999')]*(len(closes)-i);assert eng.decide(spec,future,i,actual)==(got,audit)
 rows.append({'window_days':window,'independent_recent_fraction_exact':str(recent),'causal_future_close_mutation_invariant':True})
assert not missing,'BTC_PREDECLARED_CONFIRMATION_WINDOWS_NOT_ADMITTED: '+repr(missing)
for window in [2,3,4,5,6,8]:
 spec=copy.deepcopy(base);spec['parameters']['entry_directional_confirmation_lookback_days']=window
 for actual in [-1,0,1]:assert eng.decide(spec,m,i,actual)==old.decide(spec,m,i,actual)
for raw in [-1,0,1]:
 for actual in [-1,0,1]:
  for signed in [Q('.0025')-Q(1,10**10),Q('.0025'),Q('.0025')+Q(1,10**10)]:
   recent=raw*signed;expected=0 if raw and raw!=actual and raw*recent<=Q('.0025') else raw;assert eng.confirmation_filter(raw,actual,recent,.0025)==expected
changes={'engine_extended.py': [('W in [2,3,4,5,6,8]', 'W in [1,2,3,4,5,6,8,9]'), ('window in [0,2,3,4,5,6,8]', 'window in [0,1,2,3,4,5,6,8,9]')], 'audit.py': [('W in [2,3,4,5,6,8]', 'W in [1,2,3,4,5,6,8,9]'), ('if hgate:assert W in [2,4,5,6,8]', 'if hgate:assert W in [1,2,4,5,6,8,9]')]}
for name,replacements in changes.items():
 text=(P/name).read_text().replace('BTC_CONFIRM_HURDLE','BTC_CONFIRM_WINDOW')
 for a,b in replacements:assert text.count(a)==1;text=text.replace(a,b)
 assert (R/name).read_text()==text
red=rd(R/'primitive_pre_admission_red.json');assert red['exit_code']==1 and red['expected_missing_domain_failure'] and red['actual_expected_missing_windows']==[1,9] and red['test_source_sha256']==sha(Path(__file__)) and sha(ROOT/red['log'])==red['log_sha256']
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'old_domain_engine_decisions_audit_bitexact':True,'only_four_window_admission_guards_extended_plus_axis_metadata_rename':True,'money_and_ETH_formulas_unchanged':True,'test_source_sha256':sha(Path(__file__)),'engine_extended_sha256':sha(R/'engine_extended.py'),'market_or_financial_or_account_evaluations':0});print('PASS window1/5/9/exactROC/strict25bp/hold protection/futuremutation/old3..6identity;4guard sites;0financialcalls')
