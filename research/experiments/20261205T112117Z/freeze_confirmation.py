"""Freeze new BTC volatility components and passive parents;reuse all actual banks before reserve."""
import copy,itertools,json
from decimal import Decimal
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261205T092146Z';old=rd(P/'plan.json');rs=reg.read_records(ROOT/'research/automation/registry.jsonl');WS=[3,5,7];KS=[15,16,17];refs={};grid=[];batch=[];(R/'specs').mkdir(exist_ok=True)
def actual(fp):
 z=rs[fp];assert z['result_available'] and sha(ROOT/z['report'])==z['report_sha256'];return copy.deepcopy(next(c for c in rd(ROOT/z['report'])['configs'].values() if c['fingerprint']==fp))
def reuse(fp,W=None,K=None,control=True):
 c=actual(fp);z=rs[fp];row={k:copy.deepcopy(c[k]) for k in ['scope','role','asset','capital_usdt','name','fingerprint','spec']};row.update(readonly=True,W=W,K=K,control_only=control)
 for k in ['N','NB','NE','source_fingerprints','raw_weights']:
  if k in c:row[k]=copy.deepcopy(c[k])
 refs[fp]={**row,'report':z['report'],'report_sha256':z['report_sha256'],'spec_sha256':sha(ROOT/c['spec']),'archive':c['archive'],'archive_sha256':sha(ROOT/c['archive']),'status':z['status']};return refs[fp]
def component_key(xs):
 totals={}
 for c in xs:totals[c['fingerprint']]=totals.get(c['fingerprint'],Decimal(0))+Decimal(str(c['weight']))
 return tuple(sorted(totals.items()))
index={}
for fp,z in rs.items():
 sp=z.get('spec',{});q=sp.get('parameters',{})
 if sp.get('kind')=='combination' and q.get('start_utc')=='2025-10-19T00:01:00Z' and q.get('end_utc')=='2026-11-14T00:01:00Z' and (z.get('result_available') or z['status']=='reserved'):index.setdefault(component_key(sp['components']),[]).append(fp)
def graph(l,r):return index.get(component_key([{'fingerprint':l,'weight':1},{'fingerprint':r,'weight':1}]),[])
baseB='41de4309229b892489a07574af07a73ae93229a35c118558ed60362285e90c89';baseE='a34c0bd6e523db4188b1b6f27d2e8efec9b679106ae19d9cd97438b6dbae3984';banks={'BTC':{5:reuse(baseB,5,None)},'ETH':{16:reuse(baseE,None,16)}};lookups=[]
ethq=rs[baseE]['spec']['parameters'];assert ethq['return_hurdle']==.02 and ethq['lookback_days']==5
for req in rd(R/'next_direction_predeclaration.json')['complete_native_requests']:
 asset=req['asset'];q=req['complete_parameters'];axis=req['axis'];value=req['value'];matches=[]
 for fp,z in rs.items():
  oldq=z.get('spec',{}).get('parameters',{})
  if z.get('spec',{}).get('universe')==req['universe'] and all(oldq.get(k)==q.get(k) for k in set(oldq)|set(q) if k not in {'persistence','prior_370day_source_fingerprint'}):matches.append({'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False)})
 active=[z for z in matches if z['result_available'] or z['status']=='reserved']
 if active:
  assert len(active)==1 and active[0]['result_available'],matches
  banks[asset][value]=reuse(active[0]['fingerprint'],value if asset=='BTC' else None,value if asset=='ETH' else None);lookups.append({'asset':asset,'axis':axis,'value':value,'complete_parameter_matches':matches,'new_actual_native_required':False,'existing_actual_result_reused':True});continue
 assert asset=='BTC' and value in [3,7] and req['new_native_required']
 sp=copy.deepcopy(req['proposed_spec']);assert sp['parameters']==q
 path=R/'specs'/(sp['name']+'.json');put(path,sp);fp=reg.fingerprint(sp);assert fp==req['fingerprint'] and fp not in rs
 row={'scope':'native','role':'component','asset':'BTC','capital_usdt':3750,'N':1000,'W':value,'K':None,'readonly':False,'name':sp['name'],'fingerprint':fp,'spec':rel(path)};banks[asset][value]=row;batch.append(row);lookups.append({'asset':asset,'axis':axis,'value':value,'complete_parameter_matches':matches,'new_actual_native_required':True,'existing_actual_result_reused':False})

nativegrid=[banks[a][v] for a,vs in [('BTC',WS),('ETH',KS)] for v in vs]
bh=reuse('8c4a819586d938bef2d405290fa78edbd1a95b96dd1ac78ae4802edb7b22abd3');eh=reuse('2b5eb3d1a240680f04f3f8a531c4192e154c5aac118ccdfdb47bc164d21e968b');holdfps=graph(bh['fingerprint'],eh['fingerprint']);assert len(holdfps)==1;hold=reuse(holdfps[0]);centerfps=graph(baseB,baseE);assert len(centerfps)==1;center=reuse(centerfps[0],5,16,False)
rules=copy.deepcopy(old['rules']);rules.update(signal=rd(R/'research_design.json')['hypothesis'],execution='Simulate two genuinely missing BTC3/7day complete banks after successful reserve;reuse six existing complete native banks including matchedholds;compute six genuinely new passive parents after successful reserve.New passive parents sum complete dollarNAV on the common causal timeaxis;no existing ETH strategy resimulation.',allocation='Raw wholebank weights[1,1],3750+15000=18750USDT,20/80 initialcapital;fixedtargets1000+4000=5000(initial26.667%gross). No normalization,quantity/NAVscaling,transfers,rebalance,crossmargin orparentorders.')
for w,k in itertools.product(WS,KS):
 l,e=banks['BTC'][w],banks['ETH'][k];fps=graph(l['fingerprint'],e['fingerprint']);lookups.append({'BTC_ROC_lookback_days':29,'BTC_directional_confirmation_lookback_days':w,'BTC_directional_confirmation_hurdle':.0025,'BTC_return_hurdle':.03,'BTC_exit_buffer_fraction':.005,'BTC_entry_volatility_ceiling':.0275,'ETH_EWM_trend_window_days':k,'matches':fps})
 if fps:
  assert len(fps)==1 and rs[fps[0]]['result_available'];grid.append(reuse(fps[0],w,k,False));continue
 assert w in [3,7] and k in [15,16,17];sp=copy.deepcopy(rd(ROOT/center['spec']));name=f'parent_BTCROC29H003_E0005_Confirm{w}H00025_ETHEWMS{k}D3K00075_N1000_4000_raw1_1_C3750_15000_391d';q={a:v for a,v in sp['parameters'].items() if not a.startswith(('BTC_','ETH_')) and a not in ['prior_370day_source_fingerprint','fixed_total_initial_target_entry_notional_usdt']};sp.update(name=name,family='btc-confirmation-days-eth-finite-ewm-passive-combination',logic=rules,validation_plan=rel(R/'plan.json'),components=[{'fingerprint':l['fingerprint'],'weight':1},{'fingerprint':e['fingerprint'],'weight':1}]);q.update(initial_capital_usdt=18750,component_capitals_usdt=[3750,15000],component_initial_entry_notionals_usdt=[1000,4000],raw_component_multipliers=[1,1],capital_allocation_fractions=[.2,.8],initial_target_total_notional_usdt=5000,initial_gross_notional_fraction_of_parent_capital=5000/18750,source_component_spec_sha256=[sha(ROOT/l['spec']),sha(ROOT/e['spec'])],actual_native_quantity_and_impact_reused=False,all_actual_source_quantity_and_impact_used=True,walk_forward_complete30day_folds=13)
 for asset,c in [('BTC',l),('ETH',e)]:
  child=rd(ROOT/c['spec'])['parameters']
  for a,v in child.items():
   if a not in ['input_hashes','costs','persistence','prior_370day_source_fingerprint','raw_entry_notional_fraction_of_initial_capital','initial_capital_usdt','fixed_entry_notional_usdt','start_utc','end_utc']:q[asset+'_'+a]=copy.deepcopy(v)
  q[asset+'_bank_capital_usdt']=child['initial_capital_usdt'];q[asset+'_entry_notional_usdt']=child['fixed_entry_notional_usdt'];q[asset+'_existing_actual_bank_reused']=c.get('readonly',False);q[asset+'_new_native_quantity_and_impact_computed']=not c.get('readonly',False)
 sp['parameters']=q;path=R/'specs'/(name+'.json');put(path,sp);fp=reg.fingerprint(sp);assert fp not in rs;row={'scope':'parent','role':'candidate','asset':'COMBO','capital_usdt':18750,'NB':1000,'NE':4000,'W':w,'K':k,'source_fingerprints':[l['fingerprint'],e['fingerprint']],'raw_weights':[1,1],'readonly':False,'name':name,'fingerprint':fp,'spec':rel(path)};grid.append(row);batch.append(row)
nnative=sum(z['scope']=='native' for z in batch);nparent=len(batch)-nnative;oldnative=sum(z['scope']=='native' for z in refs.values());oldparents=len(refs)-oldnative;assert nnative==2 and nparent==6 and oldnative==6 and oldparents==4 and len(nativegrid)==6 and len(grid)==9
counts={'new_configs':len(batch),'new_native':nnative,'new_parents':nparent,'new_candidate_configs':nparent,'new_benchmark_configs':0,'new_source_components':nnative,'new_cost_scenes':3*len(batch),'read_only_unique_results':len(refs),'read_only_native_models':oldnative,'read_only_parent_models':oldparents,'read_only_cost_scenes':3*len(refs),'grid_points':9,'native_grid_points':6,'read_only_existing_grid_points':9-nparent};p=copy.deepcopy(old)
for key in list(p):
 if key.startswith(('additional_predeclared_','baseline_by_')) or key=='fixed_ETH_native_fingerprint':p.pop(key)
p.update(round=R.name,frozen_at_utc=now(),hypothesis=rd(R/'research_design.json')['hypothesis'],rules=rules,axes={'BTC_CONFIRM_DAYS':WS,'ETH_EWM_WINDOW':KS},axis_semantics={'W':'BTC confirmation lookback3/5/7days,fixedstrict25bp hurdle;main29day entry.03,exit.005,VW10cap.0275,N1000C3750 fixed.','K':f'ETH finite normalized EWM window15/16/17;window=S,decay numeratorS-1/denominatorS+1,lag3,strength.0075;ROC{ethq["lookback_days"]}H{ethq["return_hurdle"]:g},exit.0075,VW6cap.05625,budgetR.0075VW9,M4age36minlag1h,N4000C15000 fixed.'},grid=grid,native_grid=nativegrid,native_axes={'BTC':{'axes':[{'axis':'BTC_CONFIRM_DAYS','key':'W'}]},'ETH':{'axes':[{'axis':'ETH_EWM_WINDOW','key':'K'}]}},benchmark_parent_fingerprint=hold['fingerprint'],benchmark_by_cell={str(w)+':'+str(k):hold['fingerprint'] for w,k in itertools.product(WS,KS)},baseline_native_fingerprint=baseE,baseline_BTC_native_fingerprint=baseB,base_parent_fingerprint=next(z['fingerprint'] for z in grid if z['W']==3 and z['K']==15),representative_preset={'W':3,'K':15},default_control_preset={'W':5,'K':16},read_only_references=refs,prior_report={'path':rel(P/'report.json'),'sha256':sha(P/'report.json')},sensitivity={'axes':['BTC_CONFIRM_DAYS','ETH_EWM_WINDOW'],'index_radius':1,'local_positive3_min':.6,'local_recent_allcost6of8_min':.6,'no_post_outcome_reselection_or_extension':True},primary_source_reads=rd(R/'primary_source_access.json'),limits=rd(R/'research_design.json')['limitations'].split(';'),expected_counts=counts,execution_scope={'new_native_models':nnative,'new_strategy_models':nnative,'new_parent_models':nparent,'raw_child_weights':[1,1],'bank_capitals_usdt':[3750,15000],'entry_targets_usdt':[1000,4000],'BTC_entry_vol_cap_values':WS,'BTC_entry_vol_window_fixed':10,'BTC_lookback_days_fixed':29,'BTC_return_hurdle_fixed':.03,'BTC_exit_buffer_fraction_fixed':.005,'BTC_confirmation_lookback_days_fixed':5,'BTC_confirmation_hurdle_fixed':.0025,'ETH_EWM_trend_window_values':KS,'ETH_EWM_slope_lag_days_fixed':3,'ETH_fast_ROC_lookback_days_fixed':5,'ETH_budget_vol_window_fixed':9,'ETH_funding_age_hours_fixed':36,'ETH_mature_count_fixed':4,'old_native_models_reused':oldnative,'no_existing_native_strategy_resimulation':True,'no_linear_quantity_or_NAV_scaling':True,'continuous391days':True,'no_independent_future_qualification':True})
p['baseline_by_ETH_EWM_window']={str(k):next(z['fingerprint'] for z in grid if z['W']==5 and z['K']==k) for k in KS};p['grid_index_semantics']=p['axis_semantics']
p['execution_scope'].pop('BTC_entry_vol_cap_values',None);p['execution_scope'].pop('BTC_confirmation_hurdle_fixed',None);p['execution_scope'].pop('BTC_confirmation_lookback_days_fixed',None);p['execution_scope'].update(BTC_entry_vol_cap_fixed=.0275,BTC_confirmation_lookback_days_values=WS,BTC_confirmation_hurdle_fixed=.0025)
for name,z in [('plan.json',p),('spec.json',p),('batch.json',batch)]:put(R/name,z)
put(R/'registry_archive_plan.json',{'planned_before_any_reservation':True,'own_finished_IDs':len(batch)+12,'own_raw_reserve_finish_events':2*(len(batch)+12),'policy':'Preserve original append bytes in supported sidecar;complete logical index unchanged.'})
put(R/'combination_prior_lookup.json',{'passed':True,'complete_registry_IDs_read':len(rs),'rows':lookups,'new_graphs':nparent,'new_native':nnative,'old_grid_controls':9-nparent,'complete_graph_index_checked_before_reserve':True,'existing_actual_native_strategy_banks_reused':True,'no_market_or_account_calculations':True});print(json.dumps({'frozen_before_outcomes':True,**counts,'own_total_IDs':len(batch)+12}),flush=True)
