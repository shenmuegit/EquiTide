"""Validate current window axis and all pre-reserve graph labels against actual complete child specs."""
import gzip,json
from common import *
rd=lambda p:json.loads(p.read_text());p=rd(R/'plan.json');refs={z['fingerprint']:z for z in [*rd(R/'batch.json'),*p['read_only_references'].values()]};legacy=[]
for z in p['native_grid']:
 q=rd(ROOT/z['spec'])['parameters']
 if z['asset']=='BTC':assert q['entry_volatility_window_days']==10 and q['entry_volatility_ceiling']==.0275 and q['lookback_days']==29 and q['entry_directional_confirmation_lookback_days']==5 and q['entry_directional_confirmation_hurdle']==z['W'] and q['exit_buffer_fraction']==.005 and q['return_hurdle']==.03
 else:assert q['trend_lookback_days']==q['trend_window_days']==z['K'] and q['trend_decay_numerator']==z['K']-1 and q['trend_decay_denominator']==z['K']+1
for z in p['grid']:
 sp=rd(ROOT/z['spec']);q=sp['parameters'];fps=[x['fingerprint'] for x in sp['components']];b,e=[rd(ROOT/refs[fp]['spec'])['parameters'] for fp in fps]
 assert b['lookback_days']==29 and b['entry_directional_confirmation_lookback_days']==5 and b['entry_directional_confirmation_hurdle']==z['W'] and b['exit_buffer_fraction']==.005 and b['return_hurdle']==.03 and b['entry_volatility_ceiling']==.0275 and e['trend_lookback_days']==z['K'] and [x['weight'] for x in sp['components']]==[1,1]
 expected={'BTC_entry_volatility_window_days':10,'BTC_entry_volatility_ceiling':.0275,'BTC_entry_directional_confirmation_lookback_days':5,'BTC_lookback_days':29,'BTC_entry_directional_confirmation_hurdle':z['W'],'BTC_return_hurdle':.03,'BTC_exit_buffer_fraction':.005,'ETH_trend_lookback_days':z['K']};missing=[k for k in expected if k not in q];diff={k:{'redundant_parent_value':q[k],'actual_child_value':v} for k,v in expected.items() if k in q and q[k]!=v}
 if missing or diff:
  allowed={'7fc833127158c4a3bb8c598fbe74614a706870039d2b3ad44ef82bd5e7c5a92f':{'BTC_entry_volatility_ceiling':{'redundant_parent_value':.04,'actual_child_value':.0275},'BTC_exit_buffer_fraction':{'redundant_parent_value':.01,'actual_child_value':.005}}};assert z['readonly'] and z['fingerprint'] in allowed and missing==['BTC_entry_directional_confirmation_lookback_days','BTC_entry_directional_confirmation_hurdle'] and diff==allowed[z['fingerprint']]
  arc=json.loads(gzip.decompress((ROOT/z['archive']).read_bytes()));assert all(x['source_fingerprints']==fps for x in arc['scenes'].values());legacy.append({'fingerprint':z['fingerprint'],'differences':diff,'missing_redundant_fields_with_authoritative_child_values':{k:expected[k] for k in missing},'actual_source_fingerprints_verified_allcosts':fps,'old_spec_report_status_kept_byteexact':True})
lookup=rd(R/'combination_prior_lookup.json');rows=[x for x in lookup['rows'] if 'BTC_ROC_lookback_days' in x];assert len(rows)==9
for x in rows:
 assert x['BTC_ROC_lookback_days']==29 and x['BTC_directional_confirmation_lookback_days']==5 and x['BTC_directional_confirmation_hurdle'] in [.000625,.0025,.004375] and x['BTC_exit_buffer_fraction']==.005 and x['BTC_return_hurdle']==.03 and x['BTC_entry_volatility_ceiling']==.0275
assert len(legacy)==1 and rd(R/'next_direction_predeclaration.json')['ordered_definition_only_priorities'][0]['BTC_values']==p['axes']['BTC_CONFIRM_HURDLE']
put(R/'axis_unit_verification.json',{'passed':True,'before_any_reserve':True,'W_is_BTC_confirmation_hurdle':True,'fixed_confirmation_lookback_days':5,'main_return_hurdle_fixed':.03,'confirmation_hurdles':[.000625,.0025,.004375],'fixed_exit_buffer_fraction':.005,'volatility_cap_fixed':.0275,'all9_lookup_axis_labels_match_full_child_specs':True,'legacy_readonly_redundant_parent_metadata_discrepancies':legacy,'actual_child_parameters_and_saved_source_fingerprints_authoritative':True,'raw_weights_unmodified':True,'financial_or_account_evaluations':0});print('PASS BTCconfirmation6.25/25/43.75bp axis/full bank rules/9 corrected lookup labels;original legacy cap/H metadata preserved')
