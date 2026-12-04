#!/usr/bin/env python3
"""Generate GitHub profile cards with Python's standard library; never invent activity."""
import argparse
import datetime as dt
import html
import json
import os
from pathlib import Path
import tempfile
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from activity_focus import checked_days, focus_svg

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
    languages = {}
    for repo in repos:
        if not repo.get("fork"):
            for language, byte_count in api(f'repos/{repo["full_name"]}/languages').items():
                languages[language] = languages.get(language, 0) + byte_count
    result = api("graphql", {
        "query": """query($login: String!) {
          user(login: $login) { contributionsCollection {
            contributionYears
            contributionCalendar { totalContributions weeks {
              contributionDays { date contributionCount }
            } }
          } }
        }""", "variables": {"login": LOGIN},
    })
    if result.get("errors"):
        raise RuntimeError("GitHub contribution API failed; previous SVGs preserved")
    collection = result["data"]["user"]["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    days = [d for week in calendar["weeks"] for d in week["contributionDays"]]
    now = dt.datetime.now(dt.timezone.utc)
    history = []
    years = collection.get('contributionYears', [])
    for year in range(min(years), now.year+1) if years else []:
        end = min(now, dt.datetime(year,12,31,23,59,59,tzinfo=dt.timezone.utc))
        response = api('graphql', {'query': '''query($login:String!, $from:DateTime!, $to:DateTime!) {
          user(login:$login) { contributionsCollection(from:$from,to:$to) {
            contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
          } }
        }''', 'variables': {'login':LOGIN,'from':f'{year}-01-01T00:00:00Z','to':end.isoformat()}})
        if response.get('errors'):
            raise RuntimeError('Historical contribution API failed; previous SVGs preserved')
        annual = response['data']['user']['contributionsCollection']['contributionCalendar']
        annual_days = [d for week in annual['weeks'] for d in week['contributionDays']]
        if sum(d['contributionCount'] for d in annual_days) != annual['totalContributions']:
            raise ValueError('Historical calendar total does not match daily counts')
        history.extend(annual_days)
    return {"repos": repos, "languages": languages, "days": days, 'history_days':history or days, "updated": now.date().isoformat()}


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
    bg, fg, muted, border = ("#101019", "#f4f2ff", "#b6b3ce", "#363348") if dark else ("#faf9ff", "#282136", "#625a76", "#ddd8e9")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title, quote=True)}">
<title>{html.escape(title)}</title><style>text{{font-family:Arial,Helvetica,sans-serif;fill:{fg}}}.muted{{fill:{muted};font-size:12px}}.value{{fill:{'#b39aff' if dark else '#6c4dba'};font-size:30px;font-weight:700}}</style>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="12" fill="{bg}" stroke="{border}"/>{body}</svg>'''


def text(x, y, value, cls="", size=None):
    extra = f' font-size="{size}"' if size else ""
    return f'<text x="{x}" y="{y}" class="{cls}"{extra}>{html.escape(str(value))}</text>'


def language_shares(languages, limit=5):
    """Actual repository byte shares; never use these as proficiency percentages."""
    if any(not isinstance(value, int) or value < 0 for value in languages.values()):
        raise ValueError("Language counts must be non-negative integer bytes")
    ranked = sorted(((key, value) for key, value in languages.items() if value), key=lambda item: (-item[1], item[0]))
    total = sum(value for _, value in ranked)
    if not total:
        return []
    visible = ranked[:limit]
    if len(ranked) > limit:
        visible.append(("Other", sum(value for _, value in ranked[limit:])))
    return [(name, byte_count / total * 100) for name, byte_count in visible]


def language_card(languages, footer, dark, mobile=False):
    shares = language_shares(languages)
    width, height = (600, 440) if mobile else (900, 218)
    body = text(24, 35, "MOST-USED LANGUAGES", size=16)
    body += text(24, 62, "Public non-fork repositories · GitHub language bytes", "muted")
    colors = ["#b39aff", "#86e5e9", "#dfb4ed", "#a9b4f8", "#e7c395", "#a6b5ad"] if dark else ["#6c4dba", "#207379", "#a35db5", "#5268bd", "#8b652f", "#557263"]
    if not shares:
        body += text(24, 110, "Language breakdown unavailable · last successful data is retained", "muted")
    else:
        cursor = 24
        for index, (name, share) in enumerate(shares):
            segment = (width - 48) * share / 100
            body += f'<rect x="{cursor:.3f}" y="83" width="{segment:.3f}" height="13" fill="{colors[index]}"><title>{html.escape(name)}: {share:.1f}% of language bytes</title></rect>'
            cursor += segment
            x = 24 if mobile else 24 + (index % 3) * 285
            y = 135 + index * 44 if mobile else 133 + (index // 3) * 36
            body += f'<circle cx="{x+5}" cy="{y-6}" r="4" fill="{colors[index]}"/>'
            body += text(x+20, y, f"{name}  {share:.1f}%", size=22 if mobile else 16)
    body += text(24, height-18, footer + " · Code distribution, not proficiency", "muted")
    return svg(width, height, "Most-used languages by public repository code bytes. " + footer, body, dark)


def render(data, output_dir=None):
    days = sorted(data["days"], key=lambda d: d["date"])
    if not days or any(d["contributionCount"] < 0 for d in days):
        raise ValueError("A valid contribution calendar is required")
    today = dt.date.fromisoformat(data["updated"])
    days = [d for d in days if dt.date.fromisoformat(d["date"]) <= today]
    if dt.date.fromisoformat(days[-1]["date"]) != today:
        raise ValueError("Contribution calendar must include the update date")
    if any(dt.date.fromisoformat(b["date"]) - dt.date.fromisoformat(a["date"]) != dt.timedelta(days=1) for a, b in zip(days, days[1:])):
        raise ValueError("Contribution calendar must have contiguous dates")
    days = checked_days(days, today)
    history = checked_days(data.get('history_days', days), today)
    if history[-1]['date'] != data['updated']:
        raise ValueError('Historical calendar must include the update date')
    history_map = {d['date']:d['contributionCount'] for d in history}
    if any(history_map.get(d['date']) != d['contributionCount'] for d in days):
        raise ValueError('Recent and historical calendars disagree')
    repos = data["repos"]
    original = [r for r in repos if not r.get("fork")]
    values = [(len(repos), "Public repos"), (sum(r["stargazers_count"] for r in original), "Stars received"), (sum(r["forks_count"] for r in original), "Forks received")]
    current, longest = streaks(days)
    contributions = sum(d["contributionCount"] for d in days)
    footer = f'Updated {data["updated"]} UTC'
    language_shares(data.get("languages", {}))
    output = {}
    for dark in (False, True):
        suffix = "-dark" if dark else ""
        body = text(24, 33, "PUBLIC GITHUB SNAPSHOT", size=13)
        for x, (value, label) in zip((24, 163, 302), values):
            body += text(x, 87, value, "value") + text(x, 112, label, "muted")
        body += text(24, 149, footer, "muted")
        output[f"languages{suffix}.svg"] = language_card(data.get("languages", {}), footer, dark)
        output[f"languages-mobile{suffix}.svg"] = language_card(data.get("languages", {}), footer, dark, mobile=True)
        output[f"stats{suffix}.svg"] = svg(440, 170, f"{LOGIN}: {len(repos)} public repositories; stars and forks of non-fork repositories. {footer}", body, dark)
        body = text(24, 33, "CONTRIBUTION STREAKS", size=13)
        for x, value, label in ((24, current, "Current days"), (163, longest, "Longest days"), (302, contributions, "Contributions")):
            body += text(x, 87, value, "value") + text(x, 112, label, "muted")
        body += text(24, 149, "Calendar window · " + days[0]["date"] + " onward", "muted")
        output[f"streak{suffix}.svg"] = svg(440, 170, f"Current streak {current} days; longest streak {longest} days within the displayed calendar. {footer}", body, dark)
        body = text(24, 32, "A YEAR OF CONTRIBUTIONS", size=13) + text(24, 55, f"{contributions} contributions · {days[0]['date']} — {days[-1]['date']}", "muted")
        start = dt.date.fromisoformat(days[0]["date"])
        start -= dt.timedelta(days=(start.weekday() + 1) % 7)
        colors = ["#20352b", "#155e46", "#16835d", "#32b982", "#93e9b9"] if dark else ["#e3eee7", "#b2ddc2", "#67bc8b", "#25965c", "#09673c"]
        for day in days:
            offset = (dt.date.fromisoformat(day["date"]) - start).days
            count = day["contributionCount"]
            level = 0 if count == 0 else min(4, 1 + (count > 3) + (count > 6) + (count > 9))
            x, y = 24 + (offset // 7) * 16, 73 + (offset % 7) * 16
            body += f'<rect x="{x}" y="{y}" width="12" height="12" rx="2" fill="{colors[level]}"><title>{day["date"]}: {count} contributions</title></rect>'
        body += text(24, 215, footer + " · GitHub contribution calendar", "muted")
        output[f"activity{suffix}.svg"] = svg(900, 238, f"Contribution calendar for {LOGIN}. {footer}", body, dark)
        for mobile in (False, True):
            output[f'activity-focus{"-mobile" if mobile else ""}{suffix}.svg'] = focus_svg(history, data['updated'], dark, mobile)
    # Validate the complete batch before touching any existing snapshot.
    for content in output.values():
        if ET.fromstring(content).tag != '{http://www.w3.org/2000/svg}svg':
            raise ValueError('Generated asset is not an SVG')
    snapshot = {'schemaVersion':2,'login':LOGIN,'updated':data['updated'],
                'repos':[{key:r[key] for key in ('full_name','fork','stargazers_count','forks_count') if key in r} for r in repos],
                'languages':data.get('languages',{}),'days':days,'history_days':history,
                'source':'Exact viewer-visible GitHub contribution calendar counts; no private repository details'}
    output['activity-data.json'] = json.dumps(snapshot, separators=(',',':'))+'\n'
    assets = Path(output_dir) if output_dir else ROOT / "assets"
    assets.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.activity-',dir=assets.parent) as stage:
        stage = Path(stage)
        for name, content in output.items():
            (stage/name).write_text(content, encoding='utf-8')
        for name in output:
            (stage/name).replace(assets/name)
    print(f'Generated {len(output)-1} validated SVGs and an exact-count snapshot for {data["updated"]}')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Render a previously verified API snapshot offline")
    parser.add_argument('--output-dir', type=Path, help='Generate into an isolated directory for workflow verification')
    args = parser.parse_args()
    render(json.loads(args.snapshot.read_text()) if args.snapshot else fetch(), args.output_dir)
