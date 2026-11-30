"""Synthetic sample-volatility boundary tests;no market backtest,signal portfolio or account execution."""
import ast,math,json
from common import *
import engine_extended as eng
closes=[str(100*math.exp(.001*j+.006*math.sin(.63*j))) for j in range(80)];i=33;rows=[]
for v in [7,10,13]:
 got=eng.btc_entry_sigma(closes,i,v);xs=[math.log(float(closes[j])/float(closes[j-1])) for j in range(i-v,i)];mean=math.fsum(xs)/v;want=math.sqrt(math.fsum((x-mean)**2 for x in xs)/(v-1));assert abs(got-want)<1e-14
 future=closes[:];future[i:]=['999999999']*(len(future)-i);assert eng.btc_entry_sigma(future,i,v)==got
 older=closes[:];older[:i-v-1]=['999999999']*(i-v-1);assert eng.btc_entry_sigma(older,i,v)==got
 used=closes[:];used[i-1]=str(float(used[i-1])*1.15);assert abs(eng.btc_entry_sigma(used,i,v)-got)>1e-5
 rows.append({'window':v,'actual_sigma':got,'independent_unbiased_sample_sigma':want,'future_and_older_prefix_mutations_invariant':True,'used_last_completed_close_changes_value':True})
rejected=[]
for index,v in [(33,5),(13,13)]:
 try:eng.btc_entry_sigma(closes,index,v)
 except AssertionError:rejected.append([index,v])
assert rejected==[[33,5],[13,13]]
old='[6,8,9,10,11,12,14]';new='[6,7,8,9,10,11,12,13,14]';source=(R/'engine.py').read_text();assert source.count(old)==2 and (R/'engine_extended.py').read_text()==source.replace(old,new)
original=module(R/'engine.py','original_default_sigma_for_primitive_test');assert original.btc_entry_sigma(closes,i,10)==eng.btc_entry_sigma(closes,i,10)
tree=ast.parse((R/'audit.py').read_text());domains=[set(ast.literal_eval(z.comparators[0])) for z in ast.walk(tree) if isinstance(z,ast.Compare) and isinstance(z.left,ast.Name) and z.left.id=='V' and len(z.ops)==1 and isinstance(z.ops[0],ast.In) and isinstance(z.comparators[0],ast.List)];assert any(set([7,10,13])<=d and d==set([6,7,8,9,10,11,12,13,14]) for d in domains)
red=json.loads((R/'primitive_pre_admission_red.json').read_text());assert red['exit_code']==1 and red['expected_missing_domain_failure'] and sha(ROOT/red['log'])==red['log_sha256'] and red['test_source_sha256']==sha(Path(__file__))
put(R/'domain_primitives_verification.json',{'passed':True,'synthetic_only':True,'rows':rows,'default10_bitexact_to_original_engine':True,'actual_engine_unchanged_except_two_domain_guard_lists':True,'independent_auditor_new_domains_checked':True,'unsupported_window_and_immature_boundary_rejected':rejected,'test_source_sha256':sha(Path(__file__)),'engine_original_sha256':sha(R/'engine.py'),'engine_extended_sha256':sha(R/'engine_extended.py'),'expected_pre_admission_red_receipt':rel(R/'primitive_pre_admission_red.json'),'expected_pre_admission_red_sha256':sha(R/'primitive_pre_admission_red.json'),'market_or_financial_or_account_evaluations':0});print('PASS synthetic7/10/13 unbiased sigma,past-only boundaries,default10identity,bad-domain/immature rejection;0financial/account calls')
