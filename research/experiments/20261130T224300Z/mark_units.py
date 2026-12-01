"""Check actual full82 daily inputs and unchanged daily Float template before reserve."""
import gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());a=rd(R/'source_adaptation.json')
for name,z in a['original_daily_sources'].items():assert sha(ROOT/z['template'])==z['template_sha256'] and sha(R/name)==z['adapted_sha256']
bg=rd(R/'SMA_full82_prebinding.json');cur=json.loads(gzip.decompress((ROOT/bg['authority']).read_bytes()));old=json.loads(gzip.decompress((ROOT/bg['full81_authority']).read_bytes()));assert all(len(cur[a]['1d'])==82 and cur[a]['1d'][:81]==old[a]['1d'] for a in ['BTC','ETH'])
P=ROOT/'research/experiments/20261130T204157Z';state=rd(P/'forward_state.json');oldreport=rd(P/'forward_report.json');w=rd(R/'account_windows.json')['SMA'];assert state['source_report_sha256']==sha(P/'forward_report.json') and w['expected_daily_events_utc']==['2026-11-30T00:01:00Z'] and w['start_utc']==state['last_completed_mark_utc']==oldreport['cutoff_utc'] and w['start_utc']<state['next_daily_decision_utc']<w['cutoff_utc']
meta=rd(R/'sma65_prebinding_manifest.json');assert meta['prior_state_sha256']==sha(P/'forward_state.json') and meta['prior_report_sha256']==sha(P/'forward_report.json') and meta['input_sha256']==sha(ROOT/meta['input_path']) and len(meta['provenance'])==4
for z in meta['provenance']:
 raw=ROOT/z['raw_gzip_path'];assert sha(raw)==z['raw_gzip_sha256'] and json.loads(gzip.decompress(raw.read_bytes()))==cur[z['asset']][z['interval']]
for asset in ['BTC','ETH']:
 minutes=cur[asset]['1m'];daily=cur[asset]['1d'];assert len(minutes)==121 and daily[-1][6]+1==1795996800000 and daily[-1][4]==next(z[4] for z in minutes if z[0]==1795996740000)
assert "assert not (R / 'forward_report.json').exists()" in (R/'forward.py').read_text() and not(R/'forward_report.json').exists()
put(R/'mark_input_verification.json',{'passed':True,'actual_daily_source_hashes_checked':True,'full82_exact_original81_prefix':True,'real_closed_Nov29_SPOT_day_and_121minute_overlap':True,'current_daily_event_utc':'2026-11-30T00:01:00Z','current_state_and_report_hashes_bound':True,'no_existing_output_replay_guard':True,'financial_or_account_calls':0});print('PASS actual daily Float template/full82-prefix/closed minute-day overlap/state rebinding;0 account calls')
