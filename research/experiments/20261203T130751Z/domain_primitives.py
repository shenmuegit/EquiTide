"""Synthetic cap admission,independent sample variance and causal strict-boundary checks;no PnL/account calls."""
import copy,math,statistics
from decimal import Decimal as D
import numpy as np
from common import *
import engine_extended as eng
P=ROOT/'research/experiments/20261203T110750Z';rd=lambda p:json.loads(p.read_text());p=rd(P/'plan.json');base=rd(ROOT/p['read_only_references'][p['baseline_BTC_native_fingerprint']]['spec']);old=module(P/'engine_extended.py','prior_default_cap_identity');i=33
closes=[D(str(100*math.exp(.003*j+.025*math.sin(.31*j)))) for j in range(80)];m={'asset':'BTC','closes':closes,'frame':{'available_ts':1700000000000000000+np.arange(80*1440,dtype=np.int64)*MIN},'signal_funds':[]};rows=[];missing=[]
for cap in [.000625,.0275,.055,.00125,.05375,.0025,.0525,.00375,.05125,.005,.05]:
 s=copy.deepcopy(base);s['parameters']['entry_volatility_window_days']=10;s['parameters']['entry_volatility_ceiling']=cap
 try:eng.decide(s,m,i,0)
 except AssertionError:missing.append(cap);continue
 xs=[math.log(float(closes[j])/float(closes[j-1])) for j in range(i-10,i)];mean=math.fsum(xs)/10;want=math.sqrt(math.fsum((x-mean)**2 for x in xs)/9)
 for actual in [-1,0,1]:
  got,a=eng.decide(s,m,i,actual);assert abs(a['observed_sample_logvol']-want)<1e-15
  if cap in [.0275,.00125,.05375,.0025,.0525,.00375,.05125,.005,.05]:assert old.decide(s,m,i,actual)==(got,a)
  future=copy.deepcopy(m);future['closes'][i:]=[D('999999999')]*(len(closes)-i);assert eng.decide(s,future,i,actual)==(got,a)
  earlier=copy.deepcopy(m);earlier['closes'][:3]=[D('999999999')]*3;assert eng.decide(s,earlier,i,actual)==(got,a)
  used=copy.deepcopy(m);used['closes'][i-1]*=D('1.1');assert eng.decide(s,used,i,actual)[1]['observed_sample_logvol']!=a['observed_sample_logvol']
 for raw in [-1,0,1]:
  for actual in [-1,0,1]:
   for sigma in [cap-1e-8,cap,cap+1e-8]:assert eng.entry_filter(raw,actual,sigma,cap)==(0 if raw and raw!=actual and sigma>cap else raw)
 rows.append({'cap':cap,'window':10,'independent_sample_log_sigma':want,'all_directions_future_and_past_prefix_mutations_checked':True,'strict_cap_equality_passes':True})
assert not missing,'BTC_PREDECLARED_CAPS_NOT_ADMITTED: '+repr(missing)
rejected=[]
for cap in [-1,0,.000624,.05501]:
 s=copy.deepcopy(base);s['parameters']['entry_volatility_ceiling']=cap
 try:eng.decide(s,m,i,0)
 except AssertionError:rejected.append(cap)
assert rejected==[-1,0,.000624,.05501]
prior='[.00125,.0025,.00375,.005,.00625,.0075,.00875,.01,.01125,.0125,.01375,.015,.01625,.0175,.01875,.02,.02125,.0225,.02375,.025,.026125,.02625,.0275,.02875,.028875,.03,.03125,.0325,.03375,.035,.03625,.0375,.03875,.04,.04125,.0425,.04375,.045,.04625,.0475,.04875,.05,.05125,.0525,.05375]';new='[.000625,.00125,.0025,.00375,.005,.00625,.0075,.00875,.01,.01125,.0125,.01375,.015,.01625,.0175,.01875,.02,.02125,.0225,.02375,.025,.026125,.02625,.0275,.02875,.028875,.03,.03125,.0325,.03375,.035,.03625,.0375,.03875,.04,.04125,.0425,.04375,.045,.04625,.0475,.04875,.05,.05125,.0525,.05375,.055]';assert (P/'engine_extended.py').read_text().count(prior)==1 and (P/'audit.py').read_text().count(prior)==1;assert (R/'engine_extended.py').read_text()==(P/'engine_extended.py').read_text().replace(prior,new) and (R/'audit.py').read_text()==(P/'audit.py').read_text().replace(prior,new)
admission=rd(R/'current_cap_admission_resolution.json');assert admission['actual_expected_missing_before_current_admission']==[.000625,.055] and admission['already_code_admitted_caps']==[]
red=rd(R/'primitive_pre_admission_red.json');assert red['exit_code']==1 and red['expected_missing_domain_failure'] and red['test_source_sha256']==sha(Path(__file__)) and sha(ROOT/red['log'])==red['log_sha256']
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'rejected_not_admitted_or_invalid_caps':rejected,'default_cap0275_bitexact_to_prior':True,'only_one_BTC_cap_guard_changed_in_extended_engine_and_auditor':True,'independent_variance_and_gate_equality_checked':True,'ETH_domains_and_money_unchanged':True,'test_source_sha256':sha(Path(__file__)),'engine_extended_sha256':sha(R/'engine_extended.py'),'expected_pre_admission_red_receipt':rel(R/'primitive_pre_admission_red.json'),'market_or_financial_or_account_evaluations':0});print('PASS BTCcap.000625/.0275/.055,both outercaps missing before actual Red;protected.005/.05 synthetic independent variance,causality,equality,default identity;actualRed retained;only2 cap guards changed;0 finance/accounts')
