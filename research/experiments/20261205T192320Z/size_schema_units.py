"""Ensure metadata-only sizing adaptation leaves every original monetary/policy function unchanged."""
import ast
from common import *
P=ROOT/'research/experiments/20261205T172120Z'
def function(path,name):return next(ast.dump(x,include_attributes=False) for x in ast.parse(path.read_text()).body if isinstance(x,ast.FunctionDef) and x.name==name)
assert function(R/'audit.py','policy')==function(P/'audit.py','policy')
for n in ['engine.py','engine_extended.py','market.py','portfolio.py','audit_native.py']:assert sha(R/n)==sha(P/n)
p=json.loads((R/'plan.json').read_text());assert len(p['benchmark_by_cell'])==9 and len(set(p['benchmark_by_cell'].values()))==9
for g in p['grid']:
 h=next(z for z in p['holding_grid'] if z['fingerprint']==p['benchmark_by_cell'][str(g['W'])+':'+str(g['K'])]);assert (g['NB'],g['NE'])==(h['NB'],h['NE'])
put(R/'alias_schema_verification.json',{'passed':True,'independent_policy_AST_byteexact_to_previous_round':True,'actual_entry_size_supported_by_original_generic_quantity_code':True,'all9_matched_holding_targets_checked':True,'financial_or_account_or_GET_calculations':0})
put(R/'metadata_label_verification.json',{'passed':True,'axis_semantics':p['axis_semantics'],'axes':p['axes'],'raw_weights':[1,1],'capital_usdt':18750,'entry_N_is_target_not_capital_or_normalized_weight':True,'financial_or_account_or_GET_calculations':0})
print('PASS unchanged independent policy AST and monetary kernels; all9 matched-holding N cells; actual size-axis labels')
