# SEO Audit — Optometry clinics, Toronto, Canada — 2026-12-26

- Run: **`Run seo-sales`** (no count/industry/location given) → explicit service command, `Lead_Type = SEO_Local`
- Batch: **LEAD-051 to LEAD-060** (10 leads, default count)
- Market: **Toronto, Canada** · Industry: **Optometry / eye-care clinics**
- Currency: **USD** (`$350` Starter Growth / `$750` Full-Stack Scale) — Canada is a USD market under `packages_pricing.md`
- Language: **English** (outreach is English-only in every market)
- Evidence checked: **2026-12-26** (all URLs fetched today; nothing quoted from memory)
- Tracker after run: 60 rows × 11 columns (40 `General_SEO`, 10 `Paid_Ads`, 10 `SEO_Local`)

---

## 1. Coverage read (§5.9 Rule 1, run before choosing anything)

Read from `leads_tracker.csv` (50 rows at start) and the `project_status.md` Run Log:

| Run | Command | Industry | Market |
|---|---|---|---|
| 1 | direct brief | Dental clinics | Bengaluru, India |
| 2 | `Run daily` | Skin & aesthetic clinics | Bengaluru, India |
| 3 | `Run daily` | Interior design studios | Bengaluru, India |
| 4 | `Run daily` | B2B SaaS | Austin, USA |
| 5 | `Run daily` | Boutique law firms | London, UK |
| 6 | `Run ads-sales` | Auto care / PPF studios | Dubai, UAE |

- **Industries in the last 5 runs:** skin clinics, interior design, B2B SaaS, legal, auto care. **Not used:** optometry/eye care, and every other vertical outside those.
- **Countries in the last 5 runs:** India, USA, UK, UAE. **Never used:** Canada.
- **One narrow collision:** `Physiotherapy Clinic` exists once (`Mumbai`, a seed row). Optometry is a different industry and Canada a different market, so there is no repeat pair and no same-market re-open — but it was logged here rather than ignored.

## 2. Pair chosen, and the pairs rejected

**Chosen: optometry (eye-care clinics) in Toronto, Canada.**

- Optometry is a maps/local-pack category: patients search "optometrist near me" / "eye exam Toronto", so a search-visibility gap has direct commercial cost — the service (`Local & Technical SEO`) fits the evidence that is actually observable.
- Canada has never appeared in the tracker; optometry has never appeared at all.
- The clinics are independent (single or two-to-three site practices), so the decision-maker is reachable and the buyer is the owner-optometrist.

Rejected pairs (and why):

| Pair considered | Rejected because |
|---|---|
| Dental clinics / Toronto | Dental already worked (Bengaluru, runs 1–2) — a returning industry needs a *new* market, and a fresher industry was available |
| Physiotherapy / Toronto | Physiotherapy already exists in the tracker (Mumbai) — legal, but lower priority than a never-used industry |
| Law firms / Toronto | Legal worked in the immediately preceding-1 run (London); §5.9 Rule 2 prefers never-used industries first |
| Auto care / Toronto | Auto care was the last run (Dubai) — the exact industry was the previous batch |
| Optometry / Vancouver or Montreal | Toronto gives the deepest pool of independent practices and English-only outreach works without a language caveat |

## 3. Evidence method and its limits (read this before using the gaps)

**What was checked, per clinic, on 2026-12-26:**
- The clinic's own homepage and its internal links (title tag, first H1, URL structure, whether services have their own URLs or are anchors on one page, booking destination, whether name/address/phone appear on the page).
- Public listings (the OSI/opto.com network directory) *only* to cross-check phone/hours where a NAP inconsistency is claimed — quoted as "your directory listing", never as a ranking position.

**What was NOT checked, and is therefore never claimed in the outreach:**
- No Google Maps/local-pack position and no organic rank position is asserted for any clinic. **The `Missing from local pack` gap type is not used in this batch at all.**
- No Search Console, Analytics, Lighthouse/Core Web Vitals or ad-account data exists for these businesses.
- No Google Business Profile dashboard, post history or review-response history was read (public profile pages were not reachable from this environment), so **`Unclaimed or thin GBP` is also not claimed.**
- No `LocalBusiness` schema inspection: page source beyond the rendered page was not available, so **`No local schema` is not claimed either.**

Every gap below is therefore one of: **`Weak title/meta`**, **`No location/service page`**, **`NAP inconsistency`**, **`Thin content / no internal links`** — all quoted from the live page. Each draft states the observation, never a rank.

## 4. Candidate verification log (16 reviewed → 10 kept, 6 dropped)

| Clinic | URL | Outcome |
|---|---|---|
| Scarborough Optometric Clinic | scarborougheyes.ca | **Kept** — homepage `<title>` is empty; every service is a same-page anchor; site states there is no online booking |
| Spadina Optometry | tcoptometry.com | **Kept** — title/H1 hijacked with Chinese gambling-spam text; flat `index-NN.html` URLs |
| 20/20 Eye Care | eyecare2020.ca | **Kept** — `Home - 20/20 Eye Care` title; location links are Elementor popups, not pages; same award/offer block repeated four times |
| North York Eye Clinic | northyorkeyeclinic.com | **Kept** — keyword-stuffed duplicated title; every service stacked on one page |
| Kingsway Eye Care | kingswayeyecare.com | **Kept** — title carries no city (city appears only in an H2); all services behind one anchor page; hero video fails to load |
| Rouge Optometry | rougeoptometry.com | **Kept** — brand-only title; single GoDaddy page; no civic address or postal code on the homepage |
| Chung & Tse Eye Care | chungandtseeyecare.com | **Kept** — title with no brand/city/service; "book appointment" goes to a locations list; two different service cards point to the same page |
| Yonge & College Optometry | yongecollegeoptometry.com | **Kept** — NAP inconsistency (site vs directory phone, Sunday hours); title without "optometrist"; "Book Appointment" goes to a location page |
| Finch Avenue Optometry | theeyedoctor.ca | **Kept** — title without the money keyword; the practice's main announcement is a PDF; hours block tells patients to check Google instead |
| See You Vision Care (Dr. Matthew Siu & Associates) | seeyouvisioncare.com | **Kept** — title names no brand; both clinics share one contact page and booking is a tab anchor |
| EyeQ Vision | eyeqvision.ca | Dropped — clean modern build, dedicated service pages, booking path and NAP all present |
| St. Clair Eye Clinic | stclairoptometrist.com | Dropped — strong title, per-service URLs, booking, NAP; no defensible gap |
| View Eye Care | vieweyecare.com | Dropped — strong title, service pages, booking, NAP |
| Fairlawn Eye Care | fairlawneyecare.com | Dropped — per-service city-slug pages and a clean title |
| Leslieville Optometry | leslievilleoptometry.com | Dropped — the domain now redirects to `fyidoctors.com` (joined a chain), so the independent-clinic premise fails |
| The Junction Optometrists | junctionoptometrists.com | Dropped — homepage returned **HTTP 500** twice; content could not be audited. Logged for a future run: an erroring homepage is a `Web_Design` lead, not an SEO one |
| Bloor West Optometry | isee2020.ca | **Held** (verified alternative) — homepage still carries Dr. Mierzynski's "I have decided to retire in June 2026" notice six months on. Sharp gap, but no published email or phone, and the batch already had three LinkedIn-first leads. Re-run candidate for Toronto |
| The Junction EyeQ / DeSouza Optometry | desouzaoptometry.com | Dropped — booking, NAP, review proof and a keyword-rich title all present |

## 5. The ten leads

| ID | Clinic | URL | Quoted gap 1 | Quoted gap 2 | Quoted gap 3 | Contact (published) | Offer |
|---|---|---|---|---|---|---|---|
| 051 | Scarborough Optometric Clinic | scarborougheyes.ca | `<title>` empty | all services on `/#services--…` anchors | "there is no online booking system" | doctor@scarborougheyes.ca · (416) 290-0030 | $350 |
| 052 | Spadina Optometry | tcoptometry.com | title/H1 = Chinese gambling spam | `index-75.html` style URLs | no email on site (LinkedIn-first) | 416-703-2797 | $350 |
| 053 | 20/20 Eye Care | eyecare2020.ca | `Home - 20/20 Eye Care` | location links are popups | award block repeated 4× | toronto@eyecare2020.ca · 416-469-0814 | $750 (4 clinics) |
| 054 | North York Eye Clinic | northyorkeyeclinic.com | `Eye Clinic, Eye Exam - North York Eye Clinic - North York, Ontario` | all services on one page | stray "." lines in copy | info@northyorkeyeclinic.com · 647-352-5553 | $350 |
| 055 | Kingsway Eye Care | kingswayeyecare.com | title has no city | services behind `/etobicoke-optometry-services/#…` | hero video "Media error" | info@kingswayeyecare.com · 647-748-1788 | $350 |
| 056 | Rouge Optometry | rougeoptometry.com | `Rouge Optometry` only | one page, no service URLs | no civic address/postal on homepage | info@rougeoptometry.com · 416-724-9393 | $350 |
| 057 | Chung & Tse Eye Care | chungandtseeyecare.com | title has no brand/city/service | "book appointment" → `/en/locations` | two cards → same service page | LinkedIn-first · (416) 971-8355 | $750 (3 clinics) |
| 058 | Yonge & College Optometry | yongecollegeoptometry.com | site phone ≠ directory phone | Sunday hours disagree | title without "optometrist" | info@yongecollegeoptometry.com · (647) 360-5742 | $350 |
| 059 | Finch Avenue Optometry | theeyedoctor.ca | title lacks "optometrist"/"eye exam" | announcement is a PDF | hours block defers to Google | info@finchavenueoptometry.ca · 416-222-7788 | $350 |
| 060 | See You Vision Care | seeyouvisioncare.com | title names no brand | booking is a tab anchor on one shared contact page | section headings inconsistent ("lASER CONsultation") | info@drmatthewsiu.com · 416-928-9000 | $350 |

## 6. Deduplication log (§5.8 Rule 1 + Rule 2)

- **Domain tokens checked against all 50 existing rows:** `scarborougheyes`, `tcoptometry`, `eyecare2020`, `northyorkeyeclinic`, `kingswayeyecare`, `rougeoptometry`, `chungandtse`, `yongecollegeoptometry`, `theeyedoctor`, `seeyouvisioncare`, `isee2020`, `drmatthewsiu` → **0 matches each**.
- **Phones (last 10 digits):** 4162900030, 4164690814, 6473525553, 6477481788, 4167249393, 6473605742, 4162227788, 4169289000, 4167032797, 4169718355 → **0 matches each**.
- **Name + city:** no `Toronto` row and no `optometr` row existed in the tracker before this batch, so no point (c) match is possible; each clinic was still checked against the 50 rows by name.
- **Gmail `in:anywhere`** (spam/trash included) for all ten domains → **0 messages**. The Osis/opto.com and Medimap listings found during research are directories, not prior outreach.
- Result: **10 candidates, 10 unique leads, 0 skips from duplication** (the six drops in §4 were quality/dedup-of-premise reasons, not duplicate matches).

## 7. Channel, compliance and timing

- **Basis:** CASL — cold email only to an address the business **conspicuously publishes** for business enquiries and only where the message is relevant to that person's role; sender identified, physical address and a working unsubscribe in the body. No purchased lists, no pattern-built addresses.
- **Where the address came from:** five clinics publish it on their own site (051, 054, 058, 059, 060); three are published in the OSI/opto.com network directory (053, 055, 056) and are flagged `[CONFIRM]` in the draft header — the clinic's site obfuscates or omits the address.
- **No address published → LinkedIn-first, no invention:** 052 (Spadina), 057 (Chung & Tse). 060 and 053 keep an email but would also take a LinkedIn DM.
- **No cold DM** on Instagram, Facebook, LinkedIn or WhatsApp — those profiles are evidence only; the pitch goes by email or a LinkedIn connection request.
- **Send window:** 09:00–11:30 America/Toronto, Monday–Thursday (19:30–22:00 IST). The 25 Dec 2026 – 1 Jan 2027 holiday week is a quiet period, so planned outreach is **2027-01-05** (the first full business week), Follow-Up 1 **2027-01-08** and Follow-Up 2 **2027-01-13**; a quiet reply window before then is seasonal, not a signal.
- **Currency:** CAD is never used — Canada is a **USD** market in this repo (`packages_pricing.md`); one currency per draft, no FX interpolation.

## 8. Handoff to Agent 05

- Ten packages written: `LEAD-051_scarborough_optometric_clinic_toronto.md` … `LEAD-060_see_you_vision_care_toronto.md`.
- The pitch in every package: the quoted title/URL/NAP observation, what it costs the clinic in a "near me" search, and the fix order — never a ranking promise and never a traffic estimate.
- 3-point dedup ran clean (§6). Channel per lead is in the table above; plain-email leads get a Gmail draft, the rest are LinkedIn-first with the phone number included.
