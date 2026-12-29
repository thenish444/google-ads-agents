import argparse, json, pathlib, sys
from .agents import AGENTS, run_all
from .approvals import ApprovalQueue
from .config import load_env
from .dataio import load_sample
from .google_ads_client import GoogleAdsClient, MutationBlocked

def _print(findings):
    for f in findings:
        print(f"[{f.severity.upper()}] ({f.agent}) {f.title}")
        print(f"  {f.detail}")
        print(f"  -> {f.recommendation}")
    print(f"\n{len(findings)} finding(s). Agents recommend; humans approve spend, claims and publishing.")

def main(argv=None):
    load_env()
    p=argparse.ArgumentParser(prog="google-ads-agents", description="Approval-gated Google Ads agents")
    sub=p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("agents", help="list agents")
    d=sub.add_parser("demo", help="run all agents on sample data")
    d.add_argument("--data-dir", default="data"); d.add_argument("--queue", default="approvals.json")
    d.add_argument("--enqueue", action="store_true", help="add approval-required findings to the queue")
    r=sub.add_parser("run", help="run one agent"); r.add_argument("agent", choices=sorted(AGENTS))
    r.add_argument("--data-dir", default="data")
    a=sub.add_parser("approvals", help="approval queue"); a.add_argument("action", choices=["list","approve","reject","execute"])
    a.add_argument("id", nargs="?"); a.add_argument("--queue", default="approvals.json")
    a.add_argument("--execute-approved", action="store_true", help="with execute: attempt execution (still gated by env flag)")
    args=p.parse_args(argv)
    if args.cmd=="agents":
        for name in AGENTS: print(name)
        return 0
    if args.cmd in ("demo","run"):
        data=load_sample(args.data_dir)
        findings=run_all(data) if args.cmd=="demo" else AGENTS[args.agent](data)
        _print(findings)
        if args.cmd=="demo" and args.enqueue:
            q=ApprovalQueue(args.queue)
            items=q.add_many([f for f in findings if f.requires_approval])
            print(f"Enqueued {len(items)} item(s) for human approval in {args.queue}")
        return 0
    if args.cmd=="approvals":
        q=ApprovalQueue(args.queue)
        if args.action=="list":
            for i in q.list(): print(f"{i['id']}  {i['status']:8}  ({i['agent']}) {i['title']}")
            return 0
        if args.action in ("approve","reject"):
            item=q.decide(args.id, "approved" if args.action=="approve" else "rejected")
            print(f"{item['id']} -> {item['status']}"); return 0
        if args.action=="execute":
            item=next((i for i in q.list() if i["id"]==args.id), None)
            if not item: print("not found", file=sys.stderr); return 1
            try:
                print(json.dumps(GoogleAdsClient().execute_approved(item, execute=args.execute_approved), indent=2))
            except (MutationBlocked, NotImplementedError) as e:
                print(str(e), file=sys.stderr); return 2
            return 0
    return 0

if __name__=="__main__":
    raise SystemExit(main())
