from ..models import Finding
def run(data):
    out=[]
    for r in data["competitors"]:
        out.append(Finding("competitor","info",f"{r['competitor']} on {r['channel']}: {r['angle']}",
            f"Offer seen: {r['offer']} (first seen {r['first_seen']}).",
            "Turn into a creative angle brief for the design team. Do not copy claims; verify any comparative claim before use.",
            {"type":"draft_angle_brief","competitor":r["competitor"]}, requires_approval=False))
    return out
