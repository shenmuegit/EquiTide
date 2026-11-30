"""Reconcile completed original books and render saved outcomes without new simulations."""
import copy,gzip,json,subprocess,urllib.parse
from collections import Counter
from datetime import datetime,timezone,timedelta
from decimal import Decimal as D
from common import *
rd=lambda p:json.loads(p.read_text());P=ROOT/'research/experiments/20261129T223039Z'
p=rd(R/'plan.json');r=rd(R/'report.json');w=rd(R/'account_windows.json');eco=rd(R/'joint_economic_review.json');ctx=rd(R/'context.json');h=copy.deepcopy(rd(P/'next_research_state.json')['UTC_midnight_handoff']);accounts={};fullcounts={};checks={}
firsts={z['key']:rd(ROOT/z['path']) for z in rd(R/'all_actual_funding_prebinding.json')['sources']};assert len(firsts)==18;new=firsts['Nov26_00'];srcindex={};flows=[]
for proof in firsts.values():
 for asset,rows in proof['actual_public_fields'].items():
  for z in rows:
   key=(asset,int(z['fundingTime'])*1000000);assert key not in srcindex;srcindex[key]=(z,proof)
for a in ['candidate','l4h02','fewm']:
 c=rd(R/(a+'_verification.json'));checks[a]=c;folder=R/(a+'_observation');state=rd(folder/'state.json');before=rd(ROOT/rd(folder/'previous_pointer.json')['state']);delta=json.loads(gzip.decompress((folder/'delta.json.gz').read_bytes()));funds=[z for z in delta['journal'] if z['kind']=='funding']
 assert c['passed'] and c['new_daily_events']==len(w[a]['expected_daily_events_utc']) and c['new_exact_causal_decisions']==6*c['new_daily_events'] and len(funds)==c['new_funding_settlements']==w[a]['expected_funding_records'] and c['signal_trade_cost_funding_risk_fullNAV_independently_checked']
 assert c['state_sha256']==sha(folder/'state.json') and c['report_sha256']==sha(folder/'report.json')
 seen=set()
 for row in funds:
  asset,k=row['asset'],str(row['cost_multiplier']);key=(row['timestamp_ns'],asset,k);assert key not in seen;seen.add(key);z,proof=srcindex[asset,row['timestamp_ns']];q=D(before['books'][asset][k]['signed_units']);base=-q*D(z['markPrice'])*D(z['fundingRate']);amount=base if base>=0 else base*D(k)
  assert D(row['signed_units'])==q and D(row['rate'])==D(z['fundingRate']) and D(row['mark_price'])==D(z['markPrice']) and D(row['base_amount_usdt'])==base and D(row['amount_usdt'])==amount
  assert all(int(x['timestamp_ns'])>int(row['timestamp_ns']) for x in delta['journal'] if x['kind']=='decision')
  flows.append({'account':a,'asset':asset,'cost':k,'actual_settlement_ns':row['timestamp_ns'],'held_units':row['signed_units'],'own_amount_usdt':row['amount_usdt'],'first_capture_utc':proof['first_capture_utc'],'first_source':proof['source']})
 if not c['new_daily_events']:
  for asset,books in state['books'].items():
   for k,book in books.items():
    old=before['books'][asset][k];xs=[z for z in funds if z['asset']==asset and str(z['cost_multiplier'])==k];flow=sum((D(z['amount_usdt']) for z in xs),D(0));assert D(book['cash'])==D(old['cash'])+flow and all(v==old[f] for f,v in book.items() if f!='cash')
    for field,v in state['counters'][asset][k].items():
     ov=before['counters'][asset][k][field]
     if field=='margin_checks':assert int(v)>=int(ov)
     elif field=='funding_usdt':assert D(v)==D(ov)+flow
     elif field=='funding_settlements':assert int(v)==int(ov)+len(xs)
     else:assert v==ov,(a,asset,k,field)
 accounts[a]={'window':[w[a]['start_utc'],w[a]['cutoff_utc']],'NAV_points':c['NAV_points_per_scene'],'elapsed_minutes':c['elapsed_minutes'],'new_daily_events':c['new_daily_events'],'new_funding_settlements':c['new_funding_settlements'],'new_fills':c['new_fills'],'cumulative_observation_IDs':c[next(k for k in c if k.startswith('cumulative_finished_'))],'net_returns_pct':c['parent_returns_pct'],'drawdowns_pct':c['parent_drawdowns_pct'],'own_state_transitions_independently_checked':True}
 ptr=rd(ROOT/'research/automation'/f'{a}_forward_latest.json');seen=set();fund=Counter();daily=Counter();windows=0
 while ptr:
  windows+=1;assert sha(ROOT/ptr['delta'])==ptr['delta_sha256'];d=json.loads(gzip.decompress((ROOT/ptr['delta']).read_bytes()))
  for row in d['journal']:
   if row.get('kind') not in ['funding','decision']:continue
   key=(row['kind'],row['timestamp_ns'],row['asset'],row['cost_multiplier']);assert key not in seen,(a,key);seen.add(key);target=fund if row['kind']=='funding' else daily;target[str(row['timestamp_ns'])]+=1
  ref=ptr.get('previous_pointer');ptr=rd(ROOT/ref['path']) if ref else None
 fullcounts[a]={'funding':dict(fund),'daily':dict(daily),'windows':windows,'unique_keys':len(seen)}
 for t in ['1795420800004000000','1795449600000000000','1795478400001000000','1795507200000000000']:assert fund[t]==6
 assert daily['1795478460000000000']==6 and fund['1795536000000000000']==6
 assert fund.get('1795564800003000000',0)==6 and daily.get('1795564860000000000',0)==6
 assert fund.get('1795593600001000000',0)==6
 assert fund.get('1795622400000000000',0)==6 and fund.get('1795651200003000000',0)==6 and daily.get('1795651260000000000',0)==6
 assert fund.get('1795680000001000000',0)==6
 assert fund.get('1795708800000000000',0)==6
sma=rd(R/'forward_verification.json');sr=rd(R/'forward_report.json');assert sma['passed'] and sma['new_daily_decisions']==0 and sma['new_reference_points']==0 and sma['full81_daily_background_readonly'] and sma['original_cash_units_desired_trades_costs_unchanged']
accounts['SMA']={'window':[w['SMA']['start_utc'],w['SMA']['cutoff_utc']],'NAV_points':sma['NAV_points_per_scene'],'elapsed_minutes':sma['cumulative_minutes'],'complete_days':sma['complete_days'],'new_daily_events':0,'new_funding_settlements':0,'new_reference_points':0,'new_fills':sma['new_executions'],'net_returns_pct':{k:z['net_return_pct'] for k,z in sr['configs']['forward_snapshot_combo']['scenes'].items()},'readonly_existing_full81_with_original80_exact_prefix':True}
counts={a:w[a]['expected_funding_records'] for a in ['SMA','candidate','l4h02','fewm']};assert counts=={'SMA':0,'candidate':0,'l4h02':0,'fewm':0}
for proof in firsts.values():
 for a,ts in proof['prior_unique_counts'].items():
  for t,v in ts.items():assert fullcounts[a]['funding'].get(t,0)==v+proof['expected_current_increment_counts'][a][t]==6
assert {a:fullcounts[a]['daily'].get('1795910460000000000',0) for a in fullcounts}==dict.fromkeys(['candidate','l4h02','fewm'],6) and flows==[]
put(R/'account_window_verification.json',{'passed':True,'accounts':accounts,'full_chain_once_counts':fullcounts,'current_funding_records_by_account':counts,'all18_first_sources_prior_plus_own_once_counts_checked':True,'actualNov29_00_unique_counts':dict.fromkeys(['candidate','l4h02','fewm'],6),'actualNov29_00_daily_once_counts':dict.fromkeys(['candidate','l4h02','fewm'],6),'own_actualNov29_00_cashflows':flows,'income_unamplified_outflow_stressed_and_own_q_reconciled':True,'no_account_reset_or_research_adoption':True,'no_paper10_changes':True})
plus2=lambda s:(datetime.fromisoformat(s.replace('Z','+00:00'))+timedelta(hours=2)).isoformat().replace('+00:00','Z')
h.update(next_SMA_single_window_utc=[w['SMA']['cutoff_utc'],plus2(w['SMA']['cutoff_utc'])],next_L4_FEWM_window_utc=[w['l4h02']['cutoff_utc'],plus2(w['l4h02']['cutoff_utc'])],next_daily_decision_by_account={a:w[a]['next_daily_decision_utc'] for a in accounts},current_original_signed_units_by_asset_cost={a:{asset:{k:z['signed_units'] for k,z in books.items()} for asset,books in rd(R/(a+'_observation/state.json'))['books'].items()} for a in ['candidate','l4h02','fewm']},current_daily_event_counts={a:c['new_daily_events'] for a,c in accounts.items()},current_fills_by_account={a:c['new_fills'] for a,c in accounts.items()},current_funding_records_by_account=counts,actual_own_current_window_funding_cashflows=flows)
h['next_window_original_daily_events']={a:[] for a in accounts};h['next_SMA_single_expected_daily_events_utc']=[];h['next_L4_FEWM_expected_daily_events_utc']=[]
full=rd(R/'SMA_full81_prebinding.json');h.update(SMA_full81_authority=full['authority'],SMA_full81_sha256=full['sha256'],SMA_current_full_daily_context=81,SMA_current_daily_decisions_per_asset=0,SMA_current_virtual_orders_all_costs=sma['new_executions'],SMA_new_daily_decisions=0,SMA_no_new_daily_capture=True,SMA_last_completed_SPOT_daily_authority_day_utc='2026-11-28T00:00:00Z',SMA_next_daily_event_requires_completed_SPOT_day_utc='2026-11-29T00:00:00Z',SMA_next_daily_event_requires_full_days=82,SMA_next_original_daily_registry_rebinding_required=False,SMA_next_mark_only_adapter_applicable_to_next_window=True)
# Refresh real funding timestamps for the next own windows; no fabricated interval schedule.
lo=min(h['next_SMA_single_window_utc'][0],h['next_L4_FEWM_window_utc'][0]);end=plus2(max(w[a]['cutoff_utc'] for a in accounts));ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000);rawdir=R/'next_window_public_raw';rawdir.mkdir(exist_ok=True);attempts=[];response={}
for asset in ['BTC','ETH']:
 url='https://fapi.binance.com/fapi/v1/fundingRate?'+urllib.parse.urlencode({'symbol':asset+'USDT','startTime':ms(lo),'endTime':ms(end),'limit':1000})
 for i in range(1,4):
  at=now();z=subprocess.run(['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--tls-max','1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--write-out','\n%{http_code}',url],cwd=ROOT,capture_output=True,timeout=65);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else(z.stdout,b'000');dest=rawdir/f'{asset}_{i}.gz';assert not dest.exists();dest.write_bytes(gzip.compress(body,mtime=0));attempts.append({'asset':asset,'url':url,'started_utc':at,'retrieved_utc':now(),'raw':rel(dest),'sha256':sha(dest),'http_status':int(code),'curl_exit_code':z.returncode,'stderr':z.stderr.decode(errors='replace')});put(R/'next_window_transport_attempts.json',attempts)
  if z.returncode==0 and int(code)==200:response[asset]=json.loads(body);break
 else:raise RuntimeError('Next funding query failed three bounded attempts;do not infer schedule')
 assert isinstance(response[asset],list) and len(response[asset])<1000 and all(ms(lo)<int(x['fundingTime'])<=ms(end) for x in response[asset])
nextfund={a:0 if a=='SMA' else 3*sum(ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[0])<int(z['fundingTime'])<=ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[1]) for xs in response.values() for z in xs) for a in accounts}
put(R/'next_window_funding_lookup.json',{'passed':True,'query_window_utc':[lo,end],'public_fields_by_asset':response,'own_next_window_pending_counts':nextfund,'HTTP_receipts':attempts,'read_only_no_reserve_or_account_execution':True,'must_refresh_before_next_reserve':True})
entries=copy.deepcopy(h['next_window_known_actual_funding_sources']);known={a:{} for a in ['BTC','ETH']}
for entry in entries:
 for a,xs in entry['actual_public_fields'].items():
  for z in xs:known[a][int(z['fundingTime'])]=z
newfields={a:[z for z in xs if int(z['fundingTime']) not in known[a]] for a,xs in response.items()}
for a,xs in response.items():
 for z in xs:
  if int(z['fundingTime']) in known[a]:assert known[a][int(z['fundingTime'])]==z
# Preserve each actual first-capture timestamp and exact fields without booking a future cashflow.
for t in sorted({int(z['fundingTime']) for xs in newfields.values() for z in xs}):
 fields={a:[z for z in xs if int(z['fundingTime'])==t] for a,xs in newfields.items()};dt=datetime.fromtimestamp(t/1000,timezone.utc);file=R/f'funding_actual_nov{dt.day}_{dt.hour:02d}_{t}_next_first_preflight.json';assert not file.exists();doc={'recorded_utc':now(),'public_fields_by_asset':fields,'query_window_utc':[lo,end],'all_pages_completed':True,'HTTP_receipts':attempts,'purpose':'First actual public future funding source;no cashflow booked.'};put(file,doc)
 entries.append({'path':rel(file),'sha256':sha(file),'original_capture_utc':doc['recorded_utc'],'actual_public_fields':fields,'actual_timestamp_ns':[str(t*1000000)],'readonly_no_early_cashflow_booking':True})
for entry in entries:
 fields=entry['actual_public_fields'];times=sorted({str(int(z['fundingTime'])*1000000) for xs in fields.values() for z in xs});entry['current_own_booked_counts']={a:{t:fullcounts[a]['funding'].get(t,0) for t in times} for a in fullcounts}
 entry['next_own_coverage_expected_counts']={a:0 if a=='SMA' else 3*sum(ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[0])<int(z['fundingTime'])<=ms((h['next_SMA_single_window_utc'] if a=='candidate' else h['next_L4_FEWM_window_utc'])[1]) for xs in fields.values() for z in xs) for a in accounts}
 entry['actual_record_count_per_perp_account']=3*sum(map(len,fields.values()))
unbooked=[entry for entry in entries if any(sum(entry['current_own_booked_counts'][a].values())<entry['actual_record_count_per_perp_account'] for a in fullcounts)]
assert all(sum(entry['next_own_coverage_expected_counts'][a] for entry in entries)==nextfund[a] for a in accounts)
h.update(next_window_known_actual_funding_sources=entries,next_currently_unbooked_actual_funding_sources=unbooked,next_new_actual_funding_pending_by_own_window=nextfund,next_new_actual_funding_pending_by_next_window=nextfund,actual_Nov29_00_counts_by_account=dict.fromkeys(['candidate','l4h02','fewm'],6),actual_Nov29_00_pending_by_next_window=dict.fromkeys(accounts,0),all3_perp_actualNov29_00_booked_once=True,L4_FEWM_actualNov29_00_booked_once=True,single_actualNov29_00_not_yet_booked=False,next_window_funding_action='Refresh exact actual public timestamps/rate/mark and first-capture hashes before next reserve;only book if inside own next window.')
contract={'current_original_state':rel(R/'forward_state.json'),'current_original_report':rel(R/'forward_report.json'),'next_window_utc':h['next_SMA_single_window_utc'],'mode':'marks_only_requires_full81_and_previous_state_rebinding','expected_original_daily_events_utc':[],'required_full_daily_context':81,'full81_authority':full['authority'],'full81_sha256':full['sha256'],'old_full80_prefix_authority':full['full80_authority'],'old_full80_sha256':full['full80_sha256'],'template_sources':{'daily':'research/experiments/20261129T223039Z/forward.py','daily_audit':'research/experiments/20261129T223039Z/audit_forward.py','mark_only_base':rel(R/'forward.py'),'mark_only_audit':rel(R/'audit_forward.py'),'mark_only_registry':rel(R/'forward_registry.py')},'must_rebind_current_state_and_full81_before_next_reserve':True,'preserve_original_Float_arithmetic_and10bp_costs':True,'future_Nov30_daily_requires_new_real_closed_full82':True}
put(R/'next_research_state.json',{'round':R.name,'recorded_utc':now(),'UTC_midnight_handoff':h,'next_SMA_rebinding_contract':contract,'next_definition_only_batch':rd(R/'next_future_direction_predeclaration.json'),'no_future_holdout_claim':True,'original_accounts_continue_frozen_rules':True,'new_financial_report':rel(R/'report.json'),'prior_records_read':{'events':ctx['registry_events'],'IDs':ctx['registry_ids'],'conclusions':len(ctx['prior_conclusions_read'])},'no_next_strategy_or_account_calculations':True})
records=reg.read_records(ROOT/'research/automation/registry.jsonl');events=reg.read_events(ROOT/'research/automation/registry.jsonl');own={fp:z for fp,z in records.items() if z.get('report','').startswith(rel(R)+'/')};assert len(own)==24
put(R/'trial_counts.json',{'prior_canonical_research_definitions_excluding_observations':ctx['canonical_research_definitions_excluding_observations'],'after_canonical_research_definitions_excluding_observations':ctx['canonical_research_definitions_excluding_observations']+12,'canonical_count_policy':ctx['canonical_count_policy'],'effective_independent_trial_count_not_estimated':True,'DSR_PBO_not_proven':True,'prior_logical_events':ctx['registry_events'],'prior_logical_IDs':ctx['registry_ids'],'current_actual_financial_variants':12,'current_new_native_components':4,'current_new_parents':8,'current_finished_IDs':24,'current_raw_reserve_finish_events':48,'new_observation_IDs':12,'after_logical_events':len(events),'after_logical_IDs':len(records),'multiple_testing_and_reused_development_history':True,'independent_unseen_final_test':False})
qualified=[c['fingerprint'] for c in r['configs'].values() if c['scope']=='parent' and c['status']=='passed' and all(next(x for x in eco['default_comparison_rows'] if x['fingerprint']==c['fingerprint'] and x['cost']==int(k))['strict_four_metric_improvement'] for k in ['1','2','3'])]
put(R/'current_conclusion.json',{'historical_passed_parents':r['summary']['passed'],'historical_rejected_parents':r['summary']['rejected'],'source_component_statuses':{c['name']:c['status'] for c in r['configs'].values() if c['scope']=='native'},'qualified_allcost_improving_graphs':qualified,'cost_scenes':36,'source_refs':6,'qualification_baseline':'Original BTC ROC29 H0.03 with ETH R0.0075 center, all three costs','no_original_account_adoption':True,'stable_live_profit_not_proven':True})
lines=['# BTC入场收益门槛 × ETH资金费预算比：实际结果','',p['hypothesis'],'',f"本轮实际新计算2个BTC组件和2个ETH组件、8个父组合，共36个成本场景；复用4个旧原生组件和2个旧父组合。父组合历史通过{len(r['summary']['passed'])}，淘汰{len(r['summary']['rejected'])}。",'','Walk-forward：2025-10-19T00:01Z至2026-11-14T00:01Z共391天；13×30天完整折+1天尾段，最近40天8×5、延伸21天5/5/5/6。33天成熟背景；固定因果规则，无标签拟合或事后选参。每一折及连续OOS整体回撤、日线和完整账本保留。这是反复研究的开发历史，未验证独立最终留出；DSR/PBO未证。','Sensitivity：BTC ROC29入场门槛0.02875/0.03/0.03125 × ETH资金费预算比0.006875/0.0075/0.008125；ETH成熟样本4、最大年龄36小时固定，代表低端角点与默认中心均在结果前固定；两币原生组件分别有一维邻域，父组合有二维邻域。输出全部变体净收益、回撤、Sharpe、Calmar及警告，不在OOS改网或择优。','Costs：1/2/3倍手续费、半价差、滑点、过去20日波动和实际数量/滞后quoteADV平方根冲击；资金费仅支出放大，收入不放大。5bp+1bp+2bp是假设，LOT/tick/minnotional、参与率<=.001、独立保证金与小时不利mark代理。线性永续不需现货借币。缺历史真实L2/TCA、经验容量、完整保证金档位和逐tick强平验证。','资金：原始权重[1,1]表示两个完整独立银行相加，3750+15000=18750 USDT，资金20:80；固定初始目标1000+4000=5000，初始敞口26.667%。无自动归一化、线性缩放旧数量、父订单、转账、再平衡或交叉保证金。','', '|类别|BTC收益门槛|ETH预算比|状态|净收益1/2/3x %|整体DD3x %|失败标准|','|---|---|---|---|---|---|---|']
for c in r['configs'].values():lines.append(f"|{c['scope']}|{c['W']}|{c['K']}|{c['status']}|"+'/'.join(f"{c['scenes'][k]['net_return_pct']:.8f}" for k in ['1','2','3'])+f"|{c['scenes']['3']['max_drawdown_pct']:.8f}|"+';'.join(c['failed_criteria'])+'|')
lines+=['',f"同ETH预算比下，较BTC默认0.03对照（含两项本轮真实新对照）四指标改善{eco['strict_four_metric_improvement_rows']}条成本行；相对旧默认中心三个成本均改善且通过的父图{len(qualified)}个。通过仅为历史门槛，不代表稳定实盘盈利，不调整原账户。",'','原冻结账户按各自状态只续接一个新窗口：','']
for a,z in accounts.items():lines.append(f"- {a}：{z['window']}；新增每日事件{z['new_daily_events']}、资金费行{z['new_funding_settlements']}、成交{z['new_fills']}；完整NAV点{z['NAV_points']}，净收益{z['net_returns_pct']}。")
lines+=['','18份首次资金费来源均保留原SHA/首次UTC/真实time-rate-mark。18来源此前三原永续各有6个唯一键，本轮各0且日事件均0；全链唯一键均检查，无资金费或决策提前/重复。下一窗口新捕获的真实资金费保留首次来源，仅按各原账户自己的时间边界待计，不提前入账。SMA只读既有真实full81并严格核对旧80/79/78/77/76前缀，保持原Float、SMA65/1%、10bp、75:25与2027-03-31终止计划；不重开、不在截止强平。旧四账户是延迟shadow，不能充当paper10真实报价模拟。',f"下一窗口：SMA/候选{h['next_SMA_single_window_utc']}；L4/FEWM{h['next_L4_FEWM_window_utc']}。实际新资金费待计{nextfund}，日事件均0；下一SMA仅mark但需重绑定本轮状态和full81，未来Nov30每日需闭合full82。",f"完整读取既往{ctx['registry_events']}事件/{ctx['registry_ids']}ID与{len(ctx['prior_conclusions_read'])}份结论；初始16缺真实结果0。24ID/48事件全部finish，正负结果保留。已保存每个spec、数据SHA、实际命令UTC/退出码、成功/失败HTTP、完整账本及核验代码。工程和数据访问状态以本轮实际命令及HTTP回执为准；无已完成金融或账户重跑。"]
parentrows=[c for c in r['configs'].values() if c['scope']=='parent'];distinct=len({tuple(c['scenes'][k]['NAV_sha256_f64le'] for k in ['1','2','3']) for c in parentrows});lines+=['',f"八个新父图共有{distinct}条不同的完整成本净值路径；ETH预算比轴是否有效见joint_economic_review.json的真实决策/资金费机制比较，定义数量不当作独立试验数。",f"规范研究定义数（排除观察）：{ctx['canonical_research_definitions_excluding_observations']}→{ctx['canonical_research_definitions_excluding_observations']+12}；含无结果定义，不当作已完成或独立试验数。多重选择偏差、DSR/PBO和独立未来显著性未证。",'各新配置的月折、最近40天五日折和局部邻域比例：']
for c in r['configs'].values():lines.append(f"- {c['name']}：月折{c['positive_complete_30d_folds_1x']}/13（要求10）；近期正收益折{c['recent40_positive_5d_folds_by_cost']}（各成本要求6/8）；局部严格比例{c['sensitivity']['local_recent_allcost_qualifying_fraction']:.3f}（要求0.6）。")
lines+=['','下一批依据：next_future_direction_predeclaration.json在当前结果前固定BTC入场波动上限0.026875/0.0275/0.028125与同组ETH资金费预算比；完整固定旧参数、资本和原始[1,1]，若本轮ETH组件已完成则优先复用。每个真正新配置仍须下轮按完整登记查重、保存spec、成功reserve后再运行；本轮没有计算下轮信号/现金流。']
(R/'result.md').write_text('\n'.join(lines)+'\n');(R/'reproduction.md').write_text('固定目录 /home/desktop/Documents/Codex/EquiTide；解释器 /home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B。实际命令及UTC/退出码见command_receipts。全部12配置先reserve，再run.py evaluate：两BTC与两ETH新组件按实际逐事件数量/成本/资金费/独立保证金核算，八父图按共同时间轴相加完整金额净值；逐一finish。audit.py只读实际决策/成交/资金费/状态段重建NAV，audit_forward.py核对原Float账户；不得重跑已有金融或账户窗口。registry_records.jsonl原字节保存48事件。数据/源码/旧账户SHA见code_binding_before_evaluation.json；真实成功/失败HTTP见raw_evidence_index.json和read_failures.json。\n')
print(json.dumps({'collected':True,'new_native':4,'new_parents':8,'finished_IDs':24,'current_funding':counts,'next_pending':nextfund,'qualified_allcost_improving':len(qualified),'distinct_parent_paths':distinct},ensure_ascii=False),flush=True)
