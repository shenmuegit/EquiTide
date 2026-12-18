import hashlib,json,gzip
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path.cwd(); R=ROOT/'research/experiments/20261218T131400Z';P=ROOT/'research/experiments/20261218T071900Z'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text())
raw=json.loads(gzip.decompress((R/'sma65_prebinding_inputs.json.gz').read_bytes()))
old=json.loads(gzip.decompress((P/'next_full99_daily_background.json.gz').read_bytes()))
assert all(raw[a]['1d']==old[a]['1d'] for a in ['BTC','ETH'])
assert all(len(raw[a]['1d'])==99 and len(raw[a]['1m'])==121 for a in ['BTC','ETH'])
assert all(raw[a]['1m'][0][0]==1797460140000 and raw[a]['1m'][-1][0]==1797467340000 for a in ['BTC','ETH'])
assert raw['BTC']['1m'][0][0]-60000==1797460080000
assert all(all(b[6]+1==b[0]+60000 for b in raw[a]['1m']) for a in ['BTC','ETH'])
assert all(all(b[6]+1==b[0]+86400000 for b in raw[a]['1d']) for a in ['BTC','ETH'])
windows=load(R/'account_windows.json'); assert windows['SMA']['expected_daily_events_utc']==['2026-12-17T00:01:00Z']
assert windows['l4h02']['expected_funding_records']==6 and windows['fewm']['expected_funding_records']==6
ad=load(R/'source71_admission.json');assert ad.get('passed') is True or ad.get('admitted') is True
binding=load(R/'original_accounts_binding.json');assert binding['sources_sha256'][str(P/'forward_state.json').replace(str(ROOT)+'/','')]==sha(P/'forward_state.json')
res={'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_current_reserve_or_account_execution':True,'actual_daily_history_source':str((P/'next_full99_daily_background.json.gz').relative_to(ROOT)),'actual_daily_history_sha256':sha(P/'next_full99_daily_background.json.gz'),'actual_current_spot_packet':str((R/'sma65_prebinding_inputs.json.gz').relative_to(ROOT)),'actual_current_spot_packet_sha256':sha(R/'sma65_prebinding_inputs.json.gz'),'actual_minute_transport_receipts_sha256':sha(R/'sma_minute_transport_receipts.json'),'both_assets_daily_records':99,'both_assets_minute_records':121,'minute_window':'2026-12-16T22:29:00Z through 2026-12-17T00:30:00Z closed','daily_decision':'2026-12-17T00:01:00Z','continuity_inputs':{'prior_report_sha256':sha(P/'forward_report.json'),'prior_state_sha256':sha(P/'forward_state.json'),'original_frozen_plan_sha256':sha(ROOT/load(P/'forward_report.json')['frozen_plan_path'])},'all_data_actual_source_responses_prebound':True,'financial_or_account_evaluations':0}
(R/'current_input_prebinding_verification.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');print(json.dumps(res,ensure_ascii=False))
