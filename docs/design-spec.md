> Design reference for the website, as handed over with the V1 design. The built site is in `site/` (home page: `site/index.html`, styles: `site/assets/site.css`). Fonts are self-hosted from `site/assets/fonts/`.

# Qyzen AI — Website reference

The marketing site for **qyzenai.com**. This is a high-fidelity reference: the layout, copy, colours, type and motion are all final. Rebuild it in the website's own stack so it matches exactly. Treat the HTML as the spec, not as production code.

## What's in this folder

| File | What it is |
|---|---|
| `Qyzen Website.html` | The whole site in one file. Opens offline in any browser. Switch themes with the toggle in the header, or add `?theme=light` to the URL. |
| `source/Qyzen Website.dc.html` | Editable source of the same page. |
| `source/Device Preview.dc.html` | The site side by side at 360, 390, 430, 768 and 1180 px wide. Add `?theme=light` for the light theme. |
| `source/assets/app-shots/` | The 13 app screens shown inside the phones, in dark and light (26 WebP files, 732 × 1640, 2×). |
| `source/qyzen-wordmark.png` / `qyzen-wordmark-light.png` | The wordmark for dark and light backgrounds (1257 × 282, transparent). |
| `site-icons/` | Favicons and touch icons, made from the app icon. |

The source files don't run from `file://`. To open them, serve `source/` from a local server:

```
cd source
python3 -m http.server 8000
# then open http://localhost:8000/Qyzen%20Website.dc.html
```

## Page structure

The sections run top to bottom in this order. Each `#id` is the anchor the nav links to.

1. **Header.** Sticky, with a frosted-glass background. It holds the wordmark, the nav (Product, AI Workers, Books, Tasks, Security), the theme toggle and a **Join the beta** button. At 900 px wide and below, the nav folds into a menu button.
2. **Hero** `#top`
   - A "Beta · Now inviting small businesses" pill.
   - H1: *The Future of Finance at Your Fingertips.*, with a supporting line underneath.
   - Two buttons: **Join the beta** (goes to `#beta`) and **More Info** (goes to `#product`).
   - A note: "Biometric approval on every payment · iPhone and Android".
   - Three phones showing Chat, AI Manager and Home, with three floating cards: *INV-2285 paid*, *Approve with Face ID* and *Ledger · August, Balanced*. The cards hide at 560 px and below.
3. **Works with.** A scrolling strip of platform names: Xero, QuickBooks, Plaid, Square, Shopify, Alpaca, Gmail, Google Calendar, Google Sheets, and Wix marked *Soon*.
4. **Everything in one view** `#product`. Headline: *Every dollar, in one picture.* Four points: Bank Feeds, One overview, Reports, and By company or combined. Phones: Bank Feeds, Reports, Connections.
5. **AI Workers** `#workers`. Headline: *It does the work. Then it checks in.* Four points: Reconciles, Categorises, Chases payments, Flags the odd. Phones: AI Workers, Approvals.
6. **Just ask** `#chat`. Headline: *Ask anything about your money.* Three example prompts, then four points: Attach anything, Voice mode, Turns into a task, You sign off. Phones: Chat conversation, Voice mode.
7. **Qyzen Books** `#books`. Headline: *A complete ledger, with AI behind it.* Four points: AI bookkeeper, A review queue, Always balanced, and Sales, expenses, accounts. Phones: Books overview, Ledger.
8. **Tasks** `#tasks`. Headline: *Give it tasks, like you would a bookkeeper.* A live Tasks card in a to-do-list style, built in HTML rather than shown as a screenshot. It lists four active tasks, each with its schedule and status, then "Completed 6".
9. **How it works** `#how`. Headline: *Up and running in minutes.* Three steps, each with a small animated illustration: Connect, Qyzen gets to work, You approve.
10. **Security** `#security`. Headline: *Nothing moves without you.* Four points: Approval on every move, Locked every time, Official sign-in only, A full audit trail. Phone: Approve with Face ID.
11. **Join the beta** `#beta`. An email sign-up form (see *Behaviour* below).
12. **Footer.** It shows "The Future Of Finance", "© 2026 Qyzen AI" and "Planning insights only, not financial or tax advice." Three link columns:
    - Product: Overview, AI Workers, Books, Tasks
    - Company: Security, Beta terms, Contact
    - Legal: Privacy, Terms

## Design tokens

All colours are CSS variables on `[data-qz3-root]`. The light theme overrides them under `[data-theme="light"]`.

| Token | Dark (default) | Light |
|---|---|---|
| `--bg` | `#06070b` | `#f4f6f9` |
| `--bg-2` | `#090b10` | `#ffffff` |
| `--surface` | `rgba(255,255,255,.035)` | `#ffffff` |
| `--line` | `rgba(255,255,255,.08)` | `rgba(12,20,36,.09)` |
| `--line-2` | `rgba(255,255,255,.15)` | `rgba(12,20,36,.16)` |
| `--text` | `#f4f6fa` | `#0a1220` |
| `--text-2` | `#b4bbc9` | `#3b4659` |
| `--muted` | `#808797` | `#667084` |
| `--teal` | `#14C4BE` | `#0a8f8a` |
| `--mint` | `#3CF0A6` | `#12a372` |
| `--cyan` | `#0FF0D2` | `#0a9a95` |
| `--gold` | `#F2D84E` | `#b3841f` |
| `--green` | `#3fd08a` | `#128a55` |
| `--red` | `#f07167` | `#c9402f` |
| `--grad` (headline accent) | 100°: `#F2D84E` → `#3CF0A6` → `#0FF0D2` | 100°: `#0a978a` → `#2a76cf` → `#4f52d9` |
| `--btn` (primary button) | 100°: `#F2D84E` → `#3CF0A6` → `#0FF0D2`, text `#04120f` | 45°: `#5AF2C6` → `#7388EE`, text `#051019` |

**Type**

| Use | Font | Details |
|---|---|---|
| H1 | Clash Display 600 | Size `clamp(2.6rem, 6.4vw, 5rem)`, line height 1.01, letter spacing −0.036em, `text-wrap: balance` |
| H2 | Clash Display 600 | Size `clamp(2.1rem, 4.8vw, 3.6rem)`, line height 1.04, letter spacing −0.032em, `text-wrap: balance` |
| Body and UI | General Sans 400–700 | |
| Figures and small labels | DM Mono 400/500 | |

The reference loads the fonts from Fontshare and Google Fonts. Self-host them in production.

## Layout and breakpoints

- **Content width:** up to 1240 px. Sections use `scroll-margin-top: 72px` so anchor links don't land under the sticky header.
- **900 px and below:** the nav becomes a menu (`data-hide-md` / `data-show-md`).
- **560 px and below:** the hero's floating cards and some secondary details are hidden (`data-hide-sm`).
- **Hero phone group:** scales down with CSS `zoom` as the screen narrows:

  | Width at or below | Zoom |
  |---|---|
  | 1240 px | 0.9 |
  | 1100 px | 0.82 |
  | 640 px | 0.66 |
  | 560 px | 0.62 |
  | 420 px | 0.56 |
  | 380 px | 0.52 |
  | 340 px | 0.48 |

- **Checking a width:** use `Device Preview` to see the page at each one.

## Phones and app screens

The phones are drawn in CSS, not images. Each is 270 × 580 px with a 50 px corner radius, a titanium frame gradient, side buttons, antenna lines, a black bezel and a 9:41 status bar. The frame colours come from the `--ph-*` variables and change with the theme.

Each phone holds one screenshot from `assets/app-shots/`. It shows the dark or light version to match the site theme, using `data-only="dark"` and `data-only="light"`.

| File | Screen |
|---|---|
| `home` | Home dashboard |
| `manager` | AI Manager |
| `chat` | Chat (hero) |
| `chatlatest` | Chat conversation (Just ask) |
| `voice` | Voice mode |
| `banks` | Bank Feeds |
| `reports` | Financial Reports |
| `connections` | Connections |
| `workers` | AI Workers |
| `approvals` | Approvals |
| `approve` | Approve with Face ID |
| `books` | Qyzen Books overview |
| `ledger` | Qyzen Books ledger |

The screens were captured from the app reference at 366 × 820 and exported at 2×. If the app UI changes, recapture them at the same size so they still fit the phones.

## Motion

All animation is CSS keyframes in the page's `<style>` block, and it all switches off under `prefers-reduced-motion`. It covers:

- the floating hero cards
- the drifting background glow and grid
- the Works with strip
- chart lines and bars drawing in
- the task ticks
- the small loops in How it works
- the voice bars
- the live-status pings

## Behaviour

- **Theme.** Dark by default. The header toggle switches it, and `?theme=light` sets the theme the page starts in. The choice isn't saved yet. In production, remember it and fall back to the visitor's system setting.
- **Nav.** Anchor links scroll smoothly to each section.
- **Beta form.** Checks the email format in the browser.
  - An invalid email gives a red border and "Enter a valid email address."
  - A valid one shows "You're on the list. We'll email when your invite is ready."
  - Nothing is sent yet. Connect it to the backend, for example a `POST /beta-signups` on the Railway API that saves to Supabase, and add spam protection.

## Not included yet

- **Linked pages.** The pages behind the footer links (`/privacy`, `/terms`, `/beta-terms` and `/contact`) haven't been designed.
- **Sign-up, pricing and billing (Stripe).** These come later. The app's **Upgrade** and **Manage** buttons will open qyzenai.com.
- **Share image and store badges.** There's no social share image (1200 × 630) and no App Store or Google Play badges yet.
- **Platform logos.** The Works with strip uses plain names. Replace them with official logos from each company's brand or press page, following their usage rules.

## Site icons

Put the files from `site-icons/` at the web root:

```html
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48-dark.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon-180-dark.png">
<meta name="theme-color" content="#06070b">
```

The light versions are there for a light-themed listing or tab if you want them. Use `icon-512-*.png` for a web app manifest or social profile pictures.
