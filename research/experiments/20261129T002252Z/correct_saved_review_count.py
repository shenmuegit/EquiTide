"""Correct one derived metadata count; preserve bound source and first raw output."""
import copy,hashlib,json
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
b=rd(R/'saved_review_count_correction_binding.json');assert b['bound_before_readonly_execution'] and sha(Path(__file__))==b['source_sha256'];assert not (R/'saved_review_count_erratum_verification.json').exists()
for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
canonical=R/'saved_result_review.json';assert sha(canonical)==b['first_derived_metadata_sha256'];original=rd(canonical);raw=rd(ROOT/b['original_metadata_copy']);assert original==raw and original['new_definitions']==4
report=rd(R/'report.json');batch=rd(R/'batch.json');expected=len(report['configs']);assert expected==len(batch)==rd(R/'plan.json')['expected_counts']['new_configs']==2
assert sha(R/'report.json')==b['financial_report_sha256'] and sha(R/'forward_report.json')==b['SMA_report_sha256'];corrected=copy.deepcopy(original);corrected['new_definitions']=expected
only=copy.deepcopy(corrected);only['new_definitions']=original['new_definitions'];assert only==original
before=sha(R/'result.md');put(canonical,corrected);text=(R/'result.md').read_text();text+='\n只读辅助计数勘误：saved_review.py原绑定源码及首次原始JSON保留，原new_definitions硬编码4与实际2不符；saved_result_review.json现仅将该字段按report.configs、batch及冻结expected_counts更正为2，其余字段不变。金融/SMA报告、登记与净值未改，未重跑模型或账户。证据见saved_review_count_erratum_verification.json。\n';(R/'result.md').write_text(text)
for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
assert rd(canonical)['new_definitions']==expected and sha(R/'report.json')==b['financial_report_sha256'] and sha(R/'forward_report.json')==b['SMA_report_sha256']
put(R/'saved_review_count_erratum_verification.json',{'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'bound_source_sha256':b['source_sha256'],'first_saved_review_native_exit_code':0,'root_cause':'Auxiliary JSON and stdout retained a literal4 when the actual batch changed to2; original report and Chinese table were already correct.','original_bound_formatter':rel(R/'saved_review.py'),'original_bound_formatter_sha256':sha(R/'saved_review.py'),'original_metadata_copy':b['original_metadata_copy'],'original_metadata_sha256':b['first_derived_metadata_sha256'],'canonical_corrected_metadata':rel(canonical),'canonical_corrected_metadata_sha256':sha(canonical),'only_metadata_field_changed':'new_definitions','old_value':4,'new_value':expected,'all_other_summary_fields_unchanged':True,'financial_report_sha256_unchanged':b['financial_report_sha256'],'SMA_report_sha256_unchanged':b['SMA_report_sha256'],'result_note_before_sha256':before,'result_note_after_sha256':sha(R/'result.md'),'new_financial_strategy_or_account_window_executions':0})
print(json.dumps({'passed':True,'derived_count_before':4,'derived_count_corrected':expected,'first_output_preserved':True,'all_other_fields_and_financial_reports_unchanged':True,'new_financial_evaluations':0}),flush=True)
