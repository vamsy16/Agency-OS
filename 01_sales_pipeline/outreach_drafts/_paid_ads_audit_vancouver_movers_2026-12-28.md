# Paid Ads Audit - Vancouver, moving companies
- Date: 2026-12-28 (run 14)
- Agent: 04 Market Research & Lead Scout + 03 Brand QA & Compliance Inspector
- Service batch: **Paid_Ads**
- Market/Country: **Vancouver, Canada** (Vancouver, Surrey, Port Coquitlam)
- Niche: **Moving companies and storage** - local and long-distance movers
- Batch size: **6 leads** (LEAD-097 to LEAD-102) - the norm, and the first time since run 11 that a clean six came out of one sweep
- Evidence: Meta Ad Library (`active_status=active`, `country=CA`, `search_type=keyword_unordered`, `q=vancouver movers`, sorted by total impressions, 7 chunks, chunks 1-2 read) and each advertiser's own live pages, read **2026-12-28**

## 1. Why this market and niche
- 13 verticals were in use before this run (dental, medical aesthetics, legal, solar/home energy, construction, physio, home services, fitness, optometry, driving instruction, B2B SaaS, NDIS/disability, early years childcare). **Moving companies had not been used.**
- Canada had one market (Toronto, run 7, optometry). **Vancouver is a new city** and the second Canadian market.
- Why movers: they buy paid leads against a dated, high-intent decision, they compete on price per hour, and - as this batch shows - a striking number of them send paid traffic to Facebook itself rather than to a page. That makes the ad-to-page path the product.

## 2. Query method
- `vancouver movers` (country=CA) returned **7 chunks**, and the sample was dense with real operators from chunk 1 onward - no advertorial farms, no retailers, no franchises. Two chunks were enough to fill a six-lead batch.
- The contrast with run 13 is the point: the same method that failed in the UK (impression-sorted keyword search) worked immediately in Canada. **The pollution is market-specific, not method-wide**, so Next Action 23 should read as "verify the surface per country" rather than "abandon keyword search".
- One piece of non-mover noise appeared and was excluded: **Vancouver Botox Clinic** (medical aesthetics, already used), **Compare Movers** (a lead-generation marketplace reselling quotes), and a **national brand's** creative.

## 3. Selection rules applied
Included: an independent mover with at least one active ad, a quote or price offer a household can act on, and a traceable route (published email, or a Messenger-only ad where the defect is the route itself).
Excluded this run, with reasons:
- **Compare Movers** - an aggregator: "Compare up to 5 free moving quotes" is a lead-selling business, not a mover.
- **Monteith Moving & Storage** - a genuine 30-year operator, but its ad covers **Vancouver Island** (Parksville, Nanaimo, Duncan), not the Vancouver market this batch is scoped to. Held for a Vancouver Island or BC-wide run.
- **Vancouver Botox Clinic** - wrong vertical (medical aesthetics has its own batch).

## 4. Leads packaged

| ID | Business | Where | Ads observed | Primary defect | Channel |
|---|---|---|---|---|---|
| LEAD-097 | Canada's Most Wanted Movers | Port Coquitlam | 1, running since Sep 2025 | Copy says "Click Get Quote"; the only button is "Send message"; the site's /quote page is never linked | Email `info@canadasmostwantedmovers.com` |
| LEAD-098 | Nibia Movers Vancouver | Vancouver | 1, since Jul 2026 | Destination is the business's own Facebook page; card description truncated mid-word; no ad copy at all | LinkedIn |
| LEAD-099 | Your Bright Moving Canada | Surrey / Vancouver | 1, since Jun 2026 | Both cards are "FB.COM / Send Message"; a three-region service area with no address or licence; two promises, one inbox | LinkedIn |
| LEAD-100 | Lloyd Lightning Movers Ltd. | Vancouver / Surrey | 1, since Sep 2026 | The paid ad is a thank-you note to a named realtor and family - no offer, no price, no link | LinkedIn |
| LEAD-101 | JMD Movers | Vancouver | 1, since Jan 2026 | "$85/hr" is the entire body copy; card goes to Messenger; no address or insurance line | LinkedIn |
| LEAD-102 | Low Price Moving | Surrey | 1, since Sep 2026 | Click target is a personal Facebook profile; button says "Apply now" on a free-quote offer; headline is a page title | LinkedIn |

## 5. Compliance basis (Canada)
- **CASL**: one message is prepared for an address the business publishes (`info@canadasmostwantedmovers.com` on /contact). The other five are LinkedIn-only because the ads publish no email at all - none was guessed.
- **PIPEDA**: this note records what was read and when, and nothing about an individual beyond a published business address.
- Wording check: destinations are quoted exactly as the Ad Library prints them (`facebook.com/361037854290767`, `facebook.com/profile.php?...`, `FB.COM`). **No security, certificate or platform-policy claim is made** about any of them, and no package says a Facebook destination is "wrong" in any regulatory sense - only that a customer cannot reach the business's offer from it.

## 6. Dedup check
`grep` over `leads_tracker.csv` for each root domain, each phone number and each business name + city against LEAD-001 to LEAD-096: **0 matches**. No mover, storage or Canadian-west lead existed before this run.

## 7. Held back / next run
- **Monteith Moving & Storage** (Vancouver Island) - verified advertiser, wrong geography for this batch.
- **Compare Movers** - aggregator, permanently excluded.
- Chunks **3-7** of `vancouver movers` were not read; more movers are almost certainly in them, which makes this the cheapest market to extend next time.
- **Nibia's Atlas Van Lines affiliation** appears truncated in the ad copy ("Atlas Va…"); the next run should confirm whether the business is an Atlas agent before quoting it, so the package says only what the ad prints.

## 8. Batch size rationale
Six, the documented norm. The sweep produced it without padding: five movers plus one mover whose ad is nothing but a price, all within greater Vancouver, each carrying three quoted defects that are distinguishable from one another (an offer with no button, a destination that goes nowhere, a truncated card, a thank-you note, a bare price, a profile URL). No chain, aggregator or franchise needed to reach the count - the previous three batches each lost leads to exactly that problem, so this is the first clean six since Auckland.

## 9. Send state
- **Nothing has been sent in this run.** One Gmail draft (097); five LinkedIn-first.
- Planned outreach for all six: **2027-01-05**, with every ad re-read on the day - ad destinations and prices change, and two of these ads are price-led.
- No follow-ups were due on 2026-12-28. **LEAD-011 falls due 2026-12-29 (tomorrow)** and the 2026-12-31 group of 26 rows is the next pass; this run shipped no follow-ups because nothing had matured yet.
- Inbox at the time of this run: 6 messages, no reply from a person (three delivery-delay notifications, the Solar Home Christmas auto-reply, one hard-bounce notification, one Google security alert).
