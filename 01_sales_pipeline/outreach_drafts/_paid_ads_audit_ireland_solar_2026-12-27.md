# Paid-Ads Audit & Reply Scan — Ireland (Solar PV / Home Energy Retrofit)
- Run: **10 (`Run ads-sales`)**
- Date of evidence collection: **2026-12-27** (sandbox clock 03:38 UTC)
- Branch: `arena/99a62548-agency-os` (branched from `main` @ `7479372`)
- Agent: 05 Outreach & Sales Closer (web-sales mode), QA by 03 Brand QA & Compliance Inspector
- Lead_Type of this batch: **Paid_Ads**
- Market/Country: **Ireland** (new market — first run)
- Niche: **Solar PV / home energy retrofit & EV charging** (new niche — first run)
- Batch: **LEAD-071 to LEAD-076** (6 leads). See §8 for why this run lands at 6 and not 10.
- Nothing has been sent. Six rows appended `Drafted`; **four** Gmail drafts created (verified addresses only).
- Social evidence was **not** re-probed: Instagram/Facebook/LinkedIn profiles remain 400/403 and the connectors return `unsupported` (see `_social_audit_blocked_2026-12-26.md`). This batch's evidence is **Meta Ad Library** (which does load from this environment) plus each advertiser's own live pages.

---

## 1. Reply scan (Gmail)

Query: `in:inbox newer_than:4d` → **7 messages, 0 lead replies.**

| From | Type | What it says |
|---|---|---|
| Finch Avenue Optometry (LEAD-059) | auto-reply | Office closed 24–27 Dec, reopens Mon 28 Dec; no answer to the audit |
| CLK Legal | auto-reply | Out-of-office; unrelated to any lead row |
| `dr.raisskinclinic@gmail.com` (LEAD-011) | **temporary delivery delay** | Message delayed, not delivered yet |
| `info@dwhitefeather.in` (LEAD-012) | **temporary delivery delay** | Message delayed, not delivered yet |
| `info@asuresoftware.com` (LEAD-022) | **permanent failure** | Address blocked — the message will never arrive |
| Google | security alert | "Merge access" to the account — not a lead |
| Rank Math | promo | Not a lead |

**Mailbox state:** `in:sent newer_than:7d` → **33 sent**; `list_drafts` → **0 drafts** (i.e. the run-8/run-9 packages that were never emailed have no live Gmail draft either).

**Read-through:** no buyer replied, so there is nothing to answer. The two bounces are the actionable items: `info@asuresoftware.com` is dead, and the two Bengaluru addresses are delayed (a delay notice is not a rejection — do not re-send before 2027-01-05).

---

## 2. Send-state correction (tracker was stale)

The tracker still showed every run-7/run-8/run-9 row as `Drafted`, including rows that were actually emailed. Each of these was confirmed against the Sent folder with a `to:` query before being changed:

| Lead | Address | Confirmed | Tracker now |
|---|---|---|---|
| LEAD-012 | `info@dwhitefeather.in` | delay notice received | `Sent`, follow-up **2027-01-05** |
| LEAD-018 | `welcome@carafina.in` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-019 | `info@eleganzza.in` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-020 | `info@relgrow.com` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-022 | `info@asuresoftware.com` | **permanent block** | `Bounced`, no follow-up |
| LEAD-051 | `doctor@scarborougheyes.ca` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-053 | `toronto@eyecare2020.ca` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-054 | `info@northyorkeyeclinic.com` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-055 | `info@kingswayeyecare.com` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-056 | `info@rougeoptometry.com` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-058 | `info@yongecollegeoptometry.com` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-059 | `info@finchavenueoptometry.ca` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-060 | `info@drmatthewsiu.com` | message in Sent | `Sent`, follow-up 2026-12-31 |
| LEAD-062 | `richard@melbournedrivingschool.com.au` | message in Sent (2026-12-27 09:04 +0530) | `Sent`, follow-up 2026-12-31 |

LEAD-011 was already `Sent` (follow-up 2026-12-29) from an earlier run and was left as it was.

**Addresses that returned no sent mail at all** (rows therefore left `Drafted`, not emailed): the six remaining Melbourne schools (LEAD-061, 063, 064, 065, 066, 067, 068, 069, 070 — only LEAD-062 was emailed), and `mimiran.com`, `novilabs.com`, `setpoint.io`, `cratejoy.com`, `markaaz.com`, `depanache.in`.

**Not verified this run:** the Bengaluru dental/skin, Austin and London/Dubai rows were not individually re-queried beyond the groups above. Their `Drafted` status is *unconfirmed*, not proven unsent. Re-verify each address against the Sent folder before any re-send — do not blind-send a follow-up.

**Follow-up dates:** where the exact send date could not be recovered, `Next_Followup_Date` was set to **2026-12-31** (four days after the latest confirmed send) as a plan, not as a recorded fact.

---

## 3. Coverage and rotation read (before this batch)

- Markets on file: Austin, London, Dubai, Toronto, Melbourne + legacy Bengaluru/Mumbai/Pune/Hyderabad/Jaipur → **Ireland added here (new)**.
- Industries: 9 distinct niches → **solar PV / home energy retrofit added here (new)**.
- `Social_Media` rows: still **0** (blocked, unchanged).
- `Paid_Ads` rotation: satisfiable this run — the Meta Ad Library loads here and honours `country=IE`.

---

## 4. Evidence source and method

For every lead below, two independent in-platform reads were made on **2026-12-27**:

1. **Meta Ad Library** (`facebook.com/ads/library/?active_status=active&ad_type=all&country=IE&q=…`): advertiser, Library ID, "Started running on" date, the ad copy itself, and the **real destination** printed under the creative.
2. **The advertiser's own live page** — the page the ad actually sends a click to, plus the contact page where one exists.

No claim about mobile rendering, page speed, Core Web Vitals, TLS/certificate state, security, conversion rate or lost revenue appears anywhere in this batch; none of it was measured. Defects quoted are limited to what is printed on the page: link targets, headings, prices, grant figures and placeholder text.

---

## 5. The batch

### LEAD-071 — WestQuay Energy (Westport, Co. Mayo)
- Ad: Library ID `26934783799449225`, **active**, started **5 May 2026**; commercial-solar creative; destination printed on the ad: `westquayenergy.com` (the **homepage**).
- Site (2026-12-27): homepage H1 is "Solar PV Installation in Mayo and Connacht"; its own buttons read "GET A FREE QUOTE" and point to `westquayenergy.com/free-quote/` — a page that exists and the ad does not use.
- Placeholder copy still live on the homepage: "Loan calculator destination and finance terms.", "Panel and inverter brands and warranty terms.", "Battery brands and battery-ready compatibility for every system."
- Contact (verified on `/contact/`): `info@westquayenergy.com`, +353 (98) 70330, Castlebar Rd, Westport, Co. Mayo, F28 T924.

### LEAD-072 — Solar Path (Cork)
- Ad: Library ID `2416878472185989`, **active**; destination `solarpath.ie/solar-quote` with UTMs `utm_campaign=enhanced-grant-video`; link headline printed on the ad: "Free Solar & Battery with €9,000 SEAI Grant".
- Site (2026-12-27) on that same page: "**Up to €2,400**" standard homeowner grant, and "**Up to €9,000**" only for "homeowners of pre-2025 properties receiving qualifying Department of Social Protection payments". The ad headline carries no such qualifier.
- Same page: the enquiry form (Your Name / Email / Phone / Eircode) sits after the full FAQ block, below the country-code selector; the page's own "Get An Estimate" button routes to `/contact` instead of the form on the page.
- Contact (verified on `/contact`): `sales@solarpath.ie`, 087 259 1114, North Business Park, Dublin Hill, Cork T23 DPT8.

### LEAD-073 — Churchfield Home Services (Ireland, nationwide)
- One live ad contradicts itself: body reads "Don't miss out up to **€36,900** in grants!" while the link preview on the same ad reads "**€39,250** in grants!"
- Home Energy Assessment creative says "Starting from just **€384**"; the HEA landing page it sends clicks to (`/one-stop-shop-service/home-energy-assessment`) carries **no price at all** (read 2026-12-27).
- Ad CTA "Get Quote" points at the homepage (`churchfieldhomeservices.ie`) while the actual booking flow sits at `/one-stop-shop-service/home-energy-assessment/home-energy-assessment-calculator`.
- Contact: 0818 011 022 (printed in every ad). **No email address published** in the ads or on the pages read — none invented, no draft created.

### LEAD-074 — Energy Glazing (Cork)
- Ad: Library ID `3054108081449585`, **active**, started **1 Jun 2026**; copy offers "up to **€4,000** towards new energy-efficient windows and up to **€1,600** for doors"; the destination printed on the ad is a bare `fb.me` link — the click never reaches the site.
- On `energyglazing.ie` (read 2026-12-27) every hero button labelled "Request a Free Quote" is written as `https://www.energyglazing.ie/#` — a self-anchor, not a form.
- The site's own FAQ collapses the offer into one figure: "The 2026 SEAI Window & Door Grant provides support of up to €4,000 for eligible homeowners upgrading to energy-efficient windows or doors" — the €1,600 doors figure in the ad is never mentioned.
- Contact: enquiry form only; **no email address published** on the pages read — none invented, no draft created.

### LEAD-075 — Solar Home (Athenry, Co. Galway)
- Ad: Library ID `1544683987335873`, **active**, started **1 Jul 2026**; link headline printed on the ad: "🌞 Get Your Free Galway Solar Report Today"; destination printed: bare `fb.me` — the advertised report has no web destination.
- The ad body instead routes enquiries to "info@solarhome.ie or (091) 848 700" — an email and a phone number, no page.
- Same advertiser runs the offer to "homeowners across Galway and Oranmore since 2005" with no dedicated landing page per area; every click goes to the same Facebook form.
- Contact (printed in the ad): `info@solarhome.ie`, (091) 848 700.

### LEAD-076 — Fokearn EV Charging & Solar PV (Edenderry, Co. Offaly)
- Three near-identical live ads — Library IDs `1380185809940239` and `1521557145562358` (both started **30 Nov 2025**) and `1764173424928794` (started **14 Jul 2026**) — all pointing at the same single page, `fokearn.com/request-a-quote`; the oldest creative is unchanged after 13 months.
- Ad copy prices the offer ("€699 untethered SyncEV charger net of the SEAI grant") and advertises solar PV; the quote page it lands on (read 2026-12-27) carries **no price and no solar content** — it opens "Car charging at home / REQUEST A QUOTE".
- That page asks the visitor to "upload a video and images of the distribution board (fusebox) and meter cabinet" before a quote is possible — a high-effort step offered with no phone or WhatsApp alternative on the page.
- Contact (printed in the ads): `info@fokearn.com`, 01-6933457.

---

## 6. Compliance basis (Ireland)

- Lawful basis: **GDPR Art. 6(1)(f)** legitimate interest — a relevant business-to-business message to an address the company publishes for enquiries — with the e-marketing rules in **S.I. No. 336/2011** (ePrivacy) in mind; not the Australian Spam Act.
- Accurate sender identification, one clear CTA per message, a working opt-out ("unsubscribe"/"stop") in every email, no purchased lists, no pattern-built addresses.
- Planned send window: **2027-01-05** onward, 09:00–11:30 Irish time, Tuesday–Thursday (first full business week after the Christmas close). Every page is to be re-read on the day of sending; a price or grant figure that has changed invalidates the email.
- Prices quoted to prospects in this batch: Starter Growth **$350/mo**, Full-Scale **$750/mo**, USD only. No EUR figure is quoted to a prospect.

## 7. Dedup (3-point)

Checked each candidate against all 70 existing rows on (a) root domain, (b) phone digits, (c) business name + city:

| Domain | Domain hits | Phone/name hits | Result |
|---|---|---|---|
| westquayenergy.com | 0 | 0 | clear |
| solarpath.ie | 0 | 0 | clear |
| churchfieldhomeservices.ie | 0 | 0 | clear |
| energyglazing.ie | 0 | 0 | clear |
| solarhome.ie | 0 | 0 | clear |
| fokearn.com | 0 | 0 | clear |

All six cleared; no existing row shares a market+niche combination with this batch.

## 8. Held back (verified advertisers, not packaged)

- **ASEI** (`3049591458532686`, active since 26 Mar 2025) — every CTA is a bare `fb.me` lead form and no email address is published in the ads or on a page reachable from them; only one defect class (no landing page) could be evidenced in-platform.
- **HPS Mechanical** (`1980393769587135`, started 20 Nov 2026) — ad promises "take our quick eligibility check today" and sends the click to `fb.me`; no email published. Same single defect class.
- **Smartsolar** (`1675411830841253`) — video-only creative with no click-through destination printed at all; no contact channel of any kind.
- **Activ8 Energies** — ad lands on `quiz.activ8energies.com` with UTMs; that is a working dedicated funnel, so no honest defect to report.
- **Electric Ireland, SSE Airtricity, Westport Credit Union** — rejected: national utility / regulated lender, not a $350–$750/mo fit.

This is why the batch is 6 rather than 10: the remaining candidates in the Irish pool could not be carried to **three evidenced defects plus a real destination**, and padding the batch with one-defect rows would break the proof standard. The next Irish run should start from these five names, not from a cold keyword search.
