"""Validate repository-local Markdown links and SVG files without network access."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class ImageSources(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("img", "source"):
            if attrs.get("src"):
                self.links.append(attrs["src"])
            if attrs.get("srcset"):
                self.links.extend(part.strip().split()[0] for part in attrs["srcset"].split(",") if part.strip())
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])


def validate(root=ROOT):
    root = root.resolve()
    errors = []
    documents = [root / "README.md", *sorted((root / "projects").glob("*.md"))]
    for document in documents:
        if not document.is_file():
            errors.append(f"Missing document: {document.relative_to(root)}")
            continue
        content = document.read_text(encoding="utf-8")
        parser = ImageSources()
        parser.feed(content)
        links = parser.links + re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', content)
        for link in sorted(set(links)):
            # This profile uses inline Markdown links; remote resources are checked separately.
            url = urlsplit(link.strip().strip("<>"))
            if url.scheme or url.netloc or not url.path:
                continue
            target = (document.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(root):
                errors.append(f"{document.relative_to(root)}: link escapes repository: {link}")
            elif not target.exists():
                errors.append(f"{document.relative_to(root)}: missing link target: {link}")
    for asset in sorted((root / "assets").rglob("*.svg")):
        try:
            element = ET.parse(asset).getroot()
            if element.tag != "{http://www.w3.org/2000/svg}svg":
                errors.append(f"{asset.relative_to(root)}: root is not an SVG element")
        except ET.ParseError as error:
            errors.append(f"{asset.relative_to(root)}: invalid SVG XML: {error}")
    return errors


if __name__ == "__main__":
    failures = validate()
    if failures:
        raise SystemExit("\n".join(failures))
    print("Profile documents, local links, and SVG files are valid.")
