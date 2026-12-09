# Upwork Project Catalog — live audit (2026-12-09)

All 4 projects were opened on the live site on 2026-12-09, after the profile repositioning (title, overview and skills) went live the same day. Nothing on Upwork was changed during this audit.

**Status: findings only. No catalog changes approved yet.**

## What is live

| # | Title ("You will get…") | Starter | Standard | Advanced | Category | Orders |
|---|---|---|---|---|---|---|
| 1 | REST API Development \| Node.js, Express, NestJS \| MERN Stack & React | $150 / 5d | $450 / 10d | $900 / 18d | Custom Website Programming | 0 |
| 2 | HIPAA SaaS & HL7 FHIR Integration \| ASP.NET Core, Node.js & C# Developer | $200 / 5d | $800 / 18d | $1,500 / 35d | Web Application Programming | 0 |
| 3 | Custom AI Chatbot Integration \| ChatGPT, Node.js & React Developer | $800 / 7d | $1,500 / 14d | $3,000 / 30d | Web Application Programming | 0 |
| 4 | Bug Fixing & Web Development \| MongoDb \| PHP, Laravel, Node.js & React | $50 / 2d | $200 / 7d | $500 / 14d | Web Application Programming | 0 |

- Each project page shows "This project (0)" reviews. The "4.8 (4 reviews)" shown on every page is the profile-wide rating, not catalog sales. **No catalog project has sold yet.** This corrects `12_Research/Notes/platform-listings-gaps.md` (2026-08-09), which read one project as having a review.
- The URL slugs are old names and do not match the titles. For example, the HL7 slug now holds the AI chatbot project, and the .NET slug holds the HIPAA/HL7 project. Upwork search uses the title, so this is cosmetic only.
- Every catalog page shows the profile portfolio, which opens with 3 logistics projects.
- Status showed "Away" or "Offline" at the time of checking.

## Problems found

1. **Healthcare starter tier is not healthcare.** Project 2 is titled "HIPAA SaaS & HL7 FHIR Integration", but its $200 starter is "ASP.NET or Node.js API Setup". A buyer looking for HL7 work sees a generic API job.
2. **Unverified claim, "Epic/Cerner".** Project 2's description lists "Epic/Cerner EHR connections". The repo's documented EHR work is Epic, Athena, AdvancedMD and Practice Fusion. Cerner does not appear in `09_Portfolio` or `01_Profile`. Needs Waqas's confirmation, or it should be removed.
3. **$50 bug-fix project (4)** pulls toward the low-budget PHP/Laravel work the repositioning moves away from. It also lists PHP/Laravel, which are not in the new title, skills or overview.
4. **Overlap.** Projects 1 and 2 both sell "API setup" starters. There is no catalog project for the new core offer, **API integration** (Stripe, OAuth, webhooks, third-party sync), even though "API Integration" is now in the title and skills.
5. **AI chatbot (3)** has the highest price ($800 starter), but the profile has no AI chatbot portfolio piece beyond RoleGenius (OpenAI API). It is fine to keep, but it is the least supported by proof.
6. **Field mismatches.** Project 1's languages are "HTML & CSS, JavaScript, TypeScript", with no Node.js framework field. Projects 2 and 3 list Python. Python is in `01_Profile/technical-skills.md`, so it is allowed, but it is not part of the positioning. "Number of Pages" (3/7/12, 8/20) is a website metric and does not mean much for API work.

## Options (Waqas decides)

- **Project 4 ($50 bug-fix):** (a) delete it; (b) turn it into "API Integration & Bug Fix | Stripe, OAuth, Webhooks | Node.js & .NET" with a starter of about $150; (c) keep it as is.
- **Project 2:** make the starter an actual HL7/FHIR deliverable (for example, "HL7 v2 message parser" or "FHIR R4 read integration with one EHR sandbox"), and fix or confirm the Cerner claim.
- **Project 1:** retitle it toward "Full-Stack SaaS / REST API", and drop "MERN Stack" if the .NET side should show too.
