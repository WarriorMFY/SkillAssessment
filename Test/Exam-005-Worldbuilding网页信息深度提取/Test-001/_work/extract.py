# -*- coding: utf-8 -*-
"""Parse Atomic Rockets worldbuilding.php into structured data + markdown."""
import html
import json
import re
import sys
from html.parser import HTMLParser

RAW = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\raw\worldbuilding.html"
OUT_JSON = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\parsed.json"
OUT_MD = r"Test\Exam-005-Worldbuilding网页信息深度提取\Test-001\_work\body_extract.md"

VOID = {"br", "img", "hr", "meta", "link", "input", "area", "base", "col", "embed", "source", "track", "wbr"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = dict(attrs or {})
        self.children = []  # Node or str
        self.parent = parent


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag.lower(), attrs, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag.lower() not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        node = Node(tag.lower(), attrs, self.stack[-1])
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag):
        tag = tag.lower()
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)


def find(node, pred, out=None):
    if out is None:
        out = []
    for ch in node.children:
        if isinstance(ch, Node):
            if pred(ch):
                out.append(ch)
            find(ch, pred, out)
    return out


def find_one(node, pred):
    r = find(node, pred)
    return r[0] if r else None


def text_of(node, collapse=True):
    parts = []

    def walk(n):
        for ch in n.children:
            if isinstance(ch, str):
                parts.append(ch)
            elif ch.tag in ("script", "style"):
                continue
            elif ch.tag == "br":
                parts.append("\n")
            else:
                walk(ch)

    walk(node)
    t = "".join(parts)
    t = t.replace("\xa0", " ")
    if collapse:
        t = re.sub(r"[ \t\r\f\v]+", " ", t)
        t = re.sub(r" *\n *", "\n", t)
        t = re.sub(r"\n{3,}", "\n\n", t)
        t = t.strip()
    return t


def inline_md(node):
    """Render inline markdown keeping links/strong/em, dropping images."""
    out = []

    def walk(n):
        for ch in n.children:
            if isinstance(ch, str):
                out.append(ch)
            elif ch.tag == "a":
                label = text_of(ch).replace("[", "\\[").replace("]", "\\]")
                href = (ch.attrs.get("href") or "").strip()
                if label:
                    out.append("[%s](%s)" % (label, href))
                elif href:
                    out.append("<%s>" % href)
            elif ch.tag in ("strong", "b"):
                out.append("**%s**" % inline_md(ch))
            elif ch.tag in ("em", "i"):
                out.append("*%s*" % inline_md(ch))
            elif ch.tag == "sub":
                out.append("_%s" % inline_md(ch))
            elif ch.tag == "sup":
                out.append("^%s" % inline_md(ch))
            elif ch.tag == "br":
                out.append("\n")
            elif ch.tag in ("script", "style", "img", "label", "input", "button"):
                continue
            elif ch.tag == "figure":
                continue
            else:
                walk(ch)

    walk(node)
    t = "".join(out).replace("\xa0", " ")
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    t = re.sub(r" *\n *", "\n", t).strip()
    return t


def walk_content(section_node, depth=0):
    """Yield markdown blocks from a section's body, preserving document order."""
    blocks = []

    def emit(text):
        if text:
            blocks.append(text)

    def visit_node(ch, level):
        tag = ch.tag
        if tag in ("label", "script", "style", "nav"):
            return
        if tag == "header":
            # keep sub-headings (h3-h6) that live inside header wrappers; h2 is the section title itself
            for h in find(ch, lambda x: x.tag in ("h3", "h4", "h5", "h6")):
                t = text_of(h)
                if t:
                    emit("#" * min(int(h.tag[1]) + 1, 6) + " " + t)
            return
        if tag == "section":
            visit(ch, level + 1)
            return
        if tag == "dl":
            cur = []
            for cell in ch.children:
                if not isinstance(cell, Node):
                    continue
                if cell.tag == "dt":
                    t = inline_md(cell)
                    if t:
                        cur = [t, ""]
                elif cell.tag == "dd":
                    t = inline_md(cell)
                    if cur:
                        cur[1] = t
                        emit("- **%s** — %s" % (cur[0], t) if t else "- **%s**" % cur[0])
                        cur = []
                    elif t:
                        emit(t)
            return
        if tag in ("h2", "h3", "h4", "h5", "h6"):
            t = text_of(ch)
            if t:
                lv = min(int(tag[1]) + 1, 6)
                emit("#" * lv + " " + t)
        elif tag == "p":
            if find(ch, lambda n: n.tag in ("table", "figure", "ul", "ol", "blockquote")):
                visit_mixed(ch, level)
            else:
                t = inline_md(ch)
                if t:
                    emit(t)
        elif tag == "blockquote":
            if find(ch, lambda n: n.tag == "table"):
                # keep tabular structure inside quotes
                visit(ch, level)
            else:
                t = inline_md(ch)
                if t:
                    emit("> " + t.replace("\n", "\n> "))
        elif tag == "figure":
            # quote boxes (figure.textbox) hold real article content inside blockquote
            for bq in find(ch, lambda x: x.tag == "blockquote"):
                p = bq.parent
                nested = False
                while p is not None and p is not ch:
                    if p.tag == "blockquote":
                        nested = True
                        break
                    p = p.parent
                if not nested:
                    visit(bq, level)
            cap = None
            for fc in find(ch, lambda x: x.tag == "figcaption"):
                # skip captions that belong to nested figures (already emitted when visiting them)
                p = fc.parent
                nested_fig = False
                while p is not None and p is not ch:
                    if p.tag == "figure":
                        nested_fig = True
                        break
                    p = p.parent
                if nested_fig:
                    continue
                cls = fc.attrs.get("class") or ""
                if "textboxbottomsrc" in cls:
                    t = inline_md(fc)
                    if t:
                        emit("*[出处]* " + t)
                elif cap is None:
                    cap = fc
            if cap is not None:
                t = inline_md(cap)
                if t:
                    emit("*[图注]* " + t)
        elif tag == "ul":
            lines = []
            for li in [c for c in ch.children if isinstance(c, Node) and c.tag == "li"]:
                if find(li, lambda n: n.tag in ("table", "figure")):
                    if lines:
                        emit("\n".join(lines))
                        lines = []
                    visit_mixed(li, level)
                else:
                    t = inline_md(li)
                    if t:
                        lines.append("- " + t.replace("\n", " "))
            if lines:
                emit("\n".join(lines))
        elif tag == "ol":
            lines = []
            i = 1
            for li in [c for c in ch.children if isinstance(c, Node) and c.tag == "li"]:
                if find(li, lambda n: n.tag in ("table", "figure")):
                    if lines:
                        emit("\n".join(lines))
                        lines = []
                    visit_mixed(li, level)
                    continue
                t = inline_md(li)
                if t:
                    lines.append("%d. %s" % (i, t.replace("\n", " ")))
                    i += 1
            if lines:
                emit("\n".join(lines))
        elif tag == "table":
            rows = []
            for tr in find(ch, lambda x: x.tag == "tr"):
                cells = [inline_md(c).replace("\n", " ") for c in tr.children
                         if isinstance(c, Node) and c.tag in ("td", "th")]
                if cells and any(cells):
                    rows.append(cells)
            if rows:
                width = max(len(r) for r in rows)
                lines = []
                for ri, r in enumerate(rows):
                    r = r + [""] * (width - len(r))
                    lines.append("| " + " | ".join(r) + " |")
                    if ri == 0:
                        lines.append("|" + "---|" * width)
                emit("\n".join(lines))
        elif tag == "div":
            visit(ch, level)
        elif tag in ("span", "center", "font", "em", "strong", "b", "i", "a", "sub", "sup"):
            # standalone inline blocks inside div wrappers
            t = inline_md(ch)
            if t and len(t) > 1:
                emit(t)
        else:
            # unknown/blockquoted wrappers (e.g. malformed tags): keep their text
            t = inline_md(ch)
            if t and len(t) > 1:
                emit(t)

    def visit_mixed(ch, level):
        """Render inline text and block children (tables/figures/lists) of a container in order."""
        def is_block(c):
            if not isinstance(c, Node):
                return False
            if c.tag in ("table", "figure", "ul", "ol", "blockquote", "h1", "h2", "h3", "h4", "h5", "h6", "hr", "p"):
                return True
            if c.tag == "div" and find(c, lambda n: n.tag in ("table", "figure", "ul", "ol")):
                return True
            return False

        seg = Node("seg")
        for c in ch.children:
            if is_block(c):
                if seg.children:
                    t = inline_md(seg)
                    if t:
                        emit(t)
                    seg = Node("seg")
                visit_node(c, level)
            else:
                seg.children.append(c)
        if seg.children:
            t = inline_md(seg)
            if t:
                emit(t)

    def visit(n, level):
        for ch in n.children:
            if isinstance(ch, Node):
                visit_node(ch, level)

    visit(section_node, depth)
    return "\n\n".join(blocks)


def main():
    raw = open(RAW, "rb").read().decode("utf-8", errors="replace")
    tb = TreeBuilder()
    tb.feed(raw)
    root = tb.root

    title_node = find_one(root, lambda n: n.tag == "title")
    page_title = text_of(title_node) if title_node else ""

    metas = []
    for m in find(root, lambda n: n.tag == "meta"):
        name = m.attrs.get("name") or m.attrs.get("property")
        if name and m.attrs.get("content"):
            metas.append({"name": name, "content": m.attrs["content"]})

    article = find_one(root, lambda n: n.tag == "article")
    content = find_one(article, lambda n: n.tag == "div" and n.attrs.get("id") == "content")

    banner = find_one(article, lambda n: n.tag == "header" and n.attrs.get("id") == "banner")
    banner_info = {"h1": None, "gallery": []}
    if banner:
        h1 = find_one(banner, lambda n: n.tag == "h1")
        if h1:
            banner_info["h1"] = text_of(h1)
        for fig in find(banner, lambda n: n.tag == "figure"):
            img = find_one(fig, lambda n: n.tag == "img")
            cap = find_one(fig, lambda n: n.tag == "figcaption")
            banner_info["gallery"].append({
                "img": img.attrs.get("src") if img else None,
                "caption": text_of(cap) if cap else "",
            })

    sections = []
    for sec in [c for c in content.children if isinstance(c, Node) and c.tag == "section"]:
        h2 = find_one(sec, lambda n: n.tag == "h2")
        sec_title = text_of(h2) if h2 else sec.attrs.get("id", "")
        sec_id = sec.attrs.get("id", "")
        md = walk_content(sec)
        plain = re.sub(r"\]\([^)]*\)", "", md)
        plain = re.sub(r"^#+ |\*\*|\[|\]", "", plain, flags=re.M)
        words = len(re.findall(r"[A-Za-z0-9']+", plain))
        sections.append({
            "id": sec_id,
            "title": sec_title,
            "markdown": md,
            "plain": plain,
            "word_count": words,
        })

    # links & images across the whole article
    links = []
    for a in find(article, lambda n: n.tag == "a"):
        href = (a.attrs.get("href") or "").strip()
        if not href or href.startswith("#"):
            continue
        links.append({"href": href, "text": text_of(a)[:120]})

    images = []
    for img in find(article, lambda n: n.tag == "img"):
        src = (img.attrs.get("src") or "").strip()
        if src:
            images.append({"src": src, "alt": img.attrs.get("alt", ""),
                           "title": img.attrs.get("title", "")})

    data = {
        "page_title": page_title,
        "metas": metas,
        "banner": banner_info,
        "sections": sections,
        "links": links,
        "images": images,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    # full markdown body
    with open(OUT_MD, "w", encoding="utf-8") as f:
        for s in sections:
            f.write("\n\n".join(s["markdown"]))
            f.write("\n\n---\n\n")

    print("sections:", len(sections))
    for s in sections:
        print(f"  [{s['word_count']:>5} words] {s['title'][:70]}")
    print("links:", len(links), "images:", len(images))
    print("body md chars:", sum(len(s["markdown"]) for s in sections))


if __name__ == "__main__":
    main()
