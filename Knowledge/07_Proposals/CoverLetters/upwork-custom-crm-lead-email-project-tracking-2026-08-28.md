# Cover Letter — Custom CRM Build (Lead Management, Email Outreach & Project Tracking), Upwork

**Job:** Custom CRM Build - Lead Management, Email Outreach & Project Tracking
**Job URL:** https://www.upwork.com/jobs/~022093079825428123073
**Job ID:** ~022093079825428123073
**Date:** 2026-08-28
**Rate quoted:** $45/hr (client budget $30–60/hr, Expert; avg bid on job ~$36/hr)
**Connects spent:** 12
**Proposal ID:** 2093083581637808129
**Status:** Submitted

**Client:** Video/marketing agency, US (Carrollton, TX). Payment + phone verified. Member since Sep 2021, 3 jobs posted, 0% hire rate (mild flag — offset by fresh post, <10 proposals at submit time, and "willing to pay higher for experienced").

**Note:** An unintended "3% every 3 months" rate-increase term was submitted with the proposal (stray input during rate-field entry). Favorable to Waqas if hired; editable for ~6h or until client views. Left in place pending Waqas's call.

---

The hard part of a CRM like this isn't the pipeline board — it's making sure every enquiry, email, and production update lands in one place automatically, so nothing stays buried in someone's inbox. That's the difference between a CRM the artist's team actually uses and one they forget to update.

I've built this shape before. The closest is an operations platform for a courier business: an Angular admin panel over a Node/TypeScript API, where every job moves through a defined multi-stage chain rather than a flat status field, with role-based access so the owner and front-line staff each see only what's theirs, plus a reporting layer on top. Same core pieces you're describing — a staged pipeline, role-scoped logins, one dashboard tying it together.

Two you can look at directly:
- achievemso.com — a multi-role platform (four user types) where a request moves through submission -> review -> authorisation -> delivery, every action audit-logged. Built end to end.
- estatehubisb.develenza.com — a public site plus a management portal where non-developers add and manage records without touching code.

How I'd approach v1 — a working core, then build out:
1. Auth + roles — the artist and their team, with access levels (full access vs. work-leads-only, etc.).
2. Lead pipeline — every enquiry as one record with source, contact details, notes and a full activity log; stages from first contact through to booked; drag a lead between stages.
3. Email inside the system — send from a lead, replies threaded back onto that lead, opens and clicks tracked, full history without leaving the record. Transactional provider (Postmark or SendGrid) with inbound parsing for replies.
4. Project tracking — when a lead is booked it becomes a project with its own stages (brief -> in progress -> review -> delivered), so you can see what stage every piece is at.

Then we iterate from real usage instead of a big upfront spec — which matches how you want to work. Stack: Node.js/NestJS + PostgreSQL + React, clean and documented, client owns the repo from day one.

One question that shapes v1: for email outreach, is this mostly 1:1 replies to enquiries, or do you also want templated sequences / bulk sends? That decides how much of the email layer we build first.

Happy to walk through the courier platform in more detail on a call.

Waqas Ahmad
