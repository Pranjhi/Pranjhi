#!/usr/bin/env python3
"""Self-contained header navigation artwork; native README anchors own interaction."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'profile'
# LinkedIn's recognizable [in] silhouette, kept white and proportionally scaled.
# Brand reference: https://brand.linkedin.com/in-logo
LINKEDIN = 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.124 2.062 2.062 0 0 1 0 4.124zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z'
ICONS = {
    'portfolio': '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 6.5h14M5 17.5h14"/>',
    'credly': '<path d="m8 16-1 6 5-3 5 3-1-6"/><path d="m12 2 3 2 3 .5.5 3 2 3-2 3-.5 3-3 .5-3 2-3-2-3-.5-.5-3-2-3 2-3 .5-3L9 4z"/><path d="m9 10 2 2 4-4"/>',
    'contact': '<rect x="2.5" y="4.5" width="19" height="15" rx="3"/><path d="m3.5 6 8.5 7L20.5 6"/>',
}
BUTTONS = [
    ('portfolio', 'Portfolio', 168, '#8b3cf0', '#5b21b6', '#ffffff'),
    ('linkedin', 'LinkedIn', 128, '#0a66c2', '#084f97', '#ffffff'),
    ('credly', 'Credly', 122, '#ff9b36', '#f27616', '#2f1705'),
    ('contact', 'Contact', 132, '#047857', '#065f46', '#ffffff'),
]

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, label, width, start, end, ink in BUTTONS:
        icon = (f'<g transform="translate(16 14) scale(.833333)" fill="{ink}"><path d="{LINKEDIN}"/></g>' if name == 'linkedin' else
                f'<g transform="translate(16 14) scale(.833333)" fill="none" stroke="{ink}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')
        arrow = '<path d="M141 28l9-9m-8 0h8v8" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>' if name == 'portfolio' else ''
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="56" viewBox="0 0 {width} 56" role="img" aria-labelledby="title desc">
<title id="title">{escape(label)}</title><desc id="desc">{escape('Explore my portfolio — opens external website' if name == 'portfolio' else 'View my LinkedIn profile' if name == 'linkedin' else 'View my Credly credentials' if name == 'credly' else 'Contact me by email')}</desc>
<g transform="translate(0 4)"><defs><linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{start}"/><stop offset="1" stop-color="{end}"/></linearGradient></defs>
<rect x=".5" y=".5" width="{width-1}" height="47" rx="11.5" fill="url(#surface)" stroke="{end}"/>
<rect x="1.5" y="1.5" width="{width-3}" height="45" rx="10.5" fill="none" stroke="#fff" stroke-opacity=".19"/>
{icon}<text x="47" y="29" fill="{ink}" font-family="Arial,Helvetica,sans-serif" font-size="{15 if name == 'portfolio' else 14}" font-weight="600">{escape(label)}</text>{arrow}</g></svg>
'''
        (OUT / f'nav-{name}.svg').write_text(svg, encoding='utf-8')
    print('Generated four 48px header buttons on 56px canvases with wrap gutters.')

if __name__ == '__main__':
    build()
