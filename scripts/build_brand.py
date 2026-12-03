#!/usr/bin/env python3
"""Build self-contained PRANJHI.EXE vector artwork; no external fonts or scripts."""
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/universe'
INK='#101019'; PANEL='#181724'; BORDER='#363348'; WHITE='#f4f2ff'; MUTED='#b6b3ce'; CYAN='#86e5e9'; VIOLET='#b39aff'
def text(x,y,value,size=20,fill=WHITE,weight='400',extra=''):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" {extra}>{escape(str(value))}</text>'
def svg(name,w,h,title,body,extra=''):
 OUT.mkdir(exist_ok=True)
 (OUT/name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">Custom Pranjhi Singh portfolio artwork. All credential evidence is linked in the README.</desc>
<defs><linearGradient id="surface" x2="1" y2="1"><stop stop-color="#1e1b30"/><stop offset="1" stop-color="#11121d"/></linearGradient><linearGradient id="edge"><stop stop-color="#a793e0" stop-opacity=".7"/><stop offset=".5" stop-color="#414257"/><stop offset="1" stop-color="#79bfc8" stop-opacity=".6"/></linearGradient></defs>
<style>text{{font-family:Arial,Helvetica,sans-serif}}.mono{{font-family:ui-monospace,Consolas,monospace}}.motion{{animation:flow 6s ease-out 1 both}}@keyframes flow{{from{{stroke-dashoffset:140}}to{{stroke-dashoffset:0}}}}@media(prefers-reduced-motion:reduce){{.motion{{animation:none}}.cursor{{animation:none}}}}</style>{extra}
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="18" fill="url(#surface)" stroke="url(#edge)"/>{body}</svg>''')
# The wordmark is authored geometry, rather than a font that a remote SVG renderer may not have.
GLYPHS={'P':'M0 64V0H27Q43 0 43 17T27 34H0','R':'M0 64V0H27Q43 0 43 17T27 34H0M25 34L46 64','A':'M0 64L21 0H25L46 64M9 41H37','N':'M0 64V0H3L43 64H46V0','J':'M43 0V45Q43 64 22 64T0 43','H':'M0 0V64M45 0V64M0 31H45','I':'M0 0H26M13 0V64M0 64H26','E':'M44 0H0V64H44M0 31H35','X':'M0 0L44 64M44 0L0 64'}
def wordmark(x,y,scale=1):
 out=f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke-linecap="square" stroke-linejoin="miter" stroke-width="6.4">';pos=0
 for index,ch in enumerate('PRANJHI.EXE'):
  color=WHITE if index<7 else VIOLET
  if ch=='.':out+=f'<path d="M{pos} 61h1" stroke="{color}" stroke-width="7"/>';pos+=19
  else:out+=f'<path d="{GLYPHS[ch]}" transform="translate({pos} 0)" stroke="{color}"/>';pos+=39 if ch=='I' else 59
 return out+'</g>'
def terminal(x,y,w=300):
 b=f'<g transform="translate({x} {y})"><rect width="{w}" height="246" rx="12" fill="#11121c" stroke="#48415e"/><path d="M0 39H{w}" stroke="#393349"/>'
 for cx,fill in [(18,'#9583ba'),(32,'#6e6788'),(46,'#4b5065')]:b+=f'<circle cx="{cx}" cy="20" r="3" fill="{fill}"/>'
 b+=text(64,24,'engineering.workspace',11,MUTED,extra='class="mono"')
 for y1,line,fill in [(72,'const engineer = {',CYAN),(101,'  name: "Pranjhi",',MUTED),(130,'  stack: "MERN",',VIOLET),(159,'  craft: "AI-assisted"',MUTED),(188,'};',CYAN)]:b+=text(19,y1,line,13,fill,extra='class="mono"')
 b+='<path class="motion" d="M20 216H90L104 203H160L173 216H276" fill="none" stroke="#86e5e9" stroke-width="1.5" stroke-dasharray="90 260"/>'
 return b+'</g>'
def hero(mobile=False):
 if not mobile:
  b=wordmark(43,87,.90)
  b+=text(41,207,'Building Beyond Code',33,WHITE,'600')+text(41,248,'Turning complex problems into',20,MUTED)+text(41,277,'elegant digital experiences.',20,MUTED)
  b+='<path d="M42 313H590" stroke="#39354c"/>'+text(42,346,'3+ YEARS',15,CYAN,'700')+text(162,346,'SOFTWARE ENGINEERING',12,MUTED,extra='letter-spacing="1"')
  b+=terminal(639,64)
  b+=text(643,345,'INTERFACES',10,MUTED,extra='letter-spacing="1.6"')+text(764,345,'APIs',10,MUTED,extra='letter-spacing="1.6"')+text(831,345,'APPLIED AI',10,MUTED,extra='letter-spacing="1.6"')
  svg('hero.svg',980,386,'PRANJHI.EXE — Building Beyond Code. Pranjhi Singh, software engineer with 3+ years of experience.',b)
 else:
  b=wordmark(35,82,.88)
  b+=text(32,202,'Building Beyond Code',35,WHITE,'600')+text(33,248,'Turning complex problems into',23,MUTED)+text(33,280,'elegant digital experiences.',23,MUTED)
  b+='<path d="M34 309H566" stroke="#39354c"/>'+text(34,345,'3+ years',22,CYAN,'600')+text(170,345,'Software engineering',21,MUTED)
  b+=terminal(33,378,534)
  svg('hero-mobile.svg',600,650,'PRANJHI.EXE — Building Beyond Code. Pranjhi Singh, software engineer with 3+ years of experience.',b)
hero();hero(True)
# Native SVG typing cycle: readable first frame, static role when reduced motion is requested.
for mobile in [False,True]:
 w,h,size=(600,80,23) if mobile else (980,66,22)
 b=text(27,h/2+7,'>',size,CYAN,'700',extra='class="mono"')
 for i,label in enumerate(['MERN Stack Developer','Software Engineer','AI-Assisted Engineering']):
  b+=f'<g class="role role{i}">'+text(60,h/2+7,label,size,VIOLET,'500',extra='class="mono"')+'</g>'
 extra='''<style>.role{opacity:0}.role0{opacity:1;animation:r0 15s step-end infinite}.role1{animation:r1 15s step-end infinite}.role2{animation:r2 15s step-end infinite}@keyframes r0{0%,33.332%{opacity:1}33.333%,100%{opacity:0}}@keyframes r1{0%,33.332%{opacity:0}33.333%,66.665%{opacity:1}66.666%,100%{opacity:0}}@keyframes r2{0%,66.665%{opacity:0}66.666%,99.999%{opacity:1}100%{opacity:0}}.role text{clip-path:inset(0 0 0 0);animation:typing 5s steps(26,end) infinite}@keyframes typing{0%{clip-path:inset(0 100% 0 0)}40%,92%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 100% 0 0)}}@media(prefers-reduced-motion:reduce){.role,.role text{animation:none!important}.role0{opacity:1}.role1,.role2{opacity:0}}</style>'''
 svg('typing-mobile.svg' if mobile else 'typing.svg',w,h,'MERN Stack Developer · Software Engineer · AI-Assisted Engineering',b,extra)
# Category glyphs share one consistent authored stroke system.
ICONS=[ '<rect x="2" y="3" width="26" height="20" rx="3"/><path d="M2 9H28M10 15L7 18L10 21M20 15L23 18L20 21"/>', '<rect x="2" y="2" width="26" height="11" rx="3"/><rect x="2" y="18" width="26" height="11" rx="3"/><path d="M7 7H9M7 23H9"/>', '<ellipse cx="15" cy="6" rx="13" ry="4"/><path d="M2 6V24C2 30 28 30 28 24V6M2 15C2 21 28 21 28 15"/>', '<path d="M10 5L1 15L10 25M20 5L29 15L20 25M18 1L12 29"/>', '<path d="M19 3L13 9L21 17L27 11Q30 29 14 27L4 17Q1 1 19 3ZM11 21L2 30"/>', '<path d="M15 1L18 11L29 15L18 19L15 29L12 19L1 15L12 11Z"/>' ]
STACK=[('Frontend',['React.js · JavaScript · TypeScript','HTML5 · CSS3 · Ant Design']),('Backend',['Node.js · Express.js','GraphQL · REST APIs']),('Databases',['MongoDB · SQL']),('Languages',['JavaScript · Java · C++']),('Development tools',['Git · GitHub · Postman','SonarQube']),('AI engineering',['Claude · Claude Code','GitHub Copilot'])]
for mobile in [False,True]:
 w,h=(600,908) if mobile else (980,480);b=''
 for i,(title,lines) in enumerate(STACK):
  x,y=(26,18+i*146) if mobile else (25+(i%2)*480,18+(i//2)*150)
  bw=548 if mobile else 450
  b+=f'<g transform="translate({x} {y})"><rect width="{bw}" height="130" rx="12" fill="#171622" stroke="#343144"/><g transform="translate(19 23)" fill="none" stroke="{CYAN if i%2==0 else VIOLET}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round">{ICONS[i]}</g>'+text(65,42,title,24,WHITE,'600')
  for j,line in enumerate(lines):b+=text(20,82+j*27,line,21 if mobile else 18,MUTED)
  b+='</g>'
 svg('arsenal-mobile.svg' if mobile else 'arsenal.svg',w,h,'Technical arsenal: frontend, backend, databases, languages, development tools and AI engineering.',b)
CREDENTIALS=[
 ('architect','Claude Certified Architect',['Foundations'], 'Anthropic · Issued 15 Aug 2026 · Expires 15 Aug 2027','CREDLY VERIFIED',CYAN),
 ('claude-action','Claude Code in Action',[], 'Anthropic · Course completion · 2026','CONTINUOUS LEARNING',VIOLET),
 ('claude-101','Claude Code 101',[], 'Anthropic · Course completion · 2026','CONTINUOUS LEARNING',VIOLET),
 ('apollo','Graph Developer – Associate',[], 'Apollo GraphQL · Issued 14 Feb 2024 · No expiry','GRAPHQL CERTIFICATION',CYAN),
 ('star-performer','Star Performer Award',[], 'Successive Digital · March 2026','RECOGNITION',VIOLET),
 ('codekaze','CODEKAZE 2023',['Round 2 · All India Rank 4574'], 'Coding Ninjas · June 2023','COMPETITIVE PROGRAMMING',CYAN),
 ('problem-solving','350+ coding problems solved',[], 'Data structures · Algorithms · Consistent practice','PROBLEM SOLVING',VIOLET)]
for slug,title,lines,description,label,color in CREDENTIALS:
 h=225 if lines else 190
 b=f'<g transform="translate(36 40)" fill="none" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"><rect width="54" height="64" rx="9"/><path d="M15 20H39M15 30H34M15 40H28M35 49L41 55L52 43"/></g>'
 b+=text(119,96,title,36,WHITE,'600')
 for i,line in enumerate(lines):b+=text(119,134+i*34,line,30,VIOLET,'400')
 b+=text(119,h-39,description,19,MUTED)
 b+='<path d="M910 40L924 54L910 68M897 54H923" fill="none" stroke="#79718e" stroke-width="1.8"/>' if slug not in ['star-performer','problem-solving'] else ''
 svg(slug+'.svg',980,h,title+(' — '+', '.join(lines) if lines else '')+'. '+description+'. '+label,b)
# Mobile credential layouts keep the credential name readable in narrow README columns.
for slug,title,lines,description,label,color in CREDENTIALS:
 h=300 if lines else 270
 b=f'<g transform="translate(27 24) scale(.45)" fill="none" stroke="{color}" stroke-width="3"><rect width="54" height="64" rx="9"/><path d="M15 20H39M15 30H34M15 40H28M35 49L41 55L52 43"/></g>'
 b+=text(27,100,title,32,WHITE,'600')
 for line in lines:b+=text(27,156,line,28,VIOLET)
 parts=description.split(' · ')
 b+=text(27,h-76,parts[0],23,MUTED)+text(27,h-39,' · '.join(parts[1:]),21,MUTED)
 svg(slug+'-mobile.svg',600,h,title+'. '+description,b)
svg('footer.svg',980,155,'Building useful things. Learning what comes next. Pranjhi Singh.',text(38,65,'Building useful things.',34,WHITE,'500')+text(38,106,'Learning what comes next.',24,VIOLET)+text(793,108,'PRANJHI.EXE',14,MUTED,extra='class="mono"'))
print('Built',len(list(OUT.glob('*.svg'))),'brand SVGs')
