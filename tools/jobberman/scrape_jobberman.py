"""Scrape public Jobberman job cards to jobs.csv.

Offline (no requests):  python scrape_jobberman.py --html sample.html
Live (up to 10 pages):  python scrape_jobberman.py

Jobberman's terms (https://www.jobberman.com/terms, clause 22) bar automated
gathering without its written approval. Get approval before a live run.
"""
import argparse
import csv
import random
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import requests
from bs4 import BeautifulSoup

BASE = "https://www.jobberman.com"
START = BASE + "/jobs"
USER_AGENT = "JobListingScraper/1.0 (python-requests; low-rate)"
FIELDS = ["title", "company", "location", "job_type", "salary", "posted_date", "job_url"]
MAX_PAGES = 10
HERE = Path(__file__).resolve().parent

CARD = '[data-cy="listing-cards-components"]'
TITLE = 'a[data-cy="listing-title-link"]'
COMPANY = "h3 + p span"
DESCRIPTION = '[data-cy="description-tile"]'
POSTED = re.compile(r"posted\s+([^)]+)", re.I)
SALARY = re.compile(r"^(NGN|USD|GBP|EUR|₦|\$)\s*[\d,]", re.I)


def robots_rules(text):
    """Rules of the '*' group. urllib.robotparser ignores wildcards, so parse here."""
    rules, agents, in_rules = [], [], False
    for line in text.splitlines():
        key, sep, value = line.split("#")[0].partition(":")
        key, value = key.strip().lower(), value.strip()
        if not sep:
            continue
        if key == "user-agent":
            if in_rules:
                agents, in_rules = [], False
            agents.append(value)
        elif key in ("allow", "disallow"):
            in_rules = True
            if "*" in agents and value:
                rules.append((key, value))
    return rules


def is_allowed(url, rules):
    """Longest matching rule wins; Allow wins a tie (RFC 9309)."""
    parts = urlsplit(url)
    path = parts.path + ("?" + parts.query if parts.query else "")
    best = (-1, True)
    for kind, pattern in rules:
        end = pattern.endswith("$")
        body = pattern[:-1] if end else pattern
        regex = ".*".join(re.escape(p) for p in body.split("*")) + ("$" if end else "")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]


def text_of(node):
    return re.sub(r"\s+", " ", node.get_text(" ", strip=True)) if node else ""


def parse_cards(html):
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for card in soup.select(CARD):
        link = card.select_one(TITLE)
        if not link:
            print("Warning: card without a title link skipped", file=sys.stderr)
            continue
        # Location, job type and salary are the spans in the row after the description.
        tile = card.select_one(DESCRIPTION)
        meta_row = tile.parent.find_next_sibling("div") if tile else None
        meta = [text_of(s) for s in meta_row.find_all("span", recursive=False)] if meta_row else []
        posted = ""
        for span in card.find_all("span"):
            if tile and tile in span.parents:
                continue
            match = POSTED.search(text_of(span))
            if match:
                posted = match.group(1).strip()
                break
        salary = meta[2] if len(meta) > 2 and SALARY.match(meta[2]) else ""
        rows.append({
            "title": text_of(link),
            "company": text_of(card.select_one(COMPANY)),
            "location": meta[0] if meta else "",
            "job_type": meta[1] if len(meta) > 1 else "",
            "salary": salary,
            "posted_date": posted,  # as shown, e.g. "2 days ago"
            "job_url": urljoin(BASE, link["href"]).split("?")[0].split("#")[0],
        })
    return rows


def get(session, url):
    response = session.get(url, timeout=30)
    response.raise_for_status()  # a block or rate limit stops the run; no retries
    return response.text


def crawl(start, max_pages):
    session = requests.Session()
    session.headers["User-Agent"] = USER_AGENT
    rules = robots_rules(get(session, BASE + "/robots.txt"))
    print("Disallowed:", ", ".join(v for k, v in rules if k == "disallow"))
    rows = []
    for page in range(1, max_pages + 1):
        url = start if page == 1 else f"{start}?page={page}"
        if not is_allowed(url, rules):
            print(f"Stop: robots.txt disallows {url}")
            break
        time.sleep(random.uniform(3, 5))
        try:
            found = parse_cards(get(session, url))
        except requests.RequestException as error:
            print(f"Stop: {url} failed: {error}")
            break
        print(f"Page {page}: {len(found)} cards")
        if not found:
            break
        rows += found
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", help="parse a saved page instead of making requests")
    parser.add_argument("--start", default=START)
    parser.add_argument("--pages", type=int, default=MAX_PAGES)
    parser.add_argument("--out", default=str(HERE / "jobs.csv"))
    args = parser.parse_args()
    if not args.start.startswith(START):
        parser.error(f"--start must begin with {START}")

    if args.html:
        rows = parse_cards(Path(args.html).read_text(encoding="utf-8"))
    else:
        rows = crawl(args.start, min(args.pages, MAX_PAGES))
    unique = list({r["job_url"]: r for r in reversed(rows)}.values())[::-1]
    if not unique:
        sys.exit("No rows found; output not written.")
    with open(args.out, "w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, FIELDS)
        writer.writeheader()
        writer.writerows(unique)
    print(f"\n{len(unique)} rows ({len(rows) - len(unique)} duplicates removed) -> {args.out}")
    for row in unique[:5]:
        print(row)


if __name__ == "__main__":
    main()
