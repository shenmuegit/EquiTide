from common import *
import copy
from datetime import datetime
rd=lambda p:json.loads(p.read_text());w=rd(R/'account_windows.json');f=rd(R/'all_actual_funding_prebinding.json');assert f['source_count']==36
expected={'SMA':0,'candidate':0,'l4h02':6,'fewm':6};assert {a:w[a]['expected_funding_records'] for a in expected}==expected and {a:len(w[a]['expected_daily_events_utc']) for a in expected}=={'SMA':0,'candidate':0,'l4h02':1,'fewm':1}
def own(proof):
 for a,ts in proof['prior_unique_counts'].items():
  lo=int(datetime.fromisoformat(w[a]['start_utc'].replace('Z','+00:00')).timestamp())*1000000000;hi=int(datetime.fromisoformat(w[a]['cutoff_utc'].replace('Z','+00:00')).timestamp())*1000000000
  for t,prior in ts.items():
   maximum=proof['maximum_once_counts_by_timestamp'][t];inc=proof['expected_current_increment_counts'][a][t];assert inc==(maximum if lo<int(t)<=hi else 0) and prior+inc==(maximum if int(t)<=hi else 0)
for item in f['sources']:
 assert sha(ROOT/item['path'])==item['sha256'];own(rd(ROOT/item['path']))
x=rd(ROOT/next(z['path'] for z in f['sources'] if z['key'].startswith('Dec5_00@')));own(x);bad=copy.deepcopy(x);t=next(iter(bad['maximum_once_counts_by_timestamp']));bad['expected_current_increment_counts']['candidate'][t]=bad['maximum_once_counts_by_timestamp'][t]
try:own(bad)
except AssertionError:rejected=True
else:raise AssertionError('Wrong C owner accepted settlement outside its own window')
for n in ['engine.py','engine_extended.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_fewm.py','audit_incremental.py']:assert sha(R/n)==sha(ROOT/'research/experiments/20261205T192320Z'/n)
assert rd(R/'prebound_LF_input_verification.json')['passed'];bg=rd(R/'SMA_full86_prebinding.json');assert bg['full86_exact_original85_prefix'] and bg['current_original_daily_event_count']==0
put(R/'boundary_unit_verification.json',{'passed':True,'current_expected_funding_records':expected,'source_count':36,'all_source_actual_timestamps_and_per_owner_increment_checked':True,'wrong_C_owner_outside_current_window_rejected':True,'all8_frozen_money_signal_audit_kernels_byteexact':True,'prebound_real_LF_inputs_before_reserve':True,'no_financial_or_account_evaluations':True});put(R/'collector_event_scope_pre_reserve_verification.json',{'passed':True,'real_current_counts':expected,'wrong_owner_fixture_rejected':True,'financial_or_account_or_GET_calculations':0});print('PASS36 real funding sources/own-window increments/wrong-owner rejection/full86/original kernels')
