# Fiverr New-Gig Research (2026-11-16)

This updates `fiverr-new-gig-opportunity-research-2026-08-10.md`.

**Method:**
- Web research on market shifts.
- Live Fiverr searches from Waqas's logged-in session. Results are personalized and show listing supply, not buyer demand.

## Market shifts (secondary sources; directional only)

- **Fiverr Business Trends Index (June 2026):**
  - Searches for Claude Code rose 938%, n8n AI automation 125%, and vibe coding 61%.
  - In Programming & Tech, AI-related searches rose 94%.
  - These figures measure searches, not orders. Sources: fiverr.com/resources/guides/reports/business-trends-index-june-2026, stocktitan.net (FVRR release).
- **CMS-0057-F:** affected payers must run 4 FHIR APIs by 2027-01-01 (Patient Access, Provider Access, Payer-to-Payer, Prior Authorization; Da Vinci PAS). The buyers are payers and large vendors, not typical Fiverr clients. Sources: cms.gov fact sheet, health-samurai.io, insurancebusinessmag.com.
- **MCP in healthcare:**
  - EHR vendors (Epic, athenahealth, Medplum, Healthie) have MCP or agent stories.
  - Most of what has shipped needs an engineer to wire up.
  - Anthropic launched Claude for Healthcare in January 2026.
  - Sources: eureka.md/docs/ehr-mcp-servers, capminds.com, fast.io.

## Live Fiverr supply check (2026-11-16)

| Search | Listings | Strongest of top 8–12 | Read |
|---|---|---|---|
| fhir mcp server | **0** | none | No supply. Demand is unproven. |
| mcp server | 957 | 86 reviews; most have 0–6 | Weak incumbents |
| healthcare ai agent | 1,800+ | 13 reviews | Big but shallow; no strong seller |
| hipaa ai chatbot | 500 | 13 reviews; prices $170–$1,500 | High prices; AI voice receptionists for clinics are the emerging pattern |
| mirth connect | 27 | 7 reviews (dev gigs) | Thinnest dev field |
| hl7 to fhir | 164 | 54 reviews | One of Waqas's gigs is at #19 |
| openemr | 33 | 6 reviews | Mostly install/setup gigs, low prices |
| prior authorization api | 35 | none are dev gigs (billing VAs) | Wrong marketplace for payer API work |
| claude code | 3,400+ | one at 532 reviews; most are $15–30 tutors | Commodity |
| fix vibe coded app | 5,200+ | 65 reviews at $5 | Race to the bottom |
| ai medical scribe | 342 | human scribes at $5–10 | Wrong buyer (they want a person) |

## Skill evidence gaps (do NOT advertise until confirmed)

The repo has no evidence of:
- MCP servers
- LLM tool calling
- RAG / vector search
- Voice agents (Twilio / Vapi / Retell)
- Mirth Connect

The confirmed AI evidence is OpenAI API integration (an AI career-platform case study) and the ZBeetech Full Stack AI Engineer title. ZBeetech's AI-specific work hasn't been described yet.
