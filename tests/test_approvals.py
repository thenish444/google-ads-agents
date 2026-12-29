import pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from google_ads_agents.approvals import ApprovalQueue
from google_ads_agents.google_ads_client import GoogleAdsClient, MutationBlocked
from google_ads_agents.models import Finding
class TestApprovals(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.q = ApprovalQueue(pathlib.Path(self.tmp.name)/"approvals.json")
        self.item = self.q.add(Finding("pruning","high","t","d","r",{"type":"add_negative_keyword"}))
    def tearDown(self): self.tmp.cleanup()
    def test_pending_cannot_execute(self):
        with self.assertRaises(MutationBlocked):
            GoogleAdsClient(allow_mutations=True).execute_approved(self.item, execute=True)
    def test_approved_defaults_to_dry_run(self):
        self.q.decide(self.item["id"], "approved")
        item = self.q.list("approved")[0]
        result = GoogleAdsClient(allow_mutations=False).execute_approved(item, execute=True)
        self.assertEqual(result["mode"], "dry-run")
    def test_reject(self):
        self.q.decide(self.item["id"], "rejected")
        self.assertEqual(len(self.q.list("rejected")), 1)
if __name__ == "__main__":
    unittest.main()
