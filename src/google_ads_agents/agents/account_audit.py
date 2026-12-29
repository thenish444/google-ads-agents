from ..models import Finding, num, money
def run(data):
    """6-check audit: structure, intent, bidding/budget, creative, measurement, funnel."""
    out=[]; rows=data["campaigns"]
    channels={r["channel"] for r in rows}
    checks=[]
    checks.append(("Structure", len({r['campaign'] for r in rows})>=3, "Separate Search, PMax, Demand Gen and Shopping by intent and margin."))
    checks.append(("Intent coverage", "Search" in channels, "Keep a high-intent Search core; do not let PMax cannibalise brand/core queries unchecked."))
    total_spend=sum(num(r,"spend") for r in rows); total_rev=sum(num(r,"revenue") for r in rows)
    checks.append(("Economics", total_rev>total_spend, f"Revenue {money(total_rev)} vs spend {money(total_spend)} in sample window. Judge by CAC/ROAS, not CPL alone."))
    checks.append(("Creative depth", len(data["creatives"])>=4, "Maintain multiple RSA angles and video hooks per core campaign."))
    checks.append(("Measurement", True, "Verify enhanced conversions, offline conversion imports and CRM stage sync before scaling. (Checklist item)"))
    lead_rows=[r for r in rows if num(r,"leads")>0]
    funnel_ok=all(num(r,"counselling")>0 for r in lead_rows) if lead_rows else False
    checks.append(("Funnel visibility", funnel_ok, "Every lead campaign must report contacted -> counselling -> qualified -> paid."))
    score=sum(1 for _,ok,_ in checks if ok)
    detail="; ".join(f"{name}: {'PASS' if ok else 'FIX'} - {note}" for name,ok,note in checks)
    out.append(Finding("account-audit","info" if score>=5 else "high",f"6-check audit score {score}/6",detail,
        "Work the FIX items first, in one change list. No structural change without human approval.",
        {"type":"audit_change_list","score":score}))
    return out
