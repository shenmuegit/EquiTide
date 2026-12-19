"""Check all nine predeclared V x C configs, prior exact results, and new identities."""
import json,sys
from pathlib import Path
ROOT=Path.cwd();R=Path('research/experiments/20261219T174631Z');sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
p=json.load(open(R/'plan.json'));records=reg.read_records(ROOT/'research/automation/registry.jsonl');grid=p['native_grid'];assert len(grid)==9 and len({x['fingerprint']for x in grid})==9
for x in grid:
 assert x['asset']=='BTC' and x['W']in [3,4,10]and x['C']in [.025,.0275,.03]
 if x['readonly']:assert records[x['fingerprint']]['result_available'] is True
 else:assert reg.fingerprint(json.load(open(ROOT/x['spec'])))==x['fingerprint'] and x['fingerprint'] not in records
assert sum(x['readonly']for x in grid)==3 and sum(not x['readonly']for x in grid)==6 and p['expected_counts']['new_native']==6
out={'passed':True,'grid_points':9,'new_points':6,'read_only_control_points':3,'two_axes':['BTC_ENTRY_VOL_WINDOWS','BTC_ENTRY_VOLATILITY_CEILINGS'],'before_any_current_reserve_or_calculation':True,'new_native_configurations':[{k:x[k]for k in ['W','C','fingerprint','spec']}for x in grid if not x['readonly']]};(R/'parameter_identity_verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'passed':True,'new':6,'read_only':3}))
