from ..models import Finding, num, money, pct
def run(data):
    out=[]
    for r in data["campaigns"]:
        leads=num(r,"leads")
        if leads<=0: continue
        contacted, counselling, qualified, paid = num(r,"contacted"),num(r,"counselling"),num(r,"qualified"),num(r,"paid")
        spend=num(r,"spend")
        cpl=spend/leads; cpcouns=spend/counselling if counselling else 0; cac=spend/paid if paid else 0
        detail=(f"CPL {money(cpl)} | contacted {pct(contacted/leads)} | counselling {pct(counselling/max(contacted,1))} of contacted "
                f"| cost/counselling {money(cpcouns)} | cost/paid (CAC) {money(cac)}")
        sev="high" if counselling/max(contacted,1)<0.6 else "info"
        rec=("Fix speed-to-lead and WhatsApp/email nurture before shifting budget. Judge channels on cost per counselling and CAC, not CPL."
             if sev=="high" else "Funnel is visible end to end. Keep feeding paid outcomes back as offline conversions.")
        out.append(Finding("lead-quality",sev,f"{r['campaign']} ({r['date']}): lead funnel",detail,rec,
            {"type":"funnel_review","campaign":r["campaign"]}))
    return out
