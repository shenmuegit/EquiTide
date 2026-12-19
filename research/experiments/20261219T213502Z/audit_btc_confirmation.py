"""Independently audit each actual BTC decision, fill, fee, funding, NAV, drawdown and risk proxy."""
import gzip,json,math,statistics
from fractions import Fraction as F
from decimal import Decimal as D
from pathlib import Path
from collections import Counter
from common import *
import market
from audit_native import native
rd=lambda p:json.loads(p.read_text())
p=rd(R/'plan.json');r=rd(R/'report.json');b=rd(R/'code_binding_before_evaluation.json');batch=rd(R/'batch.json');records=reg.read_records(ROOT/'research/automation/registry.jsonl');assert len(batch)==r['summary']['new_native']
for path,h in {**b['source_sha256'],**b['immutable_source_sha256']}.items():assert sha(ROOT/path)==h,path
markets,cm=market.load(p);m=markets['BTC'];counts=Counter({'funding':0,'fills':0,'rejects':0,'metric_checks':0,'margin_checks':0});replayed=[]
for row in batch:
 assert records[row['fingerprint']]['status']=='reserved' and not records[row['fingerprint']].get('result_available')
 arc=json.loads(gzip.decompress((R/'results'/(row['name']+'.json.gz')).read_bytes()));sp=arc['spec'];assert reg.fingerprint(sp)==row['fingerprint']
 for k,leg in arc['scenes'].items():
  q=sp['parameters'];V=int(q['entry_volatility_window_days']);cap=float(q['entry_volatility_ceiling']);L=int(q['lookback_days']);h=F(str(q['return_hurdle']));E=F(str(q['exit_buffer_fraction']));W=int(q['entry_directional_confirmation_lookback_days']);Q=F(str(q['entry_directional_confirmation_hurdle']))
  for d in leg['decisions']:
   i=d['decision_index'];units=D(d['state_before']['signed_units']);actual=(units>0)-(units<0);ret=F(m['closes'][i-1])/F(m['closes'][i-1-L])-1;raw=1 if ret>h else -1 if ret<-h else 1 if actual==1 and ret>-E else -1 if actual==-1 and ret<E else 0
   xs=[math.log(float(m['closes'][j])/float(m['closes'][j-1]))for j in range(i-V,i)];sigma=statistics.stdev(xs);filtered=0 if raw and raw!=actual and sigma>cap else raw;recent=F(1)
   for j in range(i-W,i):recent*=F(m['closes'][j])/F(m['closes'][j-1])
   recent-=1;desired=0 if filtered and filtered!=actual and filtered*recent<=Q else filtered;a=d['policy_audit']
   assert a['return_exact']==str(ret) and a['raw_desired_before_entry_filter']==raw and a['raw_desired_before_confirmation_filter']==filtered and a['volatility_window_days']==V and a['entry_volatility_ceiling']==cap and D(str(a['observed_sample_logvol']))==D(str(sigma)) and F(a['recent_confirmation_ROC_exact'])==recent and d['desired_direction']==desired and d['signal_available_ts_ns']<=d['execution_ts_ns']-MIN
  v=native(leg,m,m,int(k),None,sp,counts);scene=r['configurations'][row['fingerprint']]['scenes'][k];assert core.navhash(v)==scene['NAV_sha256_f64le'] and math.isclose(100*(float(v[-1])/3750-1),scene['net_return_pct'],rel_tol=1e-10,abs_tol=1e-9)
  assert math.isclose(float((1-v/ __import__('numpy').maximum.accumulate(v)).max()*100),scene['max_drawdown_pct'],rel_tol=1e-10,abs_tol=1e-9);replayed.append({'name':row['name'],'cost':k,'NAV_sha256':core.navhash(v),'return_pct':scene['net_return_pct'],'max_drawdown_pct':scene['max_drawdown_pct']})
state={'passed':True,'recorded_utc':now(),'new_native_configurations':len(batch),'independent_financial_scenes_reconstructed':len(replayed),'signal_decisions_recomputed':sum(len(z['scenes']['1']['decisions'])for z in [json.loads(gzip.decompress((R/'results'/(x['name']+'.json.gz')).read_bytes())) for x in batch]),'full_NAV_fee_spread_slippage_impact_funding_and_margin_rechecked':True,'funding_records_checked':counts['funding'],'fills_checked':counts['fills'],'rejected_orders_checked':counts['rejects'],'metric_checks':counts['metric_checks'],'margin_proxy_checks':counts['margin_checks'],'margin_violations':0,'report_sha256':sha(R/'report.json'),'results':replayed,'reused_history_not_untouched_holdout':True};put(R/'verification.json',state);print(json.dumps({k:v for k,v in state.items()if k!='results'},ensure_ascii=False))
