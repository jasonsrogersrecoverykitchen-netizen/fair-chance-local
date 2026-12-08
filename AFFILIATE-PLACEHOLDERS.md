# Affiliate placeholders

Every placeholder below is an `<a href="#AFFILIATE-...">` in the page, with an HTML comment beside it. The six original placeholder slots are still unfilled (see Status).

## Status (updated December 7, 2026)
- **Filled: Alison** (affiliate id 62081742). New "Free online courses from Alison" section on `guides/resume-ged-and-record.html` with 6 real Alison links (catalog, resume/cover letter, interview skills, customer service, food safety, forklift operator training), all `rel="sponsored noopener"`. Alison had no placeholder slot; it was added as a new section. `guides/warehouse-food-retail-second-chance.html` has one internal link to that section.
- **Pending: slots 5 and 6 (MyPerfectResume, FlexJobs, via Impact).** Impact declined the site; Zety and LiveCareer (via Trace) are also pending. Leave these placeholders as they are.
- **Pending: Resumeble via Awin.** Awin publisher application submitted, awaiting approval. No slot on the site yet.
- **Pending: slots 1-4 (Amazon Associates).** Apply after the custom domain on December 21, 2026.
- **Not affiliate: Jason's own Gumroad products** in the "From Fair Chance Local's creator" block on `index.html` and `guides/resume-ged-and-record.html` (Second-Chance Work, $14.99; The 2027 Fresh Start Planner, $18.99+). Labeled as his own products.

Run `python3 tools/check_site.py` to list any that remain.

| # | Placeholder href | Page | Program | Notes |
|---|------------------|------|---------|-------|
| 1 | `#AFFILIATE-AMAZON-boots` | guides/work-gear-tight-budget.html | Amazon Associates | Work boots row |
| 2 | `#AFFILIATE-AMAZON-gloves` | guides/work-gear-tight-budget.html | Amazon Associates | Work gloves row |
| 3 | `#AFFILIATE-AMAZON-backpack` | guides/work-gear-tight-budget.html | Amazon Associates | Backpack row |
| 4 | `#AFFILIATE-AMAZON-bottle` | guides/work-gear-tight-budget.html | Amazon Associates | Bottle and lunch bag row |
| 5 | `#AFFILIATE-MYPERFECTRESUME-builder` | guides/resume-ged-and-record.html | MyPerfectResume (via Impact) | "Paid resume tools (optional)" section; free help is listed first |
| 6 | `#AFFILIATE-FLEXJOBS-remote` | guides/getting-to-work-fayetteville-farmington-no-car.html | FlexJobs (via Impact) | One light mention at the bottom; marked as a paid service |

## Rules for when real links go in
- Keep the affiliate note at the top of every page that has affiliate links.
- Amazon requires the exact sentence **"As an Amazon Associate I earn from qualifying purchases."** once Associates is approved. It is already on the gear page and on disclosure.html.
- Use `rel="sponsored noopener"` on real affiliate links.
- Amazon links must come from Associates SiteStripe or the Product Advertising tools with Jason's own tag. Do not invent tags.
- Employers listed in the guides are never affiliate links and never paid placements.
- Official program pages we checked: [FlexJobs](https://www.flexjobs.com/affiliate-program) ($12 per subscription, 30-day cookie, via Impact); [MyPerfectResume](https://www.myperfectresume.com/affiliates) ($12 per signup, 30-day cookie, "Direct Deposit via Impact Radius"); [Amazon Associates payments](https://affiliate-program.amazon.com/help/node/topic/GKDG94FQSRXSJCGK) (direct deposit, gift card, or check; US direct deposit minimum $10; check minimum $100 with a $15 fee).
