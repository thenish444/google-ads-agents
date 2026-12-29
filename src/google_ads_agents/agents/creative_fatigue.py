from ..models import Finding, num
def run(data):
    out=[]
    for r in data["creatives"]:
        age=num(r,"age_days"); ctr=num(r,"clicks")/max(num(r,"impressions"),1)
        if age>=30 and ctr<0.04:
            out.append(Finding("creative-fatigue","medium",f"{r['asset']}: likely fatigue",
                f"{age:.0f} days old with CTR {ctr:.2%} on {r['campaign']}.",
                "Refresh angle/hook, keep the winning message structure, test as a new RSA/video asset after approval.",
                {"type":"propose_creative_refresh","asset":r["asset"]}))
    return out
