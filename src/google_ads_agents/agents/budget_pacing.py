from ..models import Finding, num, money
def run(data):
    out=[]; latest={}
    for r in data["campaigns"]: latest[r["campaign"]]=r
    ranked=[]
    for camp,r in latest.items():
        paid=num(r,"paid"); spend=num(r,"spend")
        if paid>0: ranked.append((spend/paid,camp,r))
    ranked.sort()
    if len(ranked)>=2:
        best,worst=ranked[0],ranked[-1]
        out.append(Finding("budget-pacing","medium","Reallocation recommendation (approval required)",
            f"Lowest CAC: {best[1]} at {money(best[0])}. Highest CAC: {worst[1]} at {money(worst[0])}.",
            "Recommend a gradual shift (10-20% steps) toward the winner only after lead-quality/CLM fixes on the loser. Human approves every budget move.",
            {"type":"propose_budget_shift","from_campaign":worst[1],"to_campaign":best[1],"step_percent":15}))
    return out
