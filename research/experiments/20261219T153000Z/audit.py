"""Independently reconstruct the new dollar-NAV combinations from completed bank archives."""
import gzip,json,math,hashlib,sys
from pathlib import Path
import numpy as np
from common import *
import market
rd=lambda p:json.loads(p.read_text())
plan=rd(R/'plan.json');report=rd(R/'report.json');batch=rd(R/'batch.json');registry=reg.read_records(ROOT/'research/automation/registry.jsonl')
assert rd(R/'code_binding_before_evaluation.json')['before_any_current_reserve']
assert all(sha(ROOT/p)==h for p,h in {**rd(R/'code_binding_before_evaluation.json')['source_sha256'],**rd(R/'code_binding_before_evaluation.json')['immutable_source_sha256']}.items())
ms,cm=market.load(plan);vectors={};source_archives={}
for fp,d in plan['read_only_references'].items():
 if d['scope']!='native':continue
 assert sha(ROOT/d['archive'])==d['archive_sha256'];arc=json.loads(gzip.decompress((ROOT/d['archive']).read_bytes()));source_archives[fp]=d['archive_sha256'];m=ms[d['asset']]
 for k,z in arc['scenes'].items():
  v=np.empty(len(m['ts']),dtype=np.float64)
  for seg in z['state_segments']:
   a,b=seg['axis_start'],seg['axis_end_exclusive'];v[a:b]=float(seg['cash'])+float(seg['signed_units'])*(m['axis_prices'][a:b]-float(seg['entry_price']))
  assert core.navhash(v)==z['summary']['NAV_sha256_f64le']
  vectors[fp,k]=v[cm['projections'][d['asset']]]
assert len(source_archives)==plan['expected_counts']['read_only_native_models']
maxdd=lambda v:float(np.max(1-v/np.maximum.accumulate(v)))
checks=[]
for row in batch:
 assert registry[row['fingerprint']]['status']=='reserved' and not registry[row['fingerprint']].get('result_available')
 sp=rd(ROOT/row['spec']);assert sp['components']==[{'fingerprint':row['source_fingerprints'][0],'weight':1},{'fingerprint':row['source_fingerprints'][1],'weight':1}]
 for k in ['1','2','3']:
  v=vectors[row['source_fingerprints'][0],k]+vectors[row['source_fingerprints'][1],k];scene=report['configs'][row['name']]['scenes'][k]
  assert len(v)==cm['expected_union_points'] if 'expected_union_points' in cm else len(v)==len(cm['keys'])
  ret=100*(float(v[-1])/18750-1);dd=100*maxdd(v)
  assert math.isclose(ret,scene['net_return_pct'],rel_tol=1e-10,abs_tol=1e-9),(row['name'],k,ret,scene['net_return_pct'])
  assert math.isclose(dd,scene['max_drawdown_pct'],rel_tol=1e-10,abs_tol=1e-9),(row['name'],k,dd,scene['max_drawdown_pct'])
  assert core.navhash(v)==scene['NAV_sha256_f64le']
  assert math.isclose(float(scene['cost_usdt']),sum(float(scene['cost_parts_usdt'][x]) for x in ['fee','half_spread','slippage','impact','tick_rounding']),rel_tol=1e-10,abs_tol=1e-7)
  assert scene['margin']['independent_sleeve_violations']==0 and scene['cash_or_units_violations']==0 and scene['rejected_orders']==0
  checks.append({'name':row['name'],'cost':k,'ret':ret,'dd':dd,'NAV_sha256':core.navhash(v)})
# Recompute the complete thirty-day fold returns from the actual daily projection.
daily_idx=cm['daily_indices'];
for row in batch:
 for k in ['1','2','3']:
  v=vectors[row['source_fingerprints'][0],k]+vectors[row['source_fingerprints'][1],k];daily=v[daily_idx]
  fs=report['configs'][row['name']]['scenes'][k]['folds']
  for j,f in enumerate(fs[:13]):
   lo,hi=j*30,min((j+1)*30,391);ret=100*(float(daily[hi])/float(daily[lo])-1);assert math.isclose(ret,f['net_return_pct'],rel_tol=1e-10,abs_tol=1e-9),(row['name'],k,j,ret,f['net_return_pct'])
state={'passed':True,'recorded_utc':now(),'new_configs':len(batch),'cost_scenes_independently_reconstructed':len(checks),'complete_30d_fold_returns_recomputed':len(batch)*3*13,'source_native_archive_count':len(source_archives),'actual_source_data_hashes_verified':sum(len(x) for x in plan['data']['assets'].values()),'no_native_bank_retests':True,'raw_component_weights':[1,1],'all_full_continuous_NAV_and_drawdown_rechecked':True,'margin_violations':0,'order_rejections':0,'reused_history_not_untouched':True}
put(R/'verification.json',state);print(json.dumps(state),flush=True)
