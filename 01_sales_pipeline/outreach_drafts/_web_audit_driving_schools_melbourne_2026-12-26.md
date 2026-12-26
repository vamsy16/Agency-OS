# Web Audit — Driving schools, Melbourne, Australia — 2026-12-26

- Run: **`Run web-sales`** (no count/industry/location given) → explicit service command, `Lead_Type = Web_Design`
- Batch: **LEAD-061 to LEAD-070** (10 leads, default count)
- Market: **Melbourne, Australia** · Industry: **Driving instruction / driving schools**
- Currency: **USD** (`$350` Starter Growth / `$750` Full-Stack Scale) — Australia is a USD market under `packages_pricing.md`
- Language: English (also the local language — no translation caveat this run)
- Evidence checked: **2026-12-26**, page by page, on the live site
- Tracker after run: 70 rows × 11 columns (40 `General_SEO`, 10 `Paid_Ads`, 10 `SEO_Local`, 10 `Web_Design`)

---

## 1. Coverage read (§5.9 Rule 1, run before choosing anything)

Read from `leads_tracker.csv` (60 rows at start) and the `project_status.md` Run Log:

| Run | Command | Industry | Market | `Lead_Type` |
|---|---|---|---|---|
| 3 | `Run daily` | Interior design studios | Bengaluru, India | `General_SEO` |
| 4 | `Run daily` | B2B SaaS | Austin, USA | `General_SEO` |
| 5 | `Run daily` | Boutique law firms | London, UK | `General_SEO` |
| 6 | `Run ads-sales` | Auto care / PPF studios | Dubai, UAE | `Paid_Ads` |
| 7 | `Run seo-sales` | Optometry / eye care | Toronto, Canada | `SEO_Local` |

- **`Web_Design` has never been run** — this is the first batch, so the motion itself carries no history to avoid.
- **Industries in the tracker:** dental, skin/aesthetic, interior design, B2B SaaS, legal, auto care, optometry, plus four single seed rows (boutique hotel Jaipur, cafe Pune, IT Hyderabad, physiotherapy Mumbai). Driving instruction appears **nowhere**.
- **Markets in the tracker:** India, USA, UK, UAE, Canada. **Australia: zero rows** — the country has never been worked by any motion.
- Rejected pairs:

| Pair considered | Rejected because |
|---|---|
| Dental clinics / Melbourne | Dental already worked six times (Bengaluru) — a returning industry needs a genuinely new market, and a never-used industry was available |
| Physiotherapy / Melbourne | Physiotherapy already exists once (Mumbai seed row) — legal, but lower priority than a never-used industry |
| Law firms / Melbourne | Legal was run 5 (London) and is the nearest repeat |
| Boutique hotels / Melbourne | One boutique-hotel row already exists (Jaipur), and hotel sites convert on a booking engine rather than a small-school booking path |
| Veterinary clinics / Melbourne | Never used and viable, but the driving-school pool offered far more of the exact defect type this motion needs (`#` links, dated copyright, image-only navigation) at owner-operated scale |

**Chosen: driving instruction businesses in Melbourne, Australia.** Owner-operated, one to six instructors, sells a booking (lesson or test package) that the site is supposed to capture, and the cohort is dense enough that the same defect pattern repeats across independent operators rather than one bad template.

## 2. Evidence method — and what it cannot see (read before using any quote)

**Checked on 2026-12-26, per site:** the homepage and at least one internal page (contact or pricing), read as rendered text with **link targets, image alt text and headings preserved**. That means the following are quotable, and are what every gap below is drawn from:

- navigation/CTA anchors whose target is `#`, or image-only links with empty alt text;
- internal links that still point at `http://` on a page served over `https://`;
- section headings followed by nothing, or literal template text ("Add Your Heading Text Here");
- dated or contradictory copyright lines, and raw CMS/theme artefacts rendered as visible text;
- price and contact blocks that contradict each other or leave out the address, hours or a phone number;
- an asset or og:image served from a staging or third-party host.

**Not verifiable from this environment, therefore never claimed, for any lead in this batch:**
- **`Mobile break`** — no viewport or CSS measurement was taken, so no claim is made about layout, tap targets or responsiveness.
- **Certificate/TLS state** and mixed-content console warnings — a page that loads without a warning is not evidence of a clean cert, so `Outdated build` is only used where the defect is visible in the page text itself.
- Load speed, Lighthouse/Core Web Vitals, browser console errors, and anything behind a login (booking back-ends, Squarespace/Wix editors).
- **A missing image is not claimed as broken.** Where the page-extraction layer stripped an embedded image the placeholder marker it leaves behind was ignored and not used as evidence.

Every gap below is quoted text, an anchor target, or an absent required element that was looked for and not found on the page named.

## 3. Candidate log (14 reviewed → 10 kept, 4 dropped)

| Business | URL | Outcome |
|---|---|---|
| My Instructor Driving School | myinstructordrivingschool.com.au | **Kept** — homepage ends with the Elementor default heading "Add Your Heading Text Here"; the price section is empty; og:image served from `rnf.fce.mycrazydomains.me` |
| Melbourne Driving School | melbournedrivingschool.com.au | **Kept** — navigation is GIF images with no text links; "Copyright 2009" on the contact page vs "Copyright 2021" on the homepage; `.htm` legacy pages |
| Werribee Driving School | drivingschoolwerribee.com.au | **Kept** — headings render letter-spaced (`C    o    n    t    a    c    t       u    s`); "Book Your Lesson Now" links to the homepage itself; the hero block repeats twice; "1+ years of experience" |
| Cranbourne Driving School | cranbournedrivingschool.com | **Kept** — `[more...](#)` and `[Menu](#)` in the nav; a services table of empty cells; no phone number anywhere on the homepage |
| Vanson Driving School | vansondrivingschool.com.au | **Kept** — slider arrows target `#`; a COVID-19 notice still on the homepage; every internal link is `http://` on an `https` page |
| Ritchie's Driving School | ritchies-drivingschool.com.au | **Kept** — homepage has no phone, address or hours; its only conversion control is an image with empty alt; internal links point to `http://` |
| Darshan Driving School | darshandrivingschool.com.au | **Kept** — the four headline counters render as "0+"; "We Give Best Guidence"; the same icon file is used twice in adjacent cards |
| Melbourne Outer Eastern Driving School | melbourneoutereasterndrivingschool.com.au | **Kept** — an image whose alt text is literally "(placeholder)"; no email address, hours or form anywhere (phone only) |
| Vicky Driving School | vickydrivingschool.com.au | **Kept** — the raw CMS artefact "Home2025-09-04T02:06:17+10:00" renders as the first line of the page; "Read our google reviewsby our young drivers"; "International students Discounts%" |
| Adventure Drive School | adventuredriveschool.com.au | **Kept** — two conflicting price lists with identical labels ("3 Lessons x 60 Minutes" at both $220 and $240); typo "1 Lesson x 90 Minutess"; no street address or hours on the homepage or the contact page |
| PLUSS School of Driving | pluss.com.au | Dropped — real defects (an empty "Learn to Drive" heading, the same sentence repeated under three services) but only one of them costs a booking; the site also publishes no email and no phone on the homepage, leaving a single usable gap. Held as the verified 11th |
| Drive Well Drive School | drivewell.au | Dropped — Wix build with a working shop, contact form, phone and hours; no two defects found |
| Royal Driving School Melbourne | royaldrivingschoolmelbourne.com.au | Dropped — recently rebuilt: booking page, callback form, per-service and per-suburb URLs. No defects to quote |
| Alex Driving School | alexdrivingschool.com.au | Dropped — clean modern build with a booking form on every page |
| Washington's Drive School | washingtonsdriveschool.com.au | Dropped — clean build, live price matrix, working enquiry path |

Also logged as unverifiable and **not** pursued: `junctionoptometrists.com`-style erroring homepages are `Web_Design` leads in principle, but a site that does not load cannot yield the two quoted defects this motion requires, so nothing was added on that basis.

## 4. The ten leads

| ID | Business | URL | Defect 1 (quoted) | Defect 2 (quoted) | Defect 3 | Contact (published) | Offer |
|---|---|---|---|---|---|---|---|
| 061 | My Instructor Driving School | myinstructordrivingschool.com.au | "## Add Your Heading Text Here" closes the homepage | "## MY INSTRUCTOR DRIVING SCHOOL PRICE" followed only by "call us for enquiries & bookings" | og:image on /contact-us/ served from `rnf.fce.mycrazydomains.me` | 03 9460 9339 · 0422 831 025 · no email verified | $350 |
| 062 | Melbourne Driving School | melbournedrivingschool.com.au | nav is 6 GIF images, no text links | "Copyright 2009" (contact) vs "Copyright 2021" (home) | every page is `.htm` | richard@melbournedrivingschool.com.au · 0414 771 101 | $750 |
| 063 | Werribee Driving School | drivingschoolwerribee.com.au | "Book Your Lesson Now" → `https://drivingschoolwerribee.com.au/` (the page you are on) | headings render letter-spaced | hero block repeated twice; "1+" years of experience | drivingschoolwerribee@gmail.com · 1300 875 237 | $750 |
| 064 | Cranbourne Driving School | cranbournedrivingschool.com | `[more...](#)` in the nav | services table of empty cells | no phone anywhere on the homepage | mgissing2@gmail.com · 0434 177 807 | $350 |
| 065 | Vanson Driving School | vansondrivingschool.com.au | slider arrows are `[Previous](#)` / `[Next](#)` | COVID-19 vaccination notice still live | internal links `http://` on an `https` page | gary61@hotmail.com · 0425 838 325 | $350 |
| 066 | Ritchie's Driving School | ritchies-drivingschool.com.au | no phone, address or hours on the homepage | only CTA is `images/call-us.png` with empty alt | suburb links point at `http://` | info@ritchiesdrivingschool.com.au · 0400 110 858 | $750 |
| 067 | Darshan Driving School | darshandrivingschool.com.au | four counters read "0+" | "We Give Best Guidence" | same icon reused in adjacent cards | info@darshandrivingschool.com.au · 0431 336 996 | $750 |
| 068 | Melbourne Outer Eastern Driving School | melbourneoutereasterndrivingschool.com.au | image alt is literally "(placeholder)" | no email, hours or form anywhere | contact is a mobile + a landline only | 0423 164 943 · 9884 1868 · no email | $350 |
| 069 | Vicky Driving School | vickydrivingschool.com.au | first line of the page is "Home2025-09-04T02:06:17+10:00" | "Read our google reviewsby our young drivers" | "International students Discounts%" | 1300 950 705 · no email verified | $750 |
| 070 | Adventure Drive School | adventuredriveschool.com.au | two price lists, identical labels, different prices ("3 Lessons x 60 Minutes" $220 and $240) | "1 Lesson x 90 Minutess" | no street address or hours on the site | admin@adventuredriveschool.com.au · 0414 201 503 | $350 |

## 5. Deduplication log (§5.8 Rule 1 + Rule 2)

- **Domains (10):** ritchies-drivingschool.com.au, melbournedrivingschool.com.au, drivingschoolwerribee.com.au, cranbournedrivingschool.com, adventuredriveschool.com.au, darshandrivingschool.com.au, vansondrivingschool.com.au, melbourneoutereasterndrivingschool.com.au, myinstructordrivingschool.com.au, vickydrivingschool.com.au → **0 matches each** against all 60 rows.
- **Phones (last 10 digits):** 0400110858, 0414771101, 1300875237, 0434177807, 0414201503, 0431336996, 0425838325, 0423164943, 0394609339, 1300950705 → **0 matches each**.
- **Name + city:** zero rows contain `driv`, `driving`, `Melbourne` or `Australia` in `Niche`, `Business_Name` or `City`, so point (c) cannot match; each business name was still checked against all 60 rows (0 hits, including the 10 token strings).
- **Gmail `in:anywhere`** (spam and trash included) across all ten domains: **0 messages**. No prior draft, scheduled send or thread exists.
- Result: **10 candidates, 10 unique leads, 0 skips for duplication.** The four drops in §3 are quality drops, not duplicates.

## 6. Channel, compliance and timing

- **Basis:** Australia's **Spam Act 2003** — inferred consent where the business conspicuously publishes its address for enquiries and the message is relevant to that person's role; accurate sender identification; a functional unsubscribe; no address harvesting or purchased lists.
- **Address sources:** five clinics publish an address on their own site (062, 063, 064, 065, 066, 067, 070 — seven, in fact). No address was verified for 061, 068 or 069, so those three are **LinkedIn-first with the published phone number**; no address is invented, and no pattern (`info@`) is guessed.
- **No cold DM** on Instagram, Facebook, LinkedIn or WhatsApp: Australian anti-spam rules require consent, so those profiles are evidence only. The pitch goes by email, or by a LinkedIn connection request where no mailbox exists.
- **Send window:** 09:00–11:30 Australia/Melbourne (04:30–07:00 IST), Monday–Thursday. Planned outreach **2027-01-05** — the first full business week of the Victorian school-holiday period, which is the peak season for learner bookings, so a launched site lands in front of buyers while demand is highest.
- **Currency:** USD only. No AUD figure appears in any draft; the only dollar amounts are the two USD tiers.

## 7. Handoff to Agent 05

- Ten packages: `LEAD-061_my_instructor_driving_school_melbourne.md` … `LEAD-070_adventure_drive_school_melbourne.md`.
- Each email opens with the quoted defect and its page, explains what it costs in booked lessons, and offers the revamp — a single landing-page fix at `$350` or a multi-page rebuild with a booking path at `$750`. No taste judgements ("dated", "ugly"), no security claims, no conversion-lift promises.
- 3-point dedup clean (§5); channel per lead in §4; nothing sent.

## 8. Gmail drafts created (drafts only — nothing sent)

| ID | Recipient | Draft ID |
|---|---|---|
| 062 | richard@melbournedrivingschool.com.au | `r2187248703231612564` |
| 063 | drivingschoolwerribee@gmail.com | `r-4249203061956047919` |
| 064 | mgissing2@gmail.com | `r4683569192961708763` |
| 065 | gary61@hotmail.com | `r2893008910012455987` |
| 066 | info@ritchiesdrivingschool.com.au | `r-7120181383207972263` |
| 067 | info@darshandrivingschool.com.au | `r5546932908756857445` |
| 070 | admin@adventuredriveschool.com.au | `r-2680186531582822974` |

**Held (no draft):** 061 My Instructor (no address verified), 068 Melbourne Outer Eastern (no email published), 069 Vicky (no contact route on the homepage). No address was guessed for any of the three.
