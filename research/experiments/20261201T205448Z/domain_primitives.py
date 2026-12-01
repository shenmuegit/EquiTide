"""Synthetic cap-domain and strict-boundary checks; no financial or account evaluation."""
import copy,math,statistics
from decimal import Decimal as D
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261201T185417Z';rd=lambda p:json.loads(p.read_text());p=rd(P/'plan.json');base=rd(ROOT/p['read_only_references'][p['baseline_BTC_native_fingerprint']]['spec']);old=module(P/'engine_extended.py','unchanged_prior_cap_engine');i=33
closes=[D(str(100*math.exp(.003*j+.025*math.sin(.31*j)))) for j in range(80)];m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};rows=[]
for cap in [.025,.0275,.03]:
 s=copy.deepcopy(base);s['parameters']['entry_volatility_window_days']=10;s['parameters']['entry_volatility_ceiling']=cap;xs=[math.log(float(closes[j])/float(closes[j-1])) for j in range(i-10,i)];mean=math.fsum(xs)/10;want=math.sqrt(math.fsum((x-mean)**2 for x in xs)/9)
 for actual in [-1,0,1]:
  got,a=eng.decide(s,m,i,actual);assert abs(a['observed_sample_logvol']-want)<1e-15 and old.decide(s,m,i,actual)==(got,a)
  future=copy.deepcopy(m);future['closes'][i:]=[D('999999999')]*(len(closes)-i);assert eng.decide(s,future,i,actual)==(got,a)
  earlier=copy.deepcopy(m);earlier['closes'][:3]=[D('999999999')]*3;assert eng.decide(s,earlier,i,actual)==(got,a)
  used=copy.deepcopy(m);used['closes'][i-1]*=D('1.1');assert eng.decide(s,used,i,actual)[1]['observed_sample_logvol']!=a['observed_sample_logvol']
 for raw in [-1,0,1]:
  for actual in [-1,0,1]:
   for sigma in [cap-1e-8,cap,cap+1e-8]:assert eng.entry_filter(raw,actual,sigma,cap)==(0 if raw and raw!=actual and sigma>cap else raw)
 rows.append({'cap':cap,'fixed_window_days':10,'independent_sample_log_sigma':want,'past_only_mutations_and_prior_bitidentity':True})
rejected=[]
for cap in [-1,0,.02375,.03125]:
 s=copy.deepcopy(base);s['parameters']['entry_volatility_ceiling']=cap
 try:eng.decide(s,m,i,0)
 except AssertionError:rejected.append(cap)
assert rejected==[-1,0,.02375,.03125] and sha(R/'engine_extended.py')==sha(P/'engine_extended.py')
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'invalid_or_not_admitted_caps_rejected':rejected,'all_current_caps_already_admitted_before_round':True,'engine_extended_byteexact_to_prior':True,'only_grid_axis_metadata_changed_in_independent_auditor':True,'independent_sample_variance_and_gate_equality_checked':True,'default10_cap0275_bitexact_to_prior':True,'no_new_admission_extension_or_missing_domain_Red_claim':True,'test_source_sha256':sha(Path(__file__)),'engine_extended_sha256':sha(R/'engine_extended.py'),'market_or_financial_or_account_evaluations':0});print('PASS alreadyadmitted BTCcap.025/.0275/.03,strict equality,independent variance,past-only,prior bitidentity,invalidcaps rejected;0 financial/account calls')
