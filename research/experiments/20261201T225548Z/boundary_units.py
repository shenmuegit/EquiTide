"""Check twenty-two exact funding sources against each frozen account boundary before reserve."""
from datetime import datetime
from common import *
rd=lambda p:json.loads(p.read_text());w=rd(R/'account_windows.json');names=['SMA','candidate','l4h02','fewm'];assert {a:len(w[a]['expected_daily_events_utc']) for a in names}=={'SMA':1,'candidate':1,'l4h02':0,'fewm':0} and {a:w[a]['expected_funding_records'] for a in names}=={'SMA':0,'candidate':6,'l4h02':0,'fewm':0}
f=rd(R/'all_actual_funding_prebinding.json');assert f['source_count']==len(f['sources'])==24
for item in f['sources']:
 q=rd(ROOT/item['path']);assert q['passed'] and sha(ROOT/item['path'])==item['sha256']
 for a,ts in q['prior_unique_counts'].items():
  cut=int(datetime.fromisoformat(w[a]['cutoff_utc'].replace('Z','+00:00')).timestamp())*1000000000;lo=int(datetime.fromisoformat(w[a]['start_utc'].replace('Z','+00:00')).timestamp())*1000000000
  for t,prior in ts.items():
   maximum=q['maximum_once_counts_by_timestamp'][t];inc=q['expected_current_increment_counts'][a][t];assert prior+inc==(maximum if int(t)<=cut else 0) and inc==(maximum if lo<int(t)<=cut else 0)
latest=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Nov29_08'));assert latest['prior_unique_counts']=={a:{'1795939200002000000':6} for a in ['candidate','l4h02','fewm']} and latest['expected_current_increment_counts']=={a:{'1795939200002000000':0} for a in ['candidate','l4h02','fewm']}
new=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Nov29_16'));assert new['prior_unique_counts']=={a:{'1795968000002000000':6} for a in ['candidate','l4h02','fewm']} and new['expected_current_increment_counts']=={a:{'1795968000002000000':0} for a in ['candidate','l4h02','fewm']}
last=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Nov30_00'));assert last['prior_unique_counts']=={a:{'1795996800000000000':6} for a in ['candidate','l4h02','fewm']} and last['expected_current_increment_counts']=={a:{'1795996800000000000':0} for a in ['candidate','l4h02','fewm']}
latest08=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Nov30_08'));assert latest08['prior_unique_counts']=={a:{'1796025600001000000':6} for a in ['candidate','l4h02','fewm']} and latest08['expected_current_increment_counts']=={a:{'1796025600001000000':0} for a in ['candidate','l4h02','fewm']}
new16=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Nov30_16'));assert new16['prior_unique_counts']=={a:{'1796054400000000000':6} for a in ['candidate','l4h02','fewm']} and new16['expected_current_increment_counts']=={a:{'1796054400000000000':0} for a in ['candidate','l4h02','fewm']}
dec=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Dec1_00@1796083200000000000'));assert dec['prior_unique_counts']=={a:{'1796083200000000000':(0 if a=='candidate' else 6)} for a in ['candidate','l4h02','fewm']} and dec['expected_current_increment_counts']=={a:{'1796083200000000000':(6 if a=='candidate' else 0)} for a in ['candidate','l4h02','fewm']}
bg=rd(R/'SMA_full83_prebinding.json');assert bg['passed'] and bg['current_original_daily_event_count']==1 and bg['full83_exact_original82_prefix'] and sha(ROOT/bg['authority'])==bg['sha256']
for n in ['engine.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_l4h02.py','observe_fewm.py','audit_incremental.py']:assert sha(R/n)==sha(ROOT/'research/experiments/20261201T205448Z'/n)
put(R/'boundary_unit_verification.json',{'passed':True,'all24_first_sources_exact_own_cutoff_once':True,'old23_already6_new24_priorC0_LF6_currentC6':True,'real_full83_old82strictprefix':True,'eight_original_sources_byteexact':True,'no_financial_or_account_evaluations':True});print('PASS24sources/old23already6/currentC6_before_daily/owncutoffuniqueness/SPOT83/frozenkernels')
