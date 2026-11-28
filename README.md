# Qyzen AI website

The public site at https://qyzenai.com. Plain static files, hosted on Netlify and deployed from this repository: every push to `main` publishes.

## Layout

| Path | What it holds |
|---|---|
| `site/` | **What gets published** |
| `site/index.html` | The home page, edited by hand. Built from the V1 design (`docs/design-spec.md`) |
| `site/assets/site.css`, `site.js` | Styles (colour tokens, layout, motion) and the behaviour: theme toggle, mobile menu, beta sign-up form |
| `site/assets/fonts/`, `app-shots/` | Self-hosted fonts and the app screens shown in the phones |
| `site/_headers`, `_redirects`, `robots.txt`, `site.webmanifest`, icons, `og-image.png` | Hosting and sharing files, edited by hand |
| `legal-src/` | The policy text: `privacy.md`, `terms.md`, `beta-terms.md` |
| `pages/` | The other text pages: `contact.md`, `delete-account.md`, `thanks.md`, `404.md` |
| `tools/build_site.py` | Builds the policy and text pages into `site/`, using the shared header and footer in `tools/templates/` |
| `docs/design-spec.md` | The design reference: tokens, breakpoints, sections, motion |

## How to change something

- **Policy or text pages:** edit the file in `legal-src/` or `pages/`, run `python tools/build_site.py` (Python 3, no packages; add `--strict` to stop if a placeholder is left), read the page, then commit and push. Netlify publishes in about a minute, and a bad version can be rolled back in the Netlify dashboard.
- **Home page:** edit `site/index.html` and `site/assets/site.css` directly. Follow `docs/design-spec.md`.
- **Replacing screenshots:** put the new files in `site/assets/app-shots/` under the same names, then raise the `?v=` number on the screenshot addresses in `site/index.html` (for example `?v=2` to `?v=3`). Browsers cache images, and the new number makes every visitor fetch the new ones.
- **Header and footer on every other page:** they come from `tools/templates/header.html` and `footer.html`. If you change the header or footer on the home page, make the same change there (links start with `/#`), then rebuild.

## The beta sign-up form

It is a Netlify form named `beta-signup`. Submissions appear in the Netlify dashboard under **Forms**. Form detection must be on for the project, and email notifications can be set up there. The page shows "You're on the list" only when Netlify accepted the submission; otherwise it shows an error that points to support@qyzenai.com. The Privacy Policy describes this list, so keep it in step if the form changes.

## Legal pages: rules

- The **"Last updated"** line at the top of each legal file must be the day it was last changed.
- A **material change** to the Terms or Privacy Policy means testers must accept again in the app, and the version label (for example `2026-11-beta`) and the app's `TERMS_VERSION` setting have to change together.
- The red **DRAFT** banner appears on a legal page while any highlighted placeholder remains. Do not publish a page that shows it.

## Claims on the site

Everything on the pages must be true of the product when it is published: partner names, security statements, prices, availability. Keep a note of where each was verified. Screens in the phones show sample data.

## Do not put in this repository

This repository is public. Never add passwords, API keys, client secrets, ID documents, internal notes or anything personal. Everything here is also published on the website.
