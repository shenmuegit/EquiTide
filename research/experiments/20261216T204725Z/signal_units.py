"""Reused-bank graph and chronological alignment engineering checks;no native financial simulation."""
from common import *
import numpy as np
from portfolio import sum_aligned_full_banks
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');batch=rd(R/'batch.json');assert p['axes']['BTC_ENTRY_VOL_WINDOWS']==[8,10,12] and len(p['axes']['ETH_TREND_WINDOWS'])==3 and 16 in p['axes']['ETH_TREND_WINDOWS'];assert p['expected_counts']['new_native']==0 and p['expected_counts']['new_parents']==len(batch) and len(batch)>0 and all(z['scope']=='parent'for z in batch);rows=p['read_only_references']
for z in batch:
 sp=rd(ROOT/z['spec']);assert reg.fingerprint(sp)==z['fingerprint'];q=sp['parameters'];assert [c['weight']for c in sp['components']]==[1,1] and [c['fingerprint']for c in sp['components']]==z['source_fingerprints'];B,E=[rd(ROOT/rows[c['fingerprint']]['spec'])['parameters']for c in sp['components']];assert B['exit_buffer_fraction']==.0075 and B['entry_volatility_window_days']==z['W'] and E['trend_lookback_days']==z['K'];assert [B['initial_capital_usdt'],E['initial_capital_usdt']]==[3750,15000]and[B['fixed_entry_notional_usdt'],E['fixed_entry_notional_usdt']]==[875,3500];assert q['actual_native_quantity_and_impact_reused']
fixed=rd(R/'source_copy_inventory.json')['nine_monetary_modules_byte_exact'];assert len(fixed)==9 and all(sha(R/n)==h for n,h in fixed.items())
axis=np.array([10,20,30],dtype=np.int64);actual=sum_aligned_full_banks([np.array([3750.,3800.,3900.]),np.array([15000.,14000.,15200.])],[axis,axis]);assert np.array_equal(actual,[18750.,17800.,19100.]);rejected=False
try:sum_aligned_full_banks([[3750,3800,3900],[15000,14000,15200]],[axis,np.array([10,30,20])])
except AssertionError:rejected=True
assert rejected;assert rd(R/'prebound_LF_input_verification.json')['passed'] and rd(R/'prebound_candidate_input_verification.json')['passed'];assert rd(R/'SMA_full97_prebinding.json')['passed'];assert rd(R/'all_actual_funding_prebinding.json')['source_count']==67
put(R/'signal_primitive_verification.json',{'passed':True,'recorded_utc':now(),'all_six_new_graphs_use_actual_old_banks':True,'native_bank_resimulations':0,'raw_bank_weights':[1,1],'synthetic_initial_dollar_NAV':18750,'synthetic_unscaled_pointwise_sum_exact':True,'misaligned_synthetic_axes_rejected':True,'all9_monetary_modules_byte_exact':True,'engineering_only_no_actual_market_backtests_or_account_calls':True});print('PASS actual-bank specs/raw1,1,unscaled dollar sum,misaligned-axis rejection and67 first sources;0 native simulations')
