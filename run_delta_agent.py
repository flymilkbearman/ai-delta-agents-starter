#!/usr/bin/env python3
"""
Zero-dependency Python starter for FlyMilkBear's 6 Apify Delta AI Data Agents.
Usage:
  export APIFY_TOKEN="your_token"
  python3 examples/run_delta_agent.py rag --url "https://example.com/docs"
  python3 examples/run_delta_agent.py shopify --store "https://allbirds.com"
  python3 examples/run_delta_agent.py hn
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request

ACTORS = {
    "rag": "flymilkbear~docs-to-clean-markdown-rag-scraper",
    "ats": "flymilkbear~startup-ats-hiring-signal-lead-scraper",
    "shopify": "flymilkbear~shopify-price-stock-delta-monitor",
    "hn": "flymilkbear~hn-buying-intent-lead-monitor",
    "news": "flymilkbear~google-news-brand-pr-delta-monitor",
    "krbiz": "flymilkbear~kr-biz-support-delta-monitor",
}


def run_actor(actor_key: str, run_input: dict) -> list[dict]:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_TOKEN first: https://apify.com/flymilkbear?fpr=u0e1o9")

    actor_id = ACTORS[actor_key]
    url = f"https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(run_input).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Run FlyMilkBear Apify Delta Agents")
    parser.add_argument("agent", choices=list(ACTORS.keys()))
    parser.add_argument("--url", help="Target URL for rag agent")
    parser.add_argument("--store", help="Shopify store URL for shopify agent")
    parser.add_argument("--query", default="AI automation", help="Keyword for news/hn agent")
    args = parser.parse_args()

    payload: dict = {}
    if args.agent == "rag":
        payload = {"startUrls": [{"url": args.url or "https://flymilkbear.com/tools/"}], "maxPages": 3}
    elif args.agent == "shopify":
        payload = {"storeUrls": [args.store or "https://allbirds.com"], "maxProducts": 25}
    elif args.agent == "news":
        payload = {"queries": [args.query], "maxItems": 20}
    elif args.agent == "hn":
        payload = {"maxItems": 30}
    elif args.agent == "ats":
        payload = {"maxItems": 50}

    items = run_actor(args.agent, payload)
    print(json.dumps(items[:5], ensure_ascii=False, indent=2))
    print(f"\n[OK] Returned {len(items)} items from {ACTORS[args.agent]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
