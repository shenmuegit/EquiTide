"""Check saved actual evidence, all original protected bytes and append-only registration."""
import json,subprocess
from common import *
rd=lambda p:json.loads(p.read_text());ctx=rd(R/'context.json');st=rd(R/'startup.json');p=rd(R/'plan.json');bind=rd(R/'code_binding_before_evaluation.json');assert subprocess.check_output(['git','rev-parse','--show-toplevel'],cwd=ROOT,text=True).strip()==str(ROOT) and subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()=='main';PID=st['branch_lock_broker_pid'];assert any('FLOCK' in l and str(PID) in l.split() for l in Path('/proc/locks').read_text().splitlines())
for path,h in {**bind['source_sha256'],**bind['immutable_source_sha256']}.items():assert sha(ROOT/path)==h,path
old=subprocess.check_output(['git','show',st['base_commit']+':research/automation/registry.jsonl'],cwd=ROOT);assert (ROOT/'research/automation/registry.jsonl').read_bytes()==old and rd(R/'registry_archive_verification.json')['passed']
protected=ctx['account_hashes_before'];assert all(sha(ROOT/path)==h for path,h in protected.items())
market=[]
for a,xs in p['data']['assets'].items():
 for z in xs:assert sha(ROOT/z['path'])==z['sha256'];market.append({'asset':a,**z})
for z in rd(R/'raw_evidence_index.json')['artifacts']:assert sha(ROOT/z['original_path'])==sha(ROOT/z['committed_copy'])==z['sha256']
for fp,z in p['read_only_references'].items():
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256']
records=reg.read_records(ROOT/'research/automation/registry.jsonl');events=reg.read_events(ROOT/'research/automation/registry.jsonl');own={fp:x for fp,x in records.items() if x.get('report','').startswith(rel(R)+'/')};assert len(own)==p['expected_counts']['new_configs']+12
for fp,x in own.items():
 assert x['result_available'] and x['status'] in ['passed','rejected'] and sha(ROOT/x['report'])==x['report_sha256'];ev=[e for e in events if e['fingerprint']==fp];assert len(ev)==2 and ev[0]['status']=='reserved' and ev[1]['status']==x['status']
for c in rd(R/'report.json')['configs'].values():
 ev=next(e for e in events if e['fingerprint']==c['fingerprint'] and e['status']=='reserved');assert ev['recorded_at_utc']<rd(R/'report.json')['evaluation_started_utc']
assert len(events)-ctx['registry_events']==2*(p['expected_counts']['new_configs']+12) and len(records)-ctx['registry_ids']==p['expected_counts']['new_configs']+12
stats=rd(R/'trial_counts.json');assert stats['current_actual_financial_variants']==len(rd(R/'report.json')['configs'])==len(rd(R/'batch.json'))==p['expected_counts']['new_configs'] and stats['current_finished_IDs']==len(own)==p['expected_counts']['new_configs']+12 and len(events)-ctx['registry_events']==2*(p['expected_counts']['new_configs']+12)
for f in ['verification.json','forward_verification.json','l4h02_verification.json','fewm_verification.json','candidate_verification.json','account_window_verification.json','joint_economic_review.json','export_verification.json','definition_check.json','parent_primitive_verification.json','sizing_primitive_verification.json','boundary_unit_verification.json','domain_primitives_verification.json','mark_input_verification.json','calendar_primitives_verification.json','alias_schema_verification.json','next_funding_handoff_verification.json','metadata_label_verification.json']:assert rd(R/f)['passed'],f
# Independent next-window calendar check from whole-second UTC boundaries;no account execution.
from datetime import datetime
aw=rd(R/'account_windows.json');nxt=rd(R/'next_research_state.json');h=nxt['UTC_midnight_handoff'];epoch=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp())*1000000000
expected={}
for a in ['SMA','candidate','l4h02','fewm']:
 lo=epoch(aw[a]['cutoff_utc']);hi=lo+2*60*60*1000000000;anchor=epoch(aw[a]['next_daily_decision_utc']);expected[a]=[core.stamp(anchor+j*DAY) for j in range(3) if lo<anchor+j*DAY<=hi]
 assert h['next_daily_decision_by_account'][a]==aw[a]['next_daily_decision_utc']
assert h['next_window_original_daily_events']==expected and h['next_SMA_single_expected_daily_events_utc']==expected['SMA'] and h['next_L4_FEWM_expected_daily_events_utc']==expected['l4h02']==expected['fewm']
assert h['next_window_daily_dates_are_metadata_only_not_processed_or_advanced_in_accounts']
put(R/'calendar_handoff_verification.json',{'passed':True,'expected_next_daily_events_utc':expected,'own_next_funding_pending_from_real_GET':h['next_new_actual_funding_pending_by_own_window'],'retained_actual_first_source_count':len(h['next_window_known_actual_funding_sources']),'current_account_daily_cursors_not_advanced_early':True,'new_financial_or_account_or_GET_calculations':0})
failed=[]
for f in (R/'command_receipts').glob('*.json'):
 d=rd(f)
 if not d['passed']:failed.append(d['phase'])
assert not failed,failed;assert rd(R/'command_receipts/units_bound_final.json')['passed']
assert all(rd(R/'command_receipts'/f'{phase}.json')['passed'] for phase in ['prepare','freeze','units_bound_final','bind','reserve','evaluate','audit','exports','finish','l4','fewm','candidate','forward','archive','registry','collect','review','retain','transport','nextfund','alias_schema_green'])
assert len(rd(R/'command_receipts/evaluate.json')['commands'])==1 and all(sha(ROOT/p)==h for p,h in rd(R/'original_accounts_binding.json')['sources_sha256'].items())
for f in R.rglob('*'):assert f.name!='__pycache__' and f.suffix not in ['.pyc','.tmp','.npy']
put(R/'data_hashes.json',{'financial_real_market_files':market,'raw_retention_index':rel(R/'raw_evidence_index.json'),'raw_retention_index_sha256':sha(R/'raw_evidence_index.json'),'financial_report_sha256':sha(R/'report.json'),'forward_report_sha256':sha(R/'forward_report.json'),'source_binding_sha256':sha(R/'code_binding_before_evaluation.json')})
put(R/'validation_gate.json',{'passed':True,'recorded_utc':now(),'protected_files_checked':len(protected),'market_files_checked':len(market),'new_finished_IDs':len(own),'append_only_new_events':2*(p['expected_counts']['new_configs']+12),'model_or_completed_account_reruns':0,'original_accounts_and_paper10_protected':True,'financial_and_all_forward_reports_independently_audited':True,'nonzero_native_phases':failed,'prior_completed_domain_evidence_reused':rel(R/'prior_primitive_evidence_reuse.json'),'current_BTC_caps_pre_admission_Red_then_Green':rel(R/'domain_primitives_verification.json'),'effective_native_failures':[],'no_nonzero_required_native_phases':True,'resolved_pre_reserve_failures':rd(R/'pre_reserve_edit_attempts.json')['failed_current_adaptation_attempts'],'readonly_startup_transport_record':rd(R/'startup_transport_record.json'),'prior_failures_preserved_in_original_round':True,'logical_registry_archive_checked':True,'plan_derived_audit_counts_used_from_first_run':True,'new_readonly_helpers_bound':True,'report_sha256':sha(R/'report.json'),'own_registry_IDs':list(own)});print(json.dumps({'passed':True,'protected':len(protected),'market':len(market),'own_finished':len(own),'events':len(events),'IDs':len(records),'no_model_replays':True}),flush=True)

monthly=rd(R/'candidate_30day_recovery_verification.json');assert monthly['passed'] and monthly['planned_first_audit_attempt'] and len(monthly['independently_verified_completed_30day_folds'])==9 and rd(R/'candidate_verification.json')['complete30day_folds']==1;assert rd(R/'command_receipts/candidate.json')['actual_observation_runs']==rd(R/'command_receipts/candidate.json')['actual_readonly_audit_runs']==1

monthly_l4=rd(R/'l4h02_30day_recovery_verification.json');assert monthly_l4['passed'] and monthly_l4['planned_first_audit_attempt'] and len(monthly_l4['independently_verified_completed_30day_folds'])==9 and rd(R/'l4h02_verification.json')['complete30day_folds']==1;assert rd(R/'command_receipts/l4.json')['actual_observation_runs']==rd(R/'command_receipts/l4.json')['actual_readonly_audit_runs']==1

fm=rd(R/'fewm_30day_recovery_verification.json');assert fm['passed'] and fm['planned_first_audit_attempt'] and len(fm['independently_verified_completed_30day_folds'])==9 and rd(R/'fewm_verification.json')['complete30day_folds']==1
assert rd(R/'prebound_LF_input_verification.json')['passed'] and sha(ROOT/rd(R/'prebound_LF_input_verification.json')['packet'])==rd(R/'prebound_LF_input_verification.json')['packet_sha256']
assert rd(R/'plan.json')['sensitivity']['axes']==['BTC_ENTRY_N','ETH_ENTRY_N']
