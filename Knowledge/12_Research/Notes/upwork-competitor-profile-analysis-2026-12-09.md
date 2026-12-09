# Upwork Competitor Profile Analysis (2026-12-09)

**Method:**
- Ran 5 talent searches from Waqas's logged-in Upwork session:
  - "full stack developer" (pages 1–2)
  - "HL7 FHIR" (page 1 and first 4 of page 2)
  - "API integration developer" (page 1)
  - "full stack developer" with the Rising Talent filter
- Opened **53 profiles** one by one and extracted each one's title, rate, stats, overview metrics, portfolio, catalog, certifications and skills. This was read-only: nothing was clicked, messaged or changed.
- Search results are personalized and reshuffle from run to run (see `upwork-keyword-strategy.md`, 2026-08-12 recheck). Treat rank order as approximate.
- Names are left out on purpose. Profile IDs are kept so profiles can be re-checked later.

**Metric definitions:**
- `ov`: overview length in characters. Upwork's limit is about 5,000.
- `kw`: how many times the first phrase of the title appears in the overview.
- `num`: count of numeric proof points in the overview, such as 500+, 99.9% or $2M.
- `emo`: emoji count.
- `port`: number of portfolio pages.
- `cat`: number of project catalog pages.
- `AG`/`IND`: associated with an agency, or an individual.

---

## Key findings

### Titles
1. **"Full Stack Developer" comes first.** 15 of the 19 full-stack search results start their title with it.
2. **Keyword stacks separated by pipes**, using all or nearly all of the 70-character limit. Example: "Full Stack Developer | React Next.js Node.js | AI SaaS Developer".
3. **Some titles repeat the same keyword**, for example "Full-Stack Developer | Full Stack Developer | SaaS Developer" (rank #2, $4M+ earned).
4. **"Healthcare AI" is the most common healthcare title opener.** 7 of the 18 healthcare profiles start with "Healthcare AI ...".
5. **Waqas's chosen title** (`Full-Stack Developer | HL7/FHIR & API Integration | Node.js .NET React`) fits this pattern. No change needed.

### Overviews: the biggest gap
| Pattern | Top profiles | Waqas's 2026-12-09 draft |
|---|---|---|
| Length | 13 of 19 full-stack results are 4,700–5,000 chars | about 1,700 chars |
| Main keyword repeats | "Full Stack Developer" 7–31 times | 1–2 times |
| Numeric proof points | Top 2 profiles have 11 and 28 | 2–3 |
| Structure | CAPS section headers (WHAT I BUILD / STACK / HOW I WORK) | partial |
| Keyword tail line at the end | 7 profiles (e.g. "Full Stack Developer \| MERN Developer \| SaaS Developer ...") | none |

**Opening styles:**
- **Client problem** (the strongest profiles): "Half the founders who message me have an idea and no code..." (#4) and "Your product runs fine in the demo, then slows down..." (#6).
- **Hard numbers:** "$4M+ earned on Upwork. 27+ years, 600+ projects..." (#2) and "Full stack developer SaaS with 10+ years ... grew from a 20,000+ waitlist to 150,000+ active users" (#5).
- **"Hi, I'm ..."**: mostly lower-earning or Rising Talent profiles. Looks weak.

**Healthcare-specific pattern:** they name EHR vendors (Epic, Cerner/Oracle, Athena, eClinicalWorks, NextGen), HL7 message types (ADT, ORU, ORM, SIU, DFT, MDM, VXU), Mirth Connect / Corepoint, Medplum and HIPAA. The US specialist at $125/hr (#20) has a short 1,092-character overview of dense technical proof and no portfolio. Senior niche specialists rely on credentials, not length.

### Other profile elements
- **Portfolio:** almost everyone has one, often large (38, 98 pages). The only exceptions are senior HL7 specialists.
- **Consultations:** offered by about 28 of 53.
- **Project catalog:** most have 1–5 pages.
- **Agency association:** about 2/3 are associated with an agency.
- **Job Success:** almost everyone is at 100%.
- **Rates:** full-stack ranged from $6 to $70 (median about $25). Healthcare ranged from $10 to $125 (mostly $18–$50).
- **Pakistan-based healthcare competitors on page 1:** #22 (Solution Architect, HL7/FHIR/X12/.NET, $50/hr) and #25 (Healthcare AI & EHR, Top Rated Plus, $40/hr).

### Do NOT copy
- **Keyword-stuffed certification names.** #1 and #14 list Coursera/IBM certificates renamed to "Full Stack Developer | SaaS Developer | Backend Developer" with keywords in the certificate ID. This may break Upwork's rules.
- **Heavy emoji and 𝗯𝗼𝗹𝗱 unicode.** This is common among low-rate and Rising Talent profiles. The top 2 profiles use no emoji.
- **Copied text.** #41's closing paragraph is identical to #13's.

### Caveat
Top ranks are also driven by earnings ($100K–$4M), job count, hours and badges, none of which can be copied. What can be copied is the overview's **structure, length, keyword density and numeric proof**.

### Actions decided / proposed
- Title: keep `Full-Stack Developer | HL7/FHIR & API Integration | Node.js .NET React` (70 chars). Waqas chose it on 2026-12-09.
- Overview: rewrite it to 4,000–4,800 chars with a client-problem hook, CAPS sections, natural repetition of Full-Stack Developer / API Integration / HL7/FHIR (6–10 times), numeric proof from real case studies, EHR vendor names and HL7 message types from real work, and no emoji. A keyword tail line is optional and is Waqas's decision. **Status: proposed, not yet written or applied.**

---

## Raw data (53 profiles)

Format: `# | search | badge | title | rate | JSS | earned | jobs | hours | type | ov | kw | num | emo | port | cat | opening (truncated)`

### Search: "full stack developer" (pages 1–2)
| # | Badge | Title | Rate | JSS | Earned | Jobs | Hours | Type | ov | kw | num | emo | port | cat | Opening | ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TR+ | Full Stack Developer \| AI Developer\|SaaS Developer \|Backend Developer | $70 | 100% | $2M+ | 255 | 27,824 | AG | 4983 | 10 | 28 | 0 | 38 | 5 | "Need a Full Stack Developer and SaaS Developer who can take your product from prototype to something real users trust..." | ~015fd9ebd705732450 |
| 2 | TR+ | Full-Stack Developer \| Full Stack Developer \| SaaS Developer | $35 | 100% | $4M+ | 237 | 5,298 | AG | 4736 | 9 | 11 | 0 | 16 | 2 | "$4M+ earned on Upwork. 27+ years, 600+ projects, and platforms serving 20M+ users..." | ~0155c8146f4b895916 |
| 3 | TR | Full Stack Developer | $20 | 100% | $4K+ | 14 | 94 | IND | 4996 | 30 | 3 | 34 | 7 | 3 | "🚀 Senior Full Stack Developer \| React, Node.js, Next.js ... Hey there! 👋 I'm ..." | ~019944ec3ce6e3e34d |
| 4 | TR+ | Full Stack Developer | $20 | 100% | $100K+ | 43 | 8,592 | AG | 4987 | 10 | 4 | 0 | 8 | 2 | "Half the founders who message me have an idea and no code. The other half have code they have stopped trusting..." | ~011ee82a8b878485e5 |
| 5 | TR+ | Full Stack Developer SaaS \| Full Stack AI SaaS Developer \| Startup MVP | $35 | 100% | $100K+ | 8 | 3,218 | AG | 4810 | 7 | 8 | 6 | 17 | 3 | "Full stack developer SaaS with 10+ years ... grew from a 20,000+ waitlist to 150,000+ active users..." | ~018ff1edb08d127aea |
| 6 | - | Full Stack developer React Developer Front End React AI SaaS Developer | $35 | 100% | - | 69 | 13,327 | IND | 4984 | 0 | 9 | 0 | 26 | 5 | "Your product runs fine in the demo, then slows down the moment real users arrive?..." | ~01c606b7a37e6bfc12 |
| 7 | TR+ | Full Stack Developer AI \| SaaS Developer \| Python Full Stack Developer | $30 | 98% | $40K+ | 5 | 1,323 | AG | 3839 | 6 | 1 | 33 | 2 | 0 | "🚀 Hello, I'm ... a Full Stack Developer AI with 6+ years..." | ~019156e0ee3bf889e7 |
| 8 | TR+ | Full Stack Developer | $34.99 | 100% | $200K+ | 25 | 4,147 | AG | 4998 | 2 | 28 | 19 | 31 | 2 | "AI was supposed to take my job. It keeps sending me work instead..." | ~01a466245a4de512b1 |
| 9 | TR+ | Full Stack Developer \| React Next.js Node.js \| AI SaaS Developer | $25 | 96% | $1M+ | 111 | 31,816 | AG | 4119 | 6 | 9 | 24 | 8 | 2 | "Most of my clients now come to me with ... applications that are already 50–70% built using Claude Code, Replit, Lovable..." | ~016c7d0308319eaf69 |
| 10 | TR | Full Stack Developer | $25 | 100% | $200K+ | 114 | 3,668 | IND | 4977 | 20 | 5 | 13 | 8 | 2 | "Full Stack Developer \| Backend Developer \| Frontend Developer 🏆 11+ years ... 85% Repeat Clients..." | ~0122a868aacd64962b |
| 11 | TR+ | Full Stack Developer | $15 | 100% | $200K+ | 113 | 10,249 | AG | 2447 | 0 | 4 | 0 | 11 | 2 | "Need a reliable developer to build a new SaaS product, turn a Figma design into a working application..." | ~01e0d788b50503ff9a |
| 12 | TR | Full Stack Developer \| Web Developer \| Shopify, WordPress & AI | $10 | 100% | $10K+ | 34 | 538 | AG | 2880 | 4 | 0 | 4 | 5 | 0 | "Full Stack Developer and web developer building websites, online stores, web apps and AI integrations..." | ~0104d1801a8c0c67ae |
| 13 | TR | Full Stack Developer \\ React Developer \\ Full Stack Cursor | $35 | 100% | - | 84 | 12,773 | AG | 4826 | 0 | 16 | 0 | 30 | 5 | "Hi! ... Lithuania-based, with 12 hours of daily dedication, 2 daughters of motivation..." | ~011ea97aeb9206b2a7 |
| 14 | TR+ | Full Stack Developer & AI Developer \| SaaS, API & Automation Expert | $20 | 100% | $900K+ | 60 | 39,545 | IND | 4670 | 0 | 7 | 12 | 10 | 4 | "SENIOR Full Stack Developer Python \| FastAPI \| NEXT.JS ... 50+ products delivered..." (certs keyword-stuffed) | ~014c031eb37664f501 |
| 15 | TR+ | Senior Full-Stack Developer \| SaaS & AI Application Development | $15 | 100% | $100K+ | 38 | 8,655 | AG | 2493 | 0 | 1 | 0 | 7 | 1 | "Most founders come to me with one of two challenges: they have a great product idea but no development team, or..." (unicode bold) | ~01cd6d248c899a6b49 |
| 16 | TR | Expert AI/Full Stack Developer \| MERN \| React \| Next.js \| Web | $10 | 100% | $5K+ | 17 | - | IND | 4752 | 0 | 0 | 10 | 5 | 2 | "🚀 Have an idea for a web or mobile app? ..." (unicode italic) | ~0176bbd1306b8e9765 |
| 17 | TR | Full Stack Developer \| Node \| React \| Laravel \| Vue | $30 | 100% | $300K+ | 61 | 8,179 | AG | 4988 | 9 | 35 | 4 | 98 | 1 | "Full Stack Developer, 19+ years and 150+ products shipped ... medical transport moving 5,000+ patients a year..." | ~01f3788cbeae82564f |
| 18 | TR | Web and Mobile App Development \|\| Full Stack Developer | $6 | 100% | - | 64 | 2,382 | AG | 2789 | 0 | 2 | 14 | 5 | 2 | "🏆 Top Rated Full Stack Developer \| ⭐ 100% Job Success \| ⏱️ 1,500+ Hours..." | ~0191d770c41a0f492d |
| 19 | TR | Full Stack Developer \| Full-Stack Developer \| AI Developer \| SaaS | $25 | 100% | $5K+ | 4 | 88 | AG | 4792 | 8 | 3 | 27 | 12 | 1 | "Need a Full Stack Developer to ship your SaaS or AI web application end to end? ... 4 billion records a day..." | ~01400c72ddcccec74e |

### Search: "HL7 FHIR"
| # | Badge | Title | Rate | JSS | Earned | Jobs | Hours | Location | ov | num | port | cat | Opening | ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | - | Healthcare FHIR HL7 API data engineer and developer | $125 | 100% | $400K+ | 38 | 3,448 | USA | 1092 | 0 | none | 0 | "FHIR certified. Mirth Certified. Corepoint. 20 years building complex HL7, FHIR API ... integrations for Epic, Oracle/Cerner, Athena..." (lists ADT, VXU, ORU, ORM, SIU, DFT, MDM, RDE) | ~01b7d507858284d6df |
| 21 | TR+ | Integration Specialist\|HL7v2&FHIR\|Mirth Connect\|.Net&Java\|HAPI | $50 | 100% | $50K+ | 36 | 1,156 | Portugal | 650 | 0 | none | 1 | "over 13 years of experience in healthcare IT ... HL7 v2, FHIR ... Mirth Connect" | ~01e231d3e3b0975ad7 |
| 22 | - | Solution Architect \| HL7, FHIR, EHR, X12 & .NET | $50 | 100% | - | 27 | 5,860 | Pakistan | 1557 | 1 | none | 0 | "Senior Healthcare Integration Engineer with 9+ years ... NextGen and eClinicalWorks integrations using HL7 ADT..." | billk32 |
| 23 | TR+ | Healthcare AI & Integration Architect \| EMR \| FHIR \| HL7 \| PACS\| HIPAA | $18 | 100% | $400K+ | 37 | 13,369 | India | 3247 | 0 | 2 | 0 | "I help healthcare organizations, startups, providers, and technology companies design, integrate, modernize..." | ~012a94c6f8c5882e32 |
| 24 | TR+ | Healthcare Software Engineer \| FHIR, HL7, EHR \| React \| PQC | $20 | 98% | $200K+ | 38 | 12,794 | India | 4350 | 5 | 4 | 3 | "I build and integrate healthcare software: FHIR and HL7 interfaces, EHR and EMR integrations..." | ~014103c720e821ea8e |
| 25 | TR+ | Healthcare AI & EHR Development \| EHR Integration \| HIPAA \| HL7 \| FHIR | $40 | 100% | $400K+ | 63 | 4,962 | Pakistan | 4419 | 5 | 6 | 4 | "A healthcare data breach averages $7.4M. A failed EHR integration costs the whole product..." (hashtag keyword tail) | muhammada679 |
| 26 | RT | DevOps & Solution Architecture \| Healthcare Interface Software | $45 | - | - | - | - | USA | 3199 | 0 | none | 0 | "DevOps and solution architecture for the healthcare industry ... 12 years..." | ~01e4c9c67b6afa0dcd |
| 27 | TR+ | Healthcare AI & Interoperability Architect \| FHIR, HL7, EHR | $30 | 100% | $400K+ | 90 | 11,499 | India | 2718 | 1 | 3 | 1 | "I help software companies and care organizations build custom healthcare software..." (mentions Medplum) | ~019cf7704e738a3c73 |
| 28 | TR+ | Healthcare AI & EHR Integration Specialist \| FHIR \| HL7 \| Epic \|Python | $25 | 100% | $40K+ | 16 | 883 | India | 3077 | 2 | 2 | 0 | "I build HIPAA-compliant EHR/EMR systems, AI-powered healthcare platforms ... trusted by U.S. hospitals..." | ~01ae0a2d3eec361ce1 |
| 29 | TR+ | Senior .NET/Angular/React Engineer \| EMR, HL7/FHIR \| AI Agents & MCP | $28 | 100% | $200K+ | 24 | 18,070 | India | 1372 | 2 | 3 | 1 | "senior full-stack engineer with 13 years ... C#/ASP.NET Core, Angular, React ... healthcare and EMR platforms" | ~01ca1fadf0331a40bf |
| 50 | TR | Healthcare AI \| JAVA \| HL7 \| FHIR \| EMR \| EHR \| HIPAA \| Epic \| Cerner | $25 | 100% | $100K+ | 8 | 4,218 | ? | 3265 | 1 | 2 | 0 | "Full Stack Java developer with 10+ years ... healthcare interoperability..." | ~01ab8c16f12d4ab34c |
| 51 | TR | Healthcare IT Expert \| HIPAA \| Telehealth/EHR/FHIR \| AI in Healthcare | $30 | 100% | $400K+ | 57 | 14,385 | ? | 1646 | 1 | yes | 0 | "I help healthcare startups, clinics, and SaaS companies build HIPAA-compliant software, AI chat/voice bots..." | ~0118e4a539b58ca63c |
| 52 | TR+ | Full Stack Developer \| Medical Billing \| RCM \| EMR/EHR \| HIPAA | $10 | 100% | $30K+ | 9 | 701 | ? | 2657 | 2 | 3 | 0 | "experienced full-stack developer and Medical Coder with 10+ years..." | ~013b4ef7b6bfecdfed |
| 53 | TR+ | Healthcare Software & AI Developer \| EMR/EHR \| HIPAA Compliant \| HL7 | $25 | 100% | $300K+ | 173 | 13,680 | India | 3606 | 2 | 21 | 0 | "I build HIPAA-compliant EHR/EMR systems, AI-powered healthcare platforms ..." (nearly identical to #28) | ~01634eb4cd708ed001 |

### Search: "API integration developer"
| # | Badge | Title | Rate | JSS | Earned | Jobs | ov | num | port | Opening | ID |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 30 | TR | API Integration \| Integration Architect \| System Integration & PM | $60 | 100% | $400K+ | 58 | 2696 | 3 | 8 | "Experts in API Integration and Integration Architecture for complex business systems..." | ~014a3091f23965fb29 |
| 31 | TR | API Integration WordPress CRM Automation PHP & E-Commerce , Shopify | $15 | 100% | $200K+ | 482 | 4600 | 4 | 16 | "I specialize in connecting complex business systems through API integration..." | ~0194edb9ad4165ea7f |
| 32 | TR+ | API Integration expert (Ranked in the Top 1 percent on UpWork) | $49 | 100% | - | 242 | 2710 | 4 | 7 | "Among top 1 percent API Integration & Automation Expert in the World..." | zafar27 |
| 33 | - | Wordpress \| PHP \| SAGE API \| Linnworks API \| SAP Business Integration | $15 | 98% | - | 178 | 1763 | 0 | 2 | "full stack WordPress, PHP and Linnworks API developer..." (40 emoji) | ~014dcc65b521b9e357 |
| 34 | TR | API Integration \| Zapier \| Airtable,RingCentral,Twilio, Voip,A2P 10DLC | $15.56 | 99% | $50K+ | 29 | 2797 | 1 | 4 | "Looking for a RingCentral, Twilio, or API Integration expert?..." | ~01f3fcc0e9e4a5f3a9 |
| 35 | TR+ | Full-Stack MERN \| AI \| Automation & API \| Google Sheets & Apps Scripts | $36 | 100% | $700K+ | 721 | 2351 | 1 | 36 | "Senior Full-Stack Developer with 30+ years..." | genadiyryabyev |
| 36 | TR+ | Senior Bubble Developer \| Software Engineer \| AI & API Integrations | $20 | 100% | $100K+ | 21 | 2294 | 2 | yes | "6+ years as a Bubble Developer..." | ~0190826b7a9eaf34da |
| 37 | TR+ | API Integration \| Square \| WordPress \| Laravel \| Shopify \| Twilio API | $16.67 | 100% | $200K+ | 298 | 2054 | 3 | yes | "Hey I am ... With 10+ years of experience..." | ~01e786bfe29f87e8d0 |
| 38 | TR | Full-Stack PHP Developer \| WordPress, WooCommerce & Laravel | $21 | 94% | - | 126 | 3769 | 2 | 14 | "Full-Stack PHP Developer \| WordPress, WooCommerce, Laravel & API Integrations Looking for a reliable developer..." | nickwebservices |
| 39 | TR+ | Full-Stack Developer \| Laravel, Node.js, React, API Integration | $45 | 100% | $800K+ | 84 | 2170 | 2 | 16 | "I help B2B companies replace spreadsheets, manual workflows, and disconnected tools..." | ~011c9eab9f765d10ea |

### Search: "full stack developer" + Rising Talent filter
| # | Badge | Title | Rate | Earned | Jobs | ov | kw | emo | port | Opening | ID |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 40 | RT | React Developer Node Developer Full Stack Developer Machine Learning | $40 | $1K+ | 7 | 4306 | 0 | 19 | 30 | "Full stack web developer delivering investor-ready products with 85% test coverage ... raise $141M+..." | ~01bd946c780beff869 |
| 41 | RT | Full Stack Developer \| React, Next.js, Svelte & Vue.js \| SaaS & AI | $8 | $1K+ | 7 | 3754 | 13 | 0 | 7 | "Hi! I'm ..., a Pakistan-based Full Stack Developer..." (closing copied from #13) | ~01e010ac5a8b2ca929 |
| 42 | RT | Full Stack Developer \| Python & JavaScript Expert \| M.Sc. Engineering | $5 | $2K+ | 2 | 771 | 1 | 0 | yes | "I build functional, scalable, and clean web applications..." | ~0120f31a53bbc7ba83 |
| 43 | RT | Full Stack Developer \| Next.js, React, Node.js \| SaaS & AI Developer | $5 | $300 | 1 | 3023 | 1 | 0 | 2 | "Full Stack Developer with 3+ years..." | ~01807e3be4c579e667 |
| 44 | RT | Full Stack Developer React Node \| Java Spring Boot \| Frontend Engineer | $30 | $60K+ | 2 | 4850 | 7 | 18 | 4 | "👋 Hi there, and welcome to my profile!..." | ~0198a09c866b98f805 |
| 45 | RT | AI Developer \| Full Stack Developer \| SaaS Developer \| React \| Node.js | $40 | $8K+ | 2 | 4879 | 4 | 8 | 4 | "Your SaaS or AI product needs more than a working demo..." | ~01f8eccd49e39d8a86 |
| 46 | RT | Full Stack Developer \| MERN \| Next.js \| Nest.js \| AWS \| AI | $15 | $10K+ | 1 | 1809 | 2 | 14 | 3 | "Hi 👋, I'm ... MERN Stack Expert with 4+ years..." | ~01c82bf9bd9a4e4ead |
| 47 | TR+ | Full-Stack Laravel & PHP Developer \| SaaS, Web Apps & WordPress \| SEO | $15 | $9K+ | 15 | 1441 | 3 | 0 | 4 | "Me .... A full-stack web developer..." | ~0102fddaca8c32503d |
| 48 | RT | Full Stack Developer | $15 | $600+ | 4 | 4654 | 31 | 33 | 6 | "🚀 Full Stack Developer \| React, Node.js ... Hey there! 👋 I'm ..." (keyword tail line) | ~0177681c24dfcba6b1 |
| 49 | RT | Fullstack Web Developer \| MERN \| Laravel \| AI Integration \| Shopify | $12 | $2K+ | 2 | 1063 | 0 | 0 | 2 | "I'm a developer experienced in building website apps..." | ~01ebbd6ed13d5c18c0 |

**Data-quality notes:** The video-introduction check could not detect videos, so that field was dropped. Location failed to parse for a few profiles (shown as `?`). Hours are blank where the profile hides them.
