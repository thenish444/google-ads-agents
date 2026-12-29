from . import (anomaly, creative_analysis, creative_fatigue, account_audit,
               pruning, lead_quality, budget_pacing, reporting, landing_feed_qa,
               competitor, clm_seo)
AGENTS = {
    "anomaly": anomaly.run,
    "creative-analysis": creative_analysis.run,
    "creative-fatigue": creative_fatigue.run,
    "account-audit": account_audit.run,
    "pruning": pruning.run,
    "lead-quality": lead_quality.run,
    "budget-pacing": budget_pacing.run,
    "reporting": reporting.run,
    "landing-feed-qa": landing_feed_qa.run,
    "competitor": competitor.run,
    "clm": clm_seo.run_clm,
    "seo": clm_seo.run_seo,
}
def run_all(data):
    findings = []
    for fn in AGENTS.values():
        findings.extend(fn(data))
    return findings
