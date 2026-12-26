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
| 04 | Lead Scout & Market Researcher | `00_company_os/prompts/04_lead_scout.md` | Find niche/city leads with SEO/web/ad leaks using web research | `01_sales_pipeline/leads_tracker.csv` (updated rows) |
| 05 | Outreach & Sales Closer | `00_company_os/prompts/05_sales_closer.md` | Write personalized outreach, follow-ups, and discovery call objection scripts | `01_sales_pipeline/outreach_drafts/<lead_id>_<business>.md` |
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
9. **Rotate the market, then adapt to it.** A `Run daily` without a niche and location must pick its target from Section 5.9 and may not repeat the previous run's `Niche + City` pair. Once the market is chosen, currency, language, tone and first-touch channel follow Rule 3 of that section — Indian pricing and WhatsApp-first habits never leak into a US/UK/UAE/EU/AU/CA/SG draft, and vice versa.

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

**A. New lead generation sprint (Sales)**
1. `01_ceo_ops.md` (define niche/city/offer)  
2. `04_lead_scout.md` (research + update leads_tracker.csv)  
3. `05_sales_closer.md` (draft outreach)  
4. `03_brand_qa.md` (QA outreach tone/claims)  
5. `02_project_manager.md` (log status/next follow-ups)

**B. New client onboarding (Delivery)**
1. `01_ceo_ops.md`  
2. `07_account_strategist.md` (brand bible + 30-day plan)  
3. `08_seo_web.md` and/or `09_paid_ads.md` and/or `10_creative_factory.md`  
4. `03_brand_qa.md` (mandatory)  
5. `02_project_manager.md` (handoff/status)

**C. Monthly client reporting (Success/Finance)**
1. `11_client_success.md` (metrics -> monthly ROI report + upsell)  
2. `12_finance_tax.md` (invoice/ledger/MRR update)  
3. `03_brand_qa.md` (review client-facing report/invoice)  
4. `02_project_manager.md` (close loop)

### 5.7 "Run Daily" Command Protocol (permanent)

**Trigger:** When the user types `Run daily`, `Run daily [Niche] in [Location]`, or `Run daily in [Location]`, execute this full Sales Department pipeline in **one single run, without asking for confirmation**.

**Defaults (if niche/location not specified):** **do not fall back to Bengaluru.** Choose the niche and market with the **Global Autonomous Rotation Protocol (Section 5.9)** — a fresh, high-value industry in a major global hub that does **not** repeat the previous run's `Niche + City` pair. Typing `Run daily [Niche] in [Location]` is a **manual override** that replaces the rotation for that run (Section 5.9, Rule 4); everything else in this protocol still applies. Use today’s date as `YYYY-MM-DD`.

**Required inputs:** `AGENTS.md`, `00_company_os/prompts/04_lead_scout.md`, `00_company_os/prompts/05_sales_closer.md`, `00_company_os/prompts/03_brand_qa.md`, `00_company_os/packages_pricing.md`, `00_company_os/project_status.md` (its `Run Log` drives the §5.9 rotation read), `01_sales_pipeline/leads_tracker.csv`, `01_sales_pipeline/outreach_drafts/`, connected Gmail (**Inbox, Sent, Drafts and Scheduled**) via Arena.ai/native integrations.

**Pipeline (execute in order, in one run):**
1. **Check Gmail Inbox & Sent (replies).** Scan connected Gmail Inbox/Sent for replies from leads in `01_sales_pipeline/leads_tracker.csv` (match by email/domain/name). For each lead who replied:
   - Update `Outreach_Status` to `Replied` in `leads_tracker.csv` (preserve other rows) and set `Next_Followup_Date` to the next business follow-up date or leave blank if booking in progress.
   - Draft a warm, personalized reply (email) that acknowledges their response and proposes a 15-minute discovery call with 2-3 time options; save as `01_sales_pipeline/outreach_drafts/<Lead_ID>_<business_slug>_reply_<YYYY-MM-DD>.md` and create a ready-to-send Gmail draft (do not send automatically unless explicitly asked).
2. **Draft due follow-ups.** For any lead with `Outreach_Status` = `Sent` or `Follow-Up 1` that is confirmed in Gmail `Sent`, whose `Next_Followup_Date` is today or earlier, and who has **not** replied:
   - Run the **Gmail deduplication check (Section 5.8, Rule 2)** for the recipient address and business name first. If an active draft or scheduled email already exists, reuse it — do not create a second draft.
   - Create a Gmail draft for the next follow-up (Follow-Up 1 or Follow-Up 2) using the existing outreach draft in `01_sales_pipeline/outreach_drafts/` (or generate the next follow-up if missing).
   - Update `leads_tracker.csv`: advance status (`Sent` -> `Follow-Up 1`, or `Follow-Up 1` -> `Follow-Up 2`), set next `Next_Followup_Date` (**+3 days after the Follow-Up 1 send**, **+5 days after the Follow-Up 2 send**; close the lead `Lost` / `Not a Fit` after Follow-Up 2 with no reply), and log the action if a Notes column exists (otherwise keep the row consistent). Date arithmetic only starts once the email is confirmed in Gmail `Sent` — never from a draft.
3. **Scout 5 new leads.** Use **native web search/browse** to find 5 new businesses in the requested niche/location — or, when the command carried no override, in the `Niche` + market pair selected by **Section 5.9** — that have website/SEO leaks (missing local SEO/schema, weak mobile/CTA, no tracking/Meta Pixel, thin service pages, poor GBP activity, no clear funnel). Do **not** use Python for network requests. Record evidence/URLs in the outreach draft/research notes.
   - **Deduplicate before you draft.** Every candidate must pass the **3-point check (Section 5.8, Rule 1)** — normalized root domain, last-10-digit phone, fuzzy business name + city — against all existing rows regardless of status. A match is skipped immediately and replaced with a different business; the skipped candidate, the matched `Lead_ID` and the matched point go into the research note. Five leads means five *unique* leads, not five attempts.
4. **Create new outreach & Gmail drafts.** For each of the 5 new leads:
   - Append to `01_sales_pipeline/leads_tracker.csv` with next `LEAD-###` IDs, concrete Top 3 Revenue Leaks, `Outreach_Status=New` then `Drafted` (or `Sent` only once the email is confirmed in Gmail `Sent`; drafting = not sent), and leave `Next_Followup_Date` empty until a real send. Write `Niche` as the vertical and `City` as `City, Country` for any non-Indian market (e.g. `Austin, USA`); existing single-city rows such as `Bengaluru` are read as India and are never rewritten.
   - Save full outreach file to `01_sales_pipeline/outreach_drafts/<Lead_ID>_<business_slug>.md` (WhatsApp, cold email, LinkedIn, Follow-Up 1, Follow-Up 2, discovery-call objection script).
   - Run `03_brand_qa.md` checks on the outreach (no guarantees, no fabricated claims, personalized, clear CTA, opt-out line). Record QA result in the draft's `## QA Review` section.
   - Create a **ready-to-send Gmail draft** in the connected Gmail account for all 5 new leads (email subject/body from the draft). Do not auto-send. **Run the Gmail deduplication check (Section 5.8, Rule 2) for each recipient first** — search `Drafts`, `Scheduled` and `Sent` by email address and business name — and skip any lead that already has an active draft or scheduled email.
   - Close the run by checking the lead/draft/no-match counts against the tracker so no row exists without either a draft or a documented reason.
5. **Commit & summarize.** Commit all updates to GitHub (clear commit message, e.g., `Run daily: sales pipeline updates YYYY-MM-DD`) and give the user a short bulleted summary of: **(a)** who replied, **(b)** how many follow-up drafts are waiting in Gmail, and **(c)** the 5 new leads drafted today.

**Safety/compliance for Run Daily:**
- Never auto-send emails/messages; create drafts only unless the user explicitly asks to send.
- Use only publicly available business contact info; keep PII minimal.
- No fabricated personalization, metrics, or guarantees.
- If Gmail is not connected/accessible, still complete file-based steps (tracker/outreach drafts/QA), clearly report the Gmail blocker, and commit the file updates. Never mark a lead `Sent` without Gmail `Sent` confirmation.
- Zero duplicates: the 3-point lead check and the Gmail draft check in Section 5.8 are mandatory on every run, including runs over new niches and runs that repeat an earlier city.

---

### 5.8 Zero-Duplicate & Scheduled-Email Protocol (permanent)

This protocol applies to **every** sales run — `Run daily`, a manual sales sprint, or a one-off lead request — and is enforced by `04_lead_scout.md` and `05_sales_closer.md`. A run that skips these checks is invalid and must be redone. Section 5.8 overrides any conflicting wording elsewhere in this repo.

#### Rule 1 — 3-point lead deduplication (before any row is logged)

Before appending a prospect to `01_sales_pipeline/leads_tracker.csv`, compare it with **every existing row** — including `Drafted`, `Sent`, `Follow-Up 1`, `Follow-Up 2`, `Replied`, `Proposal Sent`, `Won`, `Lost` and `Not a Fit` — on all three points:

| # | Check | Normalisation | Duplicate when |
|---|---|---|---|
| a | **Website root domain** | lowercase; strip `http://`, `https://`, `www.`, port, path, query and fragment, and any trailing slash (`https://www.SmileCraftDental.in/about/` → `smilecraftdental.in`) | the root domains are equal |
| b | **Phone number** | strip every non-digit character, then keep only the **last 10 digits** (drops `+91`, leading `0`, spaces, dashes, brackets) | the resulting 10-digit strings are equal |
| c | **Business name + city** | lowercase; strip punctuation and extra whitespace; drop legal noise (`the`, `and`, `&`, `pvt`, `pvt ltd`, `private limited`, `llp`, `inc`) **and generic category words** (`dr`, `doctor`, `clinic`, `hospital`, `skin`, `hair`, `dental`, `care`, `centre`, `center`, `advanced`, `aesthetics`, `cosmetic`, `cosmetology`, `health`, `wellness`, `spa`, `beauty`, `laser`, plus the city name itself); match city case-insensitively | **same city** and either ≥ 2 overlapping *significant* tokens remain after that cleaning, or cleaned-name similarity ≥ **0.85** (e.g. `difflib.SequenceMatcher`) |

- **If any one point matches, the prospect is a duplicate.** Skip it immediately and scout a different business. Do not "add one more row anyway", and do not lower the bar to reach the requested five.
- **Status is irrelevant.** A `Lost` clinic from six months ago still blocks the same domain, phone number and name+city.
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

**C. Monthly client reporting (Success/Finance)**
1. `11_client_success.md` (metrics -> monthly ROI report + upsell)  
2. `12_finance_tax.md` (invoice/ledger/MRR update)  
3. `03_brand_qa.md` (review client-facing report/invoice)  
4. `02_project_manager.md` (close loop)

---

### 5.9 Global Autonomous Rotation Protocol (permanent)

Applies whenever `Run daily` is typed **without** a niche and location. It decides *who* the Sales Department targets and *how* the outreach is priced and toned for that market. It never relaxes Section 5.8 — the 3-point lead dedup, the Gmail dedup and the draft-is-not-a-send rules run in full on every rotation run. Section 5.9 overrides the older "default to Bengaluru" wording wherever it still appears.

#### Rule 1 — Read past coverage before choosing anything

1. **Primary source:** the `Run Log` in `00_company_os/project_status.md` — it records the `Niche/City` pair of every previous run, which is the only place the *batch* grouping is preserved.
2. **Secondary source:** `01_sales_pipeline/leads_tracker.csv` — the highest `LEAD-###` rows are the most recent batch; read their `Niche` and `City` columns. Treat a `City` with no country (e.g. `Bengaluru`) as India.
3. Build the coverage picture before scouting: **last pair used**, **niches used in the last 5 runs**, **countries used in the last 5 runs**, and **vertical → last-used date** across the whole tracker.
4. Write that one-paragraph coverage read at the top of the run's research note. If the history is unreadable (missing rows, ambiguous batches), say so and fall back to the rotation matrix in Rule 2 rather than re-using the safest-looking vertical.

#### Rule 2 — Pick a fresh global market every run

**Hard constraints (a violation invalidates the run):**
- The exact same `Niche + City` pair may **never** be used back-to-back.
- The same **niche** may not be used in two consecutive runs; the same **country** may not appear in three consecutive runs.
- Over any rolling 5 runs: at least **3 different countries** and at least **4 different verticals**.
- A vertical already covered in the tracker may return, but only in a **different market** and only after at least one rotation cycle has passed.

**Vertical pool (broad global LTV industries — extend, never shrink):**

| # | Vertical | Typical high-value buyer | Natural offer fit |
|---|---|---|---|
| 1 | B2B SaaS / vertical software | Founders, heads of growth | Full-Stack Scale, Custom Enterprise |
| 2 | Law firms (corporate, immigration, family, conveyancing) | Managing partners | Full-Stack Scale, Custom Enterprise |
| 3 | Real estate agencies & developer sales teams | Broker-owners, sales directors | Full-Stack Scale / Custom Enterprise |
| 4 | Cosmetic & dental clinics | Practice owners | Starter Growth |
| 5 | Plastic surgery & MedSpas | Clinic owners, medical directors | Full-Stack Scale |
| 6 | Home remodeling, roofing & solar contractors | Owner-operators | Starter Growth / Full-Stack Scale |
| 7 | Interior design & turnkey fit-out studios | Studio founders | Starter Growth / Full-Stack Scale |
| 8 | Accounting, bookkeeping & wealth management | Partners, RIAs, tax firms | Full-Stack Scale |
| 9 | Logistics, freight & light manufacturing | MDs, ops directors | Custom Enterprise |
| 10 | E-commerce / DTC brands | Founders, e-commerce leads | Full-Stack Scale |
| 11 | Hospitality — boutique hotels, resorts, serviced stays | Owners, GMs | Full-Stack Scale |
| 12 | Coaching, EdTech & professional training | Founders, admissions heads | Starter Growth / Full-Stack Scale |

**Hub pool (major global business hubs):**

| Market | Hubs | Currency | Language | First-touch channel | Compliance note |
|---|---|---|---|---|---|
| India | Bengaluru, Mumbai, Delhi NCR, Hyderabad, Pune, Chennai, Ahmedabad | INR | English (Hinglish only if the business itself uses it) | WhatsApp + email | 18% GST on Indian invoices; one-to-one WhatsApp only, no bulk blasts |
| USA | Austin, Miami, Dallas, Atlanta, Chicago, NYC metro, LA, Phoenix | USD | English | Email + LinkedIn | CAN-SPAM: honest subject, real postal address, working opt-out. Avoid cold WhatsApp/SMS (TCPA) |
| UK | London, Manchester, Birmingham, Leeds, Glasgow | GBP | English | Email + LinkedIn | UK GDPR + PECR; corporate subscribers only for B2B email; identify yourself and offer opt-out |
| UAE | Dubai, Abu Dhabi, Sharjah | AED | English (optional Arabic greeting only with a native QA review) | Email + WhatsApp | Fri–Sat weekend; avoid religious-calendar hard-sell; keep opt-out explicit |
| Australia | Sydney, Melbourne, Brisbane, Perth | AUD | English | Email | Spam Act: inferred consent only, functional unsubscribe |
| Canada | Toronto, Vancouver, Calgary, Montreal | CAD | English (Quebec French only with a native QA review) | Email + LinkedIn | CASL is stricter: document the consent basis or use LinkedIn / website forms instead of cold email; if no basis exists, mark `[CONFIRM]` and do not send |
| Singapore | Singapore | SGD | English | Email + LinkedIn | PDPA: identify purpose, honour withdrawal promptly |
| Europe (English-first hubs) | Dublin, Amsterdam, Berlin, Stockholm | EUR | English for B2B only; no machine translation | Email + LinkedIn | GDPR legitimate-interest basis, identity + opt-out in every message, no scraped personal data |

**Selection order (deterministic — no randomness, so the run is reproducible and auditable):**
1. Drop every pair blocked by the hard constraints above.
2. Drop vertical × market combinations where the first-touch channel or the language would break a compliance rule (e.g. Canada cold email without a documented consent basis).
3. Among the remainder, rank by **oldest vertical last-used date** first, then **fewest appearances in the last 5 runs**, then **market under-representation** (country with the fewest runs wins).
4. **Break any remaining tie without inventing a preference:** the country with the fewest leads in the tracker wins, then the vertical with the lower pool number (Rule 2 table, #1 first), then the hub that appears earliest in its market row. Two agents following this order must reach the same pair from the same tracker — if they do not, the history was read incorrectly.
5. Pick the top pair. If duplicates later force replacements (Section 5.8 Rule 1), replacement leads must stay inside the **same vertical and market** — swapping to a different country to find easier prospects is a protocol violation.
6. Record the decision in the research note and in `project_status.md`: *pair chosen → what was rejected for recency → which rule slot it fills*.

#### Rule 3 — Adapt currency, language and tone to the market

`00_company_os/packages_pricing.md` stays the single source of truth for tier **contents**, the INR list prices and the USD anchors (Starter Growth $249, Full-Stack Scale $599, Custom Enterprise from $1,599). For non-Indian markets, quote the local currency version of the same tier — never the INR figure:

| Tier | INR (India) | USD (USA) | GBP (UK) | AED (UAE) | AUD (Australia) | CAD (Canada) | SGD (Singapore) | EUR (Ireland / EU) |
|---|---|---|---|---|---|---|---|---|
| Starter Growth | ₹18,000 | $249 | £199 | AED 899 | A$379 | C$339 | S$329 | €229 |
| Full-Stack Scale | ₹45,000 | $599 | £479 | AED 2,199 | A$899 | C$819 | S$799 | €559 |
| Custom Enterprise (from) | ₹1,20,000 | $1,599 | £1,299 | AED 5,899 | A$2,399 | C$2,199 | S$2,149 | €1,499 |

- These non-INR figures are **indicative starting points** (set 2026-12-26). Confirm the current rate before a figure appears in a proposal or a call; never present them as exact FX or as a discount.
- **One currency per outreach.** No `₹` in a USA/UK/UAE/Australia/Canada/Singapore/EU draft, no `$`/`£`/`AED` in an Indian draft. No "lakhs/crores" outside India; no "GST" outside India (say "taxes as applicable" or omit).
- **Tone:** India = warmer, WhatsApp-led, price-transparent in ₹; USA/Canada/Australia = direct and outcome-first, one idea per sentence, no throat-clearing; UK = understated and specific, no hype adjectives; UAE = formal but warm, relationship-first; Singapore = concise and data-led. Everyone gets the same three concrete, verifiable leaks — the register changes, the evidence does not.
- **Send window:** record the recommended recipient-local send window in the draft header (e.g. "09:30–11:30 recipient local / 19:30–21:30 IST"). Drafts are still only drafts.
- **No unverified translation.** If the market's working language is not English and no native review is available, either send a clearly-English B2B version or choose a different hub. Machine-translated outreach is not allowed.
- **Tier calibration:** in higher-cost markets the same tier reads as a smaller commitment, so prefer Full-Stack Scale or Custom Enterprise for law firms, wealth management, logistics and B2B SaaS; reserve Starter Growth for single-location local services (clinics, remodelers, small studios).
- Keep the standard sign-off (`Best Regards,` / `Vamsi` / `Smart Pursuit` / `7095024220`) in every market; the phone number stays in its Indian format.

#### Rule 4 — Manual override always wins

- `Run daily [Niche] in [Location]` (or `Run daily in [Location]`) replaces the rotation for that run entirely: use exactly what the user asked for, in that market.
- An override still runs **every** Section 5.8 check, the `03_brand_qa.md` gate, and the currency/language adaptation rules above.
- If the override repeats the previous run's `Niche + City` pair, run it as asked but flag the repetition once in the summary — the user's explicit instruction outranks the rotation, not the truthfulness.
- Log the override in `project_status.md` (`Trigger: manual override — <niche> in <location>`) so the next automatic run's Rule 1 read is still accurate.

#### Rule 5 — Audit trail and handoff

- `project_status.md` `Run Log` gains one row per run with the chosen **niche + market**, the **currency** used, and the **rotation slot** it fills.
- The research note for the batch opens with: coverage read (last pair, last 5 niches/countries), the pair chosen and why, the pairs rejected for recency, and the currency/tier mapping applied.
- Each outreach draft header records: `Market/Country`, `Currency`, `Language`, `Send window`, and `Local compliance basis`.
- If Gmail or web research is unavailable, still pick and log the rotation slot, complete the file-based steps, and report the blocker — an incomplete run is better than a repeated market.

---

## 6. Definition of Done

A task is done only when:
- [ ] Required inputs were read.
- [ ] Output file(s) were created/updated at the correct path.
- [ ] Output follows the relevant prompt's format and rules.
- [ ] QA was run for client-facing work and PASS was recorded.
- [ ] `project_status.md` (or equivalent tracker) reflects the final status.
- [ ] No secrets/PII were added unnecessarily.
- [ ] Any assumptions/TBD items are explicitly listed.

---

## 7. Quick Commands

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
