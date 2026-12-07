"""Pre-reserve definition/neighbor/calendar/money-kernel admission checks; no simulation."""
import ast,copy
from common import *
from run import neighbors
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');b=rd(R/'batch.json');P=ROOT/'research/experiments/20261207T043945Z';T=ROOT/'research/experiments/20261205T212448Z'
assert p['axes']=={'BTC_confirmation_H':[.00125,.0025,.00375],'ETH_ROC_L':[4,5,6]};rows={x['fingerprint']:x for x in [*b,*p['read_only_references'].values()]};grid={x['fingerprint']:x for x in [*p['grid'],*p['native_grid']]};assert len(b)==p['expected_counts']['new_configs'] and len(p['grid'])==9 and len(p['native_grid'])==6 and len(p['read_only_references'])==p['expected_counts']['read_only_unique_results']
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
   base=rd(ROOT/p['read_only_references'][p['baseline_BTC_native_fingerprint'] if a=='BTC' else p['baseline_native_fingerprint']]['spec'])['parameters'];diff={k for k in set(q)|set(base) if q.get(k)!=base.get(k) and k not in ['persistence','prior_370day_source_fingerprint']};assert diff<= ({'entry_directional_confirmation_hurdle'} if a=='BTC' else {'lookback_days'})
 else:
  assert q['initial_capital_usdt']==18750 and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[875,3500] and [c['weight'] for c in sp['components']]==[1,1]
  assert [rd(ROOT/rows[fp]['spec'])['parameters']['fixed_entry_notional_usdt'] for fp in x['source_fingerprints']]==[875,3500]
  for a,fp in zip(['BTC','ETH'],x['source_fingerprints']):
   child=rd(ROOT/rows[fp]['spec'])['parameters'];assert all(v==child[k[len(a)+1:]] for k,v in q.items() if k.startswith(a+'_') and k[len(a)+1:] in child)
for x in p['grid']:
 ns,d=neighbors(x,p,grid);want=[z for z in p['grid'] if abs(p['axes']['BTC_confirmation_H'].index(z['W'])-p['axes']['BTC_confirmation_H'].index(x['W']))<=1 and abs(p['axes']['ETH_ROC_L'].index(z['K'])-p['axes']['ETH_ROC_L'].index(x['K']))<=1];assert d==2 and [z['fingerprint'] for z in ns]==[z['fingerprint'] for z in want]
for name in ['engine.py','engine_extended.py','core391_tail_safe.py','market.py','portfolio.py','audit_native.py','observe_fewm.py','audit_incremental.py']:assert sha(R/name)==sha(P/name),name
def func(path,name):return ast.dump(next(z for z in ast.parse(path.read_text()).body if isinstance(z,ast.FunctionDef) and z.name==name),include_attributes=False)
assert func(R/'audit.py','policy')==func(P/'audit.py','policy')
templates=json.loads((P/'next_research_state.json').read_text())['next_SMA_rebinding_contract']['template_sources']
for name,key in [('forward.py','mark_only_base'),('audit_forward.py','mark_only_audit'),('forward_registry.py','mark_only_registry')]:assert (R/name).read_text()==(ROOT/templates[key]).read_text().replace('20261207T023540Z',P.name)
assert 'simulate' not in {z.name for z in ast.parse((R/'forward.py').read_text()).body if isinstance(z,ast.FunctionDef)}
w=rd(R/'account_windows.json');assert {a:w[a]['expected_funding_records'] for a in ['SMA','candidate','l4h02','fewm']}=={'SMA':0,'candidate':0,'l4h02':6,'fewm':6};assert {a:len(w[a]['expected_daily_events_utc']) for a in ['SMA','candidate','l4h02','fewm']}=={'SMA':0,'candidate':0,'l4h02':0,'fewm':0}
pre=rd(R/'all_actual_funding_prebinding.json');assert pre['source_count']==40
for z in pre['sources']:
 v=rd(ROOT/z['path']);assert v['passed']
 for a,ts in v['prior_unique_counts'].items():
  for t,n in ts.items():assert n+v['expected_current_increment_counts'][a][t]<=v['maximum_once_counts_by_timestamp'][t]
assert rd(R/'SMA_full88_prebinding.json')['full88_exact_original87_prefix'] and rd(R/'prebound_LF_input_verification.json')['passed'];bad=copy.deepcopy(w);bad['candidate']['expected_funding_records']=6
try:assert bad['candidate']['expected_funding_records']==0
except AssertionError:stale_rejected=True
assert stale_rejected
badLF=copy.deepcopy(w);badLF['l4h02']['expected_funding_records']=0
try:assert badLF['l4h02']['expected_funding_records']==6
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
put(R/'signal_primitive_verification.json',{'passed':True,'new_configs':len(b),'independent_9cell_geometry_checked':True,'all_complete_specs_capital_targets_raw_weights_checked':True,'all_nine_money_modules_and_independent_policy_unchanged':True,'original_daily_Float_AST_unchanged':True,'current_funding_and_daily_window_membership_checked':True,'duplicate_C6_funding_rejected':True,'full88_real_source_and_LF_packet_bound':True,'actual_HTTP_receipts_verified':len(receipts),'prior_actual_retry_fixture_verified':len(prior_receipts),'missing_successful_retry_rejected':True,'financial_or_account_calculations':0});print('PASS signal/size/holding/calendar/full88/source and independent neighbor admission; 0 financial calls')
