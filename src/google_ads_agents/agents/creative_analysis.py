from ..models import Finding, num
WEAK_HOOKS=("study online","learn new skills","admissions open")
def run(data):
    out=[]
    for r in data["creatives"]:
        ctr=num(r,"clicks")/max(num(r,"impressions"),1)
        cvr=num(r,"conversions")/max(num(r,"clicks"),1)
        score=100
        if ctr<0.04: score-=25
        if cvr<0.06: score-=25
        if (r.get("hook","").strip().lower() in WEAK_HOOKS): score-=25
        if r.get("cta","").strip().lower() in ("learn more",""): score-=15
        if score<70:
            out.append(Finding("creative-analysis","medium",f"{r['asset']}: creative score {score}/100",
                f"CTR {ctr:.2%}, conversion rate {cvr:.2%}, hook='{r.get('hook')}', CTA='{r.get('cta')}'.",
                "Rewrite hook around outcome + proof, add a specific offer and a direct CTA. Draft only; human approves claims before launch.",
                {"type":"draft_creative_rewrite","asset":r["asset"],"campaign":r["campaign"]}))
    return out
