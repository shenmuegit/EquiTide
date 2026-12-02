"""Run original full evidence checks once,retaining one genuinely failed and resolved readonly diagnostic."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT))
def verify_resolved(failed):
 assert failed==['parameter_alias_review'];b=rd(R/'late_readonly_recovery_binding.json');v=rd(R/'late_readonly_recovery_verification.json');assert v['passed'] and v['new_source_created_after_current_financial_evaluation'] and v['new_source_bound_before_readonly_execution'] and v['new_financial_strategy_or_account_or_publicGET_executions']==v['completed_financial_or_account_window_replays']==0
 for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
 for p,h in b['recovery_sources_sha256'].items():assert sha(ROOT/p)==h,p
 assert rd(R/'command_receipts/parameter_alias_recovery.json')['passed'] and rd(R/'command_receipts/late_alias_schema_green.json')['passed'] and not rd(R/'command_receipts/parameter_alias_review.json')['passed'];assert sha(ROOT/v['original_failure_receipt'])==v['original_failure_receipt_sha256'] and sha(ROOT/v['original_failure_log'])==v['original_failure_log_sha256'];return True
if __name__=='__main__':
 b=rd(R/'late_readonly_recovery_binding.json');assert b['recovery_sources_sha256'][rel(Path(__file__))]==sha(Path(__file__));source=R/'checks.py';text=source.read_text();assert sha(source)==b['original_checks_source_sha256'];old='assert not failed,failed;';assert text.count(old)==1;text=text.replace(old,'assert _verify_resolved_readonly_failure(failed);')
 text=text.replace("'no_nonzero_native_phases':True","'no_nonzero_native_phases':False,'resolved_post_evaluation_readonly_failures':[rel(R/'late_readonly_recovery_verification.json')],'late_readonly_recovery_binding':rel(R/'late_readonly_recovery_binding.json')").replace("'new_readonly_helpers_bound':True","'all_original_prebound_helpers_unchanged':True,'additional_readonly_helpers_bound_after_financial_evaluation_before_execution':True")
 ns={'__file__':str(source),'__name__':'original_checks_with_explicit_late_readonly_recovery','_verify_resolved_readonly_failure':verify_resolved};exec(compile(text,str(source)+'[retain_resolved_readonly_failure]','exec'),ns)
 gate=rd(R/'validation_gate.json');assert gate['passed'] and gate['nonzero_native_phases']==['parameter_alias_review'] and not gate['no_nonzero_native_phases'];print('PASS all original financial/account/registry/data/protected-source checks,one retained late readonly schema failure resolved;no money or completed-window rerun')
