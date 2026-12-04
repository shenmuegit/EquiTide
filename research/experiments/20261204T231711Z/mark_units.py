from common import *
import ast,gzip
rd=lambda p:json.loads(p.read_text());bg=rd(R/'SMA_full86_prebinding.json');assert bg['passed'] and bg['real_SPOT_daily_context']==86 and bg['full86_exact_original85_prefix']
for fn in ['simulate','validate']:
 a=next(n for n in ast.parse((ROOT/'research/experiments/20261203T231126Z/forward.py').read_text()).body if isinstance(n,ast.FunctionDef) and n.name==fn);b=next(n for n in ast.parse((R/'forward.py').read_text()).body if isinstance(n,ast.FunctionDef) and n.name==fn);assert ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False)
x=json.loads(gzip.decompress((ROOT/bg['authority']).read_bytes()));old=json.loads(gzip.decompress((ROOT/bg['full85_authority']).read_bytes()));assert all(len(x[a]['1d'])==86 and x[a]['1d'][:85]==old[a]['1d'] and x[a]['1d'][-1][6]+1==1796342400000 for a in ['BTC','ETH'])
put(R/'mark_input_verification.json',{'passed':True,'real_full86_with_original85_exact_prefix':True,'original_Float_simulate_and_validate_AST_unchanged':True,'last_SPOT_day_closed_before_original_Dec4_00_01_decision':True,'no_financial_or_account_or_GET_evaluations':True});print('PASS realSPOT86/85prefix/originalFloatdaily monetary and validation AST;0 account calls')
