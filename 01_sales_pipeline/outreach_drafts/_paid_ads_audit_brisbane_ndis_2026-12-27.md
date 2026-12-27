# Paid Ads Audit - Brisbane / South East Queensland, NDIS and disability services
- Date: 2026-12-27 (run 12)
- Agent: 04 Market Research & Lead Scout + 03 Brand QA & Compliance Inspector
- Service batch: **Paid_Ads**
- Market/Country: **Brisbane, Australia** (with South East Queensland coverage: Logan, Ipswich, Redlands, Moreton Bay, Gold Coast)
- Niche: **Disability & community care (NDIS providers)** plus one NDIS-adjacent home renovation business (LEAD-087, "NDIS Approved for Home Modifications") and one NDIS cleaning/cooking provider (LEAD-090)
- Batch size: **8 leads** (LEAD-085 to LEAD-092)
- Evidence: Meta Ad Library (`active_status=active`, `country=AU`, `search_type=keyword_unordered`, `q=ndis brisbane`, sorted by total impressions) and each advertiser's own live pages, all read **2026-12-27**

## 1. Why this market and niche
- Market rotation: runs 1-11 covered Ireland, the UK (London), Dubai, Toronto, Melbourne, Austin, India (five batches) and New Zealand (Auckland). **Brisbane is a new city** and the first Australian market outside Melbourne.
- Niche rotation: 11 verticals used so far (dental, medical aesthetics, legal, solar, construction, physio, home services, fitness/Pilates and others). **Disability and community care (NDIS) had not been used**, and it is a market where the advertiser profile matches our offer exactly: a registered provider, a vacancy or a capacity offer, a website, and a paid ad that sends the click somewhere generic.
- The offer that NDIS providers actually buy: **allocated capacity and vacancy enquiries**. That makes the ad-to-page path the product, which is what this batch audits.

## 2. Query method (and what did not work)
- `singapore tuition` (first market attempt, country=SG) returned large edtech and international schools at the top of the impression sort - Geniebook, TuitionHero, Impact Family International School - and almost no independent centre with a website worth auditing. **Singapore was abandoned inside scouting; no lead from it was packaged.**
- `cape town vet` (country=ZA) returned a school, a car-rental company, a rescue charity and a national supplement brand. Keyword matching in that market was too loose to be useful. **Cape Town was abandoned inside scouting; no lead from it was packaged.**
- `brisbane vet` (country=AU) returned 30 chunks of national long-form advertorials. Impression sort rewards national spend, so a city keyword alone is not enough in Australia.
- **What worked:** `ndis brisbane` with `keyword_unordered`. "NDIS" is a term no global brand uses, and "brisbane" anchors it to the city, so the result set was almost entirely local providers and NDIS-adjacent trades. Seven chunks, five of them read.
- Note for the next Australian batch: the two-word rule from the NZ runs holds, and an **acronym that only exists in the target market** (NDIS, DVA, SIL, SDA) is stronger than an industry word.

## 3. Selection rules applied
Included: a registered or self-described NDIS provider, or an NDIS-adjacent trade, with **at least one active ad**, an offer a family or a support coordinator can act on, and either a published email address or a single named decision-maker.
Excluded this run, with reasons:
- **Endeavour Foundation** - national charity-scale advertiser (SDA/SIL across Queensland, UTM-tracked campaign); out of scope for an $350-750/mo offer.
- **Sleep Electric** (adjustable beds, Brisbane North and South ads) - both ads click to `fb.me` with no website destination at all. There is no ad-to-page path to audit, only a missing one; held back rather than packaged with an invented defect.
- **Alligator Cleaning Services** - cleaning business buying on an NDIS keyword but with no NDIS or disability content in the ad or the offer; did not fit the batch.
- **Gold Star Bathrooms** was kept despite being a renovator because the paid ad itself claims "✓ NDIS Approved for Home Modifications" - the batch is coherent on the NDIS claim, not on the industry label.

## 4. Leads packaged

| ID | Business | City | Ads observed | Primary defect | Channel |
|---|---|---|---|---|---|
| LEAD-085 | Ambition Health Group | Brisbane (also Melbourne, Sydney) | 4+ active, all to the homepage | SIL ad lands on the homepage; B2B staffing ad carries the participant-facing preview | Email `info@ambitionhealthgroup.au` |
| LEAD-086 | Aussie Bridge Care | Brisbane | Park Ridge SIL property ad | Copy names `sil-vacancies.php#book-inspection`, the click opens `property-park-ridge.php`; card promises Logan/Ipswich | Email `info@aussiebridgecare.com.au` |
| LEAD-087 | Gold Star Bathrooms | Brisbane | Bathroom renovation ad | Ad says "over 30+ years", site says "20+" and "Since 2005"; 3 weeks vs six weeks on one page | LinkedIn (no email published) |
| LEAD-088 | Care to Change | Brisbane | SIL homes ad | "SIL homes available now" clicks to the services category page, not a vacancy | Email `info@caretochange.com.au` |
| LEAD-089 | Adventure Support | North Brisbane | 2 active, both to the homepage | Ads say "Redcliffe to Caboolture", the page names neither; no dates, no prices | LinkedIn (no email published) |
| LEAD-090 | Care and Culinary | Gold Coast | NDIS cleaning ad | Card says "Gold Coast & Brisbane", destination is the Gold Coast page only | Email `info@careandculinary.com.au` |
| LEAD-091 | United Disability Care | Brisbane-targeted | Angle Vale SIL vacancy ad | Copy says Adelaide's north, card headline says Brisbane, click opens a `vacancies_sa` URL | LinkedIn (no email verified) |
| LEAD-092 | XTEND Health | Brisbane (also Perth) | OT capacity ad | Only destination is a Splose public form with a UUID; "Call now" button with no phone number | LinkedIn (no email verified) |

Every defect in the table is quoted verbatim in the matching package, with the ad copy and the destination URL printed beside it.

## 5. Compliance basis (Australia)
- **Spam Act 2003 (Cth)**: four of the eight messages are prepared for an address the business publishes for enquiries (`info@` on a contact page, or an address printed in the ad itself). The other four are LinkedIn only, because no address was published or verified. Accurate sender identification ("Vamsi, Smart Pursuit"), a relevant message, and a working opt-out in every message. No purchased lists, no pattern-built addresses, no harvested personal addresses.
- **Privacy Act 1988 (Cth) / Australian Privacy Principles**: this note records what was read and when; nothing about an individual is stored beyond a business contact address the business publishes.
- **NDIS-specific care taken**: no statement is made about a provider's registration status, pricing compliance, practice standards or the accuracy of any NDIS claim. The audit quotes what the advertiser prints and leaves the regulatory question to the advertiser.
- No claim in any package touches mobile layout, page speed, Core Web Vitals, TLS/certificate state, security, conversion rate, traffic or lost revenue. None of it was measured.

## 6. Dedup check
`grep` over `leads_tracker.csv` for each root domain, each phone number and each business name + city, against LEAD-001 to LEAD-084: **0 matches**. No Brisbane or Queensland lead existed before this run; the only Australian rows were Melbourne (run 8) and none of these businesses appear in them.

## 7. Held back (for the next Australian batch)
- **Sleep Electric** - two Brisbane ads, both to `fb.me`, no website. Worth a second look only if a site is published.
- **Endeavour Foundation** - size, not fit.
- **United Disability Care's other state pages** (`vacancies_sa`, and whatever exists for QLD) - the pattern of state-mismatched cards suggests more than one ad is affected; one lead is enough for this run.
- **Ambition Health Group's Melbourne and Sydney variants** - same advertiser, same homepage; no second package.
- **Care to Change / Aussie Bridge Care / UDC vacancy inventories** - vacancy counts and suburbs change weekly, so every property page must be re-read on the send date.

## 8. Batch size rationale
Eight, which is the run-11 size and above the six norm. Reason: the `ndis brisbane` sweep returned enough qualifying local advertisers in five chunks to package eight without padding, and eight keeps the batch at the same size as the NZ batch so the pipeline comparison in run 13 is like-for-like. Two scouting attempts (Singapore, Cape Town) were abandoned before packaging rather than filled with weak leads - see §2.

## 9. Send state
- **Nothing has been sent in this run.** Four Gmail drafts were created (085, 086, 088, 090); four packages are LinkedIn-only (087, 089, 091, 092).
- Planned outreach date for all eight: **2027-01-05**, after the New Year close, with every page re-read on the day.
- Known state of earlier batches at the time of writing: the run-10 and run-11 drafts appear in `in:sent` (sent 2026-12-27 between 10:37 and 12:14 +0530), and their tracker rows were corrected to `Sent` in this run's reconciliation pass - see the run-12 entry in `project_status.md`.
