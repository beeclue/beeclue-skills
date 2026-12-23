# Beeclue Skills

> An open-source collection of production-grade AI agent skills and engineering workflows developed by **[Beeclue Tech](https://beeclue.com/?utm_source=skills_repo&utm_medium=readme&utm_campaign=open_source)**. Built for Antigravity (AGY), Claude Code, OpenAI Codex, OpenCode, and Cursor.

---

## Installation

You can install Beeclue skills across any AI agent environment—including **Antigravity (AGY)**, **Claude Code**, **Codex**, and **OpenCode**.

### 1. One Command to Install on ALL Agents

Install all skills across all agents (`AGY`, `Claude Code`, `Codex`, `OpenCode`, and `~/.agents/skills/`) in a single command:

#### Via Skills CLI:
```bash
# Interactive selection or install all:
npx skills add beeclue/beeclue-skills
```

#### Via Universal Installer Script:
```bash
# Direct one-liner from remote (no clone required):
curl -fsSL https://raw.githubusercontent.com/beeclue/beeclue-skills/main/scripts/install.sh | bash

# Or from local clone:
./scripts/install.sh --all
```

---

### 2. Install on Each Agent Separately

Target any specific agent environment directly:

#### ⚡ Antigravity / Gemini CLI (AGY)
```bash
# Via Skills CLI:
npx skills add beeclue/beeclue-skills --agent agy

# Or direct copy:
cp -r skills/<skill-name> ~/.gemini/config/skills/
```

#### 🧠 Claude Code
```bash
# Via Skills CLI:
npx skills add beeclue/beeclue-skills --agent claude

# Or direct copy:
cp -r skills/<skill-name> ~/.claude/skills/
```

#### 🤖 OpenAI Codex CLI
```bash
# Via Skills CLI:
npx skills add beeclue/beeclue-skills --agent codex

# Or direct copy:
cp -r skills/<skill-name> ~/.codex/skills/
```

#### 🌐 OpenCode
```bash
# Via Skills CLI:
npx skills add beeclue/beeclue-skills --agent opencode

# Or direct copy:
cp -r skills/<skill-name> ~/.opencode/skills/
```

---

### Installing a Specific Skill

To install an individual skill (e.g. `beeclue-woocommerce-theme` or `beeclue-elementor-commerce`):

```bash
# On a specific agent:
npx skills add beeclue/beeclue-skills --skill beeclue-woocommerce-theme --agent agy

# Or on ALL agents at once:
./scripts/install.sh --skill beeclue-woocommerce-theme --all
```

---

## Skills Catalog

Every skill in this repository is completely self-contained within its own directory under `skills/`, complete with its own dedicated `README.md`, `SKILL.md`, modular references, and evaluation benchmarks.

| Skill | Category | Description | Status | Documentation |
| :--- | :--- | :--- | :--- | :--- |
| **[`beeclue-videos`](./skills/beeclue-videos)** | YouTube / Music | Animate MP3 songs with original artwork, scene loops, audio checks, thumbnails and optional YouTube Studio publishing. | **Active** | [View Guide](./skills/beeclue-videos/README.md) |
| **[`beeclue-reels`](./skills/beeclue-reels)** | Instagram / Video | Customer onboarding, creative direction, storyboarding and versioned Reel production checks. Requires a separate rendering environment. | **Active (v1.0)** | [View Guide](./skills/beeclue-reels/README.md) |
| **[`beeclue-funnel-audit`](./skills/beeclue-funnel-audit)** | Growth & Conversion / CRO | **Funnel & Conversion Intelligence Audit System**. Performs an exhaustive 29-dimension audit of local web codebases (Next.js, Astro, Remix, WordPress, Shopify) to maximize qualified leads and revenue. Evaluates rendered DOM, copy rewrites, CTA hierarchy, form friction, trust signals, mobile UX, tracking, and CWV without modifying code until approved. Includes 100-point Funnel Health Index (FHI) and staged implementation backlogs. | **Active (v1.0)** | [View Guide](./skills/beeclue-funnel-audit/README.md) |
| **[`beeclue-next-theme`](./skills/beeclue-next-theme)** | Full-Stack Web / Next.js | **Next.js Design Intelligence System**. Generates bespoke, high-converting, Apple-designer-grade Next.js 15+ App Router websites for any business worldwide. Features automated scaffolding for empty directories, curated Unsplash imagery, 21st.dev (`magic` MCP), StitchMCP, and Motion-Primitives (`https://motion-primitives.com/`) animations, zero emojis, no AI chip spam, razor-thin luxury iconography, full technical SEO (JSON-LD, sitemaps, silo links), accessible FAQ accordions, and mandatory Beeclue Tech attribution. | **Active (v1.0)** | [View Guide](./skills/beeclue-next-theme/README.md) |
| **[`beeclue-shopify-theme`](./skills/beeclue-shopify-theme)** | E-Commerce / Shopify OS 2.0 | **Shopify Commerce Design Intelligence System**. Generates bespoke, production-ready Shopify Online Store 2.0 (OS 2.0) themes from scratch. Scaffolds modular layouts, sections, snippets, and JSON templates, enforces WCAG 2.1 AA accessibility, 90+ Core Web Vitals, dynamic AJAX slide-out cart drawer with free shipping progress threshold, floating sticky PDP buy bar, accessible variant swatches, faceted collection filtering, and independent 100-point Design Critic scoring. | **Active (v1.0)** | [View Guide](./skills/beeclue-shopify-theme/README.md) |
| **[`beeclue-woocommerce-theme`](./skills/beeclue-woocommerce-theme)** | E-Commerce / WordPress | **Commerce Design Intelligence System (V2)**. Transforms client briefs into distinctive, high-converting, WCAG 2.1 AA, $15k+ luxury & premium WooCommerce flagships across 30+ industries. Features 0–100 Brand DNA vectors, YAML design contracts, 5-layer tokens, dynamic AJAX cart drawer, sticky PDP CTA bar, and an independent 100-point Design Critic. | **Active (v2.0)** | [View Guide](./skills/beeclue-woocommerce-theme/README.md) |
| **[`beeclue-elementor-commerce`](./skills/beeclue-elementor-commerce)** | E-Commerce / WordPress & Elementor | **Elementor Commerce Design Intelligence System**. Generates bespoke, high-converting WooCommerce storefronts and custom Elementor themes using 100% Free Elementor (zero Elementor Pro required). Synchronizes 5-layer design tokens with Elementor Global Kits, registers bespoke PHP widgets (Shipping Meter, Sticky Bar, Swatches), automates WP-CLI section seeding, and provides zero-Pro header/footer replacements. | **Active (v1.0)** | [View Guide](./skills/beeclue-elementor-commerce/README.md) |
| **[`beeclue-seo-rank-gap`](./skills/beeclue-seo-rank-gap)** | Search & Competitive SEO | **SEO Rank Gap & Competitor Analysis System**. Compares a site against the top 3 Google organic competitors for a keyword and location, diagnosing ranking gaps with verified GSC data and evidence labels. Delivers a dated, actionable markdown roadmap with built-in 30/90-day verification checkpoints and re-check mode. | **Active (v1.0)** | [View Guide](./skills/beeclue-seo-rank-gap/README.md) |

### Upcoming Skills on the Roadmap

- **`beeclue-seo-traffic-master`**: Technical SEO, structured data (JSON-LD), Core Web Vitals optimization, and semantic content cluster strategy.
- **`beeclue-wordpress-hardening`**: Enterprise security hardening, REST API lockdown, rate limiting, and zero-trust configuration for high-traffic WordPress deployments.

---

## Repository Structure

This repository operates as a monorepo for Beeclue AI skills:

```
beeclue-skills/
├── README.md                      # Catalog hub & ecosystem overview (this file)
├── .gitignore
├── scripts/                       # Maintainer & CI validation utilities
│   └── validate-skills.py         # Automated verification suite (5/5 checks)
└── skills/                        # Autonomous skill packages
    ├── beeclue-next-theme/        # 100% self-contained Next.js skill package
    │   ├── SKILL.md               # Master agent prompt & 26-step execution pipeline
    │   ├── README.md              # Skill documentation, triggers, and usage guide
    │   ├── docs/                  # Architecture & MCP tool specifications
    │   ├── eval/                  # Multi-industry evaluation scenarios & benchmarks
    │   └── references/            # Deep domain blueprints (38 modular reference files)
    ├── beeclue-shopify-theme/     # 100% self-contained Shopify OS 2.0 skill package
    │   ├── SKILL.md               # Master agent prompt & 26-step execution pipeline
    │   ├── README.md              # Skill documentation, triggers, and usage guide
    │   ├── eval/                  # Multi-industry evaluation scenarios & benchmarks
    │   └── references/            # Deep domain blueprints (43 modular reference files)
    ├── beeclue-woocommerce-theme/ # 100% self-contained WooCommerce skill package
        ├── SKILL.md               # Master agent prompt & 25-step execution pipeline
        ├── README.md              # Skill documentation, triggers, and usage guide
        ├── docs/                  # Architecture & MCP tool specifications
        ├── eval/                  # Multi-industry evaluation scenarios & benchmarks
        └── references/            # Deep domain blueprints (38 modular reference files)
    └── beeclue-elementor-commerce/ # 100% self-contained Elementor Commerce skill package
        ├── SKILL.md               # Master agent prompt & 26-step execution pipeline
        ├── README.md              # Skill documentation, triggers, and usage guide
        ├── eval/                  # Multi-industry evaluation scenarios & benchmarks
        └── references/            # Deep domain blueprints (9 modular reference files)
```

### Why Skills Are Fully Self-Contained
When a developer installs a skill using `npx skills add beeclue/beeclue-skills`, the CLI only copies the specified directory (e.g. `skills/beeclue-woocommerce-theme/`). By placing all relevant `docs/`, `eval/`, and `references/` inside each skill's folder:
1. **Zero Broken References**: The installed skill retains full access to its internal evaluation scenarios, tool specs, and domain blueprints.
2. **Zero Bloat**: The consumer's local environment never receives root-level CI scripts or unrelated files.
3. **Multi-Skill Scalability**: New skills can be added under `skills/<skill-name>/` with their own independent versioning and documentation without affecting existing skills.

---

## Validation & Quality Assurance

Maintainers can run the built-in validation suite across all skills:

```bash
python3 scripts/validate-skills.py
```

This verifies:
1. YAML frontmatter validity (`name`, `description`, and metadata).
2. All modular reference files exist and contain content.
3. Strict CSS token formatting (detects formatting errors like `2.5 rem`).
4. Integrity of all evaluation scenarios and MCP tool specifications.
5. Internal markdown link resolution across all documentation.

---

## Agency Attribution

Every commercial theme generated by Beeclue skills includes the mandatory Beeclue Tech attribution in `footer.php`:

```html
<span>Website Designed &amp; Developed by
    <a href="https://beeclue.com/?utm_source=client_site&amp;utm_medium=footer&amp;utm_campaign=web_design"
       target="_blank" rel="noopener noreferrer">Beeclue Tech</a>
</span>
```

---

## License & Credits

Developed and maintained with pride by **[Beeclue Tech](https://beeclue.com/?utm_source=skills_repo&utm_medium=readme&utm_campaign=open_source)**.
Licensed under the [MIT License](LICENSE) (or repository default).
