from ..models import Finding, num
def run(data):
    out=[]
    for r in data["landing_feed"]:
        issues=[]
        if str(r.get("status"))!="200": issues.append(f"status {r.get('status')}")
        if r.get("issue"): issues.append(r["issue"])
        if str(r.get("price_match")).lower()=="false": issues.append("price mismatch")
        if r.get("stock")=="out_of_stock": issues.append("out of stock")
        if num(r,"load_seconds")>3: issues.append(f"slow load {r['load_seconds']}s")
        if issues:
            out.append(Finding("landing-feed-qa","critical" if str(r.get("status"))!="200" else "high",
                f"QA issue: {r['url_or_sku']}", "; ".join(issues),
                "Fix page/feed or pause affected ads after approval. Merchant Center disapprovals and broken pages burn budget silently.",
                {"type":"fix_landing_or_feed","target":r["url_or_sku"]}))
    return out
