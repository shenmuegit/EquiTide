"""Verify unchanged original Float marks code and real83/82 prefix/current cutoff before reserve."""
import ast,gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());a=rd(R/'source_adaptation.json')
for name,z in a['original_mark_only_sources'].items():assert sha(ROOT/z['template'])==z['template_sha256'] and sha(R/name)==z['adapted_sha256']
M=ROOT/'research/experiments/20261201T205448Z'
for name in ['forward.py','audit_forward.py']:
 want=(M/name).read_text().replace('SMA_full82_prebinding','SMA_full83_prebinding').replace('full81_authority','full82_authority').replace("len(daily[a]['1d'])==82","len(daily[a]['1d'])==83").replace("daily[a]['1d'][:81]","daily[a]['1d'][:82]").replace('full82_daily_background_readonly','full83_daily_background_readonly').replace('already completed Nov30 daily decision','already completed Dec1 daily decision');assert (R/name).read_text()==want
bg=rd(R/'SMA_full83_prebinding.json');cur=json.loads(gzip.decompress((ROOT/bg['authority']).read_bytes()));old=json.loads(gzip.decompress((ROOT/bg['full82_authority']).read_bytes()));assert all(len(cur[a]['1d'])==83 and cur[a]['1d'][:82]==old[a]['1d'] for a in ['BTC','ETH'])
P=ROOT/'research/experiments/20261201T225548Z';s=rd(P/'forward_state.json');w=rd(R/'account_windows.json')['SMA'];assert s['source_report_sha256']==sha(P/'forward_report.json') and w['expected_daily_events_utc']==[] and w['start_utc']==s['last_completed_mark_utc'] and w['cutoff_utc']<s['next_daily_decision_utc']=='2026-12-02T00:01:00Z'
assert "'--reproduce' not in sys.argv" in (R/'forward.py').read_text() and not(R/'forward_report.json').exists()
put(R/'mark_input_verification.json',{'passed':True,'mode':'original_marks_only_once','full83_exact_original82_prefix':True,'actual_mark_and_independent_audit_code_equal_to_prior_except_background_metadata_and_completed_day_label':True,'current_state_report_and_cutoff_before_next_daily_bound':True,'next_daily_cursor_not_advanced_early':True,'all3_actual_source_hashes_checked':True,'no_existing_output_replay_guard':True,'financial_or_account_calls':0});print('PASS originalFloat marks/audit exact specified metadata transforms;real83exact82prefix/Dec2 daily cursor/oldbook/cutoff/guards;0 account calls')
