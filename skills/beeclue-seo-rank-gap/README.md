# Beeclue SEO Rank Gap (`beeclue-seo-rank-gap`)

> An evidence-based SEO competitor analysis, ranking gap diagnosis, and prioritized roadmap system developed by **[Beeclue Tech](https://beeclue.com/?utm_source=skills_repo&utm_medium=readme&utm_campaign=seo_rank_gap)**. Built for Claude Code, Gemini CLI, Cursor, and Antigravity.

---

## Overview

`beeclue-seo-rank-gap` compares a website against the top 3 organic business competitors ranking on Google for a given keyword and location, pinpoints exactly why competitors outrank the user's site, and produces an actionable, prioritized roadmap saved as a dated Markdown plan file.

The skill operates in two distinct modes:
1. **Audit Mode (Default)**: Full competitive analysis against the top 3 ranking business websites, integrating verified Google Search Console (GSC) data, live DOM inspections, technical audits, and producing a baseline plan.
2. **Re-Check Mode**: Triggered when a previous plan file is supplied. It verifies whether planned actions were actually implemented on the live site, re-audits the competitive landscape, pulls fresh GSC delta numbers, and updates the roadmap.

---

## Key Features

- **Evidence-Based Tagging**: Every insight is labeled with `[Observed]` (seen in live DOM/code), `[GSC]` (verified Search Console metrics), `[Estimated]` (inferred from search results), or `[Not measured]` (unobservable variables like private backlinks/traffic).
- **Strict GSC Requirement**: Requires authentic Google Search Console data for the user's site; refuses to fabricate numbers or give speculative generic advice.
- **Fair Comparison Yardstick**: Audits the user's site and all 3 competitors using identical criteria across topical relevance, local signals, schema markup, technical health, and trust proof.
- **Verifiable Action Items**: Every task has an automated or observable verification check (e.g., live `<title>` match, HTTP 200 on new landing page, valid JSON-LD schema).
- **Automated Checkpoints**: Sets realistic 30-day and 90-day review dates for leading indicators and rank shifts.

---

## Trigger Phrases

Activate `beeclue-seo-rank-gap` by asking:
- *"Compare my website against competitors ranking for [keyword] in [location]"*
- *"Why is my site not ranking on page 1 for [keyword]?"*
- *"Run an SEO competitor ranking gap analysis for my site"*
- *"Check my SEO plan"* or *"Re-check my SEO rankings"*
- *"Why do competitors outrank me for [service] in [city]?"*
- *"Create an SEO action plan and roadmap to beat top competitors"*

---

## Directory Structure

```
skills/beeclue-seo-rank-gap/
├── SKILL.md                         # Master skill definition & execution instructions
├── README.md                        # Documentation & quick-start guide
└── references/                      # Detailed methodology & templates
    ├── audit-checklist.md           # 20-factor evaluation matrix and scoring rubric
    ├── plan-template.md             # Markdown plan template with YAML frontmatter
    └── recheck-guide.md             # Re-check protocol and live action verification
```

---

## Installation

### Skills CLI
```bash
npx skills add beeclue/beeclue-skills --skill beeclue-seo-rank-gap
```

### Manual Installation
```bash
# Antigravity / Gemini CLI:
cp -r skills/beeclue-seo-rank-gap ~/.gemini/config/skills/

# Claude Code:
cp -r skills/beeclue-seo-rank-gap ~/.claude/skills/
```
