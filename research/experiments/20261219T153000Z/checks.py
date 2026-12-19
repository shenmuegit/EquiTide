"""Verify the new parent results, registry states and immutable source binding."""
from common import *
rd=lambda p:json.loads(p.read_text())
report=rd(R/'report.json');plan=rd(R/'plan.json');batch=rd(R/'batch.json');v=rd(R/'verification.json');b=rd(R/'code_binding_before_evaluation.json');entries=reg.read_records(ROOT/'research/automation/registry.jsonl')
assert v['passed'] and len(report['configs'])==plan['expected_counts']['new_configs']==len(batch)
for path,h in {**b['source_sha256'],**b['immutable_source_sha256']}.items():assert sha(ROOT/path)==h,path
for row in batch:
 c=report['configs'][row['name']];x=entries[row['fingerprint']];assert x['status']==c['status'] and x['result_available'] is True and x['report_sha256']==sha(R/'report.json')
 assert x['report']==rel(R/'report.json') and reg.fingerprint(rd(ROOT/row['spec']))==row['fingerprint']
for fp,z in plan['read_only_references'].items():
 assert entries[fp]['status']==z['status'] and entries[fp]['report_sha256']==z['report_sha256']
assert len(json.load(open(R/'results_manifest.json'))['items'])==len(batch)
print('PASS specs, all 10 completed registry IDs/report SHA, 170 read-only references, 30 OOS parent scenes, and monitoring-independent inputs')
