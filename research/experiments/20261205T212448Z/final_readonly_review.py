"""Final saved evidence and Chinese rendering check; no financial/account/GET execution."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');r=rd(R/'report.json');assert len(r['configs'])==22 and len(r['matched_hold_comparisons'])==27 and rd(R/'verification.json')['passed'] and rd(R/'validation_gate.json')['passed']
assert len(r['summary']['passed'])+len(r['summary']['rejected'])==7
text=(R/'result.md').read_text();assert '实际入场金额' in text and '固定 BTC 确认5日' in text and all(c['name'] in text for c in r['configs'].values());assert '13.333%..40%' in text
for fp,z in p['read_only_references'].items():
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256']
put(R/'final_readonly_review.json',{'passed':True,'saved_results':22,'new_candidate_parent_cells':7,'matched_hold_rows':27,'all_new_results_positive_or_negative_retained':True,'Chinese_size_semantics_complete':True,'new_financial_or_account_or_GET_evaluations':0,'report_sha256':sha(R/'report.json')})
print('PASS final saved actual-size evidence and Chinese rendering; no replay')
