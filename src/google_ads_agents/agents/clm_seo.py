from ..models import Finding, num, pct
def run_clm(data):
    out=[]
    for r in data["campaigns"]:
        leads,contacted,counselling=num(r,"leads"),num(r,"contacted"),num(r,"counselling")
        if leads and counselling/max(contacted,1)<0.6:
            out.append(Finding("clm","medium",f"{r['campaign']}: CLM journey needed",
                f"Only {pct(counselling/max(contacted,1))} of contacted leads complete counselling.",
                "Draft WhatsApp + email nurture: reminder, value proof, counsellor intro, reschedule link. Human approves copy and consent rules before sending.",
                {"type":"draft_clm_journey","campaign":r["campaign"]}))
    return out
def run_seo(data):
    terms=[r["search_term"] for r in data["search_terms"] if num(r,"paid")>0]
    return [Finding("seo","info","Paid-to-SEO handover",
        f"Converting paid queries worth organic pages: {', '.join(terms) or 'none in sample'}.",
        "Brief SEO/AEO pages around proven paid intent; track AI-answer visibility alongside rankings.",
        {"type":"draft_seo_brief","queries":terms}, requires_approval=False)]
