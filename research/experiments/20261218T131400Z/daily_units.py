"""Exercise actual original daily input validation and reject causal/data faults before reserve."""
import copy,json,gzip
from common import *
import forward
P=ROOT/'research/experiments/20261218T071900Z';old=json.loads((P/'forward_report.json').read_text());state=json.loads((P/'forward_state.json').read_text());w=json.loads((R/'account_windows.json').read_text())['SMA'];authority=ROOT/'research/experiments/20261218T071900Z/next_full99_daily_background.json.gz'
plan={'source_report':rel(P/'forward_report.json'),'report_sha256':sha(P/'forward_report.json'),'source_state':rel(P/'forward_state.json'),'state_sha256':sha(P/'forward_state.json'),'frozen_original_plan':old['frozen_plan_path'],'frozen_original_plan_sha256':old['frozen_plan_sha256'],'daily_overlap_source':rel(authority),'daily_overlap_sha256':sha(authority),'resume_utc':w['start_utc'],'cutoff_utc':w['cutoff_utc']}
x=json.loads(gzip.decompress((R/'sma65_prebinding_inputs.json.gz').read_bytes()));forward.validate(plan,x);faults=[]
for name in ['missing_minute','wrong_overlap','future_daily','daily_close_mismatch','negative_volume','revised_old_daily','wrong_state_hash']:
 y=copy.deepcopy(x);p=copy.deepcopy(plan)
 if name=='missing_minute':y['BTC']['1m'].pop(20)
 elif name=='wrong_overlap':y['BTC']['1m'][0][4]='1'
 elif name=='future_daily':y['BTC']['1d'][-1][6]+=86400000
 elif name=='daily_close_mismatch':y['BTC']['1d'][-1][4]=str(float(y['BTC']['1d'][-1][4])+.01)
 elif name=='negative_volume':y['ETH']['1m'][20][7]='-1'
 elif name=='revised_old_daily':y['ETH']['1d'][2][4]='1'
 else:p['state_sha256']='0'*64
 try:forward.validate(p,y)
 except (AssertionError,KeyError):faults.append(name)
assert len(faults)==7
put(R/'daily_input_verification.json',{'passed':True,'actual_validate_source_sha256':sha(R/'forward.py'),'real_full99_validated':True,'faults_rejected':faults,'before_any_current_reserve':True,'financial_or_account_evaluations':0});print('PASS actual daily validation and7causal/sourcefaults;0accountcalls')
