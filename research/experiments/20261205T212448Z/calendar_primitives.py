"""Execute actual calendar blocks on current and prior saved metadata; no account execution."""
import ast,copy,json
from datetime import datetime,timedelta
from common import *
rd=lambda p:json.loads(p.read_text());names=['SMA','candidate','l4h02','fewm'];plus2=lambda s:(datetime.fromisoformat(s.replace('Z','+00:00'))+timedelta(hours=2)).isoformat().replace('+00:00','Z')
def target(n,key):return isinstance(n,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.value,ast.Name) and t.value.id=='h' and isinstance(t.slice,ast.Constant) and t.slice.value==key for t in n.targets)
def execute(path,w,current):
 seed={'next_SMA_single_window_utc':[w['SMA']['cutoff_utc'],plus2(w['SMA']['cutoff_utc'])],'next_L4_FEWM_window_utc':[w['l4h02']['cutoff_utc'],plus2(w['l4h02']['cutoff_utc'])]};nodes=ast.parse(path.read_text()).body
 if current:lo=next(i for i,n in enumerate(nodes) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='next_daily' for t in n.targets));hi=next(i for i,n in enumerate(nodes) if target(n,'next_window_daily_dates_are_metadata_only_not_processed_or_advanced_in_accounts'))
 else:lo=next(i for i,n in enumerate(nodes) if target(n,'next_window_original_daily_events'));hi=next(i for i,n in enumerate(nodes) if target(n,'next_L4_FEWM_expected_daily_events_utc'))
 ns={'h':seed,'w':copy.deepcopy(w),'accounts':dict.fromkeys(names),'datetime':datetime,'timedelta':timedelta};exec(compile(ast.Module(body=nodes[lo:hi+1],type_ignores=[]),str(path)+'[calendar-only]','exec'),ns);return ns['h']
w=rd(R/'account_windows.json');cur=execute(R/'collect.py',w,True);want={'SMA':['2026-12-05T00:01:00Z'],'candidate':['2026-12-05T00:01:00Z'],'l4h02':[],'fewm':[]};assert cur['next_window_original_daily_events']==want and cur['next_window_daily_dates_are_metadata_only_not_processed_or_advanced_in_accounts']
fixture=rd(ROOT/'research/experiments/20261130T204157Z/account_windows.json');expected={'SMA':['2026-11-30T00:01:00Z'],'candidate':['2026-11-30T00:01:00Z'],'l4h02':[],'fewm':[]};prior=ROOT/'research/experiments/20261130T163959Z/collect.py';assert execute(R/'collect.py',fixture,True)['next_window_original_daily_events']==expected and execute(prior,fixture,False)['next_window_original_daily_events']!=expected
# Execute the actual metadata assignment with unequal per-account integer timestamps; no book calls.
def metadata_node(path):
 found=[n for n in ast.parse(path.read_text()).body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and isinstance(n.value.func.value,ast.Name) and n.value.func.value.id=='h' and n.value.func.attr=='update' and {x.arg for x in n.value.keywords}=={'rules','latest_actual_funding_ns_by_account'}]
 assert len(found)<=1
 return found
node=metadata_node(R/'collect.py');assert len(node)==1
sample={'candidate':{'funding':{'9':6,'10':6,'99':0}},'l4h02':{'funding':{'19':6,'20':6,'199':0}},'fewm':{'funding':{'29':6,'30':6,'299':0}}};seed={'rules':'stale','latest_actual_funding_ns_by_account':dict.fromkeys(sample,1),'cash_book_frozen':{'candidate':'100.0000'}};ns={'h':copy.deepcopy(seed),'w':{'rules':'current frozen-book window'},'fullcounts':sample};exec(compile(ast.Module(body=node,type_ignores=[]),str(R/'collect.py')+'[metadata-only]','exec'),ns);assert ns['h']['latest_actual_funding_ns_by_account']=={'candidate':10,'l4h02':20,'fewm':30} and ns['h']['rules']=='current frozen-book window' and ns['h']['cash_book_frozen']==seed['cash_book_frozen'] and set(ns['h'])==set(seed)
assert not metadata_node(ROOT/'research/experiments/20261201T084712Z/collect.py')
real=rd(ROOT/'research/experiments/20261205T192320Z/account_window_verification.json')['full_chain_once_counts'];ns={'h':{},'w':w,'fullcounts':real};exec(compile(ast.Module(body=node,type_ignores=[]),'<saved real metadata fixture>','exec'),ns);assert ns['h']['latest_actual_funding_ns_by_account']=={a:max(int(t) for t,count in x['funding'].items() if count) for a,x in real.items()} and ns['h']['rules']==w['rules']
# Exercise the actual source-format AST at the November/December boundary;no public GET or book calls.
from datetime import timezone
prep=ast.parse((R/'prepare.py').read_text());collect=ast.parse((R/'collect.py').read_text())
names_ast=[n.value for n in ast.walk(prep) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='name' for t in n.targets) and 'prebinding_source' in ast.unparse(n.value)];assert len(names_ast)==1
files_ast=[n.value for n in ast.walk(collect) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='file' for t in n.targets) and 'next_first_preflight' in ast.unparse(n.value)];assert len(files_ast)==1
formats=[]
for dt,t,expected in [(datetime(2026,11,30,16,tzinfo=timezone.utc),1796054400000,'actual16_nov30_prebinding_source.json'),(datetime(2026,12,1,0,tzinfo=timezone.utc),1796083200000,'actual00_dec1_1796083200000000000_prebinding_source.json')]:
 ns={'dt':dt,'t':t,'times':{str(t*1000000)},'R':R};name=eval(compile(ast.Expression(names_ast[0]),'<actual prebinding-name AST>','eval'),ns);file=eval(compile(ast.Expression(files_ast[0]),'<actual first-source-name AST>','eval'),ns);assert name==expected and file.name==f'funding_actual_{dt.strftime("%b").lower()}{dt.day}_{dt.hour:02d}_{t}_next_first_preflight.json';formats.append({'proof_name':name,'first_source_name':file.name})
put(R/'calendar_primitives_verification.json',{'passed':True,'source':rel(R/'collect.py'),'source_sha256':sha(R/'collect.py'),'actual_current_collector_calendar_block_executed':True,'expected_current_next_daily_events_utc':want,'actual_current_next_daily_events_utc':cur['next_window_original_daily_events'],'prior_real_midnight_metadata_fixture_verified':True,'old_constant_zero_block_negative_control_detected_on_nonzero_fixture':True,'negative_control_source':rel(prior),'negative_control_source_sha256':sha(prior),'handoff_metadata_actual_collector_block_verified':True,'independent_account_integer_latest_ignores_zero_counts':True,'old_collector_missing_refresh_negative_control_detected':True,'real_prior_full_chain_metadata_fixture_checked':True,'actual_month_boundary_naming_AST_checked':formats,'current_next_daily_events_metadata_only_no_early_processing':True,'financial_or_account_or_GET_calculations':0});print('PASS actual next-calendar block/current unequal midnight-crossing windows/prior real nonzero midnight fixture;own latest-booked metadata refresh/zero-count exclusion/integer ordering;0 account calls')


nodes=ast.parse((R/'collect.py').read_text()).body
i=next(i for i,n in enumerate(nodes) if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='contract' for x in n.targets))
full=rd(R/'SMA_full86_prebinding.json')
seed={'R':R,'P':ROOT/'research/experiments/20261205T192320Z','ROOT':ROOT,'rel':rel,'full':full,'next_daily':cur['next_window_original_daily_events'],'h':{'next_SMA_single_window_utc':[w['SMA']['cutoff_utc'],plus2(w['SMA']['cutoff_utc'])]}}
exec(compile(ast.Module(body=nodes[i:i+2],type_ignores=[]),'<next marks-only metadata>','exec'),seed)
cc=seed['contract'];assert cc['required_full_daily_context']==87 and cc['existing_real_full86_reused_from_prior_round'] and cc['new_real_full87_capture_required_before_next_reserve']
put(R/'next_SMA_contract_pre_reserve_verification.json',{'passed':True,'required_next_full_daily_context':87,'existing_real_full86_must_be_exact_prefix_of_new87':True,'next_window_daily_events':cur['next_window_original_daily_events'],'next_window_is_marks_only':False,'next_daily_Dec5_requires_new_real_full87':True,'financial_or_account_or_publicGET_evaluations':0})
