"""Freeze two new native BTC banks and six passive parent graphs before any reserve."""
import copy,itertools,json
from decimal import Decimal
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261129T202907Z';old=rd(P/'plan.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');WS=[26,29,32];KS=[36,48,60];BTC={29:'41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89'};ETH={int(k):v for k,v in rd(R/'next_direction_predeclaration.json')['ETH_existing_source_fingerprints'].items()};refs={};grid=[];batch=[];lookup=[];(R/'specs').mkdir(exist_ok=True)
def actual(fp):
 z=rs[fp];assert z['result_available'] and sha(ROOT/z['report'])==z['report_sha256'];return copy.deepcopy(next(c for c in rd(ROOT/z['report'])['configs'].values() if c['fingerprint']==fp))
def reuse(fp,W=None,K=None,control=True):
 c=actual(fp);z=rs[fp];row={k:copy.deepcopy(c[k]) for k in ['scope','role','asset','capital_usdt','name','fingerprint','spec']};row.update(readonly=True,W=W,K=K,control_only=control)
 for k in ['N','NB','NE','source_fingerprints','raw_weights']:
  if k in c:row[k]=copy.deepcopy(c[k])
 refs[fp]={**row,'report':z['report'],'report_sha256':z['report_sha256'],'spec_sha256':sha(ROOT/c['spec']),'archive':c['archive'],'archive_sha256':sha(ROOT/c['archive']),'status':z['status']};return refs[fp]
# Complete canonical component index is built before looking up any grid cell.
def component_key(xs):
 totals={}
 for c in xs:totals[c['fingerprint']]=totals.get(c['fingerprint'],Decimal(0))+Decimal(str(c['weight']))
 return tuple(sorted(totals.items()))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and (z.get('result_available') or z['status']=='reserved'):index.setdefault(component_key(sp['components']),[]).append(fp)
def graph(l,r):return index.get(component_key([{'fingerprint':l,'weight':1},{'fingerprint':r,'weight':1}]),[])
# Match complete requested native parameters against the entire logical registry first.
declaration=rd(R/'next_direction_predeclaration.json');template=rs[BTC[29]]['spec'];nativegrid=[];btc={29:reuse(BTC[29],29,None)}
for request in declaration['BTC_complete_requested_new_native_definitions']:
 w=request['lookback_days'];q=copy.deepcopy(request['complete_parameters']);matches=[]
 for fp,z in rs.items():
  oldq=z.get('spec',{}).get('parameters',{})
  if z.get('spec',{}).get('universe')==template.get('universe') and all(oldq.get(k)==q.get(k) for k in set(oldq)|set(q) if k not in {'persistence','prior_370day_source_fingerprint'}):matches.append({'fingerprint':fp,'result_available':z.get('result_available',False),'status':z['status']})
 assert not any(x['result_available'] or x['status']=='reserved' for x in matches),matches
 sp=copy.deepcopy(template);sp['parameters']=q;sp['parameters'].pop('prior_370day_source_fingerprint',None);name=f'native_BTC_ROC{w}_H003_EntryV10Cap00275_Confirm5h00025_E0005_N1000_C3750_391d';sp.update(name=name,validation_plan=rel(R/'plan.json'),logic={'signal':f'BTC completed ROC{w} strict +/-3%; existing long retained while ROC>-.005,short retained while ROC<.005; new/reversed only: unbiased completed logvol10 <=.0275 and direction*completedROC5>.0025.','execution':'One-minute-delayed actual native nextOPEN,DecimalLOT/tick/minnotional and owncash; no future data.','allocation':'Independent3750USDT cashcollateral, fixed1000USDT entry target per actual new/reversed entry, floor LOT from priorclose; no resizing while held,leveragedfunding,transfer or normalization.','validation':'391 reused development days,13x30+1tail,33warmup,fixed before reserve;recent40eight5dayfolds,extension21fourfolds inherited;allcost stress and frozen plan gates. Independent unseen future unproven.'})
 path=R/'specs'/(name+'.json');put(path,sp);fp=reg.fingerprint(sp);assert fp not in rs;row={'scope':'native','role':'component','asset':'BTC','capital_usdt':3750,'N':1000,'W':w,'K':None,'readonly':False,'name':name,'fingerprint':fp,'spec':rel(path)};btc[w]=row;BTC[w]=fp;batch.append(row);lookup.append({'native_W':w,'complete_parameter_matches':matches,'new_actual_native_required':True})
for w in WS:nativegrid.append(btc[w])
eth={k:reuse(fp,None,k) for k,fp in ETH.items()};bh=reuse('8c4a819586d938bef2d405290fa78edbd1a95b96dd1ac78ae4802edb7b22abd3');eh=reuse('2b5eb3d1a240680f04f3f8a531c4192e154c5aac118ccdfdb47bc164d21e968b');holdfps=graph(bh['fingerprint'],eh['fingerprint']);assert len(holdfps)==1;hold=reuse(holdfps[0]);parents={}
for w,k in itertools.product(WS,KS):
 fs=graph(BTC[w],ETH[k]);lookup.append({'BTC_selected_lookback_days':w,'ETH_selected_entry_funding_max_age_hours':k,'matches':fs})
 if fs:assert len(fs)==1;parents[w,k]=reuse(fs[0],w,k,False)
 else:assert w in [26,32]
rules=copy.deepcopy(old['rules']);rules.update(signal=rd(R/'research_design.json')['hypothesis'],execution='NewBTC26/32 native quantity,LOT,tick,fees,spread,slippage,volumeimpact,actualfunding,independentmargin/fullNAV computed first;oldETH reused;parents aggregate actual full bank dollarNAV.',allocation='Rawwholebank[1,1],capital3750+15000=18750,20/80,target1000+4000=5000. Full-dollar NAV sum,no normalization,scaling,parentorders,transfers,rebalance,crossmargin.6native+4parent read-only sources;2newnative then6newparents.')
for w,k in itertools.product(WS,KS):
 if (w,k) in parents:grid.append(parents[w,k]);continue
 l,r=btc[w],eth[k];sp=copy.deepcopy(rd(ROOT/parents[29,k]['spec']));q={a:v for a,v in sp['parameters'].items() if not a.startswith(('BTC_','ETH_')) and a not in ['prior_370day_source_fingerprint','fixed_total_initial_target_entry_notional_usdt']};name=f'parent_BTCLookback{w}_N1000_ETHFundingAge{k}_N4000_raw1_1_C3750_15000_391d';sp.update(name=name,family='btc-lookback-eth-funding-max-age-passive-combination',logic=rules,validation_plan=rel(R/'plan.json'),components=[{'fingerprint':l['fingerprint'],'weight':1},{'fingerprint':r['fingerprint'],'weight':1}]);q.update(initial_capital_usdt=18750,component_capitals_usdt=[3750,15000],component_initial_entry_notionals_usdt=[1000,4000],raw_component_multipliers=[1,1],capital_allocation_fractions=[.2,.8],initial_target_total_notional_usdt=5000,initial_gross_notional_fraction_of_parent_capital=5000/18750,source_component_spec_sha256=[sha(ROOT/l['spec']),sha(ROOT/r['spec'])],actual_native_quantity_and_impact_reused=True,walk_forward_complete30day_folds=13)
 for asset,c in [('BTC',l),('ETH',r)]:
  ch=rd(ROOT/c['spec'])['parameters']
  for a,v in ch.items():
   if a not in ['input_hashes','costs','persistence','prior_370day_source_fingerprint','raw_entry_notional_fraction_of_initial_capital','initial_capital_usdt','fixed_entry_notional_usdt','start_utc','end_utc']:q[asset+'_'+a]=copy.deepcopy(v)
  q[asset+'_bank_capital_usdt']=ch['initial_capital_usdt'];q[asset+'_entry_notional_usdt']=ch['fixed_entry_notional_usdt'];q[asset+'_existing_actual_bank_reused']=c.get('readonly',False);q[asset+'_new_native_quantity_and_impact_computed']=not c.get('readonly',False)
 sp['parameters']=q;path=R/'specs'/(name+'.json');put(path,sp);fp=reg.fingerprint(sp);assert fp not in rs;row={'scope':'parent','role':'candidate','asset':'COMBO','capital_usdt':18750,'NB':1000,'NE':4000,'BTC_selected_lookback_days':w,'ETH_selected_entry_funding_max_age_hours':k,'source_fingerprints':[l['fingerprint'],r['fingerprint']],'raw_weights':[1,1],'readonly':False,'name':name,'fingerprint':fp,'spec':rel(path),'W':w,'K':k};grid.append(row);batch.append(row)
assert len(refs)==10 and len(batch)==8 and len(grid)==9 and len(nativegrid)==3
p=copy.deepcopy(old)
for a in list(p):
 if a.startswith(('additional_predeclared_','baseline_by_')):p.pop(a)
p.update(round=R.name,frozen_at_utc=now(),hypothesis=rd(R/'research_design.json')['hypothesis'],rules=rules,axes={'BTC_LOOKBACK_DAYS':WS,'ETH_ENTRY_FUNDING_MAX_AGE_HOURS':KS},axis_semantics={'W':'BTC ROC lookback26/29/32;entrycap.0275,H.03,VW10,exit.005,confirmationROC5h.0025,N1000C3750 fixed.Default29,representative26.','K':'ETH mature funding maximum age36/48/60h;sample count4,minlag1h,ROC5H.02,EWMS16lag3strength.0075,exit.0075,entryVW6cap.05625,budgetVW9R.0075,N4000C15000 fixed.Default36,representative36;chosen before outcomes.'},grid=grid,native_grid=nativegrid,native_axes={'BTC':{'axes':[{'axis':'BTC_LOOKBACK_DAYS','key':'W'}]},'ETH':{'axes':[]}},benchmark_parent_fingerprint=hold['fingerprint'],benchmark_by_cell={f'{w}:{k}':hold['fingerprint'] for w,k in itertools.product(WS,KS)},baseline_by_ETH_selected_entry_funding_max_age_hours={str(k):parents[29,k]['fingerprint'] for k in KS},baseline_native_fingerprint=ETH[36],base_parent_fingerprint=next(g['fingerprint'] for g in grid if g['W']==26 and g['K']==36),representative_preset={'W':26,'K':36},default_control_preset={'W':29,'K':36},read_only_references=refs,prior_report={'path':rel(P/'report.json'),'sha256':sha(P/'report.json')},sensitivity={'axes':['BTC_LOOKBACK_DAYS','ETH_ENTRY_FUNDING_MAX_AGE_HOURS'],'index_radius':1,'local_positive3_min':.6,'local_recent_allcost6of8_min':.6,'no_post_outcome_reselection_or_extension':True},primary_source_reads=rd(R/'primary_source_access.json'),limits=rd(R/'research_design.json')['limitations'].split(';'),expected_counts={'new_configs':8,'new_native':2,'new_parents':6,'new_candidate_configs':6,'new_benchmark_configs':0,'new_source_components':2,'new_cost_scenes':24,'read_only_unique_results':10,'read_only_native_models':6,'read_only_parent_models':4,'read_only_cost_scenes':30,'grid_points':9,'native_grid_points':3,'read_only_existing_grid_points':3})
p.pop('baseline_by_BTC_N',None);p.pop('baseline_by_ETH_K',None);controls={str(k):parents[29,k] for k in KS};p['additional_predeclared_BTCLookback29_report_controls']=controls;p['grid_index_semantics']=p['axis_semantics']
for n,z in [('plan.json',p),('spec.json',p),('batch.json',batch)]:put(R/n,z)
put(R/'combination_prior_lookup.json',{'passed':True,'complete_registry_IDs_read':len(rs),'rows':lookup,'new_graphs':6,'new_native':2,'old_grid_controls':3,'complete_graph_index_checked_before_reserve':True,'no_market_or_account_calculations':True});print('PASS2newnative+6newparents/6native+4parentactualrefs/3x3fixednotionalgrid',flush=True)
