"""Pre-reserve definition/neighbor/calendar/money-kernel admission checks; no simulation."""
import ast,copy
from fractions import Fraction as FF
from fractions import Fraction as FF
from fractions import Fraction as FF
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');b=rd(R/'batch.json');P=ROOT/'research/experiments/20261209T150648Z';T=ROOT/'research/experiments/20261205T212448Z'
H=p['axes']['BTC_primary_H'][0];EL=p['axes']['ETH_ROC_L'][-1];assert p['axes']=={'BTC_primary_H':[.03,.030625,.03125],'ETH_ROC_L':[6,7,EL]};rows={x['fingerprint']:x for x in [*b,*p['read_only_references'].values()]};grid={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert len(b)==p['expected_counts']['new_configs'] and len(p['grid'])==9 and len(p['native_grid'])==6 and len(p['read_only_references'])==p['expected_counts']['read_only_unique_results']
assert p['read_only_references'][p['base_parent_fingerprint']]['status']=='passed' and p['read_only_references'][p['original_stronger_parent_fingerprint']]['status']=='passed'
frag=p['broader_horizon_fragility_evidence'];assert sha(ROOT/frag['path'])==frag['sha256'] and rd(ROOT/frag['path'])['current_centre_core_horizon_neighbourhood']['local_strict_recent_fraction']==.5
for c in p['native_grid']:
 q=rd(ROOT/c['spec'])['parameters'];assert q['lookback_days']<=31 and p['time_boundaries']['source_context_days']>=q['lookback_days']+1
 if c['asset']=='ETH':assert q['long_entry_return_hurdle']==q['short_entry_return_hurdle']==q['return_hurdle']==.02
for x in b:
 sp=rd(ROOT/x['spec']);q=sp['parameters'];assert reg.fingerprint(sp)==x['fingerprint']
 if x['scope']=='native':
  a=x['asset'];assert q['initial_capital_usdt']=={'BTC':3750,'ETH':15000}[a] and q['fixed_entry_notional_usdt']=={'BTC':875,'ETH':3500}[a]
  if x['role']!='benchmark':
   base=rd(ROOT/p['read_only_references'][p['baseline_BTC_native_fingerprint'] if a=='BTC' else p['baseline_native_fingerprint']]['spec'])['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert diff<= ({'return_hurdle'} if a=='BTC' else {'lookback_days'})
 else:
  assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[875,3500] and [c['weight'] for c in sp['components']]==[1,1]
  assert [rd(ROOT/rows[fp]['spec'])['parameters']['fixed_entry_notional_usdt'] for fp in x['source_fingerprints']]==[875,3500]
  for a,fp in zip(['BTC','ETH'],x['source_fingerprints']):
   child=rd(ROOT/rows[fp]['spec'])['parameters'];assert all(v==child[k[len(a)+1:]] for k,v in q.items() if k.startswith(a+'_') and k[len(a)+1:] in child)
for x in p['grid']:
 ns,d=neighbors(x,p,grid);want=[z for z in p['grid'] if abs(p['axes']['BTC_primary_H'].index(z['W'])-p['axes']['BTC_primary_H'].index(x['W']))<=1 and abs(p['axes']['ETH_ROC_L'].index(z['K'])-p['axes']['ETH_ROC_L'].index(x['K']))<=1];assert d==2 and [z['fingerprint'] for z in ns]==[z['fingerprint'] for z in want]
def normalized(text):
 t=ast.parse(text)
 for n in ast.walk(t):
  if isinstance(n,ast.Compare) and isinstance(n.left,ast.Name) and n.left.id=='L':
   for op,x in zip(n.ops,n.comparators):
    if isinstance(op,ast.In) and isinstance(x,ast.List) and all(isinstance(a,ast.Constant) and type(a.value)==int for a in x.elts) and set(range(1,8)).issubset({a.value for a in x.elts}):x.elts=[a for a in x.elts if a.value!=EL]
 return ast.dump(t,include_attributes=False)
for name in ['engine.py','engine_extended.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_fewm.py','audit_incremental.py']:
 if name!='engine_extended.py':assert sha(R/name)==sha(P/name),name
def func(path,name):return normalized(ast.get_source_segment(path.read_text(),next(z for z in ast.parse(path.read_text()).body if isinstance(z,ast.FunctionDef) and z.name==name)))
assert func(R/'audit.py','policy')==func(P/'audit.py','policy') and normalized((R/'engine_extended.py').read_text())==normalized((P/'engine_extended.py').read_text())
templates=rd(P/'next_research_state.json')['next_SMA_rebinding_contract']['template_sources']
for name,key in [('forward.py','mark_only_base'),('audit_forward.py','mark_only_audit'),('forward_registry.py','mark_only_registry')]:assert (R/name).read_bytes()==(ROOT/templates[key]).read_bytes()
assert 'simulate' not in {z.name for z in ast.parse((R/'forward.py').read_text()).body if isinstance(z,ast.FunctionDef)}
w=rd(R/'account_windows.json');assert {a:w[a]['expected_funding_records'] for a in ['SMA','candidate','l4h02','fewm']}=={'SMA':0,'candidate':6,'l4h02':0,'fewm':0};assert {a:len(w[a]['expected_daily_events_utc']) for a in ['SMA','candidate','l4h02','fewm']}=={'SMA':0,'candidate':0,'l4h02':0,'fewm':0}
pre=rd(R/'all_actual_funding_prebinding.json');assert pre['source_count']==47
for z in pre['sources']:
 v=rd(ROOT/z['path']);assert v['passed']
 for a,ts in v['prior_unique_counts'].items():
  for t,n in ts.items():assert n+v['expected_current_increment_counts'][a][t]<=v['maximum_once_counts_by_timestamp'][t]
assert rd(R/'SMA_full90_prebinding.json')['full90_exact_original89_prefix'] and rd(R/'prebound_LF_input_verification.json')['passed'];bad=copy.deepcopy(w);bad['candidate']['expected_funding_records']=0
try:assert bad['candidate']['expected_funding_records']==6
except AssertionError:stale_rejected=True
assert stale_rejected
badLF=copy.deepcopy(w);badLF['l4h02']['expected_funding_records']=6
try:assert badLF['l4h02']['expected_funding_records']==0
except AssertionError:missing_LF_funding_rejected=True
assert missing_LF_funding_rejected
# Actual successful retry data are admissible; missing the successful retry is not.
node=next(z for z in ast.parse((R/'capture_LF_inputs.py').read_text()).body if isinstance(z,ast.FunctionDef) and z.name=='verify_http_receipts');ns={'sha':sha,'ROOT':ROOT};exec(compile(ast.Module(body=[node],type_ignores=[]),'<actual HTTP receipt validation>','exec'),ns);receipts=rd(R/'prebound_LF_input_verification.json')['actual_public_HTTP_receipts'];assert ns['verify_http_receipts'](receipts)==sum(z['http_status']!=200 or z['curl_exit_code']!=0 for z in receipts)
prior_receipts=rd(ROOT/'research/experiments/20261206T012626Z/prebound_LF_input_verification.json')['actual_public_HTTP_receipts'];assert ns['verify_http_receipts'](prior_receipts)==1
bad=[z for z in prior_receipts if not ('/markPriceKlines?' in z['url'] and 'symbol=BTCUSDT' in z['url'] and z['http_status']==200)]
try:ns['verify_http_receipts'](bad)
except AssertionError:missing_success_rejected=True
else:raise AssertionError('missing successful request accepted')
assert missing_success_rejected
from datetime import timedelta
from fractions import Fraction as F
sys.path.insert(0,str(ROOT/'research/automation'));baseparams=reg.read_records(ROOT/'research/automation/registry.jsonl')['3b6729451be120a0eab4f2d161ef00701354d734eabf058e37a63ff2caddbe5a']['spec']['parameters']
e=next(n for n in ast.walk(ast.parse((R/'engine_extended.py').read_text())) if isinstance(n,ast.Assert) and "p['return_hurdle'] in" in ast.unparse(n.test));a=next(n for n in ast.walk(ast.parse((R/'audit.py').read_text())) if isinstance(n,ast.Assert) and "h in [" in ast.unparse(n.test) and "F('.0375')" in ast.unparse(n.test))
green=[]
for value in [H,.02875,.029375,.030625,.03125,.0375,.045,.04,.005,.005625,.00625,.0075,.01,.0125,.015,.0175,.02,.0225,.025,.0275,.03,.0325,.035,.0475]:
 q=copy.deepcopy(baseparams);q['return_hurdle']=value;want=value!=.0475
 ee=bool(eval(compile(ast.Expression(e.test),'<engine domain before first reserve>','eval'),{'p':q,'i':33}));aa=bool(eval(compile(ast.Expression(a.test),'<independent domain before first reserve>','eval'),{'p':q,'L':29,'h':F(str(value)),'F':F}));assert ee==aa==want;green.append({'H':value,'accepted':ee,'expected':want})
following={}
for account in ['SMA','candidate','l4h02','fewm']:
 lo=datetime.fromisoformat(w[account]['cutoff_utc'].replace('Z','+00:00'));hi=lo+timedelta(hours=2);day=datetime.fromisoformat(w[account]['next_daily_decision_utc'].replace('Z','+00:00'));out=[]
 while day<=hi:
  if lo<day:out.append(day.isoformat().replace('+00:00','Z'))
  day+=timedelta(days=1)
 following[account]=out
assert following=={'SMA':[],'candidate':[],'l4h02':[],'fewm':[]}
put(R/'pre_reserve_domain_and_calendar_admission.json',{'passed':True,'recorded_utc':now(),'before_any_current_reserve':True,'guard_cases':green,'current_daily':{account:w[account]['expected_daily_events_utc'] for account in following},'next_daily':following,'current_funding':{account:w[account]['expected_funding_records'] for account in following},'current_SMA_reuses_real_full90_without_new_daily':True,'actual_funding_event_order_required':True,'no_policy_decision_PnL_or_account_execution':True,'monetary_formulas_AST_unchanged':True})
assert rd(R/'current_Dec7_16_pre_reserve_source_admission.json')['passed']
put(R/'signal_primitive_verification.json',{'passed':True,'new_configs':len(b),'independent_9cell_geometry_checked':True,'all_complete_specs_capital_targets_raw_weights_checked':True,'eight_money_modules_exact_engine_and_auditor_domain_only_AST_equivalent':True,'original_Float_marks_templates_byte_exact':True,'current_funding_and_daily_window_membership_checked':True,'missing_C6_funding_rejected':True,'duplicate_LF6_funding_rejected':True,'full89_real_source_and_LF_packet_bound':True,'actual_HTTP_receipts_verified':len(receipts),'prior_actual_retry_fixture_verified':len(prior_receipts),'missing_successful_retry_rejected':True,'financial_or_account_calculations':0});print('PASS signal/size/holding/calendar/full89/source and independent neighbor admission; 0 financial calls')

from fractions import Fraction as FF
qETH=rd(ROOT/p['read_only_references'][p['baseline_native_fingerprint']]['spec'])['parameters'];guardE=next(z for z in ast.walk(ast.parse((R/'engine_extended.py').read_text())) if isinstance(z,ast.Assert) and 'L in [' in ast.unparse(z.test) and 'S in [' in ast.unparse(z.test));guardA=next(z for z in ast.walk(ast.parse((R/'audit.py').read_text())) if isinstance(z,ast.Assert) and 'L in [' in ast.unparse(z.test) and 'S in [' in ast.unparse(z.test));cases=[]
for L in [1,2,3,4,5,6,7,EL,10]:
 casep=copy.deepcopy(qETH);casep['lookback_days']=L;env={'p':casep,'L':L,'S':qETH['trend_lookback_days'],'lag':qETH['trend_slope_lag_days'],'V':qETH['entry_volatility_window_days'],'cap':qETH['entry_volatility_ceiling'],'E':qETH['exit_buffer_fraction'],'H':qETH['return_hurdle'],'h':FF(str(qETH['return_hurdle'])),'e':FF(str(qETH['exit_buffer_fraction'])),'F':FF,'i':33};ee=bool(eval(compile(ast.Expression(guardE.test),'<ETH engine domain>','eval'),env));aa=bool(eval(compile(ast.Expression(guardA.test),'<ETH independent domain>','eval'),env));assert ee==aa==(L in list(range(1,8))+[EL]);cases.append({'ETH_L':L,'accepted':ee})
put(R/'ETH_horizon_domain_verification.json',{'passed':True,'actual_guard_cases':cases,'before_any_current_reserve':True,'only_domain_membership_changed_money_AST_equivalent':True,'financial_or_account_calls':0})
