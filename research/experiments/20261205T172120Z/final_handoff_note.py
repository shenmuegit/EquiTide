"""Refresh complete registry metadata and annotate saved results; no strategy or account execution."""
import hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'research/automation'));import registry
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));now=lambda:datetime.now(timezone.utc).isoformat().replace('+00:00','Z');put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
financial_before=sha(R/'report.json');sma_before=sha(R/'forward_report.json');records=registry.read_records(ROOT/'research/automation/registry.jsonl');decl=rd(R/'next_future_direction_predeclaration.json');rows=[]
for req in decl['complete_native_requests']:
 q=req['complete_parameters'];matches=[]
 for fp,z in records.items():
  sp=z.get('spec',{});old=sp.get('parameters',{})
  if sp.get('universe')==req['universe'] and all(q.get(k)==old.get(k) for k in set(q)|set(old) if k not in {'persistence','prior_370day_source_fingerprint'}):
   item={'fingerprint':fp,'status':z['status'],'result_available':z.get('result_available',False),'report':z.get('report'),'report_sha256':z.get('report_sha256')}
   if item['result_available']:assert sha(ROOT/item['report'])==item['report_sha256']
   matches.append(item)
 rows.append({'asset':req['asset'],'axis':req['axis'],'value':req['value'],'complete_parameter_matches':matches,'active_or_actual_matches':[x for x in matches if x['result_available'] or x['status']=='reserved']})
actual=[x for row in rows for x in row['active_or_actual_matches'] if x['result_available']]
lookup={'passed':True,'recorded_utc':now(),'scope':'End-of-round metadata refresh after all current results finish','declaration_sha256':sha(R/'next_future_direction_predeclaration.json'),'prior_before_current_outcomes_lookup':rel(R/'future_native_definition_lookup.json'),'rows':rows,'existing_actual_native_banks_to_reuse_next':actual,'new_financial_or_account_or_publicGET_evaluations':0,'selection_values_unchanged_since_before_current_outcomes':True,'must_refresh_registry_again_next_round_before_reserve':True};put(R/'future_native_definition_end_of_round_lookup.json',lookup)
h=rd(R/'next_definition_handoff.json');h.update(pre_current_reservations_registry_lookup=rel(R/'future_native_definition_lookup.json'),end_of_round_metadata_lookup=rel(R/'future_native_definition_end_of_round_lookup.json'),end_of_round_metadata_lookup_sha256=sha(R/'future_native_definition_end_of_round_lookup.json'),end_of_round_actual_future_native_matches=len(actual),existing_actual_native_banks_to_reuse_next=actual);put(R/'next_definition_handoff.json',h)
n=rd(R/'next_research_state.json');n['next_definition_handoff_sha256']=sha(R/'next_definition_handoff.json');n['end_of_round_next_native_metadata_lookup']=rel(R/'future_native_definition_end_of_round_lookup.json');put(R/'next_research_state.json',n)
s=rd(R/'saved_sensitivity_review.json');assert s['passed'] and s['report_sha256']==financial_before;warning_count=len(s['adjacent_edge_sharpe_warning']);aw=rd(R/'account_window_verification.json');nextfund=rd(R/'next_window_funding_lookup.json')['own_next_window_pending_counts'];text=(R/'result.md').read_text();marker='补充只读敏感性与下轮交接核验：';assert marker not in text
scores=[{k:x[k] for k in ['grid','cost','positive_sharpe_fraction','strict_recent_6of8_and_positive_fraction','distinct_current_allcost_paths']} for x in s['rows']]
text+='\n'+marker+'全部已登记网格正Sharpe比例、近期合格比例及真实路径数见saved_sensitivity_review.json；全期正Sharpe不能代替近期一致性。全体16条相邻边的绝对Sharpe变化样本标准差为'+str(s['edge_absolute_sharpe_change_sample_std'])+'，保留'+str(warning_count)+'处超过2倍标准差的警告。这里只验证预定局部邻域，完整路径数与变化机制见保存结果，定义数量不是独立试验数；固定BTC/ETH结论不推广至其他或退市资产。\n'
text+='下一批元数据备选为结果前固定的BTC确认回看天数 × ETH EWM窗口，确认门槛固定25bp；须结合本轮结论另行选择方向，不要求机械继续。结束时完整登记只读复查发现'+str(len(actual))+'项已有真实组件匹配，须复用；其他请求下轮先刷新查重、保存完整spec并reserve。本轮'+str(rd(R/'all_actual_funding_prebinding.json')['source_count'])+'份既往真实资金费首次来源均保留，下一状态保留'+str(n['UTC_midnight_handoff']['retained_first_actual_funding_source_count'])+'份真实首次来源，本轮各账户实际资金费行数'+str(aw['current_funding_records_by_account'])+'；既往Nov29_08:00:00.002 UTC全链唯一键数'+str(aw['actualNov29_08_unique_counts'])+'，下轮待计'+str(nextfund)+'，按原账户边界继续，禁止提前入账或重复。\n';(R/'result.md').write_text(text)
assert financial_before==sha(R/'report.json') and sma_before==sha(R/'forward_report.json')
put(R/'final_handoff_note_verification.json',{'passed':True,'recorded_utc':now(),'post_evaluation_readonly_source':rel(Path(__file__)),'post_evaluation_readonly_source_sha256':sha(Path(__file__)),'financial_report_sha256_unchanged':financial_before,'SMA_report_sha256_unchanged':sma_before,'future_actual_native_matches':len(actual),'bound_declaration_unchanged':sha(R/'next_future_direction_predeclaration.json')==rd(R/'code_binding_before_evaluation.json')['immutable_source_sha256'][rel(R/'next_future_direction_predeclaration.json')],'new_financial_or_account_or_publicGET_evaluations':0})
print(json.dumps({'passed':True,'end_of_round_future_actual_native_matches':len(actual),'new_evaluations':0,'financial_and_SMA_reports_unchanged':True,'sensitivity_warnings_disclosed':warning_count}))
