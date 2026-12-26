# Autonomous Agency OS

A complete, production-ready, file-based operating system for a **100% AI-run digital marketing agency**.  
Built to be stored on GitHub and operated via **Arena.ai Agent Mode**.

This repo gives AI agents a shared structure for sales, delivery, QA, reporting, and finance — with clear handoffs, templates, and a local carousel generator.

## What's inside

- **12 AI agent prompts** across 4 departments (Executive/Ops, Sales/Legal, Delivery/Production, Finance/Success)
- **Master routing manual** (`AGENTS.md`) with handoff rules and Arena.ai execution rules
- **Sales pipeline trackers** (CSV) + outreach/proposal folders
- **Production templates**: Tailwind landing page, printable HTML invoice, Pillow carousel generator
- **Client workspace blueprint** (`03_clients/_template_client/`) + a pre-filled demo client (`demo_dental_clinic`)

## Repository structure

```text
autonomous-agency-os/
├── AGENTS.md
├── README.md
├── .gitignore
├── 00_company_os/
│   ├── packages_pricing.md
│   ├── finance_ledger.csv
│   └── prompts/ (01-12 agent prompts)
├── 01_sales_pipeline/
│   ├── leads_tracker.csv
│   ├── outreach_drafts/
│   └── proposals/
├── 02_templates/
│   ├── carousel_generator.py
│   ├── invoice_template.html
│   ├── landing_page.html
│   └── requirements.txt
└── 03_clients/
    ├── _template_client/
    └── demo_dental_clinic/
```

## Quick start (local)

### 1. Install Python dependency

```bash
pip install -r 02_templates/requirements.txt
```

### 2. Test the carousel generator

Generate 5 sample 1080x1350 PNG slides (no external fonts required):

```bash
python 02_templates/carousel_generator.py --sample
```

Output:
- `02_templates/sample_output/carousel_sample_agency_carousel_slide_01.png` ... `slide_05.png`

Generate from a client JSON file:

```bash
python 02_templates/carousel_generator.py --input 03_clients/demo_dental_clinic/assets/carousel_dental_myths.json --output 03_clients/demo_dental_clinic/assets
```

### 3. Review the demo client

Open `03_clients/demo_dental_clinic/` to see a fully pre-filled example for **SmileCraft Dental Studio (Bengaluru)**:
- Brand bible
- SEO/web plan + JSON-LD + landing page
- Paid ads plan
- Content calendar + carousel JSON
- QA report
- Monthly ROI report

## Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Autonomous Agency OS"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

## Run in Arena.ai Agent Mode

Use Arena.ai Agent Mode with this repo as the workspace. Instruct the agent to follow `AGENTS.md` and the relevant prompt file.

### Example commands/prompts

**Sales sprint (find leads + draft outreach):**
```text
Read AGENTS.md. Act as Agent 04 Lead Scout using 00_company_os/prompts/04_lead_scout.md. Use native web search/browse to find 10 dental clinics in Bengaluru with SEO/website/ad leaks. Update 01_sales_pipeline/leads_tracker.csv. Then act as Agent 05 Sales Closer using 00_company_os/prompts/05_sales_closer.md to draft outreach for the top 3 leads. Run Agent 03 QA before finalizing outreach.
```

**Client onboarding (strategy + delivery):**
```text
Read AGENTS.md. Act as Agent 07 Account Strategist using 00_company_os/prompts/07_account_strategist.md for 03_clients/demo_dental_clinic. Then act as Agent 08 SEO & Web Architect and Agent 09 Paid Ads Media Buyer. Save outputs to the client folder. Run Agent 03 QA before finalizing.
```

**Monthly reporting:**
```text
Read AGENTS.md. Act as Agent 11 Client Support & Retention Officer using 00_company_os/prompts/11_client_success.md for 03_clients/demo_dental_clinic. Use the client files as input and update 06_monthly_report.md. Then run Agent 03 QA.
```

## Arena.ai operating rules (important)

- **Use native web search/browse tools** for research (leads, competitors, policies, SERPs). Do not put outbound network requests inside Python scripts.
- **Run `03_brand_qa.md` before finalizing** any client-facing deliverable.
- **File-first workflow:** save outputs to the exact paths defined in `AGENTS.md`.
- **No fabricated data:** mark unknowns as `TBD` / `[CONFIRM: ...]`.

## Core files

- `AGENTS.md` — master operating manual and handoff rules
- `00_company_os/prompts/` — 12 agent system prompts
- `00_company_os/packages_pricing.md` — productized pricing tiers
- `01_sales_pipeline/leads_tracker.csv` — lead pipeline tracker
- `02_templates/carousel_generator.py` — local JSON-to-PNG carousel renderer
- `02_templates/invoice_template.html` — printable invoice template
- `02_templates/landing_page.html` — Tailwind landing page template
