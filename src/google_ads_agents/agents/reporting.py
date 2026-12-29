from ..models import Finding, num, money
def monday_read(data):
    rows=data["campaigns"]
    spend=sum(num(r,"spend") for r in rows); rev=sum(num(r,"revenue") for r in rows)
    conv=sum(num(r,"conversions") for r in rows); paid=sum(num(r,"paid") for r in rows)
    lines=["# Monday read (Google Ads)","",
           f"- Spend: {money(spend)} | Revenue: {money(rev)} | ROAS: {rev/max(spend,1):.2f}x",
           f"- Conversions: {conv:.0f} | Paid outcomes: {paid:.0f} | Blended CAC: {money(spend/max(paid,1))}",
           "- What changed / why / what we did / what is next: fill from agent findings, numbers first.",""]
    return "\n".join(lines)
def run(data):
    return [Finding("reporting","info","Monday read drafted",monday_read(data),
        "Review and send manually. Agents draft reports; humans own the narrative.",
        {"type":"draft_report"}, requires_approval=False)]
