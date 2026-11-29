"""Check source18 own-window uniqueness and newreal81 daily provenance before reserve."""
from common import *
p=json.loads((R/'plan.json').read_text());w=json.loads((R/'account_windows.json').read_text());a=['SMA','candidate','l4h02','fewm'];assert {x:len(w[x]['expected_daily_events_utc']) for x in a}=={'SMA':1,'candidate':1,'l4h02':0,'fewm':0};assert {x:w[x]['expected_funding_records'] for x in a}=={'SMA':0,'candidate':6,'l4h02':0,'fewm':0}
f=json.loads((R/'all_actual_funding_prebinding.json').read_text());assert f['source_count']==18
for item in f['sources']:
 q=json.loads((ROOT/item['path']).read_text());assert q['passed'] and sha(ROOT/item['path'])==item['sha256']
 for name,ts in q['prior_unique_counts'].items():
  for t,prior in ts.items():
   inc=q['expected_current_increment_counts'][name][t];assert prior+inc==6 and inc==(6 if t=='1795910400000000000' and name=='candidate' else 0)
full=json.loads((R/'SMA_full81_prebinding.json').read_text());assert full['passed'] and full['current_original_daily_event_count']==1 and full['full81_exact_original80_prefix'] and sha(ROOT/full['authority'])==full['sha256']
for n in ['engine.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_l4h02.py','observe_fewm.py','audit_incremental.py']:assert sha(R/n)==sha(ROOT/'research/experiments/20261129T182805Z'/n)
put(R/'boundary_unit_verification.json',{'passed':True,'all18_firstsources_exact_prior_plus_own_increment6':True,'source18_current_C6_LF0_daily_C1_LF0':True,'newreal81_old80strictprefix':True,'eight_original_sources_byteexact':True,'no_financial_or_account_evaluations':True});print('PASS18sources/newreal81/frozenkernels/UTCboundaries')
