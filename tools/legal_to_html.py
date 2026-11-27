"""Convert the three Qyzen legal drafts (markdown) into branded, self-contained HTML pages.

Two output sets under Downloads/qyzen-legal-html:
  preview/   privacy.html, terms.html, beta-terms.html (relative links, open straight from disk)
  publish/   privacy/index.html, terms/index.html, beta-terms/index.html (clean URLs, absolute links, assets in /assets)
Placeholders ([[...]] and [...]) are highlighted, and a draft banner counts them.
"""
import html
import re
import shutil
from pathlib import Path

DL = Path(r"C:\Users\dorot\Downloads")
BRAND = Path(r"C:\Users\dorot\OneDrive\Desktop\NoviaAI_3_1_2\mobile\assets\brand")
OUT = DL / "qyzen-legal-html"

DOCS = [
    ("privacy", "qyzen-privacy-policy-draft.md", "Privacy Policy"),
    ("terms", "qyzen-terms-of-use-draft.md", "Terms of Use"),
    ("beta-terms", "qyzen-beta-terms-draft.md", "Beta Terms"),
]

CSS = """
:root{--bg:#0d0f14;--surface:#13161e;--surface2:#1a1e2a;--text:#f5f6fa;--text2:#d8dbe3;--subtle:#9399a8;
--border:rgba(255,255,255,.10);--gold:#c9a84c;--teal:#3dd9c4;--link:#3dd9c4;--ph-bg:rgba(232,201,126,.16);--ph-fg:#e8c97e;
--warn-bg:rgba(224,96,96,.12);--warn-fg:#f0a0a0;--logo-dark:block;--logo-light:none}
@media (prefers-color-scheme:light){:root{--bg:#f5f6f7;--surface:#ffffff;--surface2:#eaecef;--text:#12141a;--text2:#3d4048;
--subtle:#5b5f6b;--border:rgba(0,0,0,.14);--gold:#8f6714;--teal:#0c7d72;--link:#0c6a60;--ph-bg:#fff0c2;--ph-fg:#6b4a00;
--warn-bg:#fdeaea;--warn-fg:#9b1c1c;--logo-dark:none;--logo-light:block}}
*{box-sizing:border-box}
html{background:var(--bg);color:var(--text);font-family:"General Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:16px;line-height:1.65}
body{margin:0;background:var(--bg);color:var(--text)}
a{color:var(--link)}
a:focus-visible{outline:2px solid var(--teal);outline-offset:3px}
header.site{border-bottom:1px solid var(--border);background:var(--surface)}
header.site .in{max-width:1100px;margin:0 auto;padding:14px 16px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
header.site img{height:30px;width:auto}
.logo-dark{display:var(--logo-dark)}.logo-light{display:var(--logo-light)}
header.site nav a{margin-left:16px;color:var(--text2);text-decoration:none;font-size:.95rem}
header.site nav a[aria-current="page"]{color:var(--text);border-bottom:2px solid var(--gold);padding-bottom:2px}
.banner{max-width:1100px;margin:16px auto 0;padding:12px 16px;border:1px solid var(--warn-fg);background:var(--warn-bg);color:var(--warn-fg);border-radius:12px;font-size:.95rem}
.wrap{max-width:1100px;margin:0 auto;padding:24px 16px 64px;display:grid;grid-template-columns:240px minmax(0,1fr);gap:40px}
nav.toc{position:sticky;top:16px;align-self:start;font-size:.88rem;max-height:calc(100vh - 32px);overflow:auto}
nav.toc .label{font-family:"DM Mono",ui-monospace,Menlo,monospace;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--subtle);margin-bottom:8px}
nav.toc a{display:block;padding:4px 0;color:var(--text2);text-decoration:none}
nav.toc a:hover{color:var(--link)}
main{max-width:70ch;min-width:0}
h1{font-family:"Clash Display","General Sans",system-ui,sans-serif;font-size:clamp(2rem,4.5vw,2.75rem);line-height:1.1;letter-spacing:-.015em;margin:8px 0 12px;text-wrap:balance}
h2{font-family:"Clash Display","General Sans",system-ui,sans-serif;font-size:1.45rem;line-height:1.2;margin:2.2rem 0 .6rem;text-wrap:balance;scroll-margin-top:16px}
h3{font-size:1.1rem;margin:1.6rem 0 .4rem}
p,li{color:var(--text2)}
strong{color:var(--text)}
p{margin:.7rem 0}
ul,ol{padding-left:1.3rem;margin:.6rem 0}
li{margin:.3rem 0}
hr{border:0;border-top:1px solid var(--border);margin:2rem 0}
blockquote{margin:1rem 0;padding:10px 14px;border-left:3px solid var(--gold);background:var(--surface);border-radius:0 10px 10px 0}
code{font-family:"DM Mono",ui-monospace,Menlo,monospace;font-size:.88em;background:var(--surface2);padding:1px 6px;border-radius:6px}
.tablewrap{overflow-x:auto;margin:1rem 0;border:1px solid var(--border);border-radius:12px}
table{border-collapse:collapse;width:100%;min-width:520px;font-size:.92rem}
th,td{text-align:left;vertical-align:top;padding:9px 12px;border-bottom:1px solid var(--border)}
th{background:var(--surface);color:var(--text);font-weight:600}
tr:last-child td{border-bottom:0}
mark.ph{background:var(--ph-bg);color:var(--ph-fg);padding:1px 4px;border-radius:5px;font-weight:600}
footer.site{border-top:1px solid var(--border);background:var(--surface);color:var(--subtle);font-size:.9rem}
footer.site .in{max-width:1100px;margin:0 auto;padding:20px 16px}
footer.site a{color:var(--text2);margin-right:16px}
@media (max-width:860px){.wrap{grid-template-columns:1fr}nav.toc{position:static;max-height:none;border:1px solid var(--border);border-radius:12px;padding:12px}}
@media print{:root{--bg:#fff;--surface:#fff;--surface2:#f1f1f1;--text:#000;--text2:#111;--subtle:#444;--border:#bbb;--logo-dark:none;--logo-light:block}
header.site nav,nav.toc,.banner{display:none}.wrap{display:block}main{max-width:none}a{color:#000}}
"""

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
            rendered = inline(txt, fix)
            hid = slug(rendered)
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


def page(mode: str, key: str, title: str, body: str, toc, doc_label: str) -> str:
    fix = make_href_fixer(mode)
    asset = "assets" if mode == "preview" else "/assets"
    home = "#" if mode == "preview" else "/"
    ph = body.count('class="ph"')
    banner = (f'<div class="banner" role="note"><strong>DRAFT.</strong> {ph} placeholder{"s" if ph != 1 else ""} '
              f'(highlighted) must be resolved before this page is published.</div>') if ph else ""
    nav_links = "".join(
        f'<a href="{fix("/" + k)}"{" aria-current=\"page\"" if k == key else ""}>{lbl}</a>' for k, _, lbl in DOCS)
    toc_html = "".join(f'<a href="#{h}">{html.escape(t)}</a>' for h, t in toc)
    foot = "".join(f'<a href="{fix("/" + k)}">{lbl}</a>' for k, _, lbl in DOCS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Qyzen AI</title>
<meta name="description" content="Qyzen AI {html.escape(title)}.">
<meta name="robots" content="index,follow">
<link rel="icon" href="{asset}/favicon.png">
<style>{CSS}</style>
</head>
<body>
<header class="site"><div class="in">
<a href="{home}" aria-label="Qyzen AI home"><img class="logo-dark" src="{asset}/qyzen-wordmark.png" alt="Qyzen AI"><img class="logo-light" src="{asset}/qyzen-wordmark-light.png" alt="Qyzen AI"></a>
<nav aria-label="Legal">{nav_links}</nav>
</div></header>
{banner}
<div class="wrap">
<nav class="toc" aria-label="On this page"><div class="label">On this page</div>{toc_html}</nav>
<main>
{body}
</main>
</div>
<footer class="site"><div class="in"><p>{foot}</p><p>Qyzen AI LLC &middot; support@qyzenai.com &middot; privacy@qyzenai.com</p></div></footer>
</body>
</html>
"""


def copy_assets(dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    try:
        from PIL import Image  # optional: shrink the wordmarks for the web
        for name in ("qyzen-wordmark.png", "qyzen-wordmark-light.png"):
            im = Image.open(BRAND / name)
            w = 640
            im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
            im.save(dest / name, optimize=True)
        Image.open(r"C:\Users\dorot\OneDrive\Desktop\NoviaAI_3_1_2\mobile\assets\icons\favicon-48-dark.png").save(dest / "favicon.png")
    except Exception:
        for name in ("qyzen-wordmark.png", "qyzen-wordmark-light.png"):
            shutil.copy(BRAND / name, dest / name)
        fav = Path(r"C:\Users\dorot\OneDrive\Desktop\NoviaAI_3_1_2\mobile\assets\icons\favicon-48-dark.png")
        if fav.exists():
            shutil.copy(fav, dest / "favicon.png")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "preview").mkdir(parents=True)
    (OUT / "publish").mkdir(parents=True)
    copy_assets(OUT / "preview" / "assets")
    copy_assets(OUT / "publish" / "assets")
    counts = {}
    for key, fname, label in DOCS:
        src = clean_source((DL / fname).read_text(encoding="utf-8"))
        for mode in ("preview", "publish"):
            title, body, toc = parse(src, make_href_fixer(mode))
            doc = page(mode, key, title or label, body, toc, label)
            if mode == "preview":
                (OUT / "preview" / f"{key}.html").write_text(doc, encoding="utf-8")
            else:
                d = OUT / "publish" / key
                d.mkdir(parents=True, exist_ok=True)
                (d / "index.html").write_text(doc, encoding="utf-8")
        counts[key] = body.count('class="ph"')
    idx = "<!doctype html><meta charset=utf-8><title>Qyzen AI legal drafts</title><body style=\"font-family:system-ui;max-width:40rem;margin:3rem auto;padding:0 1rem\"><h1>Qyzen AI legal drafts (preview)</h1><ul>" + "".join(
        f'<li><a href="{k}.html">{l}</a></li>' for k, _, l in DOCS) + "</ul></body>"
    (OUT / "preview" / "index.html").write_text(idx, encoding="utf-8")
    print("placeholders per page:", counts)


if __name__ == "__main__":
    main()
