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
 m=re.search(r'ROC(\d+)H([0-9.]+)',text);assert m is not None and int(m[1])==5 and float(m[2])==.02,text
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
assert len(parent_params)==6
tree=ast.parse((R/'exports.py').read_text());calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='suptitle'];assert len(calls)==1
expression=calls[0].args[0];assert all(isinstance(n.func,ast.Name) and n.func.id=='str' for n in ast.walk(expression) if isinstance(n,ast.Call))
ethq=rd(ROOT/p['read_only_references'][p['baseline_native_fingerprint']]['spec'])['parameters'];title=eval(compile(ast.Expression(expression),'<actual chart description only>','eval'),{'__builtins__':{},'ethq':ethq,'p':p,'str':str});validate(title)
assert '.0175/.0275/.0375' in title and 'Raw [1,1],capital3750+15000' in title
put(R/'metadata_label_verification.json',{'passed':True,'recorded_utc':now(),'before_any_current_reserve_or_outcome':True,'source':rel(Path(__file__)),'source_sha256':sha(Path(__file__)),'actual_prior_erratum_fixtures_rejected':old_rejected,'current_actual_ETH_source_parameters':eth,'current_parent_ETH_parameters':parent_params,'current_aggregate_plan_and_spec_descriptions_match_actual_ETH':True,'actual_renderer_title_expression_checked_without_plot_or_model_execution':True,'current_renderer_source':rel(R/'exports.py'),'current_renderer_source_sha256':sha(R/'exports.py'),'current_actual_title':title,'financial_or_account_or_publicGET_evaluations':0})
print('PASS prior4 real bad labels rejected;current3 ETH/sixparents/aggregateplan/spec/actual renderer metadata agree ROC5 H.02 before reserve;0 money/account/GET')
