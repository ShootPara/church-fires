"""Render the children's photo album using the main presentation's named assets."""
import json
import re
from html import escape, unescape
from pathlib import Path
from shutil import copyfile
from string import Template


def page_file(number):
    return "index.html" if number == 1 else f"page-{number}.html"


def render_picture(picture, urls):
    url = "../" + urls[picture["file"]]
    width, height = picture["width"], picture["height"]
    full_size_label = escape("Open full-size picture. " + picture["alt"])
    return (
        f'<figure style="--aspect: {width / height:.6f}"><div class="mount">'
        f'<a href="{escape(url)}" aria-label="{full_size_label}">'
        f'<img src="{escape(url)}" width="{width}" height="{height}" alt="{escape(picture["alt"])}"></a></div>'
        f'<figcaption>{escape(picture["caption"])}</figcaption></figure>'
    )


def build_children(root: Path, out: Path, urls, slide_titles):
    pages = json.loads((root / "sources/children.json").read_text(encoding="utf-8"))
    site = root / "site"
    template = Template((site / "children.html").read_text(encoding="utf-8"))
    dest = out / "children"
    dest.mkdir(exist_ok=True)
    for filename in ("children.css", "children.js"):
        copyfile(site / filename, dest / filename)
    classroom = root / "sources/classroom"
    for filename in ("teacher-script.pdf", "kids-handout.pdf", "classroom.css"):
        copyfile(classroom / filename, dest / filename)
    for filename in ("teacher-script.html", "kids-handout.html"):
        source = (classroom / filename).read_text(encoding="utf-8")
        rendered = re.sub(r'src="\.\./media/([^"]+)"',
                          lambda m: f'src="../{escape(urls[unescape(m[1])])}"', source)
        (dest / filename).write_text(rendered, encoding="utf-8")

    for number, page in enumerate(pages, start=1):
        previous = (f'<a class="back" rel="prev" href="{page_file(number - 1)}">'
                    '<span aria-hidden="true">←</span> Back</a>') if number > 1 else ""
        if number == len(pages):
            forward = '<a class="forward" href="index.html">Read again <span aria-hidden="true">↺</span></a>'
        else:
            label = "Open the album" if number == 1 else "Next"
            forward = (f'<a class="forward" rel="next" href="{page_file(number + 1)}">'
                       f'{label} <span aria-hidden="true">→</span></a>')
        contents = []
        for i, entry in enumerate(pages, start=1):
            current = ' aria-current="page"' if i == number else ""
            contents.append(f'<li><a href="{page_file(i)}"{current}>{escape(entry["title"])}</a></li>')
        prompt = ""
        if "prompt" in page:
            prompt = f'<aside class="prompt"><h2>Your turn</h2><p>{escape(page["prompt"])}</p></aside>'
        sources = "".join(
            f'<li><a href="../index.html#slide-{i}">Slide {i} · {escape(slide_titles[str(i)])}</a></li>'
            for i in page["slides"]
        )
        html = template.substitute(
            number=number, total=len(pages), title=escape(page["title"]),
            setting=escape(page["setting"]), cover=" cover" if number == 1 else "",
            text="".join(f"<p>{escape(p)}</p>" for p in page["text"]), prompt=prompt,
            picture_count=len(page["pictures"]), pair=escape(page.get("pair", "")),
            pictures="".join(render_picture(pic, urls) for pic in page["pictures"]),
            previous=previous, forward=forward, sources=sources, contents="".join(contents),
        )
        (dest / page_file(number)).write_text(html, encoding="utf-8")
