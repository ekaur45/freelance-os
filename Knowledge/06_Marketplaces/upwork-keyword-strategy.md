---
id: upwork-keyword-strategy
category: Marketplace
platform: Upwork
priority: High
related:
  - upwork.md
  - Knowledge/09_Portfolio/healthcare-case-studies.md
  - Knowledge/09_Portfolio/saas-case-studies.md
  - Knowledge/09_Portfolio/dashboard-case-studies.md
  - Knowledge/09_Portfolio/api-integration-case-studies.md
---

# Upwork Keyword Strategy

Live profile: `/freelancers/waqasahmad2024` (id `~01a2a1f1fe721b02c1`), displays publicly as "Waqas A.".

## Context

Upwork discontinued the "Specialized Profiles" feature — one freelancer account now has a single profile that has to cover every niche, rather than a separate profile per specialization. That constraint shapes everything below.

**Correction (2026-08-12):** An earlier version of this strategy assumed the title had to stay narrowly healthcare-only or risk losing ranking on healthcare searches. That was an untested assumption, not a verified finding — checking `https://www.upwork.com/nx/search/talent/?nbs=1&q=HL7%2FFHIR` directly showed page-1 results include genuinely broad, non-healthcare-first titles (Ganesh V.: "Java Full Stack Architect | Healthcare, SaaS, Mobile | HL7 FHIR"; Usama N.: "AI Automation Architect | .NET Core, SQL, HL7 FHIR, AI, n8n & SaaS"), so Upwork's title match rewards the presence of the exact keyword phrase, not topical purity of the whole title. The title was broadened accordingly — see Profile Optimization Log.

**Technical note:** the "Your title" field has a hard 70-character limit (confirmed by testing — text beyond 70 chars is silently truncated on type, no error shown).

## Baseline Finding (2026-08-12)

Searched `HL7/FHIR, HIPAA & AI Integration` on Upwork talent search (logged in as the profile owner). Profile ranked **#7 of 1,058 results, page 1**. Fahad W. — $0 earned, no Job Success badge — ranked #4, ahead of this profile, apparently on skill-tag keyword density alone (his tags include `FHIR`, `Electronic Medical Record`, `Healthcare`, `Healthcare IT` explicitly; this profile's tags did not include `FHIR` at all despite it being in the title). This is the evidence base for prioritizing skill-tag fixes below.

## Tier 1 — Primary keywords (title + top skill tags)

Core differentiator. Each is backed by a specific delivered case study, not just service-page claims.

| Keyword | Evidence |
|---|---|
| HL7 / HL7 integration | Repose Healthcare (HL7 ORU lab parsing), Serverless HL7 Lambda pipeline, Multi-EMR SOAP notes app |
| FHIR | dbooker — SMART on FHIR project |
| SMART on FHIR | dbooker — full provider-launch integration, both launch modes |
| HIPAA / HIPAA compliance | AchieveMSO — 500+ providers, SOC 2 Type II |
| EHR/EMR integration | Nearly every healthcare case study |
| Epic EMR / Epic EHR API | Two independent Epic demo integrations (Upwork + Fiverr clients) |
| Athena Health, AdvancedMD, Practice Fusion | Multi-EMR SOAP notes app — 3 vendor OAuth integrations |
| Healthcare interoperability | dbooker, Multi-EMR SOAP notes |
| OAuth 2.0 (healthcare context) | dbooker, standalone OAuth server, Multi-EMR app |
| Electronic Medical Record | Fahad W. ranking-comparison evidence |

## Tier 2 — Secondary keywords (skills list + overview, not title)

Cross-cutting terms that serve healthcare searches *and* the broader portfolio without diluting the healthcare hook.

| Keyword | Evidence |
|---|---|
| SaaS development / full-stack SaaS | RoleGenius, Taleemiyat, GoStudy.ae, Plickee |
| AI integration / OpenAI API | RoleGenius (OpenAI), Taleemiyat (Groq) |
| Admin dashboard development | Logistics & Parcel Tracking, Taxi Fleet Management (Dubai), Estate Hub |
| REST API development | API Integration case studies, OAuth server, Decision Tree engine |
| OAuth 2.0 / JWT authentication | Standalone OAuth server, Multi-EMR OAuth flows |
| E-commerce development | Threads4u (Laravel + Stripe/PayPal) |
| Multi-vendor marketplace | Event Vendor Marketplace, QR Menu platform |
| Stripe / payment integration | Threads4u, AchieveMSO, RoleGenius |
| Multi-tenant architecture | QR Menu platform, AchieveMSO (MSO model) |
| Fleet management / logistics | Taxi Fleet Management, Logistics & Parcel Tracking |

## Tier 3 — Do not target

Real delivered work, but too thin (small/one-off/reconstructed-from-code, no metrics) to anchor a search-visibility strategy: travel booking, recipe apps, music upload, code editor, coffee shop site.

## Profile Optimization Log

### 2026-08-12 — Title + overview edit
- **Title changed:** `Healthcare SaaS Developer | HL7/FHIR, HIPAA & AI Integration` → `Healthcare SaaS Developer | HL7/FHIR, EHR/EMR, HIPAA & AI Integration`
- **Overview changed:** EMR/EHR bullet expanded from "Epic, Cerner" to name Athena Health, AdvancedMD, Practice Fusion, and SMART on FHIR explicitly (all case-study-backed, previously only implied). Added a new bullet bridging to Tier 2 (admin dashboards, logistics/fleet tracking, e-commerce) without touching the healthcare-first framing.
- **Rationale:** Title and overview text already partially matched Tier 1 keywords; the biggest confirmed gap was skill *tags* (see below), but title/overview reinforcement was the specific ask.

### Still open — skill tags gap
Live skill tags as of 2026-08-12 (20/20 slots used): Health Level 7, HIPAA, Epic Systems Medical Software, ASP.NET Core, Electronic Health Record, AI Implementation, Node.js, NestJS, React, RESTful API, SaaS, Software Architecture, Stripe, Microsoft Azure, PostgreSQL, TypeScript, ChatGPT API Integration, Entity Framework, Docker, Next.js.

**Fixed 2026-08-12.** Dropped `Entity Framework` and `Docker`, added `FHIR` and `Electronic Medical Record`. Current skill tags (20/20): Health Level 7, HIPAA, Epic Systems Medical Software, ASP.NET Core, Electronic Health Record, AI Implementation, Node.js, NestJS, React, RESTful API, SaaS, Software Architecture, Stripe, Microsoft Azure, PostgreSQL, TypeScript, ChatGPT API Integration, Next.js, FHIR, Electronic Medical Record.

### 2026-08-12 — Ranking recheck (~3 min after title/overview edit)
Re-ran the same search. Profile still on **page 1, now #8 of 10** (was #7 pre-edit) — comfortably clears the "must be on page 3" bar the edit was tested against, but the position didn't visibly improve, and the top-of-page ordering among *untouched* profiles also reshuffled between the two searches (Chandan S. and Naeem I. swapped #1/#2; two new profiles — Ayub B., Jonatan G. — entered the top 10 in place of Manjunath A. and Alex O.). That reshuffling among profiles nobody touched indicates Upwork's talent search has meaningful run-to-run noise (rotation/personalization/promoted placement), so a one-rank move either direction over ~3 minutes isn't a reliable signal on its own — a longer observation window (hours/days, multiple checks) would be needed to say the edit definitively helped or hurt.

**Conclusion: title/overview edit alone did not produce a clear, attributable ranking improvement in this short window.** The skill-tags gap (FHIR / Electronic Medical Record missing) remains the highest-confidence unapplied lever — see below.

### 2026-08-12 — Title broadened (correction)
- **Title changed:** `Healthcare SaaS Developer | HL7/FHIR, EHR/EMR, HIPAA & AI Integration` → `Healthcare & SaaS Developer | HL7/FHIR, HIPAA, APIs & AI Integration`
- Dropped `EHR/EMR` (still covered by skill tags and overview) to fit `APIs` in under the 70-char limit while restructuring the lead to "Healthcare & SaaS" instead of "Healthcare SaaS", per the corrected understanding above.

### 2026-12-09 — Repositioning applied (title + overview live)
- **Live title on 2026-12-09:** `Healthcare Engineer | HL7 - FHIR - Mirth Connect - PACS - HIE - CCDA`. The title had been changed again since the 2026-08-12 entry.
- **New title, chosen by Waqas:** `Full-Stack Developer | HL7/FHIR & API Integration | Node.js .NET React` (70/70 chars). **Applied 2026-12-09 and checked in the public view.**
- **Why:**
  - 423 proposals produced about 1 interview.
  - The profile told mixed stories: healthcare title, logistics portfolio, WordPress work history.
  - Live job counts show that "full stack" (3,007) and "API integration" (1,608) are far larger than FHIR (32) or HL7 (25).
  - Healthcare is kept as the differentiator.
- **Overview:** rewritten to 3,955 chars from the 53-profile competitor analysis, and applied the same day. Live text and the old-version backup are in `Upwork/Profile.md`.
- See `Knowledge/12_Research/Notes/upwork-funnel-market-positioning-research-2026-12-09.md` and `upwork-competitor-profile-analysis-2026-12-09.md`.

### 2026-12-09 — Skill tags updated (applied and checked in the public view)
- **Removed:** Software Architecture, AI Implementation, Electronic Medical Record
- **Added:** Full-Stack Development, API Integration, Angular
- **Why:** the new title's main keywords (Full-Stack, API Integration) were missing from the skill tags, and almost all 53 competitors list them first. Electronic Health Record still covers EMR searches. ChatGPT API Integration stays as the AI signal.
- **Current tags (20/20):** Health Level 7, HIPAA, Epic Systems Medical Software, ASP.NET Core, Electronic Health Record, Node.js, NestJS, React, RESTful API, SaaS, Stripe, Microsoft Azure, PostgreSQL, TypeScript, ChatGPT API Integration, Next.js, FHIR, Full-Stack Development, API Integration, Angular.

## Per-Keyword Ranking Audit (2026-08-13)

Checked all 20 Tier 1 + Tier 2 keywords individually as standalone talent-search queries (not the compound phrase), page 1 (top 10) for all, plus pages 2-3 for the three most central terms (HL7 integration, FHIR, HIPAA). Method: `find` tool per page, matched against the exact profile ID `~01a2a1f1fe721b02c1` to rule out name collisions (a different freelancer, "Muhammad Waqas A.", shows up for "Fleet management" — not this profile).

**Result: profile did not appear in search results (pages 1-3, i.e. top 30) for any of the 20 individual keywords, checked standalone.**

| Keyword | Page 1 | Pages 2-3 (where checked) |
|---|---|---|
| HL7 / HL7 integration | Not found | Not found (checked) |
| FHIR | Not found | Not found (checked) |
| SMART on FHIR | Not found | — |
| HIPAA | Not found | Not found (checked) |
| EHR/EMR integration | Not found | — |
| Epic EMR | Not found | — |
| Athena Health | Not found | — |
| Healthcare interoperability | Not found | — |
| OAuth 2.0 (healthcare) | Not found | — |
| Electronic Medical Record | Not found | — |
| SaaS development | Not found | — |
| AI integration | Not found | — |
| Admin dashboard development | Not found | — |
| REST API development | Not found | — |
| JWT authentication | Not found | — |
| E-commerce development | Not found | — |
| Multi-vendor marketplace | Not found | — |
| Stripe integration | Not found | — |
| Multi-tenant architecture | Not found | — |
| Fleet management | Not found | — |

**What this means:** the profile only ranks (page 1, #7-8) for the specific *compound* phrase `HL7/FHIR, HIPAA & AI Integration` — i.e. a query that closely mirrors the exact title string. It does not rank in the top 30 for any single component keyword searched alone (a client searching just "FHIR" or just "HIPAA" or just "SaaS development" would not find this profile in the first 3 pages). This is a materially different picture from "ranks well for its niche" — it ranks well for one specific, near-exact-title-match query, not for the underlying keyword set broadly. Single/short-word queries (FHIR, HIPAA, SaaS development) also pull far larger, more competitive result pools (1,300+ results vs ~1,000 for the compound phrase) with different top competitors each time, which likely also contributes.

**Caveat:** each of these 20 checks was a single point-in-time read, not repeated — given the run-to-run noise already observed (top-of-page reshuffling with no edits made), any individual "not found" result could shift on a re-check. The pattern across all 20 is what's meaningful, not any single one.

## Next Steps
- Re-check ranking over a longer window (hours/days, not minutes) now that title, overview, and skill tags are all aligned to Tier 1 — a single before/after pair a few minutes apart isn't conclusive given observed run-to-run noise in Upwork's talent search.
- Re-check the per-keyword audit periodically — if standalone keyword ranking is a real goal (not just the compound phrase), the skill tags and overview need denser repetition of each individual term, not just the presence of the compound phrase in the title.
- If rank still doesn't climb after a proper observation window, the remaining levers are reputation-based (Job Success volume, total earnings) rather than keyword match — those take real completed jobs, not profile edits, to move.
