# Lead Research - Legal services / boutique law firms, London, UK
- Run: 5 (Run daily)
- Date: 2026-12-26
- Agent: 01 Lead Research & Market Scanner
- Output: LEAD-031 to LEAD-040 (10 packages, `01_sales_pipeline/outreach_drafts/LEAD-03*_london.md`, `LEAD-040_bishop_and_sewell_london.md`)
- Currency: USD only. Language: English only. No message in this run uses any other language or currency.

## 1. Rotation read (done before any research)

`01_sales_pipeline/leads_tracker.csv` as read at the start of this run: 30 rows, 10 columns, LEAD-001 to LEAD-030.

| Used so far | Where |
|---|---|
| Dental / dermatology / skin / interior design | Bengaluru, India |
| Physiotherapy | Mumbai, India |
| IT services | Hyderabad, India |
| Cafe / F&B | Pune, India |
| Boutique hotel | Jaipur, India |
| B2B SaaS | Austin, USA (run 4) |

`## Run Log` read as well: runs 1-4 covered Bengaluru, Mumbai/Hyderabad/Pune/Jaipur and Austin. **Legal services** has never been used as a vertical, and **the United Kingdom** has never been used as a market - there is no London row and no UK row anywhere in the tracker. Run 5 therefore takes the never-used vertical **and** the never-used country rather than a second pass at anything already worked.

Chosen rotation:
- **Vertical:** legal services / boutique law firms (SRA-regulated practices, 5-60 fee-earners)
- **Market:** London, United Kingdom
- **Why this vertical, concretely:** a law firm's homepage is its main intake route, and boutique firms buy their sites once and then leave them. Every leak below is a live, template-level defect on a page that takes enquiries - fixable, cheap to describe, and directly on the revenue path. Fee-earners also judge suppliers on precision, so quoting their own strings back is the strongest possible opener with this buyer.
- **Company size band kept:** independent London practices, not Magic Circle / international firms (no budget authority for a $350-$1,500 retainer at associate level, and long procurement chains).
- **Compliance basis for this market:** UK PECR (Privacy and Electronic Communications Regulations) + UK GDPR. B2B email to a **corporate subscriber** (LLP/Ltd) on a legitimate-interest basis, with the sender identified, a working opt-out and a specific relevance rationale in the message. No cold calls to sole traders, partnerships or individuals; sole-trader practices are marked LinkedIn-first and get no email at all.

## 2. Sources scanned

- `goodfirms.co/law-firms/london`
- `solicitors.com/central-london-solicitors.html`
- `020.co.uk/s/solicitors/city-of-london`
- `2findlocal.com` London lawyers
- `embassymagazine.com/directory-entry/lawyers/` (IFLG / BCL / Dawson Cornwell listings)

Homepages were then read directly, one firm at a time, and every hook below is quoted from the firm's own page on 2026-12-26.

Fetch failures, not retried: `simonsrodkin.co.uk`, `hanne-co.co.uk`, `freemanssolicitors.co.uk`, `burgessmee.co.uk` (HTTP 500), `wellerslaw.co.uk` (HTTP 500), `emlaw.co.uk/contact-us/` (page error), `taylorhampton.co.uk/contact-us/` (page error). Seven firms were checked and dropped because no live, quotable defect was found or the site could not be read - a firm with no evidence does not get a package.

## 3. Dedup log (all three points, plus mailbox)

Point 1 - root domain in `leads_tracker.csv` and in every existing draft filename: 0 matches for `clklegal`, `benchmark-solicitors`, `redmans`, `nathsolicitors`, `curzongreen`, `taylorhampton`, `gannons`, `emlaw`, `dawsoncornwell`, `bishopandsewell`.
Point 2 - last-10-digit phone: 0 matches for 38860378, 4054540, 36372298, 39838278, 34439576, 74275970, 74381060, 72422556.
Point 3 - business name + city: 0 matches for `clk`, `benchmark`, `redmans`, `nath`, `curzon`, `taylor hampton`, `gannons`, `em law`, `dawson`, `bishop`. Also 0 rows anywhere containing `legal`, `solicitor` or `law`, and 0 rows containing `london` / `uk`.
Mailbox check - Gmail `in:anywhere` across all ten domains (spam and trash included): **0 messages**, search scope complete. No firm in this run has been contacted before, and there is no prior thread to collide with.
Result: **10 new unique leads, no duplicates.**

## 4. The ten leads

| ID | Firm | Contact (as published) | Recommended offer | Three leaks (quoted from the firm's own pages) |
|---|---|---|---|---|
| 031 | CLK Legal, Lincoln's Inn Fields | info@clklegal.co.uk · +44 20 3886 0378 | Starter Growth $350/mo | Stale "global Microsoft outage" banner (July 2024) still on the homepage; H1 is "Welcome to CLK Legal" while the title targets London family/criminal/immigration; one mailbox and one line for four practices |
| 032 | Benchmark Solicitors, Clifford's Inn Passage | info@benchmark-solicitors.co.uk · 0203 405 4540 | Starter Growth $350/mo | Homepage slider renders its five slides twice; location copy says Bloomsbury WC1 in one block and "based in Temple" in another; hero images are camera-roll filenames (IMG_20250429_180147_HDR) |
| 033 | Redmans, Kingston + 8 London offices | enquiries@redmans.co.uk · 020 3637 2298 | Full-Stack Scale $750/mo | A one-star review ("off to ombudsman") sits unedited in the homepage carousel; the equity/share-option service link points at /#; one 2021 placeholder screenshot serves five service cards |
| 034 | Nath Solicitors, Bloomsbury Square | enquiries@nathsolicitors.co.uk · 020 3983 8278 | Starter Growth $350/mo | Two identical "Get In Touch" buttons side by side plus a third "Email Us"; the same reviewer appears as Shubha/Shuba/Shabha; every case study funnels into #modalQuickEnquiry |
| 035 | Curzon Green, Philpot Lane | enquiries@curzongreen.co.uk · 020 3443 9576 | Full-Stack Scale $750/mo | Practice headings render with escaped slashes ("Family \\ \\ Law"); the testimonial carousel repeats the same two quotes; several quotes credited only to a job title |
| 036 | Taylor Hampton, 218 Strand | 020 7427 5970 (no published email) | Full-Stack Scale $750/mo | Logos served at w=3840&q=75 for small marks; "Family Hacking" plus 13 services under two competing CTA paths; Elton John / Hugh Grant named without client-testimonial substantiation |
| 037 | Gannons, Holborn | 020 7438 1060 (contact form only) | Full-Stack Scale $750/mo | H1 reads "Enterpreneurial"; case-study thumbnails belong to other stories (angel-investors... -exit.jpg on a dismissal case); an unexplained "SBP Law" reference |
| 038 | EM Law, Shoreditch | site form (no published email) | Full-Stack Scale $750/mo | H1 renders as "Law Solicitors in London" with the brand missing; quote row and 16-tile graphic repeated three times in the markup; live `testnewimage.png` and a `construction-lawyers-2/` duplicate slug |
| 039 | Dawson Cornwell, Staple Inn | mail@dawsoncornwell.com · +44 (0)20 7242 2556 | Custom Enterprise from $1,500/mo | Nine-service grid renders three times; heading reads "InternationalAward"; a 2021 Chambers quote beside 2027 rankings |
| 040 | Bishop & Sewell, Russell Square | mail@bishopandsewell.co.uk · (BD) marketing@bishopandsewell.co.uk | Custom Enterprise from $1,500/mo | Cookie revisit icon prints as page content at the top of the page; the Lease Extension Calculator link is plain http://; five identical "Sign up for updates" CTAs over 2018 assets |

Offers were set from `00_company_os/packages_pricing.md` on the pattern it prescribes: Starter Growth for single-site practices with a weak digital base, Full-Stack Scale where the firm already has traffic and needs the pipeline tidied, Custom Enterprise for multi-office / multi-partner firms. Every figure is USD; no Indian pricing appears in any London package.

## 5. Channel plan

- **Email + LinkedIn (7):** 031 CLK, 032 Benchmark, 033 Redmans, 034 Nath, 035 Curzon Green, 039 Dawson Cornwell, 040 Bishop & Sewell - each has a published mailbox, so a Gmail draft exists.
- **LinkedIn-first (3):** 036 Taylor Hampton, 037 Gannons, 038 EM Law - no published email found on the pages checked, and no address has been guessed or pattern-built. The email copy is written and held inside each package, to be used only if a reply arrives and a mailbox is confirmed.
- Planned outreach 2026-12-28 (a Monday, inside UK business hours), FU1 2026-12-31, FU2 2027-01-05. Send window 09:00-11:30 Europe/London (14:30-17:00 IST).
- Note on timing: 2026-12-28 to 2027-01-05 sits across the UK Christmas/New Year break. The dates are recorded as planned, but expect slower replies and treat a quiet week as seasonal rather than as a negative signal - do not compress the follow-ups because of it.

## 6. Handoff to run 6

- Tracker now holds **40 rows**: LEAD-031 to LEAD-040 are `Drafted` with an empty `Next_Followup_Date`, per the never-set-a-date-without-a-Sent-confirmation rule. LEAD-011 remains the only `Sent` row (FU1 due 2026-12-29).
- Vertical and market added to the used list: **legal services** and **the United Kingdom**. Run 6 should pick a different vertical and will only return to the UK if a specific city-level gap justifies it.
- Re-verify before sending: all ten firm names, addresses and phone numbers above, plus the seven published mailboxes. Firm websites churn; two months from now a "live defect" may have been fixed, so re-read the relevant page before the first message goes out.
- Nothing has been sent. Seven Gmail drafts, three LinkedIn-first holds, zero sends.
