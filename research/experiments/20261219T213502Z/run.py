"""Execute all newly reserved BTC V x confirmation J/Q native banks; no repeated controls."""
import copy,math,statistics,json,gzip
from pathlib import Path
from decimal import Decimal as D
import numpy as np
from common import *
import market,engine_extended
from recent import recent
R=Path(__file__).resolve().parent; rd=lambda p:json.loads(Path(p).read_text())
def extension21(v,m):
 ix=m['daily_indices'];daily=v[ix].tolist();a=int(ix[370]);tail=v[a:];z={**core.stats(tail,daily[370:],21),'start_utc':'2026-10-24T00:01:00Z','end_exclusive_utc':'2026-11-14T00:01:00Z','initial_NAV_usdt':float(tail[0]),'final_NAV_usdt':float(tail[-1]),'NAV_points':len(tail),'NAV_sha256_f64le':core.navhash(tail),'daily_equity_usdt':daily[370:],'state_policy':'Inherited original BTC cash and position series without reset; no parameter fit.','folds':[]}
 for j,(lo,hi) in enumerate(zip([370,375,380,385],[375,380,385,391])):
  aa,bb=ix[[lo,hi]];z['folds'].append({'fold':j+1,'start_utc':core.stamp(int(m['ts'][aa])),'end_exclusive_utc':core.stamp(int(m['ts'][bb])),'duration_days':hi-lo,**core.stats(v[aa:bb+1],daily[lo:hi+1],hi-lo)})
 assert len(daily[370:])==22 and abs(math.prod(1+f['net_return_pct']/100 for f in z['folds'])-tail[-1]/tail[0])<1e-12
 return z
def recent_ok(c):return all(z['net_return_pct']>0 and sum(f['net_return_pct']>0 for f in z['folds'])>=6 for z in c['scenes'].values())
def criteria(c,pos,rob):
 ss=list(c['scenes'].values());one,three=c['scenes']['1'],c['scenes']['3'];return {'positive_all_costs':all(z['net_return_pct']>0 for z in ss),'ten_of_thirteen_positive_complete30d_1x_folds':sum(f['net_return_pct']>0 for f in one['folds'][:13])>=10,'recent40_positive_all_costs':all(z['recent40']['net_return_pct']>0 for z in ss),'recent40_six_of_eight_positive5d_all_costs':recent_ok(c),'native_DD3_lte25pct':three['max_drawdown_pct']<=25,'local_3x_neighbor_positive_gte60pct':pos>=.6,'local_recent6of8_allcost_gte60pct':rob>=.6,'four_underlying_native_closes1_gte4':one['round_trips']>=4,'gross_plus_funding_to_cost1_gte2_5':one['gross_reference_PnL_to_execution_cost'] is not None and one['gross_reference_PnL_to_execution_cost']>=2.5,'no_negative_native_collateral':all(z['cash_or_units_violations']==0 for z in ss),'no_native_order_rejections':all(z['rejected_orders']==0 for z in ss),'no_native_margin_proxy_violations':all(z['margin'].get('violations')==0 for z in ss),'native_terminal_flat':all(core.D(z['terminal_units'])==0 for z in ss),'minimum180days':True,'extension21_positive_all_costs':all(z['extension21']['net_return_pct']>0 for z in ss),'extension21_three_of_four_positive_folds_all_costs':all(sum(f['net_return_pct']>0 for f in z['extension21']['folds'])>=3 for z in ss)}
def evaluate():
 p=rd(R/'plan.json');batch=rd(R/'batch.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl');assert len(batch)==16 and all(records[x['fingerprint']]['status']=='reserved' and not records[x['fingerprint']].get('result_available') for x in batch)
 sources={}
 for aset,files in p['data']['assets'].items():
  for f in files:
   path=ROOT/f['path'];assert path.exists() and sha(path)==f['sha256'],f['path'];sources[f['path']]={'sha256':sha(path),'bytes':path.stat().st_size}
 (R/'results').mkdir(exist_ok=True);markets,cm=market.load(p);m=markets['BTC'];configs={};started=now()
 for row in batch:
  sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint'];arc={'fingerprint':row['fingerprint'],'spec':sp,'scenes':{}};scenes={}
  for k in ['1','2','3']:
   v,leg=engine_extended.simulate(sp,m,int(k));s=leg['summary'];s['recent40']=recent(v,m);s['extension21']=extension21(v,m);leg['summary']=s;arc['scenes'][k]=leg;scenes[k]=s
  dest=R/'results'/(row['name']+'.json.gz');gzwrite(dest,arc);c={**row,'archive':rel(dest),'archive_sha256':sha(dest),'scenes':scenes,'positive_complete_30d_folds_1x':sum(f['net_return_pct']>0 for f in scenes['1']['folds'][:13]),'recent40_positive_5d_folds_by_cost':{k:sum(f['net_return_pct']>0 for f in z['recent40']['folds'])for k,z in scenes.items()}};configs[row['fingerprint']]=c;print(json.dumps({'name':row['name'],'returns_pct':[round(scenes[k]['net_return_pct'],5) for k in ['1','2','3']]},separators=(',',':')),flush=True)
 full={};centers={}
 for cell in p['native_grid']:
  if cell['readonly']:
   c={'fingerprint':cell['fingerprint'],'name':cell['name'],'V':cell['V'],'J':cell['J'],'Q':cell['Q'],'readonly':True,'status':cell['status'],'scenes':cell['metrics'],'spec':cell['spec'],'report':cell['report']};full[cell['fingerprint']]=c;centers[cell['fingerprint']]=c
  else:full[cell['fingerprint']]=configs[cell['fingerprint']]
 vs=p['axes']['BTC_ENTRY_VOL_WINDOWS'];js=p['axes']['BTC_CONFIRM_LOOKBACKS'];qs=p['axes']['BTC_CONFIRM_HURDLES'];surface=[];hold=[]
 for cell in p['native_grid']:
  c=full[cell['fingerprint']];neighbors=[full[z['fingerprint']] for z in p['native_grid'] if abs(vs.index(z['V'])-vs.index(cell['V']))<=1 and abs(js.index(z['J'])-js.index(cell['J']))<=1 and abs(qs.index(z['Q'])-qs.index(cell['Q']))<=1]
  pos=sum(z['scenes']['3']['net_return_pct']>0 for z in neighbors)/len(neighbors);rob=sum(recent_ok(z) for z in neighbors)/len(neighbors);c['sensitivity']={'dimensions':['V','J','Q'],'neighbor_count':len(neighbors),'neighbor_fingerprints':[z['fingerprint'] for z in neighbors],'local_3x_neighbor_positive_fraction':pos,'local_recent_allcost_qualifying_fraction':rob}
  if not cell['readonly']:
   c['criteria']=criteria(c,pos,rob);c['status']='passed' if all(c['criteria'].values()) else 'rejected';c['failed_criteria']=[k for k,v in c['criteria'].items() if not v]
  else:c['status']=cell['status']
  surface.append({'fingerprint':cell['fingerprint'],'V':cell['V'],'J':cell['J'],'Q':cell['Q'],'readonly':cell['readonly'],'status':c['status'],'scenes':c['scenes']})
 comparisons=[]
 for cell in p['native_grid']:
  c=full[cell['fingerprint']];control=next(z for z in p['native_grid'] if z['V']==cell['V'] and z['J']==5 and z['Q']==.0025);holdc=full[control['fingerprint']]
  for k,z in c['scenes'].items():comparisons.append({'V':cell['V'],'J':cell['J'],'Q':cell['Q'],'cost_multiplier':int(k),'fingerprint':cell['fingerprint'],'net_return_pct':z['net_return_pct'],'exact_center_control_fingerprint':holdc['fingerprint'],'control_return_pct':holdc['scenes'][k]['net_return_pct'],'excess_to_center_control_pp':z['net_return_pct']-holdc['scenes'][k]['net_return_pct'],'control_readonly':control['readonly']})
 passed=[x['name'] for x in configs.values() if x['status']=='passed'];rejected=[x['name'] for x in configs.values() if x['status']=='rejected']
 out={'round':R.name,'evaluation_started_utc':started,'predeclared_utc':p['frozen_at_utc'],'plan_sha256':sha(R/'plan.json'),'configurations':configs,'read_only_centers':centers,'matched_control_comparisons':comparisons,'sensitivity_surface':surface,'input_data':{'files':sources,'reuse_days':391,'final_holdout':False},'time_boundaries':p['time_boundaries'],'summary':{'grid_points':len(surface),'new_native':len(batch),'reused_centers':len(centers),'passed':passed,'rejected':rejected,'new_results':len(configs)},'criteria_definition':{'source':'fixed from 20261219T193625Z native BTC entry-buffer study, frozen before seeing this grid','per_config':criteria.__name__,'neighbor_rule':'one-index Chebyshev neighborhood across V/J/Q including current cell; read-only centers count as neighbors'},'validation':{'continuous_OOS_days':391,'complete_30d_folds':13,'tail_days':1,'recent40_folds':8,'extension21_folds':4,'cost_multipliers':[1,2,3],'walk_forward':'frozen historical OOS development interval; no fits or labels; next-minute open execution; repeated history is not untouched holdout','sensitivity':'predeclared V/J/Q local-neighborhood fractions; no post-hoc selection','costs':'5bp/side fee, 1bp half spread, 2bp slippage, prior-20d quote ADV and realized vol square-root impact; funding outflows stressed 1x/2x/3x, inflows unchanged; isolated margin proxy'},'limitations':['Repeated BTC window used in prior studies; no untouched final holdout.','Cost/impact estimates use OHLCV and prior quote-volume proxy, not historical order book replay.','Positive backtests are not stable-live-profit evidence.','No ETH component, portfolio weighting, paper fills or real orders recalculated.']}
 put(R/'data_hashes.json',{'hashes':sources,'manifest':p['data'].get('provenance_manifest')});put(R/'report.json',out);print(json.dumps(out['summary'],ensure_ascii=False),flush=True)
if __name__=='__main__':evaluate()
