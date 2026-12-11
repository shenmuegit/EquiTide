"""Verified TLS public GET transport only; unchanged original incremental observer."""
import gzip,hashlib,json,subprocess,sys,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent;SOURCE=ROOT/'research/experiments/20261026T110637Z'
sys.path.insert(0,str(SOURCE));import prospective_observer as obs
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
PID=json.loads((R/'startup.json').read_text())['branch_lock_broker_pid']
WIN=json.loads((R/'account_windows.json').read_text())['candidate']
assert obs.POINTER.exists() and not(R/'candidate_observation').exists();oldpoint=json.loads(obs.POINTER.read_text());assert oldpoint['cutoff_ns']==obs.c.ns(WIN['start_utc']);attempts=[]
put(R/'candidate_transport_retry_plan.json',{'frozen_utc':datetime.now(timezone.utc).isoformat(),'changes':'Only public GET uses compressed verifiedTLS and separate bounded30secondattempts;original observer/core strategy,registration,quantity,cost,funding,risk and state transitions unchanged.','source_hashes':{str(p.relative_to(ROOT)):sha(p) for p in [SOURCE/'prospective_core.py',SOURCE/'prospective_observer.py']},'previous_shared_pointer_sha256':sha(obs.POINTER),'previous_pointer':oldpoint,'cutoff_utc':WIN['cutoff_utc'],'new_window_before_capture':True})
def request(path,params,rawdir,receipts):
 url='https://fapi.binance.com'+path+('?' + urllib.parse.urlencode(params) if params else '')
 for attempt in range(3):
  started=datetime.now(timezone.utc).isoformat();cmd=['curl','--ipv4','--compressed','--http1.1','--tlsv1.2','--tls-max','1.2','--silent','--show-error','--connect-timeout','10','--max-time','30','--user-agent','EquiTide-ReadOnly-Research/1.0','--write-out','\n%{http_code}',url];z=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=70);body,code=z.stdout.rsplit(b'\n',1) if b'\n' in z.stdout else (z.stdout,b'000');p=rawdir/f'http_attempt_{len(attempts):04d}.gz';p.write_bytes(gzip.compress(body,mtime=0));item={'url':url,'started_utc':started,'http_status':int(code),'raw':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':len(body),'transport':'curl compressed verifiedTLSmin1.2,separate bounded attempts','curl_exit_code':z.returncode,'stderr':z.stderr.decode(errors='replace')};attempts.append(item);put(R/'candidate_transport_attempts.json',attempts);print('CAPTURE_HTTP',len(attempts),int(code),z.returncode,flush=True)
  if z.returncode==0 and int(code)==200:
   data=json.loads(body);receipts.append(item);return data
 receipts.append(item);raise RuntimeError('Public GET failed three bounded attempts;original account preserved')
# Fresh round uses original capture directory; it creates the packet destination before any request.
obs.request=request
def capture(cutoff,previous,binding,rawdir,receipts):
 proof=json.loads((R/'prebound_candidate_input_verification.json').read_text());path=ROOT/proof['packet'];assert proof['passed'] and sha(path)==proof['packet_sha256'];packet=json.loads(gzip.decompress(path.read_bytes()));assert packet['cutoff_ns']==cutoff and packet['plan_sha256']==binding['plan_sha256'];obs.c.check_window(previous,cutoff,obs.now());obs.c.normalize(packet,previous,binding)
 for item in packet['provenance']:assert sha(ROOT/item['raw'])==item['sha256']
 rawdir.mkdir(parents=True,exist_ok=False);receipts.extend(json.loads(json.dumps(packet['provenance'])));return packet
obs.capture=capture
sys.argv=[str(SOURCE/'prospective_observer.py'),'run','--round',R.name,'--cutoff',WIN['cutoff_utc'],'--lock-pid',str(PID)];obs.main()
