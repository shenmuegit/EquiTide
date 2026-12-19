"""Evaluate each reserved BTC native V x exit-buffer configuration on actual full histories."""
import copy,gzip,json,math
from pathlib import Path
import numpy as np
from common import *
import market,engine_extended
from recent import recent
rd=lambda p:json.loads(p.read_text())
def extension21(v,m):
 ix=m['daily_indices'];daily=v[ix].tolist();a=int(ix[370]);tail=v[a:];z={**core.stats(tail,daily[370:],21),'start_utc':'2026-10-24T00:01:00Z','end_exclusive_utc':'2026-11-14T00:01:00Z','initial_NAV_usdt':float(tail[0]),'final_NAV_usdt':float(tail[-1]),'NAV_points':len(tail),'NAV_sha256_f64le':core.navhash(tail),'daily_equity_usdt':daily[370:],'state_policy':'Inherited original BTC cash/position series without reset or parameter fits.','folds':[]}
 for j,(lo,hi) in enumerate(zip([370,375,380,385],[375,380,385,391])):
  aa,bb=ix[[lo,hi]];z['folds'].append({'fold':j+1,'start_utc':core.stamp(int(m['ts'][aa])),'end_exclusive_utc':core.stamp(int(m['ts'][bb])),'duration_days':hi-lo,**core.stats(v[aa:bb+1],daily[lo:hi+1],hi-lo)})
 assert len(daily[370:])==22 and abs(math.prod(1+f['net_return_pct']/100 for f in z['folds'])-tail[-1]/tail[0])<1e-12;return z
def recent_ok(c):return all(z['net_return_pct']>0 and sum(f['net_return_pct']>0 for f in z['folds'])>=6 for z in c['scenes'].values())
def criteria(c,pos,rob):
 ss=list(c['scenes'].values());one,three=c['scenes']['1'],c['scenes']['3'];return {'positive_all_costs':all(z['net_return_pct']>0 for z in ss),'ten_of_thirteen_positive_complete30d_1x_folds':sum(f['net_return_pct']>0 for f in one['folds'][:13])>=10,'recent40_positive_all_costs':all(z['recent40']['net_return_pct']>0 for z in ss),'recent40_six_of_eight_positive5d_all_costs':recent_ok(c),'native_DD3_lte25pct':three['max_drawdown_pct']<=25,'local_3x_neighbor_positive_gte60pct':pos>=.6,'local_recent6of8_allcost_gte60pct':rob>=.6,'four_underlying_native_closes1_gte4':one['round_trips']>=4,'gross_plus_funding_to_cost1_gte2_5':one['gross_reference_PnL_to_execution_cost'] is not None and one['gross_reference_PnL_to_execution_cost']>=2.5,'no_negative_native_collateral':all(z['cash_or_units_violations']==0 for z in ss),'no_native_order_rejections':all(z['rejected_orders']==0 for z in ss),'no_native_margin_proxy_violations':all(z['margin'].get('violations')==0 for z in ss),'native_terminal_flat':all(core.D(z['terminal_units'])==0 for z in ss),'minimum180days':True,'extension21_positive_all_costs':all(z['extension21']['net_return_pct']>0 for z in ss),'extension21_three_of_four_positive_folds_all_costs':all(sum(f['net_return_pct']>0 for f in z['extension21']['folds'])>=3 for z in ss)}
def evaluate():
 assert not(R/'report.json').exists();p=rd(R/'plan.json');batch=rd(R/'batch.json');b=rd(R/'code_binding_before_evaluation.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl');assert len(batch)==p['expected_counts']['new_native'] and all(records[x['fingerprint']]['status']=='reserved' and not records[x['fingerprint']].get('result_available') for x in batch)
 for path,h in {**b['source_sha256'],**b['immutable_source_sha256']}.items():assert sha(ROOT/path)==h,path
 started=now();markets,cm=market.load(p);m=markets['BTC'];(R/'results').mkdir(exist_ok=True);configs={}
 for row in batch:
  sp=rd(ROOT/row['spec']);arc={'fingerprint':row['fingerprint'],'spec':sp,'scenes':{}};scenes={}
  for k in ['1','2','3']:
   v,leg=engine_extended.simulate(sp,m,int(k));s=leg['summary'];s['recent40']=recent(v,m);s['extension21']=extension21(v,m);leg['summary']=s;arc['scenes'][k]=leg;scenes[k]=s
  dest=R/'results'/(row['name']+'.json.gz');gzwrite(dest,arc);c={**row,'archive':rel(dest),'archive_sha256':sha(dest),'scenes':scenes,'positive_complete_30d_folds_1x':sum(f['net_return_pct']>0 for f in scenes['1']['folds'][:13]),'recent40_positive_5d_folds_by_cost':{k:sum(f['net_return_pct']>0 for f in z['recent40']['folds'])for k,z in scenes.items()}};configs[row['name']]=c;print(row['name'],[round(scenes[k]['net_return_pct'],5)for k in ['1','2','3']],flush=True)
 full={};readonly={}
 for cell in p['native_grid']:
  if cell['readonly']:
   c={'fingerprint':cell['fingerprint'],'name':cell['name'],'scope':'native','role':'component','asset':'BTC','W':cell['W'],'E':cell['E'],'readonly':True,'status':cell['status'],'spec':cell['spec'],'scenes':cell['metrics']};full[cell['fingerprint']]=c;readonly[cell['fingerprint']]=c
  else:full[cell['fingerprint']]=configs[cell['name']]
 wi=p['axes']['BTC_ENTRY_VOL_WINDOWS'];ei=p['axes']['BTC_EXIT_BUFFER_FRACTIONS'];surface=[]
 for cell in p['native_grid']:
  c=full[cell['fingerprint']];neighbors=[full[z['fingerprint']]for z in p['native_grid']if abs(wi.index(z['W'])-wi.index(cell['W']))<=1 and abs(ei.index(z['E'])-ei.index(cell['E']))<=1];pos=sum(z['scenes']['3']['net_return_pct']>0 for z in neighbors)/len(neighbors);rob=sum(recent_ok(z)for z in neighbors)/len(neighbors);c['sensitivity']={'dimension_count':2,'neighbor_names':[z['name']for z in neighbors],'neighbor_count':len(neighbors),'local_3x_neighbor_positive_fraction':pos,'local_recent_allcost_qualifying_fraction':rob}
  if not cell['readonly']:
   c['criteria']=criteria(c,pos,rob);c['status']='passed'if all(c['criteria'].values())else'rejected';c['failed_criteria']=[k for k,x in c['criteria'].items()if not x]
  surface.append({'W':cell['W'],'E':cell['E'],'fingerprint':cell['fingerprint'],'readonly':cell['readonly'],'status':c['status'],'scenes':c['scenes']})
 comparisons=[]
 for cell in p['native_grid']:
  c=full[cell['fingerprint']];hold=full[p['benchmark_by_cell'][str(cell['W'])+':'+str(cell['E'])]]
  for k,z in c['scenes'].items():comparisons.append({'W':cell['W'],'E':cell['E'],'cost_multiplier':int(k),'fingerprint':cell['fingerprint'],'net_return_pct':z['net_return_pct'],'matched_hold_fingerprint':hold['fingerprint'],'hold_return_pct':hold['scenes'][k]['net_return_pct'],'excess_to_matched_hold_pp':z['net_return_pct']-hold['scenes'][k]['net_return_pct'],'same_capital_and_target':True})
 passed=[c['name']for c in configs.values()if c['status']=='passed'];rejected=[c['name']for c in configs.values()if c['status']=='rejected'];report={'round':R.name,'evaluation_started_utc':started,'frozen_plan_sha256':sha(R/'plan.json'),'time_boundaries':p['time_boundaries'],'input_data':p['data'],'configs':configs,'all_current_native_grid':{x['fingerprint']:full[x['fingerprint']]for x in p['native_grid']},'read_only_configs':readonly,'read_only_sources':p['read_only_references'],'matched_hold_comparisons':comparisons,'benchmark_grid':{'fixed_exposure':full[p['baseline_BTC_native_fingerprint']],'matched_by_cell':{}},'native_axis':{'BTC_ENTRY_VOL_WINDOWS':wi,'BTC_EXIT_BUFFER_FRACTIONS':ei,'grid':surface},'summary':{**p['expected_counts'],'passed':passed,'rejected':rejected,'passed_all':passed,'passed_source_components':passed,'rejected_source_components':rejected},'limits':p['limits'],'execution_scope':p['execution_scope']};put(R/'report.json',report);print(json.dumps(report['summary']),flush=True)
if __name__=='__main__':evaluate()
