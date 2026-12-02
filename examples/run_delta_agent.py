#!/usr/bin/env python3
"""
Zero-dependency Python starter for FlyMilkBear's 6 Apify Delta AI Data Agents.

Quick examples:
  export APIFY_TOKEN="your_apify_token"
  python3 examples/run_delta_agent.py rag --url "https://docs.python.org/3/tutorial/introduction.html"
  python3 examples/run_delta_agent.py ats --boards cloudflare,vercel,stripe --roles AI,RevOps,Sales
  python3 examples/run_delta_agent.py shopify --store "https://allbirds.com" --delta
  python3 examples/run_delta_agent.py hn --query "alternative to" --query "automate workflow"
  python3 examples/run_delta_agent.py news --query "Shopify AI"
  python3 examples/run_delta_agent.py krbiz --query "AI" --query "소상공인"
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

ACTORS = {
    "rag": "flymilkbear~docs-to-clean-markdown-rag-scraper",
    "ats": "flymilkbear~startup-ats-hiring-signal-lead-scraper",
    "shopify": "flymilkbear~shopify-price-stock-delta-monitor",
    "hn": "flymilkbear~hn-buying-intent-lead-monitor",
    "news": "flymilkbear~google-news-brand-pr-delta-monitor",
    "krbiz": "flymilkbear~kr-biz-support-delta-monitor",
}


def build_payload(args: argparse.Namespace) -> dict:
    if args.agent == "rag":
        return {
            "startUrls": [args.url or "https://docs.python.org/3/tutorial/introduction.html"],
            "crawlSubpages": True,
            "maxPages": args.limit,
            "chunkSizeChars": 1500,
            "onlyChangedPages": args.delta,
        }
    if args.agent == "ats":
        boards = [b.strip() for b in args.boards.split(",") if b.strip()]
        roles = [r.strip() for r in args.roles.split(",") if r.strip()]
        return {
            "greenhouseBoards": boards,
            "leverBoards": [],
            "roleKeywords": roles,
            "maxJobsPerCompany": args.limit,
            "deduplicateAcrossRuns": args.delta,
        }
    if args.agent == "shopify":
        return {
            "storeUrls": [args.store or "https://allbirds.com"],
            "maxProductsPerStore": args.limit,
            "onlyChangesAfterFirstRun": args.delta,
        }
    if args.agent == "hn":
        queries = args.query or ["Ask HN: best tool", "alternative to", "automate workflow"]
        return {
            "queries": queries,
            "contentType": "story",
            "minPoints": 0,
            "maxItemsPerQuery": args.limit,
            "deduplicateAcrossRuns": args.delta,
        }
    if args.agent == "news":
        queries = args.query or ["Shopify e-commerce AI", "solo founder SaaS"]
        return {
            "queries": queries,
            "country": "US",
            "language": "en",
            "when": "7d",
            "maxItemsPerQuery": args.limit,
            "deduplicateAcrossRuns": args.delta,
        }
    if args.agent == "krbiz":
        keywords = args.query or ["AI", "자동화", "소상공인"]
        return {
            "keywords": keywords,
            "maxItems": args.limit,
        }
    raise ValueError(f"Unsupported agent: {args.agent}")


def run_actor(actor_key: str, run_input: dict) -> list[dict]:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "Set APIFY_TOKEN first (free platform credits available): "
            "https://apify.com/flymilkbear?fpr=u0e1o9"
        )

    actor_id = ACTORS[actor_key]
    url = f"https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(run_input).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"[HTTP {exc.code}] {body[:500]}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="Run FlyMilkBear Apify Delta Agents")
    parser.add_argument("agent", choices=list(ACTORS.keys()))
    parser.add_argument("--url", help="Target docs/article URL for rag agent")
    parser.add_argument("--store", help="Public Shopify store URL for shopify agent")
    parser.add_argument(
        "--boards",
        default="cloudflare,vercel,figma,stripe",
        help="Comma-separated Greenhouse board slugs for ats agent",
    )
    parser.add_argument(
        "--roles",
        default="AI,Sales,RevOps,Security,Data",
        help="Comma-separated role keywords for ats agent",
    )
    parser.add_argument(
        "--query",
        action="append",
        help="Search query or keyword (repeatable) for hn, news, or krbiz agents",
    )
    parser.add_argument("--limit", type=int, default=20, help="Max items per query/store/company")
    parser.add_argument(
        "--delta",
        action="store_true",
        help="Enable Key-Value Store delta mode (emit only new/changed items across scheduled runs)",
    )
    parser.add_argument("--out", help="Optional path to save full JSON output")
    parser.add_argument("--dry-run", action="store_true", help="Print payload without calling Apify API")
    args = parser.parse_args()

    payload = build_payload(args)
    if args.dry_run:
        print(json.dumps({"actor": ACTORS[args.agent], "input": payload}, ensure_ascii=False, indent=2))
        return 0

    items = run_actor(args.agent, payload)
    if args.out:
        out_path = Path(args.out)
        out_path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[SAVED] {len(items)} items -> {out_path}")
    else:
        print(json.dumps(items[:5], ensure_ascii=False, indent=2))
    print(f"\n[OK] Returned {len(items)} items from {ACTORS[args.agent]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
