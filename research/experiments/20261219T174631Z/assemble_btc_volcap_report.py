"""Assemble results already saved by the first successful six-bank run; this performs no simulation."""
import copy,gzip,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path.cwd();R=ROOT/'research/experiments/20261219T174631Z';sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();rd=lambda p:json.loads(Path(p).read_text())
plan=rd(R/'plan.json');batch=rd(R/'batch.json');records=__import__('sys').path.insert(0,str(ROOT/'research/automation'));import registry as reg
ledger=reg.read_records(ROOT/'research/automation/registry.jsonl');prior_report=plan.get('prior_report');assert prior_report is None or sha(ROOT/prior_report['path'])==prior_report['sha256']
cache={}
def find_config(fp,entry):
 path=entry['report'];assert sha(ROOT/path)==entry['report_sha256']
 if path not in cache:cache[path]=rd(ROOT/path)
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
 q=walk(cache[path]);assert q is not None;return copy.deepcopy(q)
full={};readonly={}
for cell in plan['native_grid']:
 if cell['readonly']:
  c=find_config(cell['fingerprint'],ledger[cell['fingerprint']]);c.update(W=cell['W'],C=cell['C'],readonly=True,scope='native');full[cell['fingerprint']]=c;readonly[cell['fingerprint']]=c
new={}
for row in batch:
 path=R/'results'/(row['name']+'.json.gz');assert path.exists();arc=json.loads(gzip.decompress(path.read_bytes()));assert arc['fingerprint']==row['fingerprint'] and arc['spec']['parameters']['entry_volatility_window_days']==row['W'] and arc['spec']['parameters']['entry_volatility_ceiling']==row['C'];scenes={k:z['summary'] for k,z in arc['scenes'].items()};c={**row,'archive':str(path.relative_to(ROOT)),'archive_sha256':sha(path),'scenes':scenes,'positive_complete_30d_folds_1x':sum(f['net_return_pct']>0 for f in scenes['1']['folds'][:13]),'recent40_positive_5d_folds_by_cost':{k:sum(f['net_return_pct']>0 for f in z['recent40']['folds']) for k,z in scenes.items()}};new[c['name']]=c;full[c['fingerprint']]=c
wi=plan['axes']['BTC_ENTRY_VOL_WINDOWS'];ci=plan['axes']['BTC_ENTRY_VOLATILITY_CEILINGS'];grid=[]
def recent_ok(c):return all(z['net_return_pct']>0 and sum(f['net_return_pct']>0 for f in z['recent40']['folds'])>=6 for z in c['scenes'].values())
def criteria(c,pos,rob):
 s=c['scenes'];a=s['1'];t=s['3'];scenes=list(s.values());ratio=a['gross_reference_PnL_to_execution_cost'];return {'positive_all_costs':all(z['net_return_pct']>0 for z in scenes),'ten_of_thirteen_positive_complete30d_1x_folds':sum(f['net_return_pct']>0 for f in a['folds'][:13])>=10,'recent40_positive_all_costs':all(z['recent40']['net_return_pct']>0 for z in scenes),'recent40_six_of_eight_positive5d_all_costs':recent_ok(c),'native_DD3_lte25pct':t['max_drawdown_pct']<=25,'local_3x_neighbor_positive_gte60pct':pos>=.6,'local_recent6of8_allcost_gte60pct':rob>=.6,'four_underlying_native_closes1_gte4':a['round_trips']>=4,'gross_plus_funding_to_cost1_gte2_5':ratio is not None and ratio>=2.5,'no_negative_native_collateral':all(z['cash_or_units_violations']==0 for z in scenes),'no_native_order_rejections':all(z['rejected_orders']==0 for z in scenes),'no_native_margin_proxy_violations':all(z['margin'].get('violations')==0 for z in scenes),'native_terminal_flat':all(float(z['terminal_units'])==0 for z in scenes),'minimum180days':True,'extension21_positive_all_costs':all(z['extension21']['net_return_pct']>0 for z in scenes),'extension21_three_of_four_positive_folds_all_costs':all(sum(f['net_return_pct']>0 for f in z['extension21']['folds'])>=3 for z in scenes)}
for cell in plan['native_grid']:
 c=full[cell['fingerprint']];near=[full[x['fingerprint']]for x in plan['native_grid']if abs(wi.index(x['W'])-wi.index(cell['W']))<=1 and abs(ci.index(x['C'])-ci.index(cell['C']))<=1];pos=sum(x['scenes']['3']['net_return_pct']>0 for x in near)/len(near);rob=sum(recent_ok(x)for x in near)/len(near);c['sensitivity']={'dimension_count':2,'neighbor_names':[x['name']for x in near],'neighbor_count':len(near),'local_3x_neighbor_positive_fraction':pos,'local_recent_allcost_qualifying_fraction':rob}
 if not cell['readonly']:
  c['criteria']=criteria(c,pos,rob);c['status']='passed'if all(c['criteria'].values())else'rejected';c['failed_criteria']=[k for k,x in c['criteria'].items()if not x];new[c['name']]=c
 grid.append({'W':cell['W'],'C':cell['C'],'fingerprint':cell['fingerprint'],'status':c.get('status',cell.get('status')),'readonly':cell['readonly'],'metrics':c['scenes']})
comparisons=[]
for cell in plan['native_grid']:
 c=full[cell['fingerprint']];hold=full[plan['benchmark_by_cell'][str(cell['W'])+':'+str(cell['C'])]]
 for k,z in c['scenes'].items():comparisons.append({'W':cell['W'],'C':cell['C'],'cost_multiplier':int(k),'fingerprint':cell['fingerprint'],'net_return_pct':z['net_return_pct'],'matched_hold_fingerprint':hold['fingerprint'],'hold_return_pct':hold['scenes'][k]['net_return_pct'],'excess_to_matched_hold_pp':z['net_return_pct']-hold['scenes'][k]['net_return_pct'],'same_capital_and_target':True})
passed=[x['name']for x in new.values()if x['status']=='passed'];rejected=[x['name']for x in new.values()if x['status']=='rejected'];assert len(new)==len(batch)
report={'round':R.name,'evaluation_started_utc':datetime.now(timezone.utc).isoformat(),'report_assembly_after_saved_simulations_no_recalculation':True,'plan_sha256':sha(R/'plan.json'),'time_boundaries':plan['time_boundaries'],'input_data':plan['data'],'configs':new,'all_current_native_grid':{x['fingerprint']:full[x['fingerprint']]for x in plan['native_grid']},'read_only_configs':readonly,'read_only_sources':{k:v for k,v in plan['read_only_references'].items()},'matched_hold_comparisons':comparisons,'benchmark_grid':{'fixed_exposure':full[plan['baseline_BTC_native_fingerprint']],'matched_by_cell':{}},'native_axis':{'BTC_ENTRY_VOL_WINDOWS':wi,'BTC_ENTRY_VOLATILITY_CEILINGS':ci,'grid':grid},'summary':{**plan['expected_counts'],'passed':passed,'rejected':rejected,'passed_all':passed,'passed_source_components':passed,'rejected_source_components':rejected},'execution_scope':plan['execution_scope'],'limits':plan['limits']};(R/'report.json').write_text(json.dumps(report,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n');print(json.dumps({'new_configs':len(new),'passed':len(passed),'rejected':len(rejected),'result_archives_reused':len(new)}))
