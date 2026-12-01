"""Late readonly recovery for BTC/ETH native policy schemas; no model, account or GET calls."""
import gzip,hashlib,json
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT))
binding=rd(R/'code_binding_before_evaluation.json');late=rd(R/'older_grid_readonly_recovery_binding.json');assert late['helper_sha256']==sha(Path(__file__)) and all(sha(ROOT/p)==h for p,h in late['immutable_inputs_sha256'].items())
before=sha(R/'report.json');report=rd(R/'report.json');ctx=rd(R/'context.json');assert rd(R/'command_receipts/audit.json')['passed'] and rd(R/'command_receipts/finish.json')['passed']
signature=lambda c:tuple(c['scenes'][k]['NAV_sha256_f64le'] for k in ['1','2','3'])
old=[];inputs={};prior_rounds=['20261130T224300Z','20261201T104914Z','20261201T125116Z']
for rid in prior_rounds:
 p=ROOT/'research/experiments'/rid/'report.json';h=sha(p);assert h==ctx['account_hashes_before'][rel(p)];v=rd(p);inputs[rel(p)]=h
 for c in {**v['all_current_native_grid'],**v['all_current_grid']}.values():old.append((rid,c))
rows=[]
for c in report['configs'].values():
 matches=[]
 for rid,z in old:
  if c['scope']!=z['scope'] or c['asset']!=z['asset'] or c['capital_usdt']!=z['capital_usdt'] or signature(c)!=signature(z):continue
  item={'round':rid,'fingerprint':z['fingerprint'],'W':z['W'],'K':z['K'],'archive':z['archive'],'archive_sha256':z['archive_sha256']}
  if c['scope']=='native':
   a,b=ROOT/c['archive'],ROOT/z['archive'];assert sha(a)==c['archive_sha256'] and sha(b)==z['archive_sha256'];inputs[rel(a)]=sha(a);inputs[rel(b)]=sha(b);a=json.loads(gzip.decompress(a.read_bytes()));b=json.loads(gzip.decompress(b.read_bytes()));checks=[]
   for k in ['1','2','3']:
    x,y=a['scenes'][k],b['scenes'][k];assert len(x['decisions'])==len(y['decisions'])==391
    check={'cost':int(k),'desired_direction_changes':sum(d['desired_direction']!=e['desired_direction'] for d,e in zip(x['decisions'],y['decisions'])),'changed_EWM_mean_values':(sum(d['policy_audit']['slow_mean_exact']!=e['policy_audit']['slow_mean_exact'] for d,e in zip(x['decisions'],y['decisions'])) if c['asset']=='ETH' else None),'changed_BTC_observed_sample_logvol_values':(sum(d['policy_audit']['observed_sample_logvol']!=e['policy_audit']['observed_sample_logvol'] for d,e in zip(x['decisions'],y['decisions'])) if c['asset']=='BTC' else None),'same_trade_ledger':x['trades']==y['trades'],'same_funding_ledger':x['funding_events']==y['funding_events'],'same_state_segments':x['state_segments']==y['state_segments'],'same_terminal_state':x['terminal_state']==y['terminal_state']};checks.append(check)
   item['saved_native_ledger_checks']=checks
  matches.append(item)
 rows.append({'fingerprint':c['fingerprint'],'scope':c['scope'],'W':c['W'],'K':c['K'],'all3_full_NAV_sha256':list(signature(c)),'prior_matches':matches})
assert sha(R/'report.json')==before
out={'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'source':rel(Path(__file__)),'source_sha256':sha(Path(__file__)),'source_created_after_current_financial_evaluation':True,'source_prebound_before_current_financial_evaluation':False,'original_failed_source_prebound_before_current_financial_evaluation':True,'original_failed_source':rel(R/'readonly_older_grid_path_review.py'),'recovery_binding':rel(R/'older_grid_readonly_recovery_binding.json'),'scope':'Only the three named protected historical 6-native/9-parent grids, not a global NAV signature search. Existing independently audited full NAV hashes are joined; no returns recomputed.','prior_rounds':prior_rounds,'inputs_sha256':inputs,'current_report_sha256_unchanged':before,'rows':rows,'current_actual_variants':len(rows),'current_variants_matching_these_prior_paths':sum(bool(z['prior_matches']) for z in rows),'new_paths_relative_to_these_named_prior_grids':sum(not z['prior_matches'] for z in rows),'new_financial_or_account_or_publicGET_evaluations':0,'no_spec_status_or_frozen_next_batch_changes':True}
dest=R/'older_grid_path_review.json';assert not dest.exists();dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['passed','current_actual_variants','current_variants_matching_these_prior_paths','new_paths_relative_to_these_named_prior_grids','source_prebound_before_current_financial_evaluation','new_financial_or_account_or_publicGET_evaluations']}))
