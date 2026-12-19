import json,sys,subprocess
from pathlib import Path
ROOT=Path.cwd();R=ROOT/'research/experiments/20261219T213502Z';P=ROOT/'research/experiments/20261219T193625Z';sys.path.insert(0,'research/automation');import registry as reg
rd=lambda p:json.loads(Path(p).read_text());put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
prior_plan=rd(P/'plan.json');prior_report=rd(P/'report.json'); prior_registry=reg.read_records(ROOT/'research/automation/registry.jsonl')
def finish_noeval(cell,prior):
 note=R/'duplicate_center_abandonment.json';put(note,{'round':R.name,'fingerprint':cell['fingerprint'],'status':'abandoned','reason':'Pre-evaluation deduplication correction. This config changes only BTC/standalone description from an already evaluated exact BTC sleeve with identical V/J/Q, costs, capital, lookback/thresholds, time history, and execution. Reusing existing BTC component results as read-only controls. No simulation was run. Recoverable; no result available.','reused_fingerprint':prior['fingerprint'],'reused_report':prior['report'],'reused_report_sha256':prior['report_sha256']})
 x=subprocess.run([sys.executable,'research/automation/registry.py','finish',cell['spec'],'abandoned',str(note.relative_to(ROOT))],cwd=ROOT,text=True,capture_output=True)
 assert x.returncode==0,(x.returncode,x.stdout,x.stderr)
 return {'fingerprint':cell['fingerprint'],'status':'abandoned','returncode':x.returncode,'stdout':x.stdout.strip()}
def find_report_cfg(fp):
 def walk(x):
  if isinstance(x,dict):
   if x.get('fingerprint')==fp and isinstance(x.get('scenes'),dict):return x
   for z in x.values():
    t=walk(z)
    if t:return t
  elif isinstance(x,list):
   for z in x:
    t=walk(z)
    if t:return t
 z=walk(prior_report);assert z
 return z
batch=rd(R/'batch.json');plan=rd(R/'plan.json');specdoc=rd(R/'spec.json');completed=[]
for cell in list(batch):
 if cell['V'] in (3,4) and cell['J']==5 and cell['Q']==.0025:
  old=next(x for x in prior_plan['native_grid'] if x.get('W')==cell['V'] and x.get('E')==.0075)
  assert old['readonly'] and old['status'] in ('passed','rejected')
  oldrec=prior_registry[old['fingerprint']]; assert oldrec['result_available']
  reportcfg=find_report_cfg(old['fingerprint'])
  cell.update(readonly=True,status=old['status'],reused_fingerprint=old['fingerprint'],reused_report=oldrec['report'],reused_report_sha256=oldrec['report_sha256'],metrics=reportcfg['scenes'])
  completed.append(finish_noeval(cell,old))
  batch.remove(cell)
put(R/'duplicate_center_finish_receipts.json',completed);put(R/'batch.json',batch)
for c in plan['native_grid']:
 match=next((x for x in completed if x['fingerprint']==c['fingerprint']),None)
 if match:
  cc=next(x for x in prior_plan['native_grid'] if x.get('W')==c['V'] and x.get('E')==.0075)
  oldrec=prior_registry[cc['fingerprint']];cfg=find_report_cfg(cc['fingerprint'])
  c.update(readonly=True,status=cc['status'],reused_fingerprint=cc['fingerprint'],report=oldrec['report'],report_sha256=oldrec['report_sha256'],metrics=cfg['scenes'])
 else:
  # Actual reservations remain reserved and must have exactly one active record.
  assert reg.read_records(ROOT/'research/automation/registry.jsonl')[c['fingerprint']]['status']=='reserved'
put(R/'plan.json',plan)
for c in specdoc['grid']:
 pc=next(x for x in plan['native_grid'] if x['fingerprint']==c['fingerprint'])
 c.update(readonly=pc['readonly'],status=pc['status'])
put(R/'spec.json',specdoc)
print(json.dumps({'abandoned_deduplicated':len(completed),'remaining_new':len(batch),'centers_readonly':sum(x['readonly'] for x in plan['native_grid'])}))
