"""Reserve every missing BTC V x entry-volatility-cap configuration independently."""
import json,subprocess,sys
from pathlib import Path
ROOT=Path.cwd();R=Path(__file__).resolve().parent;batch=json.loads((R/'batch.json').read_text());rows=[]
for x in batch:
 p=subprocess.run([sys.executable,'-B','research/automation/registry.py','reserve',x['spec']],cwd=ROOT,capture_output=True,text=True);z={'name':x['name'],'fingerprint':x['fingerprint'],'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr};rows.append(z);print(json.dumps(z),flush=True);assert p.returncode==0 and p.stdout.strip()==x['fingerprint']
(R/'reserve_receipts.json').write_text(json.dumps({'passed':True,'config_count':len(rows),'reserve_commands':rows,'no_calculation_before_all_reserves':True},ensure_ascii=False,indent=2)+'\n')
