"""Generate Midnight Violet introduction and action artwork for GitHub Markdown.

Previous banner, role and badge assets are retained as historical artwork;
The README retains native text and links; SVGs supply only self-contained artwork.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'profile'
OUT.mkdir(parents=True, exist_ok=True)
TITLE = 'Building useful things. Learning what comes next.'

for mobile in (False, True):
    width, height = (600, 195) if mobile else (980, 205)
    x = 32 if mobile else 44
    size = 39 if mobile else 51
    y = 78 if mobile else 86
    # Countable geometry frames the two lines; the identity and contacts stay
    # selectable native text above this artwork, rather than a name-card clone.
    body = f'''<defs><linearGradient id="midnight" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#111015"/><stop offset="1" stop-color="#2c2039"/></linearGradient></defs>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="14" fill="url(#midnight)" stroke="#4c3b60"/>
<g font-family="Arial,Helvetica,sans-serif">
  <text x="{x}" y="{y}" font-size="{size}" font-weight="600" fill="#f1ebff">Building useful things.</text>
  <text x="{x}" y="{y+56}" font-size="{29 if mobile else 37}" font-weight="400" fill="#c1a6ff">Learning what comes next.</text>
</g>'''
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(TITLE)}</title>{body}</svg>\n'''
    (OUT / ('intro-mobile.svg' if mobile else 'intro.svg')).write_text(svg, encoding='utf-8')

for name, label, width, primary in [
    ('live-demo', 'Live Demo', 116, True),
    ('github', 'GitHub', 98, False),
    ('technical-notes', 'Tech notes', 116, False),
    ('read-pr', 'Read PR', 104, True),
    ('upstream', 'Upstream', 112, False),
]:
    background, foreground = ('#c1a6ff', '#21132f') if primary else ('#292131', '#e4d8f6')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="44" viewBox="0 0 {width} 44" role="img" aria-labelledby="title"><title id="title">{escape(label)}</title><rect x=".5" y=".5" width="{width-1}" height="43" rx="7" fill="{background}" stroke="{'#c1a6ff' if primary else '#604b76'}"/><text x="14" y="27" font-family="Arial,Helvetica,sans-serif" font-size="13" font-weight="600" fill="{foreground}">{escape(label)}</text><path d="M{width-27} 27l10-10m-9 0h9v9" fill="none" stroke="{foreground}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>\n'''
    (OUT / f'action-{name}.svg').write_text(svg, encoding='utf-8')

print('Generated two static introductions and five link-button SVGs.')
