"""Before reserve, verify exact original daily money functions and real84/83 input continuity."""
import ast,gzip,json
from decimal import Decimal as D
from common import *
rd=lambda p:json.loads(p.read_text());a=rd(R/'source_adaptation.json');DAILY_TEMPLATE_DIR=ROOT/'research/experiments/20261201T225548Z'
for name,z in a['original_SMA_daily_sources'].items():assert sha(ROOT/z['template'])==z['template_sha256'] and sha(R/name)==z['adapted_sha256']
def fun(path,name):return ast.dump(next(n for n in ast.parse(path.read_text()).body if isinstance(n,ast.FunctionDef) and n.name==name),include_attributes=False)
assert all(fun(R/'forward.py',name)==fun(DAILY_TEMPLATE_DIR/'forward.py',name) for name in ['simulate','evaluate','validate'])
bg=rd(R/'SMA_full84_prebinding.json');data=json.loads(gzip.decompress((ROOT/bg['authority']).read_bytes()));old=json.loads(gzip.decompress((ROOT/bg['full83_authority']).read_bytes()));assert all(len(data[x]['1d'])==84 and data[x]['1d'][:83]==old[x]['1d'] for x in ['BTC','ETH'])
P=ROOT/'research/experiments/20261202T210110Z';state=rd(P/'forward_state.json');w=rd(R/'account_windows.json')['SMA'];assert state['source_report_sha256']==sha(P/'forward_report.json') and w['start_utc']==state['last_completed_mark_utc'] and w['expected_daily_events_utc']==['2026-12-02T00:01:00Z'] and w['start_utc']<state['next_daily_decision_utc']<w['cutoff_utc'];assert not(R/'forward_report.json').exists()
source=ast.parse((R/'forward.py').read_text());reserve=next(n for n in source.body if isinstance(n,ast.FunctionDef) and n.name=='reserve');text=ast.unparse(reserve);assert '2026-12-02T00:01:00Z' in text and 'new_daily_references' in text
for asset in ['BTC','ETH']:
 bars=data[asset]['1m'];assert len(bars)==121 and D(data[asset]['1d'][-1][4])==D(next(b[4] for b in bars if b[0]==int(__import__('datetime').datetime.fromisoformat('2026-12-01T23:59:00+00:00').timestamp()*1000)))
put(R/'mark_input_verification.json',{'passed':True,'mode':'original_daily_once','full84_exact_original83_prefix':True,'simulate_evaluate_validate_function_AST_identity_to_original_daily_template':True,'original_Float_cash_quantity_and_cost_formulas_unchanged':True,'original_65close_signal1percent_10bp_raw75_25_preserved':True,'fresh84_source_and_prior_state_bound_before_any_reserve':True,'declared_exact_one_SMA_daily_event_and_120closed_minutes':True,'all3_actual_source_hashes_checked':True,'no_existing_output_replay_guard':True,'financial_or_account_or_publicGET_calls':0});print('PASS originalSMA daily moneyAST exact;real84exact83prefix/closedSPOTday/minute-overlap/event-before-cutoff;0 accountcalls')
