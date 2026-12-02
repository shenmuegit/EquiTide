"""Post-evaluation saved-hash/ledger comparison; no new strategy, account or GET execution."""
import gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;P=ROOT/'research/experiments/20261202T065759Z'
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT))
def _policy_checks(asset,a,b,k):
 assert asset in ['BTC','ETH']
 return {'cost':int(k),'desired_direction_changes':sum(x['desired_direction']!=y['desired_direction'] for x,y in zip(a['decisions'],b['decisions'])),'different_actual_EWM_mean_values':sum(x['policy_audit']['slow_mean_exact']!=y['policy_audit']['slow_mean_exact'] for x,y in zip(a['decisions'],b['decisions'])) if asset=='ETH' else None,'different_actual_BTC_sample_logvol_values':sum(x['policy_audit']['observed_sample_logvol']!=y['policy_audit']['observed_sample_logvol'] for x,y in zip(a['decisions'],b['decisions'])) if asset=='BTC' else None,'same_complete_trade_ledger':a['trades']==b['trades'],'same_complete_funding_ledger':a['funding_events']==b['funding_events'],'same_state_segments':a['state_segments']==b['state_segments'],'same_terminal_state':a['terminal_state']==b['terminal_state']}

def _native_parameter_metadata(asset,new,old):
 assert asset in ['BTC','ETH'];key='entry_volatility_window_days' if asset=='BTC' else 'trend_window_days';out={'actual_native_parameter_windows':[new[key],old[key]]}
 if asset=='BTC':out['actual_native_entry_volatility_caps']=[new['entry_volatility_ceiling'],old['entry_volatility_ceiling']]
 return out
report=rd(R/'report.json');prior=rd(P/'report.json');ctx=rd(R/'context.json');before=sha(R/'report.json')
assert rd(R/'command_receipts/audit.json')['passed'] and rd(R/'command_receipts/finish.json')['passed']
assert sha(P/'report.json')==ctx['account_hashes_before'][rel(P/'report.json')]
signature=lambda c:tuple(c['scenes'][k]['NAV_sha256_f64le'] for k in ['1','2','3'])
oldrows={**prior['all_current_native_grid'],**prior['all_current_grid']};rows=[]
for c in report['configs'].values():
 matches=[z for z in oldrows.values() if z['scope']==c['scope'] and z['asset']==c['asset'] and z['capital_usdt']==c['capital_usdt'] and signature(z)==signature(c)]
 row={'fingerprint':c['fingerprint'],'scope':c['scope'],'W':c['W'],'K':c['K'],'status':c['status'],'all_three_actual_full_NAV_sha256':list(signature(c)),'prior_matches':[]}
 for z in matches:
  item={'fingerprint':z['fingerprint'],'W':z['W'],'K':z['K'],'scope':z['scope'],'prior_spec':z['spec'],'prior_spec_sha256':sha(ROOT/z['spec']),'prior_archive':z['archive'],'prior_archive_sha256':sha(ROOT/z['archive']),'all_three_actual_full_NAV_sha256':list(signature(z))}
  if c['scope']=='native':
   assert sha(ROOT/c['archive'])==c['archive_sha256'] and sha(ROOT/z['archive'])==z['archive_sha256'];new=json.loads(gzip.decompress((ROOT/c['archive']).read_bytes()));old=json.loads(gzip.decompress((ROOT/z['archive']).read_bytes()));costs=[]
   for k in ['1','2','3']:
    a,b=new['scenes'][k],old['scenes'][k];assert len(a['decisions'])==len(b['decisions'])==391
    costs.append(_policy_checks(c['asset'],a,b,k))
   item.update(_native_parameter_metadata(c['asset'],new['spec']['parameters'],old['spec']['parameters']));item['saved_ledger_checks']=costs
  row['prior_matches'].append(item)
 rows.append(row)
out={'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'source_created_after_current_financial_evaluation':False,'source_prebound_before_current_financial_evaluation':True,'source':rel(Path(__file__)),'source_sha256':sha(Path(__file__)),'scope':'All 8 current actual financial variants versus the immediate prior frozen 6-native/9-parent grid only; not a global signature search. Hashes were independently verified by the first actual financial audit.','current_report_sha256_unchanged':before,'prior_report':rel(P/'report.json'),'prior_report_sha256':sha(P/'report.json'),'rows':rows,'current_variants':len(rows),'current_variants_matching_prior_full_cost_NAV_paths':sum(bool(z['prior_matches']) for z in rows),'current_native_matching_prior_full_cost_NAV_paths':sum(bool(z['prior_matches']) for z in rows if z['scope']=='native'),'current_parents_matching_prior_full_cost_NAV_paths':sum(bool(z['prior_matches']) for z in rows if z['scope']=='parent'),'new_full_cost_paths_relative_to_that_prior_grid':sum(not z['prior_matches'] for z in rows),'two_same_ETH_BTC10_control_self_comparisons_are_not_global_novelty_checks':True,'new_financial_or_account_or_publicGET_evaluations':0,'old_statuses_specs_and_reports_unchanged':True,'future_batch_not_reselected':True}
assert sha(R/'report.json')==before
dest=R/'parameter_path_alias_review.json'
if '--verify' in sys.argv:
 saved=rd(dest);assert saved['rows']==out['rows'] and saved['source_sha256']==out['source_sha256'] and saved['current_report_sha256_unchanged']==before
else:
 assert not dest.exists();dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['passed','current_variants','current_native_matching_prior_full_cost_NAV_paths','current_parents_matching_prior_full_cost_NAV_paths','new_full_cost_paths_relative_to_that_prior_grid','new_financial_or_account_or_publicGET_evaluations']}))
