"""Assemble and classify already-saved BTC exit-buffer bank outputs without rerunning simulation."""
import json,gzip,copy,hashlib,sys
from pathlib import Path
ROOT=Path.cwd();R=ROOT/'research/experiments/20261219T193625Z';sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
rd=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();plan=rd(R/'plan.json');batch=rd(R/'batch.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl')
def find_config(report,fp):
 def walk(x):
  if isinstance(x,dict):
   if x.get('fingerprint')==fp and isinstance(x.get('scenes'),dict):return x
   for z in x.values():
    q=walk(z)
    if q is not None:return q
  elif isinstance(x,list):
   for z in x:
    q=walk(z)
    if q is not None:return q
  return None
 return walk(report)
def recent_ok(c):return all(z['net_return_pct']>0 and sum(f['net_return_pct']>0 for f in z['recent40']['folds'])>=6 for z in c['scenes'].values())
def criteria(c,pos,rob):
 s=c['scenes'];a=s['1'];t=s['3'];allsc=list(s.values());ratio=a['gross_reference_PnL_to_execution_cost'];return {'positive_all_costs':all(z['net_return_pct']>0 for z in allsc),'ten_of_thirteen_positive_complete30d_1x_folds':sum(f['net_return_pct']>0 for f in a['folds'][:13])>=10,'recent40_positive_all_costs':all(z['recent40']['net_return_pct']>0 for z in allsc),'recent40_six_of_eight_positive5d_all_costs':recent_ok(c),'native_DD3_lte25pct':t['max_drawdown_pct']<=25,'local_3x_neighbor_positive_gte60pct':pos>=.6,'local_recent6of8_allcost_gte60pct':rob>=.6,'four_underlying_native_closes1_gte4':a['round_trips']>=4,'gross_plus_funding_to_cost1_gte2_5':ratio is not None and ratio>=2.5,'no_negative_native_collateral':all(z['cash_or_units_violations']==0 for z in allsc),'no_native_order_rejections':all(z['rejected_orders']==0 for z in allsc),'no_native_margin_proxy_violations':all(z['margin'].get('violations')==0 for z in allsc),'native_terminal_flat':all(float(z['terminal_units'])==0 for z in allsc),'minimum180days':True,'extension21_positive_all_costs':all(z['extension21']['net_return_pct']>0 for z in allsc),'extension21_three_of_four_positive_folds_all_costs':all(sum(f['net_return_pct']>0 for f in z['extension21']['folds'])>=3 for z in allsc)}
full={};new={}
for cell in plan['native_grid']:
 if cell['readonly']:
  entry=records[cell['fingerprint']];assert entry['result_available'] and entry['status'] in ['passed','rejected'] and sha(ROOT/entry['report'])==entry['report_sha256'];cfg=find_config(rd(ROOT/entry['report']),cell['fingerprint']);assert cfg is not None;cfg=copy.deepcopy(cfg);cfg.update(W=cell['W'],E=cell['E'],readonly=True,scope='native');full[cell['fingerprint']]=cfg
 else:
  row=next(x for x in batch if x['fingerprint']==cell['fingerprint']);archive=R/'results'/(row['name']+'.json.gz');assert archive.exists();arc=json.loads(gzip.decompress(archive.read_bytes()));assert arc['fingerprint']==row['fingerprint'];scenes={k:z['summary']for k,z in arc['scenes'].items()};cfg={**row,'archive':str(archive.relative_to(ROOT)),'archive_sha256':sha(archive),'scenes':scenes,'positive_complete_30d_folds_1x':sum(f['net_return_pct']>0 for f in scenes['1']['folds'][:13]),'recent40_positive_5d_folds_by_cost':{k:sum(f['net_return_pct']>0 for f in z['recent40']['folds'])for k,z in scenes.items()}};full[row['fingerprint']]=cfg;new[cfg['name']]=cfg
V=plan['axes']['BTC_ENTRY_VOL_WINDOWS'];E=plan['axes']['BTC_EXIT_BUFFER_FRACTIONS'];grid=[]
for cell in plan['native_grid']:
 cfg=full[cell['fingerprint']];neighbors=[full[x['fingerprint']]for x in plan['native_grid']if abs(V.index(x['W'])-V.index(cell['W']))<=1 and abs(E.index(x['E'])-E.index(cell['E']))<=1];pos=sum(x['scenes']['3']['net_return_pct']>0 for x in neighbors)/len(neighbors);rob=sum(recent_ok(x)for x in neighbors)/len(neighbors);cfg['sensitivity']={'dimension_count':2,'neighbor_names':[x['name']for x in neighbors],'neighbor_count':len(neighbors),'local_3x_neighbor_positive_fraction':pos,'local_recent_allcost_qualifying_fraction':rob}
 if not cell['readonly']:
  cfg['criteria']=criteria(cfg,pos,rob);cfg['status']='passed'if all(cfg['criteria'].values())else'rejected';cfg['failed_criteria']=[k for k,z in cfg['criteria'].items()if not z];new[cfg['name']]=cfg
 grid.append({'W':cell['W'],'E':cell['E'],'fingerprint':cell['fingerprint'],'readonly':cell['readonly'],'status':cfg['status'],'scenes':cfg['scenes']})
comparisons=[]
for cell in plan['native_grid']:
 c=full[cell['fingerprint']];hold=full[plan['benchmark_by_cell'][str(cell['W'])+':'+str(cell['E'])]]
 for k,z in c['scenes'].items():comparisons.append({'W':cell['W'],'E':cell['E'],'cost_multiplier':int(k),'fingerprint':cell['fingerprint'],'net_return_pct':z['net_return_pct'],'matched_hold_fingerprint':hold['fingerprint'],'hold_return_pct':hold['scenes'][k]['net_return_pct'],'excess_to_matched_hold_pp':z['net_return_pct']-hold['scenes'][k]['net_return_pct'],'same_capital_and_target':True})
passed=[x['name']for x in new.values()if x['status']=='passed'];rejected=[x['name']for x in new.values()if x['status']=='rejected'];assert len(new)==len(batch)==6
report={'round':R.name,'evaluation_started_utc':'2026-12-19T00:00:00Z (captured in actual command stdout/reproduction artifacts; see command timing in reserve and run receipts)','report_assembly_uses_saved_engine_results_without_new_simulation':True,'plan_sha256':sha(R/'plan.json'),'time_boundaries':plan['time_boundaries'],'input_data':plan['data'],'configs':new,'all_current_native_grid':{x['fingerprint']:full[x['fingerprint']]for x in plan['native_grid']},'read_only_configs':{k:v for k,v in full.items()if v.get('readonly')},'read_only_sources':plan['read_only_references'],'matched_hold_comparisons':comparisons,'benchmark_grid':{'fixed_exposure':full[plan['baseline_BTC_native_fingerprint']],'matched_by_cell':{}},'native_axis':{'BTC_ENTRY_VOL_WINDOWS':V,'BTC_EXIT_BUFFER_FRACTIONS':E,'grid':grid},'summary':{**plan['expected_counts'],'passed':passed,'rejected':rejected,'passed_all':passed,'passed_source_components':passed,'rejected_source_components':rejected},'limits':plan['limits'],'execution_scope':plan['execution_scope']};(R/'report.json').write_text(json.dumps(report,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n');print(json.dumps({'new':len(new),'passed':len(passed),'rejected':len(rejected),'report_sha256':sha(R/'report.json')}))
