# Qyzen AI website

The public site at https://qyzenai.com: home, support, delete-account, and the three legal pages (Privacy Policy, Terms of Use, Beta Terms). Plain static files, hosted on Netlify and deployed from this repository.

## Layout

| Folder | What it holds |
|---|---|
| `site/` | **What gets published.** Built pages, `assets/`, `_headers`, `_redirects`, `robots.txt`, `.well-known/security.txt` |
| `legal-src/` | The policy text: `privacy.md`, `terms.md`, `beta-terms.md` |
| `pages/` | The other pages: `index.md`, `support.md`, `delete-account.md` |
| `tools/` | `build_site.py` (builds `site/` from the two folders above) and the converter it uses |

## How to change something

1. Edit the text in `legal-src/` or `pages/`.
2. Run `python tools/build_site.py` (Python 3, no packages needed). Add `--strict` to stop if a highlighted placeholder is left in a legal page.
3. Open `site/privacy/index.html` (and any page you changed) in a browser and read it.
4. Commit and push. Netlify publishes the new version in about a minute. A bad version can be rolled back in the Netlify dashboard.

`site/_headers`, `site/_redirects`, `site/robots.txt`, `site/assets/` and `site/.well-known/` are edited by hand; the build script does not touch them.

## Legal pages: rules

- The **"Last updated"** line at the top of each legal file must be the day it was last changed.
- A **material change** to the Terms or Privacy Policy means testers must accept again in the app, and the version label (for example `2026-11-beta`) and the app's `TERMS_VERSION` setting have to change together. Ask before changing the label.
- The red **DRAFT** banner shows on a legal page while any highlighted placeholder remains. Do not publish a page that shows it.
- These pages are not legal advice and have not been reviewed by a lawyer.

## Do not put in this repository

Passwords, API keys, client secrets, ID documents, or anything personal. The site is public once published.
