# Social Audit — run blocked at the evidence stage — 2026-12-26

- Run: **`Run social-sales`** (no count/industry/location given) → explicit service command, `Lead_Type = Social_Media`
- Batch: **0 leads.** Blocked before qualification — see §4. Nothing was invented to fill the batch.
- Tracker: **unchanged at 70 rows × 11 columns** (40 `General_SEO`, 10 `Paid_Ads`, 10 `SEO_Local`, 10 `Web_Design`)
- Packages written: **0** · Gmail drafts created: **0**
- Filename note: the `_<motion>_audit_<industry>_<city>_<date>.md` convention assumes a batch that reached qualification. No industry or city was scouted to the point of naming, so this file is named for what it is — a blocked run — rather than borrowing an industry/city label it never used.

---

## 1. Step 1 — reply scan and due follow-ups (all leads, all `Lead_Type`) — completed

- **Reply scan:** Gmail `in:inbox newer_than:4d` returned two messages, both non-leads — a Google security alert (26 Dec) and a Rank Math Christmas promotion (25 Dec). **Zero lead replies** across all 70 rows, including the one sent thread (LEAD-011).
- **Due follow-ups:** the only dated row that is live is **LEAD-011** (`Sent`, `Next_Followup_Date` 2026-12-29) — three days out, **not due**. LEAD-001/002/004/005 carry legacy dates from May 2026 that were already logged as unresolved in earlier runs; they were not advanced and no follow-up was fabricated for them.
- Result: **nothing to draft from step 1.** This part of the run is complete and unaffected by the blockage below.

## 2. Coverage read (§5.9 Rule 1) — completed

| Run | Command | Industry | Market | `Lead_Type` |
|---|---|---|---|---|
| 4 | `Run daily` | B2B SaaS | Austin, USA | `General_SEO` |
| 5 | `Run daily` | Boutique law firms | London, UK | `General_SEO` |
| 6 | `Run ads-sales` | Auto care / PPF studios | Dubai, UAE | `Paid_Ads` |
| 7 | `Run seo-sales` | Optometry / eye care | Toronto, Canada | `SEO_Local` |
| 8 | `Run web-sales` | Driving instruction | Melbourne, Australia | `Web_Design` |

- **`Social_Media` has never been run** — no history to avoid within the motion.
- **Markets never worked:** Ireland, New Zealand, Singapore, South Africa, Germany, the Netherlands, the Gulf outside the UAE, and every country not listed above. **Industries never worked:** fitness/yoga studios, restaurants, salons and barbers, veterinary, childcare, dental labs, home services, and every other vertical outside the nine in the tracker.
- **Intended pair, recorded so the next attempt does not re-litigate it:** **boutique fitness & yoga studios in Auckland, New Zealand** — never-used industry, never-used market, and a vertical where the Instagram grid *is* the storefront, which is exactly the buyer the Monthly Social Media & Carousel Content Engine is priced for. Held, not started, because no evidence could be read (below). Stale if not used within 30 days.

## 3. What this motion requires as proof (§5.11 Rule 1)

A `Social_Media` lead qualifies only on live profile evidence: **a visible last-post date 30+ days old, or an abandoned/inconsistent grid, or no link/booking path in the bio**, on a business that is otherwise trading. The rule also states the disqualifier explicitly: **"a profile whose post dates cannot be seen"** does not qualify — and "not enough followers" is not a signal.

So the motion cannot run on second-hand descriptions, review counts or follower counts. It needs the profile itself.

## 4. The blocker — probe log (2026-12-26)

Every public platform that carries the evidence refused an anonymous fetch from this environment:

| Target | Result |
|---|---|
| `instagram.com/cranbournedrivingschool/` | **HTTP 400** |
| `instagram.com/cranbournedrivingschool/?hl=en` | **HTTP 400** |
| `facebook.com/cdslearning2drive` | **HTTP 403** |
| `facebook.com/cdslearning2drive/` (web.) | **HTTP 403** |
| `m.facebook.com/cdslearning2drive` | **HTTP 403** |
| `linkedin.com/company/<page>` (two URL forms) | **HTTP 400** |

Arena connectors (checked this run, not assumed): **Instagram — unsupported · Facebook — unsupported · LinkedIn — unsupported.** Only Gmail and Google Sheets are connected, and neither carries profile data.

**Fallback attempted, and it is not enough:** a search-engine query for Melbourne profiles does return public profile summaries —

> "1,175 Followers, 1,747 Following, 1,563 Posts — See Instagram photos and videos from Diploma Driving School (@diplomadrivingschool)"
> "36 Followers, 8 Following, 113 Posts — Punjab Driving School Melbourne (@punjabdrivingschoolmel)"

— but a follower count, a total post count and a bio line are **not** a last-post date, a grid, or a bio-link state. Building a `Dormant profile` or `No booking path` pitch on them would be exactly the guess `§5.11 Rule 1` forbids ("never substitute a guess for the proof"). One number in that snippet also shows the trap: 1,563 total posts says nothing about whether the last one was yesterday or last March.

**Deliberately not attempted:** third-party Instagram/Facebook mirror sites, "viewer" front-ends, cached copies and logged-in sessions. `§5.11 Rule 7` forbids bypassing consent walls or bot protection to obtain the data, and that rule outranks the desire to fill a batch.

## 5. Outcome, and what was *not* done

- **0 leads appended.** The tracker stays at 70 rows and no `Social_Media` row exists, so the motion remains unproven rather than dishonestly populated.
- **0 packages, 0 drafts, nothing sent.** No LinkedIn note was written either — a connection request built on a profile gap nobody observed would be a lie in the first line.
- The three evidence-based motions all remain sound: `Paid_Ads` (public ad libraries), `SEO_Local` (public search results and page source) and `Web_Design` (the site itself) all worked from this environment on the same day. The block is specific to social platforms.

## 6. How to unblock — options, in order of fidelity

1. **Run the command in a session with a browser** (the operator's own machine, a logged-in human session, or any environment where the platform renders anonymously). The scout then reads the grid, the last-post date and the bio exactly as the rule requires.
2. **Supply the profile URLs and let the operator confirm dates.** The pipeline can prepare candidates and hold them at `Needs evidence`; a human pastes the last-post date and the bio-link state, and the run resumes from step 3. This keeps the proof standard intact because a human is looking at the profile, not an LLM guessing.
3. **Approve a scope change**: a `Social_Media` variant qualified on *website-side* evidence only — e.g. a business whose own site embeds a dated feed widget, or a footer that links a handle the site itself declares dormant. This is a lower standard and needs an explicit protocol decision; it is **not** applied here.
4. **Skip the motion in rotation** — see §7, which matters more than the batch itself.

## 7. Protocol consequence — flagged, not patched

`§5.11 Rule 9` makes `Run daily` scout the **least recently used** `Lead_Type`, and a type that has **never** been run outranks every type that has. `Social_Media` can never be run from this environment, so from today **every bare `Run daily` will select `Social_Media`, and every one of them will end exactly like this run** — the rotation will stall on the one motion whose evidence is unreachable, while `Paid_Ads`, `SEO_Local` and `Web_Design` stop getting new batches.

That needs a decision the operator owns; guessing it myself would silently rewrite the protocol. The candidate fix, for approval:

- add a `Blocked` state per `Lead_Type` in the Run Log, and a Rule 9 sub-clause — *a type whose evidence source is blocked is skipped in selection, and the audit note that recorded the block must be named in the summary*; or
- rule that `Social_Media` runs only when the operator supplies profile evidence (option 2 above), and is otherwise skipped.

Until one of those is adopted, `Run daily` should be run as a manual service command (`Run ads-sales` / `Run seo-sales` / `Run web-sales`) so the rotation does not burn itself on the blocked type.

## 8. Handoff

- **To Agent 02:** run-9 logged as blocked, with the tracker untouched and no draft created.
- **To Agent 04:** the intended pair (boutique fitness & yoga / Auckland) is on record in §2; the moment profile evidence is reachable, the scout starts there rather than re-running the coverage read.
- **To the operator:** the decision in §7 is the one that affects every future `Run daily`.
