"""Independently check saved real next-window funding and first sources; never book an account."""
import gzip,json
from datetime import datetime,timedelta
from common import *
rd=lambda p:json.loads(p.read_text());p=Path(__file__);binding=rd(R/'code_binding_before_evaluation.json');assert binding['source_sha256'][rel(p)]==sha(p)
w=rd(R/'account_windows.json');n=rd(R/'next_research_state.json')['UTC_midnight_handoff'];q=rd(R/'next_window_funding_lookup.json');aw=rd(R/'account_window_verification.json');assert q['passed'] and aw['passed']
epoch=lambda s:int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp())*1000000000
windows={a:[epoch(w[a]['cutoff_utc']),epoch(w[a]['cutoff_utc'])+2*HOUR] for a in ['SMA','candidate','l4h02','fewm']}
fields=q['public_fields_by_asset'];wanted={a:0 for a in windows};seen=set()
for asset,xs in fields.items():
    for z in xs:
        t=int(z['fundingTime'])*1000000;key=(asset,t);assert key not in seen;seen.add(key)
        for a,(lo,hi) in windows.items():
            if a!='SMA' and lo<t<=hi:wanted[a]+=3
for row in q['HTTP_receipts']:
    assert sha(ROOT/row['raw'])==row['sha256']
    if row['http_status']==200 and row['curl_exit_code']==0:
        assert json.loads(gzip.decompress((ROOT/row['raw']).read_bytes()))==fields[row['asset']]
assert wanted==q['own_next_window_pending_counts']==n['next_new_actual_funding_pending_by_own_window']
old=rd(ROOT/'research/experiments/20261208T065212Z/next_research_state.json')['UTC_midnight_handoff']['next_window_known_actual_funding_sources']
entries=n['next_window_known_actual_funding_sources'];index={z['path']:z for z in entries};assert len(index)==len(entries)
for z in old:
    assert all(index[z['path']][k]==z[k] for k in ['path','sha256','original_capture_utc','actual_public_fields'])
totals=dict.fromkeys(wanted,0);allkeys=set();new=[]
for entry in entries:
    src=ROOT/entry['path'];doc=rd(src);assert sha(src)==entry['sha256'] and doc['recorded_utc']==entry['original_capture_utc'] and doc['public_fields_by_asset']==entry['actual_public_fields']
    counts=dict.fromkeys(wanted,0)
    for asset,xs in entry['actual_public_fields'].items():
        for z in xs:
            t=int(z['fundingTime'])*1000000;key=(asset,t);assert key not in allkeys;allkeys.add(key)
            for a,(lo,hi) in windows.items():
                if a!='SMA' and lo<t<=hi:counts[a]+=3
            for a in ['candidate','l4h02','fewm']:
                booked=aw['full_chain_once_counts'][a]['funding'].get(str(t),0)
                assert entry['current_own_booked_counts'][a][str(t)]==booked
                if t>windows[a][0]:assert booked==0
    assert counts==entry['next_own_coverage_expected_counts']
    for a,v in counts.items():totals[a]+=v
    if entry['path'] not in {x['path'] for x in old}:new.append({'path':entry['path'],'sha256':entry['sha256'],'actual_fields':entry['actual_public_fields'],'first_UTC':entry['original_capture_utc'],'own_pending_counts':counts})
assert totals==wanted and len(entries)==n['retained_first_actual_funding_source_count']
latest={a:max(int(t) for t,count in z['funding'].items() if count) for a,z in aw['full_chain_once_counts'].items()}
assert n['latest_actual_funding_ns_by_account']==latest and aw['current_funding_records_by_account']=={a:w[a]['expected_funding_records'] for a in wanted}
put(R/'next_funding_handoff_verification.json',{'passed':True,'source':rel(p),'source_sha256':sha(p),'bound_before_current_financial_evaluation':True,'actual_per_account_next_pending_counts':wanted,'next_UTC_windows_ns':windows,'prior_first_sources_preserved':len(old),'retained_real_first_sources':len(entries),'new_first_sources':new,'all_asset_timestamp_keys_unique':True,'current_accounts_no_early_funding_booking':True,'latest_booked_timestamps_exclude_zero_count_future_sources':latest,'new_financial_or_account_or_publicGET_evaluations':0})
print(json.dumps({'passed':True,'actual_next_pending':wanted,'old_sources':len(old),'new_first_sources':len(new),'sources':len(entries),'new_evaluations':0}),flush=True)
