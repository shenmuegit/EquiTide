"""Actual cached-graph definitions,whole-dollar alignment and chronology engineering checks only."""
from common import *
import numpy as np
from portfolio import sum_aligned_full_banks
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');refs=p['read_only_references']
assert p['expected_counts']['new_native']==0 and p['expected_counts']['new_parents']==len(batch)>0
for row in batch:
 sp=rd(ROOT/row['spec']);assert reg.fingerprint(sp)==row['fingerprint'] and sp['kind']=='combination' and [c['weight']for c in sp['components']]==[1,1];B,E=[rd(ROOT/refs[c['fingerprint']]['spec'])['parameters']for c in sp['components']]
 assert B['entry_volatility_window_days']==row['W'] and B['exit_buffer_fraction']==.0075 and E['trend_lookback_days']==row['K'];assert[B['initial_capital_usdt'],E['initial_capital_usdt']]==[3750,15000]and[B['fixed_entry_notional_usdt'],E['fixed_entry_notional_usdt']]==[875,3500]and sp['parameters']['actual_native_quantity_and_impact_reused']
fixed=rd(R/'source_copy_inventory.json')['nine_monetary_modules_byte_exact'];assert len(fixed)==9 and all(sha(R/n)==h for n,h in fixed.items());axis=np.array([10,20,30]);v=sum_aligned_full_banks([np.array([3750.,3800.,3900.]),np.array([15000.,14000.,15200.])],[axis,axis]);assert np.array_equal(v,[18750.,17800.,19100.]);bad=False
try:sum_aligned_full_banks([[3750,3800,3900],[15000,14000,15200]],[axis,np.array([10,30,20])])
except AssertionError:bad=True
assert bad;binding=rd(R/'original_accounts_binding.json');assert all(sha(ROOT/k)==h for k,h in binding['sources_sha256'].items());put(R/'signal_primitive_verification.json',{'passed':True,'engineering_only_no_market_backtests_or_account_calls':True,'all9_monetary_modules_byte_exact':True,'raw_bank_weights':[1,1],'synthetic_unscaled_dollar_sum_exact':True,'misaligned_axes_rejected':True,'original_account_sources_unchanged':True});print('PASS actual cached bank specs,raw1/1 dollar sum and misaligned-axis rejection;all accounts blocked/unadvanced')
