"""Approval queue: the human gate between recommendation and mutation.

Agents only enqueue proposed actions. Nothing executes until a human marks an
item approved here AND the executor is run with explicit mutation flags.
"""
import json, pathlib, uuid, datetime

class ApprovalQueue:
    def __init__(self, path="approvals.json"):
        self.path = pathlib.Path(path)
        self.items = []
        if self.path.exists():
            self.items = json.loads(self.path.read_text(encoding="utf-8") or "[]")
    def save(self):
        self.path.write_text(json.dumps(self.items, indent=2), encoding="utf-8")
    def add(self, finding):
        item = {"id": uuid.uuid4().hex[:8], "status": "pending",
                "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                **finding.to_dict()}
        self.items.append(item); self.save(); return item
    def add_many(self, findings): return [self.add(f) for f in findings]
    def list(self, status=None):
        return [i for i in self.items if status is None or i["status"] == status]
    def decide(self, item_id, decision, approver="human"):
        if decision not in ("approved", "rejected"):
            raise ValueError("decision must be approved or rejected")
        for i in self.items:
            if i["id"] == item_id:
                i["status"] = decision; i["decided_by"] = approver
                i["decided_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
                self.save(); return i
        raise KeyError(f"no approval item {item_id}")
