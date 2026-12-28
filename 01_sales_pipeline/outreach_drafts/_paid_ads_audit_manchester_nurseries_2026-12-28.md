# Paid Ads Audit - Greater Manchester, early years childcare (nurseries)
- Date: 2026-12-28 (run 13)
- Agent: 04 Market Research & Lead Scout + 03 Brand QA & Compliance Inspector
- Service batch: **Paid_Ads**
- Market/Country: **Manchester, United Kingdom** (Eccles, Middleton, Audenshaw, Denton)
- Niche: **Early years childcare - day nurseries and pre-schools**
- Batch size: **4 leads** (LEAD-093 to LEAD-096) - see §8, this is the smallest batch of the programme and the reason is evidence, not effort
- Evidence: Meta Ad Library (`active_status=active`, `country=GB`, `search_type=keyword_unordered`, `q=manchester nursery`, sorted by total impressions) and each advertiser's own live pages, read **2026-12-28**

## 1. Why this market and niche
- 12 verticals were in use before this run (dental, medical aesthetics, legal, solar/home energy, construction, physio, home services, fitness/Pilates, optometry, driving instruction, B2B SaaS, NDIS/disability). **Early years childcare had not been used.**
- The UK had one market (London, run 5, legal). **Greater Manchester is a new city** and the second UK market.
- The offer logic: a nursery sells places against a dated intake (January and September admissions), runs open days, and competes on funded hours. That makes the ad-to-page path the product, which is what this batch audits.

## 2. Query method - and the finding that matters most
**What was tried, in order:**
1. `dublin creche` (country=IE, a play for an Irish crèche batch) returned **~5 results** in total. Ireland's active-ad surface is too thin to carry even a six-lead batch, so Dublin was abandoned inside scouting and **no lead from it was packaged**.
2. `manchester nursery` (country=GB) returned **~48 results across 13 chunks**. This is the batch's only productive query.
3. `manchester childcare` (country=GB) returned **23 chunks**, and the first chunk was a long-form gambling-advertorial story with a nursery mentioned in passing. Abandoned.
4. `stockport nursery` returned 5 chunks led by the same casino advertorial pattern; the only nursery advertiser in it was a chain. Abandoned.
5. `salford nursery` returned **1 result**, a chain recruitment ad. Abandoned.

**The finding:** at impression sort, the UK keyword surface is **polluted by gambling-affiliate advertorials** - long first-person stories ("I FOUND MY WIFE WITH MY BEST MATE...") posted from personal-name pages, with the casino link in the first comment. One such advertiser ("Harriet Thorne") occupied a third of the chunks read and inflated the impression ranking of everything around it. In New Zealand and Australia the noise was commercial (retailers, franchises); in the UK it is affiliate spam, which is why keyword impression sort performs worse here.

**What to do next time (recorded as Next Action 23):** for a UK batch, start from the advertiser side - `search_type=page` on a category term, or a named-nursery seed list from Ofsted's public register - rather than `keyword_unordered` sorted by impressions.

**Coverage statement:** chunks **0-6 of 13** were read for `manchester nursery`. Chunks 7-13 were not read. Any nursery advertiser in those chunks is unexamined, not rejected - the next UK run should resume from chunk 7 rather than restart.

## 3. Selection rules applied
Included: an independent or small-group nursery or pre-school with at least one **active** ad, a dated intake or open day a parent can act on, and either a published email address or one named route in.
Excluded or held back this run, with reasons:
- **Thrive Childcare and Education** - a regional group (Greater Manchester and Cheshire) running two recruitment ads and one brand ad to `thrivechildcare.com/our-nurseries-in-manchester/`. Chain-scale and recruiting, so out of scope for a $350-750/mo offer.
- **Oswald Road Primary School, Chorlton** - a state primary advertising its "OWLETS" nursery provision. Public sector; also its ad routes applications through two different Google Forms and prints two different school email addresses. Defect-rich but out of scope.
- **Jardine Estates** (Romiley) - a real Greater Manchester SME with an active ad, but an estate agency: it would break the batch's vertical coherence.
- **"Harriet Thorne" / "Daniel Walker"** - gambling-advertorial affiliate pages, not businesses in this market.
- **Brentford FC** - a football club's Christmas feature, matched on the word "nursery" in the copy.

## 4. Leads packaged

| ID | Business | Where | Ads observed | Primary defect | Channel |
|---|---|---|---|---|---|
| LEAD-093 | WMB Childcare Ltd | Middleton / group | 3+ active | Show-around ads land on `/new-enquiry/`; the "two free sessions" offer is absent from the click path; two creatives with different pitches share one form | Email `goshen@wmbchildcare.co.uk` |
| LEAD-094 | Purple Lion Day Nurseries | Audenshaw | 2 identical | Open Day ad clicks to the group homepage; the same ad runs twice; one card headline is the page title "Home \| PURPLE LION DAY NURSERIES" | Email `welcome@purpleliondaynurseries.co.uk` |
| LEAD-095 | Bee's Knees Nursery & Pre-School Eccles | Eccles | 1 active | "Manchster" in the first line; "2 weeks FREE childcare" in the copy against "£250 Off Childcare" on the card; the click goes to `fb.me` | LinkedIn (no address) |
| LEAD-096 | Sky High Achievers Denton Day Nursery | Denton | 1 active | Copy names `skyhighachievers.co.uk/book-a-tour-denton/` while the click goes to `fb.me`; button says "Learn more" where the copy asks for a booking | LinkedIn (no address) |

Each package quotes its three defects verbatim with the ad text and the destination URL printed beside them.

## 5. Compliance basis (United Kingdom)
- **UK GDPR and the Data Protection Act 2018**: this note records what was read and when, and nothing about an individual beyond a business address the business publishes.
- **Privacy and Electronic Communications Regulations 2003 (PECR)**: two messages are prepared for an address the business prints in its own advertising (`goshen@` and `welcome@`); both are relevant to the recipient's role (nursery admissions), carry accurate sender identification ("Vamsi, Smart Pursuit"), and give a working opt-out. The other two are LinkedIn only - no address was published or could be verified, and none was pattern-guessed.
- Wording check: the Purple Lion package quotes the ad's link as `http://` because that is how the link is printed. It is **not** a security or certificate statement, and no package makes a speed, mobile, TLS, conversion or ranking claim.

## 6. Dedup check
`grep` over `leads_tracker.csv` for each root domain, each phone number and each business name + city against LEAD-001 to LEAD-092: **0 matches**. No nursery, pre-school or childcare lead existed before this run, and the only UK rows are London legal (run 5).

## 7. Held back / next UK run
- Resuming `manchester nursery` at **chunk 7 of 13**.
- **Thrive Childcare** (chain) and **Oswald Road Primary School** (public sector) - documented above, not packaged.
- A **Greater Manchester estate agency** (Jardine Estates) and a **Salford nursery chain** are verified advertisers for whichever run takes those verticals.
- **Bee's Knees** and **Sky High Achievers** have no email and, for the latter, the site returned HTTP 500 twice on 2026-12-28 - both need a phone or a LinkedIn route before 2027-01-05.

## 8. Batch size rationale
Four, which is below the six norm and must be stated plainly. The vertical is the right one, the city is the right one, and the four leads each carry three quoted defects - but only one query out of five produced usable advertisers, and the other four queries consumed the scouting budget without a single packagable lead. The choice was between four fully evidenced leads and six where two had thin or unverifiable evidence. §5.11 Rule 1 settles it: the batch ships at four and the shortfall is recorded here and in Next Action 23, rather than padded with a chain, a school or an estate agent.

## 9. Send state
- **Nothing has been sent in this run.** Two Gmail drafts were created (093, 094); 095 and 096 are LinkedIn-only.
- Planned outreach for all four: **2027-01-05**, with every ad and page re-read on the day - nursery intakes and open-day dates move weekly, and Purple Lion's Open Day is 23 January 2027.
- No follow-ups were due on 2026-12-28: LEAD-011 is dated 2026-12-29 and the 2026-12-31 group plus this run's predecessors are all later. The inbox held no reply from a person (two fresh delivery delays, one earlier hard bounce, the Solar Home Christmas auto-reply and the routine own-product alerts).
