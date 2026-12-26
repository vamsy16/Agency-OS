# Lead Research — Interior Design Studios in Bengaluru (Run Daily, 2026-12-26)
- Date: 2026-12-26
- Agent: 04 Lead Scout & Market Researcher
- Client/Lead: LEAD-016 through LEAD-020
- Status: Complete — five leads researched, deduplicated; outreach drafted, not sent
- Version: 1.0

## Scope and Method
- Niche/City: interior design / turnkey home interior studios, Bengaluru (third vertical after dental in run 1 and skin clinics in run 2, so the pipeline is not saturated with one category).
- Research date: 2026-12-26, using Arena.ai native web search and page browsing. No outbound network calls from scripts.
- ICP: independent studios and small chains with a live website, publicly listed business contact details, and observable site/conversion/compliance defects that Starter Growth or Full-Stack Scale fixes.
- Limitations: not a raw-HTML audit, Lighthouse/speed test, mobile-device test, Search Console review or Google Business Profile dashboard audit. Page-content observations come from the rendered pages on 2026-12-26; anything taken only from search index or directory listings is labelled as such. No review counts, project counts or client outcomes are asserted by us — every number below is quoted from the business's own public material.
- Nothing in this batch has been sent.

## Lead Summary
| Lead ID | Studio | Area | Primary issue | Recommended offer | Tracker status |
|---|---|---|---|---|---|
| LEAD-016 | Tili Kitchens | Jayanagar | Stats render as "0+", 13 vs 12 years conflict, `?page_id=` link and a "Turkey" typo | Starter Growth | Drafted |
| LEAD-017 | De Panache | Koramangala | "12345678910" artifact, portfolio card titles/URLs/copy belong to different projects, keyword-stuffed headings | Full-Stack Scale | Drafted |
| LEAD-018 | Carafina | Indiranagar | Raw PHP code in an image URL, three stacked "best interior designers" headings, conflicting team/project numbers | Starter Growth | Drafted |
| LEAD-019 | Eleganzza Interiors | Indiranagar | Stock Pexels photos presented as project imagery, unverifiable one-line testimonials, WhatsApp-only CTAs | Starter Growth | Drafted |
| LEAD-020 | Relgrow | Domlur | Locality doorway pages with duplicated copy, no project evidence, first-name-only testimonials | Full-Stack Scale | Drafted |

## Deduplication Log (`AGENTS.md` §5.8 Rule 1)
Checked 2026-12-26 against all 15 existing rows (LEAD-001–015) on all three points. Generic vocabulary (`interior`, `design`, `designers`, `studio`, `home`, `homes`, plus legal suffixes and the city) was removed before name comparison.

| Candidate | Root domain | Phone (last 10) | Name + city | Result |
|---|---|---|---|---|
| Tili Kitchens | `tilikitchens.in` — no match | `9353104446` — no match | brand token `{tili, kitchens}` — no match | Accepted → LEAD-016 |
| De Panache | `depanache.in` — no match | `9620131348` — no match | `{panache}` — no match | Accepted → LEAD-017 |
| Carafina | `carafina.in` — no match | `9900035665` — no match | `{carafina}` — no match | Accepted → LEAD-018 |
| Eleganzza Interiors | `eleganzza.in` — no match | `9880521637` — no match | `{eleganzza}` — no match | Accepted → LEAD-019 |
| Relgrow | `relgrow.com` — no match | `9008504821` — no match | `{relgrow}` — no match | Accepted → LEAD-020 |

No candidate was skipped: the previous 15 rows are dental and skin clinics with unrelated domains, phone numbers and brand names. Re-run before appending to the tracker, per the protocol's second check.

---

## LEAD-016 — Tili Kitchens (Jayanagar)
- Website: https://tilikitchens.in/
- Public business contact: sales@tilikitchens.in | +91 93531 04447 / +91 935 310 4446 | 1877, 39th Cross, 11th Main, Jayanagar 4th T Block, Bengaluru 560041 (from the site's contact block).
- Supporting sources: https://tilikitchens.in/ ; https://tilikitchens.in/kitchen/ ; https://tilikitchens.in/wardrobe-2/

### Top 3 Revenue Leaks
1. **The trust counters show "0+".** The homepage renders "0+ Years Of Experience", "0+ Turnkey Projects" and "0+ Projects Handed over" — the animated counters never initialise, so a first-time visitor sees a studio with zero years and zero projects while the copy below claims "over 13 years of expertise". Source: https://tilikitchens.in/
2. **Two different experience claims on the same page.** The homepage says "With over 13 years of expertise", while the indexed description of that same page says "With over 12 years of expertise and 1,200+ successful projects". A prospect comparing the search result and the page sees two figures. Sources: https://tilikitchens.in/ and its search-indexed snippet.
3. **Broken internal URLs and a visible typo in the portfolio.** The "Modular Kitchens" card links to `https://tilikitchens.in/?page_id=1267` (a raw WordPress page-ID URL rather than a slug), the wardrobe banner image links to `/wardrobe-2/` while the wardrobe section CTA uses `/wardrobe/` (two URLs for one service), and a project is titled "Turkey Interiors for 4BHK Villa" instead of "Turnkey". Source: https://tilikitchens.in/

### Offer Angle
Starter Growth: fix the counters and the broken/duplicate URLs, standardise the experience claim, correct the project titles, then on-page local SEO for "interior designers Jayanagar" and GBP work.

---

## LEAD-017 — De Panache (Koramangala)
- Website: https://depanache.in/
- Public business contact (from public directory/social listings, not the homepage): info@depanacheinteriors.com | +91 96201 31348 | No-45, 7th Cross, 16B Main, 4th B Block, Koramangala Extension, Bengaluru 560034. Note the mismatch: website domain is `depanache.in`, published email domain is `depanacheinteriors.com`.
- Supporting sources: https://depanache.in/ ; https://www.facebook.com/DePanache/ ; https://search4list.com/top-20-interior-design-companies-in-bangalore/
- This is the strongest brand in the batch — national media coverage (HT, Times of India, The Hindu, Deccan Chronicle), video testimonials and a deep portfolio. The leaks are technical/content integrity, not reach, which is why the pitch is Full-Stack Scale.

### Top 3 Revenue Leaks
1. **A stray "12345678910" is rendered at the top of the homepage body.** It is the first text on the page, before the "Decoding Your Unsaid Desires" hero — leftover markup from a counter or tab component. Source: https://depanache.in/
2. **Portfolio cards point at the wrong projects.** Card titles, URLs and body copy disagree across the grid: "L & T Raintree Boulevard Hebbal" links to `/portfolio/prestige-lakeside-habitat-…/` and the copy describes "Prestige Lakeside Habitat Villa Property at Varthur"; "Brigade Orchards Devanahalli 5BHK" links to `/portfolio/jayabheri-hyderabad/`; "Prestige City Aspen Greens Villa 2" links to `/portfolio/raghu-acharya-mysore/` and its copy describes a Mysore residence; "Villa at Banashankari 4BHK" links to `/portfolio/villa-at-jayanagar/`; "Raheja Viverea Koramangala" links to `/portfolio/sobha-indraprastha/`. Ten cards reviewed, at least eight mismatched — a high-ticket buyer clicking through lands on a different project, sometimes a different city. Source: https://depanache.in/
3. **Keyword-stuffed, near-duplicate headings and prose.** The H1 "Interior Designers in Bangalore" is immediately repeated as an H2, then as "WE ARE THE BEST INTERIOR DESIGNERS IN BANGALORE", and the page body repeats variations of "best interior designers in Bangalore" dozens of times (plus the anchor text "list of interior designers in bangalore" inside the paragraph). It reads as written for a crawler, not for a ₹25 lakh buyer, and is the kind of pattern that ages badly with each search update. Source: https://depanache.in/

### Offer Angle
Full-Stack Scale: fix the portfolio data model (title ↔ slug ↔ copy), clean the page structure and heading hierarchy, convert the media coverage into a proper trust section with links, then SEO + tracking + a measured enquiry path across the portfolio and service pages.

---

## LEAD-018 — Carafina (Indiranagar)
- Website: https://www.carafina.in/
- Public business contact: welcome@carafina.in | +91 9900035665 | No 3478/J, 1st Floor, Shiva Krupa Chiru Mansion, 13th A Main Road, HAL 2nd Stage, Indiranagar, Bengaluru 560008 (from the site footer and public directory listings).
- Supporting sources: https://www.carafina.in/ ; https://www.carafina.in/contact.html ; https://search4list.com/top-20-interior-design-companies-in-bangalore/

### Top 3 Revenue Leaks
1. **Raw PHP code is printed inside an image URL in production markup.** One project thumbnail is served as `…/lapalazzo-interiors-bangalore.png?%3C?php%20echo%20rand(0,%202);%20?%3E` — a cache-busting `<?php echo rand(0, 2); ?>` snippet was never compiled and shipped to the browser instead. It shows up in the page source, in link previews, and in any audit a prospective client runs. Source: https://www.carafina.in/
2. **Three stacked, near-identical "best interior designers" headings.** The page opens with an H2 "Who We Are", then H1 "Best Interior Designers in Bangalore", then H2 "Best Interior Designers in Bangalore", then H2 "WE ARE THE BEST INTERIOR DESIGNERS IN BANGALORE" — four headings in a row, three of them the same phrase. Heading hierarchy is inverted (H2 before H1) and the repetition does the opposite of what it is meant to. Source: https://www.carafina.in/
3. **Team and project numbers that don't reconcile.** "Prartana HS — over 7 years of experience… designed over 400 World Class Homes"; "Trisha Shetty — team who have completed over 500 fabulous homes"; the page copy elsewhere says "over 8 Years of Experience". Three overlapping counts of years and homes, none attributed to a source. Source: https://www.carafina.in/

### Offer Angle
Starter Growth: strip the leaked code and fix the cache-busting properly, rebuild the heading structure around one intent per page, consolidate the team/experience proof into a single defensible claim, then service-page SEO and GBP work.

---

## LEAD-019 — Eleganzza Interiors (Indiranagar)
- Website: https://eleganzza.in/
- Public business contact: info@eleganzza.in | +91 9880521637 | Building No. 706, Gokul, 1st Floor, 7th Main, 80 Feet Rd, near HDFC Bank, HAL 2nd Stage, Indiranagar, Bengaluru 560008 (from the homepage and the Reach Us page).
- Supporting sources: https://eleganzza.in/ ; https://eleganzza.in/reach-us/

### Top 3 Revenue Leaks
1. **The homepage gallery is generic stock photography, not project work.** The four images in the main visual strip are served from the site's uploads folder with Pexels filenames — `pexels-thiha-soe-2746200-…`, `pexels-shaza-jocarlos-…`, `pexels-ranamatloob567-…`, `pexels-achraf-borkadi-…` — and are presented without any label to distinguish them from the studio's own projects. A homeowner choosing a ₹5 lakh-plus partner checks this first. Source: https://eleganzza.in/
2. **Testimonials that cannot be verified.** The three testimonials are one-line generic quotes credited to first names only ("DEENA DAYALAN.D", "Mark .M", "Shivakumar") with no project, location, date, photo or link to a Google/Practo/Houzz review — next to a "designing and building homes since 2010" claim. Source: https://eleganzza.in/
3. **Every call to action is a WhatsApp deep link.** The H1 itself is a `wa.me/919880521637` link, and the primary "Book a Free Consultation and Site Inspection" button is the same link; the homepage has no form, no click-to-call and therefore no way to attribute an enquiry to a page, a postcode or a campaign. Source: https://eleganzza.in/

### Offer Angle
Starter Growth: replace stock imagery with labelled project photography (or clearly crediting stock as illustrative), convert the testimonials to sourced reviews, add a form + call CTA alongside WhatsApp, then local SEO for "interior designers Indiranagar" and GBP posts.

---

## LEAD-020 — Relgrow (Domlur)
- Website: https://relgrow.com/ (page reviewed: https://relgrow.com/resources/interior-designers-in-jayanagar/)
- Public business contact: info@relgrow.com | +91 8904665400 / +91 9008504821 | No 5, 1st Cross Road, 3rd Floor, Krishna Reddy Colony, Domlur Layout, Bengaluru 560071 (from the site's contact block).
- Supporting sources: https://relgrow.com/resources/interior-designers-in-jayanagar/
- Note the mismatch: the page targets Jayanagar but the published studio address is Domlur Layout — worth confirming with the owner which is the current address.

### Top 3 Revenue Leaks
1. **Locality doorway pages with duplicated copy.** The reviewed page is one of a set targeting every Bengaluru locality — Electronic City, HSR Layout, Bellandur, Koramangala, Indiranagar, Whitefield, Jayanagar, Yelahanka, JP Nagar, Marathahalli, Bannerghatta Road, Hebbal, BTM Layout, Banaswadi, Kanakapura Road and more — with the same structure and near-identical copy, from a studio whose listed address is Domlur. Each page claims neighbourhood-specific work ("projects across Jayanagar's 4th, 6th, 7th, and 9th Blocks") without a single project link. Source: https://relgrow.com/resources/interior-designers-in-jayanagar/
2. **No verifiable project evidence behind the headline claims.** "Over 15 years of experience and 500+ completed projects" is followed by portfolio "proof" that is a three-bullet list ("2BHK Apartment Interiors in 6th Block", "Luxury Villas with modular kitchens in 7th Block", "Office Spaces with ergonomic layouts in 9th Block") and two generic images, one of which is a numbered stock file (`645.jpg`). Source: https://relgrow.com/resources/interior-designers-in-jayanagar/
3. **Testimonials with first names only, on a page claiming 500+ projects.** "Rohit & Priya, 2BHK Apartment, 6th Block" and "Sunil, Office Space, 7th Block" — no full attribution, project photo, or link to a Google review, which weakens an otherwise reasonable offer and is exactly the point a careful buyer probes. Source: https://relgrow.com/resources/interior-designers-in-jayanagar/

### Offer Angle
Full-Stack Scale: consolidate the locality doorway set into 6–8 real location pages with genuine project evidence, build a project/portfolio structure that supports the 500+ claim, replace the testimonials with sourced reviews, and add tracked enquiry paths per locality.

---

## Handoff to Agent 05 (Sales Closer)
- Five deduplicated leads (LEAD-016 to LEAD-020) are in `01_sales_pipeline/leads_tracker.csv` with `Outreach_Status=Drafted` and an empty `Next_Followup_Date` (nothing is sent yet).
- All five publish an email address, so all five get a Gmail draft; the offers above come from `00_company_os/packages_pricing.md`.
- Re-verify the quoted page content immediately before sending: several of these defects are the kind a developer fixes after a single support call, and a stale opener costs credibility.
