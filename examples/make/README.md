# Make.com Ready-to-Import Blueprints

Run any of the 6 FlyMilkBear Apify Delta Agents on a schedule and pipe clean JSON results straight into **Slack, Discord, Notion, HubSpot, or Google Sheets** with zero code.

## Included Blueprints

| Blueprint | What It Automates | Schedule |
| :--- | :--- | :---: |
| [`make_shopify_delta_blueprint.json`](make_shopify_delta_blueprint.json) | Tracks competitor Shopify price drops, restocks, and new SKUs (`onlyChangesAfterFirstRun: true`) | Daily |
| [`make_ats_hiring_leads_blueprint.json`](make_ats_hiring_leads_blueprint.json) | Detects new Greenhouse/Lever startup hiring signals (`deduplicateAcrossRuns: true`) | Daily |

## 3-Minute Setup

1. **Create a free Make.com account (1-Month Core Plan · 10,000 Credits):**
   - [Start free on Make.com →](https://www.make.com/en/register?pc=flymilkbear)
2. **Get your free Apify API token (platform credits included):**
   - [Open FlyMilkBear Apify Store →](https://apify.com/flymilkbear?fpr=u0e1o9)
3. **Import Blueprint:**
   - In Make.com, click **Create a new scenario** → `...` (More) → **Import Blueprint** → upload one of the `.json` files above.
   - Replace `YOUR_APIFY_TOKEN` and `YOUR_SLACK_OR_DISCORD_WEBHOOK_URL` (or swap Module 3 with Google Sheets / Notion / HubSpot).
   - Click **Run once** to verify, then toggle **Scheduling ON**.

*(Disclosure: Make.com and Apify links above are partner referral links.)*
