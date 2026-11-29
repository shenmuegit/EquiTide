import gzip,hashlib,importlib.util,json,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'research/automation'));import registry as reg
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rel=lambda p:str(p.relative_to(ROOT))
now=lambda:datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
put=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def gzwrite(p,x):p.write_bytes(gzip.compress(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode(),mtime=0))
def module(path,name):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
CORE_PATH=R/'core391_tail_safe.py';core=module(CORE_PATH,'immutable_native_accounting')
MIN,HOUR,DAY=core.MIN,core.HOUR,core.DAY
ENTRIES=[2,2.5,3];EXITS=[.5,1,1.5]
def call(command,row,*args):
 p=subprocess.run([sys.executable,'research/automation/registry.py',command,row['spec'],*args],cwd=ROOT,capture_output=True,text=True);x={'name':row['name'],'fingerprint':row['fingerprint'],'command':command,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr};print(json.dumps(x),flush=True);assert p.returncode==0 and p.stdout.strip()==row['fingerprint'];return x

def verified_pre_reserve_unit_resolution():
    v=json.loads((R/'pre_reserve_unit_resolution.json').read_text())
    assert v['passed'] and v['before_any_current_reserve_or_outcomes'] and v['financial_or_account_calculations_before_resolution']==0
    for q,h in v['immutable_inputs_sha256'].items():assert sha(ROOT/q)==h,q
    failed=json.loads((R/'command_receipts/units.json').read_text());retry=json.loads((R/'command_receipts/pre_reserve_units_retry.json').read_text())
    assert not failed['passed'] and [x['exit_code'] for x in failed['commands']]==[0,1] and Path(failed['commands'][1]['command'][-1]).name=='sizing_units.py'
    assert retry['passed'] and [x['exit_code'] for x in retry['commands']]==[0,0,0,0] and [Path(x['command'][-1]).name for x in retry['commands']]==['parent_units.py','sizing_units.py','audit_axis_units.py','boundary_units.py']
    assert failed['commands'][-1]['finished_utc']<retry['commands'][0]['started_utc']<retry['commands'][-1]['finished_utc']
    assert sha(R/'plan.json')==v['unchanged_preregistered_plan_sha256'] and sha(R/'batch.json')==v['unchanged_preregistered_batch_sha256']
    if (R/'code_binding_before_evaluation.json').exists():
        b=json.loads((R/'code_binding_before_evaluation.json').read_text());assert b['immutable_source_sha256'][rel(R/'pre_reserve_unit_resolution.json')]==sha(R/'pre_reserve_unit_resolution.json') and retry['commands'][-1]['finished_utc']<b['recorded_utc']
    return v

def verified_pre_reserve_adapter_resolution():
    v=json.loads((R/'pre_reserve_adapter_resolution.json').read_text())
    assert v['passed'] and v['before_any_current_reserve_or_outcomes'] and v['financial_or_account_calculations_before_resolution']==0
    for q,h in v['immutable_inputs_sha256'].items():assert sha(ROOT/q)==h,q
    failed=json.loads((R/'command_receipts/planned_sma_units.json').read_text());ok=json.loads((R/'command_receipts/planned_sma_units_recovery.json').read_text())
    assert not failed['passed'] and [x['exit_code'] for x in failed['commands']]==[1] and Path(failed['commands'][0]['command'][-2]).name=='planned_forward_adapter.py'
    assert ok['passed'] and [x['exit_code'] for x in ok['commands']]==[0] and Path(ok['commands'][0]['command'][-2]).name=='planned_forward_adapter.py' and ok['commands'][0]['command'][-1]=='units'
    assert failed['commands'][-1]['finished_utc']<ok['commands'][0]['started_utc']<ok['commands'][-1]['finished_utc']<v['recorded_utc']
    assert sha(R/'plan.json')==v['unchanged_preregistered_plan_sha256'] and sha(R/'batch.json')==v['unchanged_preregistered_batch_sha256']
    if (R/'code_binding_before_evaluation.json').exists():
        b=json.loads((R/'code_binding_before_evaluation.json').read_text());assert b['immutable_source_sha256'][rel(R/'pre_reserve_adapter_resolution.json')]==sha(R/'pre_reserve_adapter_resolution.json') and v['recorded_utc']<b['recorded_utc']
    return v
