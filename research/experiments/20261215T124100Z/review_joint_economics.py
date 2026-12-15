"""Saved-only old-size and same-size center comparisons; no selection or replay."""
import csv
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');r=rd(R/'report.json');old=r['read_only_configs'][p['original_stronger_parent_fingerprint']];center=r['read_only_configs'][p['base_parent_fingerprint']];rows=[]
for c in r['configs'].values():
 if c['scope']!='parent' or c['role']!='candidate':continue
 for k in ['1','2','3']:
  z={'fingerprint':c['fingerprint'],'BTC_entry_volatility_window_V':c['W'],'BTC_recent_confirmation_horizon_J':5,'BTC_confirmation_hurdle_Q':c['K'],'ETH_fixed_exit_buffer_fraction':.0075,'BTC_entry_N_USDT':c['NB'],'ETH_entry_N_USDT':c['NE'],'cost':int(k),'old_baseline_fingerprint':old['fingerprint'],'same_size_center_fingerprint':center['fingerprint'],'full_NAV_hash_identical':c['scenes'][k]['NAV_sha256_f64le']==old['scenes'][k]['NAV_sha256_f64le']}
  for f in ['net_return_pct','max_drawdown_pct','sharpe_365','calmar']:z[f]=c['scenes'][k][f];z['old_'+f]=old['scenes'][k][f];z['delta_'+f]=z[f]-z['old_'+f];z['same_size_center_'+f]=center['scenes'][k][f];z['same_size_delta_'+f]=z[f]-z['same_size_center_'+f]
  signs=[z['delta_net_return_pct'],-z['delta_max_drawdown_pct'],z['delta_sharpe_365'],z['delta_calmar']];local=[z['same_size_delta_net_return_pct'],-z['same_size_delta_max_drawdown_pct'],z['same_size_delta_sharpe_365'],z['same_size_delta_calmar']];z['strict_four_metric_improvement']=all(v>=-1e-10 for v in signs) and any(v>1e-10 for v in signs);z['same_size_strict_four_metric_improvement']=all(v>=-1e-10 for v in local) and any(v>1e-10 for v in local);z['old_weakly_dominates']=all(v<=1e-10 for v in signs) and any(v<-1e-10 for v in signs);rows.append(z)
assert len(rows)==3*p['expected_counts']['new_strategy_parents']
with (R/'exports/signal_vs_fixed_centers.csv').open('w',newline='') as f:w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
put(R/'joint_economic_review.json',{'passed':True,'saved_results_only':True,'default_comparison_rows':rows,'comparison_rows':rows,'new_financial_or_account_evaluations':0,'old_center_BTC_N':875,'old_center_ETH_N':3500,'current_center_BTC_N':875,'current_center_ETH_N':3500,'same_bank_target_signal_only_comparison':True,'default_strict_improvement_rows':sum(z['strict_four_metric_improvement'] for z in rows),'same_size_strict_improvement_rows':sum(z['same_size_strict_four_metric_improvement'] for z in rows),'no_result_dependent_grid_extension':True});print('PASS '+str(len(rows))+' saved new-parent cost rows versus fixed centers; no replay')
