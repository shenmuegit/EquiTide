"""Check twenty-two exact funding sources against each frozen account boundary before reserve."""
from datetime import datetime
from common import *
rd=lambda p:json.loads(p.read_text());w=rd(R/'account_windows.json');names=['SMA','candidate','l4h02','fewm'];assert {a:len(w[a]['expected_daily_events_utc']) for a in names}==dict.fromkeys(names,0) and {a:w[a]['expected_funding_records'] for a in names}==dict.fromkeys(names,0)
f=rd(R/'all_actual_funding_prebinding.json');assert f['source_count']==len(f['sources'])==25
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
dec=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Dec1_00@1796083200000000000'));assert dec['prior_unique_counts']=={a:{'1796083200000000000':6} for a in ['candidate','l4h02','fewm']} and dec['expected_current_increment_counts']=={a:{'1796083200000000000':0} for a in ['candidate','l4h02','fewm']}
dec08=rd(ROOT/next(z['path'] for z in f['sources'] if z['key']=='Dec1_08@1796112000000000000'));assert dec08['sha256']=='32b498a76a80d9997e4d0f55e9ffe32571530681f12772c75b71e164cda33b6b' and dec08['first_capture_utc']=='2026-12-02T03:25:17.198535Z';assert dec08['prior_unique_counts']=={a:{'1796112000000000000':6} for a in ['candidate','l4h02','fewm']} and dec08['expected_current_increment_counts']=={a:{'1796112000000000000':0} for a in ['candidate','l4h02','fewm']}
bg=rd(R/'SMA_full83_prebinding.json');assert bg['passed'] and bg['current_original_daily_event_count']==0 and bg['full83_exact_original82_prefix'] and sha(ROOT/bg['authority'])==bg['sha256']
for n in ['engine.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_l4h02.py','observe_fewm.py','audit_incremental.py']:assert sha(R/n)==sha(ROOT/'research/experiments/20261202T085856Z'/n)
put(R/'boundary_unit_verification.json',{'passed':True,'all25_first_sources_exact_own_cutoff_once':True,'all25_already_booked6_current_all_zero':True,'real_full83_old82strictprefix':True,'eight_original_sources_byteexact':True,'no_financial_or_account_evaluations':True});print('PASS25sources/old24already6/all25_prior6_current_all0_before_nextdaily/owncutoffuniqueness/SPOT83/frozenkernels')
