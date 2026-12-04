#!/usr/bin/env python3
"""Generate GitHub-safe typewriter artwork, without hosted services or scripts."""
from pathlib import Path
from html import escape
OUT = Path(__file__).resolve().parents[1] / 'assets' / 'profile'
ROLES = ['Software Engineer', 'MERN Stack Developer', 'Full-stack Developer', 'AI-assisted Development']

def build(dark=False):
    ink = '#c4a0ff' if dark else '#6d28d9'
    css = ['.static{display:none}.line{animation:show 24s step-end infinite}.ink{animation-duration:24s;animation-iteration-count:infinite}.travel{animation-duration:24s;animation-iteration-count:infinite}.blink{animation:blink 1s step-end infinite}',
           '@keyframes show{0%,24.9%{opacity:1}25%,100%{opacity:0}}@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}',
           '@media(prefers-reduced-motion:reduce){.line{display:none;animation:none}.static{display:inline}}']
    groups = []
    for i, role in enumerate(ROLES):
        width = len(role) * 14.4
        css.append(f'@keyframes type{i}{{0%{{clip-path:inset(0 100% 0 0) fill-box}}9%,18.75%{{clip-path:inset(0 0 0 0) fill-box}}24%,100%{{clip-path:inset(0 100% 0 0) fill-box}}}}')
        css.append(f'@keyframes move{i}{{0%{{transform:translateX(0)}}9%,18.75%{{transform:translateX({width}px)}}24%,100%{{transform:translateX(0)}}}}')
        css.append(f'.row{i}{{animation-delay:{i*6}s}}.row{i} .ink{{clip-path:inset(0 100% 0 0) fill-box;animation-name:type{i};animation-timing-function:steps({len(role)},end);animation-delay:{i*6}s}}.row{i} .travel{{animation-name:move{i};animation-timing-function:steps({len(role)},end);animation-delay:{i*6}s}}')
        groups.append(f'<g class="line row{i}" opacity="{1 if i == 0 else 0}" aria-hidden="true"><g class="ink"><text x="0" y="31" textLength="{width}" lengthAdjust="spacingAndGlyphs">{escape(role)}</text></g><g class="travel"><rect class="blink" x="3" y="11" width="2" height="25" rx="1"/></g></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="44" viewBox="0 0 420 44" role="img" aria-labelledby="title desc"><title id="title">Software Engineer · MERN Stack Developer · Full-stack Developer · AI-assisted Development</title><desc id="desc">Animated typing introduction. All four phrases describe Pranjhi's existing experience. Reduced motion displays Software Engineer.</desc><style>{''.join(css)}</style><g fill="{ink}" font-family="Courier New,Courier,monospace" font-size="24" font-weight="700">{''.join(groups)}<text class="static" x="0" y="31">Software Engineer</text></g></svg>
'''

if __name__ == '__main__':
    for dark in (False, True):
        (OUT / ('typing-dark.svg' if dark else 'typing.svg')).write_text(build(dark), encoding='utf-8')
    print('Generated light/dark 24-second typewriter SVGs with reduced-motion fallback.')
