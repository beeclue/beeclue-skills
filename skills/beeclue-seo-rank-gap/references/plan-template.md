# Plan Template

Use this exact structure for the saved plan file. The frontmatter and the Baseline snapshot section are read back in re-check mode, so keep their field names unchanged.

## Contents
- File template
- Timeline estimation guidance
- Writing good actions

## File template

````markdown
---
skill: beeclue-seo-rank-gap
plan_version: 1
site: https://example.com
location: Toronto, ON, Canada
keywords:
  - web design agency toronto
created: YYYY-MM-DD
first_checkpoint: YYYY-MM-DD
main_checkpoint: YYYY-MM-DD
gap_size: small | medium | large
timeline_estimate: "3 to 5 months"
timeline_confidence: low | medium | high
status: active
previous_plan: none
---

# SEO Rank Gap Plan: [site] for "[keyword]" in [location]

Created: [date] | First check-back: [date] | Main check-back: [date]

## 1. Summary
- 2 to 3 sentence headline: who ranks, why, and where the user's site stands.
- **Verdict:** gap size, main blocker, whether the keyword is realistic (and an alternative keyword if not).
- **Timeline:** estimate range, confidence, and what it depends on.

## 2. Who ranks and why
### Competitor 1: [domain] (approx. position N)
- Why it likely ranks: 2 to 4 factors, each with evidence and an evidence label.
### Competitor 2: [domain]
### Competitor 3: [domain]

### SERP landscape
- Directories, aggregators, and other non-competitor results on page one, and what they mean for strategy.

## 3. Why [user's site] is not in the top 3
Ordered by likely impact. Each item: the gap, the evidence, and how competitors differ.

## 4. Comparison matrix
| Factor | Your site | Comp 1 | Comp 2 | Comp 3 |
|---|---|---|---|---|
(Scores 0 to 2 per factor from the audit checklist, with totals. Keep a short evidence note below the table for any surprising score.)

## 5. Action plan
### Phase 1: Days 0 to 30 (quick wins and fixes)
| ID | Action | Gap closed | Effort | Impact | Verification check |
|---|---|---|---|---|---|
| A1 | ... | ... | S | high | ... |

### Phase 2: Days 30 to 90 (content and on-page build-out)
(same table)

### Phase 3: Day 90+ (authority, reviews, compounding work)
(same table)

## 6. Timeline and check-backs
- **First checkpoint ([date]):** leading indicators to expect (for example: changes indexed, impressions up, target page appearing for the keyword at any position).
- **Main checkpoint ([date]):** ranking outcome to expect (for example: target keyword average position in a given range, appearing in top 10 or top 20).
- **Estimate:** range, confidence, assumptions, and what would change it.
- **To re-check:** give this file to the SEO Rank Gap skill on or after the checkpoint date.

## 7. Baseline snapshot (do not edit; used for re-check)
### Own site (GSC, [date range])
| Keyword | Avg position | Impressions | Clicks | CTR | Page shown |
|---|---|---|---|---|---|
### Own site top queries and pages
(Top 10 queries, top 10 pages, with clicks and impressions.)
### Competitors at baseline
| Domain | Approx. SERP position | Audit total | Notable facts |
|---|---|---|---|
### Audit data per site
For each site: the per-factor scores with the one-line evidence and evidence labels.
### Limitations at baseline
Anything marked [Not measured] and why.

## 8. Re-check log
(Empty at creation. Re-check mode adds dated entries here.)
````

## Timeline estimation guidance

Base the estimate on the gap, not on a default number. Always give a range and a confidence level, and state assumptions.

- **Small gap** (the right page exists and is mostly optimized, competitors have only moderately more authority): leading indicators in 2 to 4 weeks, ranking movement in roughly 2 to 3 months.
- **Medium gap** (missing a dedicated keyword page or thin content, authority behind but not drastically): leading indicators in 4 to 6 weeks, meaningful movement in roughly 3 to 6 months.
- **Large gap** (no relevant page, weak or no authority, competitors established for years): leading indicators in 4 to 8 weeks, competitive rankings for the head keyword in 6 to 12 months or more. Recommend winning more specific, lower-competition variations first, and say which ones.

Adjust for:
- A very new site or one with indexing problems: lengthen the range and lower confidence.
- Heavy dependence on earning links or reviews, which the user does not fully control: lower confidence.
- Competitors visibly investing in content or links: lengthen the range.

Always include the caveat that the estimate assumes the Phase 1 and Phase 2 actions are completed and that algorithm updates or competitor changes can shift results. Never frame the estimate as a promise.

Set `first_checkpoint` about 30 days after creation and `main_checkpoint` at the end of the lower half of the estimate range (for example, about 90 days for a 3 to 5 month estimate). Use real calendar dates.

## Writing good actions

An action belongs in the plan only if it is specific, closes a named gap, and can be verified on the live site or in GSC.

Weak: "Improve on-page SEO."
Strong: "A7. Create a dedicated page at /services/web-design-toronto, 800+ words covering process, pricing range, FAQs, and 3 local case studies, with the keyword and city in the title and H1. Add it to the sitemap and link to it from the homepage navigation."
Verification: "Page returns 200, is in the sitemap, title contains the keyword and city, homepage links to it."

Cap Phase 1 at about 5 to 8 actions. Put the highest-impact, lowest-effort fixes first. Fold related small tasks into one action so the plan stays readable. Include actions that depend on the user's own business effort (collecting reviews, creating case studies) and mark who needs to do them, since the skill cannot do those for the user.
