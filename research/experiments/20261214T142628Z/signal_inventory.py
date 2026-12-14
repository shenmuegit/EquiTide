"""Exact saved native source and complete graph inventory; no model or account calculations."""
import copy,itertools
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261214T121858Z';old=rd(P/'plan.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');axes={'BTC_ENTRY_VOL_WINDOWS':[9,10,11],'ETH_FUNDING_SETTLEMENT_COUNTS':[4,5,6]};banks={};base={'BTC':old['baseline_BTC_native_fingerprint'],'ETH':old['baseline_native_fingerprint']}
def normalized(q):
 q=copy.deepcopy(q)
 for k in ['persistence','prior_370day_source_fingerprint']:q.pop(k,None)
 q['entry_direction_mode']='both_sides' if q.get('entry_direction_mode') in [None,'both_sides','long_short','long_and_short'] else q['entry_direction_mode'];return q
for asset,values in [('BTC',[9,10,11]),('ETH',[4,5,6])]:
 seed=rs[base[asset]]['spec'];banks[asset]={}
 for value in values:
  q=copy.deepcopy(seed['parameters']);q.update({'entry_volatility_window_days':value} if asset=='BTC' else {'entry_funding_settlement_count':value,'entry_funding_max_age_hours':48});hits=[(fp,z) for fp,z in rs.items() if z.get('result_available') and z.get('spec',{}).get('kind')=='strategy' and z['spec']['universe']==seed['universe'] and normalized(z['spec']['parameters'])==normalized(q)];assert len(hits)==1,(asset,value,len(hits));fp,z=hits[0];assert sha(ROOT/z['report'])==z['report_sha256'];c=next(c for c in rd(ROOT/z['report'])['configs'].values() if c['fingerprint']==fp);assert sha(ROOT/c['archive'])==c['archive_sha256'];banks[asset][str(value)]={'fingerprint':fp,'source_config':c,'report':z['report'],'report_sha256':z['report_sha256'],'spec':c['spec'],'spec_sha256':sha(ROOT/c['spec']),'archive':c['archive'],'archive_sha256':c['archive_sha256'],'status':z['status']}
def key(xs):return tuple(sorted((x['fingerprint'],str(core.D(str(x['weight'])).normalize())) for x in xs))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and q.get('initial_capital_usdt')==18750 and (z.get('result_available') or z['status']=='reserved'):index.setdefault(key(sp['components']),[]).append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report')})
grid=[]
for L,M in itertools.product([9,10,11],[4,5,6]):
 fps=[banks['BTC'][str(L)]['fingerprint'],banks['ETH'][str(M)]['fingerprint']];xs=index.get(key([{'fingerprint':fp,'weight':1} for fp in fps]),[]);assert len(xs)<=1 and all(z['result_available'] for z in xs);grid.append({'W':L,'K':M,'source_fingerprints':fps,'matches':xs})
put(R/'signal_inventory.json',{'passed':True,'all_registry_IDs_read':len(rs),'axes':axes,'banks':banks,'grid':grid,'new_native':0,'new_parents':sum(not z['matches'] for z in grid),'no_market_account_or_economic_calculations':True});print(json.dumps({'existing_native_banks':6,'new_native':0,'new_parents':sum(not z['matches'] for z in grid),'existing_parent_grid_cells':sum(bool(z['matches']) for z in grid)}),flush=True)
