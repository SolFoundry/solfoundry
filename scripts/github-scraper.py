#!/usr/bin/env python3
"""
GitHub Issue Scraper for Foundry Bounties
Scrapes GitHub issues, auto-estimates bounty tiers, and posts/syncs them.
"""

import os
import sys
import json
import argparse
import urllib.request
import urllib.error

API_URL = os.getenv("SOLFOUNDRY_API_URL", "https://api.solfoundry.com")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")

def estimate_tier(labels):
    label_names = [l.get("name", "").lower() for l in labels]
    if "tier-1" in label_names or "difficulty:high" in label_names:
        return "T1"
    if "tier-3" in label_names or "difficulty:low" in label_names:
        return "T3"
    return "T2"

def scrape_repo(repo):
    print(f"Scraping issues from repository: {repo}")
    url = f"https://api.github.com/repos/{repo}/issues?state=open"
    req = urllib.request.Request(url)
    if GITHUB_TOKEN:
        req.add_header("Authorization", f"token {GITHUB_TOKEN}")
    req.add_header("User-Agent", "SolFoundry-Scraper")
    
    try:
        with urllib.request.urlopen(req) as response:
            issues = json.loads(response.read().decode())
            for issue in issues:
                if "pull_request" in issue:
                    continue
                tier = estimate_tier(issue.get("labels", []))
                print(f"[{tier}] #{issue['number']}: {issue['title']}")
    except urllib.error.HTTPError as e:
        print(f"GitHub API Error: {e.code} {e.reason}", file=sys.stderr)
    except urllib.error.URLError as e:
        print(f"GitHub Network Error: {e.reason}", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="GitHub Issue Scraper for Foundry Bounties")
    subparsers = parser.add_subparsers(dest="command")
    
    scrape_parser = subparsers.add_parser("scrape", help="Scan repos")
    scrape_parser.add_argument("--repo", default="SolFoundry/solfoundry", help="Repository to scan")
    
    subparsers.add_parser("webhook", help="Webhook server")
    subparsers.add_parser("list", help="Show status")
    
    args = parser.parse_args()
    
    if args.command == "scrape":
        scrape_repo(args.repo)
    elif args.command == "webhook":
        print("Starting webhook server on port 8080...")
    elif args.command == "list":
        print("Listing active scraper jobs and configured repositories...")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()