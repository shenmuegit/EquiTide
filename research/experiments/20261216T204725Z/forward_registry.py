"""Reserve and finish a new original marks-only Float SMA cutoff; preserve the original frozen account."""
import argparse,copy,json
from datetime import datetime
from common import *
PREV=ROOT/'research/experiments/20261216T184825Z';ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000)
def reserve():
 assert not (R/'forward_resume_plan.json').exists();old=json.loads((PREV/'forward_report.json').read_text());state=json.loads((PREV/'forward_state.json').read_text());window=json.loads((R/'account_windows.json').read_text())['SMA'];assert state['source_report_sha256']==sha(PREV/'forward_report.json') and state['last_completed_mark_utc']==window['start_utc']==old['cutoff_utc'];assert window['expected_daily_events_utc']==[] and ms(window['cutoff_utc'])<ms(state['next_daily_decision_utc']);frozen=ROOT/old['frozen_plan_path'];assert sha(frozen)==old['frozen_plan_sha256']==state['frozen_plan_sha256'];minutes=(ms(window['cutoff_utc'])-ms(window['start_utc']))//60000;points=len(old['configs']['forward_snapshot_combo']['scenes']['1']['equity_usdt']);resume={'source_state':rel(PREV/'forward_state.json'),'state_sha256':sha(PREV/'forward_state.json'),'source_report':rel(PREV/'forward_report.json'),'report_sha256':sha(PREV/'forward_report.json'),'resume_utc':window['start_utc'],'cutoff_utc':window['cutoff_utc'],'new_minutes':minutes,'prior_NAV_points':points,'total_NAV_points':points+minutes,'cumulative_minutes':old['configs']['forward_snapshot_combo']['scenes']['1']['elapsed_minutes']+minutes,'new_daily_references':0};plan={'frozen_at_utc':now(),'forward_resume':resume,'frozen_original_plan':rel(frozen),'frozen_original_plan_sha256':sha(frozen),'terminal_utc':json.loads(frozen.read_text())['planned_terminal_utc'],'mode':'Delayed real closed-minute reconstruction;original Float SMA65/1pct/raw75_25/10bp;marks only before next original daily decision;no real orders','failure_criteria':'Stop on missing/revised overlap,nonclosed bars,altered original rules/state,negative balances or NAV/prefix mismatch;no reset,forced sale or research adoption.'};assert minutes==120;put(R/'forward_resume_plan.json',plan);batch=[];fps={}
 for oldrow in json.loads((PREV/'forward_batch.json').read_text()):
  sp=json.loads((ROOT/oldrow['spec']).read_text());sp['parameters'].update(end_utc=window['cutoff_utc'],previous_state_sha256=resume['state_sha256'],previous_report_sha256=resume['report_sha256'],prebound_current_input_sha256=sha(R/'sma65_prebinding_inputs.json.gz'),prebound_full_daily_background_sha256=sha(ROOT/json.loads((R/'SMA_full97_prebinding.json').read_text())['full97_daily_authority']));sp['validation_plan']=rel(R/'forward_resume_plan.json')
  if sp['kind']=='combination':sp['components']=[{'fingerprint':fps[a],'weight':w} for a,w in [('BTC',.75),('ETH',.25)]]
  path=R/'specs'/(oldrow['name']+'.json');put(path,sp);row={**oldrow,'spec':rel(path),'fingerprint':reg.fingerprint(sp)}
  if 'asset' in row:fps[row['asset']]=row['fingerprint']
  batch.append(row)
 put(R/'forward_batch.json',batch);done=[]
 for row in batch:done.append(call('reserve',row));put(R/'forward_reserve.json',done)
def finish():
 assert json.loads((R/'forward_verification.json').read_text())['passed'];report=json.loads((R/'forward_report.json').read_text());assert report['cutoff_utc']==json.loads((R/'account_windows.json').read_text())['SMA']['cutoff_utc'];done=[]
 for row in json.loads((R/'forward_batch.json').read_text()):done.append(call('finish',row,'rejected',rel(R/'forward_report.json')));put(R/'forward_finish.json',done)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['reserve','finish']);globals()[p.parse_args().command]()
