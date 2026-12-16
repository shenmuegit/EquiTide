"""Exact matched-sized buy/hold definitions; metadata only."""
import copy
from common import *
rs=reg.read_records(ROOT/'research/automation/registry.jsonl');requests=[]
for a,fp,n in [('BTC','8c4a819586d938bef2d405290fa78edbd1a95b96dd1ac78ae4802edb7b22abd3',875),('ETH','2b5eb3d1a240680f04f3f8a531c4192e154c5aac118ccdfdb47bc164d21e968b',3500)]:
 sp=rs[fp]['spec'];q=copy.deepcopy(sp['parameters']);q.update(fixed_entry_notional_usdt=n,raw_entry_notional_fraction_of_initial_capital=n/q['initial_capital_usdt']);matches=[]
 for f,z in rs.items():
  other=z.get('spec',{});old=other.get('parameters',{})
  if other.get('universe')==sp['universe'] and all(q.get(k)==old.get(k) for k in set(q)|set(old) if k not in {'persistence','prior_370day_source_fingerprint'}):matches.append({'fingerprint':f,'status':z['status'],'result_available':z.get('result_available',False)})
 active=[z for z in matches if z['result_available'] or z['status']=='reserved'];assert len(active)<=1 and all(z['result_available'] for z in active);requests.append({'asset':a,'N':n,'baseline_spec':sp,'complete_parameters':q,'complete_matches':matches,'actual_fingerprint':active[0]['fingerprint'] if active else None})
put(R/'holding_inventory.json',{'passed':True,'all_registry_IDs_read':len(rs),'requests':requests,'financial_calculations':0});print([(r['asset'],r['N'],r['actual_fingerprint']) for r in requests])
