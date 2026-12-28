# SEO Audit - Johannesburg, veterinary practices
- Date: 2026-12-28 (run 15)
- Agent: 04 Market Research & Lead Scout + 03 Brand QA & Compliance Inspector
- Service batch: **SEO_Local**
- Market/Country: **Johannesburg, South Africa** - tenth market, first in Africa
- Niche: **Veterinary practices** (small animal clinics and animal hospitals) - fourteenth vertical
- Batch size: **6 leads** (LEAD-103 to LEAD-108)
- Evidence: each practice's own live pages, read **2026-12-28**. No ad platform, no rank tracker and no crawl tool was used - every gap below is quoted from the page as served.

## 1. Why this market and niche
- `SEO_Local` had run once (run 7, Toronto optometry, LEAD-051-060). This is the second.
- Rotation: **South Africa is a new country** and **Johannesburg a new city**; veterinary practices have never been used in any service line.
- Fit: a vet practice depends on "vet near me" and "<suburb> vet" searches, most are single-site independents with a website built years ago, and the pages are rich enough that an audit can quote titles, headings, contact blocks and links without speculation.

## 2. Scouting method
1. A single web search for independent veterinary practices in Johannesburg returned a **VetDirectory listing page** (`vetdirectory.co.za/categories/public/gauteng/veterinary-practices/2`) carrying the practices' names, phone numbers *and email addresses*, plus the first two homepages in the index.
2. Candidate homepages were then read directly, one per practice, on 2026-12-28. Six produced enough quoted material for three defects each; **one did not** - `sandtonvet.co.za` returned **HTTP 500** on two attempts and was dropped rather than described (see §7).
3. No rank positions, no traffic data and no crawl of internal pages beyond what is named in each package. Where a claim depends on an absence (no address on the page, no email on the site), the package says what was searched for on that page, not that the thing does not exist anywhere.

## 3. Defect classes used (all quoted)
- **Page titles**: CMS defaults (`Home - oaklandsvet.co.za`), city-instead-of-suburb (`| Your Family Vet in Johannesburg` for a Linden practice), and title/H1 duplication.
- **Headings**: an H1 that is a slogan (`Sharing The Care Since 1943`), the same heading twice on one page (`Welcome to Linden Veterinary Clinic`), and a homepage with no heading above its first paragraph at all.
- **Contact and NAP**: a homepage with no address and no hours (Greenside), no address, phone or email at all (Riverclub), the same address block printed twice in two formats (Bromhof), an email on a Gmail or ISP mailbox while the site runs on its own domain (Bruma, Riverclub).
- **Links and destinations**: the shop link leaving the domain (Greenside → `pethero.co.za`, Bruma → `epetstore.co.za` + code `BRU1`, Riverclub → `epetstore.co.za` + code `RIV4`), internal navigation written as `http://` on an `https` site (Linden).
- **Domain trail**: three domains for one practice - `bromhof.vet` (site), `bromhofvet.co.za` (Facebook), `companionhealthcare.co.za` (email).
- **Wrong location data**: Oaklands' "Open in Maps" opens at `ll=37.805804,-122.241427` - San Francisco - for a Johannesburg clinic.
- **Content staleness**: every homepage image on Bruma's site served from `/wp-content/uploads/2016/`, `/2017/` and `/2021/` folders.

## 4. Leads packaged

| ID | Practice | Suburb | The three gaps (short) | Channel |
|---|---|---|---|---|
| LEAD-103 | Greenside Animal Hospital | Greenside | No address or hours on the homepage; H1 is a slogan; shop links to pethero.co.za | Email (directory-published) |
| LEAD-104 | Bruma Lake Veterinary Clinic | Cyrildene | Homepage images all from 2016-2021 folders; Gmail contact address; shop needs code BRU1 on epetstore.co.za | Email (on-site) |
| LEAD-105 | Linden Veterinary Clinic | Linden | Title says Johannesburg, not Linden; "Welcome to…" heading used twice; no address, http:// internal links | Email (directory-published) |
| LEAD-106 | Oaklands Veterinary Clinic | Oaklands | Both titles are CMS defaults; homepage is two sentences; contact map opens in San Francisco | Email (directory-published) |
| LEAD-107 | Bromhof Vet Practice | Randburg | Three domains; address block duplicated in two formats; "Animal co.mpanion" job titles | LinkedIn |
| LEAD-108 | Riverclub Veterinary Clinic | Sandton/Riverclub | No address, phone or email on the homepage; gate notice is the longest text; title/H1/H2 repeat | Email (directory-published) |

## 5. Compliance basis (South Africa)
- **POPIA** (Act 4 of 2013) and **ECTA s45** (Act 25 of 2002): five messages are prepared for addresses the practice publishes (one on its own contact block, four in its own directory listing); one lead is LinkedIn-only because no address was printed anywhere. Accurate sender identification ("Vamsi, Smart Pursuit"), a relevant message, a working opt-out, no purchased lists and no pattern-built addresses.
- **Where the address did not come from the site, the package says so** in the header and the body. Four of the five are directory-published rather than site-published, and each package names that source so the send can be re-checked first.
- **No ranking or traffic claim anywhere.** No package promises a position, an increase in calls, or a recovery of lost revenue; the QA block in every file states what was measured (nothing) and what was not.

## 6. Dedup check
`grep` over `leads_tracker.csv` for each domain, each phone number and each practice name + city against LEAD-001 to LEAD-102: **0 matches**. No veterinary lead existed, and the only African rows before this run are the Bengaluru dental/skin batches (India), which share no domain or phone.

## 7. Held back and dead ends
- **Sandton Veterinary Clinic** (`sandtonvet.co.za`) - **HTTP 500 on both attempts**, so no page evidence exists; excluded rather than described from a directory blurb.
- **Bakenkop Animal Hospital** (Centurion), **The Glens** (Glenvista), **Orange Grove Veterinary Hospital**, **Melville**, **Manorswood**, **Birnam** - all appeared in the same directory with emails and are viable for a second Johannesburg batch. Birnam's listing also shares Sandton's phone number (011 887 8158), which is worth checking before either is contacted.
- **Directory-only evidence** was not enough on its own: every packaged lead required a readable homepage. Practices that could not be read were dropped, not padded in.

## 8. Batch size rationale
Six, the norm, from seven readable candidates - the seventh (`sandtonvet.co.za`) failed to load. No directory-only, no single-defect and no franchise lead was needed to reach six. The vertical is unusually forgiving for this service: every practice had at least three quotable on-page items, and two (Oaklands, Riverclub) would support a full rebuild proposal rather than a three-edit fix, which is why LEAD-106 is priced at Full-Scale.

## 9. Send state
- **Nothing has been sent in this run.** Five Gmail drafts (103, 104, 105, 106, 108); LEAD-107 is LinkedIn-first.
- Planned outreach for all six: **2027-01-05**, with every page re-read on the day.
- No follow-ups were due on 2026-12-28. **LEAD-011 matures 2026-12-29** - still the first follow-up pass the programme has ever had - and the 2026-12-31 group (26 rows) follows.
- Inbox at the time of this run: 2 messages in the last 24 hours, both delivery-delay notifications, and no reply from a person.
