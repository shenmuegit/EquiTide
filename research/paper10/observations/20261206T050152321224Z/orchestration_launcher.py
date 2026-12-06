import os,sys,json,hashlib,subprocess,fcntl,importlib.util,urllib.request
from pathlib import Path
R=Path.cwd()
assert str(R)=='/home/desktop/Documents/Codex/EquiTide'
assert subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip()==str(R)
spec=importlib.util.spec_from_file_location('paper10_forward_executor',R/'research/paper10/run.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
sys.path.insert(0,str(R/'research/paper10/validation'))
import curl_public_get
urllib.request.urlopen=curl_public_get.urlopen
original_flock=fcntl.flock
branch_inode=(R/'research/automation/branch.lock').stat().st_ino
def serialized_flock(fd,operation):
 if os.fstat(fd if isinstance(fd,int) else fd.fileno()).st_ino==branch_inode and operation & fcntl.LOCK_EX:
  print('WAITING_FOR_SHARED_BRANCH_LOCK; no account or registry writes before acquisition',flush=True)
  original_flock(fd,fcntl.LOCK_EX)
  print('SHARED_BRANCH_LOCK_ACQUIRED',flush=True)
 else:original_flock(fd,operation)
fcntl.flock=serialized_flock
original_plan=m.ensure_plan
def synchronized_plan():
 assert subprocess.check_output(['git','branch','--show-current'],text=True).strip()=='main'
 assert not subprocess.check_output(['git','diff','--name-only'],text=True).strip()
 assert not subprocess.check_output(['git','diff','--cached','--name-only'],text=True).strip()
 env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GIT_SSH_COMMAND='ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15')
 subprocess.run(['git','fetch','git@github.com:shenmuegit/EquiTide.git','refs/heads/main:refs/remotes/origin/main'],env=env,check=True,timeout=90)
 subprocess.run(['git','merge','--ff-only','origin/main'],check=True)
 assert subprocess.check_output(['git','rev-parse','HEAD'],text=True)==subprocess.check_output(['git','rev-parse','origin/main'],text=True)
 p=original_plan();assert p['_sha256']=='383cbfe8544627e05ff498ae4f803dbc3ccfd24753311add9cba2f5aa064e34f'
 assert p['source_pin']=='4e8f986601e8e0fafb15c521dcfd9d657dc7ccc2'
 sources={x['source_path']:x['source_sha256'] for x in p['portfolios']}
 sources.update({x['source_path']:x['source_sha256'] for x in p['components'].values()})
 for path,want in sources.items():
  raw=subprocess.check_output(['git','show',p['source_pin']+':'+path])
  assert hashlib.sha256(raw).hexdigest()==want and (R/path).read_bytes()==raw,path
 for path,want in p['frozen_reused_code_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==want,path
 subprocess.run([sys.executable,'research/paper10/check.py'],check=True)
 print('PAPER10_PREFLIGHT_SYNCHRONIZED_UNDER_EXECUTOR_LOCK',flush=True)
 return p
m.ensure_plan=synchronized_plan
sys.argv=[str(R/'research/paper10/run.py'),'--hold-lock']
print('PAPER10_NATIVE_PID='+str(os.getpid()),flush=True)
m.main()
