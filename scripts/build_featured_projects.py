"""Synchronize two curated project cards without changing other README sections."""
import argparse
import html
import json
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- featured-projects:start -->'
END = '<!-- featured-projects:end -->'


def cards(projects, root=ROOT):
    if not isinstance(projects, list) or len(projects) != 2:
        raise ValueError('Exactly two featured projects are required')
    output = ['<table>\n<tr>']
    names = set()
    for project in projects:
        fields = ('name', 'category', 'image', 'description', 'stack', 'demo', 'source')
        if not isinstance(project, dict) or any(not isinstance(project.get(k), str) or not project[k].strip() for k in fields):
            raise ValueError('Every project field must be a nonempty string')
        if project['name'] in names:
            raise ValueError('Featured project names must be unique')
        names.add(project['name'])
        image = (root / project['image']).resolve()
        if not image.is_relative_to(root.resolve()) or not image.is_file() or image.suffix.lower() not in {'.jpg', '.jpeg', '.png', '.webp', '.svg'}:
            raise ValueError('Project screenshot must exist inside the repository')
        for key in ('demo', 'source'):
            url = urlsplit(project[key])
            if url.scheme != 'https' or not url.hostname or url.username or url.password:
                raise ValueError('Project links must be public HTTPS URLs without credentials')
        source = urlsplit(project['source'])
        if source.hostname != 'github.com' or not re.fullmatch(r'/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/?', source.path) or source.query or source.fragment:
            raise ValueError('Source must link to a GitHub repository')
        details_link = ''
        if 'details' in project:
            details = project['details']
            if not isinstance(details, str) or not details.strip():
                raise ValueError('Project details must name a local Markdown document')
            document = (root / details).resolve()
            if not document.is_relative_to(root.resolve()) or document.suffix != '.md' or not document.is_file():
                raise ValueError('Project details must exist inside the repository')
            details_link = f'<p><a href="{html.escape(details, quote=True)}">Architecture &amp; implementation</a></p>\n'
        p = {k: html.escape(project[k], quote=True) for k in fields}
        output.append(f'''<td width="50%" valign="top">
<h3>{p['name']}</h3>
<p><sub>{p['category']}</sub></p>
<a href="{p['demo']}"><img src="{p['image']}" width="390" alt="{p['name']} — actual application screenshot" /></a>
<p>{p['description']}</p>
<p><sub>{p['stack']}</sub></p>
<p><a href="{p['demo']}"><img src="assets/profile/action-live-demo.svg" alt="{p['name']} — Live Demo" height="44" /></a> <a href="{p['source']}"><img src="assets/profile/action-github.svg" alt="{p['name']} — GitHub source" height="44" /></a></p>
{details_link}</td>''')
    return '\n'.join(output + ['</tr>\n</table>'])


def synchronize(root=ROOT, check=False):
    path = root / 'README.md'
    original = path.read_text(encoding='utf-8')
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError('README must contain one featured-project marker pair')
    before, rest = original.split(START)
    inside, after = rest.split(END)
    projects = json.loads((root / 'projects/featured.json').read_text(encoding='utf-8'))
    replacement = '\n' + cards(projects, root) + '\n'
    if check and inside != replacement:
        raise ValueError('Featured cards are stale: run python3 scripts/build_featured_projects.py')
    updated = before + START + replacement + END + after
    if not check and updated != original:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=root, delete=False) as staged:
            staged.write(updated)
            stage = Path(staged.name)
        try:
            stage.replace(path)
        finally:
            stage.unlink(missing_ok=True)
    return updated != original


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed = synchronize(check=args.check)
    print('Featured project cards synchronized.' if changed else 'Featured project cards are current.')
