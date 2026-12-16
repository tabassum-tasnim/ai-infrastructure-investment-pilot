"""Reproduce the curated pilot. Python 3.10+; standard library only."""
import csv, json
from pathlib import Path
from collections import defaultdict, Counter
from decimal import Decimal
ROOT = Path(__file__).resolve().parent
def read():
    with (ROOT / "data/claims.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
def write_csv(name, rows, fields):
    with (ROOT / "results" / name).open("w", encoding="utf-8", newline="") as f:
        w=csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
def analyze(rows):
    assert len({r["claim_id"] for r in rows}) == len(rows)
    assert all(r["source_url"].startswith("https://") for r in rows)
    assert all(Decimal(r["amount_m"]) >= 0 for r in rows if r["amount_m"])
    rank={"estimate":0,"announced":1,"approved":2,"signed":3,"issued_reported":3,"invested_reported":4}
    eligible=[r for r in rows if r["aggregation"]=="eligible" and r["amount_m"]]
    groups=defaultdict(list)
    for r in eligible: groups[r["transaction_id"]].append(r)
    def key(r): return (rank[r["stage"]], {"A":2,"B":1,"C":0}[r["evidence"]],r["date"])
    chosen=[max(group,key=key) for group in groups.values()]
    assert len({r["transaction_id"] for r in chosen})==len(chosen)
    totals=defaultdict(Decimal)
    scenarios=defaultdict(Decimal)
    for r in chosen:
        totals["|".join((r["currency"],r["stage"],r["ai_scope"]))]+=Decimal(r["amount_m"])
        scenarios[("broad_eligible",r["currency"],r["stage"])]+=Decimal(r["amount_m"])
        if r["stage"] in ("signed","issued_reported"):
            scenarios[("signed_or_issued",r["currency"],r["stage"])]+=Decimal(r["amount_m"])
        if r["ai_scope"]=="direct":
            scenarios[("explicit_AI_link",r["currency"],r["stage"])]+=Decimal(r["amount_m"])
        if r["evidence"]=="A":
            scenarios[("stronger_evidence",r["currency"],r["stage"])]+=Decimal(r["amount_m"])
    # These are exposure/plan amounts, never cash flows or a continental estimate.
    assert sum(Decimal(r["amount_m"]) for r in rows if r["case_id"]=="SEA23" and r["amount_type"]=="component")==Decimal("207")
    assert len([r for r in chosen if r["transaction_id"]=="WIO24-proparco"])==1
    assert not any(r["aggregation"]!="eligible" for r in chosen)
    summary={"claims":len(rows),"cases":len({r["case_id"] for r in rows}),
             "eligible_claims":len(eligible),"selected_financing_claims":len(chosen),
             "duplicate_eligible_claims":len(eligible)-len(chosen),
             "known_disbursement_amount_claims":sum(r["stage"]=="disbursed" and bool(r["amount_m"]) for r in rows),
             "by_currency_stage_scope":{k:float(v) for k,v in sorted(totals.items())},
             "mixed_scope_amount_claims":sum(r["aggregation"]=="mixed_scope" for r in rows),
             "ceiling_only_claims":sum(r["aggregation"]=="ceiling_only" for r in rows)}
    return chosen, summary, scenarios
def main():
    rows=read(); chosen, summary, scenarios=analyze(rows)
    (ROOT/"results").mkdir(exist_ok=True)
    (ROOT/"results/summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    write_csv("selected_claims.csv",chosen,list(rows[0]))
    write_csv("scenarios.csv",[dict(scenario=k[0],currency=k[1],stage=k[2],amount_m=str(v)) for k,v in sorted(scenarios.items())],["scenario","currency","stage","amount_m"])
    cases=[]
    for cid in dict.fromkeys(r["case_id"] for r in rows):
        subset=[r for r in rows if r["case_id"]==cid]
        r=subset[0]; cases.append({**r,"claim_count":len(subset)})
    write_csv("projects.csv",cases,["case_id","case_name","geography","layer","ai_scope","claim_count"])
    write_csv("financing.csv",chosen,["transaction_id","case_id","instrument","amount_m","currency","amount_type","stage","claim_id"])
    write_csv("events.csv",rows,["claim_id","case_id","transaction_id","date","stage","evidence","note"])
    write_csv("sources.csv",rows,["claim_id","publisher","lineage","source_url","date","note"])
    print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
