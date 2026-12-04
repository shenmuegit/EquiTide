"""Validate current window axis and all pre-reserve graph labels against actual complete child specs."""
import gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');refs={z['fingerprint']:z for z in [*rd(R/'batch.json'),*p['read_only_references'].values()]};legacy=[]
for z in p['native_grid']:
 q=rd(ROOT/z['spec'])['parameters']
 if z['asset']=='BTC':assert q['entry_volatility_window_days']==10 and q['entry_volatility_ceiling']==.0275 and q['entry_directional_confirmation_lookback_days']==z['W'] and q['entry_directional_confirmation_hurdle']==.0025
 else:assert q['exit_buffer_fraction']==z['K'] and q['trend_lookback_days']==q['trend_window_days']==16 and q['trend_decay_numerator']==15 and q['trend_decay_denominator']==17
for z in p['grid']:
 sp=rd(ROOT/z['spec']);q=sp['parameters'];fps=[x['fingerprint'] for x in sp['components']];b,e=[rd(ROOT/refs[fp]['spec'])['parameters'] for fp in fps]
 assert b['entry_directional_confirmation_lookback_days']==z['W'] and b['entry_directional_confirmation_hurdle']==.0025 and b['entry_volatility_ceiling']==.0275 and e['exit_buffer_fraction']==z['K'] and e['trend_lookback_days']==16 and [x['weight'] for x in sp['components']]==[1,1]
 expected={'BTC_entry_volatility_window_days':10,'BTC_entry_volatility_ceiling':.0275,'BTC_entry_directional_confirmation_lookback_days':z['W'],'BTC_entry_directional_confirmation_hurdle':.0025,'ETH_trend_lookback_days':16,'ETH_exit_buffer_fraction':z['K']};missing=[k for k in expected if k not in q];diff={k:{'redundant_parent_value':q[k],'actual_child_value':v} for k,v in expected.items() if k in q and q[k]!=v}
 if missing or diff:
  legacy_fps={'91c100e62d1954fab0cfee7da25035c3e3fe546735481b9906a03a9c7ad75919':.00625,'7fc833127158c4a3bb8c598fbe74614a706870039d2b3ad44ef82bd5e7c5a92f':.0075,'7d306ed8d0c1dd98d7cf1f669438dc5253b0fd0190e1295347a9fa136c7682b6':.00875};allowed={'BTC_entry_volatility_ceiling':{'redundant_parent_value':.04,'actual_child_value':.0275}}
  if z['K']!=.0075:allowed['ETH_exit_buffer_fraction']={'redundant_parent_value':.0075,'actual_child_value':z['K']}
  assert z['readonly'] and legacy_fps.get(z['fingerprint'])==z['K'] and missing==['BTC_entry_directional_confirmation_lookback_days','BTC_entry_directional_confirmation_hurdle'] and diff==allowed
  arc=json.loads(gzip.decompress((ROOT/z['archive']).read_bytes()));assert all(x['source_fingerprints']==fps for x in arc['scenes'].values());legacy.append({'fingerprint':z['fingerprint'],'differences':diff,'missing_redundant_fields_with_authoritative_child_values':{k:expected[k] for k in missing},'actual_source_fingerprints_verified_allcosts':fps,'old_spec_report_status_kept_byteexact':True})
lookup=rd(R/'combination_prior_lookup.json');rows=[x for x in lookup['rows'] if 'BTC_directional_confirmation_lookback_days' in x];assert len(rows)==9
for x in rows:
 assert x['BTC_directional_confirmation_lookback_days'] in [1,5,9] and x['BTC_directional_confirmation_hurdle']==.0025 and x['BTC_entry_volatility_ceiling']==.0275 and x['ETH_exit_buffer_fraction'] in [.00625,.0075,.00875] and x['ETH_EWM_trend_window_days']==16
assert len(legacy)==3 and rd(R/'next_direction_predeclaration.json')['ordered_definition_only_priorities'][0]['BTC_values']==p['axes']['BTC_CONFIRM_WINDOW']
put(R/'axis_unit_verification.json',{'passed':True,'before_any_reserve':True,'W_is_confirmation_lookback_days':True,'hurdle_fixed':.0025,'volatility_cap_fixed':.0275,'all9_lookup_axis_labels_match_full_child_specs':True,'legacy_readonly_redundant_parent_metadata_discrepancies':legacy,'actual_child_parameters_and_saved_source_fingerprints_authoritative':True,'raw_weights_unmodified':True,'financial_or_account_evaluations':0});print('PASS lookback1/5/9 axis/full bank rules/9 corrected lookup labels;original legacy cap/H metadata preserved')
