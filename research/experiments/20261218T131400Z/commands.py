"""Run native phases sequentially and retain every actual exit and output."""
import json,os,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;PY='/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python';phase=sys.argv[1];now=lambda:datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
jobs={'review':[['review_joint_economics.py']],'retain':[['retain_raw.py']],'nextfund':[['verify_next_funding_handoff.py']],'transport':[['transport_evidence.py']],'archive':[['archive_registry.py']],'units_retry':[['sizing_units.py'],['boundary_units.py']],'prepare':[['prepare.py']],'freeze':[['freeze_signal.py']],'units':[['parent_units.py'],['sizing_units.py'],['boundary_units.py']],'bind':[['definitions.py']],'reserve':[['run.py','reserve_batch']],'evaluate':[['run.py','evaluate']],'audit':[['audit.py']],'exports':[['exports.py']],'finish':[['run.py','finish_batch']],'l4':[['observe_l4h02.py'],['bind_l4h02_audit.py'],['audit_l4h02_30day_recovery.py']],'fewm':[['observe_fewm.py'],['bind_fewm_audit.py'],['audit_fewm_30day_recovery.py']],'candidate':[['observe_candidate.py'],['bind_candidate_audit.py'],['audit_candidate_30day_recovery.py']],'forward':[['forward_registry.py','reserve'],['forward.py'],['audit_forward.py'],['forward_registry.py','finish']],'registry':[['../../../checks/strategy_registry.py']],'collect':[['collect.py']],'checks':[['checks.py']],'monitor':[['../../monitor/snapshot.py'],['../../../checks/monitor_snapshot.py']]}
jobs['capture_inputs']=[['capture_LF_inputs.py']]
jobs['capture_inputs_resume']=[['capture_LF_inputs.py']]
jobs['final_review']=[['final_readonly_review.py']]
jobs['prepare_resume']=[['prepare.py']]
jobs['domain_green']=[['domain_primitives.py']]
jobs['alias_schema_green']=[['size_schema_units.py']]
jobs['final_handoff']=[['final_handoff_note.py']]
jobs['parameter_alias_review']=[['post_evaluation_parameter_path_alias.py']]
jobs['older_grid_paths']=[['readonly_older_grid_path_review.py']]
jobs['saved_sensitivity']=[['read_saved_sensitivity.py']]
jobs['calendar_green']=[['calendar_primitives.py']]
jobs['future_lookup']=[['future_definition_lookup.py']]
jobs['units_resume']=[['sizing_units.py'],['boundary_units.py'],['mark_units.py'],['saved_path_schema_units.py'],['axis_units.py']]
jobs['units_bound_final']=[['size_units.py'],['boundary_units.py'],['mark_units.py']]
jobs['units_bound_retry']=[['size_units.py'],['boundary_units.py'],['mark_units.py']]
jobs['units_bound']=[['size_units.py'],['boundary_units.py'],['mark_units.py']]
jobs['bootstrap']=[['bootstrap.py']]
jobs['signal_units']=[['signal_units.py']]
jobs['freeze_resume']=[['freeze_signal.py']]
jobs['inventory']=[['signal_inventory.py'],['holding_inventory.py']]
jobs['inventory_corrected']=jobs['inventory']
jobs['freeze_corrected']=jobs['freeze']
jobs['freeze_control_resolved']=jobs['freeze']
jobs['signal_units_corrected']=jobs['signal_units']
jobs['inventory_replanned']=jobs['inventory']
jobs['freeze_replanned']=jobs['freeze']
jobs['signal_units_replanned']=jobs['signal_units']
jobs['inventory']=[['signal_inventory.py']]
jobs['perp_sources']=[['complete_perp_sources.py.txt']]
jobs['perp_sources_resume']=[['complete_perp_sources.py.txt']]
jobs['perp_sources_verified']=[['complete_perp_sources.py.txt']]
jobs['block_accounts']=[['block_accounts.py.txt']]
jobs['carry_blocked']=[['carry_blocked_accounts.py.txt']]
jobs.update(admission_units=[['signal_units.py']],admission_bind=[['definitions.py']],admission_reserve=[['run.py','reserve_batch']],admission_evaluate=[['run.py','evaluate']])

jobs['forward_daily']=[['forward_registry.py','reserve'],['daily_units.py'],['forward.py','capture'],['forward.py','evaluate'],['audit_forward.py'],['forward_registry.py','finish']]
jobs['inventory_verified']=[['signal_inventory.py']]
if phase not in jobs:raise ValueError(phase)
folder=R/'command_receipts';folder.mkdir(exist_ok=True);dest=folder/(phase+'.json');assert not dest.exists();receipts=[]
for i,args in enumerate(jobs[phase]):
 cmd=[PY,'-B',str((R/args[0]).resolve()),*args[1:]];a=now();z=subprocess.run(cmd,cwd=ROOT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'},capture_output=True,text=True);log=folder/(phase+'_'+str(i)+'.log');log.write_text(z.stdout+z.stderr);row={'command':cmd,'cwd':str(ROOT),'started_utc':a,'finished_utc':now(),'exit_code':z.returncode,'log':str(log.relative_to(ROOT))};receipts.append(row);dest.write_text(json.dumps({'phase':phase,'commands':receipts,'passed':all(x['exit_code']==0 for x in receipts)},ensure_ascii=False,indent=2)+'\n');print(z.stdout+z.stderr,flush=True)
 if z.returncode:raise SystemExit(z.returncode)
if phase=='candidate':
 d=json.loads(dest.read_text());assert len(receipts)==3 and [Path(x['command'][-1]).name for x in receipts]==['observe_candidate.py','bind_candidate_audit.py','audit_candidate_30day_recovery.py'];d.update(actual_observation_runs=1,actual_readonly_audit_runs=1,counts_derived_from_actual_native_commands=True);dest.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');(folder/'candidate_audit.json').write_text(json.dumps({'phase':'candidate_audit','commands':[receipts[2]],'passed':True,'derived_from_existing_native_receipt':{'path':str(dest.relative_to(ROOT)),'command_index':2},'new_process_or_audit_executions':0},ensure_ascii=False,indent=2)+'\n')
if phase=='l4':
 d=json.loads(dest.read_text());assert len(receipts)==3;d.update(actual_observation_runs=1,actual_readonly_audit_runs=1,counts_derived_from_actual_native_commands=True);dest.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('PHASE_SUCCESS',phase,flush=True)
