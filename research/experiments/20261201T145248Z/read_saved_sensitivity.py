"""Summarize registered saved grids after evaluation; no signal, simulation or account calls."""
import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
rd=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rel=lambda p:str(p.relative_to(ROOT));now=lambda:datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
r=rd(R/'report.json');p=rd(R/'plan.json');export=rd(R/'export_verification.json');before=sha(R/'report.json');rows=[]
for name,cs in [('parent_3x3',list(r['all_current_grid'].values())),*[(a+'_native_3', [c for c in r['all_current_native_grid'].values() if c['asset']==a]) for a in ['BTC','ETH']]]:
 for k in ['1','2','3']:
  xs=[c['scenes'][k] for c in cs];assert len(xs)==(9 if name=='parent_3x3' else 3)
  rows.append({'grid':name,'cost':int(k),'definitions':len(xs),'positive_sharpe_fraction':sum(s['sharpe_365'] is not None and s['sharpe_365']>0 for s in xs)/len(xs),'positive_net_return_fraction':sum(s['net_return_pct']>0 for s in xs)/len(xs),'strict_recent_6of8_and_positive_fraction':sum(s['recent40']['net_return_pct']>0 and sum(f['net_return_pct']>0 for f in s['recent40']['folds'])>=6 for s in xs)/len(xs),'distinct_current_allcost_paths':len({tuple(c['scenes'][v]['NAV_sha256_f64le'] for v in ['1','2','3']) for c in cs})})
assert before==sha(R/'report.json')
out={'passed':True,'recorded_utc':now(),'purpose':'Post-evaluation read-only sensitivity checklist from already registered actual results','source':rel(Path(__file__)),'source_sha256':sha(Path(__file__)),'report':rel(R/'report.json'),'report_sha256':before,'reproduction_command':'/home/desktop/.local/share/equitide-research/worktree/.venv/bin/python -B '+rel(Path(__file__)),'rows':rows,'adjacent_edge_sharpe_warning':export['cliffs_over_two_std'],'edge_absolute_sharpe_change_sample_std':export['absolute_sharpe_change_sample_std'],'flat_ETH_axis_not_independent_evidence':len({tuple(c['scenes'][v]['NAV_sha256_f64le'] for v in ['1','2','3']) for c in r['all_current_native_grid'].values() if c['asset']=='ETH'})==1,'only_local_predeclared_neighborhood_tested':True,'more_than12000_development_definitions_and_DSR_PBO_unproven':True,'BTC_ETH_fixed_universe_not_generalized_to_delisted_or_other_assets':True,'new_financial_or_account_or_publicGET_evaluations':0}
(R/'saved_sensitivity_review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print(json.dumps({'passed':True,'saved_grid_rows':len(rows),'positive_sharpe_fractions':{x['grid']:x['positive_sharpe_fraction'] for x in rows if x['cost']==3},'pooled_adjacent_sharpe_warnings':len(out['adjacent_edge_sharpe_warning']),'report_unchanged':True,'new_evaluations':0}))
