# AI Delta Agents Starter (Python + n8n + RAG Templates)

> Lightweight, pay-per-result **Delta & Buying-Intent AI Data Agents** that return clean JSON or LLM-ready Markdown in **3–6 seconds** — no bloated HTML dumps, no monthly subscription required.

[![Free Browser Tools](https://img.shields.io/badge/Free_Seller_Tools-37%2B_Live-0284c7)](https://flymilkbear.com/tools/)
[![Apify Store](https://img.shields.io/badge/Apify_Store-6_Live_Agents-10b981)](https://apify.com/flymilkbear?fpr=u0e1o9)

---

## 6 Live Pay-Per-Result Data Agents (`$2.00–$2.50 / 1,000 results`)

| # | Agent | Verified Speed | Pricing | Direct Run Link |
| :-: | :--- | :---: | :---: | :--- |
| 1 | **Clean Markdown Docs & Web Extractor (AI / RAG)** | `~3s` | `$2.00 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/docs-to-clean-markdown-rag-scraper?fpr=u0e1o9) |
| 2 | **Startup ATS Hiring Signal Lead Scraper** *(Greenhouse & Lever)* | `~6s` (100 leads) | `$2.50 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/startup-ats-hiring-signal-lead-scraper?fpr=u0e1o9) |
| 3 | **Shopify Price & Stock Delta Monitor** | `~4s` (50 SKUs) | `$2.50 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/shopify-price-stock-delta-monitor?fpr=u0e1o9) |
| 4 | **Hacker News Buying-Intent Lead Monitor** | `~6s` (80 leads) | `$2.50 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/hn-buying-intent-lead-monitor?fpr=u0e1o9) |
| 5 | **Google News Brand & Competitor PR Delta Monitor** | `~3s` (23 articles) | `$2.00 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/google-news-brand-pr-delta-monitor?fpr=u0e1o9) |
| 6 | **Korea Gov Biz Support Delta Monitor** | `~13s` (20+ notices) | `$2.00 / 1k` | [Run on Apify →](https://apify.com/flymilkbear/kr-biz-support-delta-monitor?fpr=u0e1o9) |

---

## Quick Start (Python — Zero Dependencies)

```bash
export APIFY_TOKEN="your_apify_api_token"
python3 examples/run_delta_agent.py rag --url "https://docs.python.org/3/library/urllib.request.html"
python3 examples/run_delta_agent.py shopify --store "https://allbirds.com"
python3 examples/run_delta_agent.py hn
```

## Quick Start (No-Code: Make.com or n8n)

- **Make.com (Free 1-Month Core Plan · 10,000 Credits):** Connect any of the 6 Apify agents above directly to Slack, Notion, or Google Sheets with zero code → [Start free on Make.com →](https://www.make.com/en/register?pc=flymilkbear)
- **n8n:** Import [`examples/n8n_shopify_delta_workflow.json`](examples/n8n_shopify_delta_workflow.json) directly into n8n to run a daily Shopify competitor price-drop & restock monitor.

---

## More Free E-Commerce & SaaS Tools
- **37+ Free Browser Calculators & Seller Tools (No Login):** https://flymilkbear.com/tools/
- **Full Apify Actor Catalog:** https://apify.com/flymilkbear?fpr=u0e1o9

*(Disclosure: Apify and Make.com links above include partner referral tags.)*
