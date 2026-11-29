"""Check the actual audit parameter-axis lookup on all nine frozen metadata cells before reserve."""
import ast,json
from common import *
from run import neighbors
p=json.loads((R/'plan.json').read_text());assert not(R/'reserve_batches').exists();text=(R/'audit.py').read_text();assert 'BTC_LOOKBACK_DAYS' not in text and 'ETH_ENTRY_FUNDING_SETTLEMENT_COUNT' not in text and 'BTC_EXIT_BUFFER_FRACTION' not in text and 'BTC_ENTRY_VOLATILITY_WINDOW_DAYS' not in text and 'ETH_TREND_SLOPE_LAG_DAYS' not in text
nodes=[n for n in ast.walk(ast.parse(text)) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in n.targets) and 'BTC_ENTRY_VOLATILITY_CEILING' in ast.unparse(n)];assert len(nodes)==1;full={g['fingerprint']:g for g in p['grid']};rows=[]
for c in p['grid']:
 got=eval(compile(ast.Expression(nodes[0].value),'<actual pre-reserve audit neighbour expression>','eval'),{'plan':p,'rows':p['grid'],'full':full,'c':c});expected,dims=neighbors(c,p,full);assert dims==2 and [x['fingerprint'] for x in got]==[x['fingerprint'] for x in expected];rows.append({'fingerprint':c['fingerprint'],'W':c['W'],'K':c['K'],'neighbor_count':len(got),'exact_same_as_frozen_run_neighborhood':True})
put(R/'audit_axis_preflight_verification.json',{'passed':True,'recorded_utc':now(),'actual_audit_source_sha256':sha(R/'audit.py'),'BTC_axis':'BTC_ENTRY_VOLATILITY_CEILING','ETH_axis':'ETH_ENTRY_FUNDING_MAX_AGE_HOURS','all9_metadata_cells_exercised':rows,'before_any_reserve_or_financial_account_evaluation':True,'new_financial_or_account_calculations':0});print('PASS actual financial-audit AST axes/neighbour order across all9 preregistered metadata cells;0 financial calls')
