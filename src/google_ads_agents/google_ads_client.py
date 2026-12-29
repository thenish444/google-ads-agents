"""Google Ads API integration layer (safe stub).

Dry-run is the default and the only mode implemented here. A real adapter
(google-ads-python) should be added behind this interface, and every mutate
call must pass through `execute_approved`, which enforces three gates:
1. the queue item status is "approved" by a human,
2. GOOGLE_ADS_ALLOW_MUTATIONS=true in the environment,
3. the caller passes execute=True (CLI: --execute-approved).
"""
import os

class MutationBlocked(RuntimeError): pass

class GoogleAdsClient:
    def __init__(self, allow_mutations=None):
        if allow_mutations is None:
            allow_mutations = os.environ.get("GOOGLE_ADS_ALLOW_MUTATIONS", "false").lower() == "true"
        self.allow_mutations = allow_mutations
    def execute_approved(self, item, execute=False):
        action = item.get("proposed_action") or {}
        if item.get("status") != "approved":
            raise MutationBlocked(f"item {item.get('id')} is not approved")
        if not execute or not self.allow_mutations:
            return {"mode": "dry-run", "would_execute": action,
                    "note": "No Google Ads change made. Set GOOGLE_ADS_ALLOW_MUTATIONS=true and pass --execute-approved to enable a real adapter."}
        raise NotImplementedError(
            "Real Google Ads mutations are intentionally not bundled. "
            "Implement them with google-ads-python behind this gate, with change logging and rollback.")
