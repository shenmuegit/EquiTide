"""Actual diagnostic AST on BTC/ETH fixtures and protected completed BTC16/13 ledgers;no model/account/GET calls."""
import ast,copy,gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());source=R/'readonly_older_grid_path_review.py';prior=ROOT/'research/experiments/20261201T145248Z/readonly_older_grid_path_review.py'
def expr(path):
 ns=[n.value for n in ast.walk(ast.parse(path.read_text())) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='check' for t in n.targets)];assert len(ns)==1;return compile(ast.Expression(ns[0]),str(path)+'[actual diagnostic expression]','eval')
new=expr(source);old=expr(prior);ledger=lambda policy:{'decisions':[{'desired_direction':1,'policy_audit':policy}],'trades':[],'funding_events':[],'state_segments':[],'terminal_state':{}}
for asset,key in [('BTC','observed_sample_logvol'),('ETH','slow_mean_exact')]:
 x=ledger({key:1});y=ledger({key:2});ns={'x':x,'y':y,'c':{'asset':asset},'k':'1'};got=eval(new,ns);assert got['desired_direction_changes']==0 and got['changed_BTC_observed_sample_logvol_values']==(1 if asset=='BTC' else None) and got['changed_EWM_mean_values']==(1 if asset=='ETH' else None)
 if asset=='BTC':
  try:eval(old,ns)
  except KeyError as e:assert e.args==('slow_mean_exact',)
  else:raise AssertionError('Prior BTC schema negative control unexpectedly passed')
 # A missing required own-asset field must still fail rather than silently count None.
 bad={'x':copy.deepcopy(x),'y':copy.deepcopy(y),'c':{'asset':asset},'k':'1'};bad['x']['decisions'][0]['policy_audit']={}
 try:eval(new,bad)
 except KeyError as e:assert e.args==(key,)
 else:raise AssertionError('Missing own schema field was silently accepted')
P=ROOT/'research/experiments/20261201T145248Z';r=rd(P/'report.json');a=next(z for z in r['configs'].values() if z['scope']=='native' and z['W']==16);o=rd(P/'older_grid_path_review.json');match=next(z for z in o['rows'] if z['fingerprint']==a['fingerprint'])['prior_matches'][0];pa,pb=ROOT/a['archive'],ROOT/match['archive'];assert sha(pa)==a['archive_sha256'] and sha(pb)==match['archive_sha256'];A=json.loads(gzip.decompress(pa.read_bytes()));B=json.loads(gzip.decompress(pb.read_bytes()));rows=[]
for k in ['1','2','3']:
 x,y=A['scenes'][k],B['scenes'][k];z=eval(new,{'x':x,'y':y,'c':{'asset':'BTC'},'k':k});assert z['desired_direction_changes']==0 and z['changed_BTC_observed_sample_logvol_values']==391 and z['changed_EWM_mean_values'] is None and all(z[f] for f in ['same_trade_ledger','same_funding_ledger','same_state_segments','same_terminal_state']);rows.append(z)
put(R/'saved_path_schema_verification.json',{'passed':True,'current_source':rel(source),'current_source_sha256':sha(source),'negative_control_source':rel(prior),'negative_control_source_sha256':sha(prior),'synthetic_BTC_ETH_and_missing_own_field_cases_checked':True,'prior_BTC_schema_KeyError_reproduced':True,'actual_protected_completed_BTC16_13_ledger_rows':rows,'saved_inputs_sha256':{rel(pa):sha(pa),rel(pb):sha(pb)},'before_any_current_reserve':True,'new_financial_or_account_or_publicGET_evaluations':0});print('PASS actual diagnostic AST BTC/ETH/missing-fields/priornegativecontrol/protected BTC16/13savedledgers;0financial/account/GET calls')
