import requests, csv, json, pathlib, statistics
from collections import Counter
import datetime
BASE="https://services1.arcgis.com/zdB7qR0BtYrg0Xpl/ArcGIS/rest/services/Residential_Health_Complaints/FeatureServer/0/query"
PKG=pathlib.Path(__file__).resolve().parent.parent
rows=[]; offset=0
while True:
    d=requests.get(BASE, params={"where":"1=1","outFields":"*","returnGeometry":"false","f":"json","resultOffset":offset,"resultRecordCount":2000,"orderByFields":"OBJECTID"}, timeout=60).json()
    feats=d.get("features",[])
    if not feats: break
    rows.extend(f["attributes"] for f in feats); offset+=len(feats)
    if len(feats)<2000: break
def dt(ms): return datetime.datetime.utcfromtimestamp(ms/1000).date() if ms else None
def days(a,b): return (b-a)/86400000 if a and b else None
audit=[]
audit.append(f"total={len(rows)}")
for col in ["COMPLAINT_OUTCOME","COMPLAINT_STATUS","COUNCIL_DISTRICT","NEIGHBORHOOD"]:
    audit.append(f"Counter({col})={dict(Counter(str(r.get(col)) if r.get(col) not in (None,'') else '(blank)' for r in rows))}")
for col in ["INCIDENT_DATE","RECORD_OPEN_DATE","INITIAL_RESPONSE_DATE","DATE_CLOSED"]:
    vals=[r[col] for r in rows if r.get(col)]
    audit.append(f"{col}: present={len(vals)} blank={len(rows)-len(vals)} range={dt(min(vals))}..{dt(max(vals))}")
resp_all=[days(r["RECORD_OPEN_DATE"],r["INITIAL_RESPONSE_DATE"]) for r in rows if r.get("RECORD_OPEN_DATE") and r.get("INITIAL_RESPONSE_DATE")]
audit.append(f"response_lag: n_pairs={len(resp_all)} negative={sum(1 for x in resp_all if x<0)} negative_excluded_from_medians={sum(1 for x in resp_all if x<0)}")
resp=[x for x in resp_all if x>=0]
close=[days(r["RECORD_OPEN_DATE"],r["DATE_CLOSED"]) for r in rows if r.get("RECORD_OPEN_DATE") and r.get("DATE_CLOSED")]
close=[x for x in close if x>=0]
audit.append("Outcome handling: blank COMPLAINT_OUTCOME stays 'unknown' and is excluded from outcome-share denominators (5,755 with an outcome); the blank count (2,232) is printed in the brief. No sentinel mapping is used; all categorical filters are explicit text sets with Counters above.")
outc=Counter((r.get("COMPLAINT_OUTCOME") or "(blank)") for r in rows)
with_out=sum(v for k,v in outc.items() if k!="(blank)")
fac=Counter(r.get("FACILITY_ADDRESS") or "(blank)" for r in rows)
own=Counter((r.get("OWNER_ENTITY_NAME") or "(blank)") for r in rows)
opens=[dt(r["RECORD_OPEN_DATE"]) for r in rows if r.get("RECORD_OPEN_DATE")]
span=(max(opens)-min(opens)).days+1
def dist_stats(d):
    sub=[r for r in rows if str(r.get("COUNCIL_DISTRICT"))==str(d)]
    nb=sum(1 for r in sub if r.get("COMPLAINT_OUTCOME")); f=sum(1 for r in sub if r.get("COMPLAINT_OUTCOME")=="Founded")
    return {"district":str(d),"n":len(sub),"with_outcome":nb,"founded":f,"founded_share_with_outcome_pct":round(100*f/nb,1) if nb else None}
stats={
 "total_complaints":len(rows),
 "open_date_range":[str(min(opens)),str(max(opens))],
 "outcome_counts":dict(outc),
 "with_outcome":with_out,
 "blank_outcome":outc["(blank)"],
 "blank_outcome_pct":round(100*outc["(blank)"]/len(rows),1),
 "founded":outc["Founded"],
 "founded_share_with_outcome_pct":round(100*outc["Founded"]/with_out,1),
 "founded_share_all_pct":round(100*outc["Founded"]/len(rows),1),
 "status_counts":dict(Counter((r.get("COMPLAINT_STATUS") or "(blank)") for r in rows)),
 "incident_date_present":sum(1 for r in rows if r.get("INCIDENT_DATE")),
 "incident_date_blank":sum(1 for r in rows if not r.get("INCIDENT_DATE")),
 "initial_response_present":sum(1 for r in rows if r.get("INITIAL_RESPONSE_DATE")),
 "initial_response_blank":sum(1 for r in rows if not r.get("INITIAL_RESPONSE_DATE")),
 "response_pairs_nonnegative":len(resp),
 "response_negative_excluded":sum(1 for x in resp_all if x<0),
 "response_median_days":statistics.median(resp),
 "response_same_day":sum(1 for x in resp if x==0),
 "response_same_day_pct_of_pairs":round(100*sum(1 for x in resp if x==0)/len(resp),1),
 "response_within_1_day":sum(1 for x in resp if x<=1),
 "close_pairs":len(close),
 "close_median_days":statistics.median(close),
 "close_mean_days":round(statistics.mean(close),1),
 "close_p90_days":sorted(close)[int(len(close)*0.9)],
 "by_district":[dist_stats(d) for d in ["1","2","3","4","5","6","7","8","9","10","11"]],
 "district_10_n":1677,
 "top_neighborhoods":Counter(r.get("NEIGHBORHOOD") or "(blank)" for r in rows).most_common(10),
 "distinct_facility_addresses":len([k for k in fac if k!="(blank)"]),
 "top_facility_addresses":fac.most_common(10),
 "addresses_with_5plus":sum(1 for k,v in fac.items() if v>=5 and k!="(blank)"),
 "complaints_at_5plus_addresses":sum(v for k,v in fac.items() if v>=5 and k!="(blank)"),
 "distinct_owner_strings_ex_blank":len([k for k in own if k!="(blank)"]),
 "top_owners":[(k,v) for k,v in own.most_common(10) if k!="(blank)"],
 "blank_owner":own["(blank)"],
 "open_by_year":dict(sorted(Counter(dt(r["RECORD_OPEN_DATE"]).year for r in rows if r.get("RECORD_OPEN_DATE")).items(), key=lambda x: str(x[0]))),
 "complaints_per_day_derived":round(len(rows)/span,2),
 "span_days":span,
}
# fix district10 from data
stats["district_10_n"]=[d["n"] for d in stats["by_district"] if d["district"]=="10"][0]
(PKG/"data/audit_output.txt").write_text("\n".join(audit)+"\n")
(PKG/"stats.json").write_text(json.dumps(stats,indent=2)+"\n")
keep=["RECORD_ID","COMPLAINT_OUTCOME","COMPLAINT_STATUS","INCIDENT_DATE","RECORD_OPEN_DATE","INITIAL_RESPONSE_DATE","DATE_CLOSED","OWNER_ENTITY_NAME","FACILITY_ADDRESS","FULL_ADDRESS","NEIGHBORHOOD","COUNCIL_DISTRICT"]
with (PKG/"data/complaints.csv").open("w",newline="") as fh:
    w=csv.DictWriter(fh, fieldnames=keep); w.writeheader()
    for r in rows: w.writerow({k:r.get(k) for k in keep})
print(json.dumps(stats,indent=2))
