"""Synthetic confirmation-domain admission,strict thresholds,causality and unchanged old-domain checks."""
import copy,math,statistics
from decimal import Decimal as D
from fractions import Fraction as Q
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261203T170925Z';rd=lambda p:json.loads(p.read_text());plan=rd(P/'plan.json');base=rd(ROOT/plan['read_only_references'][plan['baseline_BTC_native_fingerprint']]['spec']);old=module(P/'engine_extended.py','prior_confirmation_domain_identity');i=33
closes=[D(str(100*math.exp(.003*j+.025*math.sin(.31*j)))) for j in range(80)];m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};rows=[];missing=[]
for hurdle in [.0025,.0075,.0125]:
 s=copy.deepcopy(base);p=s['parameters'];p['entry_directional_confirmation_hurdle']=hurdle
 try:eng.decide(s,m,i,0)
 except AssertionError:missing.append(hurdle);continue
 xs=[math.log(float(closes[j])/float(closes[j-1])) for j in range(i-10,i)];avg=math.fsum(xs)/10;sigma=math.sqrt(math.fsum((x-avg)**2 for x in xs)/9);r=Q(closes[i-1])/Q(closes[i-30])-1;recent=Q(closes[i-1])/Q(closes[i-6])-1
 for actual in [-1,0,1]:
  raw=1 if r>Q('.03') else -1 if r<Q('-.03') else 1 if actual==1 and r>Q('-.005') else -1 if actual==-1 and r<Q('.005') else 0
  pre=0 if raw and raw!=actual and sigma>.0275 else raw;expected=0 if pre and pre!=actual and pre*recent<=Q(str(hurdle)) else pre;got,a=eng.decide(s,m,i,actual);assert got==expected and Q(a['recent_confirmation_ROC_exact'])==recent and abs(a['observed_sample_logvol']-sigma)<1e-15
  future=copy.deepcopy(m);future['closes'][i:]=[D('999999999')]*(len(closes)-i);assert eng.decide(s,future,i,actual)==(got,a)
 for raw in [-1,0,1]:
  for actual in [-1,0,1]:
   for signed_recent in [Q(str(hurdle))-Q(1,10**10),Q(str(hurdle)),Q(str(hurdle))+Q(1,10**10)]:
    recent_value=raw*signed_recent;want=0 if raw and raw!=actual and raw*recent_value<=Q(str(hurdle)) else raw;assert eng.confirmation_filter(raw,actual,recent_value,hurdle)==want
 rows.append({'hurdle':hurdle,'five_day_strict_threshold_equality_blocks_new_entry':True,'same_direction_hold_preserved':True,'independent_full_signal_checked':True,'future_close_mutation_invariant':True})
assert not missing,'BTC_PREDECLARED_CONFIRMATION_HURDLES_NOT_ADMITTED: '+repr(missing)
for hurdle in [0,.000625,.00125,.0025,.00375,.004375,.005]:
 s=copy.deepcopy(base);s['parameters']['entry_directional_confirmation_hurdle']=hurdle
 for actual in [-1,0,1]:assert eng.decide(s,m,i,actual)==old.decide(s,m,i,actual)
changes={'engine_extended.py': [('hurdle in [0,.000625,.00125,.0025,.00375,.004375,.005]', 'hurdle in [0,.000625,.00125,.0025,.00375,.004375,.005,.0075,.0125]'), ("assert h in [F(0),F('.000625'),F('.00125'),F('.0025'),F('.00375'),F('.004375'),F('.005')]", "assert h in [F(0),F('.000625'),F('.00125'),F('.0025'),F('.00375'),F('.004375'),F('.005'),F('.0075'),F('.0125')]")], 'audit.py': [("hgate in [F(0),F('.000625'),F('.00125'),F('.0025'),F('.00375'),F('.004375'),F('.005')]", "hgate in [F(0),F('.000625'),F('.00125'),F('.0025'),F('.00375'),F('.004375'),F('.005'),F('.0075'),F('.0125')]")]}
for name,replacements in changes.items():
 text=(P/name).read_text().replace('BTC_ENTRY_VOL_CAP','BTC_CONFIRM_HURDLE')
 for before,after in replacements:assert text.count(before)==1;text=text.replace(before,after)
 assert (R/name).read_text()==text
red=rd(R/'primitive_pre_admission_red.json');assert red['exit_code']==1 and red['expected_missing_domain_failure'] and red['actual_expected_missing_hurdles']==[.0075,.0125] and red['test_source_sha256']==sha(Path(__file__)) and sha(ROOT/red['log'])==red['log_sha256']
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'old_domain_decisions_audit_bitexact':True,'only_three_confirmation_admission_guards_extended':True,'all_money_and_ETH_formulas_unchanged':True,'test_source_sha256':sha(Path(__file__)),'engine_extended_sha256':sha(R/'engine_extended.py'),'expected_pre_admission_red_receipt':rel(R/'primitive_pre_admission_red.json'),'market_or_financial_or_account_evaluations':0});print('PASS newconfirmation75/125bp domains,exact strict boundaries,hold protection,causality,independent signal,old-domain identity;only3guards;0financialcalls')
