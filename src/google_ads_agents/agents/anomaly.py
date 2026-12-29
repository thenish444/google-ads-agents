from ..models import Finding, num, money
def run(data):
    out=[]; rows=data["campaigns"]
    by={}
    for r in rows: by.setdefault(r["campaign"],[]).append(r)
    for camp, rs in by.items():
        rs=sorted(rs,key=lambda x:x["date"])
        if len(rs)<2: continue
        a,b=rs[-2],rs[-1]
        spend_change=(num(b,"spend")-num(a,"spend"))/max(num(a,"spend"),1)
        conv_change=(num(b,"conversions")-num(a,"conversions"))/max(num(a,"conversions"),1)
        if spend_change>0.03 and conv_change<-0.05:
            out.append(Finding("anomaly","high",f"{camp}: spend up, conversions down",
                f"Spend {spend_change:+.1%} day-on-day while conversions {conv_change:+.1%} ({money(num(b,'spend'))} latest day).",
                "Pause scaling, check search terms/placements, tracking and landing page before adding budget.",
                {"type":"review_campaign","campaign":camp}))
        budget=num(b,"budget_daily")
        if budget and num(b,"spend")>budget*1.05:
            out.append(Finding("anomaly","medium",f"{camp}: over daily budget",
                f"Spent {money(num(b,'spend'))} vs daily budget {money(budget)}.",
                "Confirm pacing intent; recommend a capped budget change for human approval, never auto-raise.",
                {"type":"propose_budget_change","campaign":camp,"current_daily_budget":budget}))
    return out
