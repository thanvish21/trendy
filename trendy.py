#!/usr/bin/env python3
"""trendy — trending GitHub repos in your terminal.

Usage:
    trendy.py                 # top repos created in the last 7 days
    trendy.py python          # filter by language
    trendy.py python 30       # last 30 days
    trendy.py "" 1            # any language, last 24h
"""
import json
import sys
import urllib.parse
import urllib.request
from datetime import date, timedelta

API = "https://api.github.com/search/repositories"


def fetch_trending(language: str = "", days: int = 7, limit: int = 15) -> list[dict]:
    since = (date.today() - timedelta(days=days)).isoformat()
    query = f"created:>{since} stars:>10"
    if language:
        query += f" language:{language}"
    url = f"{API}?{urllib.parse.urlencode({'q': query, 'sort': 'stars', 'order': 'desc', 'per_page': limit})}"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "trendy-cli"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)["items"]


def render(items: list[dict]) -> str:
    if not items:
        return "No trending repos found. Try more days or drop the language filter."
    lines = []
    for i, r in enumerate(items, 1):
        desc = (r.get("description") or "").strip()
        if len(desc) > 80:
            desc = desc[:77] + "..."
        lang = r.get("language") or "-"
        lines.append(f"{i:2}. ⭐ {r['stargazers_count']:>6}  {r['full_name']}  [{lang}]")
        if desc:
            lines.append(f"      {desc}")
        lines.append(f"      {r['html_url']}")
    return "\n".join(lines)


def main() -> None:
    language = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    except ValueError:
        sys.exit(f"days must be a number, got: {sys.argv[2]}")
    try:
        items = fetch_trending(language, days)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            sys.exit("GitHub API rate limit hit. Wait a minute and retry.")
        sys.exit(f"GitHub API error: {e}")
    except urllib.error.URLError as e:
        sys.exit(f"Network error: {e.reason}")
    print(f"🔥 Trending repos — last {days} day(s)"
          + (f", language: {language}" if language else ""))
    print()
    print(render(items))


if __name__ == "__main__":
    main()
