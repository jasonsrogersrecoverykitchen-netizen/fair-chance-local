# Affiliate placeholders

No real affiliate IDs exist yet. Every placeholder below is an `<a href="#AFFILIATE-...">` in the page, with an HTML comment beside it.
**Do not publish the site until each one is either replaced with a real approved link or removed.**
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
