# Cover Letter — Senior Level Developer/Integration Engineer (Supabase/Vercel/TypeScript), Upwork

**Job:** Senior Level Developer/Integration Engineer - Supabase/Vercel/TypeScript (Turner & Barnett)
**Date:** 2026-08-25
**Rate quoted:** $45/hr
**Connects spent:** 23

---

A "portal that reads from the tools clients keep and replaces the ones they don't" is really an integration-layer problem: each new client tool (MS365/Graph, Xero, HubSpot, job-management platforms) needs its own auth and quirks handled, but the read/write operations underneath usually reduce to the same handful of shapes. That's the part worth building once and reusing rather than rebuilding per client.

I've built exactly that pattern more than once on the healthcare side: three separate EMR integrations (Athena Health, AdvancedMD, Practice Fusion) for a SOAP notes application, each with its own OAuth flow and API quirks, sharing one generic data-access layer underneath — adding a new vendor meant plugging in its auth, not rebuilding data access. Similar shape on a SMART on FHIR provider-launch integration and a standalone Epic EMR API integration. I haven't touched Microsoft Graph, Xero, or HubSpot specifically, but the underlying problem — thin third-party APIs, OAuth per vendor, one reusable toolkit underneath — is the one I keep solving.

Node/TypeScript is my primary stack (Express, NestJS), with solid PostgreSQL experience. I haven't used Supabase or Vercel directly yet, but both sit close to what I already do daily (Postgres, auth, API deployment), so I don't expect either to be a real ramp-up cost. I'm also a daily AI-assisted development user in my own workflow, so working fast with LLM tooling isn't new territory either.

Happy to walk through the EMR integrations above in more detail, and to scope a realistic timeline and rate once I see an example of the kind of client integration you're routing through the portal today. What's the next integration in the queue?

Waqas Ahmad
