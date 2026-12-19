"""Final registry/report/code/data verification for the BTC volatility-cap batch."""
from common import *
rd=lambda p:json.loads(p.read_text());plan=rd(R/'plan.json');batch=rd(R/'batch.json');report=rd(R/'report.json');v=rd(R/'verification.json');bind=rd(R/'code_binding_before_evaluation.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl')
assert v['passed'] and len(report['configs'])==len(batch)==6
for path,h in {**bind['source_sha256'],**bind['immutable_source_sha256']}.items():assert sha(ROOT/path)==h,path
for row in batch:
 x=records[row['fingerprint']];c=report['configs'][row['name']];assert x['result_available'] is True and x['status']==c['status'] and x['report_sha256']==sha(R/'report.json') and x['report']=='research/experiments/20261219T193625Z/report.json';assert reg.fingerprint(rd(ROOT/row['spec']))==row['fingerprint']
assert rd(R/'parameter_identity_verification.json')['passed'] and rd(R/'input_preflight.json')['passed']
print('PASS six BTC configurations completed, each registry finish/report hash verified, data/source binding unchanged.')
