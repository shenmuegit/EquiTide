"""Validate full current confirmation-axis rules and preserved historical parent metadata."""
import gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');rows=[]
for z in p['native_grid']:
 q=rd(ROOT/z['spec'])['parameters']
 if z['asset']=='BTC':assert q['entry_volatility_window_days']==10 and q['entry_volatility_ceiling']==.0275 and q['entry_directional_confirmation_lookback_days']==5 and q['entry_directional_confirmation_hurdle']==z['W'] and q['fixed_entry_notional_usdt']==1000 and q['initial_capital_usdt']==3750
 else:assert q['trend_lookback_days']==z['K'] and q['trend_window_days']==z['K'] and q['trend_decay_numerator']==z['K']-1 and q['trend_decay_denominator']==z['K']+1
 rows.append(z['fingerprint'])
refs={z['fingerprint']:z for z in [*rd(R/'batch.json'),*p['read_only_references'].values()]};legacy=[]
for z in p['grid']:
 sp=rd(ROOT/z['spec']);q=sp['parameters'];fps=[c['fingerprint'] for c in sp['components']];btc,eth=[rd(ROOT/refs[fp]['spec'])['parameters'] for fp in fps]
 assert btc['entry_volatility_window_days']==10 and btc['entry_volatility_ceiling']==.0275 and btc['entry_directional_confirmation_lookback_days']==5 and btc['entry_directional_confirmation_hurdle']==z['W'] and eth['trend_lookback_days']==z['K'] and [c['weight'] for c in sp['components']]==[1,1] and q['component_capitals_usdt']==[3750,15000] and q['component_initial_entry_notionals_usdt']==[1000,4000]
 expected={'BTC_entry_volatility_window_days':10,'BTC_entry_volatility_ceiling':.0275,'BTC_entry_directional_confirmation_hurdle':z['W'],'ETH_trend_lookback_days':z['K']};missing=[k for k in expected if k not in q]
 if missing:assert z['readonly'] and z['fingerprint']=='7fc833127158c4a3bb8c598fbe74614a706870039d2b3ad44ef82bd5e7c5a92f' and missing==['BTC_entry_directional_confirmation_hurdle']
 diff={k:{'redundant_parent_value':q[k],'actual_child_value':v} for k,v in expected.items() if k in q and q[k]!=v}
 if diff:
  assert z['readonly'] and z['fingerprint']=='7fc833127158c4a3bb8c598fbe74614a706870039d2b3ad44ef82bd5e7c5a92f' and diff=={'BTC_entry_volatility_ceiling':{'redundant_parent_value':.04,'actual_child_value':.0275}}
  arc=json.loads(gzip.decompress((ROOT/z['archive']).read_bytes()));assert all(sc['source_fingerprints']==fps for sc in arc['scenes'].values());legacy.append({'fingerprint':z['fingerprint'],'spec':z['spec'],'spec_sha256':sha(ROOT/z['spec']),'archive_sha256':sha(ROOT/z['archive']),'differences':diff,'missing_redundant_fields_with_authoritative_child_values':{k:expected[k] for k in missing},'actual_source_fingerprints_verified_allcosts':fps,'old_spec_report_status_kept_byteexact':True})
assert len(legacy)==1 and rd(R/'next_direction_predeclaration.json')['ordered_definition_only_priorities'][0]['BTC_values']==p['axes']['BTC_CONFIRM_HURDLE']
put(R/'axis_unit_verification.json',{'passed':True,'before_any_reserve':True,'native_complete_parameters_verified':len(rows),'parent_complete_parameters_verified':len(p['grid']),'W_is_5day_confirmation_hurdle_not_volatility_ceiling':True,'legacy_readonly_redundant_parent_metadata_discrepancies':legacy,'actual_child_parameters_and_saved_source_fingerprints_authoritative':True,'raw_weights_unmodified':True,'financial_or_account_evaluations':0});print('PASS actual confirmation hurdles,fixedVW10cap.0275,ETHderivedEWM,raw1_1andhistoricalcaperratum preserved')
