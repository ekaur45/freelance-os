# Cover Letter — Healthcare Data Analyst (NPI Matching & HCP Data Validation), Upwork

**Job:** Healthcare Data Analyst Needed for NPI Matching & HCP Data Validation
**Job URL:** https://www.upwork.com/jobs/Healthcare-Data-Analyst-Needed-for-NPI-Matching-HCP-Data-Validation_~022092267911894549881/
**Date:** 2026-08-25
**Rate quoted:** $30/hr
**Connects spent:** 10

---

Matching 80,000 HCP records against NPPES reliably comes down to two things: handling records that don't have a clean NPI on file (matching by name + specialty + location instead), and documenting the methodology clearly enough that it holds up in an RFP review — not just a match/no-match number.

On AchieveMSO, a HIPAA-compliant medical records platform I built end-to-end, I used the NPPES registry to verify provider NPI numbers during onboarding — so I'm familiar with the registry's data structure (taxonomy/specialty codes, individual vs. organization NPI types, address formats) and the validation logic providers actually need. That was real-time, per-record lookups rather than a bulk 80K-record match, so I want to be upfront: this project is a different scale, and I'd approach it differently — pulling NPPES's bulk/weekly file rather than hitting the API 80,000 times, matching by NPI where one's already present, then falling back to name + specialty + state/zip matching with a confidence tier for anything short of an exact hit.

Deliverable: matched/unmatched counts, match rate broken out by specialty and audience segment, and a short methodology write-up you can drop straight into the RFP.

Timeline: for a clean → match → report cycle at this volume, I'd estimate 7–10 business days once I've seen a sample of the data (field names, how much NPI data you already have, formats used) — happy to look at a small sample first to firm that up.

Rate: $30/hr. Given the scope described, I'd expect this to land in the 40–60 hour range, but I'll give a firmer number after reviewing a sample.

Could you share a sample of the HCP dataset (100–200 rows) so I can confirm field quality and lock in a precise estimate?

Waqas Ahmad
