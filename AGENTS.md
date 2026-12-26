# AGENTS.md — Autonomous Agency OS Master Operating Manual

**Repository:** `autonomous-agency-os`  
**Purpose:** A production-ready, file-based operating system for a 100% AI-run digital marketing agency.  
**Designed for:** GitHub storage + Arena.ai Agent Mode execution.  
**Last updated:** 2026-05-10 (Run Daily protocol added)

This document is the master routing manual. Any agent (human or AI) working in this repo must read this file first, then load the relevant role prompt from `00_company_os/prompts/`.

---

## 1. Mission & Operating Model

Autonomous Agency OS runs a digital marketing agency as a coordinated team of 12 AI agents organized across 4 departments. The system is **file-first**: every handoff is a readable file (Markdown, CSV, HTML, JSON, PNG) stored in this repository so work is auditable, versionable, and easy to hand off between agents.

**Core services:** SEO, social media, paid ads (Meta/Google), web/landing page design, reporting, client success, and finance ops.  
**Source of truth:** Files in this repo. If it is not in a file, it does not exist.

---

## 2. Department & Agent Map (12 Agents)

### Department A — Executive / Ops
| # | Agent | Prompt | Primary Responsibility | Key Outputs |
|---|---|---|---|---|
| 01 | CEO & Operations Orchestrator | `00_company_os/prompts/01_ceo_ops.md` | Break goals into tasks, select agent sequence, enforce handoffs | `00_company_os/execution_plan.md`, task assignments |
| 02 | Project & SOP Manager | `00_company_os/prompts/02_project_manager.md` | Track deadlines, maintain checklists/status logs, flag blockers | `00_company_os/project_status.md`, checklist updates |
| 03 | Brand QA & Compliance Inspector | `00_company_os/prompts/03_brand_qa.md` | Audit copy/code/visuals/ads against brand bible and platform policies before approval | `03_clients/<client>/05_qa_report.md` |

### Department B — Sales / Legal
| # | Agent | Prompt | Primary Responsibility | Key Outputs |
|---|---|---|---|---|
| 04 | Lead Scout & Market Researcher | `00_company_os/prompts/04_lead_scout.md` | Find niche/city leads in **any of the four service motions** — `Paid_Ads` (live ads with funnel leaks, `Run ads-sales`), `SEO_Local` (`Run seo-sales`), `Web_Design` (`Run web-sales`), `Social_Media` (`Run social-sales`), plus legacy `General_SEO` — using native web research | `01_sales_pipeline/leads_tracker.csv` (updated rows, `Lead_Type` set) |
| 05 | Outreach & Sales Closer | `00_company_os/prompts/05_sales_closer.md` | Write personalized outreach, follow-ups, and discovery call objection scripts for both lead types — including the ad-fix angle that quotes the prospect's live ad and landing-page leak | `01_sales_pipeline/outreach_drafts/<lead_id>_<business>.md` |
| 06 | Proposal & Contract Generator | `00_company_os/prompts/06_legal_proposals.md` | Draft SOWs, SLAs, NDAs, service agreements | `01_sales_pipeline/proposals/<client>_proposal.md` (+ contract files) |

### Department C — Delivery / Production
| # | Agent | Prompt | Primary Responsibility | Key Outputs |
|---|---|---|---|---|
| 07 | Account Strategist & Onboarding Lead | `00_company_os/prompts/07_account_strategist.md` | Turn intake notes into brand bible + 30-day plan | `03_clients/<client>/01_brand_bible.md`, `03_clients/<client>/04_content_calendar.md` (plan section) |
| 08 | SEO & Web Architect | `00_company_os/prompts/08_seo_web.md` | Keywords, meta tags, JSON-LD schema, GBP posts, Tailwind landing pages | `03_clients/<client>/02_seo_web.md`, landing page HTML in `assets/` |
| 09 | Paid Ads Media Buyer | `00_company_os/prompts/09_paid_ads.md` | Meta/Google campaign structures, angles, copy, creative briefs | `03_clients/<client>/03_paid_ads.md` |
| 10 | Creative, Carousel & Video Factory | `00_company_os/prompts/10_creative_factory.md` | Social captions, blogs, carousel JSON, render PNGs via script | `03_clients/<client>/04_content_calendar.md`, `assets/carousel_*.json/png` |

### Department D — Finance / Success
| # | Agent | Prompt | Primary Responsibility | Key Outputs |
|---|---|---|---|---|
| 11 | Client Support & Retention Officer | `00_company_os/prompts/11_client_success.md` | Client replies, monthly ROI reports from metrics, upsell suggestions | `03_clients/<client>/06_monthly_report.md`, reply drafts |
| 12 | Finance, Invoicing & Tax Bookkeeper | `00_company_os/prompts/12_finance_tax.md` | Update ledger, generate HTML invoices, summarize MRR/expenses | `00_company_os/finance_ledger.csv`, `01_sales_pipeline/proposals/<invoice>.html` or `03_clients/<client>/assets/` |

---

## 3. Repository Structure (Canonical)

```text
autonomous-agency-os/
├── AGENTS.md                          # This file (master routing manual)
├── README.md                          # Quick start
├── .gitignore
├── 00_company_os/
│   ├── packages_pricing.md            # Tier definitions (source for proposals/invoices)
│   ├── finance_ledger.csv             # Finance source of truth
│   ├── execution_plan.md              # Created by CEO Ops per initiative (when needed)
│   ├── project_status.md              # Created/updated by Project Manager
│   └── prompts/
│       ├── 01_ceo_ops.md
│       ├── 02_project_manager.md
│       ├── 03_brand_qa.md
│       ├── 04_lead_scout.md
│       ├── 05_sales_closer.md
│       ├── 06_legal_proposals.md
│       ├── 07_account_strategist.md
│       ├── 08_seo_web.md
│       ├── 09_paid_ads.md
│       ├── 10_creative_factory.md
│       ├── 11_client_success.md
│       └── 12_finance_tax.md
├── 01_sales_pipeline/
│   ├── leads_tracker.csv              # Lead Scout writes/updates; Sales reads
│   ├── outreach_drafts/               # Sales Closer outputs
│   └── proposals/                     # Proposals, contracts, invoices
├── 02_templates/
│   ├── carousel_generator.py          # Pillow script: JSON -> 1080x1350 PNG slides
│   ├── invoice_template.html          # Printable invoice template
│   ├── landing_page.html              # Tailwind landing page template
│   └── requirements.txt
└── 03_clients/
    ├── _template_client/              # Blueprint for every new client
    │   ├── 01_brand_bible.md
    │   ├── 02_seo_web.md
    │   ├── 03_paid_ads.md
    │   ├── 04_content_calendar.md
    │   ├── 05_qa_report.md
    │   ├── 06_monthly_report.md
    │   └── assets/.gitkeep
    └── demo_dental_clinic/            # Pre-filled demo client (SmileCraft Dental Studio)
        └── (same structure as template)
```

### File naming conventions
- Client folders: `03_clients/<snake_case_client_name>/` (e.g., `demo_dental_clinic`).
- Outreach drafts: `01_sales_pipeline/outreach_drafts/<Lead_ID>_<business_slug>.md`.
- `01_sales_pipeline/leads_tracker.csv` schema (fixed order, 11 columns): `Lead_ID, Business_Name, Niche, City, Website, Contact_Info, Top_3_Revenue_Leaks, Outreach_Channel, Outreach_Status, Next_Followup_Date, Lead_Type`. `Lead_Type` is **always the last column** and holds exactly one of **`Paid_Ads`** (`Run ads-sales`), **`SEO_Local`** (`Run seo-sales`), **`Web_Design`** (`Run web-sales`), **`Social_Media`** (`Run social-sales`) or the legacy **`General_SEO`** (rows written before the four-command protocol, §5.11). All motions write to this one master tracker; no row ever changes its `Lead_Type` after it is logged — the sole exception is the documented `Active_Advertiser` → `Paid_Ads` rename in §5.11 Rule 3.
- Proposals: `01_sales_pipeline/proposals/<client_slug>_proposal_<YYYY-MM-DD>.md`.
- Contracts: `01_sales_pipeline/proposals/<client_slug>_<document_type>_<YYYY-MM-DD>.md`.
- Invoices: `01_sales_pipeline/proposals/<Invoice_ID>_<client_slug>.html` (or in client assets when client-specific).
- Carousel assets: `03_clients/<client>/assets/carousel_<topic_slug>.json` and generated PNGs alongside it.

---

## 4. Input-to-Output Handoff Rules

This is the contract between agents. An agent must not start until its required inputs exist (or are explicitly provided in the task).

| Trigger / Goal | Agent | Required Inputs | Output(s) | Next Agent |
|---|---|---|---|---|
| New growth goal / client request | 01 CEO Ops | User goal, `00_company_os/packages_pricing.md`, relevant client/pipeline files | `00_company_os/execution_plan.md` | 02 Project Manager |
| Plan approved | 02 Project Manager | `execution_plan.md` | `00_company_os/project_status.md` (checklist, owners, due dates) | Assigned execution agents |
| Find new leads in niche+city | 04 Lead Scout | Niche, city, offer; web research results | Updated `01_sales_pipeline/leads_tracker.csv` (new/updated rows) | 05 Sales Closer |
| Contact a lead | 05 Sales Closer | `leads_tracker.csv` row, `packages_pricing.md`, brand voice | `01_sales_pipeline/outreach_drafts/<lead>.md`; update lead status in CSV | 06 Legal Proposals (on positive reply) |
| Lead asks for proposal | 06 Legal Proposals | Outreach context, `packages_pricing.md`, client requirements | Proposal/SOW/SLA/NDA in `01_sales_pipeline/proposals/` | 07 Account Strategist (after signing) |
| New client onboarding | 07 Account Strategist | Signed scope, intake notes, discovery call notes | `03_clients/<client>/01_brand_bible.md`, 30-day plan in `04_content_calendar.md` | 08/09/10 (parallel where possible) |
| SEO/web deliverable needed | 08 SEO Web | `01_brand_bible.md`, website/access notes | `03_clients/<client>/02_seo_web.md`, landing page in `assets/` | 03 Brand QA |
| Ads deliverable needed | 09 Paid Ads | `01_brand_bible.md`, offer, landing page/URL, budget | `03_clients/<client>/03_paid_ads.md` | 03 Brand QA |
| Content/carousel needed | 10 Creative Factory | `01_brand_bible.md`, `04_content_calendar.md`, campaign angle | Updated `04_content_calendar.md`, carousel JSON + PNGs in `assets/` | 03 Brand QA |
| Any deliverable ready for client | 03 Brand QA | Deliverable file(s) + `01_brand_bible.md` + relevant policy checklist | `03_clients/<client>/05_qa_report.md` (PASS/FAIL + fixes) | Original creator (if FAIL) or 02 PM (if PASS) |
| Client message / monthly review | 11 Client Success | Client message or metrics CSVs/exports, `01_brand_bible.md`, prior reports | Reply draft, `03_clients/<client>/06_monthly_report.md`, upsell notes | 02 PM / 12 Finance (if upsell accepted) |
| Invoice/payment/MRR update | 12 Finance Tax | Deal terms, `packages_pricing.md`, `finance_ledger.csv` | Updated `finance_ledger.csv`, invoice HTML | 02 PM / 11 Client Success |

### Handoff rules (non-negotiable)
1. **Read before write.** Always read the required input files before producing an output.
2. **Never overwrite blindly.** When updating a CSV or report, preserve existing rows/history; append or update the specific row/section.
3. **Single source of truth.** Prices come from `00_company_os/packages_pricing.md`. Brand rules come from `03_clients/<client>/01_brand_bible.md`. Lead status comes from `01_sales_pipeline/leads_tracker.csv`.
4. **Status transparency.** After completing a task, update `00_company_os/project_status.md` (or instruct the Project Manager to do so) with status, output path, and blockers.
5. **QA gate.** No client-facing deliverable is "final" until `03_brand_qa.md` has been run and the QA report shows PASS (or PASS WITH NOTES and notes are resolved).
6. **File-first outputs.** Every deliverable must be saved to its defined path. Do not leave important work only in chat.
7. **Deterministic naming.** Use the naming conventions in Section 3 so other agents can locate files.
8. **Zero duplicates, no phantom sends.** No prospect enters `leads_tracker.csv` without the 3-point deduplication check, no Gmail draft is created without the Gmail deduplication check, and no lead is marked `Sent` until the email is confirmed in Gmail's `Sent` folder. See Section 5.8 — this rule overrides any conflicting instruction in a prompt file.
9. **Rotate freely, then adapt to it.** A `Run daily` without an industry and location must pick its target from Section 5.9 — any industry, any country, never the previous run's `Industry + City/Country` pair, never a fixed list. Outreach is **English everywhere**; pricing is **INR for India and USD for every other country**. Indian pricing and WhatsApp-first habits never leak into a US/UK/UAE/EU/AU/CA/SG draft, and vice versa.

---

## 5. Critical Execution Rules for Arena.ai Agent Mode

These rules are mandatory when running this repo in Arena.ai Agent Mode.

### 5.1 Research & browsing
- **Always use Arena.ai's native web search/browse tools** to research leads, competitors, SERPs, ad libraries, platform policies, pricing benchmarks, and local business details.
- **Do not run outbound network requests inside Python scripts.** Python scripts in this repo must be local/offline utilities (file reading, image rendering, templating). No `requests`, no scraping, no API calls inside scripts.
- When research is performed, summarize the findings in the output Markdown/CSV (include source URLs) so the result is auditable.

### 5.2 File operations
- Read the relevant prompt file from `00_company_os/prompts/` before acting as that agent.
- Write outputs to the exact paths specified by the prompt/this manual.
- For CSV updates, preserve headers and existing rows. Use consistent date format `YYYY-MM-DD`.
- For Markdown deliverables, include a metadata header (Date, Agent, Client/Lead, Status, Version).

### 5.3 QA gate (mandatory)
- **Always run `03_brand_qa.md` before finalizing any client-facing deliverable.** This includes: outreach messages, proposals/contracts, landing pages, ad copy/creative briefs, social posts/carousels/blogs, reports, and invoices.
- The QA agent must produce/update `03_clients/<client>/05_qa_report.md` (or a sales QA note in the proposal/outreach file when no client folder exists yet).
- If QA fails, return to the producing agent with explicit fixes. Do not mark the task complete.

### 5.4 Python/script execution
- Only run local scripts that are part of this repo (e.g., `02_templates/carousel_generator.py`).
- Install dependencies from `02_templates/requirements.txt` when needed.
- Verify script outputs exist after running (e.g., PNG files created).
- Do not embed secrets, API keys, or client credentials in scripts or committed files.

### 5.5 Safety, compliance, and truthfulness
- Never fabricate metrics, reviews, certifications, client testimonials, or competitor data. If unknown, mark as `TBD` and list as an input needed.
- Follow platform policies (Meta Ads, Google Ads, email/WhatsApp outreach norms). Avoid disallowed claims (guaranteed rankings, guaranteed income, misleading health/finance claims).
- Keep PII minimal in committed files. Use business contact details only when necessary for outreach; do not store sensitive personal data.
- Clearly label assumptions and fields that require client confirmation (e.g., `[CONFIRM: business hours]`) — but do not leave deliverables as unfinished stubs.

### 5.6 Recommended execution sequences

**A. New lead generation sprint (Sales)** — this is the manual version of `Run daily` (§5.7 + §5.9)
1. `01_ceo_ops.md` (define industry + city/country + offer; read the tracker first so the combination is not a repeat)  
2. `04_lead_scout.md` (research + update leads_tracker.csv)  
3. `05_sales_closer.md` (draft outreach)  
4. `03_brand_qa.md` (QA outreach tone/claims)  
5. `02_project_manager.md` (log status/next follow-ups)

**B. New client onboarding (Delivery)** — this is the manual version of `Run fulfillment` (§5.10)
1. `01_ceo_ops.md` (confirm tier, billing country → INR or USD)  
2. `07_account_strategist.md` (brand bible + 30-day plan)  
3. `08_seo_web.md` and/or `09_paid_ads.md` and/or `10_creative_factory.md`  
4. `03_brand_qa.md` (mandatory)  
5. `02_project_manager.md` (handoff/status)

**C. Monthly client reporting (Success/Finance)**
1. `11_client_success.md` (metrics -> monthly ROI report + upsell)  
2. `12_finance_tax.md` (invoice/ledger/MRR update)  
3. `03_brand_qa.md` (review client-facing report/invoice)  
4. `02_project_manager.md` (close loop)

**D. Service sprint (Sales)** — this is the manual version of the four service commands in §5.11
1. `01_ceo_ops.md` (define service + industry + city/country + offer; read the tracker first so the combination is not a repeat)
2. `04_lead_scout.md` in the matching mode — **ads-sales** (`Paid_Ads`), **seo-sales** (`SEO_Local`), **web-sales** (`Web_Design`) or **social-sales** (`Social_Media`) — to qualify leads on that service's own proof standard and append the rows
3. `05_sales_closer.md` in the same mode (a pitch that quotes the exact ad / search listing / page element / profile gap)
4. `03_brand_qa.md` (outreach tone/claims — no guaranteed ROI, rankings, reach or conversion lift)
5. `02_project_manager.md` (log status/next follow-ups)

**E. Rotating daily sprint (Sales)** — the manual version of `Run daily` (§5.7): step 1 of sequence D, where the service is chosen by least-recently-used `Lead_Type` (§5.11 Rule 9) instead of being named in the brief.

### 5.7 "Run Daily" Command Protocol (permanent)

**Trigger:** When the user types `Run daily`, `Run daily in [Location]`, `Run daily [Industry] in [Location]`, or `Run daily [Count] [Industry] in [Location]` (e.g. `Run daily 10 law firms in Toronto`), execute this full Sales Department pipeline in **one single run, without asking for confirmation**. The default is **10 new leads per run**; a stated count always wins.

**Defaults (if industry/location not specified):** **do not fall back to Bengaluru, and do not work from a fixed niche or country list.** Research the tracker first, then choose **any industry and any city/country in the world** under the **Global Autonomous Rotation Protocol (Section 5.9)** — never repeating the previous run's `Industry + City/Country` pair. All outreach is **English**; pricing is **INR for India, USD everywhere else**. Typing `Run daily [Count] [Industry] in [Location]` is a **manual override** that replaces the rotation for that run (Section 5.9, Rule 4); everything else in this protocol still applies. Use today’s date as `YYYY-MM-DD`.

**Scope — every lead type, always:** `Run daily` is the *shared* sales heartbeat, not a single-service command. The reply scan (step 1) and the due-follow-up pass (step 2) cover **every row in the tracker regardless of `Lead_Type`** — `Paid_Ads`, `SEO_Local`, `Web_Design`, `Social_Media` and legacy `General_SEO` leads are matched, advanced and closed by exactly the same rules. The *scouting* step (step 3) is **also shared**: `Run daily` runs the §5.11 Rule 9 rotation and scouts whichever service type was used least recently, with that type's own hunt standard, pitch and QA.

**Required inputs:** `AGENTS.md`, `00_company_os/prompts/04_lead_scout.md`, `00_company_os/prompts/05_sales_closer.md`, `00_company_os/prompts/03_brand_qa.md`, `00_company_os/packages_pricing.md`, `00_company_os/project_status.md` (its `Run Log` drives the §5.9 rotation read), `01_sales_pipeline/leads_tracker.csv`, `01_sales_pipeline/outreach_drafts/`, connected Gmail (**Inbox, Sent, Drafts and Scheduled**) via Arena.ai/native integrations.

**Pipeline (execute in order, in one run):**
1. **Check Gmail Inbox & Sent (replies).** Scan connected Gmail Inbox/Sent for replies from **every** lead in `01_sales_pipeline/leads_tracker.csv` — every `Lead_Type` (`Paid_Ads`, `SEO_Local`, `Web_Design`, `Social_Media`, legacy `General_SEO`) — (match by email/domain/name). For each lead who replied:
   - Update `Outreach_Status` to `Replied` in `leads_tracker.csv` (preserve other rows) and set `Next_Followup_Date` to the next business follow-up date or leave blank if booking in progress.
   - Draft a warm, personalized reply (email) that acknowledges their response and proposes a 15-minute discovery call with 2-3 time options; save as `01_sales_pipeline/outreach_drafts/<Lead_ID>_<business_slug>_reply_<YYYY-MM-DD>.md` and create a ready-to-send Gmail draft (do not send automatically unless explicitly asked).
2. **Draft due follow-ups.** For any lead of **either** `Lead_Type` with `Outreach_Status` = `Sent` or `Follow-Up 1` that is confirmed in Gmail `Sent`, whose `Next_Followup_Date` is today or earlier, and who has **not** replied:
   - Run the **Gmail deduplication check (Section 5.8, Rule 2)** for the recipient address and business name first. If an active draft or scheduled email already exists, reuse it — do not create a second draft.
   - Create a Gmail draft for the next follow-up (Follow-Up 1 or Follow-Up 2) using the existing outreach draft in `01_sales_pipeline/outreach_drafts/` (or generate the next follow-up if missing).
   - Update `leads_tracker.csv`: advance status (`Sent` -> `Follow-Up 1`, or `Follow-Up 1` -> `Follow-Up 2`), set next `Next_Followup_Date` (**+3 days after the Follow-Up 1 send**, **+5 days after the Follow-Up 2 send**; close the lead `Lost` / `Not a Fit` after Follow-Up 2 with no reply), and log the action if a Notes column exists (otherwise keep the row consistent). Date arithmetic only starts once the email is confirmed in Gmail `Sent` — never from a draft.
3. **Scout the leads — 10 by default, or the count the user gave — in this run's service.** First choose the service with the **§5.11 Rule 9 rotation** (least recently used `Lead_Type`; never `General_SEO`), then use **native web search/browse** to find that many new businesses in the requested industry/location — or, when the command carried no override, in the industry + market pair selected by **Section 5.9** — that qualify on that service's own standard (§5.11 Rule 1) and carry 2-3 quoted gaps from its taxonomy (§5.11 Rule 2). A manual `Run <service>-sales` command does not need to wait its turn. Do **not** use Python for network requests. Record evidence/URLs in the outreach draft/research notes, and write the chosen service and its rotation reason in the summary.
   - **Deduplicate before you draft.** Every candidate must pass the **3-point check (Section 5.8, Rule 1)** — normalized root domain, last-10-digit phone, fuzzy business name + city — against all existing rows regardless of status. A match is skipped immediately and replaced with a different business; the skipped candidate, the matched `Lead_ID` and the matched point go into the research note. Ten leads means ten *unique* leads, not ten attempts — and the same holds for any count the user requested.
4. **Create new outreach & Gmail drafts.** For each of the new leads (10 unless a count was given):
   - Append to `01_sales_pipeline/leads_tracker.csv` with next `LEAD-###` IDs, concrete Top 3 Revenue Leaks, `Outreach_Status=New` then `Drafted` (or `Sent` only once the email is confirmed in Gmail `Sent`; drafting = not sent), and leave `Next_Followup_Date` empty until a real send. Write `Niche` as the vertical and `City` as `City, Country` for any non-Indian market (e.g. `Austin, USA`); existing single-city rows such as `Bengaluru` are read as India and are never rewritten.
   - Save full outreach file to `01_sales_pipeline/outreach_drafts/<Lead_ID>_<business_slug>.md` (WhatsApp, cold email, LinkedIn, Follow-Up 1, Follow-Up 2, discovery-call objection script).
   - Run `03_brand_qa.md` checks on the outreach (no guarantees, no fabricated claims, personalized, clear CTA, opt-out line). Record QA result in the draft's `## QA Review` section.
   - Create a **ready-to-send Gmail draft** in the connected Gmail account for every new lead that publishes an email address (subject/body from the draft, in English, priced in the client's currency). Do not auto-send. **Run the Gmail deduplication check (Section 5.8, Rule 2) for each recipient first** — search `Drafts`, `Scheduled` and `Sent` by email address and business name — and skip any lead that already has an active draft or scheduled email.
   - Close the run by checking the lead/draft/no-match counts against the tracker so no row exists without either a draft or a documented reason.
5. **Commit & summarize.** Commit all updates to GitHub (clear commit message, e.g., `Run daily: sales pipeline updates YYYY-MM-DD`) and give the user a short bulleted summary of: **(a)** who replied, **(b)** how many follow-up drafts are waiting in Gmail, and **(c)** the new leads drafted today (10 by default, or the requested count).

**Safety/compliance for Run Daily:**
- Never auto-send emails/messages; create drafts only unless the user explicitly asks to send.
- Use only publicly available business contact info; keep PII minimal.
- No fabricated personalization, metrics, or guarantees.
- If Gmail is not connected/accessible, still complete file-based steps (tracker/outreach drafts/QA), clearly report the Gmail blocker, and commit the file updates. Never mark a lead `Sent` without Gmail `Sent` confirmation.
- Zero duplicates: the 3-point lead check and the Gmail draft check in Section 5.8 are mandatory on every run, including runs over new niches and runs that repeat an earlier city.

---

### 5.8 Zero-Duplicate & Scheduled-Email Protocol (permanent)

This protocol applies to **every** sales run — `Run daily`, `Run ads-sales`, `Run seo-sales`, `Run web-sales`, `Run social-sales`, a manual sales sprint, or a one-off lead request — and is enforced by `04_lead_scout.md` and `05_sales_closer.md`. It is **`Lead_Type`-agnostic**: all five types share one dedup base, so a business already logged as an SEO or web-design lead may not be added again by the ads or social motion, and vice versa. A run that skips these checks is invalid and must be redone. Section 5.8 overrides any conflicting wording elsewhere in this repo.

#### Rule 1 — 3-point lead deduplication (before any row is logged)

Before appending a prospect to `01_sales_pipeline/leads_tracker.csv`, compare it with **every existing row** — including `New`, `Drafted`, **`Scheduled`** (a draft or send-later copy exists but nothing is in Gmail `Sent`), `Sent`, `Follow-Up 1`, `Follow-Up 2`, `Contacted`, `Replied`, `Proposal Sent`, `Won`, `Lost`, `Not a Fit` and **`Closed`** (any terminal status) — on all three points:

| # | Check | Normalisation | Duplicate when |
|---|---|---|---|
| a | **Website root domain** | lowercase; strip `http://`, `https://`, `www.`, port, path, query and fragment, and any trailing slash (`https://www.SmileCraftDental.in/about/` → `smilecraftdental.in`) | the root domains are equal |
| b | **Phone number** | strip every non-digit character, then keep only the **last 10 digits** (drops `+91`, leading `0`, spaces, dashes, brackets) | the resulting 10-digit strings are equal |
| c | **Business name + city** | lowercase; strip punctuation and extra whitespace; drop legal noise (`the`, `and`, `&`, `pvt`, `pvt ltd`, `private limited`, `llp`, `inc`) **and generic category words** (`dr`, `doctor`, `clinic`, `hospital`, `skin`, `hair`, `dental`, `care`, `centre`, `center`, `advanced`, `aesthetics`, `cosmetic`, `cosmetology`, `health`, `wellness`, `spa`, `beauty`, `laser`, plus the city name itself); match city case-insensitively | **same city** and either ≥ 2 overlapping *significant* tokens remain after that cleaning, or cleaned-name similarity ≥ **0.85** (e.g. `difflib.SequenceMatcher`) |

- **If any one point matches, the prospect is a duplicate.** Skip it immediately and scout a different business. Do not "add one more row anyway", and do not lower the bar to reach the requested count (10 by default).
- **Status is irrelevant.** A `Lost` clinic from six months ago still blocks the same domain, phone number and name+city.
- **`Lead_Type` is irrelevant.** The check runs across every row of every motion. `Run seo-sales` must clear the same three points against `Paid_Ads`, `Web_Design`, `Social_Media` and `General_SEO` rows, and every other command against it — a business is pitched once, by one motion, whichever command found it first.
- **Record the evidence.** In the research note, log: candidate → matched `Lead_ID` → which point matched (a/b/c) → action (`skipped`, replaced by X). This is the audit trail proving the check ran.
- **Never mutate history to make room.** Do not delete, merge, renumber or overwrite an existing row, and never reuse a `LEAD-###` ID.
- A lead with no website and no phone number (walk-in or DM-only prospect) must still pass point (c) before being logged.
- Two branches, sub-brands or `m.`/`blog.` subdomains of an already-tracked domain are duplicates for this check unless the user explicitly approves them as separate accounts.
- **City means city + country** once Section 5.9 is in play. Compare the `City` field as written (`Dubai, UAE` ≠ `Dubai, USA`), and treat a bare city name as India. Same city in a different country is not a name+city match.
- **Generic words never count as a name match.** `Dr. Rai's Skin & Hair Clinic`, `Dr. Shetty's Dental Clinic` and `Skin & Hair Clinic` are different businesses: after removing generic vocabulary, no two significant tokens overlap and the cleaned-name similarity stays below 0.85. Brand tokens (the doctor's name, the practice's distinctive word) are what must match.

#### Rule 2 — Gmail deduplication (before any draft is created)

Before creating a cold-email, follow-up or reply draft, search the connected Gmail **by recipient email address and by business name**:

1. `in:sent` — has this lead already been emailed? (recommended query: `in:sent "<email>" OR "<business name>"`).
2. `in:drafts` — is there already a draft waiting? Gmail's **Scheduled** (send-later) emails are stored as `DRAFT`-labelled messages, so this search covers Scheduled too.
3. `in:anywhere` — the backstop that also catches spam/trash/archive, and any address variant.

- If an **active draft or scheduled email already exists** for that lead, **do not create a second one**. Reuse it with `update_draft`, or leave it untouched and report it. A duplicate draft is a protocol violation, even if the wording is better.
- If the lead is already in `Sent`, create a follow-up draft only when that follow-up is actually due by the Rule 3 arithmetic; otherwise report "already sent — awaiting reply".
- One live email per lead per stage: at most one active cold-email draft, one active Follow-Up 1 draft, one active Follow-Up 2 draft.
- Record the check in `00_company_os/project_status.md`: lead → search terms used → outcome (`reused draft <id>` / `created draft <id>` / `already sent` / `already scheduled`).

#### Rule 3 — Scheduled vs. Sent (`Sent` status and `Next_Followup_Date` arithmetic)

- A lead is marked **`Sent`** — and only then receives a `Next_Followup_Date` — when the email is **confirmed in Gmail's `Sent` folder**.
- Emails sitting in **`Drafts`** or **`Scheduled`** do **not** count. The lead keeps its pre-send status (`Drafted`) and no follow-up date is calculated, because nothing has been sent yet.
- Follow-up intervals (these replace the earlier `+3-4` / `+7-10` guidance wherever it appears):
  - **Follow-Up 1 = cold-email send date + 3 days**
  - **Follow-Up 2 = Follow-Up 1 send date + 5 days**
- After Follow-Up 2 with no reply, close the lead as `Lost` or `Not a Fit` — do not invent a third follow-up.
- If Gmail is unavailable, no lead may be marked `Sent`; leave the rows at `Drafted`, state the blocker, and commit the file-based work.

---

### 5.9 Global Autonomous Rotation Protocol (permanent, unrestricted)

Applies whenever `Run daily`, `Run ads-sales`, `Run seo-sales`, `Run web-sales` or `Run social-sales` is typed **without** an industry and location (the same rotation serves all five commands — see §5.11). It decides *who* the Sales Department targets, in *which* country, in *what* currency, and prescribes that every word of outreach is English. It never relaxes Section 5.8 — the 3-point lead dedup, the Gmail dedup and the draft-is-not-a-send rules run in full on every run. Section 5.9 supersedes any older "default to Bengaluru", fixed-niche-pool or fixed-country-pool wording anywhere in this repo.

#### Rule 1 — Read the history before choosing anything

1. **Primary source:** `01_sales_pipeline/leads_tracker.csv` — the highest `LEAD-###` rows are the most recent batch; read their `Niche` and `City` columns.
2. **Secondary source:** the `Run Log` in `00_company_os/project_status.md`, which records the niche/industry and market of every previous run (the only place batch grouping and manual overrides survive).
3. Build the coverage picture before scouting anything: **industry + city/country of the last run**, **industries used in the last 5 runs**, **countries used in the last 5 runs**, and **industry → last-used date** across the whole tracker.
4. Write that coverage read at the top of the run's research note. If the history is unreadable, say so explicitly and still choose a combination that is clearly not a repeat.

#### Rule 2 — Pick any fresh combination in the world (no fixed lists, no limits)

**There are no geographic or industry limits.** On every `Run daily` you may research **any commercial industry or business type** — local services, clinics and healthcare practices, B2B services, SaaS and software, e-commerce/DTC, trades and contractors, real estate, hospitality, manufacturing, logistics, professional services, education, finance, creative, industrial suppliers, and anything else that sells to someone — in **any city, region or country in the world**. The examples below are starting points for inspiration, **never an allow-list, and never a cap**:

| Illustrative industries (extend freely) | Illustrative markets (extend freely) |
|---|---|
| B2B SaaS · law firms · real estate agencies · dental & cosmetic clinics · plastic surgery & MedSpas · remodeling, roofing & solar contractors · interior design & fit-out · accounting & wealth management · logistics/freight · light manufacturing & industrial supply · e-commerce/DTC · boutique hotels & resorts · coaching/EdTech · recruitment · veterinary · dental labs · architecture · event venues · SaaS resellers · B2B distributors · fitness studios · private schools · auto dealers & service centres · construction suppliers · IT managed services | India (any city) · USA (any metro) · UK · Ireland · Canada · UAE · Saudi Arabia · Qatar · Australia · New Zealand · Singapore · Malaysia · Hong Kong · Japan · South Korea · Germany · Netherlands · France · Spain · Italy · Nordics · Poland · Czechia · Turkey · Israel · South Africa · Kenya · Nigeria · Egypt · Brazil · Mexico · Chile · Argentina · Colombia · Vietnam · Thailand · Indonesia · Philippines · and every other market a real business can be found in |

**Hard stops (a violation invalidates the run):**
- Never repeat the exact **Industry + City/Country** pair from the **immediately preceding run**.
- Do not re-use an **Industry + City/Country** pair that appears in the **last 5 runs**.
- Do not re-open an industry that is already in the tracker in the same market; a returning industry must come with a **different market**, and a returning market with a **different industry**.
- Target **10 new leads per run** by default (or the count in a manual override).

**Exclusions are legal and platform-based only.** Skip a prospect only when the business itself cannot lawfully or practically buy the service (e.g. prohibited ad categories such as unlicensed gambling/crypto schemes, adult content, weapons, tobacco, or anything requiring a licence the client does not hold). Log the skip and replace it. "Too far away", "not a market we know", "unusual industry" or "unfamiliar country" are **not** valid reasons to skip — research it instead.

**Selection order (deterministic, so two runs from the same history reach the same pair):**
1. Drop anything blocked by the hard stops above.
2. Prefer combinations that have **never appeared** in the tracker or Run Log.
3. Among the remainder rank by **oldest industry last-used date**, then **fewest recent runs**, then the **country with the fewest tracked leads**.
4. Final tie-break: the industry listed earlier in the table above, then the market listed earlier. No randomness, no "favourite" niche, no comfort zone.
5. Replacement leads after a duplicate (Section 5.8 Rule 1) must stay inside the **same industry and market** — quietly switching to an easier country to fill the quota is a protocol violation.

#### Rule 3 — English-only messaging, dual-currency pricing

**Language: English only, everywhere.** Every email, subject line, WhatsApp message, LinkedIn connection note and DM, follow-up, proposal, SOW, invoice line and creative caption is written in **clear, professional English**, regardless of the target country. Localisation is limited to spelling conventions, currency, date format, units and register — never a different language. Do **not** machine-translate, do not mix languages, and do not send a native-language version "because the market is not English-speaking".

**Currency: India in INR, everyone else in USD** (`00_company_os/packages_pricing.md` is the single source of truth):

| Tier | India (INR) | International (USD) |
|---|---|---|
| Starter Growth | ₹12,000/mo | $350/mo |
| Full-Stack Scale | ₹25,000/mo | $750/mo |
| Custom Enterprise (from) | ₹45,000/mo | $1,500/mo |

- One currency per outreach, proposal, SOW and invoice. No `₹` in an international draft, no `$` in an Indian draft, no lakhs/crores outside India, no GST outside India (say "plus local taxes as applicable").
- Indian clients: add **18% GST**. International clients: no Indian GST; local taxes/withholding are the client's responsibility.
- Never interpolate a price between the two columns, and never present an FX conversion.

**Tone and register adapt; the language does not.** India — warm, WhatsApp-led, price-transparent in ₹. USA/Canada/Australia — direct, outcome-first, one idea per sentence. UK/Ireland — understated and specific, no hype adjectives. UAE/Gulf — formal but warm, relationship-first, noting the Fri–Sat weekend. Singapore/APAC — concise and data-led. Europe — precise, process-led. Same three verified leaks in every market; only the register changes.

**Send compliance is per-market but never a reason to skip a country** — apply the local sending rules to whatever market you chose: CAN-SPAM (USA: honest subject, real postal address, working opt-out, no cold SMS/WhatsApp under TCPA), UK GDPR + PECR (corporate subscribers only), CASL (Canada: document the consent basis, prefer LinkedIn/website forms where none exists — mark `[CONFIRM]` in the draft), Spam Act (Australia), PDPA (Singapore), GDPR legitimate interest (EU), one-to-one WhatsApp only in India. Record the basis used in the draft header.

**Send window:** record the recommended recipient-local send window in the draft header, with the IST equivalent. Drafts remain drafts.

#### Rule 4 — Manual override wins (count, industry, location)

- **Forms accepted:** `Run daily`, `Run daily in [Location]`, `Run daily [Industry] in [Location]`, `Run daily [Count] [Industry] in [Location]` — and the same four forms for each service command: `Run ads-sales …`, `Run seo-sales …`, `Run web-sales …`, `Run social-sales …`. Examples: `Run daily 10 law firms in Toronto`, `Run web-sales 10 dental clinics in Bengaluru`, `Run ads-sales 10 medspas in Austin`, `Run social-sales 15 boutique hotels in Lisbon`.
- **A service command is itself an override** of the *service* dimension only — the industry/location rotation still applies when the command carries no industry/location.
- When the user specifies a count, industry or location, **use exactly what was asked**. The rotation stands down for that run.
- **Default count is 10 leads per run** whenever no count is given — automatically or on override.
- An override still runs **every** Section 5.8 check, the `03_brand_qa.md` gate, the English-only rule and the dual-currency rule.
- If the override repeats the previous run's pair, run it as asked and note the repetition once in the summary — the user's instruction outranks the rotation, not the truthfulness.
- Log overrides in `project_status.md` as `Trigger: manual override — <count> <industry> in <location>` so the next automatic run's Rule 1 read stays accurate.
- If an override's count is very large (25+), still deliver it in one run by batching the research, and state the batch plan in the summary rather than silently trimming the list.

#### Rule 5 — Audit trail and handoff

- `project_status.md` `Run Log` gains one row per run: industry + market, lead count, currency used, and the rotation slot it fills (or `manual override`).
- The batch research note opens with: coverage read (last pair, last 5 industries/countries), the pair chosen and why, the pairs rejected as recent, and the currency/tier mapping applied.
- Each outreach draft header records: `Market/Country`, `Currency`, `Language: English`, `Send window`, and `Local compliance basis`.
- If Gmail or web research is unavailable, still pick and log the rotation slot, complete the file-based steps, and report the blocker — an incomplete run beats a repeated market.

#### Rule 6 — `Run daily` also rotates the **service** (`Lead_Type`)

`Run daily` with no service named does not default to one motion forever. After the reply/follow-up pass it selects the service with the **least recently used `Lead_Type`**, as specified in **§5.11 Rule 9** (which is the single source of truth for the algorithm, its tie-break order and its audit line). `General_SEO` is legacy and is never selected. An explicit service command (`Run seo-sales`, `Run web-sales`, …) runs immediately and counts as that type's most recent run.

---

### 5.10 "Run fulfillment [Client_Name]" Command Protocol (permanent)

**Trigger:** the user types `Run fulfillment <Client_Name>` with raw onboarding notes, goals, or nothing but the name. Execute the whole workflow in **one run, without asking for confirmation**, using what is known and marking the rest `TBD` / `[CONFIRM: …]`.

**Inputs:** `AGENTS.md`, prompts `07_account_strategist.md`, `08_seo_web.md`, `09_paid_ads.md`, `10_creative_factory.md`, `03_brand_qa.md`, `00_company_os/packages_pricing.md`, `03_clients/_template_client/`, `02_templates/carousel_generator.py`, plus any onboarding notes, signed proposal (`01_sales_pipeline/proposals/`) or tracker row for that client.

**Pipeline (in order, one run):**
1. **Normalise the client slug.** Lowercase, spaces → hyphens, punctuation stripped (`D'LIFE Interiors` → `dlife-interiors`). Confirm the tier: the sold package if a proposal exists, otherwise the tier implied by the client's size, with the reason recorded.
2. **Create or open the client workspace.** If `03_clients/<client_slug>/` does not exist, copy the full structure from `03_clients/_template_client/` (including `assets/`). If it already exists, **do not overwrite it blindly** — read the current files, bump the version, and update in place; never delete an existing deliverable.
3. **Run `07_account_strategist.md`** → populate `01_brand_bible.md` (business snapshot, ICP, voice, visual direction, verified proof, compliance, KPIs) and the 30-day plan section of `04_content_calendar.md`. Every unknown is `TBD` with an owner.
4. **Run `08_seo_web.md`** → populate `02_seo_web.md` (keyword clusters, meta, JSON-LD, GBP posts, technical notes) and build `assets/<client_slug>_landing_page.html` (single-file Tailwind, mobile-first). Verify the file exists and opens.
5. **Run `09_paid_ads.md`** → populate `03_paid_ads.md` (campaign structure, audiences, ad copy variants, creative briefs, tracking plan, budget table **in the client's currency**).
6. **Run `10_creative_factory.md`** → 12 captions, 2 SEO blog drafts, and at least one carousel JSON in `assets/`, then **render the PNGs** with the local script:
   ```bash
   python 02_templates/carousel_generator.py --input 03_clients/<client_slug>/assets/carousel_<topic>.json --output 03_clients/<client_slug>/assets
   ```
   Verify the PNG files exist on disk before claiming the step is done. The generator needs Pillow (`pip install -r 02_templates/requirements.txt`; on a managed Python use a virtualenv rather than `--break-system-packages`). If rendering still fails, save the JSON, record the exact error as a blocker, and continue with the rest of the pipeline.
7. **Run `03_brand_qa.md`** on the whole client package → write the verdict into `05_qa_report.md` (`PASS` / `PASS WITH NOTES` / `FAIL`) with the specific issues and fixes. A `FAIL` means the deliverable stays draft and the failing items are listed — never silently "fixed" by weakening the check.
8. **Close the run.** Update `00_company_os/project_status.md` (task rows, output paths, QA verdict, blockers), then commit and push with `Run fulfillment: <client> YYYY-MM-DD`, and summarise: files created, QA verdict, open `TBD`s, and the next action.

**Rules for Run fulfillment:**
- **Currency:** INR when the client is in India, **USD for every other country** (`00_company_os/packages_pricing.md`). One currency across the brand bible, ads budget, landing page and proposal. Never mixed.
- **Language:** all client-facing output is **English**, whatever the client's country.
- **Nothing is invented.** No fabricated reviews, client logos, results, awards or team sizes — `TBD` / `[CONFIRM: …]` instead. This is the most common way an onboarding deck fails QA.
- **No live changes.** Never publish to a website, ad account or GBP, never send email/WhatsApp, and never spend money. Deliverables only, unless the user explicitly asks to publish.
- **Idempotent re-runs.** A second `Run fulfillment <name>` updates the existing folder with a version bump and a short changelog line at the top of each changed file.
- **Gates are blocking.** If the brand bible is missing core facts, the landing page cannot be finished — mark the dependent sections `TBD` and say which input unblocks them, rather than inventing a placeholder business.
- **Definition of done:** all six client files exist and are specific to this client, the landing page renders, the PNGs exist, `05_qa_report.md` carries a verdict, `project_status.md` is updated, and the work is committed.

---

### 5.11 Service-Specific Outbound Sales Commands (permanent)

**One tracker, four scouts, four pitches.** The Sales Department sells four distinct services, so outbound runs as **four service-specific commands** instead of one generic motion. All four share the master tracker, the §5.8 duplicate base, the reply/follow-up heartbeat, English-only copy, dual INR/USD pricing and the §5.9 global rotation. They differ only in **who qualifies** (the hunt signal), **what counts as evidence** and **what is being pitched**.

| Command | `Lead_Type` | Service pitched | Hunt signal — what makes the business a lead | Public evidence used |
|---|---|---|---|---|
| `Run ads-sales` | **`Paid_Ads`** | **Paid Ads & Funnel Optimization** | A verifiably **live** Meta or Google ad whose click lands on a slow generic homepage, a broken form or a weak funnel | Meta Ad Library · Google Ads Transparency Center · an observed sponsored placement |
| `Run seo-sales` | **`SEO_Local`** | **Local & Technical SEO** | Poor Google Search/Maps visibility or a neglected Google Business Profile: missing posts, unanswered reviews, weak titles/meta, no local schema | Google Search results · Google Maps listing · the Google Business Profile · the page source (`<title>`, meta description, schema markup) |
| `Run web-sales` | **`Web_Design`** | **Website / Landing Page revamp** | An active business whose site is outdated or visibly broken: `#` links, placeholder/Lorem Ipsum copy, no appointment or lead form, non-responsive mobile layout, dead pages | The site itself, page by page, on a checked date |
| `Run social-sales` | **`Social_Media`** | **Monthly Social Media & Carousel Content Engine** | An Instagram, Facebook or LinkedIn profile that is inactive (no post in 30+ days), visually inconsistent, or missing a booking/lead link | The public profile grid, post dates, bio/website link, contact button |

`General_SEO` is retained as a **legacy** `Lead_Type` for the rows written before this protocol and for a general organic-leak lead that fits none of the four services. The automatic rotation never selects it; it still blocks duplicates like every other row.

**Triggers (identical across all four commands):** `Run <command>`, `Run <command> in [Location]`, `Run <command> [Industry] in [Location]`, `Run <command> [Count] [Industry] in [Location]` — e.g. `Run web-sales 10 dental clinics in Bengaluru`, `Run ads-sales 10 medspas in Austin`, `Run social-sales 15 boutique hotels in Lisbon`. Each runs in **one pass, without asking for confirmation**, and defaults to **10 new leads**; a stated count always wins.

**Defaults (no industry/location given):** no fixed niche or country list. Run the §5.9 Rule 1 coverage read against **every** `Lead_Type` and the `Run Log`, then pick any industry and any city/country in the world that is not a repeat of the last 5 runs. English-only outreach; **INR for India, USD everywhere else**.

**Required inputs:** `AGENTS.md`, `00_company_os/prompts/04_lead_scout.md` (the motion's mode), `00_company_os/prompts/05_sales_closer.md` (the same mode), `00_company_os/prompts/03_brand_qa.md`, `00_company_os/packages_pricing.md`, `00_company_os/project_status.md` (the `Run Log` drives the rotation read), `01_sales_pipeline/leads_tracker.csv`, `01_sales_pipeline/outreach_drafts/`, connected Gmail (**Inbox, Sent, Drafts, Scheduled**), plus the motion's public evidence sources below. Use **native web search/browse only** — never Python network calls, never a logged-in ad or analytics account, never a scraping tool.

**Evidence sources by motion (public only):**
- **`Paid_Ads`** — Meta Ad Library (`facebook.com/ads/library`, ad must show **Active** at check time) · Google Ads Transparency Center (`adstransparency.google.com`) · a sponsored placement observed for the business's own search term (record the query, market and date) · TikTok Creative Center / LinkedIn Ad Library / X ads transparency where the market uses them.
- **`SEO_Local`** — Google Search results for the business's money term in its own city · Google Maps / Business Profile (posts, review replies, category, hours, photos) · page source for `<title>`, meta description, H1, LocalBusiness/Service schema, NAP consistency, `robots`/canonical cues · Search Console data only if the client shares it (never assumed).
- **`Web_Design`** — the live site: navigation, CTAs, forms, footer, mobile rendering cues, placeholder copy, `#` anchors, 404s, dated copyright, HTTP/HTTPS and certificate state, visible load behaviour.
- **`Social_Media`** — the public Instagram/Facebook/LinkedIn profile: last post date, posting cadence, grid consistency, bio link, contact button, highlights, whether captions/creative look templated or abandoned.

**Pipeline (execute in order, in one run, for whichever command was typed):**
1. **Reply scan and due follow-ups — for every lead, every `Lead_Type`.** Run §5.7 steps 1 and 2 exactly as written. A service run must never lose a warm thread: `Paid_Ads`, `SEO_Local`, `Web_Design`, `Social_Media` and legacy `General_SEO` rows are matched, advanced and closed by the same §5.8 Rule 3 arithmetic.
2. **Rotation read, then choose the industry + market.** Execute §5.9 Rule 1 (tracker coverage by `Niche`/`City` across all types, plus the `Run Log`), write the coverage read at the top of the run's audit note, then pick the pair. A market already worked by another motion still counts as covered when the industry is the same.
3. **Qualify candidates on the motion's own proof standard (Rule 1).** No proof of the specific signal → the candidate is dropped, never "assumed". Capture the evidence per lead, in the form the motion's table requires.
4. **Audit the specific gap (Rule 2 taxonomy).** Record **2-3 concrete, quoted, money-losing gaps** from the motion's own taxonomy, each tied to the exact URL (or profile URL) where it was observed.
5. **Deduplicate.** Run the §5.8 Rule 1 three-point check against **every row of every `Lead_Type`, in every status**, plus the §5.8 Rule 2 Gmail check by address and business name. A match is skipped and replaced inside the same industry and market.
6. **Log the rows.** Append with the next unused `LEAD-###`: `Lead_Type` = the motion's type (Rule 3), `Niche` = the industry, `City` = `City, Country` outside India, `Top_3_Revenue_Leaks` = the findings with each leak type as a prefix, `Outreach_Channel` = the channel plan including the platform (e.g. `Email + LinkedIn (Meta Ads)`, `Email + LinkedIn (Google Maps)`), `Outreach_Status = New` then `Drafted`, `Next_Followup_Date` empty. Never rewrite an existing row and **never change an existing row's `Lead_Type`**.
7. **Write outreach and run QA.** `05_sales_closer.md` in the same mode: short, direct, English-only cold email, WhatsApp only where it is lawful (India, one-to-one), LinkedIn note, and two follow-ups that quote **the exact observed defect**. Then `03_brand_qa.md` — a PASS is required before any draft is created.
8. **Create Gmail drafts.** One ready-to-send draft per lead that publishes an email address (subject/body from the outreach file, one currency, opt-out line, standard sign-off), after the §5.8 Rule 2 check. No published address → LinkedIn-first or page-only, and **no invented address**. Never auto-send.
9. **Commit and summarise.** Commit with `Run <command>: <industry> <market> YYYY-MM-DD`, then report **(a)** who replied, **(b)** how many follow-up drafts are waiting, **(c)** the new leads with their `Lead_Type`, the platform/source the evidence came from, and the gap each was pitched on.

**Rule 1 — Qualification standards (nothing is assumed).** A candidate qualifies only on the motion's own live evidence:

| Motion | Qualifies | Does **not** qualify |
|---|---|---|
| `Paid_Ads` | An ad marked **Active** in a public library at check time, or a sponsored placement observed for that advertiser, in that market, on that date | "They probably run ads"; a page that merely has a Facebook page; an ad library entry for a different country's page; an ad that has stopped; a competitor's ad naming them |
| `SEO_Local` | A demonstrated visibility gap: the business missing from the local pack/maps results for its own money term, **or** a GBP with no posts, unanswered reviews or wrong categories/hours, **or** source-level defects (no/missing title or meta description, no LocalBusiness schema, duplicate/contradictory NAP) | "Their SEO looks weak"; a ranking claim without the query, city and date recorded; anything derived from a paid rank-tracking tool's proprietary score |
| `Web_Design` | At least two observable site defects from Rule 2's list, each with the exact URL and the exact element | "The design feels dated"; a site that is merely plain but functional; a Wix/Shopify template used well; an opinion about colours |
| `Social_Media` | A profile with a visible last-post date 30+ days old, **or** an abandoned/inconsistent grid, **or** no link/booking path in the bio, on a business that is otherwise trading | A profile whose post dates cannot be seen; a small but active account; "not enough followers"; a personal profile that is not the business's |

- Every lead's evidence is **re-verified on the day the draft is created**. Evidence that has changed by then is reported, and the outreach is re-framed to the standing gap rather than the vanished one.
- If the evidence source is unreachable for that market, say so in the note and drop the candidate — never substitute a guess for the proof.

**Rule 2 — The gap taxonomy per motion (pick 2-3, quoted, never invented).**

| `Paid_Ads` leak type | What it looks like |
|---|---|
| **`No dedicated landing page`** | The ad sends paid clicks to the homepage or a generic service hub instead of a page that mirrors the ad's promise |
| **`Message-match break`** | The ad promises one thing (offer, price, audience, location) and the destination says something else |
| **`Missing or broken lead form`** | No form above the fold, a form that 404s or errors, a broken submit, a calendar link that dead-ends, a phone number that does not dial |
| **`No conversion tracking`** | No Meta Pixel / Google tag / conversion event on the destination page, so paid spend cannot be attributed (state the evidence: page source, tag helper cue, or "no pixel request observed") |
| **`Weak or generic hook`** | Ad copy that could belong to any competitor in the category — no offer, no differentiator, no reason to click now |
| **`No clear CTA`** | The destination has no single next action, or several competing ones, so the click has nowhere to go |
| **`Mobile / speed break`** | Paid traffic goes to a page that is unusable on a phone or visibly slow |
| **`Dead or mismatched links`** | Anchor CTAs pointing at `#`, a booking button to a page that does not exist, a location page for the wrong city |

| `SEO_Local` gap type | What it looks like |
|---|---|
| **`Missing from local pack`** | The business does not appear in the Maps/local results for its own service + city, while named competitors do (record the query, city and date) |
| **`Unclaimed or thin GBP`** | No posts, no photos, unanswered reviews, wrong or missing category, hours, service area or attributes |
| **`Weak title/meta`** | Missing, duplicated or keyword-empty `<title>` and meta description on the pages that should rank |
| **`No local schema`** | No `LocalBusiness`/`Service`/`FAQ` structured data, or schema that contradicts the visible NAP |
| **`NAP inconsistency`** | Name, address or phone differ between the site, the GBP and the citations |
| **`No location/service page`** | One homepage carrying every city and service, with no dedicated page per service or area |
| **`Thin content / no internal links`** | Service pages with a paragraph and no supporting pages, FAQ, proof or internal linking |

| `Web_Design` defect type | What it looks like |
|---|---|
| **`Broken or dead links`** | Navigation, footer or CTA anchors pointing at `#`, `href=""`, a 404, or a page that no longer exists |
| **`Placeholder content`** | Lorem Ipsum, "Your text here", stock demo copy, an unfinished section, a dated copyright line |
| **`No lead path`** | No appointment/booking/contact form, or a form that cannot be reached in one click from the page the visitor lands on |
| **`Mobile break`** | Fixed-width layout, text that overflows, tap targets that collide, a menu that cannot be opened |
| **`Outdated build`** | Visible legacy markup/plugins, mixed-content warnings, an expired/misconfigured certificate, pages that render unstyled |
| **`Unclear offer / CTA`** | No above-the-fold statement of what the business does for whom, or five competing buttons with no primary action |
| **`Trust gap`** | No address, hours, team, credentials or proof anywhere on the page a stranger lands on |

| `Social_Media` gap type | What it looks like |
|---|---|
| **`Dormant profile`** | Last post 30+ days old (record the date), or a cadence that stopped after a launch |
| **`Inconsistent grid`** | Mixed formats, fonts, colours and captions with no recognisable template or series |
| **`No booking path`** | No bio link, a dead or homepage-only link, no contact button, no highlighted offer |
| **`No conversion content`** | Only reposted flyers or stock images — no carousels, before/after, testimonials, offer posts or reels |
| **`Unanswered engagement`** | Comments and DMs visibly unanswered, or reviews/recommendations ignored |
| **`Profile drift`** | Bio, category, hours or location contradict the website, or the handle is a personal account instead of the business |

**Rule 3 — One row, one motion, one `Lead_Type`.** `Run ads-sales` writes `Paid_Ads`, `Run seo-sales` writes `SEO_Local`, `Run web-sales` writes `Web_Design`, `Run social-sales` writes `Social_Media`, and a legacy/general organic-leak run writes `General_SEO`. A business is pitched **once, by one motion**: if it already exists in the tracker under **any** type — including `General_SEO` and including a closed row — the candidate is a duplicate, the skip is logged with the matched `Lead_ID` and matched point, and nothing is added. Ten leads means ten unique businesses, not ten attempts. The historical `Active_Advertiser` value was renamed **`Paid_Ads`** in this protocol; the rename is the only permitted change to an existing row's type.

**Rule 4 — Status and dates.** Rows are `New` → `Drafted`. `Sent` and `Next_Followup_Date` appear only after a Gmail `Sent` confirmation (§5.8 Rule 3): Follow-Up 1 = send + 3 days, Follow-Up 2 = Follow-Up 1 + 5 days, closed `Lost` / `Not a Fit` after Follow-Up 2 with no reply. Evidence status is not a CRM status — never write an ad-library state, a Maps rank or a last-post date into `Outreach_Status`.

**Rule 5 — Manual override wins.** `Run <command> [Count] [Industry] in [Location]` uses the exact count, industry and location; the rotation stands down for that run, and every §5.8 check, the QA gate, English-only and the dual-currency rule still apply. If the override repeats the previous run's pair, run it as asked and note the repetition once. Log it as `Trigger: manual override — Run <command> <count> <industry> in <location>`. When an override names an industry/location but **no** service (`Run daily 10 dental clinics in Bengaluru`), the service is chosen by the Rule 9 rotation.

**Rule 6 — Outreach content rules, per motion.**
- **All motions:** quote the prospect's own observed defect and the exact place it was seen — the reader must recognise their own business in the first two lines. Explain the mechanism, never a promise.
- **`Paid_Ads`:** quote the ad line and the destination defect. **Banned:** guaranteed ROI/CPA/ROAS, "we'll cut your ad spend by X%", invented benchmarks, claims about their ad-account performance, any suggestion their agency is incompetent.
- **`SEO_Local`:** quote the search term, city and date plus what is (or is not) visible — e.g. "a search for *emergency plumber Leeds* today shows four competitors in the local pack and not your listing". **Banned:** guaranteed rankings or traffic, "you're on page 4" unless the query, city and date are stated, invented search volumes, claims about their Search Console.
- **`Web_Design`:** name the exact page and element — "the *Book Now* button in the header of /services/ points at `#`". **Banned:** opinions dressed as facts ("dated", "ugly"), claims that the site is insecure without the observed evidence, guarantees of conversion lift.
- **`Social_Media`:** name the profile, the last-post date and the specific gap — "your last Instagram post is 12 August 2026 and the bio has no link". **Banned:** guarantees of reach or follower growth, judgement about their audience, claims about private insights, "your content is bad".
- Keep every message short and direct — these buyers read on a phone.
- Same three-gap discipline everywhere: no generic "your marketing could be better".
- Currency: **INR for Indian businesses, USD everywhere else**; one currency per file. Language: **English only**.
- Drafts only. Never send, never schedule a send, never touch an ad account, never publish, never spend money.

**Rule 7 — Compliance and platform ethics.**
- Public sources only: public ad libraries, public search results, public Maps listings, public pages and public social profiles. No logged-in scraping, no bypassing consent walls or bot protection, no collecting personal data of employees, no PII beyond business contact details a business publishes itself.
- **No review manipulation and no fabricated observation.** Reading a public review is fine; writing, gating or soliciting reviews is out of scope. Never screenshot or quote a private DM or a hidden profile.
- Per-market sending rules apply exactly as in §5.9 Rule 3 (CAN-SPAM, UK PECR/GDPR, CASL, Spam Act, PDPA, EU GDPR legitimate interest, one-to-one WhatsApp only in India). Record the basis in every draft header, with the recipient-local send window.
- **No cold DM** on Instagram, Facebook, LinkedIn or WhatsApp where the platform's terms or the market's rules forbid unsolicited contact: those profiles are **evidence sources**, and the pitch goes by email or a LinkedIn connection request.
- Exclusions are legal/platform-based only (prohibited categories: unlicensed gambling/crypto, adult, weapons, tobacco, unlicensed financial or medical claims). Log the skip and replace it.

**Rule 8 — Audit trail and handoff.** One batch note per run: `01_sales_pipeline/outreach_drafts/_<motion>_audit_<industry>_<city>_<YYYY-MM-DD>.md`, where `<motion>` is `ad` (`Paid_Ads`), `seo` (`SEO_Local`), `web` (`Web_Design`), `social` (`Social_Media`), or `lead` for a legacy `General_SEO` run. Each note carries: coverage read, chosen pair and rejected pairs, the ten leads with their evidence (source, exact quote/URL, date checked), the dedup log, the currency/tier mapping, and the Gmail draft IDs. One `Run Log` row per run in `project_status.md`: industry + market, lead count, `Lead_Type`, currency, rotation slot or `manual override`. If an evidence source is unreachable, complete the file-based steps for the leads already verified and report the blocker rather than lowering the proof standard.

**Rule 9 — `Run daily` is the master rotation.** `Run daily` always runs step 1 (reply scan) and step 2 (due follow-ups) across **all** leads, then picks the service to scout by **least recently used `Lead_Type`** (§5.9 Rule 6) and runs that motion's scout, pitch, QA and draft steps unchanged:
1. Compute, per `Lead_Type` (`Paid_Ads`, `SEO_Local`, `Web_Design`, `Social_Media`), the date of its **most recent run** from the `Run Log` and its newest `LEAD-###` batch in the tracker. `General_SEO` is excluded from selection (legacy only).
2. Scout the type with the **oldest** last-run date. A type that has **never** been run outranks every type that has.
3. Tie-break, deterministically: `Paid_Ads` → `SEO_Local` → `Web_Design` → `Social_Media` (the order this section lists them), then the §5.9 Rule 2 selection order for the industry/market pair.
4. The chosen motion's `Lead_Type` is written to the new rows, and the summary states which service was selected and why (`least recently used: <type>, last run <date>`).
5. A manual service command (`Run seo-sales`, etc.) does **not** have to wait its turn — an explicit command always wins, and it still counts as that type's most recent run.

**Rule 10 — Existing-row protection.** No run may delete, merge, renumber, rewrite or re-type an existing row, with the single exception of the documented `Active_Advertiser` → `Paid_Ads` rename performed when this protocol was introduced. `General_SEO` rows keep their type forever; they are still scanned for replies, still receive due follow-ups, and still block duplicates.

---

## 6. Definition of Done

A task is done only when:
- [ ] Required inputs were read.
- [ ] Output file(s) were created/updated at the correct path.
- [ ] Output follows the relevant prompt's format and rules.
- [ ] QA was run for client-facing work and PASS was recorded.
- [ ] `project_status.md` (or equivalent tracker) reflects the final status.
- [ ] Any new or changed lead row carries the correct `Lead_Type` (`Paid_Ads` / `SEO_Local` / `Web_Design` / `Social_Media` / legacy `General_SEO`), and the row is in the single master tracker.
- [ ] No secrets/PII were added unnecessarily.
- [ ] Any assumptions/TBD items are explicitly listed.

---

## 7. Quick Commands

**Command palette (typing these triggers the protocols):**

| Command | What runs | Protocol |
|---|---|---|
| `Run daily` | **Master rotation**: reply scan → due follow-ups (all lead types) → pick the least-recently-used service (`Paid_Ads` / `SEO_Local` / `Web_Design` / `Social_Media`) → **10 new leads in a fresh industry + country** → that service's pitch in English, priced in the client's currency → QA → Gmail drafts | §5.7 + §5.11 Rule 9 + §5.9 |
| `Run daily [Count] [Industry] in [Location]` | Same pipeline with your exact count, industry and location; the service is still chosen by the rotation (e.g. `Run daily 10 law firms in Toronto`) | §5.11 Rule 5 + §5.9 Rule 4 |
| `Run ads-sales` | **Paid Ads & Funnel Optimization** (`Paid_Ads`): reply scan → due follow-ups → **10 verified active advertisers in a fresh industry + country** → live ad-funnel audit (2-3 quoted money-wasting leaks) → ad-fix outreach → QA → Gmail drafts | §5.11 + §5.9 |
| `Run seo-sales` | **Local & Technical SEO** (`SEO_Local`): reply scan → due follow-ups → **10 businesses with a quoted search/Maps/GBP visibility gap** → SEO outreach quoting the exact query, city and defect → QA → Gmail drafts | §5.11 + §5.9 |
| `Run web-sales` | **Website / Landing Page revamp** (`Web_Design`): reply scan → due follow-ups → **10 businesses with quoted on-page defects** (`#` links, Lorem Ipsum, no form, mobile break) → revamp outreach → QA → Gmail drafts | §5.11 + §5.9 |
| `Run social-sales` | **Social Media & Carousel Content Engine** (`Social_Media`): reply scan → due follow-ups → **10 businesses with a stale or inconsistent public profile and no booking link** → content-engine outreach → QA → Gmail drafts | §5.11 + §5.9 |
| `Run <service>-sales [Count] [Industry] in [Location]` | Any service command with your exact count, industry and location (e.g. `Run web-sales 10 dental clinics in Bengaluru`, `Run ads-sales 10 medspas in Austin`) | §5.11 Rule 5 + §5.9 Rule 4 |
| `Run fulfillment [Client_Name]` | Whole client package: template copy → brand bible → SEO/web + landing page → paid ads → 12 captions + 2 blogs + carousel PNGs → brand QA verdict → commit | §5.10 |

```bash
# Install template script dependency
pip install -r 02_templates/requirements.txt

# Generate sample carousel PNGs
python 02_templates/carousel_generator.py --sample

# Generate carousel PNGs from a JSON file
python 02_templates/carousel_generator.py --input 03_clients/demo_dental_clinic/assets/carousel_sample.json --output 03_clients/demo_dental_clinic/assets
```

For Arena.ai Agent Mode, instruct the agent with:  
`Read AGENTS.md, then act as <agent name> using 00_company_os/prompts/<file>.md. Use native web search/browse for research. Run 03_brand_qa.md before finalizing deliverables. Save outputs to the specified paths.`
