"""Freeze and exact-deduplicate BTC exit-buffer E x log-vol memory V grid before reserve."""
import copy,itertools,json,hashlib,sys
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path.cwd();R=ROOT/'research/experiments/20261219T193625Z';P=ROOT/'research/experiments/20261218T131400Z';sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
rd=lambda p:json.loads(Path(p).read_text());put=lambda p,x:Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();rel=lambda p:str(Path(p).relative_to(ROOT))
records=reg.read_records(ROOT/'research/automation/registry.jsonl');events=reg.read_events(ROOT/'research/automation/registry.jsonl');oldplan=rd(P/'plan.json');oldreport=rd(P/'report.json');wp=rd(R/'round_work_plan.json');
def find_config(report,fp):
 def walk(x):
  if isinstance(x,dict):
   if x.get('fingerprint')==fp and isinstance(x.get('scenes'),dict):return x
   for z in x.values():
    y=walk(z)
    if y is not None:return y
  elif isinstance(x,list):
   for z in x:
    y=walk(z)
    if y is not None:return y
  return None
 return walk(report)
def reuse(fp,v,e):
 row=records[fp];assert row['result_available'] and row['status'] in ['passed','rejected'] and sha(ROOT/row['report'])==row['report_sha256'];report=rd(ROOT/row['report']);c=find_config(report,fp);assert c is not None
 sp=c['spec'];assert reg.fingerprint(rd(ROOT/sp))==fp;out={'scope':'native','role':'component','asset':'BTC','capital_usdt':3750,'N':875,'W':int(v),'E':float(e),'readonly':True,'name':c['name'],'fingerprint':fp,'spec':sp,'report':row['report'],'report_sha256':row['report_sha256'],'spec_sha256':sha(ROOT/sp),'archive':c['archive'],'archive_sha256':c['archive_sha256'],'status':row['status']};return out
basefp='e63f816f4077fe202c07e02b038d179470e156ddaa319c2a4489a4f3d1fdae07';assert basefp in records and records[basefp]['result_available'];base=copy.deepcopy(records[basefp]['spec']);q0=copy.deepcopy(base['parameters']);q0.pop('persistence',None);q0.pop('prior_370day_source_fingerprint',None)
V=wp['axes']['BTC_ENTRY_VOL_WINDOWS'];Es=wp['axes']['BTC_EXIT_BUFFER_FRACTIONS'];grid=[];batch=[];read_only={};(R/'specs').mkdir(exist_ok=True)
for v,e in itertools.product(V,Es):
 if float(e)==.0075:
  if int(v)==10:fp=oldplan['baseline_BTC_native_fingerprint'];z=reuse(fp,v,e);read_only[fp]=z;grid.append(z);continue
 q=copy.deepcopy(q0);q.update(entry_volatility_window_days=int(v),exit_buffer_fraction=float(e));sp=copy.deepcopy(base);name=f"native_BTC_EntryVW{v}_ExitBuf{str(e).replace('.','')}_ROC29H003_Cap00275_Confirm5Q00025_N875_C3750_391d";sp.update(name=name,parameters=q,validation_plan=rel(R/'plan.json'));fp=reg.fingerprint(sp);matches=[]
 for key,row in records.items():
  if key==fp or (isinstance(row.get('spec'),dict) and reg.fingerprint(row['spec'])==fp):matches.append((key,row))
 done=[(key,row)for key,row in matches if row.get('result_available') is True];reserved=[key for key,row in matches if row['status']=='reserved'and not row.get('result_available')];assert len(done)<=1 and not reserved,(v,e,reserved)
 if done:out=reuse(done[0][0],v,e);read_only[out['fingerprint']]=out;grid.append(out);continue
 path=R/'specs'/f'BTC_V{v}_E{str(e).replace(".","")}_391d.json';put(path,sp);out={'scope':'native','role':'candidate','asset':'BTC','capital_usdt':3750,'N':875,'W':int(v),'E':float(e),'readonly':False,'name':name,'fingerprint':fp,'spec':rel(path)};batch.append(out);grid.append(out)
# Add the baseline native center, actual ETH S16 bank and old combined S16 parent as read-only references.
ethfp=oldplan['baseline_native_fingerprint'];read_only[ethfp]=copy.deepcopy(oldplan['read_only_references'][ethfp]);parentfp=oldplan['benchmark_parent_fingerprint'];read_only[parentfp]=copy.deepcopy(oldplan['read_only_references'][parentfp])
plan=copy.deepcopy(oldplan);rn=sum(z['scope']=='native'for z in read_only.values());rp=len(read_only)-rn;counts={'new_configs':len(batch),'new_native':len(batch),'new_parents':0,'new_candidate_configs':len(batch),'new_benchmark_configs':0,'new_source_components':len(batch),'new_strategy_native':len(batch),'new_benchmark_native':0,'new_strategy_parents':0,'new_benchmark_parents':0,'new_cost_scenes':3*len(batch),'read_only_unique_results':len(read_only),'read_only_native_models':rn,'read_only_parent_models':rp,'read_only_cost_scenes':3*len(read_only),'grid_points':0,'native_grid_points':len(grid),'read_only_existing_grid_points':sum(z['readonly']for z in grid)}
plan.update(round=R.name,frozen_at_utc=datetime.now(timezone.utc).isoformat(),hypothesis=wp.get('hypothesis',wp['economic_hypothesis']),axes={'BTC_ENTRY_VOL_WINDOWS':V,'BTC_EXIT_BUFFER_FRACTIONS':Es},axis_semantics={'BTC_ENTRY_VOL_WINDOWS':'completed sample log-volatility entry window V days','BTC_EXIT_BUFFER_FRACTIONS':'fixed ROC exit buffer E, exits only original held-position rule'},native_grid=grid,native_axes={'BTC':{'axes':[{'axis':'BTC_ENTRY_VOL_WINDOWS','key':'W'},{'axis':'BTC_EXIT_BUFFER_FRACTIONS','key':'E'}]}},grid=[],read_only_references=read_only,expected_counts=counts,benchmark_by_cell={f'{int(v)}:{float(e)}':next(z['fingerprint']for z in grid if int(z['W'])==int(v)and float(z['E'])==.0075)for v in V for e in Es},data=oldreport['input_data'],time_boundaries=oldreport['time_boundaries'],read_only_comparisons='All exact E=.0075 centers and existing bank variants are read-only; any exact match is never rerun.',execution_scope={'new_native_models':len(batch),'new_parent_models':0,'native_capital_usdt':3750,'native_target_usdt':875,'raw_native_weight':1,'no_ETH_retest_or_parent_recalculation':True,'continuous391days':True,'no_independent_future_qualification':True})
put(R/'plan.json',plan);put(R/'spec.json',{'round':R.name,'hypothesis':wp.get('hypothesis',wp['economic_hypothesis']),'axes':plan['axes'],'fixed_BTC_parameters':q0,'capital_usdt':3750,'fixed_entry_notional_usdt':875,'raw_native_weight':1,'time_boundaries':plan['time_boundaries'],'failure_gates':wp['failure_gates'],'costs':wp['costs'],'grid':[{'W':x['W'],'E':x['E'],'fingerprint':x['fingerprint'],'readonly':x['readonly'],'status':x.get('status')}for x in grid],'new_spec_paths':[x['spec']for x in batch]});put(R/'batch.json',batch);put(R/'batch_review.json',{'passed':True,**counts,'all_variants_have_independent_spec':True,'predeclared_before_results':True,'input_parameters':wp['axes'],'no_native_duplicate_rerun':True});put(R/'registry_archive_plan.json',{'planned_before_any_reservation':True,'events_before_reservation':len(events),'unique_ids_before_reservation':len(records),'new_config_ids':len(batch),'read_only_config_count':len(read_only),'all_exact_completed_trials_read_only':True});print(json.dumps({'grid':len(grid),'new_native':len(batch),'readonly':sum(z['readonly']for z in grid),'new_names':[z['name']for z in batch]}))
