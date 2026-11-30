"""Read saved actual results and registry metadata for the next round; no strategy or account execution."""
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
actual=[x for row in rows for x in row['active_or_actual_matches'] if x['result_available']];assert len(actual)==2 and all(x['report']==rel(R/'report.json') for x in actual)
lookup={'passed':True,'recorded_utc':now(),'scope':'End-of-round metadata refresh, after all current results finish','declaration_sha256':sha(R/'next_future_direction_predeclaration.json'),'prior_before_current_outcomes_lookup':rel(R/'future_native_definition_lookup.json'),'rows':rows,'current_actual_ETH_banks_to_reuse_next':actual,'new_financial_or_account_or_publicGET_evaluations':0,'selection_values_unchanged_since_before_current_outcomes':True,'must_refresh_registry_again_next_round_before_reserve':True};put(R/'future_native_definition_end_of_round_lookup.json',lookup)
h=rd(R/'next_definition_handoff.json');h.update(pre_current_reservations_registry_lookup=rel(R/'future_native_definition_lookup.json'),end_of_round_metadata_lookup=rel(R/'future_native_definition_end_of_round_lookup.json'),end_of_round_metadata_lookup_sha256=sha(R/'future_native_definition_end_of_round_lookup.json'),end_of_round_actual_future_native_matches=2,current_actual_ETH_banks_to_reuse_next=actual);put(R/'next_definition_handoff.json',h)
n=rd(R/'next_research_state.json');n['next_definition_handoff_sha256']=sha(R/'next_definition_handoff.json');n['end_of_round_next_native_metadata_lookup']=rel(R/'future_native_definition_end_of_round_lookup.json');put(R/'next_research_state.json',n)
s=rd(R/'saved_sensitivity_review.json');assert s['passed'] and s['report_sha256']==financial_before and len(s['adjacent_edge_sharpe_warning'])==1
text=(R/'result.md').read_text();marker='补充只读敏感性与下轮交接核验：';assert marker not in text
text+='\n'+marker+'预定父组合9点、BTC原生3点、ETH原生3点，在1/2/3倍成本下正Sharpe比例均为100%；该全期指标不能抵消ETH近期门槛失败。全体16条相邻边的绝对Sharpe变化样本标准差为0.0866961493，其中BTC门槛0.02875至0.03的变化0.2768359037超过2倍标准差，已保留敏感性警告。这里只验证预定局部邻域，ETH预算轴净值完全不变，未证明独立稳健性；固定BTC/ETH币种结论不推广到其他或退市资产。详见saved_sensitivity_review.json及全部逐折CSV。\n'
text+='结束时只读完整登记复查确认，下轮声明中的两个ETH预算组件已有本轮真实结果，应直接复用；两个BTC波动上限请求仍无实际或在执行匹配。参数值保持本轮结果前声明，下轮仍需刷新完整登记查重及reserve。19份真实资金费首次来源均保存；最新08:00:00.002 UTC来源本轮各账户均尚未入账，下轮按原账户边界只给L4/FEWM各6行，不能给候选账户提前入账。\n';(R/'result.md').write_text(text)
assert financial_before==sha(R/'report.json') and sma_before==sha(R/'forward_report.json')
put(R/'final_handoff_note_verification.json',{'passed':True,'recorded_utc':now(),'post_evaluation_readonly_source':rel(Path(__file__)),'post_evaluation_readonly_source_sha256':sha(Path(__file__)),'financial_report_sha256_unchanged':financial_before,'SMA_report_sha256_unchanged':sma_before,'future_actual_native_matches':len(actual),'bound_declaration_unchanged':sha(R/'next_future_direction_predeclaration.json')==rd(R/'code_binding_before_evaluation.json')['immutable_source_sha256'][rel(R/'next_future_direction_predeclaration.json')],'new_financial_or_account_or_publicGET_evaluations':0})
print(json.dumps({'passed':True,'end_of_round_future_actual_ETH_matches':len(actual),'new_evaluations':0,'financial_and_SMA_reports_unchanged':True,'sensitivity_warning_disclosed':True}))
