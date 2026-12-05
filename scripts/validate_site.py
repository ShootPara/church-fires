"""Check the offline release using only the Python standard library."""
import argparse
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = set()
        self.images = {}
        self.references = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        for key in ("href", "src", "poster"):
            if not values.get(key):
                continue
            url = urlsplit(values[key])
            if url.netloc or url.scheme:
                continue
            target = (self.path.parent / unquote(url.path)).resolve() if url.path else self.path
            self.references.append((target, unquote(url.fragment)))
            if tag == "a" and key == "href":
                self.links.add(target)
            if tag == "img" and key == "src":
                self.images[target] = values.get("alt", "")


parser = argparse.ArgumentParser()
parser.add_argument("directory", nargs="?", default="dist")
root = Path(parser.parse_args().directory).resolve()
front = root / "index.html"
html = front.read_text(encoding="utf-8")
assert '<meta charset="utf-8">' in html
assert len(re.findall(r'<article id="slide-\d+"', html)) == 101
assert "006 &#183; Investigating the causes" in html
assert "Narration pending" not in html
assert "https://github.com/ShootPara/church-fires" in html
assert "start=1093" in html and "start=110" in html

manifest = json.loads((root / "asset-manifest.json").read_text(encoding="utf-8"))
for item in manifest:
    assert hashlib.sha256((root / item["output"]).read_bytes()).hexdigest() == item["sha256"], item["output"]
assert not list(root.rglob("dev.vars"))

children = root / "children"
content = Path(__file__).resolve().parents[1] / "sources" / "children.json"
story = json.loads(content.read_text(encoding="utf-8"))
stops = [children / "index.html", *(children / f"page-{n}.html" for n in range(2, len(story) + 1))]
materials = [children / filename for filename in ("teacher-script.html", "kids-handout.html")]
cover = html.split('<article id="slide-2"', 1)[0]
assert 'href="children/index.html"' in cover, "Children’s link missing from the opening slide"

assert 'class="cover-share" href="https://churchfires.slopcopy.com/"' in cover, "Missing cover share link"
assert 'src="church-fires-qr.png"' in cover, "Missing cover QR code"

pages = {path: Page(path) for path in [front, *stops, *materials]}
for path, page in pages.items():
    for target, fragment in page.references:
        assert target.is_relative_to(root) and target.is_file(), f"{path.name} links to missing {target}"
        if fragment and target in pages:
            assert fragment in pages[target].ids, f"{path.name} links to missing {target.name}#{fragment}"

assets = {item["source"]: root / item["output"] for item in manifest}
for index, (stop, entry) in enumerate(zip(stops, story)):
    page = pages[stop]
    for picture in entry["pictures"]:
        image = assets[picture["file"]]
        assert page.images.get(image), f"{stop.name} needs the named picture and its description: {image.name}"
    if index:
        assert stops[index - 1] in page.links, f"Missing previous page on {stop.name}"
    if index + 1 < len(stops):
        assert stops[index + 1] in page.links, f"Missing next page on {stop.name}"
assert front in pages[stops[0]].links, "Missing return link from children’s edition"

# A teacher starting at the cover must be able to reach both readable and printable materials.
reachable = {stops[0]}
pending = [stops[0]]
while pending:
    new_links = pages[pending.pop()].links - reachable
    reachable.update(new_links)
    pending.extend(path for path in new_links if path in pages and path.parent == children)
for material in materials:
    pdf = material.with_suffix(".pdf")
    assert {material, pdf} <= reachable, f"Missing classroom link for {material.stem}"
    with pdf.open("rb") as resource:
        assert resource.read(5) == b"%PDF-", f"Invalid PDF: {pdf.name}"

print(f"PASS: 101 original slides, {len(stops)} story pages, classroom materials, local links, "
      "image descriptions, asset hashes, video starts and repository link")
