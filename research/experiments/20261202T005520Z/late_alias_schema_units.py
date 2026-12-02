"""Read-only regression for actual saved-ledger comparison schemas;synthetic BTC/ETH,0 finance/account calls."""
import ast,copy,json,sys,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent;ROOT=R.parents[2];source=Path(sys.argv[1]);fixed='--fixed' in sys.argv;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def fixture(asset):
 field='observed_sample_logvol' if asset=='BTC' else 'slow_mean_exact';values=[.02,.03] if asset=='BTC' else ['1/2','2/3'];a={'decisions':[{'desired_direction':d,'policy_audit':{field:v}} for d,v in zip([1,-1],values)],'trades':['same'],'funding_events':['same'],'state_segments':['same'],'terminal_state':{'cash':'100'}};b=copy.deepcopy(a);b['decisions'][1]['desired_direction']=0;b['decisions'][1]['policy_audit'][field]=.031 if asset=='BTC' else '3/4';p={'entry_volatility_window_days':10,'entry_volatility_ceiling':.0325} if asset=='BTC' else {'trend_window_days':16};q=copy.deepcopy(p)
 if asset=='BTC':q['entry_volatility_ceiling']=.03125
 return a,b,p,q
nodes=ast.parse(source.read_text()).body
if not fixed:
 costs=[n for n in ast.walk(ast.Module(body=nodes,type_ignores=[])) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and isinstance(n.value.func.value,ast.Name) and n.value.func.value.id=='costs' and n.value.func.attr=='append'];assert len(costs)==1;windows=[n for n in ast.walk(ast.Module(body=nodes,type_ignores=[])) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.slice,ast.Constant) and t.slice.value=='actual_native_parameter_windows' for t in n.targets)];assert len(windows)==1;errors=[]
 for asset in ['BTC','ETH']:
  a,b,p,q=fixture(asset);ns={'a':a,'b':b,'k':'1','new':{'spec':{'parameters':p}},'old':{'spec':{'parameters':q}}}
  for label,node in [('policy',costs[0].value.args[0]),('window',windows[0].value)]:
   try:eval(compile(ast.Expression(node),'<actual original alias AST>','eval'),ns)
   except KeyError as e:errors.append({'asset':asset,'part':label,'missing_key':e.args[0]})
 print(json.dumps({'original_schema_errors':errors,'source_sha256':sha(source),'financial_or_account_calls':0}),flush=True);assert not errors,'BTC_ALIAS_SCHEMA_REQUIRES_ASSET_SPECIFIC_POLICY_AND_WINDOW_FIELDS: '+repr(errors)
else:
 functions=[n for n in nodes if isinstance(n,ast.FunctionDef) and n.name in ['_policy_checks','_native_parameter_metadata']];assert len(functions)==2;ns={};exec(compile(ast.Module(body=functions,type_ignores=[]),'<actual fixed readonly functions>','exec'),ns);rows=[]
 for asset in ['BTC','ETH']:
  a,b,p,q=fixture(asset);z=ns['_policy_checks'](asset,a,b,'1');meta=ns['_native_parameter_metadata'](asset,p,q);assert z['desired_direction_changes']==1 and all(z[k] for k in ['same_complete_trade_ledger','same_complete_funding_ledger','same_state_segments','same_terminal_state'])
  if asset=='BTC':assert z['different_actual_BTC_sample_logvol_values']==1 and z['different_actual_EWM_mean_values'] is None and meta['actual_native_parameter_windows']==[10,10] and meta['actual_native_entry_volatility_caps']==[.0325,.03125]
  else:assert z['different_actual_EWM_mean_values']==1 and z['different_actual_BTC_sample_logvol_values'] is None and meta['actual_native_parameter_windows']==[16,16]
  bad=copy.deepcopy(a);bad['decisions'][0]['policy_audit']={}
  try:ns['_policy_checks'](asset,bad,b,'1')
  except KeyError:pass
  else:raise AssertionError('missing policy field must fail,not default to zero')
  rows.append({'asset':asset,'comparison':z,'parameters':meta,'missing_required_field_rejected':True})
 try:ns['_policy_checks']('UNKNOWN',*fixture('BTC')[:2],'1')
 except AssertionError:pass
 else:raise AssertionError('unsupported asset accepted')
 out={'passed':True,'synthetic_only':True,'rows':rows,'unsupported_asset_rejected':True,'source':str(source.relative_to(ROOT)),'source_sha256':sha(source),'test_source_sha256':sha(Path(__file__)),'financial_or_account_or_publicGET_calls':0};(R/'late_alias_schema_verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('PASS actual readonly BTC/ETH schema functions,strict missing fields andunsupportedasset;0 finance/accounts/GET')
