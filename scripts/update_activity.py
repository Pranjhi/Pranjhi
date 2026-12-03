#!/usr/bin/env python3
"""Generate GitHub profile cards with Python's standard library; never invent activity."""
import argparse
import datetime as dt
import html
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
LOGIN = "Pranjhi"


def api(path, payload=None):
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Pranjhi-profile"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if payload is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(
        "https://api.github.com/" + path, headers=headers,
        data=json.dumps(payload).encode() if payload is not None else None,
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def fetch():
    repos = []
    for page in range(1, 101):
        batch = api(f"users/{LOGIN}/repos?type=owner&per_page=100&page={page}")
        repos.extend(r for r in batch if not r["private"])
        if len(batch) < 100:
            break
    result = api("graphql", {
        "query": """query($login: String!) {
          user(login: $login) { contributionsCollection {
            contributionCalendar { totalContributions weeks {
              contributionDays { date contributionCount }
            } }
          } }
        }""", "variables": {"login": LOGIN},
    })
    if result.get("errors"):
        raise RuntimeError("GitHub contribution API failed; previous SVGs preserved")
    calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [d for week in calendar["weeks"] for d in week["contributionDays"]]
    return {"repos": repos, "days": days, "updated": dt.datetime.now(dt.timezone.utc).date().isoformat()}


def streaks(days):
    """Calendar-window streak; today may be unfinished. Dates must be contiguous."""
    longest = running = 0
    previous = None
    for day in days:
        date = dt.date.fromisoformat(day["date"])
        if previous is not None and date != previous + dt.timedelta(days=1):
            running = 0
        running = running + 1 if day["contributionCount"] > 0 else 0
        longest = max(longest, running)
        previous = date
    current = 0
    end = len(days) - 1
    if end >= 0 and days[end]["contributionCount"] == 0:
        end -= 1
    for index in range(end, -1, -1):
        if days[index]["contributionCount"] == 0:
            break
        current += 1
    return current, longest


def svg(width, height, title, body, dark):
    bg, fg, muted, border = ("#0d1720", "#eef5f4", "#a6b7bf", "#263a44") if dark else ("#f7faf9", "#172e36", "#526a72", "#d5e3df")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title, quote=True)}">
<title>{html.escape(title)}</title><style>text{{font-family:Arial,Helvetica,sans-serif;fill:{fg}}}.muted{{fill:{muted};font-size:12px}}.value{{fill:{'#6bd4c5' if dark else '#126b60'};font-size:30px;font-weight:700}}</style>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="12" fill="{bg}" stroke="{border}"/>{body}</svg>'''


def text(x, y, value, cls="", size=None):
    extra = f' font-size="{size}"' if size else ""
    return f'<text x="{x}" y="{y}" class="{cls}"{extra}>{html.escape(str(value))}</text>'


def render(data):
    days = sorted(data["days"], key=lambda d: d["date"])
    if not days or any(d["contributionCount"] < 0 for d in days):
        raise ValueError("A valid contribution calendar is required")
    today = dt.date.fromisoformat(data["updated"])
    days = [d for d in days if dt.date.fromisoformat(d["date"]) <= today]
    if dt.date.fromisoformat(days[-1]["date"]) != today:
        raise ValueError("Contribution calendar must include the update date")
    if any(dt.date.fromisoformat(b["date"]) - dt.date.fromisoformat(a["date"]) != dt.timedelta(days=1) for a, b in zip(days, days[1:])):
        raise ValueError("Contribution calendar must have contiguous dates")
    repos = data["repos"]
    original = [r for r in repos if not r.get("fork")]
    values = [(len(repos), "Public repos"), (sum(r["stargazers_count"] for r in original), "Stars received"), (sum(r["forks_count"] for r in original), "Forks received")]
    current, longest = streaks(days)
    contributions = sum(d["contributionCount"] for d in days)
    footer = f'Updated {data["updated"]} UTC'
    output = {}
    for dark in (False, True):
        suffix = "-dark" if dark else ""
        body = text(24, 33, "PUBLIC GITHUB SNAPSHOT", size=13)
        for x, (value, label) in zip((24, 163, 302), values):
            body += text(x, 87, value, "value") + text(x, 112, label, "muted")
        body += text(24, 149, footer, "muted")
        output[f"stats{suffix}.svg"] = svg(440, 170, f"{LOGIN}: {len(repos)} public repositories; stars and forks of non-fork repositories. {footer}", body, dark)
        body = text(24, 33, "CONTRIBUTION STREAKS", size=13)
        for x, value, label in ((24, current, "Current days"), (163, longest, "Longest days"), (302, contributions, "Contributions")):
            body += text(x, 87, value, "value") + text(x, 112, label, "muted")
        body += text(24, 149, "Calendar window · " + days[0]["date"] + " onward", "muted")
        output[f"streak{suffix}.svg"] = svg(440, 170, f"Current streak {current} days; longest streak {longest} days within the displayed calendar. {footer}", body, dark)
        body = text(24, 32, "A YEAR OF CONTRIBUTIONS", size=13) + text(24, 55, f"{contributions} contributions · {days[0]['date']} — {days[-1]['date']}", "muted")
        start = dt.date.fromisoformat(days[0]["date"])
        start -= dt.timedelta(days=(start.weekday() + 1) % 7)
        colors = ["#20313c", "#174f49", "#22796b", "#3aab95", "#6bd4c5"] if dark else ["#e1ebe7", "#b8e1d6", "#76c6b1", "#3f9c85", "#126b60"]
        for day in days:
            offset = (dt.date.fromisoformat(day["date"]) - start).days
            count = day["contributionCount"]
            level = 0 if count == 0 else min(4, 1 + (count > 3) + (count > 6) + (count > 9))
            x, y = 24 + (offset // 7) * 16, 73 + (offset % 7) * 16
            body += f'<rect x="{x}" y="{y}" width="12" height="12" rx="2" fill="{colors[level]}"><title>{day["date"]}: {count} contributions</title></rect>'
        body += text(24, 215, footer + " · GitHub contribution calendar", "muted")
        output[f"activity{suffix}.svg"] = svg(900, 238, f"Contribution calendar for {LOGIN}. {footer}", body, dark)
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for name, content in output.items():
        temporary = assets / (name + ".tmp")
        temporary.write_text(content)
        temporary.replace(assets / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Render a previously verified API snapshot offline")
    args = parser.parse_args()
    render(json.loads(args.snapshot.read_text()) if args.snapshot else fetch())
