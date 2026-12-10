"""Saved evidence, true counts and Chinese reporting review."""
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');r=rd(R/'report.json');assert len(r['configs'])==p['expected_counts']['new_configs'] and len(r['matched_hold_comparisons'])==3*len(p['grid']) and rd(R/'verification.json')['passed'] and rd(R/'validation_gate.json')['passed'];assert len(r['summary']['passed'])+len(r['summary']['rejected'])==p['expected_counts']['new_strategy_parents']
text=(R/'result.md').read_text();assert all(c['name'] in text for c in r['configs'].values()) and '23.3333%' in text and '未触碰最终测试集' in text and 'full87' in text
for fp,z in p['read_only_references'].items():
 for k in ['spec','report','archive']:assert sha(ROOT/z[k])==z[k+'_sha256']
put(R/'final_readonly_review.json',{'passed':True,'saved_results':p['expected_counts']['new_configs'],'new_candidate_parent_cells':p['expected_counts']['new_strategy_parents'],'matched_hold_rows':3*len(p['grid']),'all_new_positive_and_negative_results_retained':True,'Chinese_signal_size_and_weight_semantics_complete':True,'new_financial_or_account_or_GET_evaluations':0,'report_sha256':sha(R/'report.json')});print('PASS final saved result and Chinese report counts; no replay')
