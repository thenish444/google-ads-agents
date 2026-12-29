from dataclasses import dataclass, field, asdict
from typing import Any

@dataclass
class Finding:
    agent: str
    severity: str  # info|low|medium|high|critical
    title: str
    detail: str
    recommendation: str
    proposed_action: dict[str, Any] = field(default_factory=dict)
    requires_approval: bool = True
    def to_dict(self): return asdict(self)

def num(row, key, default=0.0):
    try: return float(row.get(key, default) or default)
    except (TypeError, ValueError): return default

def money(v): return f"\u20b9{v:,.0f}"
def pct(v): return f"{v*100:.1f}%"
