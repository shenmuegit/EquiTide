"""Inventory and freeze the BTC V x entry-volatility-ceiling grid before any model calculation."""
import copy,itertools,json,hashlib,sys
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path.cwd();R=ROOT/'research/experiments/20261219T174631Z';P=ROOT/'research/experiments/20261218T131400Z';sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
rd=lambda p:json.loads(Path(p).read_text());put=lambda p,x:Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();rel=lambda p:str(Path(p).relative_to(ROOT))
records=reg.read_records(ROOT/'research/automation/registry.jsonl');events=reg.read_events(ROOT/'research/automation/registry.jsonl');oldplan=rd(P/'plan.json');oldreport=rd(P/'report.json');wp=rd(R/'round_work_plan.json')
def search_config(report,fp):
 def walk(x):
  if isinstance(x,dict):
   if x.get('fingerprint')==fp and isinstance(x.get('scenes'),dict):return x
   for v in x.values():
    y=walk(v)
    if y is not None:return y
  elif isinstance(x,list):
   for v in x:
    y=walk(v)
    if y is not None:return y
  return None
 return walk(report)
# Use a prior exact V3 BTC spec so center identities retain the same source-defined trading rule.
basefp='e63f816f4077fe202c07e02b038d179470e156ddaa319c2a4489a4f3d1fdae07';assert basefp in records and records[basefp]['result_available'];btc_base=copy.deepcopy(records[basefp]['spec']);btc_params=copy.deepcopy(btc_base['parameters']);
for k in ['persistence','prior_370day_source_fingerprint']:btc_params.pop(k,None)
read_only={};grid=[];batch=[];(R/'specs').mkdir(exist_ok=True)
def reuse(fp,v,c):
 entry=records[fp];assert entry['result_available'] and entry['status'] in ['passed','rejected'] and sha(ROOT/entry['report'])==entry['report_sha256'];report=rd(ROOT/entry['report']);conf=search_config(report,fp);assert conf is not None,(fp,entry['report']);
 specp=conf['spec'];z=rd(ROOT/specp);assert reg.fingerprint(z)==fp
 row={'scope':'native','role':'component','asset':'BTC','capital_usdt':3750,'N':875,'W':int(v),'C':float(c),'readonly':True,'name':conf['name'],'fingerprint':fp,'spec':specp,'report':entry['report'],'report_sha256':entry['report_sha256'],'spec_sha256':sha(ROOT/specp),'archive':conf['archive'],'archive_sha256':conf['archive_sha256'],'status':entry['status']};read_only[fp]=row;return row
for v,c in itertools.product(wp['axes']['BTC_ENTRY_VOL_WINDOWS'],wp['axes']['BTC_ENTRY_VOLATILITY_CEILINGS']):
 if int(v)==10 and float(c)==.0275:fp=oldplan['baseline_BTC_native_fingerprint'];row=reuse(fp,v,c);grid.append(row);continue
 q=copy.deepcopy(btc_params);q.update(entry_volatility_window_days=int(v),entry_volatility_ceiling=float(c))
 spec=copy.deepcopy(btc_base);name=f"native_BTC_EntryVW{v}_VolCap{str(c).replace('.','')}_ROC29H003_E00075_Confirm5Q00025_N875_C3750_391d";spec.update(name=name,parameters=q,validation_plan=rel(R/'plan.json'))
 # Exact V3/V4 center rows have a preexisting report under their original exact fingerprint.
 fp=reg.fingerprint(spec);matches=[]
 for key,x in records.items():
  if key==fp or (isinstance(x.get('spec'),dict) and reg.fingerprint(x['spec'])==fp):matches.append((key,x))
 done=[(key,x)for key,x in matches if x.get('result_available') is True];pending=[key for key,x in matches if x['status']=='reserved' and not x.get('result_available')];assert len(done)<=1 and not pending,(v,c,pending)
 if done:row=reuse(done[0][0],v,c);grid.append(row);continue
 file=R/'specs'/f'BTC_V{v}_CAP{str(c).replace(".","")}_391d.json';put(file,spec);row={'scope':'native','role':'candidate','asset':'BTC','capital_usdt':3750,'N':875,'W':int(v),'C':float(c),'readonly':False,'name':name,'fingerprint':fp,'spec':rel(file)};batch.append(row);grid.append(row)
# Keep the actual ETH S16 bank and frozen parent as read-only context for benchmark display only.
ethfp=oldplan['baseline_native_fingerprint'];ethrow=oldplan['read_only_references'][ethfp];read_only[ethfp]=copy.deepcopy(ethrow)
parentfp=oldplan['benchmark_parent_fingerprint'];parentrow=oldplan['read_only_references'][parentfp];read_only[parentfp]=copy.deepcopy(parentrow)
# Build full source-faithful plan from the latest validated complete market manifest.
plan=copy.deepcopy(oldplan);newnative=len(batch);rn=sum(x['scope']=='native' for x in read_only.values());rp=len(read_only)-rn
counts={'new_configs':newnative,'new_native':newnative,'new_parents':0,'new_candidate_configs':newnative,'new_benchmark_configs':0,'new_source_components':newnative,'new_strategy_native':newnative,'new_benchmark_native':0,'new_strategy_parents':0,'new_benchmark_parents':0,'new_cost_scenes':3*newnative,'read_only_unique_results':len(read_only),'read_only_native_models':rn,'read_only_parent_models':rp,'read_only_cost_scenes':3*len(read_only),'grid_points':0,'native_grid_points':len(grid),'read_only_existing_grid_points':sum(x['readonly'] for x in grid)}
plan.update(round=R.name,frozen_at_utc=datetime.now(timezone.utc).isoformat(),hypothesis=wp['hypothesis'],axes={k:wp['axes'][k] for k in ['BTC_ENTRY_VOL_WINDOWS','BTC_ENTRY_VOLATILITY_CEILINGS']},axis_semantics={'BTC_ENTRY_VOL_WINDOWS':'completed sample log-volatility V days','BTC_ENTRY_VOLATILITY_CEILINGS':'strict upper limit on completed sample log-volatility for new/reversed entries only'},grid=[],native_grid=grid,native_axes={'BTC':{'axes':[{'axis':'BTC_ENTRY_VOL_WINDOWS','key':'W'},{'axis':'BTC_ENTRY_VOLATILITY_CEILINGS','key':'C'}]}},read_only_references=read_only,expected_counts=counts,benchmark_parent_fingerprint=parentfp,base_parent_fingerprint=oldplan['base_parent_fingerprint'],original_stronger_parent_fingerprint=parentfp,baseline_BTC_native_fingerprint=oldplan['baseline_BTC_native_fingerprint'],baseline_native_fingerprint=ethfp,benchmark_by_cell={},execution_scope={'new_native_models':newnative,'new_parent_models':0,'actual_native_quantity_impact_funding_margin_recomputed':True,'reused_completed_ETH_S16_only_for_readonly_joint_comparison':True,'no_NAV_or_quantity_scaling':True,'continuous391days':True,'no_independent_future_qualification':True},data=oldreport['input_data'],time_boundaries=oldreport['time_boundaries'])
put(R/'plan.json',plan);put(R/'spec.json',{'round':R.name,'hypothesis':wp['hypothesis'],'BTC_parameter_axes':plan['axes'],'fixed_BTC_parameters':btc_params,'capital_usdt':3750,'fixed_entry_notional_usdt':875,'raw_native_weight':1,'time_boundaries':plan['time_boundaries'],'costs':wp['costs'],'failure_gates':wp['failure_gates'],'grid':[{'V':x['W'],'C':x['C'],'fingerprint':x['fingerprint'],'readonly':x['readonly']}for x in grid],'new_spec_paths':[x['spec'] for x in batch]});put(R/'batch.json',batch);put(R/'batch_review.json',{'passed':True,**counts,'before_any_current_reservation':True,'all_variants_have_independent_spec':True,'exact_completed_cell_results_reused':True,'new_native_retests_only':True});put(R/'configuration_inventory.json',{'all_registry_IDs_read':len(records),'registry_events_read':len(events),'axes':plan['axes'],'grid_points':grid,'new_native_count':newnative,'read_only_native_count':rn,'no_strategy_or_account_calculations':True})
print(json.dumps({'grid_points':len(grid),'new_native':newnative,'read_only_cells':sum(z['readonly'] for z in grid),'read_only_refs':len(read_only),'new_specs':[z['name'] for z in batch]}))
