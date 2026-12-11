"""Capture and bind actual closed LF inputs before reserve; never decide, trade or advance."""
import ast,copy,gzip,hashlib,importlib.util,json,subprocess,sys,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;P=ROOT/'research/experiments/20261210T212546Z';SOURCE=ROOT/'research/experiments/20261031T174613Z/prospective_l4';rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');before=sha(ROOT/'research/automation/registry.jsonl');assert not (R/'reserve_batches').exists() and not(R/'l4h02_observation').exists() and not(R/'fewm_observation').exists();pid=rd(R/'startup.json')['branch_lock_broker_pid']
sys.path.insert(0,str(SOURCE));import observer as obs
obs.owner(pid);lp=rd(R/'l4h02_resume_plan.json');pointer,state=obs.prior(obs.c.bindings());assert pointer==lp['previous_pointer'];cut=obs.c.ns(lp['cutoff_utc']);assert cut==obs.c.ns(rd(R/'account_windows.json')['fewm']['cutoff_utc'])
# Reuse only the prior audited three-attempt public transport function, not its observer invocation.
tree=ast.parse((P/'observe_l4h02.py').read_text());node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='request');ns={**globals(),'datetime':datetime,'timezone':timezone};exec(compile(ast.Module(body=[node],type_ignores=[]),'<unchanged bounded verified public GET function>','exec'),ns);obs.request=ns['request'];receipts=[];rawdir=ROOT/'data/raw/binance/l4h02_preflight'/R.name
dest=R/'prebound_LF_market_packet.json.gz'
if dest.exists():
 packet=json.loads(gzip.decompress(dest.read_bytes()));receipts=packet['provenance'];assert packet['cutoff_ns']==cut;obs.c.normalize(packet,state,obs.c.bindings())
else:
 packet=obs.capture(cut,state,obs.c.bindings(),rawdir,receipts);dest.write_bytes(gzip.compress(obs.c.canonical(packet),mtime=0))
def verify_http_receipts(rows):
 last={z['url']:z for z in rows};assert len(last)==8 and all(z['http_status']==200 and z['curl_exit_code']==0 for z in last.values())
 for z in rows:assert sha(ROOT/z['raw'])==z['sha256']
 assert all(sum(z['url']==url for z in rows)<=3 for url in last)
 return sum(z['http_status']!=200 or z['curl_exit_code']!=0 for z in rows)
failed_attempts=verify_http_receipts(receipts);assert json.loads(gzip.decompress(dest.read_bytes()))==packet
# Own FEWM state is used to validate the same real data, without importing or executing its observer.
fsource=ROOT/'research/experiments/20261104T201939Z/prospective_fewm/core.py';spec=importlib.util.spec_from_file_location('pre_reserve_fewm_real_input_kernel',fsource);fc=importlib.util.module_from_spec(spec);sys.modules[spec.name]=fc;spec.loader.exec_module(fc);fp=rd(ROOT/'research/automation/fewm_forward_latest.json');fs=rd(ROOT/fp['state']);fb=fc.bindings();fpacket=copy.deepcopy(packet);fpacket['plan_sha256']=fb['plan_sha256'];fc.normalize(fpacket,fs,fb)
w=rd(R/'account_windows.json');old={'first_complete30d_boundary_utc':'2026-12-05T00:01:00Z'};assert w['fewm']['expected_daily_events_utc']==w['l4h02']['expected_daily_events_utc']==['2026-12-10T00:01:00Z'] and w['fewm']['expected_funding_records']==w['l4h02']['expected_funding_records']==6

# Verify exact current settlement fields from the saved real packet;no observer invocation.
found=[]
def walk_fields(x):
 if isinstance(x,dict):
  if 'fundingTime' in x and 'fundingRate' in x and 'markPrice' in x:found.append(x)
  for v in x.values():walk_fields(v)
 elif isinstance(x,list):
  for v in x:walk_fields(v)
walk_fields(packet)
for a,xs in w['fewm']['expected_funding_by_asset'].items():
 for z in xs:assert z in found

# Bind exact original daily payloads/kernel sources for each own account before ANY current reserve.
daily_ns=obs.c.ns(w['l4h02']['expected_daily_events_utc'][0]);details={}
for account,kernel,ownpacket,ownstate,bind,source in [('l4h02',obs.c,packet,state,obs.c.bindings(),SOURCE),('fewm',fc,fpacket,fs,fb,fsource.parent)]:
 lo0,cut0,actions,contexts=kernel.normalize(ownpacket,ownstate,bind);days=sorted(t for t,code in actions if code==5);assert days==[daily_ns] and sum(code==4 for t,code in actions)==1 and sum(code in [5,6,7] for t,code in actions)==3 and all(t<daily_ns for t,code in actions if code==4);payloads=actions[(daily_ns,5)];assert set(payloads)=={'BTC','ETH'} and all(len(v['closes'])>=33 and kernel.D(v['ADV'])>0 and kernel.D(v['price'])>0 for v in payloads.values());files={rel(p):sha(p) for p in source.iterdir() if p.is_file() and p.suffix in ['.py','.json']};details[account]={'own_previous_state_sha256':sha(ROOT/(lp['previous_pointer']['state'] if account=='l4h02' else fp['state'])),'frozen_plan_sha256':bind['plan_sha256'],'frozen_kernel_sources_sha256':files,'actual_daily_timestamp_ns':daily_ns,'actual_daily_payloads':payloads,'actual_funding_timestamps_ns':sorted(t for t,code in actions if code==4),'prior_held_signed_units':{a:{k:v['signed_units'] for k,v in books.items()} for a,books in ownstate['books'].items()},'daily_actions_are_input_payloads_only_no_signal_or_execution':True}
put(R/'current_LF_midnight_input_binding.json',{'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_ANY_current_reserve':True,'actual_real_packet':rel(dest),'packet_sha256':sha(dest),'own_frozen_daily_sources_and_payloads':details,'current_expected_funding':{a:w[a]['expected_funding_records'] for a in ['l4h02','fewm']},'financial_or_account_or_GET_evaluations':0})

assert sha(ROOT/'research/automation/registry.jsonl')==before and sha(ROOT/fp['state'])==fp['state_sha256'];binding=rd(R/'original_accounts_binding.json');binding['sources_sha256'][rel(dest)]=sha(dest)
for row in receipts:binding['sources_sha256'][row['raw']]=row['sha256']
for q in [P/'fewm_30day_recovery_verification.json',R/'fewm_completed_fold_audit_plan.json',R/'audit_fewm_30day_recovery.py',R/'bind_fewm_audit.py']:binding['sources_sha256'][rel(q)]=sha(q)
put(R/'prebound_LF_input_verification.json',{'passed':True,'recorded_utc':datetime.now(timezone.utc).isoformat(),'before_any_current_reserve_or_account_execution':True,'packet':rel(dest),'packet_sha256':sha(dest),'actual_public_HTTP_receipts':receipts,'successful_unique_GET_pages':8,'actual_failed_attempts_retained':failed_attempts,'L4_and_FEWM_own_normalizers_validated':True,'own_previous_FEWM_state':fp['state'],'own_previous_FEWM_state_sha256':fp['state_sha256'],'next_first_completed_month_fold_UTC':old['first_complete30d_boundary_utc'],'predeclared_readonly_audit_source_sha256':sha(R/'audit_fewm_30day_recovery.py'),'unmodified_original_auditor_sha256':sha(R/'audit_incremental.py'),'preprocessing_only_no_signal_evaluation_or_account_advance':True,'financial_or_account_evaluations':0});binding['sources_sha256'][rel(R/'current_LF_midnight_input_binding.json')]=sha(R/'current_LF_midnight_input_binding.json');binding['sources_sha256'][rel(R/'prebound_LF_input_verification.json')]=sha(R/'prebound_LF_input_verification.json');put(R/'original_accounts_binding.json',binding);print(json.dumps({'captured_and_bound':True,'HTTP_pages':len(receipts),'packet_bytes':dest.stat().st_size,'registry_unchanged':True,'financial_or_account_executions':0}),flush=True)
