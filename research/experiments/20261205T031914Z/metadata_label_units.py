"""Before reserve, reject actual prior bad descriptions and verify current descriptions against reused ETH parameters."""
import ast,re
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261202T065759Z'
assert not (R/'report.json').exists() and not (R/'reserve_batches').exists()
p=rd(R/'plan.json');eth=[]
for row in p['native_grid']:
 if row['asset']=='ETH':
  q=rd(ROOT/row['spec'])['parameters'];assert q['lookback_days']==5 and q['return_hurdle']==.02
  eth.append({'fingerprint':row['fingerprint'],'spec':row['spec'],'spec_sha256':sha(ROOT/row['spec']),'lookback_days':q['lookback_days'],'return_hurdle':q['return_hurdle']})
assert len(eth)==3
def validate(text):
 scope=text.split('\nETH ',1)[1] if '\nETH ' in text else text; m=re.search(r'ROC(\d+)H([0-9.]+)',scope);assert m is not None and int(m[1])==5 and float(m[2])==.02,text
old_rejected=[]
for name in ['plan.json','spec.json']:
 old=rd(P/name);current=rd(R/name)
 for field in ['axis_semantics','grid_index_semantics']:
  try:validate(old[field]['K'])
  except AssertionError:old_rejected.append({'path':rel(P/name),'sha256':sha(P/name),'json_pointer':'/'+field+'/K','expected_prior_fixture_rejection':True})
  else:raise AssertionError('The preserved real prior bad fixture was not rejected')
  validate(current[field]['K'])
assert len(old_rejected)==4 and rd(P/'visual_QA_initial_header_failure.json')['passed'] is False
parent_params=[]
for row in p['grid']:
 if not row['readonly']:
  q=rd(ROOT/row['spec'])['parameters'];assert q['ETH_return_hurdle']==.02 and q['ETH_lookback_days']==5
  parent_params.append({'fingerprint':row['fingerprint'],'spec_sha256':sha(ROOT/row['spec']),'ETH_lookback_days':5,'ETH_return_hurdle':.02})
assert len(parent_params)==p['expected_counts']['new_parents']==2
tree=ast.parse((R/'exports.py').read_text());calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='suptitle'];assert len(calls)==1
expression=calls[0].args[0];assert all(isinstance(n.func,ast.Name) and n.func.id=='str' for n in ast.walk(expression) if isinstance(n,ast.Call))
# Import the renderer's real namespace; do not supply the metadata reader's missing names.
namespace={'__name__':'actual_renderer_imports_metadata_only'}
imports=[n for n in tree.body if isinstance(n,(ast.Import,ast.ImportFrom))]
exec(compile(ast.Module(body=imports,type_ignores=[]),'<actual renderer imports>','exec'),namespace)
namespace['p']=p
assignments=[n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(z,ast.Name) and z.id=='ethq' for z in n.targets)]
assert len(assignments)==1
expr=compile(ast.Expression(assignments[0].value),'<actual renderer metadata reader RHS>','eval')
ethq=eval(expr,namespace)
prior_renderer=ROOT/'research/experiments/20261202T085856Z/exports.py'
prior_tree=ast.parse(prior_renderer.read_text());bad=[n for n in prior_tree.body if isinstance(n,ast.Assign) and any(isinstance(z,ast.Name) and z.id=='ethq' for z in n.targets)]
assert len(bad)==1 and 'rd' not in namespace
try:eval(compile(ast.Expression(bad[0].value),'<preserved prior actual undefined reader fixture>','eval'),namespace)
except NameError as error:assert error.name=='rd';prior_reader_error={'fixture':rel(prior_renderer),'sha256':sha(prior_renderer),'error_type':'NameError','missing_name':error.name,'actual_prior_failed_receipt':rel(ROOT/'research/experiments/20261202T085856Z/command_receipts/exports.json')}
else:raise AssertionError('actual prior missing-reader fixture must fail')
assert ethq['lookback_days']==5 and ethq['return_hurdle']==.02
title=eval(compile(ast.Expression(expression),'<actual chart description only>','eval'),{'__builtins__':{},'ethq':ethq,'p':p,'str':str});validate(title)
try:validate(title.replace('ROC5H.02','ROC4H.02'))
except AssertionError:pass
else:raise AssertionError('wrong ETH header not rejected independently of BTC header')
assert '/'.join(format(v,'g').lstrip('0') for v in p['axes']['BTC_CONFIRM_HURDLE']) in title and 'Raw [1,1],capital3750+15000' in title
# Verify the renderer's actual B/E assignments resolve preserved parent metadata from complete children.
specs={fp:rd(ROOT/z['spec']) for fp,z in p['read_only_references'].items()};specs.update({z['fingerprint']:rd(ROOT/z['spec']) for z in rd(R/'batch.json')})
assignments_BE=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ['B','E'] for t in n.targets)];assert len(assignments_BE)==2
for cell in p['grid']:
 sp=specs[cell['fingerprint']];ns={'sp':sp,'q':sp['parameters'],'c':cell,'metadata_by_fp':specs};exec(compile(ast.Module(body=assignments_BE,type_ignores=[]),'<actual renderer child metadata>','exec'),ns);assert ns['B']['lookback_days']==29 and ns['B']['entry_directional_confirmation_hurdle']==cell['W'] and ns['B']['exit_buffer_fraction']==.005 and ns['B']['return_hurdle']==.03 and ns['B']['entry_directional_confirmation_lookback_days']==5 and ns['B']['entry_volatility_ceiling']==.0275 and ns['E']['trend_lookback_days']==cell['K']
legacy_sp=specs['7fc833127158c4a3bb8c598fbe74614a706870039d2b3ad44ef82bd5e7c5a92f'];assert legacy_sp['parameters']['BTC_entry_volatility_ceiling']==.04 and specs[legacy_sp['components'][0]['fingerprint']]['parameters']['entry_volatility_ceiling']==.0275
# Check actual financial comparison dictionary labels against both varied and fixed child parameters.
review_tree=ast.parse((R/'review_joint_economics.py').read_text());fn=next(x for x in review_tree.body if isinstance(x,ast.FunctionDef) and x.name=='compare');assign=next(x for x in ast.walk(fn) if isinstance(x,ast.Assign) and isinstance(x.value,ast.Dict));select={'BTC_confirmation_hurdle_fraction','BTC_return_hurdle'};actual=ast.Dict(keys=[k for k in assign.value.keys if isinstance(k,ast.Constant) and k.value in select],values=[v for k,v in zip(assign.value.keys,assign.value.values) if isinstance(k,ast.Constant) and k.value in select]);assert len(actual.keys)==2
for cell in p['grid']:
 got=eval(compile(ast.fix_missing_locations(ast.Expression(actual)),'<actual comparison metadata>','eval'),{'c':cell});assert got=={'BTC_confirmation_hurdle_fraction':cell['W'],'BTC_return_hurdle':.03}
put(R/'metadata_label_verification.json',{'passed':True,'recorded_utc':now(),'before_any_current_reserve_or_outcome':True,'source':rel(Path(__file__)),'source_sha256':sha(Path(__file__)),'actual_prior_erratum_fixtures_rejected':old_rejected,'current_actual_ETH_source_parameters':eth,'current_parent_ETH_parameters':parent_params,'current_aggregate_plan_and_spec_descriptions_match_actual_ETH':True,'actual_renderer_title_expression_checked_without_plot_or_model_execution':True,'current_renderer_source':rel(R/'exports.py'),'current_renderer_source_sha256':sha(R/'exports.py'),'current_actual_title':title,'actual_metadata_reader_RHS_executed_in_renderer_import_namespace':True,'prior_real_undefined_metadata_reader_rejected':prior_reader_error,'all9_renderer_actual_child_metadata_expressions_verified':True,'original_legacy_redundant_cap_preserved_but_not_used_as_actual_export_parameter':True,'financial_or_account_or_publicGET_evaluations':0})
print('PASS prior4 real bad labels rejected;current3 ETH/twoparents/aggregateplan/spec/actual renderer metadata agree ROC5 H.02 before reserve;0 money/account/GET')

assert '2 new graphs,7 old cells' in (R/'exports.py').read_text() and rd(R/'plan.json')['expected_counts']['new_parents']==2 and rd(R/'plan.json')['expected_counts']['read_only_existing_grid_points']==7
print('PASS actual image-header counts2new7old equal frozen graph inventory before reserve')
