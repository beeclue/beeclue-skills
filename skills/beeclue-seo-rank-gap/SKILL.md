---
name: beeclue-seo-rank-gap
description: >
  Compare the user's website against the top 3 websites ranking organically on Google for a keyword in a specific location,
  explain why those competitors outrank the user's site, and produce a prioritized, evidence-based SEO roadmap saved as a
  versioned markdown file with 30-day and 90-day verification checkpoints. Operates with verified Google Search Console (GSC) data
  and live DOM inspection, tagging every insight with [Observed], [GSC], [Estimated], or [Not measured]. Also executes a Re-Check
  mode when the user provides a previously saved plan, inspecting live sites to verify action completion, auditing SERP churn,
  calculating metric deltas, and updating the roadmap. Trigger on: "SEO competitor analysis", "why is my site not ranking",
  "why competitors rank higher", "local search rankings", "ranking gap", "SEO action plan", "SEO roadmap", "check my SEO plan",
  "re-check my rankings", "compare site to page one", or any local/organic ranking gap inquiry.
---

# Beeclue SEO Rank Gap & Competitive Intelligence System

Find out why the websites ranking at the top of Google outrank the user's site for a given keyword and location, diagnose the structural, topical, and authority gap using verified data, and give the user an actionable, dated, evidence-based roadmap to close the gap. The roadmap is saved as a versioned Markdown plan file so the user can return at future checkpoints, re-run this skill, and get an automated re-check against the baseline.

The value of this skill is honest, evidence-based diagnosis. Generic "improve your content and build backlinks" reports are strictly forbidden. Every single finding must point to verified data observed on a live page or in Search Console, and every action item must feature an objective verification check.

---

## Operating Modes

- **Audit Mode (Default)**: The user provides a website URL, a target keyword/service, and a location. Run the 8-step pipeline below, audit all 4 sites against the standardized 20-factor checklist, and produce a new baseline plan file.
- **Re-Check Mode**: The user provides a previously generated plan file (uploaded, pasted, or referenced by path), or says things like *"re-check my SEO plan"*, *"check how my rankings moved"*, or *"it's been 30 days"*. Jump directly to the **Re-Check Mode Protocol** below.

*Mode Detection Rule*: If a previous plan file is present in the conversation, workspace, or uploads, default to Re-Check Mode.

---

## Core Operational Mandates & Evidence Rules

1. **Mandatory Evidence Tagging**: Every single data point and claim must carry an evidence tag:
   - `[Observed]`: Directly observed in the rendered DOM, HTML headers, sitemap, or robots.txt.
   - `[GSC]`: Directly extracted from verified Google Search Console data for the user's property.
   - `[Estimated]`: Inferred from search snippets, brand query frequency, or indirect public signals.
   - `[Not measured]`: Unmeasurable with available tools (e.g. private backlink counts, private traffic numbers, Core Web Vitals lab data). State clearly that it is not measured and recommend the free authoritative tool (e.g. PageSpeed Insights, Ahrefs Webmaster Tools). Never invent numbers.
2. **Honest Diagnosis & Realistic Verdicts**: Never promise page-one rankings. Clearly evaluate gap magnitude (Small, Medium, Large). If the head keyword is too competitive for the site's authority, explicitly recommend pivoting to a winnable long-tail or sub-niche term first.
3. **Action Verification Checks**: Every proposed action item must contain a concrete verification check that the agent can test on re-check (e.g. HTTP status 200, `<title>` exact match, valid JSON-LD schema in DOM, sitemap entry).

---

## AUDIT MODE: 8-STEP EXECUTION PIPELINE

### Step 0: Check Prerequisites & Tooling

The skill requires access to the user's own Google Search Console (GSC) data for authoritative performance tracking. Competitor data cannot be obtained via GSC, so competitors are analyzed via search results and public page inspection.

1. **Inspect Available Tools**: Search for Google Search Console tools/MCPs (`search console`, `searchconsole`, `gsc`, `webmasters`, `google-search-console`). Check MCP registries if tools allow.
2. **If GSC is Connected & Available**: Verify the property matches the user's site and proceed.
3. **If GSC is Not Available**:
   - Explicitly inform the user: *"This skill requires a Google Search Console connection for your site to analyze real impressions, CTR, average position, and query-to-page mappings without guessing."*
   - Prompt them to connect GSC or specify an existing property.
   - Do **NOT** fabricate numbers or assume fake GSC data.
   - Only if the user explicitly requests to proceed without GSC: switch to **"Public Data Only Mode"**, mark every own-site metric as `[Estimated]` or `[Not measured]`, and note that striking-distance queries cannot be identified.

### Step 1: Gather Inputs & Confirm Scope

Collect and confirm in a single concise message:
- **Own site URL**: (or read from plan in re-check mode).
- **Target keyword(s)**: 1 to 3 primary search queries (e.g., *"emergency plumber Austin"*, *"b2b saas web design agency"*). If the user only names a service and city, construct the query. If none is given and GSC is connected, retrieve the highest-impression query.
- **Location**: City, region, or target country.

State assumptions in one line and proceed immediately without asking unnecessary confirmation.

### Step 2: Identify the Top 3 Competitors & SERP Landscape

Execute web searches for the target keyword + location across 2–3 phrasings (e.g. `[service] [city]`, `best [service] in [city]`, `[service] company near [city]`). Follow `references/audit-checklist.md`:

1. **Top 3 Direct Business Competitors**:
   - Select the **top 3 organic business websites** that directly compete with the user's offering (selling the same service to the same market).
   - If a competitor appears across multiple phrasings, prioritize them as a stronger benchmark.
   - If the user specifies specific competitors, use them (up to 3).
2. **SERP Landscape Classification**:
   - Filter out and record separately: directories (Clutch, Yelp, YellowPages, ThreeBestRated), aggregators, marketplaces, media listicles, and news articles.
   - If directories occupy 4+ positions on page 1, record this strategic reality: directory presence is part of the roadmap.
3. **Local Map Pack & Search Context**:
   - Note whether local map packs or AI overviews displace organic listings. Remind the user once that search tools approximate local SERP positions.

### Step 3: Standardized 4-Site Audit (Identical Yardstick)

Audit the user's site and the 3 competitors using the exact 20-factor criteria in `references/audit-checklist.md`.

**Targeted Fetch Plan (3–5 pages per site)**:
1. Homepage
2. Best-match keyword page (dedicated service page, or note if missing)
3. One supporting proof page (About, Case Studies, or secondary service)
4. `/sitemap.xml` and `/robots.txt` (or fall back to `site:domain` search if rejected)

**Evaluate Across the 4 Core Pillars (Scored 0, 1, 2)**:
- **Pillar 1: Relevance & On-Page** (Title tag, H1 structure, dedicated page existence, content depth/process/pricing, local signals, meta description).
- **Pillar 2: Structure & Technical** (JSON-LD schema, site architecture, sitemap health, crawlability/canonical tags, mobile/speed clues).
- **Pillar 3: Authority & Trust** (Visible reviews, case studies/portfolio proof, brand mention footprint, inbound citations, directory footprint).
- **Pillar 4: Content & Freshness** (Topic cluster/blog freshness, page count breadth, active maintenance signals).
- **Conversion UX (Noted, not scored)**: Above-the-fold CTA, contact forms, phone visibility, friction points.

### Step 4: Extract Verified Search Console Insights (User Site Only)

For the user's site, pull the last 90 days of GSC data (and prior 90 days for trend if available):
- **Target Keyword Metrics**: Average position, impressions, clicks, CTR, and the actual ranking landing page.
- **Striking Distance Queries (Positions 4–20)**: High-intent queries on the cusp of page 1 that represent low-hanging fruit.
- **Query-to-Page Mismatches**: Flag if Google serves the homepage or wrong URL instead of a dedicated service page.
- **Snippet CTR Opportunities**: Pages with high impressions but CTR < 2% (indicating weak title or meta description).
- **Zero Impressions Check**: If target keywords have 0 impressions, classify as a critical indexing or relevance blocker.

### Step 5: Evidence-Based Gap Analysis

Synthesize the data following `references/plan-template.md`:
1. **Why Competitors Win**: For each competitor, state the 2 to 4 decisive factors explaining their rank, backed by evidence tags.
2. **Why User's Site Underperforms**: Detail the exact gaps separating the user's site from the top 3, ordered by impact (quick technical fixes vs. long-term authority).
3. **Honest Verdict**: State gap size (Small, Medium, Large), main blocker, and whether the keyword is realistic or needs an alternative target.

### Step 6: Formulate the Phased Action Plan

Structure actions with unique IDs (A1, A2, ...), Priority (P0, P1, P2), Effort (S/M/L), Impact (High/Med/Low), and a **concrete Verification Check**:
- **Phase 1: Days 0 to 30 (Quick Wins & On-Page Calibration)**: Cap at 5–8 high-impact fixes (titles, meta, schema, query alignment, sitemap).
- **Phase 2: Days 30 to 90 (Content Silos & Topical Build-Out)**: Dedicated keyword landing pages (800+ words), case study modules, internal linking silos.
- **Phase 3: Day 90+ (Compounding Authority & Local Citations)**: Page-1 directory citations, customer review acquisition campaigns, external authority.
- **Timeline & Checkpoints**: Set a **30-Day Checkpoint** for leading indicators (crawl, index, impressions) and a **Main Checkpoint (typically 90 days)** for ranking shifts.

### Step 7: Save the Plan File

Write the complete markdown plan following `references/plan-template.md` (retaining all frontmatter keys and the complete **Section 7: Baseline snapshot**).
- Save to `./seo-plans/` (or `/mnt/user-data/outputs/seo-plans/`) as:
  `<site-domain>_<keyword-slug>_<YYYY-MM-DD>.md`

### Step 8: Brief User Presentation

Keep the chat reply concise and structured:
1. **The Headline**: The 2–3 primary reasons competitors rank higher.
2. **The Verdict**: Honest assessment of gap size and keyword feasibility.
3. **This Week's Top 3 Actions**: Exact immediate tasks to start with.
4. **Checkpoint Date & Handoff**: *"Re-run this skill with this plan file on [First Checkpoint Date] for your 30-day re-check."*

---

## RE-CHECK MODE PROTOCOL

Consult `references/recheck-guide.md` for full instructions.

1. **Parse Previous Plan**: Read frontmatter (`plan_version`, `site`, `keywords`, `checkpoints`) and the Baseline Snapshot.
2. **Timing Assessment**: Check if the user is early, on schedule, or overdue. Early checks are evaluated strictly on leading indicators.
3. **Verify Every Planned Action**: Inspect the live site DOM and GSC data. Assign: `Done`, `Partial`, `Not done`, or `Cannot verify`. Never accept claims without verification.
4. **Re-Run SERP & Competitor Audit**: Search the same keywords, check for SERP churn, re-score original competitors, and audit any new top-3 entrants.
5. **Calculate GSC Delta**: Compare baseline impressions, clicks, average position, and striking distance queries against current data.
6. **Classify Progress**: `On track or ahead`, `Progressing, slower than estimated`, `Stalled`, or `Regressed` with evidence-based reasoning.
7. **Write Updated Versioned Plan File**: Increment `plan_version`, link `previous_plan`, append entry in **Section 8: Re-check log**, update action statuses, adjust timeline if needed, and save with the current date: `<site-domain>_<keyword-slug>_<YYYY-MM-DD>.md`.
