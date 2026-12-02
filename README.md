# AI Delta Agents Starter (Python + Make.com + n8n + RAG)

> Lightweight, pay-per-result **Delta & Buying-Intent AI Data Agents** that return clean JSON or LLM-ready Markdown in **3–6 seconds** — no bloated HTML dumps, no monthly subscription required.

[![Apify Store](https://img.shields.io/badge/Apify_Store-6_Live_Agents-10b981)](https://apify.com/flymilkbear?fpr=u0e1o9)
[![Make.com Blueprints](https://img.shields.io/badge/Make.com-1_Month_Free_Core-6d28d9)](https://www.make.com/en/register?pc=flymilkbear)
[![Free Browser Tools](https://img.shields.io/badge/Free_Seller_Tools-37%2B_Live-0284c7)](https://flymilkbear.com/tools/)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b)](LICENSE)

---

## Why "Delta-Only" Agents?

Most web scrapers dump 10,000 raw HTML rows and leave your team to build deduplication, diffing, and Markdown cleanup from scratch.

Each agent in this starter kit:
- **Emits only what changed** across scheduled runs (via built-in Key-Value Store state diffing).
- **Runs in 3–6 seconds** on real production endpoints.
- **Costs `$2.00–$2.50` per 1,000 results** (pay-per-result on Apify — test free with Apify platform credits).
- **Plugs directly into Python, `curl`, Make.com, or n8n** with zero custom scraping code.

---

## 6 Live Pay-Per-Result Data Agents

| # | Agent | Verified Benchmark | Pricing | Direct Run Link |
| :-: | :--- | :---: | :---: | :--- |
| 1 | **Clean Markdown Docs & Web Extractor (AI / RAG)** | `~3s` (SHA-256 delta chunks) | `$2.00 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/docs-to-clean-markdown-rag-scraper?fpr=u0e1o9) |
| 2 | **Startup ATS Hiring Signal Lead Scraper** *(Greenhouse & Lever)* | `~6s` (100 real leads) | `$2.50 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/startup-ats-hiring-signal-lead-scraper?fpr=u0e1o9) |
| 3 | **Shopify Price & Stock Delta Monitor** | `~4s` (50 live SKUs) | `$2.50 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/shopify-price-stock-delta-monitor?fpr=u0e1o9) |
| 4 | **Hacker News Buying-Intent Lead Monitor** | `~6s` (80 real leads) | `$2.50 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/hn-buying-intent-lead-monitor?fpr=u0e1o9) |
| 5 | **Google News Brand & Competitor PR Delta Monitor** | `~3s` (23 live articles) | `$2.00 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/google-news-brand-pr-delta-monitor?fpr=u0e1o9) |
| 6 | **Korea Gov Biz Support Delta Monitor** | `~13s` (20+ real notices) | `$2.00 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/kr-biz-support-delta-monitor?fpr=u0e1o9) |

---

## 1. Quick Start — Python (Zero Dependencies)

```bash
export APIFY_TOKEN="your_apify_api_token"

# 1) Extract clean Markdown chunks for RAG pipelines
python3 examples/run_delta_agent.py rag --url "https://docs.python.org/3/tutorial/introduction.html" --limit 5

# 2) Pull Greenhouse startup hiring signals (100 leads in ~6s)
python3 examples/run_delta_agent.py ats --boards cloudflare,vercel,figma,stripe --roles AI,Sales,RevOps --delta

# 3) Monitor Shopify competitor price drops & restocks
python3 examples/run_delta_agent.py shopify --store "https://allbirds.com" --limit 50 --delta

# 4) Find Hacker News threads with active tool-buying intent
python3 examples/run_delta_agent.py hn --query "alternative to" --query "automate workflow" --delta

# 5) Dry-run any agent to inspect the exact API payload without spending credits
python3 examples/run_delta_agent.py ats --dry-run
```

## 2. Quick Start — One-Line `curl`

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/flymilkbear~shopify-price-stock-delta-monitor/run-sync-get-dataset-items?token=${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"storeUrls":["https://allbirds.com"],"maxProductsPerStore":25,"onlyChangesAfterFirstRun":true}'
```

## 3. Quick Start — No-Code (Make.com & n8n Templates)

### Make.com (Importable JSON Blueprints)
- **Free 1-Month Core Plan (10,000 Credits):** [Start free on Make.com →](https://www.make.com/en/register?pc=flymilkbear)
- Import ready-made blueprints from [`examples/make/`](examples/make/README.md):
  - [`examples/make/make_shopify_delta_blueprint.json`](examples/make/make_shopify_delta_blueprint.json) — Daily Shopify competitor price/stock delta → Slack/Discord
  - [`examples/make/make_ats_hiring_leads_blueprint.json`](examples/make/make_ats_hiring_leads_blueprint.json) — Daily Startup ATS hiring signals → Slack/Discord

### n8n (Importable Workflow JSONs)
Import any workflow directly into n8n (**Workflows → Import from File**):
- [`examples/n8n_shopify_delta_workflow.json`](examples/n8n_shopify_delta_workflow.json) — Daily Shopify Price & Stock Delta Monitor
- [`examples/n8n/startup_ats_hiring_leads_to_webhook.json`](examples/n8n/startup_ats_hiring_leads_to_webhook.json) — Startup ATS Hiring Signals → Slack/Discord
- [`examples/n8n/hn_buying_intent_leads_to_slack.json`](examples/n8n/hn_buying_intent_leads_to_slack.json) — Hacker News Buying-Intent Leads (Every 6h) → Slack/Discord
- [`examples/n8n/docs_to_clean_markdown_rag_sync.json`](examples/n8n/docs_to_clean_markdown_rag_sync.json) — Weekly Docs-to-Markdown RAG Delta Sync

---

## Repository Structure

```text
ai-delta-agents-starter/
├── README.md
├── LICENSE
└── examples/
    ├── run_delta_agent.py                              # Zero-dependency Python CLI for all 6 agents
    ├── n8n_shopify_delta_workflow.json                 # Quick-start n8n Shopify monitor
    ├── n8n/
    │   ├── startup_ats_hiring_leads_to_webhook.json    # Greenhouse/Lever B2B leads -> Webhook
    │   ├── hn_buying_intent_leads_to_slack.json        # HN buying-intent -> Webhook
    │   └── docs_to_clean_markdown_rag_sync.json        # Changed docs -> Clean Markdown RAG
    └── make/
        ├── README.md                                   # 3-minute Make.com import guide
        ├── make_shopify_delta_blueprint.json           # Make.com Shopify Delta blueprint
        └── make_ats_hiring_leads_blueprint.json        # Make.com ATS Hiring Leads blueprint
```

---

## More Free E-Commerce & SaaS Tools
- **37+ Free Browser Calculators & Seller Tools (No Login Required):** https://flymilkbear.com/tools/
- **Full Apify Actor Catalog:** https://apify.com/flymilkbear?fpr=u0e1o9

*(Disclosure: Apify and Make.com links above include partner referral tags.)*
