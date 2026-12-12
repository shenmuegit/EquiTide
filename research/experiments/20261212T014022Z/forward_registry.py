"""Reserve a new original daily cutoff or finish the three actual partial observations."""
import argparse,copy,json
from common import R,ROOT,reg,put,sha,rel,now,call
from datetime import datetime
PREV=ROOT/'research/experiments/20261211T234220Z'
ms=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000)
def reserve():
 import forward
 forward.reserve()
def finish():
 assert json.loads((R/'forward_verification.json').read_text())['passed']
 report=json.loads((R/'forward_report.json').read_text());assert report['cutoff_utc']==json.loads((R/'account_windows.json').read_text())['SMA']['cutoff_utc'];done=[]
 for row in json.loads((R/'forward_batch.json').read_text()):done.append(call('finish',row,'rejected',rel(R/'forward_report.json')));put(R/'forward_finish.json',done)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['reserve','finish']);globals()[p.parse_args().command]()
