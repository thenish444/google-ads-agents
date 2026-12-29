import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from google_ads_agents.agents import AGENTS, run_all
from google_ads_agents.dataio import load_sample
DATA = load_sample(pathlib.Path(__file__).resolve().parents[1]/"data")
class TestAgents(unittest.TestCase):
    def test_all_agents_run(self):
        for name, fn in AGENTS.items():
            self.assertIsInstance(fn(DATA), list, name)
    def test_run_all_finds_issues(self):
        findings = run_all(DATA)
        self.assertGreater(len(findings), 10)
        agents = {f.agent for f in findings}
        for expected in ("anomaly","pruning","lead-quality","landing-feed-qa","account-audit"):
            self.assertIn(expected, agents)
    def test_pruning_flags_waste(self):
        titles = " ".join(f.title for f in AGENTS["pruning"](DATA))
        self.assertIn("free mba certificate", titles)
    def test_lead_quality_reports_cac(self):
        details = " ".join(f.detail for f in AGENTS["lead-quality"](DATA))
        self.assertIn("cost/counselling", details)
if __name__ == "__main__":
    unittest.main()
