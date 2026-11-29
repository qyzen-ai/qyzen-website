"""Build the public website pages that come from text. Run from anywhere:  python tools/build_site.py

  legal-src/privacy.md, terms.md, beta-terms.md      ->  site/privacy/, site/terms/, site/beta-terms/
  pages/contact.md, delete-account.md, thanks.md      ->  site/contact/, site/delete-account/, site/thanks/
  pages/404.md                                        ->  site/404.html
  (sitemap)                                           ->  site/sitemap.xml

Each page is wrapped in the same header and footer as the home page (tools/templates/header.html and footer.html).
The home page, assets/, _headers, _redirects and the icons are edited by hand in site/. Needs only Python 3.
Add --strict to fail if any highlighted placeholder is left in a legal page.
"""
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import legal_to_html as L  # noqa: E402  (markdown parser only)

SITE = ROOT / "site"
TPL = ROOT / "tools" / "templates"
BASE = "https://qyzenai.com"

# key, source file, output path, title, description, in sitemap
LEGAL = [
    ("privacy", "legal-src/privacy.md", "privacy/index.html", "Privacy Policy",
     "How Qyzen AI collects, uses, shares and protects your information, and the rights you have."),
    ("terms", "legal-src/terms.md", "terms/index.html", "Terms of Use",
     "The terms for using Qyzen AI, including what it is, what it is not, and how approvals work."),
    ("beta-terms", "legal-src/beta-terms.md", "beta-terms/index.html", "Beta Terms",
     "The terms for the Qyzen AI invite-only beta, including the data notice and confidentiality."),
]
PAGES = [
    ("contact", "pages/contact.md", "contact/index.html", "Contact",
     "How to reach Qyzen AI: support, privacy requests, security reports and our mailing address.", True),
    ("delete-account", "pages/delete-account.md", "delete-account/index.html", "Delete your account",
     "How to delete your Qyzen AI account in the app, or by email if you cannot open the app.", True),
    ("quickbooks", "pages/quickbooks.md", "quickbooks/index.html", "Connect QuickBooks",
     "How to connect, reconnect and disconnect your QuickBooks Online company in Qyzen AI.", True),
    ("thanks", "pages/thanks.md", "thanks/index.html", "You're on the list",
     "Thanks for joining the Qyzen AI beta list.", False),
    ("404", "pages/404.md", "404.html", "Page not found",
     "This page could not be found.", False),
]

THEME_INIT = ("<script>(function(){var t=null;try{var q=new URLSearchParams(location.search).get('theme');"
              "t=(q==='light'||q==='dark')?q:localStorage.getItem('qz-theme')}catch(e){}"
              "if(t!=='light'&&t!=='dark'){t=(window.matchMedia&&matchMedia('(prefers-color-scheme: light)').matches)?'light':'dark'}"
              "document.querySelector('[data-qz3-root]').setAttribute('data-theme',t);"
              "document.documentElement.classList.toggle('qz-light',t==='light')})();</script>")

ROOT_OPEN = ('<div data-qz3-root="" data-theme="dark" style="position:relative;min-height:100vh;background:var(--bg);color:var(--text);'
             "font-family:'General Sans',ui-sans-serif,system-ui,sans-serif;font-size:16px;line-height:1.5;overflow-x:clip\">")


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def shell(title: str, description: str, path: str, main: str, index: bool = True) -> str:
    full_title = f"{title} | Qyzen AI"
    url = f"{BASE}{path}"
    robots = "index,follow" if index else "noindex,follow"
    header = (TPL / "header.html").read_text(encoding="utf-8")
    footer = (TPL / "footer.html").read_text(encoding="utf-8")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#06070b">
<meta name="color-scheme" content="dark light">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48-dark.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon-180-dark.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Qyzen AI">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/ClashDisplay-SemiBold.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="/assets/fonts/GeneralSans-Regular.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
{ROOT_OPEN}
<a class="qz-skip" href="#main">Skip to content</a>
{THEME_INIT}
{header}
<main id="main">
<div class="qz-page"><div class="qz-wrap">
{main}
</div></div>
</main>
{footer}
</div>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


CARD_PAGES = {"quickbooks": "QuickBooks Online"}


def wrap_sections(body: str) -> str:
    """Wrap each '## heading' and what follows it, up to the next heading, in a card. The title and intro stay outside."""
    parts = re.split(r"(?=<h2 )", body)
    return parts[0] + "".join(f'<section class="qz-sec">{s}</section>\n' for s in parts[1:])


def with_toc(body: str, toc) -> str:
    """Put a collapsible 'On this page' list before the first section heading."""
    if not toc:
        return body
    items = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    block = f'<details class="qz-toc"><summary>On this page</summary><ol>{items}</ol></details>'
    marker = body.find("<h2")
    return body if marker < 0 else body[:marker] + block + "\n" + body[marker:]


def read_md(rel: str) -> str:
    return L.clean_source((ROOT / rel).read_text(encoding="utf-8"))


def write(rel: str, text: str) -> None:
    out = SITE / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


def main():
    fix = L.make_href_fixer("publish")
    counts = {}
    for key, src, out, title, desc in LEGAL:
        _, body, toc = L.parse(read_md(src), fix)
        counts[key] = body.count('class="ph"')
        page = '<article class="qz-prose">\n' + with_toc(body, toc) + "\n</article>"
        write(out, shell(title, desc, "/" + key + "/", page))
    for key, src, out, title, desc, in_sitemap in PAGES:
        _, body, _ = L.parse(read_md(src), fix)
        centered = ' qz-center' if key in ("thanks", "404") else ""
        if key in CARD_PAGES:   # integration pages: an eyebrow, numbered steps, and each section in its own card
            centered = " qz-steps"
            body = wrap_sections(body).replace("<p>QuickBooks and Intuit are trademarks", '<p class="qz-fine">QuickBooks and Intuit are trademarks')
            body = f'<div class="qz-eyebrow">Integration &middot; {CARD_PAGES[key]}</div>\n' + body
        page = f'<article class="qz-prose{centered}">\n' + body + "\n</article>"
        path = "/404.html" if key == "404" else "/" + key + "/"
        write(out, shell(title, desc, path, page, index=in_sitemap))

    today = datetime.date.today().isoformat()
    urls = ["/", "/contact/", "/quickbooks/", "/privacy/", "/terms/", "/beta-terms/", "/delete-account/"]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write("sitemap.xml", sm)

    left = {k: v for k, v in counts.items() if v}
    print("built:", ", ".join(k for k, *_ in LEGAL), "+", ", ".join(k for k, *_ in PAGES), "+ sitemap.xml")
    if left:
        print("WARNING: highlighted placeholders remain in:", left)
        if "--strict" in sys.argv:
            sys.exit(1)
    else:
        print("No placeholders left in the legal pages.")


if __name__ == "__main__":
    main()
