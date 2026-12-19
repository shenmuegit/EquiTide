"""Verify frozen exchange data hashes/shape before reserve, without strategy or account calculations."""
import json,hashlib
from pathlib import Path
ROOT=Path.cwd();R=Path('research/experiments/20261219T193625Z');p=json.load(open(R/'plan.json'));sha=lambda q:hashlib.sha256(Path(q).read_bytes()).hexdigest();files=[]
for a,rows in p['data']['assets'].items():
 for x in rows:
  q=ROOT/x['path'];assert q.is_file() and q.stat().st_size==x['bytes'] and sha(q)==x['sha256'];files.append({'asset':a,'path':x['path'],'rows':x['rows'],'bytes':x['bytes'],'sha256':x['sha256']})
manifest=ROOT/p['data']['provenance_manifest'];assert sha(manifest)==p['data']['provenance_manifest_sha256'];out={'passed':True,'recorded_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(),'before_any_current_reserve_or_calculation':True,'actual_market_files':files,'provenance_manifest_sha256':sha(manifest),'no_financial_or_account_calculations':0};(R/'input_preflight.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'passed':True,'actual_files':len(files),'calculations':0}))
