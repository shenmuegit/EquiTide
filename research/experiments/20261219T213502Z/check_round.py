import json,hashlib,sys,gzip
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
rd=lambda p:json.loads(Path(p).read_text());report=rd(R/'report.json');batch=rd(R/'batch.json');verify=rd(R/'verification.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert len(batch)==16 and len(report['configurations'])==16 and len(report['sensitivity_surface'])==18
assert verify['passed'] and verify['report_sha256']==sha(R/'report.json')
assert report['summary']['passed']==[] and len(report['summary']['rejected'])==16
for row in batch:
 z=records[row['fingerprint']];c=report['configurations'][row['fingerprint']]
 assert z['result_available'] is True and z['status']=='rejected' and z['report']=='research/experiments/20261219T213502Z/report.json' and z['report_sha256']==sha(R/'report.json')
 assert c['status']=='rejected' and len(c['scenes'])==3 and c['failed_criteria']==['ten_of_thirteen_positive_complete30d_1x_folds']
 spec=rd(ROOT/row['spec']);assert reg.fingerprint(spec)==row['fingerprint']
 arc=R/'results'/(row['name']+'.json.gz');assert arc.exists() and sha(arc)==c['archive_sha256']
 for k in '123':
  s=c['scenes'][k];assert s['net_return_pct']>0 and s['NAV_points']>100000 and len(s['folds'])==14 and s['max_drawdown_pct']>0
centers=report['deduplicated_abandoned_centers'];assert len(centers)==2
for x in centers:
 z=records[x['abandoned_pre_eval_fingerprint']];old=records[x['reused_completed_fingerprint']]
 assert z['status']=='abandoned' and not z['result_available'] and old['result_available'] and old['status']=='rejected' and old['report_sha256']==x['reused_report_sha256'] and x['no_backtest_rerun']
assert report['time_boundaries']['continuous_oos_days']==391 and report['validation']['cost_multipliers']==[1,2,3]
for x in centers:
 z=records[x['abandoned_pre_eval_fingerprint']]; assert z['status']=='abandoned' and z['result_available'] is False and z['report_sha256']==sha(ROOT/z['report'])
 assert rd(ROOT/z['report'])['fingerprint']==x['abandoned_pre_eval_fingerprint']
assert sum(v['fills_checked'] for v in [verify])==1764 and verify['margin_violations']==0 and verify['rejected_orders_checked']==0
print(json.dumps({'pass':True,'new_rejected':16,'deduplicated_centers_abandoned_without_result':2,'independent_scenes':48,'report_sha256':sha(R/'report.json'),'archive_count':len(batch)}))
