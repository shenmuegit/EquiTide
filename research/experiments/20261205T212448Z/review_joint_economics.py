"""Read saved actual results: complete size surface, matched benchmarks and fixed center comparisons."""
import csv
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');r=rd(R/'report.json');center=r['all_current_grid'][p['base_parent_fingerprint']];rows=[]
for c in r['configs'].values():
 if c['scope']!='parent' or c['role']!='candidate':continue
 for k in ['1','2','3']:
  z={'fingerprint':c['fingerprint'],'BTC_entry_N_USDT':c['NB'],'ETH_entry_N_USDT':c['NE'],'cost':int(k),'old_baseline_fingerprint':center['fingerprint'],'full_NAV_hash_identical':c['scenes'][k]['NAV_sha256_f64le']==center['scenes'][k]['NAV_sha256_f64le']}
  for f in ['net_return_pct','max_drawdown_pct','sharpe_365','calmar']:z[f]=c['scenes'][k][f];z['old_'+f]=center['scenes'][k][f];z['delta_'+f]=z[f]-z['old_'+f]
  signs=[z['delta_net_return_pct'],-z['delta_max_drawdown_pct'],z['delta_sharpe_365'],z['delta_calmar']];z['strict_four_metric_improvement']=all(v>=-1e-10 for v in signs) and any(v>1e-10 for v in signs);z['old_weakly_dominates']=all(v<=1e-10 for v in signs) and any(v<-1e-10 for v in signs);rows.append(z)
assert len(rows)==21
with (R/'exports/actual_size_vs_fixed_center.csv').open('w',newline='') as f:w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
allc={**r['all_current_native_grid'],**{c['fingerprint']:c for c in r['configs'].values()}};aliases=[]
for c in r['configs'].values():
 matches=[fp for fp,z in r['read_only_configs'].items() if z['scope']==c['scope'] and z['role']==c['role'] and z['asset']==c['asset'] and all(z['scenes'][k]['NAV_sha256_f64le']==c['scenes'][k]['NAV_sha256_f64le'] for k in ['1','2','3'])];aliases.append({'fingerprint':c['fingerprint'],'role':c['role'],'all3cost_saved_path_matches_with_predeclared_oldrefs':matches})
put(R/'saved_size_path_review.json',{'passed':True,'rows':aliases,'scope':'Current 22 actual results versus the eight preregistered old actual references only; not a global historical search','new_financial_or_account_or_GET_evaluations':0})
put(R/'joint_economic_review.json',{'passed':True,'saved_results_only':True,'default_comparison_rows':rows,'comparison_rows':rows,'new_financial_or_account_evaluations':0,'fixed_center_BTC_N':1000,'fixed_center_ETH_N':4000,'allcost_path_alias_new_graphs':sum(all(x['full_NAV_hash_identical'] for x in rows if x['fingerprint']==c['fingerprint']) for c in r['configs'].values() if c['scope']=='parent' and c['role']=='candidate'),'default_strict_improvement_rows':sum(z['strict_four_metric_improvement'] for z in rows),'default_old_dominates_rows':sum(z['old_weakly_dominates'] for z in rows),'no_result_dependent_grid_extension':True})
print('PASS saved size/center/matched-holding review; 21 new-candidate cost rows; no simulation replay')
