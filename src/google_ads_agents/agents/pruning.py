from ..models import Finding, num, money
def run(data):
    out=[]
    for r in data["search_terms"]:
        spend=num(r,"spend"); paid=num(r,"paid"); counselling=num(r,"counselling")
        if spend>=800 and paid==0 and counselling==0:
            out.append(Finding("pruning","high",f"Wasted search term: '{r['search_term']}'",
                f"{money(spend)} spend, {num(r,'clicks'):.0f} clicks, 0 counselling, 0 paid in {r['campaign']}.",
                "Draft as negative keyword (check intent first). Human approves before it is added.",
                {"type":"add_negative_keyword","campaign":r["campaign"],"search_term":r["search_term"]}))
    return out
