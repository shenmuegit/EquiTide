import copy,itertools,json,hashlib,sys,shutil,subprocess
from pathlib import Path
ROOT=Path.cwd(); R=ROOT/'research/experiments/20261219T213502Z'; P=ROOT/'research/experiments/20261219T193625Z'; sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
rd=lambda p:json.loads(Path(p).read_text()); put=lambda p,x:Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n'); sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest(); rel=lambda p:str(Path(p).relative_to(ROOT))
records=reg.read_records(ROOT/'research/automation/registry.jsonl');events=reg.read_events(ROOT/'research/automation/registry.jsonl'); wp=rd(R/'round_work_plan.json'); prior=rd(P/'plan.json'); oldreport=rd(P/'report.json'); basefp='e63f816f4077fe202c07e02b038d179470e156ddaa319c2a4489a4f3d1fdae07'; base=copy.deepcopy(records[basefp]['spec']); baseparams=copy.deepcopy(base['parameters']); baseparams.pop('persistence',None);baseparams.pop('prior_370day_source_fingerprint',None)
# BTC-only semantics, preserving fingerprinted execution rules and data/cost accounting.
def exact(fp):return records[fp]
def report_config(fp):
 row=records[fp]; rr=rd(ROOT/row['report']);
 def walk(x):
  if isinstance(x,dict):
   if x.get('fingerprint')==fp and isinstance(x.get('scenes'),dict):return x
   for v in x.values():
    z=walk(v)
    if z:return z
  elif isinstance(x,list):
   for v in x:
    z=walk(v)
    if z:return z
 return walk(rr)
def reuse(fp,v,j,q):
 row=records[fp]; assert row.get('result_available') and row['status'] in ['passed','rejected']; c=report_config(fp); assert c
 return {'name':c.get('name',row['spec']['name']),'fingerprint':fp,'status':row['status'],'readonly':True,'V':v,'J':j,'Q':q,'spec':c.get('spec',row['spec']),'metrics':c.get('scenes') or c.get('metrics'),'report':row['report'],'report_sha256':row['report_sha256']}
(R/'specs').mkdir(exist_ok=True); (R/'results').mkdir(exist_ok=True); grid=[];batch=[]; read_only={};specs=[]
for v,j,q in itertools.product([3,4],[3,5,7],[.00125,.0025,.00375]):
 name=f"BTC_native_V{v}_J{j}_Q{str(q).replace('.','')}_ROC29_H003_E0075_Cap00275_N875_C3750_391d"
 sp=copy.deepcopy(base); p=copy.deepcopy(baseparams);p.update(entry_volatility_window_days=v,entry_directional_confirmation_lookback_days=j,entry_directional_confirmation_hurdle=q);sp['name']=name;sp['parameters']=p;sp['validation_plan']=rel(R/'plan.json');sp['logic']['signal']=f"BTC-only ROC29/H.03, holding exit buffer .0075, completed sample log-volatility gate V{v} ceiling .0275 and completed direction-aligned recent ROC confirmation J{j}/Q{q}; both filters apply only to new or reversed positions. Other policy parameters, next-minute execution and accounting are frozen."
 sp['logic']['allocation']='Standalone BTC perpetual sleeve only; initial capital 3750 USDT, fixed target entry notional 875 USDT (23.3333% initial capital), raw sleeve weight 1. No ETH sleeve, scaling, transfer, rebalance, cross-margin or netting.'
 fp=reg.fingerprint(sp)
 matches=[(k,z) for k,z in records.items() if k==fp or (isinstance(z.get('spec'),dict) and reg.fingerprint(z['spec'])==fp)]
 completed=[x for x in matches if x[1].get('result_available')];reserved=[x for x in matches if x[1]['status']=='reserved' and not x[1].get('result_available')]
 assert len(completed)<=1, (name,'duplicate completed')
 if completed: cell=reuse(completed[0][0],v,j,q);read_only[fp]=cell
 elif reserved: cell={'name':name,'fingerprint':fp,'status':'reserved_conflict','readonly':True,'V':v,'J':j,'Q':q,'spec':reserved[0][1]['spec']};read_only[fp]=cell
 else:
  path=R/'specs'/f'BTC_V{v}_J{j}_Q{str(q).replace(".","")}_391d.json';put(path,sp);cell={'name':name,'fingerprint':fp,'status':'candidate','readonly':False,'V':v,'J':j,'Q':q,'spec':rel(path)};batch.append(cell);specs.append(sp)
 grid.append(cell)
put(R/'spec.json',{'round':R.name,'predeclared_plan':rel(R/'round_work_plan.json'),'hypothesis':wp['economic_hypothesis'],'axes':wp['axes'],'fixed_parameters':baseparams,'capital_semantics':wp['capital_semantics'],'time_boundaries':wp['time_boundaries'],'failure_gates':wp['failure_gates'],'costs':wp['costs'],'grid':[{'name':x['name'],'fingerprint':x['fingerprint'],'V':x['V'],'J':x['J'],'Q':x['Q'],'readonly':x['readonly'],'status':x['status'],'spec':x['spec']} for x in grid]})
put(R/'plan.json',{'round':R.name,'frozen_at_utc':wp['predeclared_utc'],'hypothesis':wp['economic_hypothesis'],'axes':wp['axes'],'time_boundaries':wp['time_boundaries'],'expected_counts':{'grid_points':len(grid),'new_native':len(batch),'read_only':len(read_only)},'native_grid':grid,'data':oldreport['input_data'],'limits':wp['failure_gates'],'execution_scope':{'asset':'BTC','no_ETH_retest_or_parent_recalculation':True,'history_reused_not_untouched':True,'new_native_models':len(batch),'capital_usdt':3750,'target_notional_usdt':875,'raw_weight':1,'cost_scenes':[1,2,3]}})
put(R/'batch.json',batch);put(R/'registry_snapshot.json',{'events':len(events),'unique_fingerprints':len(records),'ledger_sha256':sha(ROOT/'research/automation/registry.jsonl'),'reserved_utc':None,'entries':len(records),'all_18_exact_fingerprints_checked':True,'new_config_count':len(batch),'readonly_or_active_count':len(read_only)})
receipts=[]
for cell in batch:
 z=subprocess.run([sys.executable,'research/automation/registry.py','reserve',cell['spec']],cwd=ROOT,text=True,capture_output=True)
 receipt={'name':cell['name'],'fingerprint':cell['fingerprint'],'exit_code':z.returncode,'stdout':z.stdout.strip(),'stderr':z.stderr.strip()};receipts.append(receipt)
 if z.returncode==0: assert z.stdout.strip()==cell['fingerprint'];cell['status']='reserved'
 elif z.returncode==3: cell['status']='duplicate_at_reserve'
 else: raise RuntimeError(receipt)
put(R/'reserve_receipts.json',receipts);put(R/'batch.json',batch); print(json.dumps({'grid':len(grid),'new':sum(x['status']=='reserved' for x in batch),'reserved_conflicts':sum(x['status']!='reserved' for x in batch),'controls':sum(x['readonly'] for x in grid),'registry_events':len(events),'fingerprints':len(records)}))
