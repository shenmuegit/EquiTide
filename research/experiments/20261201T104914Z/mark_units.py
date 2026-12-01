"""Verify actual mark-only source identity, daily82 prefix and UTC cutoff without account calls."""
import ast,gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());a=rd(R/'source_adaptation.json')
for name,z in a['original_mark_only_sources'].items():assert sha(ROOT/z['template'])==z['template_sha256'] and sha(R/name)==z['adapted_sha256']
bg=rd(R/'SMA_full82_prebinding.json');cur=json.loads(gzip.decompress((ROOT/bg['authority']).read_bytes()));old=json.loads(gzip.decompress((ROOT/bg['full81_authority']).read_bytes()));assert all(len(cur[a]['1d'])==82 and cur[a]['1d'][:81]==old[a]['1d'] for a in ['BTC','ETH'])
P=ROOT/'research/experiments/20261201T084712Z';state=rd(P/'forward_state.json');oldreport=rd(P/'forward_report.json');w=rd(R/'account_windows.json')['SMA'];assert state['source_report_sha256']==sha(P/'forward_report.json') and w['expected_daily_events_utc']==[] and w['start_utc']==state['last_completed_mark_utc']==oldreport['cutoff_utc'] and w['cutoff_utc']<state['next_daily_decision_utc']
assert "'--reproduce' not in sys.argv" in (R/'forward.py').read_text() and not(R/'forward_report.json').exists()
put(R/'mark_input_verification.json',{'passed':True,'all3_actual_source_hashes_checked':True,'full82_exact_original81_prefix':True,'cutoff_before_next_daily':True,'current_state_and_report_hashes_bound':True,'no_existing_output_replay_guard':True,'financial_or_account_calls':0});print('PASS actual mark-only sources/full82-prefix/UTCcutoff/replayguards;0accountcalls')
