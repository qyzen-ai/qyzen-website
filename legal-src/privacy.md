# Qyzen AI Privacy Policy

**Version:** 2026-11-beta  **Last updated:** 2026-11-28
**Operator:** Qyzen AI LLC, a Wyoming limited liability company ("Qyzen AI", "we", "us")
**Contact:** privacy@qyzenai.com · 30 N Gould St Ste R, Sheridan, WY 82801


---

## 1. The short version

- Qyzen AI is a mobile finance assistant. To work, it needs access to the accounts **you** choose to connect (bank, accounting, commerce, brokerage, email, calendar, spreadsheets).
- **We do not sell your personal information.** We do not show ads, and the app contains no advertising or analytics SDKs.
- **We do not hold, move or custody your money.** Qyzen AI can only ask a connected brokerage to place an order **after you approve it**.
- Some of your data is sent to AI and voice providers we name below, only to answer your requests.
- **We do not fine-tune or train AI language models on your data**, and we require our AI providers not to train on it.
- You can **export your data and delete your account** inside the app, and disconnect any connection at any time.

## 2. Who this applies to

This policy covers the Qyzen AI mobile app, the website at qyzenai.com, and the assistant ("Qyzen"). Qyzen AI is currently offered to US-based accounts. It is currently an **invite-only beta**.

## 3. Information we collect

| Category | What it includes | How we get it |
|---|---|---|
| **Account** | Email, name, phone (optional), password (stored only as a one-way hash), language, currency, theme, report branding (company name, logo), tax profile (country and entity type), profile photo | From you |
| **Connected banks and investments (Plaid)** | Account names, last digits, balances, transactions (date, amount, description, category), institution name; for investment accounts, holdings, cost basis and activity. We do not receive account or routing numbers and we cannot initiate payments through Plaid. | From Plaid, when you connect an account |
| **Accounting (QuickBooks Online, Xero)** | Customers and vendors, invoices and bills, payments, chart of accounts, budgets, reports, company details | From your accounting account, when you connect it |
| **Commerce (Square, Shopify, Wix)** | Sales, orders, payments, refunds, payouts, customers, items; for Square, bank name, type, last digits and status of the account Square pays you into (never the full number) | From those services, when you connect them |
| **Brokerage and crypto (Alpaca, Coinbase, Binance)** | Balances, positions, orders; the API keys you paste are stored encrypted | From you and those services |
| **Google (Gmail, Calendar, Sheets)** | Gmail: message metadata and short snippets, and attachments of recent messages to find bills; sending email as you. Calendar: your upcoming events, and events you ask us to create. Sheets/Drive: files the app creates or you point it at | From Google, when you connect it |
| **What you give us** | Chat messages, voice (transcribed to text), photos, PDFs and documents you attach, scans (the PDF and the text read from it), receipts, notes you ask us to remember, tags, budgets, mileage trips and place names you type, recurring invoices, estimated-tax payments you tell us about | From you |
| **Voice** | Microphone audio while you use voice mode. We do not store the audio; the resulting text is saved as chat messages | From your device |
| **Device and usage** | Push notification token, feature-usage events, crash reports, the IP address and device type recorded at sign-in and when you accept our terms, an audit log of actions taken in your account, and technical server logs of requests, background jobs and errors (these record the kind of action and any error, not what you typed into it, such as recipients, subjects, message text, customer names or amounts, and they never include passwords or access tokens) | From your device and our servers |
| **Website beta list** | The email address you enter on qyzenai.com to ask for a beta invite | From you |
| **Billing** | Stripe customer and subscription identifiers. We never see your card number | From Stripe, when paid plans are available |

## 4. How we use it

- To provide the app: show your accounts, answer your questions, build reports, file receipts, send reminders.
- To run the assistant and the background jobs you set up (watch rules, scheduled tasks, reconciliation, reminders, anomaly checks).
- To keep your account safe: sign-in protection, fraud and abuse prevention, audit logs.
- To support you, bill you, and meet legal obligations.
- To email you about your beta invite. The address you give on our website is used only for that.
- To improve the product using counts of how features are used (not the content of your data).
- **Per-account learning:** the assistant can keep short notes about your business and count your habits (for example, whom you email) to make suggestions to **you**. These stay with your account, are never shared with other accounts or used for training, can be edited, deleted or switched off in the app, and are included in your export.
- **Never** for advertising, and never sold.

## 5. AI and your data

| What | Provider | What is sent |
|---|---|---|
| Chat assistant (text and voice), reading receipts and documents, tool routing, report summaries, notification wording | **Anthropic (Claude)** | Your message and attachments, recent conversation, and the results of the tools it uses (for example invoices, transactions, balances, email subjects and snippets, calendar events) |
| Spoken replies and speech-to-text | **ElevenLabs** | The reply text; your microphone audio (streamed from your phone straight to ElevenLabs on the live path; uploaded as a short clip on the fallback path) |
| Past-conversation search | **Voyage AI** | Your chat text, with email addresses, US social-security numbers and long digit runs masked first |
| Web search | **Tavily** | The search query, with identifiers masked. Background research uses generic topics and ticker symbols, not your name |

- Our scanner finds pages on your phone, and builds the searchable PDF on our servers with our own text recognition. **The scan is not sent to an AI provider unless you choose to ask Qyzen about it.**
- Transaction categorization and anomaly detection run on **our own** models on our servers. Your category corrections apply to **your** account only and are not used to retrain a shared model.
- **The AI can be wrong.** Estimates (including tax summaries) are for planning. Qyzen AI is not a financial, tax, legal, accounting or investment adviser.
- **We do not use AI providers' outputs to take actions that move money or reach other people without your approval**, except as you configure in your own automation settings.
- Our staff do not routinely read your conversations or data. Access is limited to authorised team members for support (with your permission), security, or legal obligations.

## 6. Google user data

The use of information received from Google Workspace scopes will adhere to the [Google User Data Policy](https://developers.google.com/workspace/workspace-api-user-data-developer-policy), including the Limited Use requirements. Qyzen AI's use and transfer to any other app of information received from Google APIs will adhere to the [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy), including the Limited Use requirements.

- **What we access:** Gmail message metadata and snippets, attachments of recent messages, permission to send email as you; Google Calendar events; spreadsheets the app creates (Google Sheets / Drive file).
- **Why:** only to provide features you use: finding bills in your inbox, sending emails and reminders you approve, scheduling, and creating spreadsheets.
- **Gmail data is sent to our AI provider only to answer your requests (a user-facing feature).** We do not use Gmail data to develop, improve or train generalized AI or machine-learning models, and we do not allow our provider to.
- We do not sell Gmail data and do not use it for advertising. Humans do not read it unless you ask us to, it is needed for security or abuse, or the law requires it.
- Email to anyone other than you is sent only after your approval, or under a setting you turn on yourself.
- **Disconnect** at any time in the app, or at https://myaccount.google.com/permissions. Disconnecting deletes the stored credential.

## 7. Plaid and other connections

When you connect a bank or investment account we use **Plaid**. Plaid collects your credentials and data under [Plaid's End User Privacy Policy](https://plaid.com/legal/#end-user-privacy-policy). Qyzen AI never sees your bank login. You can disconnect in the app; we revoke the connection and delete our stored credential. You can also manage connections through Plaid.

QuickBooks (Intuit), Xero, Square, Shopify, Wix, Alpaca, Coinbase and Binance connections work the same way: **you** authorise them, we store the access credential encrypted, and **disconnecting deletes the credential** (and revokes it at the provider where we can). Those providers' own privacy policies apply to what they hold.

## 8. Who we share information with

**We do not sell your information.** We share it only with:

| Service provider | Purpose |
|---|---|
| Supabase | Database and file storage (AWS, US West) |
| Railway | Application hosting, cache, logs (United States, US West) |
| Netlify | Hosting for the qyzenai.com website, and the beta-list form there. It sees visitors' IP addresses and browser details as part of serving the site |
| Anthropic | AI assistant (section 5) |
| Google (Gmail, Calendar, Sheets) | The Google services you connect |
| ElevenLabs | Voice |
| Voyage AI | Past-conversation search |
| Tavily | Web search |
| Plaid, Intuit (QuickBooks), Xero, Square, Shopify, Wix, Alpaca, Coinbase, Binance | The connections you make |
| Stripe | Billing, when paid plans are available |
| Expo, Apple (APNs), Google (FCM) | App updates and push notifications. Notification text can include vendor names and amounts |
| Frankfurter (ECB rates), irs.gov (mileage rates) | Public data only; no personal information is sent |

We may also disclose information if the law requires it, to protect rights and safety, or in a merger or sale of the business (with notice).

## 9. Security

We use: encrypted connections (HTTPS, and encrypted connections to our database); one-way hashed passwords; credentials for connected services encrypted by the application before storage; hashed, revocable session tokens; optional two-step verification; optional biometric app lock (Face ID or fingerprint; biometric data never leaves your device); a password re-entry for sensitive actions; per-user access checks on every request; row-level security and a restricted database role; sign-in rate limits; and an audit log.

No system is perfectly secure. If a breach affects your data we will tell you and the authorities as the law requires. Report vulnerabilities to **security@qyzenai.com**.

## 10. Keeping and deleting your data

You can, in the app: **export your data** (a zip of JSON files, after password confirmation); **delete a conversation** (with its attachments and search vectors); **delete a scan**; **disconnect** any connection; and **delete your account**.

**Deleting your account** ends your connections (and tells you about any we could not revoke), deletes your files and database records in one step, checks that no record naming you remains, and leaves a single anonymous entry (a short hash and a time). It is permanent, apart from copies that can remain in our database backups until they age out (see the table below).

| Data | Kept |
|---|---|
| Account, chats, scans, bank and accounting copies, tags, budgets, notes | Until you delete them or your account |
| Bank transactions after disconnecting | Kept unless you tick "also delete the imported transactions"; removed on account deletion |
| Audit log | 730 days |
| Usage events / crash reports | 400 days / 90 days |
| Notifications / finished suggestions / resolved reconciliation items | 180 / 90 / 180 days |
| Sign-in sessions | Up to 30 days |
| Website beta list (your email address) | Until your invite is sent and you have accepted it, or until you ask us to remove you |
| Short-lived caches (for example Xero reports) | Minutes to hours |
| Server logs (requests, jobs and errors; they record the kind of action, not what you typed into it) | Available to us for about 7 days; not copied to other services |
| Backups | Encrypted database backups. We take a backup before major changes, and we are moving to a database plan with automatic daily backups, which will be kept for 7 days. Data you delete can remain in a backup until the backup is deleted or ages out. Uploaded files (attachments, scans, receipts) are not part of those backups |

Our service providers keep data under their own terms. For example, Anthropic states that it does not retain prompts and responses by default for the models we use, deletes API data within 30 days where it does keep it, and may keep content longer only if its safety systems flag it or the law requires. Profile photos and report logos are stored in a public file store under a random path.

## 11. Your choices and rights

**In the app** you can access and export your data, correct it, delete it, switch off learning, and control notifications and digests.

**Your rights, wherever you live.** Several US states give their residents rights over personal information. We offer these rights to everyone who uses Qyzen AI, whether or not your state's law applies to us:

- **Know and access** what personal information we hold about you, where it came from, and who we share it with (Sections 3 and 8 list these).
- **Correct** information that is wrong.
- **Delete** your information (Section 10 explains what can remain in backups or be kept because the law requires it).
- **Export** it in a portable format.
- **Opt out** of the sale or sharing of your information, targeted advertising, and automated decisions that have legal or similarly significant effects on you. We do none of these, so there is nothing to opt out of.
- **Limit the use of sensitive information.** We use sensitive information, such as financial account details, only to provide Qyzen AI to you, keep it secure, and meet legal duties.
- **Not be treated worse** for using any of these rights.

**How to use a right.** Use the app, or email **privacy@qyzenai.com**. We may need to confirm it is you, and we will ask only for what we need. An authorised agent can make a request for you with your written permission. We reply within 45 days; if we need more time we may extend once by up to 45 days and will tell you why.

**If we say no.** You can appeal by replying to our answer, or by emailing **privacy@qyzenai.com** with "Appeal" in the subject. We answer appeals within 45 days. If we still decline, we will tell you how to contact your state attorney general or consumer protection office.

## 12. Where data is processed

Our servers and most providers are in the United States. If you use Qyzen AI from elsewhere, your information is transferred to the United States.

## 13. Cookies and similar technologies

Our website pages do not use cookies, analytics or advertising trackers. The sign-in and account pages may use strictly necessary cookies or browser storage to keep you signed in and protect your session. The website stores your light or dark theme choice in your browser's local storage on your own device; it is not sent to us. The website's fonts are served from our own domain, not from a font service. The mobile app contains no advertising or analytics SDKs. **Do Not Track and Global Privacy Control:** our website does not track you across other sites, so it treats every visitor the same whether or not your browser sends a Do Not Track or Global Privacy Control signal, and no third party collects information about you through our website for tracking or advertising. If we add analytics or other non-essential cookies, we will update this policy and ask for your consent where the law requires it.

## 14. Changes

We will post changes here with a new version and date. For material changes during the beta we will ask you to accept again in the app (we record the version you accepted, the time, your IP address and device).

## 15. Contact

Qyzen AI LLC · privacy@qyzenai.com · 30 N Gould St Ste R, Sheridan, WY 82801
