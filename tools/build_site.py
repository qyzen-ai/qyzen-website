"""Build the public website from the markdown sources. Run from anywhere:  python tools/build_site.py

  legal-src/privacy.md, terms.md, beta-terms.md   ->  site/privacy/, site/terms/, site/beta-terms/
  pages/index.md, support.md, delete-account.md   ->  site/index.html, site/support/, site/delete-account/

Everything else in site/ (assets, _headers, _redirects, robots.txt, .well-known/) is edited by hand.
Needs only Python 3 (no packages). Add --strict to fail if any highlighted placeholder is left in a page.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import legal_to_html as L  # noqa: E402

SITE = ROOT / "site"
LEGAL = [("privacy", "Privacy Policy"), ("terms", "Terms of Use"), ("beta-terms", "Beta Terms")]
PAGES = [("index", "home", "index.html"), ("support", "support", "support/index.html"),
         ("delete-account", "delete-account", "delete-account/index.html")]


def build_legal():
    counts = {}
    for key, label in LEGAL:
        src = L.clean_source((ROOT / "legal-src" / f"{key}.md").read_text(encoding="utf-8"))
        title, body, toc = L.parse(src, L.make_href_fixer("publish"))
        doc = L.page("publish", key, title or label, body, toc, label)
        out = SITE / key / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc, encoding="utf-8")
        counts[key] = body.count('class="ph"')
    return counts


def build_pages():
    for name, key, target in PAGES:
        md = (ROOT / "pages" / f"{name}.md").read_text(encoding="utf-8")
        title, body, toc = L.parse(md, L.make_href_fixer("publish"))
        doc = L.page("publish", key, title, body, toc, title)
        doc = re.sub(r'<div class="banner".*?</div>', "", doc, flags=re.S)   # no DRAFT banner on these pages
        doc = re.sub(r'<nav class="toc".*?</nav>', "", doc, flags=re.S)      # short pages: no table of contents
        if key == "home":
            doc = doc.replace("<title>Qyzen AI | Qyzen AI</title>", "<title>Qyzen AI</title>", 1)
        out = SITE / target
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc, encoding="utf-8")


def main():
    counts = build_legal()
    build_pages()
    left = {k: v for k, v in counts.items() if v}
    print("built:", ", ".join(k for k, _ in LEGAL), "+", ", ".join(n for n, _, _ in PAGES))
    if left:
        print("WARNING: highlighted placeholders remain (these pages show a DRAFT banner):", left)
        if "--strict" in sys.argv:
            sys.exit(1)
    else:
        print("No placeholders left in the legal pages.")


if __name__ == "__main__":
    main()
