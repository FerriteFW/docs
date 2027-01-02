#!/usr/bin/env python3
"""Build reflowable EPUBs of the Ferrite manual and website user guide.

    python3 docs/tools/mkmanual.py  # refresh the generated appendices (H, I) first
    python3 docs/tools/mkepub.py    # write docs/manual.epub

needs: pip install markdown
The Markdown files are the source; never edit the EPUB. One XHTML file per chapter, images as
files (not base64), EPUB 3 navigation. For e-readers (Kindle via Send to Kindle, Kobo, PocketBook):
reflowable text instead of the PDF's fixed pages.

    python3 docs/tools/mkepub.py --src ferrite-website/src/manual/guide.md \
        --out docs/user-guide.epub

The website guide is split at its ## headings. --src requires an explicit output path.
"""
import argparse, datetime, html, mimetypes, pathlib, re, uuid, zipfile
import markdown

DOCS = pathlib.Path(__file__).resolve().parent.parent
CHAPTERS = DOCS / "manual"
CHAPTER_FILE = re.compile(r"^(?:\d\d[a-z]?|[A-Z])-.*\.md$")
OUT = DOCS / "manual.epub"

MANUAL_URL = "https://github.com/FerriteFW/docs/blob/main/manual.md"
GUIDE_URL = "https://ferritefw.dev/manual/"
AUTHOR = "Alex Harvey"

CSS = """
body{font-family:serif;line-height:1.5;margin:0 4%}
h1{font-size:1.6em} h2{font-size:1.3em;border-top:1px solid #999;padding-top:.6em}
h3{font-size:1.1em;color:#c2410c}
code{font-family:monospace;font-size:.9em}
table{border-collapse:collapse;margin:1em 0;font-size:.9em}
th,td{border:1px solid #999;padding:4px 8px;text-align:left;vertical-align:top;overflow-wrap:anywhere}
code{overflow-wrap:anywhere}
img{max-width:100%;height:auto}
blockquote{margin:1em 0;padding:.5em 1em;border-left:4px solid #999}
blockquote.spec{border-left-color:#3b6fd6}
.rule{font-weight:700;color:#3b6fd6}
a{color:#3b6fd6;text-decoration:none}
"""


def chapter_files():
    """The chapter files in book order, as mkmanual.py sees them."""
    return sorted(f for f in CHAPTERS.iterdir() if CHAPTER_FILE.match(f.name))


def make_md():
    return markdown.Markdown(extensions=["tables", "sane_lists", "attr_list"], output_format="xhtml")


def slug(title):  # as mkmanual.py's slug(), so appendix links land on the same ids
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


# Tags python-markdown may pass through from the source text (it treats <LF> or <menu number> as inline
# HTML). Browsers shrug; XHTML parsers fail (epubcheck RSC-016). Everything not made by the renderer is text.
KNOWN = {"p", "a", "strong", "em", "code", "pre", "ul", "ol", "li", "table", "thead", "tbody", "tr", "th",
         "td", "img", "blockquote", "span", "h1", "h2", "h3", "h4", "h5", "h6", "hr", "br", "div", "sup", "sub",
         "dl", "dt", "dd", "figure", "figcaption", "del", "kbd", "section", "header", "footer", "nav",
         "main", "article", "aside"}


def escape_stray_tags(html_text):
    def sub(m):
        if m.group(2).lower() in KNOWN:
            return m.group(0)
        return f'&lt;{m.group(1)}{m.group(2)}{m.group(3) or ""}{m.group(4) or ""}&gt;'
    return re.sub(r"<(/?)([A-Za-z][A-Za-z0-9]*)(\s[^<>]*?)?(/?)>", sub, html_text)


def post(html_text, images, base, seen_ids, slug_map, self_file):
    """The same spec boxes and rule ids as the HTML build, image srcs pointed at the epub's files."""
    html_text = re.sub(r"<blockquote>\s*<p><strong>Spec", '<blockquote class="spec">\n<p><strong>Spec', html_text)

    def rule(m):
        rid = m.group(1)
        if rid in seen_ids:  # a rule id repeated in prose keeps the text, not a duplicate anchor (RSC-005)
            return f'<span class="rule">{rid}</span>'
        seen_ids.add(rid)
        return f'<span class="rule" id="{rid}">{rid}</span>'
    html_text = re.sub(r"<strong>([A-Z]{2,8}-\d{1,3}(?:\.\d{1,2})?)</strong>", rule, html_text)

    def frag(m):  # single-page links (#chapter-slug) -> the chapter's file in the epub (RSC-012)
        f = m.group(1)
        target = slug_map.get(f)
        frag_id = f
        if not target:  # a link the HTML build also misses (00-front's #appendix-g-link-protocol-v1): land on the chapter
            longer = [s for s in slug_map if f.startswith(s)]
            if longer:
                best = max(longer, key=len)
                target, frag_id = slug_map[best], best
        if target and target != self_file:
            return f'href="{target}#{frag_id}"'
        return m.group(0)
    html_text = re.sub(r'href="#([^"]+)"', frag, html_text)

    def img(m):
        src = m.group(2)
        p = (base / src).resolve()  # image srcs are relative to the source's directory (docs/ for the manual)
        if src.startswith(("http:", "https:", "data:")) or not p.exists():
            return m.group(0)
        name = f"img{len(images)}{p.suffix.lower()}"
        images.append((name, p))
        return f'{m.group(1)}images/{name}"'

    return re.sub(r'(<img[^>]*?src=")([^"]+)"', img, html_text)


def xhtml(title, body):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
<head><meta charset="utf-8"/><title>{html_escape(title)}</title>
<link rel="stylesheet" type="text/css" href="style.css"/></head>
<body>{body}</body></html>
"""


def html_escape(t):
    return html.escape(t, quote=True)


def build(*, out, src=None, title=None, author=AUTHOR):
    if src is not None:
        book_title = title or "Ferrite user guide"
        publication_url = GUIDE_URL
        base = src.parent
        parts = re.split(r"(?m)^(## .*)$", src.read_text())
        head, pairs = parts[0], zip(parts[1::2], parts[2::2])
        sections = [head] if head.strip() else []
        sections += [h + b for h, b in pairs]
        texts = [(f"ch{i:02d}", t) for i, t in enumerate(sections)]
    else:
        book_title = title or "The Ferrite Manual"
        publication_url = MANUAL_URL
        base = DOCS
        texts = [(f.stem, f.read_text()) for f in chapter_files()]

    chapters, images, seen_ids = [], [], set()
    # chapter title slug -> file, for the appendices' [chapter](#slug) links (made for the one-page HTML)
    slug_map = {}
    for stem, text in texts:
        m = re.search(r"^## (.*)$", text, re.M)
        if m:
            slug_map[slug(m.group(1))] = stem + ".xhtml"
    for stem, text in texts:
        # cross-chapter links (NN-x.md#anchor) -> (NN-x.xhtml#anchor); rule anchors stay in-chapter
        text = re.sub(r"\]\(((?:\d\d[a-z]?|[A-Z])-[^)]*?)\.md(#[^)]*)?\)",
                      lambda m: "](" + m.group(1) + ".xhtml" + (m.group(2) or "") + ")", text)
        md = make_md()
        body = md.convert(text)

        def h2id(m):  # the epub's cross-file links (#chapter-slug) need the id the one-page HTML got from toc
            t = re.sub(r"<[^>]+>", "", m.group(1))
            return f'<h2 id="{slug(t)}">{m.group(1)}</h2>'
        body = re.sub(r"<h2>(.*?)</h2>", h2id, body)
        body = post(body, images, base, seen_ids, slug_map, stem + ".xhtml")
        body = escape_stray_tags(body)
        heading = re.search(r"<h2[^>]*>(.*?)</h2>", body) or re.search(r"<h1[^>]*>(.*?)</h1>", body)
        chapter_title = html.unescape(re.sub(r"<[^>]+>", "", heading.group(1))) if heading else stem
        chapters.append((stem + ".xhtml", chapter_title, body))

    book_id = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, publication_url)}"
    modified = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    manifest, spine, nav_items = [], [], []
    for i, (name, chapter_title, _) in enumerate(chapters):
        manifest.append(f'<item id="c{i}" href="{name}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="c{i}"/>')
        nav_items.append(f'<li><a href="{name}">{html_escape(chapter_title)}</a></li>')
    seen = {}
    for name, p in images:
        base = name
        if base in seen:
            stem, dot, ext = base.partition(".")
            base = f"{stem}-{seen[base]}{dot}{ext}"
            seen[name] += 1
        else:
            seen[base] = 1
        mime = mimetypes.guess_type(p.name)[0] or "image/png"
        manifest.append(f'<item id="{base.rsplit(".", 1)[0]}" href="images/{base}" media-type="{mime}"/>')
    # rename images in chapter bodies to their deduplicated names
    names = list(seen)
    chapters = [(n, t, re.sub(r"images/img(\d+)(\.\w+)", lambda m: "images/" + names[int(m.group(1))], b)) for n, t, b in chapters]

    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{book_id}</dc:identifier>
<dc:title>{html_escape(book_title)}</dc:title>
<dc:creator>{html_escape(author)}</dc:creator>
<dc:language>en</dc:language>
<dc:rights>CC BY-NC-SA 4.0</dc:rights>
<meta property="dcterms:modified">{modified}</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="css" href="style.css" media-type="text/css"/>
{''.join(manifest)}
</manifest>
<spine>{''.join(spine)}</spine>
</package>
"""
    nav = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
<head><meta charset="utf-8"/><title>Contents</title></head>
<body><nav epub:type="toc"><h1>Contents</h1><ol>{''.join(nav_items)}</ol></nav></body></html>
"""
    container = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
"""
    with zipfile.ZipFile(out, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/style.css", CSS, compress_type=zipfile.ZIP_DEFLATED)
        for name, chapter_title, body in chapters:
            z.writestr(f"OEBPS/{name}", xhtml(chapter_title, body), compress_type=zipfile.ZIP_DEFLATED)
        for (orig, p), base in zip(images, names):
            z.write(p, f"OEBPS/images/{base}", compress_type=zipfile.ZIP_DEFLATED)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB, {len(chapters)} chapters, {len(images)} images)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build an EPUB of the Ferrite manual or website user guide.")
    parser.add_argument("--src", type=pathlib.Path, help="path to the website's guide.md; omit for the full manual")
    parser.add_argument("--out", type=pathlib.Path, help=f"output EPUB (required with --src; otherwise defaults to {OUT.name})")
    parser.add_argument("--title", help="override the book title")
    parser.add_argument("--author", default=AUTHOR, help="override the book author")
    args = parser.parse_args()
    if args.src is not None and args.out is None:
        parser.error("--out is required with --src")
    build(src=args.src, out=args.out or OUT, title=args.title, author=args.author)
