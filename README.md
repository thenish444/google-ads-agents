# Google Ads Agents

**10 agents to run Google Ads without a big team.**

For solo performance marketers and small teams handling serious budgets. The agents check spend, search terms, creatives, lead quality and landing pages, then recommend what to change. You approve before anything goes live.

**Try it in 2 minutes, no account or keys needed:** run the demo on sample data below and read the findings.

By [Mohd Danish](https://ansaridanish.com), Head of Performance Marketing. Free and open source, MIT licence.

## What the demo shows

```text
$ PYTHONPATH=src python3 -m google_ads_agents demo --enqueue
26 findings on sample data, including wasted search terms,
a broken landing page, feed price and stock issues,
and a Monday report. Recommendations wait for your approval.
```


**Become a full-stack performance marketer. Automate Google Ads work, with human approvals.**

By [Mohd Danish](https://www.ansaridanish.com) — performance marketing leader, Delhi NCR, 10+ years across Meta, Google and app UA.

> The rule every agent here follows: **agents research, monitor, draft and recommend. Humans approve spend, claims and anything that goes live.**

## Quickstart (sample data, no credentials needed)

```bash
git clone https://github.com/thenish444/google-ads-agents.git
cd google-ads-agents
PYTHONPATH=src python3 -m google_ads_agents.cli agents
PYTHONPATH=src python3 -m google_ads_agents.cli demo --enqueue
PYTHONPATH=src python3 -m google_ads_agents.cli approvals list
PYTHONPATH=src python3 -m google_ads_agents.cli approvals approve <id>
PYTHONPATH=src python3 -m google_ads_agents.cli approvals execute <id>   # dry-run by default
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Python 3.10+, standard library only.

## The agents

| # | Agent | What it does | Human gate |
|---|-------|--------------|------------|
| 1 | `anomaly` | Spend/conversion anomalies, pacing breaches, disapproval-style alerts | Approves any budget/pause action |
| 2 | `creative-analysis` | Scores RSAs/video hooks vs past winners before launch | Approves claims and final copy |
| 3 | `creative-fatigue` | Age + CTR decay refresh alerts | Approves new assets |
| 4 | `account-audit` | 6-check audit (structure, intent, economics, creative, measurement, funnel) with score | Approves the change list |
| 5 | `pruning` | Wasted search terms/placements -> draft negatives/exclusions | Approves every negative |
| 6 | `lead-quality` | Contacted -> counselling -> qualified -> paid; cost per counselling and CAC by campaign | Approves budget shifts |
| 7 | `budget-pacing` | Pacing + gradual reallocation recommendations (10-20% steps) | Approves every budget move |
| 8 | `reporting` | Monday read draft: spend, revenue, ROAS, CAC, what/why/next | Human owns the narrative |
| 9 | `landing-feed-qa` | Broken pages, Merchant Center feed price/stock issues, slow loads | Approves pauses/fixes |
| 10 | `competitor` | Competitor angles/offers -> creative briefs | Verifies claims before use |
| + | `clm` | WhatsApp/email nurture drafts for counselling drop-off | Approves copy + consent rules |
| + | `seo` | Paid-query to SEO/AEO page handover | Approves briefs |

Coverage: **Search, Performance Max, Demand Gen / YouTube, Shopping / Merchant Center**, plus lead-gen and D2C economics.

## Architecture

```mermaid
flowchart LR
    A[Google Ads + CRM + Merchant Center data] --> B[Agents: monitor, analyse, draft]
    B --> C[Findings + proposed actions]
    C --> D{Approval queue<br/>human decides}
    D -->|rejected| E[Logged, nothing changes]
    D -->|approved| F[Dry-run executor by default]
    F -->|env flag + explicit flag + real adapter| G[Google Ads API mutation]
    B --> H[Monday read + alerts]
```

## Safety rules

1. **Dry-run is the default.** No mutation code ships in this repo; `google_ads_client.py` is a gated stub.
2. Execution needs **three gates**: queue item approved by a human, `GOOGLE_ADS_ALLOW_MUTATIONS=true`, and `--execute-approved`.
3. Never commit credentials or real account exports. `.env.example` lists names only; sample data is synthetic.
4. Judge by **cost per counselling / enrolment / CAC and ROAS**, not CPL or CTR alone.
5. Fix lead quality with CLM before killing a channel; shift budgets gradually.

## Connect real data

Export campaign/search-term/creative/feed reports to the CSV shapes in `data/`, or implement a Google Ads API adapter (`google-ads-python`) behind `GoogleAdsClient` that fills the same dictionaries. Keep the approval queue in front of every mutate call, log approver + timestamp, and add rollback notes.

## Repo layout

```
src/google_ads_agents/
  cli.py               # agents | demo | run | approvals
  approvals.py         # human approval queue (JSON)
  google_ads_client.py # gated, dry-run API layer
  agents/              # one module per agent
data/                  # synthetic sample CSVs
tests/                 # unittest suite
```

## License

MIT. Independent project, not affiliated with Google.
