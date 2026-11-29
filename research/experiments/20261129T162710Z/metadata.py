"""Refresh the definition-only 3x3 batch already predeclared by the previous round."""
import hashlib,itertools,json,sys
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;P=ROOT/'research/experiments/20261128T222156Z'
sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
declaration=rd(R/'next_direction_predeclaration.json');assert declaration['before_any_current_reserve_or_outcomes'] and not declaration['selection_uses_performance']
rs=reg.read_records(ROOT/'research/automation/registry.jsonl');inv=rd(R/'source_inventory.json')
def key(xs):
 totals={}
 for z in xs:totals[z['fingerprint']]=totals.get(z['fingerprint'],Decimal(0))+Decimal(str(z['weight']))
 return tuple(sorted(totals.items()))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and (z.get('result_available') or z['status']=='reserved'):index.setdefault(key(sp['components']),[]).append(fp)
def native(asset,axis,values):
 out={};base=inv['assets'][asset]['baseline_parameters']
 for value in values:
  choices=[z for z in inv['assets'][asset]['rows'] if z['parameters'].get(axis)==value and all(z['parameters'].get(k)==base.get(k) for k in set(z['parameters'])|set(base) if k not in {axis,'persistence','prior_370day_source_fingerprint'})];assert len(choices)==1
  z=choices[0];assert sha(ROOT/z['report'])==z['report_sha256'];out[value]=z['fingerprint']
 return out
attempts=[];selected=None
for preset in declaration['ordered_definition_only_priorities']:
 axis=preset['BTC_axis'];values=preset['BTC_values'];ETHaxis=preset['ETH_axis'];Ks=preset['ETH_values'];BTC=native('BTC',axis,values);ETH=native('ETH',ETHaxis,Ks);rows=[]
 for w,k in itertools.product(values,Ks):rows.append({'W':w,'K':k,'BTC':BTC[w],'ETH':ETH[k],'matches':index.get(key([{'fingerprint':BTC[w],'weight':1},{'fingerprint':ETH[k],'weight':1}]),[])})
 z={'axis':axis,'values':values,'BTC':BTC,'ETH':ETH,'BTC_default':preset['BTC_default'],'ETH_default':preset['ETH_default'],'ETH_axis':ETHaxis,'ETH_values':Ks,'new_graphs':sum(not x['matches'] for x in rows),'rows':rows,'representative_preset':declaration['representative_preset'],'cross_axis_controls_all_actual':all(x['matches'] for x in rows if x['W']==preset['BTC_default'] or x['K']==preset['ETH_default']),'all_fixed_context_sources_available':True};attempts.append(z)
 if z['new_graphs']>0 and z['cross_axis_controls_all_actual']:selected=z;break
assert selected is not None
rep=next(x for x in selected['rows'] if x['W']==selected['representative_preset']['W'] and x['K']==selected['representative_preset']['K']);assert not rep['matches'] and rep==next(x for x in selected['rows'] if not x['matches'])
out={'recorded_utc':datetime.now(timezone.utc).isoformat(),'fresh_predeclaration':{'path':str((R/'next_direction_predeclaration.json').relative_to(ROOT)),'sha256':sha(R/'next_direction_predeclaration.json')},'full_registry_IDs':len(rs),'complete_canonical_graph_index_built_before_lookup':True,'canonical_component_graph_keys':len(index),'ordered_priorities_before_lookup':declaration['ordered_definition_only_priorities'],'definition_only_attempts':attempts,'selected':selected,'new_financial_or_account_calculations':0,'no_performance_based_selection':True};(R/'joint_parameter_metadata_availability.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'passed':True,'selected':selected,'new_calculations':0}))
