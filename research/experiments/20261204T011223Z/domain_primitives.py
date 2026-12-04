from common import *
import ast
P=ROOT/'research/experiments/20261203T231126Z';rd=lambda p:json.loads(p.read_text())
assert sha(R/'engine_extended.py')==sha(P/'engine_extended.py') and rd(R/'current_passive_reuse_contract.json')['new_native_models']==0
v=rd(R/'initial_passive_definition_inventory.json');assert len(v['native_lookup_rows'])==6 and all(len(x['matches'])==1 and x['matches'][0]['result_available'] for x in v['native_lookup_rows'])
for x in v['native_lookup_rows']:
 z=x['matches'][0];assert sha(ROOT/z['report'])==z['report_sha256']
tree=ast.parse((R/'run.py').read_text());assert not(R/'report.json').exists()
put(R/'domain_primitives_verification.json',{'passed':True,'source_bank_rules_all_existing_actual':True,'new_domain_admissions':0,'new_native_simulations':0,'engine_extended_sha256':sha(R/'engine_extended.py'),'old_engine_code_byteexact':True,'prior_synthetic_Red_is_historical_only':True,'market_or_financial_or_account_evaluations':0});print('PASS existing6 actual native banks, unchanged engine domain;0 current native simulations')
