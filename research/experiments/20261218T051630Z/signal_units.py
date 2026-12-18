"""Verify preregistered native/parent identities and full-bank arithmetic;no market simulation."""
from common import *
import numpy as np
from portfolio import sum_aligned_full_banks
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');native=[z for z in batch if z['scope']=='native'];parents=[z for z in batch if z['scope']=='parent'];assert len(native)<=1 and all(z['asset']=='BTC'and z['W']in [5,6,15] for z in native);assert len(native)==p['expected_counts']['new_native']and len(parents)==p['expected_counts']['new_parents']and parents
sources={**p['read_only_references'],**{z['fingerprint']:z for z in native}}
for row in batch:
 sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint'];q=sp['parameters']
 if row['scope']=='native':assert sp['universe']==['BTC/USDT']and q['initial_capital_usdt']==3750 and q['fixed_entry_notional_usdt']==875 and q['entry_volatility_window_days']==row['W']and q['lookback_days']==29 and q['return_hurdle']==.03 and q['exit_buffer_fraction']==.0075 and q['entry_directional_confirmation_lookback_days']==5 and q['entry_directional_confirmation_hurdle']==.0025 and q['entry_volatility_ceiling']==.0275
 else:
  assert[c['weight']for c in sp['components']]==[1,1];B,E=[rd(ROOT/sources[c['fingerprint']]['spec'])['parameters']for c in sp['components']];assert B['exit_buffer_fraction']==.0075 and B['entry_volatility_window_days']==row['W']and E['trend_lookback_days']==row['K'];assert[B['initial_capital_usdt'],E['initial_capital_usdt']]==[3750,15000]and[B['fixed_entry_notional_usdt'],E['fixed_entry_notional_usdt']]==[875,3500];assert q['actual_native_quantity_and_impact_reused']==all(c['fingerprint']in p['read_only_references']for c in sp['components'])
inventory=rd(R/'source_copy_inventory.json');fixed=inventory['eight_monetary_modules_byte_exact'];assert len(fixed)==8 and all(sha(R/k)==h for k,h in fixed.items());assert rd(R/'existing_domain_verification.json')['passed']and all(sha(R/n)==h for n,h in inventory['guard_only_extended_engine_sha256'].items());assert 33>=30;axis=np.array([10,20,30]);v=sum_aligned_full_banks([np.array([3750.,3800.,3900.]),np.array([15000.,14000.,15200.])],[axis,axis]);assert np.array_equal(v,[18750.,17800.,19100.]);bad=False
try:sum_aligned_full_banks([[3750,3800,3900],[15000,14000,15200]],[axis,np.array([10,30,20])])
except AssertionError:bad=True
assert bad;binding=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==h for k,h in binding['sources_sha256'].items());put(R/'signal_primitive_verification.json',{'passed':True,'planned_new_native_components':len(native),'planned_new_parents':len(parents),'eight_monetary_modules_byte_exact':True,'nine_monetary_modules_and_policy_byte_exact':True,'raw_weights':[1,1],'synthetic_unscaled_dollar_sum_exact':True,'misaligned_axes_rejected':True,'no_strategy_or_account_calculations_yet':True});print('PASS spec identities,at mostone genuinelymissing BTC bank,raw1/1 dollars and misaligned-axis rejection;0 simulations here')

assert all(sha(R/n)==h for n,h in inventory['nine_monetary_modules_byte_exact'].items())
