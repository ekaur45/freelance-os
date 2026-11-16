# Gig 01 Research Notes: Method, Evidence and Limits

- **Gig:** SMART on FHIR / EHR integration (ID 364283766)
- **Research date:** 2026-11-16
- **Method:** live Fiverr marketplace, read-only, logged in as @waqasahmadengg

## How the research was done

1. **Autocomplete.** I typed each seed keyword into the Fiverr search box and read the suggestion dropdown that appeared. My attempt to query Fiverr's internal autocomplete endpoint in bulk was blocked by an automated permission check, and I didn't try to get around it. The manual method is slower but is exactly what a buyer sees.
2. **Searches.** For each keyword I recorded the result count, the first page of results (up to 48 cards), and where our gigs appeared.
3. **Competitor pages.** I opened 10 competitor gig pages. For each I recorded the title, package names, prices, delivery times, revisions, description approach, FAQs, number of gallery images and the thumbnail.
4. **Truthfulness.** I checked every claim in the proposed copy against the FreelanceOS knowledge base or against capabilities Waqas confirmed on 2026-11-16. He confirmed Cerner, CDS Hooks, Firely SDK, HAPI FHIR, App Orchard, MyChart and Azure Health Data Services: real work done for employers under confidentiality.

## Autocomplete findings

| Seed typed | Suggestions shown |
|---|---|
| fhir | none |
| ehr | none |
| emr | none |
| hipaa | none |
| healthcare | "healthcare resume", "healthcare website" |
| medical | unreliable: the dropdown showed "social media…" suggestions, which look like a matching artifact, so I discarded them |
| wordpress (control) | 8 suggestions (confirms the dropdown works) |

**What this means:** Fiverr's autocomplete has no suggestions for healthcare integration. Buyers in this niche type the full technical phrase themselves ("smart on fhir," "epic integration," "hl7"). So **exact technical phrases in the title and tags matter more here than broad, popular wording**, which Fiverr doesn't suggest for this niche anyway.

**No search volume data was available.** Fiverr's Keyword research tool requires Seller Plus. Nothing in this research claims search volume.

## Search results (2026-11-16)

| Query | Results | Gig 01 position | Gig 02 position | Notes |
|---|---|---|---|---|
| smart on fhir | 33 | 6 | — | Ranks without the exact phrase "apps" |
| epic app orchard | 2 | 2 | — | Only 1 competitor (Naeem Ahmed, 30 reviews, $500) |
| cerner fhir | 27 | 3 | 5 | "cerner" in the title helps |
| epic ehr integration | 123 | 15 | 8 | |
| ehr integration | 121 | not in first 48 | 25 | Top-rated competitor M. Junaid has 463 gig reviews |
| fhir | 190 | not in first 48 | 19 | Broad, more crowded |
| hl7 | 174 | not in first 48 | 21 | Dominated by Mirth/HL7 v2 specialists |
| athenahealth api | 42 | 42 (last) | — | Mostly low-cost CRM/"EHR setup" gigs |

### Personalization caveat

All searches were run logged in as the seller. Fiverr personalizes results using browsing history and account signals, and a seller searching for their own niche may see their own gigs boosted. **Treat these positions as a rough guide for comparing the same searches later, not as real rankings.** To check without personalization, open a private browser window, stay logged out, and search the same terms. I didn't do that here because a fresh, logged-out automated session was likely to trigger Fiverr's bot check.

## Competitor gigs reviewed (10)

Raw data is in `../competitor-analysis/raw/`, and the analysis is in `../competitor-analysis/gig-01-competitors.md`.

## Known gaps

- Search volume: unavailable.
- Order counts per competitor gig: Fiverr doesn't show them. Review counts are a weak substitute.
- Gig-level vs seller-level reviews: a gig page's header rating can be the seller's total (for example, one seller shows "1k+" on the page but no rating on its search card). Where the two differ, the search-card count is used as the gig-level figure.
- Category breadcrumbs for competitor gigs weren't captured, so whether competitors use "API & Integrations" or another service type is unverified.
