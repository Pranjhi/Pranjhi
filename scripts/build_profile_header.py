"""Generate original local SVGs for the compact, reference-inspired profile."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'profile'
OUT.mkdir(parents=True, exist_ok=True)


def svg(name, width, height, title, body):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{body}</svg>\n', encoding='utf-8')


for mobile in (False, True):
    w, h = (600, 260) if mobile else (980, 238)
    x = 34 if mobile else 40
    subtitles = (['Software Engineer · MERN Stack Developer', 'AI-Assisted Engineering'] if mobile else
                 ['Software Engineer · MERN Stack Developer · AI-Assisted Engineering'])
    content = f'<text x="{x}" y="95" font-size="{48 if mobile else 58}" font-weight="700" fill="#f5f6fa">Pranjhi Singh</text>'
    for i, line in enumerate(subtitles):
        content += f'<text x="{x}" y="{139+i*31}" font-size="{21 if mobile else 20}" fill="#b6b3ce">{line}</text>'
    y = 200 if mobile else 171
    for label, width in [('3+ YEARS', 108), ('MERN STACK', 133), ('GRAPHQL', 113), ('CLAUDE', 102)]:
        content += f'<rect x="{x}" y="{y}" width="{width}" height="28" rx="6" fill="#292638"/><text x="{x+width/2}" y="{y+19}" text-anchor="middle" font-size="12" font-weight="600" letter-spacing=".7" fill="#f4f2ff">{label}</text>'
        x += width + 10
    geometry = ''
    if not mobile:
        geometry = '<g font-family="Arial,Helvetica,sans-serif" font-size="13" text-anchor="middle">'
        for i, label in enumerate(['INTERFACE', 'API', 'DATA']):
            y = 48 + i*43
            geometry += f'<rect x="802" y="{y}" width="125" height="29" rx="4" fill="#181724" stroke="#665b83"/><text x="864" y="{y+19}" fill="#86e5e9">{label}</text>'
            if i < 2:
                geometry += f'<path d="M864 {y+29}v14" stroke="#86e5e9" stroke-width="1.5"/>'
        geometry += '</g>'
    svg('banner-mobile.svg' if mobile else 'banner.svg', w, h,
        'Pranjhi Singh — Software Engineer · MERN Stack Developer · AI-Assisted Engineering',
        f'<defs><linearGradient id="surface"><stop stop-color="#1e1b30"/><stop offset=".67" stop-color="#181724"/><stop offset="1" stop-color="#11121d"/></linearGradient></defs><rect width="{w}" height="{h}" rx="10" fill="url(#surface)"/><g font-family="Arial,Helvetica,sans-serif">{content}</g>{geometry}')

roles = ['Software Engineer @ Successive Digital', 'MERN Stack Developer', 'AI-Assisted Engineering']
style = '''<style>.role{opacity:0}.r0{opacity:1;animation:r0 15s step-end infinite}.r1{animation:r1 15s step-end infinite}.r2{animation:r2 15s step-end infinite}
@keyframes r0{0%,33.332%{opacity:1}33.333%,100%{opacity:0}}@keyframes r1{0%,33.332%{opacity:0}33.333%,66.665%{opacity:1}66.666%,100%{opacity:0}}@keyframes r2{0%,66.665%{opacity:0}66.666%,99.999%{opacity:1}100%{opacity:0}}
@media(prefers-reduced-motion:reduce){.role{animation:none!important}.r0{opacity:1}.r1,.r2{opacity:0}}</style>'''
for mobile in (False, True):
    width, height = (600, 76) if mobile else (680, 52)
    body = style + f'<rect width="{width}" height="{height}" rx="6" fill="#181724"/>'
    for i, role in enumerate(roles):
        lines = ['Software Engineer', 'at Successive Digital'] if mobile and i == 0 else [role]
        for j, line in enumerate(lines):
            y = (30+j*29 if len(lines)==2 else 47) if mobile else 34
            body += f'<text class="role r{i}" x="{width/2}" y="{y}" text-anchor="middle" font-family="Consolas,monospace" font-size="{28 if mobile else 22}" font-weight="600" fill="#b39aff">{escape(line)}</text>'
    svg('roles-mobile.svg' if mobile else 'roles.svg', width, height, 'Software Engineer at Successive Digital · MERN Stack Developer · AI-Assisted Engineering', body)

for filename, label, action, color in [('linkedin.svg','LINKEDIN','CONNECT','#0969b5'),('portfolio.svg','PORTFOLIO','EXPLORE','#4e478c'),('credly.svg','CREDLY','BADGES','#a84400'),('email.svg','EMAIL','SAY HELLO','#b82e3b')]:
    svg(filename, 210, 30, f'{label.title()} · {action.title()}', f'<rect width="210" height="30" rx="3" fill="#444b55"/><path d="M103 0H207Q210 0 210 3V27Q210 30 207 30H103Z" fill="{color}"/><g font-family="Arial,Helvetica,sans-serif" font-size="11" font-weight="700" letter-spacing="1" fill="white" text-anchor="middle"><text x="51" y="19">{label}</text><text x="157" y="19">{action}</text></g>')

print('Generated eight compact profile SVGs.')
