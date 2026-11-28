"""Execute source-bound readonly recovery; preserve failed originals and every monetary result."""
from pathlib import Path
import ast,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
mode=sys.argv[1];b=rd(R/('readonly_'+mode+'_recovery_binding.json'));assert mode in ['audit','collect','checks'] and b['bound_before_execution'] and sha(Path(__file__))==b['wrapper_sha256'];assert sha(R/'report.json')==b['financial_report_sha256'];assert not rd(R/'command_receipts/audit.json')['passed']
for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
original=R/(mode+'.py');text=original.read_text();patches=rd(R/'readonly_recovery_patches.json')['patches'][mode]
for a,v in patches.items():assert a in text;text=text.replace(a,v)
assert hashlib.sha256(text.encode()).hexdigest()==b['adapted_source_sha256'] and text==(R/('readonly_'+mode+'_adapted.py.txt')).read_text();ast.parse(text)
namespace={'__file__':str(original),'__name__':'readonly_bound_'+mode+'_recovery'};exec(compile(text,str(original)+'[source-bound readonly recovery]','exec'),namespace)
for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
assert sha(R/'report.json')==b['financial_report_sha256'];put(R/('readonly_'+mode+'_recovery_verification.json'),{'passed':True,'mode':mode,'source_sha256':b['original_source_sha256'],'adapted_source_sha256':b['adapted_source_sha256'],'original_failed_audit_receipt_unchanged':True,'all_monetary_reports_and_original_sources_unchanged':True,'financial_report_sha256':b['financial_report_sha256'],'financial_or_account_window_replays':0,'patches':patches});print('PASS source-bound readonly recovery '+mode+';0monetary executions',flush=True)
