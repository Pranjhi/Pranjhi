"""Generate the original static introduction artwork for Pranjhi's profile.

Previous banner, role and badge assets are retained as historical artwork;
the current README uses only this two-image introduction pair.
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
    body = f'''<rect width="{width}" height="{height}" rx="8" fill="#181724"/>
<g font-family="Arial,Helvetica,sans-serif">
  <text x="{x}" y="{y}" font-size="{size}" font-weight="600" fill="#f4f2ff">Building useful things.</text>
  <text x="{x}" y="{y+56}" font-size="{29 if mobile else 37}" font-weight="400" fill="#b39aff">Learning what comes next.</text>
</g>'''
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(TITLE)}</title>{body}</svg>\n'''
    (OUT / ('intro-mobile.svg' if mobile else 'intro.svg')).write_text(svg, encoding='utf-8')

print('Generated two static introduction SVGs.')
