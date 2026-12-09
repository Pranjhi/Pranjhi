"""A dated, compact view of exact GitHub calendar counts, never synthetic activity."""
import datetime as dt
import html
import math


def checked_days(days, through=None):
    result = []
    seen = set()
    for day in sorted(days, key=lambda item: item['date']):
        date = dt.date.fromisoformat(day['date'])
        count = day['contributionCount']
        if type(count) is not int or count < 0 or date in seen:
            raise ValueError('Calendar dates must be unique and counts non-negative integers')
        seen.add(date)
        if through is None or date <= through:
            result.append({'date': date.isoformat(), 'contributionCount': count})
    if not result:
        raise ValueError('An exact contribution calendar is required')
    if any(dt.date.fromisoformat(b['date']) - dt.date.fromisoformat(a['date']) != dt.timedelta(days=1)
           for a, b in zip(result, result[1:])):
        raise ValueError('Calendar must include every date, including zero days')
    return result


def sunday(date):
    return date - dt.timedelta(days=(date.weekday() + 1) % 7)


def select_focus(days, max_weeks=26, min_weeks=8):
    """Maximize active days in a contiguous 26-week window, then trim empty edges.

    Ties use contribution count, then the latest window. Keep all interior zeros.
    A minimum eight-week view prevents a single busy day masquerading as a streak.
    """
    days = checked_days(days)
    first = sunday(dt.date.fromisoformat(days[0]['date']))
    last = sunday(dt.date.fromisoformat(days[-1]['date']))
    weeks = (last - first).days // 7 + 1
    totals, active = [0] * weeks, [0] * weeks
    for day in days:
        index = (dt.date.fromisoformat(day['date']) - first).days // 7
        totals[index] += day['contributionCount']
        active[index] += day['contributionCount'] > 0
    span = min(max_weeks, weeks)
    best = max(range(weeks - span + 1), key=lambda i: (sum(active[i:i+span]), sum(totals[i:i+span]), i))
    indices = [i for i in range(best, best + span) if active[i]]
    lo, hi = (indices[0], indices[-1]) if indices else (max(0, weeks-min_weeks), weeks-1)
    while hi - lo + 1 < min(min_weeks, weeks):
        if hi < weeks - 1:
            hi += 1
        elif lo:
            lo -= 1
        else:
            break
    start = max(dt.date.fromisoformat(days[0]['date']), first + dt.timedelta(weeks=lo))
    end = min(dt.date.fromisoformat(days[-1]['date']), first + dt.timedelta(weeks=hi, days=6))
    return [day for day in days if start.isoformat() <= day['date'] <= end.isoformat()]


def focus_svg(days, updated, dark=False, mobile=False):
    selected = select_focus(days)
    start, end = [dt.date.fromisoformat(selected[i]['date']) for i in (0, -1)]
    origin = sunday(start)
    weeks = (sunday(end) - origin).days // 7 + 1
    columns = min(13, weeks) if mobile else weeks
    step, cell = (36, 28) if mobile else (28, 21)
    width = max(480 if mobile else 640, columns*step + 92)
    panels = math.ceil(weeks / columns)
    panel_height = 7*step + 38
    top = 143 if mobile else 120
    height = top + panels*panel_height + 58
    bg, fg, muted, empty, edge = ('#101d18','#e5f7ed','#a9c7b7','#20352b','#2c4638') if dark else ('#f5faf7','#173b2b','#426b56','#e3eee7','#cddfd3')
    colors = ['#155e46','#16835d','#32b982','#93e9b9'] if dark else ['#b2ddc2','#67bc8b','#25965c','#09673c']
    active = [day for day in selected if day['contributionCount']]
    total = sum(day['contributionCount'] for day in selected)
    period = f'{start:%d %b %Y} — {end:%d %b %Y}'
    description = f'{total} contributions on {len(active)} active days. {period}. Most active contiguous window of up to 26 weeks, trimmed to at least eight weeks. Interior zero days are retained. A decorative snake follows active dates without changing counts. Updated {updated} UTC.'
    defs = ''.join(f'<linearGradient id="level-{i+1}" x2="0" y2="1"><stop stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity=".77"/></linearGradient>' for i,color in enumerate(colors))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc"><title id="title">Contribution focus · {html.escape(period)}</title><desc id="desc">{html.escape(description)}</desc><defs>{defs}</defs>',
           f'<style>text{{font-family:Arial,Helvetica,sans-serif;fill:{fg}}}.muted{{fill:{muted}}}.snake-segment{{opacity:0;animation:journey 18s linear infinite}}@media(prefers-reduced-motion:reduce){{.snake{{display:none}}}}</style>',
           f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="12" fill="{bg}" stroke="{edge}"/>',
           f'<text x="24" y="{42 if mobile else 36}" font-size="{32 if mobile else 23}" font-weight="600">Contribution focus</text>',
           f'<text x="24" y="{74 if mobile else 62}" font-size="{19 if mobile else 14}" class="muted">Historical focus · {html.escape(period)}</text>',
           f'<text x="24" y="{105 if mobile else 87}" font-size="{22 if mobile else 14}">{total} contributions · {len(active)} active days</text>']
    positions = []
    for panel in range(panels):
        panel_start = origin + dt.timedelta(weeks=panel*columns)
        panel_end = min(end, panel_start + dt.timedelta(weeks=columns, days=-1))
        y0 = top + panel*panel_height
        out.append(f'<text x="54" y="{y0-12}" font-size="{16 if mobile else 12}" class="muted">{panel_start:%b %Y} — {panel_end:%b %Y}</text>')
        for day_index, label in ((1,'M'),(3,'W'),(5,'F')):
            out.append(f'<text x="23" y="{y0+day_index*step+cell-5}" font-size="{16 if mobile else 11}" class="muted">{label}</text>')
        for day in selected:
            date = dt.date.fromisoformat(day['date'])
            index = (date-origin).days
            week, weekday = index//7, index%7
            if week//columns != panel:
                continue
            x, y = 54 + week%columns*step, y0 + weekday*step
            count = day['contributionCount']
            level = 0 if not count else 1 + (count>3) + (count>6) + (count>9)
            fill = f'url(#level-{level})' if level else empty
            out.append(f'<rect data-date="{day["date"]}" data-count="{count}" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{fill}" stroke="{edge}" stroke-width=".65"><title>{day["date"]}: {count} contributions</title></rect>')
            if count:
                positions.append((day['date'],x+cell/2,y+cell/2))
    positions.sort()
    if len(positions) > 1:
        frames = []
        for i,(_,x,y) in enumerate(positions):
            point = 5 + (90*i/max(1,len(positions)-1))
            frames.append(f'{point:.3f}%{{transform:translate({x}px,{y}px);opacity:1}}')
        x0,y0=positions[0][1:];xn,yn=positions[-1][1:]
        out.append(f'<style>@keyframes journey{{0%{{transform:translate({x0}px,{y0}px);opacity:0}}'+''.join(frames)+f'100%{{transform:translate({xn}px,{yn}px);opacity:0}}}}</style>')
        # The trail is decorative: no grid cell is removed, recolored or counted twice.
        out.append('<g class="snake" aria-hidden="true">')
        for segment in range(3, -1, -1):
            size = 9 if segment == 0 else 7 - segment
            fill = ('#e1ffed' if dark else '#074c32') if segment == 0 else '#42bd88'
            out.append(f'<g class="snake-segment" style="animation-delay:{segment*.16:.2f}s"><rect x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" rx="2" fill="{fill}"/>')
            if segment == 0:
                out.append(f'<circle cx="2" cy="-2" r="1" fill="{bg}"/><circle cx="2" cy="2" r="1" fill="{bg}"/>')
            out.append('</g>')
        out.append('</g>')
    fy = height-37
    out.append(f'<text x="24" y="{fy}" font-size="{16 if mobile else 12}" class="muted">Updated {updated} UTC · GitHub calendar</text>')
    labels = ['0','1–3','4–6','7–9','10+']
    for i,label in enumerate(labels):
        x=24+i*(88 if mobile else 68)
        fill=empty if not i else f'url(#level-{i})'
        out.append(f'<rect x="{x}" y="{height-22}" width="10" height="10" rx="2" fill="{fill}"/><text x="{x+15}" y="{height-13}" font-size="{14 if mobile else 10}" class="muted">{label}</text>')
    return ''.join(out)+'</svg>\n'
