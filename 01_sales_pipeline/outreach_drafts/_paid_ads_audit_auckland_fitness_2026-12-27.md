# Paid-Ads Audit — Auckland, New Zealand (Fitness & Wellness)
- Run: **11 (`Run ads-sales`)**
- Date of evidence collection: **2026-12-27** (sandbox clock 03:45 UTC and later)
- Branch: `arena/ea1640e3-agency-os` (branched from `main` @ `2367511`)
- Agent: 05 Outreach & Sales Closer (web-sales mode), QA by 03 Brand QA & Compliance Inspector
- Lead_Type: **Paid_Ads**
- Market/Country: **Auckland, New Zealand** (new market — New Zealand first run)
- Niche: **Fitness & wellness — Pilates studios, gyms, fitness retail and fitness education** (new industry — first run)
- Batch: **LEAD-077 to LEAD-084** (8 leads). See §8 for the count.
- Nothing has been sent. Eight rows appended `Drafted`; **four** Gmail drafts created (verified addresses only).

---

## 1. Reply scan (Gmail)

Query: `in:inbox newer_than:4d` → **7 messages, 0 lead replies.** The set is unchanged from run 10:

| From | Type | What it says |
|---|---|---|
| Finch Avenue Optometry (LEAD-059) | auto-reply | Closed 24–27 Dec, reopens Mon 28 Dec |
| CLK Legal | auto-reply | Received-and-we-will-be-in-touch |
| `dr.raisskinclinic@gmail.com` (LEAD-011) | temporary delay | "Gmail will retry for 66 more hours" |
| `info@dwhitefeather.in` (LEAD-012) | temporary delay | "Gmail will retry for 67 more hours" |
| `info@asuresoftware.com` (LEAD-022) | **permanent failure** | Message blocked |
| Google | security alert | Merge access granted — not a lead |
| Rank Math | promo | Not a lead |

**Follow-ups drafted: 0.** The earliest dated row is LEAD-011 at **2026-12-29**; every other dated row is 2026-12-31. Nothing is due today, so nothing was drafted — the next follow-up pass should run **2026-12-29**.

---

## 2. Coverage and rotation read

- Tracker before this batch: **76 rows × 11 columns** — `General_SEO` 40, `Paid_Ads` 16 (Dubai run 6, Ireland run 10), `SEO_Local` 10, `Web_Design` 10. `Social_Media` still 0.
- Markets used: Bengaluru, Mumbai, Pune, Hyderabad, Jaipur, Austin, London, Dubai, Toronto, Melbourne, Ireland (Westport, Cork, Edenderry, nationwide). **New Zealand: unused.**
- Industries used: 14. **Fitness / Pilates / gyms: unused.**
- `Paid_Ads` rotation therefore pairs a **new country with a new industry**: Auckland fitness & wellness.
- Social evidence was not re-probed (Instagram/Facebook/LinkedIn remain 400/403; connectors `unsupported`).

## 3. Method — and the one thing that worked

Meta Ad Library, `country=NZ`. Single broad keywords are unusable — `gym` returned ~38,000 results sorted down to Alibaba, Viator and a word-puzzle game, and `crossfit` returned a Slovak CrossFit box and an Australian apparel brand.

What works is a **two-word local query** (`keyword_unordered` behaves as an AND): `auckland gym`, `auckland fitness`, `auckland pilates`, `personal trainer auckland`. Those surface the actual Auckland operators. Each candidate was then read on its own live page (and its contact page where one is linked) on **2026-12-27**.

Ad Library IDs below are the Library IDs printed on each ad, with the "Started running on" date and the destination printed under the creative.

No claim about mobile rendering, page speed, Core Web Vitals, TLS/certificate state, security, conversion rate or lost revenue appears anywhere in this batch; none of it was measured.

---

## 4. The batch

### LEAD-077 — Peak Pilates & Physiotherapy (Auckland, 6 studios)
- Ads: `1428609462659804` (started **10 Aug 2026**, destination the **homepage**, link headline "Recover. Move. Strengthen") and `1448040794125343` (started **11 Nov 2026**, destination `/pilates-st-johns/`, "Book now").
- Page (2026-12-27): the Grey Lynn studio's "More about: **Grey Lynn Pilates**" link on the homepage is written as `https://www.peakpilates.co.nz/?elementor-preview=20&ver=1737035796` — an **Elementor preview URL**, not a page. The contact page carries the real link (`/pilates-grey-lynn/`), so the homepage link is the broken one.
- Page: the `<title>` reads "6 Convenient Locations Across Auckland" while the About copy says "we've expanded to **seven** locations across Auckland" and then lists six (Botany, Grey Lynn, Parnell, Millwater, St Johns, St Heliers).
- Page: the founders are named "Jason and **Lorna** Richardson" in the body but the owners' photo beside it is captioned "Jason and **Launa**".
- Contact (published on `/contact-us/`): `accounts@peakpilates.co.nz`, all studios 0508 467 325 — **this is the only address published; it is the accounts/billing mailbox**, so the pitch below flags it for routing.

### LEAD-078 — Balance Bloom Pilates (Parnell)
- Ad: `1536482311975869`, started **3 Dec 2026**. The copy sells "The Strength & Stretch Kickstart, 28 Day Pilates" and instructs "🔥 Click Learn More to secure your place inside…" — but the ad carries **no destination at all**; the only link is Facebook's own help page.
- Page (2026-12-27): the 28-Day Kickstart buttons go to **Acuity** (`app.acuityscheduling.com/catalog.php?owner=31396648…`) while every class booking goes to **Mindbody** (`clients.mindbodyonline.com` and `go.mindbodyonline.com`) — two unrelated booking systems on one page, and the 28-Day card appears twice.
- Page: in the "Are you ready to spoil yourself?" block the secondary button "MEET OUR TEAM" is written as `https://balancebloompilates.com/#` (a self-anchor), and the second "Find the Right Class for You" block repeats the four class cards with **no links at all**.
- Contact (published on the page): `info@balancebloompilates.com`, +64 21 933 268, 237 Parnell Road.

### LEAD-079 — Gym Junkie Fitness Equipment (Glendene & Helensville showrooms)
- Ad: `2674275696381156`, started **30 Nov 2026**. It sells the showroom visit ("Come and try it first at our Auckland showrooms: Hepburn Road in Glendene… and 30 Mill Road in Helensville") but the destination printed on the ad is `/pages/contact` — the **contact page**, not a showroom or product page.
- Page (2026-12-27, the exact page the ad lands on): the showroom section sits below the order-tracking, warranty, commercial-fit-out, price-match and assembly tiles; the "Product advice" tile offers **only a phone number** — no product link — so the ad's "straight answers about what suits your space" ends on a phone number.
- Page: the same page states Glendene is open 7 days and Helensville 5 days, and the Glendene block lists "Mon 9am – 5pm · Tue – Sat 9am – 6pm · Sun 10am – 4pm" — the ad's "no appointment needed" claim has no page of its own to sit on.
- Contact (published on that page): `Sales@gymjunkie.co.nz`, 09 872 6881.

### LEAD-080 — Fit Futures Academy (Auckland campus)
- Ads: `1437095524647099` and `2033910613942891` (both started **1 Nov 2026**) and `1718175073233505` (started **1 Dec 2026**, "4 ads use this creative") — all three send the click to a bare `fb.me` form for the "info pack", while a second live variant points at `fitfutures.co.nz`. The same CTA is split across two destinations.
- Ad copy vs page (both read 2026-12-27): the ad says "you can gain your qualification in as little as **12 to 16 weeks**"; the site says On Campus is "**10 weeks**, 2 evenings a week" and Online is "**12 months** to complete the qualification".
- Ad copy vs page: the ad says "Study on campus in **Auckland**, Christchurch or Wellington"; the contact page lists **only the Christchurch campus** ("Unit 4, 239 Ōpawa Road, Hillsborough, Christchurch 8022") and no Auckland or Wellington address.
- Contact (published on `/contact/`): `info@fitfutures.co.nz`, 0800 99 88 98.

### LEAD-081 — Full Power Fitness (Manukau, South Auckland)
- Ad: `2225110181607132`, started **11 Aug 2026**: "🔥$8.95 / Free Exercise Plan / Free Personal Training / 24/7 Access … Limited Spaces left ⏳ **Apply now**" — with **no destination link** on the ad.
- Page (2026-12-27): the homepage carries **no price at all**; the only prices in the funnel are behind `/join-now`. The $8.95 in the ad has no page to land on.
- Page: body copy ships with two uncorrected errors — "Our gym in **Manuke** is completely staffed at all times" (in a page about Manukau) and "our **supper** staff will be happy to help".
- Contact: no email address published on the homepage read on 2026-12-27 — **none invented**; LinkedIn-first.

### LEAD-082 — True Women's Fitness (Manukau)
- Ad: `1175344415145499`, started **7 Nov 2026**: a pure video ad — "35 Les Mills classes every week", "24/7 gym access", "Sauna", "HYROX" — with **no destination printed at all** (the only link is Facebook's help page).
- The advertising page is Auckland-wide ("True Women's Fitness Auckland") while the ad's copy sells the **Manukau** club specifically — the click cannot reach either one.
- The ad claims "**35** Les Mills classes every week" and lists seven formats; none of those numbers can be checked anywhere because the ad provides no link, and the site could not be fetched on 2026-12-27 (two attempts, `truewomensfitness.co.nz` with and without `www`, both failed).
- Contact: none verified — **LinkedIn-first**, no address guessed.

### LEAD-083 — Your Reformer (Auckland rental)
- Ads: `1490994772958964` (started **3 Dec 2026**), `1331527005774667` (**11 Dec**), `2245754509342637` (**11 Dec**), `1526803926028422` (**11 Dec**), `1192125569952981` (**14 Dec**) and `2204010506865245` (**25 Dec**) — six ads in three weeks, all to the same two product URLs (`/products/the-rental`, `/products/pilates-reformer-machine-rental`).
- Contradiction inside the same copy block: one ad offers "no rental payments until **February**" and its sibling offers "no rental payments until **February 2027**" — with the identical $300 bond and 12-week minimum footnote.
- The ads say "Available in **eligible Auckland locations**" but every click goes to a national product page; the ad names no location and the destination is not Auckland-specific.
- Contact: no email address reached on 2026-12-27 — **LinkedIn-first**, no address guessed.

### LEAD-084 — Rutherford Fitness Hire and Sales (11 NZ branches)
- Ad: `1007727781653438`, started **8 Jun 2026**, "2 ads use this creative". The copy says "**Drop by your nearest showroom today or visit our website now**" — and the ad carries **no link of any kind**; the only "Learn more" on it is Facebook's help link.
- The ad quotes "hire options starting from just **$12.50 per week**"; the homepage read on 2026-12-27 has no $12.50 figure and no weekly price at all — the "Explore our range" buttons go to `/hire-it/` and `/buy-it/` with no price shown.
- The homepage claims "one of our **11 branches** nationwide" while the ad is bought for Auckland with no branch page or Auckland destination attached.
- Contact: no email address published on the homepage read on 2026-12-27 — **none invented**; LinkedIn-first.

---

## 5. Compliance basis (New Zealand)

- Lawful basis: **Privacy Act 2020** (collection from the business's own published pages, used only for this enquiry) plus the **Unsolicited Electronic Messages Act 2007** — the address is one the business publishes for enquiries, the message is relevant to the recipient's role, the sender is accurately identified and every message carries a working unsubscribe. No purchased lists, no pattern-built addresses, no cold calls to individuals.
- Planned send window: **2027-01-05** onward, 09:00–11:30 NZDT, Tuesday–Thursday (first full business week after the New Year close). Every page is to be re-read on the day of sending.
- Prices quoted to prospects: Starter Growth **$350/mo**, Full-Scale **$750/mo**, USD only. No NZD figure is quoted to a prospect (the NZD figures in this note are the prospect's own prices, quoted back to them).

## 6. Dedup (3-point)

Checked each candidate against all 76 existing rows on (a) root domain, (b) phone digits, (c) business name + city: `peakpilates`, `balancebloom`, `gymjunkie`, `fitfutures`, `fullpowerfitness`, `truewomens`, `yourreformer`, `rutherfordfitness` → **0 hits each**; phones `093022702`, `098726881`, `0800998898`, `021933268` → **0 hits**; the strings "auckland" and "new zealand" → **0 hits** in the whole tracker.

## 7. Held back (verified advertisers, not packaged)

- **Jetts NZ** (`2411796999589215`) and **Anytime Fitness Te Atatu** (`942668780783262`) — franchise clubs; the local club does not own its site or its marketing budget.
- **Next Gen Auckland Domain** (`2204010506865245`) — Auckland club but the ad's destination is the **Australian** domain `nextgenclubs.com.au/location/auckland-domain/…`; multi-club operator, rejected on size.
- **TSB Living** (`881472188062456`) and **GO Healthy NZ** (`4739060933002154`) — retail brands selling nationally, not local service businesses.
- **Anytime Fitness Westgate**, **Māngere-Ōtāhuhu Local Board** (council), **ianseatononline_** (individual PT whose only destination is an Instagram profile), and a Facebook Marketplace listing — out of scope.

## 8. Why 8 and not 10

Auckland's fitness market is franchise-dense: of the advertisers returned by the four working queries, Jetts, Anytime Fitness, City Fitness, Next Gen and a council facility account for the loudest spend, and franchise clubs are excluded by §5.11 Rule 2. Carrying two more leads would have meant packaging either a franchise or a one-defect advertiser. Eight rows carry three quoted defects each; that is the trade made, and it is the same trade flagged in run 10 (Next Action 14).
