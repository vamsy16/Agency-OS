# Ads-Sales Run — Active-Advertiser Audit: Auto care / car detailing & PPF, Dubai, UAE
- Run: 1 of the `Run ads-sales` motion (batch 6 overall)
- Date: 2026-12-26
- Agents: 01 Lead Research & Market Scanner (ads-sales mode) → 05 Outreach & Sales Closer (ad-fix mode) → 03 Brand QA
- Output: LEAD-041 to LEAD-050 (`01_sales_pipeline/outreach_drafts/LEAD-04*_dubai.md`, `LEAD-050_tarkeeb_wa_tarteeb_dubai.md`)
- Lead_Type for every lead in this batch: **`Active_Advertiser`**
- Currency: **USD only** (UAE = international column). Language: **English only**.

## 1. Coverage read (done before any research)

Tracker read at the start of this run: **40 rows, 11 columns**, all `General_SEO`.

| Run | Industry | Market | Lead_Type |
|---|---|---|---|
| 5 | Legal services / boutique law firms | London, UK | General_SEO |
| 4 | B2B SaaS | Austin, USA | General_SEO |
| 3 | Interior design | Bengaluru, India | General_SEO |
| 2 | Skin & aesthetic clinics | Bengaluru, India | General_SEO |
| 1 | Dental clinics | Bengaluru, India | General_SEO |

- **Industries present anywhere in the tracker:** dental, dermatology/skin, interior design, physiotherapy, IT services, cafe, boutique hotel, B2B SaaS, legal services. Auto care does not appear in any form.
- **Markets present anywhere in the tracker:** India (Bengaluru 16, Mumbai 1, Pune 1, Hyderabad 1, Jaipur 1), USA (10), UK (10). **The UAE and the Gulf appear nowhere.**
- **Pairs rejected as recent:** legal/London, B2B SaaS/Austin, interior/Bengaluru, skin/Bengaluru, dental/Bengaluru.

**Pair chosen: Auto care / car detailing, PPF & tinting studios — Dubai, UAE.** First time this motion has run at all, first never-used vertical since B2B SaaS, and the first Gulf market in the pipeline. It is also the vertical where paid social is the primary acquisition channel in this city, which is exactly what §5.11 is for.

## 2. Ad verification (Rule 1 — verified active advertisers only)

Source: **Meta Ad Library**, country filter United Arab Emirates, `active_status=active`, checked **2026-12-26**. Queries used: `dubai property`, `dubai apartments`, `off plan dubai`, `ceramic coating dubai`, `car detailing dubai`, `car wrap dubai`, `car tinting dubai`.

Every lead below was seen with an **Active** badge, an ad start date and a library ID at the time of the check. Nothing is inferred: no business was logged because it "probably advertises".

Dropped during the scan (not advertiser-verified, wrong market, or not a fit): Alibaba.com, ACE Group (Noida), Casagrand (Chennai), Property Finder, dubizzle, Dubai Islamic Bank, Mercure Hotel Dubai (dedicated landing page — funnel already clean), Anulom (India), KeepSecure (different vertical), Pinoy Used Car (car sales with regulated finance claims — excluded as an ad-category risk), ADNOC Distribution (national brand), bnzcarcustom2 (Instagram-only, no business identity), Washshark and The Tint Experts (verified ads but no published phone, email or website of any kind).

## 3. The market finding that shapes this batch

Of roughly 40 active Dubai auto-care ads reviewed, **almost every CTA is a WhatsApp deep link (`api.whatsapp.com/...`) or a Facebook lead form (`fb.me`)**. Even studios that own a real website — Texas Pro, Dar Al Madina, Nanoz, MasterClass — send paid clicks somewhere else. That is the leak this batch sells against: the ad buys the click, then the click dies in a messaging inbox with no page, no offer terms and no conversion event.

It also explains the contactability spread: only **three of the ten** publish an email address. Those three get Gmail drafts. The other seven are LinkedIn-first per `AGENTS.md` §5.11 Rule 6 and the UAE compliance note in §5.9 — **no cold WhatsApp or SMS outside India** — so no message was invented and no address was pattern-built.

## 4. The ten advertisers

| ID | Advertiser | Verified ad (library ID, start, CTA) | Contact (as published) | Offer |
|---|---|---|---|---|
| 041 | AK7 Detailing / AK7 Auto Services | 1444185274497513, 2026-11-22, "Send WhatsApp message"; second page `autoak7` also active | +971 4 320 5762 | Starter Growth $350 |
| 042 | Texas Pro Auto Detailing | 1420486593487506, 2026-11-07, Facebook lead form | info@texasprodxb.com · +971 52 292 9359 | Starter Growth $350 |
| 043 | Dar Al Madina Garage LLC | 1188876216822170, 2026-11-10, WhatsApp | info@almadinagarage.com · +971 54 9955 015 | Full-Stack Scale $750 |
| 044 | Nanoz (Nano Car Tinting) | 1068794942784289, 2026-10-12, "Visit Instagram profile" | info@nanoz.ae · +971 54 399 9550 | Full-Stack Scale $750 |
| 045 | Lush Car Detailing | 691477300281922, 2025-06-05, "Send message" | 055 248 5450 | Starter Growth $350 |
| 046 | Premium CarHub Auto Accessories | 1229833822608976, 2026-02-27, Messenger / `fb.me` | 0529048772 · 0529048773 | Starter Growth $350 |
| 047 | Arrogate Auto Services | 1193444829912789, 2026-11-03, "Visit Instagram profile" | 0543304606 | Full-Stack Scale $750 |
| 048 | MasterClass Automotive | 1097001396247343, 2026-09-14, WhatsApp | Facebook page only (Al Quoz 3, Dubai) | Starter Growth $350 |
| 049 | Detail Dubai Car Washing & Detailing | 1396329329316009, 2026-09-27 + 2258319451665564, 2026-05-25, WhatsApp | Facebook page only | Starter Growth $350 |
| 050 | Tarkeeb Wa Tarteeb | 1037046766119137, 2026-12-16, WhatsApp | Facebook page only (Al Quoz, Dubai) | Full-Stack Scale $750 |

Leak summary per lead (ad-level evidence is quoted in each package):

- **041** — an ad whose headline offer is "for the month of JUNE" is still active in December; WhatsApp-only CTA for an AED 11,999 claim plus a 10-year guarantee; two pages (`AK7 Detailing`, `AK7 Auto Services`) both buying the same PPF audience.
- **042** — paid clicks go to a Facebook lead form, so texasprodxb.com never sees them; the ad's "20% off XPEL PPF + free interior ceramic coating this month" has no matching offer page on the site; the homepage renders the same two hero slides and the same seven-service grid three times before any CTA.
- **043** — the URL printed inside the ad is malformed (`https://( www.almadinagarage.com/service/ )`); the ad's button bypasses the site's own `/appointment-form`; the contact page's Email button points at `info@almadinahgarage.com` while the visible address is `info@almadinagarage.com` (different domain).
- **044** — CTA is "Visit Instagram profile" while the ad copy prints nanoz.ae; one creative carries ten services and three Maps links with no single offer; the site's 4.7 / 2,854-review proof is absent from the ad that pays for the traffic.
- **045** — Messenger-only CTA for an AED 299 package; the same creative has run since 2025-06-05 (18 months); "Satisfaction guaranteed!" with no terms or exclusions.
- **046** — two different WhatsApp numbers across its active ads; `fb.me` lead forms throughout; ten services and a separate AED 1,250 combo offer with no page that explains either.
- **047** — the ad body is duplicated in Arabic and English back-to-back; CTA is an Instagram profile, not a booking or price page; an ad carrying "National Day offers" has stayed active three weeks past UAE National Day (2 December).
- **048** — "Exclusive December offers" has been running since 14 September; WhatsApp-only CTA with no offer terms; the only location given is "Al Quoz 3, Dubai" (no address, map, hours).
- **049** — two ads run side by side: one specific product (starlight headliner), one five-line adjective block with no offer, price or named service; neither has a website destination; "Convenient service at any time" and "Protection and shine that lasts long" carry no specifics.
- **050** — a bespoke Lamborghini/Mansory build advertised with only "send us a WhatsApp message"; no case-study page, spec sheet or booking path; "OEM-Level Workmanship" and "showroom-quality finish" with no warranty terms or price band.

## 5. Dedup log (three points, both lead types, plus mailbox)

- **Point 1 — root domain** (`texasprodxb.com`, `almadinagarage.com`, `nanoz.ae`, plus the brand names) against all 40 rows and every existing draft filename: **0 matches**.
- **Point 2 — last-10-digit phone** (43205762, 522929359, 549955015, 543999550, 2485450, 529048773, 543304606): **0 matches**.
- **Point 3 — business name + city** (AK7, Lush, Premium CarHub, Arrogate, MasterClass, Detail Dubai, Tarkeeb, Nanoz, Texas Pro, Dar Al Madina, + `Dubai, UAE`): **0 matches**. No row anywhere contains `auto`, `detailing`, `ppf`, `garage`, `dubai` or `uae`.
- **Mailbox check** — Gmail `in:anywhere` across the three domains and the eleven brand names (spam and trash included): **0 messages**. No prior contact with any of these advertisers.
- **Cross-motion check** — the 40 existing rows are all `General_SEO`; none of these businesses appears under either `Lead_Type`. Ten new unique advertisers, no duplicates.

## 6. Channel and compliance plan

- **Email + LinkedIn (3):** 042 Texas Pro, 043 Dar Al Madina, 044 Nanoz — published mailbox, Gmail draft created.
- **LinkedIn-first (4):** 041 AK7, 045 Lush, 046 Premium CarHub, 047 Arrogate — phone published, no email; no address invented.
- **No published contact (3):** 048 MasterClass, 049 Detail Dubai, 050 Tarkeeb — Facebook page only. Held for a named-owner LinkedIn search before any message goes out.
- **Compliance basis:** UAE PDPL (Federal Decree-Law No. 45 of 2021) + TDRA anti-spam guidance — business-to-business email to a corporate subscriber on a legitimate-interest basis, sender identified, one working opt-out, specific relevance rationale in each message. **No cold WhatsApp, SMS or Messenger outreach** outside India (`AGENTS.md` §5.9); WhatsApp appears only as a reply channel after inbound interest.
- **Send window:** 09:00–12:00 Asia/Dubai, Sunday–Thursday (10:30–13:30 IST). Friday and Saturday are the UAE weekend.
- **Timing note:** planned outreach 2026-12-28 → FU1 2026-12-31 → FU2 2027-01-05. 1 January is a public holiday in the UAE, so FU1 will likely land in a quiet inbox; that is seasonal, not a signal.

## 7. Handoff

- Tracker: LEAD-041 to LEAD-050 appended as `Active_Advertiser`, `Outreach_Status=Drafted`, `Next_Followup_Date` empty.
- Gmail drafts: three (042, 043, 044). Nothing sent, nothing scheduled.
- Re-verify every ad library ID and start date before sending — Meta campaigns stop and start weekly, and a stopped ad changes the pitch from "your live ad" to "your last campaign".
- Next `Run ads-sales` must pick a different industry + market pair; auto care / Dubai is now covered.
