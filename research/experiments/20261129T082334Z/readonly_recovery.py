"""Run separately bound readonly accounting checks with the one resolved transport failure still visible."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');mode=sys.argv[1]
b=rd(R/('readonly_recovery_binding_'+mode+'.json'));assert b['bound_before_execution'] and sha(Path(__file__))==b['wrapper_sha256'] and sha(ROOT/b['original_source'])==b['original_source_sha256'] and sha(ROOT/b['adapted_source'])==b['adapted_source_sha256']
for p,h in b['immutable_inputs_sha256'].items():assert sha(ROOT/p)==h,p
v=rd(R/'forward_tls_recovery_verification.json');assert v['passed'] and v['account_calculation_executions']==1 and v['completed_account_window_replays']==0 and rd(R/'command_receipts/forward_recovered.json')['passed'];assert not rd(R/'command_receipts/forward.json')['passed']
assert sha(R/'report.json')==b['financial_report_sha256'] and sha(R/'forward_report.json')==b['SMA_report_sha256'];source=(ROOT/b['adapted_source']).read_text();sys.path.insert(0,str(R));exec(compile(source,str(ROOT/b['original_source']),'exec'),{'__file__':str(ROOT/b['original_source']),'__name__':'__main__'})
assert sha(R/'report.json')==b['financial_report_sha256'] and sha(R/'forward_report.json')==b['SMA_report_sha256']
if mode=='collect':
 p=R/'read_failures.json';d=rd(p)
 for item in rd(R/'forward_transport_attempts.json'):
  if item['http_status']!=200 or item['curl_exit_code']:d['facts'].append({**item,'resolved_within_same_capture':False,'resolved_by_separately_bound_capture_resume':True,'recovery_verification':'forward_tls_recovery_verification.json','completed_account_window_replayed':False})
 d['resolved_native_failures']=[{'phase':'forward','receipt':'command_receipts/forward.json','effective_receipt':'command_receipts/forward_recovered.json','account_calculation_completed_before_failure':False}];put(p,d)
 p=R/'result.md';p.write_text(p.read_text()+'\nSMA传输恢复：最初3次TLS握手失败发生在HTTP及账本计算前；失败命令/响应保留，另绑定同URL、保持证书校验的采集恢复器。只复用3个已reserve的ID，原Float账本计算首次成功执行1次，随后原只读审计及finish通过。没有重跑研究或已完成账户窗口，详见forward_tls_recovery_verification.json。\n')
elif mode=='checks':
 p=R/'validation_gate.json';d=rd(p);d['resolved_native_phase_failures']=['forward'];d['effective_forward_receipt']='command_receipts/forward_recovered.json';d['SMA_account_calculation_executions']=1;d['first_failed_capture_preserved']=True;put(p,d)
else:raise ValueError(mode)
print('PASS readonly recovery adapter',mode,'; original failure remains recorded; no model or account execution')
