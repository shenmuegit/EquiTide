"""Read saved actual results, reconcile all GET attempts and clarify the next predeclared batch."""
import copy,json,gzip,hashlib
from common import *
rd=lambda p:json.loads(p.read_text());bind=rd(R/'final_readonly_review_binding.json');assert bind['bound_before_execution'] and sha(Path(__file__))==bind['source_sha256']
for p,h in bind['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
r=rd(R/'report.json');eco=rd(R/'joint_economic_review.json');p=rd(R/'plan.json');records={};copies=rd(R/'raw_evidence_index.json');seen={z['original_path'] for z in copies['artifacts']}
def visit(x,origin):
 if isinstance(x,list):
  for z in x:visit(z,origin)
 elif isinstance(x,dict):
  if 'raw' in x and 'http_status' in x and ('curl_exit_code' in x or 'transport' in x):
   path=ROOT/x['raw'];assert sha(path)==x['sha256'];key=(x['raw'],x.get('started_utc'),x.get('url'));item={'receipt':origin,**x}
   if key in records:assert records[key]['http_status']==item['http_status']
   else:records[key]=item
   if x['raw'] not in seen:
    dest=R/'retained_raw'/(x['sha256']+'.gz')
    if not dest.exists():dest.write_bytes(path.read_bytes())
    assert sha(dest)==x['sha256'];copies['artifacts'].append({'original_path':x['raw'],'committed_copy':rel(dest),'sha256':x['sha256'],'bytes':path.stat().st_size,'actual_publicGET_attempt':True});seen.add(x['raw'])
  for z in x.values():
   if isinstance(z,(dict,list)):visit(z,origin)
for file in [*sorted(R.glob('*transport_attempts.json')),*[R/(a+'_observation/input_manifest.json') for a in ['l4h02','fewm','candidate']]]:visit(rd(file),rel(file))
# Current original observer response provenance contains retry attempts as well as HTTP200 pages.
current=[z for z in records.values() if R.name in z['raw']];failed=[z for z in current if z['http_status']!=200 or z.get('curl_exit_code',0)]
for name in ['read_failures.json','transport_failure_verification.json']:
 dest=R/('initial_'+name);assert not dest.exists();dest.write_bytes((R/name).read_bytes())
f=rd(R/'read_failures.json');f.update(facts=failed,all_actual_failed_GET_count=len(failed),actual_GET_attempt_count=len(current),actual_response_provenance_deduplicated=True,original_observer_attempts_included=True,earlier_incomplete_index_preserved=rel(R/'initial_read_failures.json'));put(R/'read_failures.json',f)
copies.update(distinct_copies=len({z['committed_copy'] for z in copies['artifacts']}),total_distinct_bytes=sum(f.stat().st_size for f in (R/'retained_raw').iterdir()),all_actual_failed_publicGET_bytes_retained=True);put(R/'raw_evidence_index.json',copies)
put(R/'transport_failure_verification.json',{'passed':True,'saved_actual_attempts_only':True,'actual_GET_attempt_count':len(current),'failed_publicGET_count':len(failed),'all_actual_original_observer_provenance_included':True,'exact_HTTP_raw_hashes_checked':True,'earlier_index_preserved':rel(R/'initial_transport_failure_verification.json'),'new_publicGET_or_financial_or_account_calls':0})
parents=[c for c in r['configs'].values() if c['scope']=='parent'];sigs={tuple(c['scenes'][k]['NAV_sha256_f64le'] for k in ['1','2','3']) for c in parents};assert len(parents)==6 and len(sigs)==2 and len(r['summary']['passed'])==len(r['summary']['rejected'])==3
assert eco['strict_four_metric_improvement_rows']==0 and eco['old_weakly_dominated_rows']==18
nextold=rd(R/'next_research_state.json');nextnew=copy.deepcopy(nextold);frozen=rd(R/'next_future_direction_predeclaration.json');binding=rd(R/'code_binding_before_evaluation.json');assert binding['immutable_source_sha256'][rel(R/'next_future_direction_predeclaration.json')]==sha(R/'next_future_direction_predeclaration.json') and binding['recorded_utc']<r['evaluation_started_utc']
clean={'recorded_utc':now(),'definition_values_fixed_before_current_outcomes':True,'current_before_outcomes_binding':rel(R/'code_binding_before_evaluation.json'),'binding_sha256':sha(R/'code_binding_before_evaluation.json'),'before_outcomes_binding_utc':binding['recorded_utc'],'original_preregistration_file':rel(R/'next_future_direction_predeclaration.json'),'original_preregistration_sha256':sha(R/'next_future_direction_predeclaration.json'),'inherited_recorded_utc_in_original_is_prior_source_declaration_time':frozen['recorded_utc'],'effective_new26_32_definition_evidence_is_current_binding_time':True,'ordered_definition_only_priorities':frozen['ordered_definition_only_priorities'],'complete_next_BTC_native_parameters':[x['complete_parameters'] for x in frozen['BTC_complete_requested_new_native_definitions']],'prospective_representative':{'W':26,'K':36},'default_control':{'W':29,'K':36},'selection_uses_performance':False,'all_next_definitions_require_fresh_complete_registry_check_full_spec_reserve_before_calculation_and_finish':True,'existing_33_completed_days_sufficient_for_L32':33-1-32==0,'no_next_financial_or_account_evaluation':True}
put(R/'next_definition_handoff.json',clean);nextnew['next_definition_handoff']=rel(R/'next_definition_handoff.json');nextnew['next_definition_handoff_sha256']=sha(R/'next_definition_handoff.json');assert all(nextnew[k]==v for k,v in nextold.items());put(R/'next_research_state.json',nextnew)
trials=rd(R/'trial_counts.json');ctx=rd(R/'context.json');trials.update(prior_canonical_research_definitions_excluding_observations=ctx['canonical_research_definitions_excluding_observations'],after_canonical_research_definitions_excluding_observations=ctx['canonical_research_definitions_excluding_observations']+8,canonical_count_policy=ctx['canonical_count_policy'],current_new_parent_distinct_allcost_paths=2,current_new_all_financial_distinct_allcost_paths=4,effective_independent_trial_count_not_estimated=True,DSR_PBO_independent_future_not_proven=True);put(R/'trial_counts.json',trials)
text=(R/'result.md').read_text();assert '\n|类别|' in text and '\nWalk-forward' in text;text+='\n补充核验：六个新父组合只有两条不同的完整成本路径；ETH36/48/60小时变体在本批数据上完全相同，定义数不能当独立有效试验数。全部18条新组合成本行均被同ETH年龄的旧BTC29对照四指标弱支配，没有新增三个成本均优于旧对照的合格方法。热图及14相邻边中有2条Sharpe变化警告，不以此在同一历史上改网。\n'
text+=f"排除观察记录后的规范研究定义数：本轮前{ctx['canonical_research_definitions_excluding_observations']}，本轮后{ctx['canonical_research_definitions_excluding_observations']+8}；这是定义数量，包含无结果定义，不能当作全部已完成回测或独立试验数。DSR/PBO及独立未来显著性未证。\n"
text+=f'公共GET共{len(current)}次实际尝试，失败{len(failed)}次；失败原始字节、UTC和退出码与成功重试均留档。阶段首个完整核算只执行一次，捕获中的网络重试未重复已经完成的账户窗口。旧索引遗漏的原观察器失败尝试已由原provenance补齐，初始索引原样保留。\n'
text+='下一批BTC26/29/32日 × ETH36/48/60小时已在当前结果出现前固定；原声明的recorded_utc继承前轮来源时刻，有效新值事前证据是本轮code_binding_before_evaluation.json，详见next_definition_handoff.json；没有运行下轮策略或现金流。\n';(R/'result.md').write_text(text)
for p,h in bind['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
put(R/'final_saved_result_review.json',{'passed':True,'recorded_utc':now(),'financial_report_sha256_unchanged':sha(R/'report.json'),'SMA_report_sha256_unchanged':sha(R/'forward_report.json'),'new_native_definitions':2,'new_parent_definitions':6,'new_parent_distinct_allcost_NAV_paths':2,'native_statuses':[c['status'] for c in r['configs'].values() if c['scope']=='native'],'historical_passed_parents':3,'historical_rejected_parents':3,'old_same_ETH29_controls_weakly_dominate_all18_cost_rows':True,'new_superior_candidate':False,'actual_failed_GET_attempts_retained':len(failed),'next_old_JSON_fields_preserved':True,'new_financial_or_account_or_publicGET_executions':0})
print(json.dumps({'passed':True,'actual_GET_attempts':len(current),'failed_GET_attempts':len(failed),'distinct_parent_paths':len(sigs),'old29_dominated_rows':eco['old_weakly_dominated_rows'],'new_financial_or_account_calls':0}))
