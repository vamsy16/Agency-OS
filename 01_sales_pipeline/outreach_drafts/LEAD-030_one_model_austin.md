# Outreach Draft — LEAD-030 One Model
- Date: 2026-12-26
- Agent: 05 Outreach & Sales Closer
- Client/Lead: LEAD-030 — One Model, Austin, USA
- Status: Draft — QA passed; not sent
- Version: 1.0
- Niche/City: B2B SaaS / Austin, USA
- Market/Country: USA
- Currency: USD only (international column; no Indian pricing anywhere in this file)
- Language: English
- Send window: 09:00–11:30 America/Chicago (20:30–23:00 IST)
- Local compliance basis: CAN-SPAM — honest subject, business identity in the body, working opt-out, no cold SMS/WhatsApp (TCPA)
- Primary channel: Email + LinkedIn
- Recommended offer: Full-Stack Scale ($750/mo)
- Dedup check: root domain / last-10-digit phone / business name + city → no match against LEAD-001–020 (checked 2026-12-26; log in the research note)
- Planned outreach: 2026-12-28
- Research note: `01_sales_pipeline/outreach_drafts/_lead_research_b2b_saas_austin_2026-12-26.md`

## Lead Summary
- Contact: sales@onemodel.co | australia@onemodel.co | no phone published (from the contact page)
- Website: https://www.onemodel.co/
- Channel/angle: Email + LinkedIn — Every in-page CTA points at /cs/c/?cta_guid=
- Personalization hooks (from leaks):
  1. Every in-page CTA points at /cs/c/?cta_guid=...&signature=...&redirect_url=... instead of the destination page.
  2. Each of the seven features is rendered twice: a tab set (#tab1-#tab7) above the same seven as an accordion.
  3. The top of the page stacks two headlines and the H1 runs together: "the workforce and AI.We measure the impact of both."

## Cold Email
**To:** sales@onemodel.co

**Subject:** One Model - every CTA on your homepage is a signed HubSpot redirect

**Body:**
Hi One Model team,

I read through onemodel.co and the contact page this week. The AI-impact measurement angle is well differentiated in a category full of dashboard vendors, which is why these stood out:

1. Every in-page CTA passes through a signed HubSpot redirect: Explore Data Mesh, Explore Data Stories, See One AI Assistant, Explore Forecasting and Watch our MCP in Action all point at /cs/c/?cta_guid=…&signature=…&redirect_url=… . When a signature rotates the buttons break, and no link value reaches the destination pages.
2. Each of the seven features is rendered twice on the homepage: a tab set (#tab1 … #tab7 - all homepage anchors) above the same seven features as an accordion. It doubles the page for no extra information.
3. The top of the page stacks two headlines ("Measure the Impact of Your AI Investment" above the H1) and the H1 runs together: "Two forces power your company: the workforce and AI.We measure the impact of both." The contact page then promises "Email or phone us directly" and lists only email addresses.

Item 1 is the one with real consequences: a CTA that depends on a signed redirect is a CTA that can 404 without anyone noticing.

Would a 15-minute call be useful, or shall I send a one-page list?

If you'd prefer not to receive further emails, reply "unsubscribe" and I won't contact you again.

Best Regards,
Vamsi
Smart Pursuit
7095024220

## LinkedIn
**Connection note:** Hi One Model team - every homepage CTA is a signed HubSpot /cs/c/ redirect, and each feature appears twice (tabs + accordion). Happy to share a short fix list.

**DM:** Hi, quick note on onemodel.co: the CTAs all route through /cs/c/?cta_guid=...&signature=..., and each feature renders twice (tabs above the accordion). I can send a short list. Useful? Reply "stop" if not.

## Follow-Up 1
**Planned date:** 2026-12-31 (3 days after planned outreach)

Hi One Model team, following up on the CTA routing. Linking straight to the destination page (and keeping the tracking in the button, not the URL) removes a failure mode and gives each product page a real inbound link. Happy to send the list. If not relevant, reply "stop" and I'll close the loop.

## Follow-Up 2
**Planned date:** 2027-01-05 (8 days after planned outreach)

Hi One Model team, closing the loop for now. If the CTA routing, the duplicated feature blocks and the headline stack become priorities, I'm glad to scope it - audit first, no commitment. Reply "unsubscribe" to stop all follow-ups; otherwise no action is needed.

## Discovery Call Objection Script
**CTA:** Book a 15-minute audit of the issues above. No site access, ad-account access or analytics needed for the call.

### "It's too expensive"
- Acknowledge: A retainer is a real line item, and a US$750 one needs to earn its place.
- Reframe: The first deliverable is a written audit of what is already broken — it costs nothing to receive.
- Proof/logic: the /cs/c/ redirect URLs and the duplicate feature blocks are in the live markup. Full-Stack Scale covers the fix list plus ongoing on-page work, with scope and pricing in a written proposal and no ranking, traffic or revenue guarantee.
- Close: Would a short call about the CTA routing help?

### "We already have an agency"
- Acknowledge: Understood — I'm not proposing a switch.
- Reframe: Their work may be fine; these are live defects on the public site today, not a strategy disagreement.
- Proof/logic: the /cs/c/ redirect URLs and the duplicate feature blocks are in the live markup.
- Close: Would the written list help when you raise it with them?

### "We don't have time right now"
- Acknowledge: A product company's marketing queue is always behind the roadmap.
- Reframe: 15 minutes, after hours if easier, from public pages only.
- Proof/logic: Findings can be sent as a short document your team actions whenever.
- Close: Would 08:30 Central on a weekday suit?

### "Send me details"
- Acknowledge: Sensible before any call.
- Reframe: I'll send a one-pager: the three issues, the fix order, and what the corrected version would say.
- Proof/logic: Deliverables, inputs and exclusions listed; nothing invented, no unverifiable counts from us.
- Close: Email or LinkedIn for the one-pager?

### "Not interested"
- Acknowledge: Understood, and thanks for replying.
- Reframe: I'll leave it there.
- Proof/logic: No further messages unless you ask.
- Close: Reply "list" any time and I'll send the findings without a call.

## QA Review
- Status: PASS
- Reviewed by: Agent 03 Brand QA & Compliance Inspector
- Review date: 2026-12-26
- Notes: Redirect URLs, duplicate feature blocks and the headline text are quoted from the live page; no performance or ranking claim. Contact details match the published contact page. English-only copy. No fabricated metrics, reviews, project counts or guarantees; every quoted string, URL and number belongs to the company's own public material and is used only to show an inconsistency. One currency (USD) and no INR reference. Clear CTA and opt-out present. Nothing has been sent — Gmail draft only.
