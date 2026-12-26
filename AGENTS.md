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

**Trigger:** When the user types `Run daily` or `Run daily [Niche] in [City]`, execute this full Sales Department pipeline in **one single run, without asking for confirmation**.

**Defaults (if niche/city not specified):** target high-ticket local businesses in **Bengaluru** (e.g., dental clinics, skin clinics, interior designers, or gyms). Use today’s date as `YYYY-MM-DD`.

**Required inputs:** `AGENTS.md`, `00_company_os/prompts/04_lead_scout.md`, `00_company_os/prompts/05_sales_closer.md`, `00_company_os/prompts/03_brand_qa.md`, `01_sales_pipeline/leads_tracker.csv`, `01_sales_pipeline/outreach_drafts/`, connected Gmail (**Inbox, Sent, Drafts and Scheduled**) via Arena.ai/native integrations.

**Pipeline (execute in order, in one run):**
1. **Check Gmail Inbox & Sent (replies).** Scan connected Gmail Inbox/Sent for replies from leads in `01_sales_pipeline/leads_tracker.csv` (match by email/domain/name). For each lead who replied:
   - Update `Outreach_Status` to `Replied` in `leads_tracker.csv` (preserve other rows) and set `Next_Followup_Date` to the next business follow-up date or leave blank if booking in progress.
   - Draft a warm, personalized reply (email) that acknowledges their response and proposes a 15-minute discovery call with 2-3 time options; save as `01_sales_pipeline/outreach_drafts/<Lead_ID>_<business_slug>_reply_<YYYY-MM-DD>.md` and create a ready-to-send Gmail draft (do not send automatically unless explicitly asked).
2. **Draft due follow-ups.** For any lead with `Outreach_Status` = `Sent` or `Follow-Up 1` that is confirmed in Gmail `Sent`, whose `Next_Followup_Date` is today or earlier, and who has **not** replied:
   - Run the **Gmail deduplication check (Section 5.8, Rule 2)** for the recipient address and business name first. If an active draft or scheduled email already exists, reuse it — do not create a second draft.
   - Create a Gmail draft for the next follow-up (Follow-Up 1 or Follow-Up 2) using the existing outreach draft in `01_sales_pipeline/outreach_drafts/` (or generate the next follow-up if missing).
   - Update `leads_tracker.csv`: advance status (`Sent` -> `Follow-Up 1`, or `Follow-Up 1` -> `Follow-Up 2`), set next `Next_Followup_Date` (**+3 days after the Follow-Up 1 send**, **+5 days after the Follow-Up 2 send**; close the lead `Lost` / `Not a Fit` after Follow-Up 2 with no reply), and log the action if a Notes column exists (otherwise keep the row consistent). Date arithmetic only starts once the email is confirmed in Gmail `Sent` — never from a draft.
3. **Scout 5 new leads.** Use **native web search/browse** to find 5 new local businesses in the requested niche/city that have website/SEO leaks (missing local SEO/schema, weak mobile/CTA, no tracking/Meta Pixel, thin service pages, poor GBP activity, no clear funnel). Do **not** use Python for network requests. Record evidence/URLs in the outreach draft/research notes.
   - **Deduplicate before you draft.** Every candidate must pass the **3-point check (Section 5.8, Rule 1)** — normalized root domain, last-10-digit phone, fuzzy business name + city — against all existing rows regardless of status. A match is skipped immediately and replaced with a different business; the skipped candidate, the matched `Lead_ID` and the matched point go into the research note. Five leads means five *unique* leads, not five attempts.
4. **Create new outreach & Gmail drafts.** For each of the 5 new leads:
   - Append to `01_sales_pipeline/leads_tracker.csv` with next `LEAD-###` IDs, concrete Top 3 Revenue Leaks, `Outreach_Status=New` then `Drafted` (or `Sent` only once the email is confirmed in Gmail `Sent`; drafting = not sent), and leave `Next_Followup_Date` empty until a real send.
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
