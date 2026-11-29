"""Markdown parser used by build_site.py. Placeholders ([[...]] and [...]) are highlighted so a page can be refused while any is left."""
import html
import re
import shutil
from pathlib import Path



SLUG_RE = re.compile(r"[^a-z0-9]+")


def slug(text: str) -> str:
    plain = re.sub(r"<[^>]+>", "", text).lower()
    return SLUG_RE.sub("-", plain).strip("-") or "section"


def make_href_fixer(mode: str):
    mapping = {"/privacy": "privacy", "/terms": "terms", "/beta-terms": "beta-terms"}

    def fix(url: str) -> str:
        if url in mapping:
            return f"{mapping[url]}.html" if mode == "preview" else f"/{mapping[url]}/"
        return url
    return fix


def inline(s: str, fix) -> str:
    s = s.replace("&nbsp;", "\u00a0")
    s = html.escape(s, quote=False)
    codes = []

    def keep_code(m):
        codes.append(m.group(1))
        return f"\x00C{len(codes) - 1}\x00"

    s = re.sub(r"`([^`]+)`", keep_code, s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{fix(m.group(2))}">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[\[(.+?)\]\]", lambda m: f'<mark class="ph">[[{m.group(1)}]]</mark>', s)
    s = re.sub(r"(?<!\[)\[([^\[\]]+)\](?!\()", lambda m: f'<mark class="ph">[{m.group(1)}]</mark>', s)
    s = re.sub(r"\x00C(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", s)
    return s


def clean_source(text: str) -> str:
    lines = text.splitlines()
    out = []
    skip_quote = False
    for ln in lines:
        if ln.startswith("> **DRAFT for publishing"):
            skip_quote = True
        if skip_quote:
            if ln.startswith(">"):
                continue
            skip_quote = False
        if ln.startswith(("**Status:**", "**Prepared:**", "**How to use this file:**")):
            continue
        if ln.startswith("*What we collect, why"):
            continue
        out.append(re.sub(r"&nbsp;\s*\*\*ADD\*\*", "", ln))
    text = "\n".join(out)
    text = text.split("# BEFORE PUBLISHING")[0].rstrip()
    text = re.sub(r"\n---\s*$", "", text)
    return text


def parse(text: str, fix):
    lines = text.splitlines()
    html_out = []
    toc = []
    first_h1 = True
    title = ""
    i = 0
    para = []

    def flush_para():
        if para:
            html_out.append("<p>" + "<br>\n".join(inline(p, fix) for p in para) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            flush_para()
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            flush_para()
            level, txt = len(m.group(1)), m.group(2).strip()
            custom = re.search(r"\s*\{#([A-Za-z0-9_-]+)\}\s*$", txt)   # "## Connect {#connect}" sets the anchor id
            if custom:
                txt = txt[:custom.start()].rstrip()
            rendered = inline(txt, fix)
            hid = custom.group(1) if custom else slug(rendered)
            if level == 1 and first_h1:
                title = re.sub(r"<[^>]+>", "", rendered)
                html_out.append(f"<h1>{rendered}</h1>")
                first_h1 = False
            else:
                tag = "h2" if level <= 2 else "h3"
                html_out.append(f'<{tag} id="{hid}">{rendered}</{tag}>')
                if level <= 2:
                    toc.append((hid, re.sub(r"<[^>]+>", "", rendered)))
            i += 1
            continue
        if re.match(r"^---+\s*$", ln):
            flush_para()
            html_out.append("<hr>")
            i += 1
            continue
        if ln.startswith(">"):
            flush_para()
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].strip())
                i += 1
            html_out.append("<blockquote>" + "<br>".join(inline(b, fix) for b in block if b) + "</blockquote>")
            continue
        if ln.lstrip().startswith("|"):
            flush_para()
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:] if len(rows) > 1 and set("".join(rows[1]).replace(" ", "")) <= set("-:") else rows[1:]
            t = ["<div class=\"tablewrap\"><table><thead><tr>" + "".join(f"<th>{inline(c, fix)}</th>" for c in head) + "</tr></thead><tbody>"]
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c, fix)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            html_out.append("".join(t))
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                i += 1
            html_out.append("<ul>" + "".join(f"<li>{inline(x, fix)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]))
                i += 1
            html_out.append("<ol>" + "".join(f"<li>{inline(x, fix)}</li>" for x in items) + "</ol>")
            continue
        para.append(ln.strip())
        i += 1
    flush_para()
    return title, "\n".join(html_out), toc
