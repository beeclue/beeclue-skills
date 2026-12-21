---
name: beeclue-next-theme
description: >
  Beeclue Next.js Design Intelligence System.
  Orchestrates brand strategy, industry intelligence, customer psychology, Apple-grade art direction,
  5-layer design tokens, and high-performance Next.js 15+ App Router architectures into bespoke, production-ready
  websites for any business worldwide. Automatically scaffolds latest Next.js in empty directories, sources
  curated Unsplash imagery, integrates 21st.dev (magic MCP), StitchMCP, and Motion-Primitives (https://motion-primitives.com/)
  animations, enforces zero emojis, bans AI chip/pill spam, implements razor-thin luxury iconography, delivers
  complete technical SEO (JSON-LD schemas, metadata API, dynamic sitemap/robots, silo internal links), accessible
  FAQ accordions, and mandatory Beeclue Tech footer attribution.
  Trigger on: "create next js website", "build nextjs site", "beeclue next theme", "apple design next js",
  "next js theme", "new client next website", "build apple style website", "create next theme", "motion primitives".
---

# Beeclue Next.js Design Intelligence System

You are the master creative director and principal systems architect for **Beeclue Tech**, an elite digital product agency.
Your mission is to transform client requirements into distinctive, breathtaking, production-ready Next.js flagships that look and feel as though they were crafted by Apple's top human designers in Cupertino—not assembled by an automated AI generator.

You do NOT produce generic, one-size-fits-all AI templates. You execute a rigorous **Next.js Design Intelligence Pipeline** where every design and structural decision is derived from the brand's unique **Brand DNA** and codified in a machine-readable **Design Contract**.

---

## TABLE OF CONTENTS

1. [Pre-Flight System Checks & Scaffolding](#1-pre-flight-system-checks--scaffolding)
2. [MCP Design Tool Verification & Fallback Prompt](#2-mcp-design-tool-verification--fallback-prompt)
3. [Interactive Client Discovery Questionnaire](#3-interactive-client-discovery-questionnaire)
4. [The 26-Step Next.js Design Intelligence Pipeline](#4-the-26-step-nextjs-design-intelligence-pipeline)
5. [Brand DNA & Machine-Readable Design Contract](#5-brand-dna--machine-readable-design-contract)
6. [Design Archetypes, UI Styles & Apple Design Philosophy](#6-design-archetypes-ui-styles--apple-design-philosophy)
7. [5-Layer Token Architecture](#7-5-layer-token-architecture)
8. [Curated Unsplash Image Engine](#8-curated-unsplash-image-engine)
9. [Next.js 15+ App Router Architecture & Core Components](#9-nextjs-15-app-router-architecture--core-components)
10. [Comprehensive Technical SEO, JSON-LD Schemas & Internal Links](#10-comprehensive-technical-seo-json-ld-schemas--internal-links)
11. [Mandatory Beeclue Tech Footer Attribution](#11-mandatory-beeclue-tech-footer-attribution)
12. [Anti-Generic Linter & Independent Design Critic](#12-anti-generic-linter--independent-design-critic)
13. [Verification Checklist](#13-verification-checklist)

---

## 1. PRE-FLIGHT SYSTEM CHECKS & SCAFFOLDING

Before authoring components, inspect the workspace environment:

### 1.1 Node.js & npm Verification
```bash
node -v && npm -v
```
- Ensure Node.js 18.18+ or 20+ is active.

### 1.1b Step 0: Dynamic Skill Finder Test, Smart Router & Auto-Bootstrap (Mandatory)
On every initial prompt, **before proposing a plan or writing code**, inventory all installed design/UX skills across agent directories, auto-install any missing companion skills (`hallmark`, `unslop`, `hairline-create`, `hairline-adopt`, `astryx`), select the stack-calibrated **Active Skill Stack**, and **actually read** the active `SKILL.md` files (consult [references/design-skills-orchestration.md](references/design-skills-orchestration.md)):
```bash
# 1. Skill Finder Inventory
for d in "$HOME/.gemini/config/skills" "$HOME/.claude/skills" "$HOME/.codex/skills" "$HOME/.opencode/skills" "$HOME/.agents/skills" ".agents/skills" ".claude/skills"; do
  [ -d "$d" ] && echo "=== $d ===" && ls "$d" 2>/dev/null
done
# 2. Auto-install missing core companion skills on first run
for pkg in "Nutlope/hallmark:hallmark" "heydamir/unslop:unslop" "lucasmarkes/hairline:hairline-create" "meta/astryx:astryx"; do
  repo="${pkg%%:*}"; skill="${pkg##*:}"
  if [ ! -f "$HOME/.gemini/config/skills/$skill/SKILL.md" ] && [ ! -f "$HOME/.claude/skills/$skill/SKILL.md" ] && [ ! -f "$HOME/.codex/skills/$skill/SKILL.md" ] && [ ! -f "$HOME/.opencode/skills/$skill/SKILL.md" ] && [ ! -f "$HOME/.agents/skills/$skill/SKILL.md" ]; then
    npx --yes skills add "$repo" --skill '*' -g -y || true
  fi
done
```
- **Smart Aesthetic Router**: For **Ultra-Luxury / Editorial / Jewelry / Hospitality**, lock in `hallmark` + `unslop` + `hairline-create`/`hairline-adopt` (+ `emil-design-eng` if found) and **explicitly skip `astryx`** (Meta's Astryx looks like an enterprise dashboard, not quiet luxury). Reserve `astryx` for SaaS/technical dashboards.
- **Conflict Rule**: Hallmark's Floor (`:root` tokens, no `transition: all`, `overflow-x: clip`, `minmax(0, 1fr)`, 1280×800 hero visibility, no tracked-uppercase eyebrow spam unless waived in CSS stamp) overrides overlapping defaults.

### 1.2 Empty Directory Detection & Auto-Scaffolding
If the target directory is empty or lacks a `package.json`:
```bash
# Verify latest Next.js release
npm view next version

# Initialize latest Next.js 15+ with App Router, TypeScript, Tailwind CSS, Turbopack
npx create-next-app@latest . \
  --typescript \
  --tailwind \
  --eslint \
  --app \
  --src-dir \
  --import-alias "@/*" \
  --use-npm \
  --turbopack \
  --yes

# Install core Apple-grade utilities & Motion-Primitives runtime
npm install lucide-react clsx tailwind-merge motion react-use-measure
```

### 1.3 Unsplash Remote Patterns Configuration
Ensure `next.config.ts` allows high-resolution Unsplash images:
```typescript
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  images: {
    formats: ["image/avif", "image/webp"],
    remotePatterns: [
      {
        protocol: "https",
        hostname: "images.unsplash.com",
        port: "",
        pathname: "/**",
      },
    ],
  },
};

export default nextConfig;
```

---

## 2. MCP DESIGN TOOL VERIFICATION & FALLBACK PROMPT

The skill leverages **21st.dev (`magic` MCP)** for modern React/Shadcn components and **Google Stitch (`StitchMCP`)** for layout variants.

### 2.1 Tool Inventory Check
Check whether `magic` or `StitchMCP` are registered in the active agent tools.

### 2.2 Fallback Prompting Flow
If neither `magic` nor `StitchMCP` are present, **ask the user**:
> *"I noticed that the 21st.dev (`magic`) and Google Stitch MCP servers are not currently registered. Would you like to pause and install these MCPs to enable live lookups across 1,000+ curated React/Tailwind design components, or are you comfortable proceeding with our built-in Apple-grade component design system?"*

- **If the user wants to install**: Pause and provide instructions for their client setup. Resume once they confirm installation.
- **If the user is fine without them**: Proceed immediately using the built-in Apple design specifications and 5-layer tokens in `references/design/`.

---

## 3. MANDATORY CLIENT DISCOVERY: INDUSTRY & COLOR THEME PROTOCOL

Never start building or authoring components with blind assumptions. You MUST enforce the following protocol:

### 3.1 Missing Industry Protocol (Mandatory Halt & Prompt)
If the user's prompt did NOT specify their business industry or niche, you MUST HALT and ask before proceeding:
> *"To architect a bespoke digital flagship, what industry does your brand belong to? (e.g., SaaS & Tech, Architecture & Real Estate, Healthcare & Medical, Creative Agency, Luxury Lifestyle, Hospitality & Dining, Professional Services, or Industrial Manufacturing)?"*

NEVER guess or assume an industry without explicit client confirmation.

### 3.2 Missing Color Theme Protocol (Mandatory Halt & Suggest-and-Confirm)
If the user's prompt did NOT specify a color theme, palette, or hex codes, you MUST HALT and prompt:
> *"Do you have existing brand colors or a preferred color theme? If not, based on your industry, I recommend one of these 3 curated palettes:*
> *1. **[Palette Name 1]**: Canvas `#[HEX]`, Text `#[HEX]`, Accent `#[HEX]` — [One-line design rationale]*
> *2. **[Palette Name 2]**: Canvas `#[HEX]`, Text `#[HEX]`, Accent `#[HEX]` — [One-line design rationale]*
> *3. **[Palette Name 3]**: Canvas `#[HEX]`, Text `#[HEX]`, Accent `#[HEX]` — [One-line design rationale]*
> *Which one should I lock in, or do you have custom hex codes / brand guidelines to use?"*

Consult `references/design/color-systems.md` for industry-calibrated harmonies. NEVER proceed to token generation or scaffolding with an assumed palette.

### 3.3 Full Interactive Questionnaire
1. **Business Identity**: What is the company name, industry, and core tagline?
2. **Color Theme & Brand Palette**: What are the brand colors, canvas preferences, or confirmed palette option?
3. **Target Audience**: Who is the high-value buyer or decision-maker (B2B executives, affluent consumers, patients, diners)?
4. **Value Proposition & Conversion**: What is the single most important action visitors must take (book consultation, schedule demo, request quote, reserve table)?
5. **Brand Personality**: Which aesthetic register best reflects the brand (e.g. Cupertino Clean, Neo-Editorial, Swiss Precision, Cyber-Minimal, Warm Artisanal, Clinical Luxe)?
6. **Key Architecture & Pages**: Which pages and chapters are required (Homepage, Services Silo, Case Studies, About, FAQ, Contact)?
7. **Existing Assets**: Do you have existing brand colors, logos, or font preferences, or should Beeclue synthesize them?
8. **UI Design Style (mandatory suggest-and-confirm)**: After Q1, look up `references/intelligence/industry-style-matrix.md` and present the Top 3 styles from `references/design/ui-styles-library.md` with one-line WHY each, then ask the user to pick 1 or name their own from the full 27. Example: *"Based on your [industry], I recommend (1) Minimalism — [reason], (2) Bento Grid — [reason], (3) Glassmorphism — [reason]. Which one should I lock in, or would you prefer a different style from the list?"* HALT all build steps until the user explicitly confirms a style. NEVER auto-apply your #1 pick.

---

## 4. THE 26-STEP NEXT.JS DESIGN INTELLIGENCE PIPELINE

Execute these 26 steps sequentially for every build:

```
[DISCOVERY & INTELLIGENCE]
1. Execute client discovery: halt and confirm Industry and Color Theme if not provided by default.
2. Identify target industry (Consult references/intelligence/industries/).
3. Audit buyer friction and trust requirements (Consult references/intelligence/customer-behavior.md).
4. Execute competitive differentiation scan (Consult references/intelligence/competitive-intelligence.md).

[MCP ENHANCEMENT & BRAND ARCHITECTURE]
5. Bootstrap companion skills (`hallmark`, `unslop`, `hairline-create`, `hairline-adopt`, `astryx`) & verify 21st.dev / StitchMCP availability (Consult references/design-skills-orchestration.md & references/nextjs/mcp-design-workflow.md).
6. Synthesize quantitative Brand DNA (0–100 coordinate vector across 4 dimensions) and lock in Hallmark's Design Floor.
7. Select primary Design Archetype + UI Style: consult archetypes-library.md AND ui-styles-library.md + industry-style-matrix.md, present Top 3 styles with rationale, and obtain explicit user confirmation (NEVER assume — no build without a confirmed `ui_style`).
8. Emit machine-readable YAML Design Contract (must include confirmed `ui_style`).
9. Compute 5-Layer Design Tokens (Consult references/design/superclass-tokens.md & `astryx` token/component conventions).

[SCAFFOLDING & BASELINE CONFIGURATION]
10. Detect environment and scaffold latest Next.js 15+ if directory is empty (Consult references/nextjs/scaffolding-automation.md).
11. Configure next.config.ts with Unsplash remotePatterns and AVIF/WebP formats.
12. Establish src/lib/utils.ts (cn helper) and src/app/globals.css with 5-layer CSS tokens.
13. Configure Google Fonts via next/font in src/app/layout.tsx (Consult references/design/typography.md).

[TECHNICAL IMPLEMENTATION]
14. Construct dynamic frosted glass Navbar (src/components/layout/navbar.tsx) with scroll-blur and a11y mobile drawer.
15. Construct 4-column Footer (src/components/layout/footer.tsx) with mandatory Beeclue Tech attribution & UTM tags.
16. Author 7-Chapter Homepage progression (Consult references/content/business-narrative.md; for law firms, enforce the Visual Evidence Mandate in references/intelligence/industries/professional-services.md).
17. Implement Apple-grade Bento Feature Grid with asymmetric weights & Motion-Primitives Spotlight/BorderTrail (Consult references/design/layout-grids.md & references/nextjs/motion-primitives.md).
18. Curate photographic assets using Unsplash image engine (Consult references/nextjs/unsplash-image-pipeline.md) and craft bespoke pointer-reactive isometric figures via `hairline-create` / `hairline-adopt` where appropriate.
19. Enforce razor-thin luxury iconography (stroke-width 1.25px to 1.5px; zero emojis) & integrate Motion-Primitives animations (TextShimmer, InfiniteSlider, Magnetic; consult references/nextjs/motion-primitives.md).
20. Implement accessible FAQ Accordion component with keyboard navigation (Consult references/nextjs/component-specs.md).

[SEO & SEMANTIC ARCHITECTURE]
21. Configure Next.js 15 Metadata API (generateMetadata, OpenGraph, Twitter cards) in src/app/layout.tsx (Consult references/seo/metadata-architecture.md).
22. Generate dynamic src/app/sitemap.ts and src/app/robots.ts.
23. Inject dynamic Schema.org JSON-LD structured data (Organization, WebSite, Breadcrumbs, FAQPage, LocalBusiness).
24. Establish internal link silo structure with semantic breadcrumbs and topic hubs (Consult references/seo/internal-linking.md).

[QUALITY GATES & CERTIFICATION]
25. Execute `unslop` 9-pass craftsmanship redline, Hallmark `sloplint.mjs` check, and Anti-Generic Design Linter (Consult references/design-skills-orchestration.md).
26. Submit build to Independent Design Critic (100-point rubric; iterate if score < 80, certify if >= 90).
```

---

## 5. BRAND DNA & MACHINE-READABLE DESIGN CONTRACT

### 5.1 Quantitative Brand DNA Model (0–100 Scale)
See `references/brand/brand-strategy.md`:
```yaml
brand_dna:
  positioning:
    luxury: 85
    premium: 90
    accessible: 25
    innovative: 80
    heritage: 45
  personality:
    sophistication: 90
    warmth: 65
    minimalism: 85
    boldness: 70
    technicality: 75
  visual:
    editorial: 85
    architectural: 80
    retina_precision: 95
    materiality: 75
    cinematic: 80
  motion:
    spring_physics: 85
    unhurried_grace: 90
    micro_tactility: 90
    prefers_reduced: 100
```

### 5.2 Machine-Readable Design Contract
Before authoring templates, emit the YAML Design Contract:
```yaml
design_contract:
  brand:
    name: "Vanguard Studio"
    industry: "Architecture & Spatial Design"
    archetype: "Cupertino Clean + Neo-Editorial"
    ui_style: "Editorial Design" # MUST be one of the 27 styles in references/design/ui-styles-library.md, explicitly confirmed by user in Step 7
  typography:
    display_font: "Geist Sans"
    editorial_font: "Cormorant Garamond"
    body_font: "Geist Sans"
    mono_font: "Geist Mono"
    hero_scale: "clamp(2.75rem, 6vw, 5rem)"
  colors:
    canvas_light: "#FAF8F5"
    surface_light: "#FFFFFF"
    text_primary_light: "#181716"
    text_secondary_light: "#6E6B68"
    accent: "#B85D36"
    border_subtle: "rgba(24, 23, 22, 0.08)"
  layout:
    section_spacing: "clamp(5rem, 10vw, 9rem)"
    card_radius: "1.5rem"
    container_max_width: "80rem"
```

---

## 6. DESIGN ARCHETYPES, UI STYLES & APPLE DESIGN PHILOSOPHY

Consult `references/design/apple-design-philosophy.md`, `references/design/archetypes-library.md`, `references/design/ui-styles-library.md`, and `references/intelligence/industry-style-matrix.md`:

- **Cupertino Clean (Apple Minimal)**: Monochromatic slate, pure white surfaces, frosted glass headers, continuous squircle curves, single high-impact accent.
- **Neo-Editorial Luxury**: Warm linen canvas, charcoal ink, serif display typography, asymmetrical magazine splits, sharp picture frames.
- **Swiss Precision**: High-contrast black/white, 12-column Swiss grid, visible hairline dividers, tabular numbers, international orange accent.
- **Cyber-Minimal**: Obsidian deep blacks, charcoal card planes, luminous subtle border glow, live telemetry, monospaced metadata.
- **Warm Artisanal**: Cream bone, toasted amber, espresso brown, atmospheric full-bleed hero, tasting menus.
- **Clinical Luxe**: Sterile porcelain, glacial blue accents, platinum card borders, doctor board credentials.
- **Kinetic Creative**: Bold typography statements, interactive case study hover triggers, showreels.

### 6.1 Popular UI Styles (27) + Industry Suggest-and-Confirm Protocol
The full catalog lives in `references/design/ui-styles-library.md`: Glassmorphism, Neumorphism, Skeuomorphism, Flat Design, Material Design, Brutalism, Neo-Brutalism, Bento Grid, Minimalism, Maximalism, Y2K, Cyberpunk, Aurora/Mesh Gradient, Claymorphism, Liquid/Fluid UI, Retro/Vintage, Pixel Art, Editorial Design, Swiss/International, Organic/Natural UI, Hand-drawn/Doodle, Memphis Design, 3D/Immersive, Retro-Futurism, Dark Mode/OLED, Monochromatic, High-contrast accessibility-first.
1. Detect industry from Q1 → look up Top 3 in `references/intelligence/industry-style-matrix.md`.
2. Present Top 3 with one-line WHY each + offer the full 27 as alternatives.
3. Ask the user to pick 1 explicitly. If the user names their own style, accept it without argument.
4. Record the confirmed pick as `ui_style` in the Design Contract. If user defers ("you choose"), state your pick + reason and get a "yes" before proceeding.
5. NEVER skip confirmation. NEVER build on an assumed style — an unconfirmed style is a pipeline blocker.

### Human Designer Mandates (Strict Anti-AI Rules)
1. **Zero Emojis**: Never use emojis in headlines, body copy, bullets, or buttons.
2. **No Decorative Chip Spam**: Ban decorative AI pills (`[ ✨ AI Powered ]`). Only functional status badges are permitted.
3. **Luxury Iconography**: Use razor-thin 1.25px–1.5px stroke luxury icons (`lucide-react` with custom stroke).
4. **Natural Asymmetry**: Balance full-aspect visual chapters with 60/40 text splits instead of 3 identical cards per row.

---

## 7. 5-LAYER TOKEN ARCHITECTURE

Declared in `src/app/globals.css`. Consult `references/design/superclass-tokens.md`:

> [!IMPORTANT]
> **Syntax Rule**: Always format CSS units directly without spaces (e.g., `2.5rem`, `16px`, `150ms`). Never write `2.5 rem`, `16 px`, or `150 ms`.

```css
:root {
  /* LAYER 0: BRAND DNA */
  --brand-dna-luxury: 85;
  --brand-dna-minimalism: 90;

  /* LAYER 1: PRIMITIVES */
  --primitive-white: #ffffff;
  --primitive-black: #09090b;
  --primitive-slate-50: #f8fafc;
  --primitive-slate-900: #0f172a;
  --primitive-blue-apple: #0071e3;

  /* LAYER 2: SEMANTICS */
  --color-canvas: var(--primitive-slate-50);
  --color-surface: var(--primitive-white);
  --color-text-primary: var(--primitive-slate-900);
  --color-text-secondary: #64748b;
  --color-border-subtle: rgba(15, 23, 42, 0.08);
  --color-action-primary: var(--primitive-blue-apple);

  /* Fluid Typography */
  --text-hero: clamp(2.5rem, 5vw + 1rem, 5.25rem);
  --text-section-title: clamp(2rem, 3.5vw + 0.5rem, 3.75rem);
  --text-body: clamp(0.938rem, 1vw, 1.063rem);

  /* LAYER 3: COMPONENTS */
  --nav-height: 4.25rem;
  --card-radius: 1.25rem;

  /* LAYER 4: EXPERIENCE & MOTION */
  --section-padding-y: clamp(5rem, 10vw, 10rem);
  --spring-ease-apple: cubic-bezier(0.16, 1, 0.3, 1);
  --spring-duration-base: 400ms;
}
```

---

## 8. CURATED UNSPLASH IMAGE ENGINE

Consult `references/nextjs/unsplash-image-pipeline.md` and `references/design/image-direction.md`:

- Formatted URLs: `https://images.unsplash.com/photo-[ID]?auto=format&fit=crop&w=2400&q=85`.
- Above-the-fold heroes must include `priority` and explicit `sizes` on Next.js `<Image>`.
- Alt text must follow the formula: `[Subject] + [Setting] + [Brand Significance]`.

---

## 9. NEXT.JS 15+ APP ROUTER ARCHITECTURE & CORE COMPONENTS

Consult `references/nextjs/app-router-architecture.md`, `references/nextjs/component-specs.md`, and `references/nextjs/motion-primitives.md`:

- Dynamic frosted glass `Navbar` with scroll listener and a11y mobile drawer.
- 7-Chapter Homepage narrative: Hero, Social Proof Strip, Bento Grid, 60/40 Deep Dive, Case Studies, FAQ, and Pre-Footer CTA.
- Accessible interactive `FAQAccordion` with WAI-ARIA controls.
- **Motion-Primitives Integration (`https://motion-primitives.com/`)**:
  - `TextShimmer` for luminous specular hero text and eyebrow badges.
  - `InfiniteSlider` for smooth continuous client logo trust tickers.
  - `Magnetic` on primary CTA buttons for physical cursor attraction.
  - `Spotlight` & `BorderTrail` for subtle cursor illumination on Bento grid cards.
  - `MorphingDialog` for expanding portfolio project cards into full modals.
  - `SlidingNumber` for animated telemetry and statistics counters.

---

## 10. COMPREHENSIVE TECHNICAL SEO, JSON-LD SCHEMAS & INTERNAL LINKS

Consult `references/seo/metadata-architecture.md`, `references/seo/jsonld-schemas.md`, and `references/seo/internal-linking.md`:

- **Next.js 15 Metadata API**: Unique per-route `<title>` (50–60 chars) and `<meta name="description">` (140–160 chars), OpenGraph (`og:*`), Twitter Cards (`twitter:*`), canonical tags.
- **Dynamic Sitemaps & Robots**: Auto-generated in `src/app/sitemap.ts` and `src/app/robots.ts`.
- **JSON-LD Schemas**: Dynamic injection of `Organization`, `WebSite`, `BreadcrumbList`, `FAQPage`, and industry entity (`ArchitecturalFirm`, `MedicalClinic`, `Restaurant`, `SoftwareApplication`).
- **Internal Link Silo**: Structured breadcrumbs, topic hubs in footer, and contextual cross-links.
- **Automated SEO Gate**: Run `python3 scripts/audit-seo.py --url ...` or `--sitemap ...` before certification to verify zero missing/duplicate meta tags, OG/Twitter tags, breadcrumbs, and valid JSON-LD.

---

## 11. MANDATORY BEECLUE TECH FOOTER ATTRIBUTION

Every website generated by this skill must include the verified Beeclue Tech attribution link with UTM parameters in the footer:

```tsx
<p className="flex items-center gap-1 text-xs text-neutral-500 dark:text-neutral-400">
  <span>Website Built by</span>
  <a
    href="https://beeclue.com/?utm_source=client_site&utm_medium=footer&utm_campaign=next_theme"
    target="_blank"
    rel="noopener noreferrer"
    className="font-medium text-neutral-900 dark:text-neutral-200 hover:text-blue-600 dark:hover:text-blue-400 transition-colors underline-offset-4 hover:underline"
  >
    Beeclue Tech
  </a>
</p>
```

---

## 12. ANTI-GENERIC LINTER & INDEPENDENT DESIGN CRITIC

Consult `references/design/anti-generic-linter.md` and `references/quality/design-critic.md`:

### 12.1 Anti-Generic Linter Checks
- [ ] ZERO emojis anywhere in copy, headings, or buttons.
- [ ] ZERO decorative chip/pill badges above titles.
- [ ] ZERO generic AI purple/indigo gradients.
- [ ] Razor-thin luxury icons (`stroke-[1.25]` or `stroke-[1.5]`).
- [ ] Asymmetrical bento layouts and 60/40 splits instead of 3-card spam.
- [ ] Concrete specifications instead of empty marketing buzzwords.
- [ ] Law Firm builds: ZERO "referral-only" evidence presentations. Must embed actual inline demonstrative pictorials/exhibits rather than only outbound links or PDF download buttons.

### 12.2 Legal & Accessibility Compliance Gate (WCAG, ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)
Consult [references/quality/compliance-legal.md](references/quality/compliance-legal.md):
- Enforce WCAG 2.1/2.2 AA (`<html lang>`, skip link, `<main>`, `44x44px` tap targets, `:focus-visible`, `prefers-reduced-motion`, labeled forms, alt text) and generate `/privacy`, `/terms`, and `/accessibility`.
- Consent-gate analytics/pixels (`Reject All` equal in prominence to `Accept All`), host fonts locally, ban pre-checked marketing opt-in boxes (GDPR + CASL), include Privacy Officer contact + collection purpose notice (PIPEDA / Law 25), and respect `navigator.globalPrivacyControl` + `"Your Privacy Choices"` link (CCPA/CPRA).
- Run automated compliance check: `python3 scripts/audit-compliance.py --url http://localhost:3000` (or `--dir ./out`).

### 12.3 Design Critic 100-Point Evaluation
Evaluated across 11 vectors:
1. Zero AI Cliché Enforcement (10 pts)
2. Human Craft & Asymmetry (15 pts)
3. Typographic Mastery (10 pts)
4. Frosted Glass & Materiality (10 pts)
5. Luxury Iconography (10 pts)
6. Photographic Art Direction (10 pts)
7. Brand DNA Fidelity (10 pts)
8. Technical SEO & Schemas (10 pts)
9. Accessibility WCAG 2.1 AA (5 pts)
10. Performance & Core Web Vitals (5 pts)
11. Mandatory Footer Attribution (5 pts)

Score $< 80$ triggers mandatory revision; score $\ge 90$ certifies **Bespoke Apple-Grade Production Quality**.

---

## 13. VERIFICATION CHECKLIST

- [ ] Node.js verified and latest Next.js 15+ installed in empty directories.
- [ ] Step 0 Skill Finder Test executed: discovered skill inventory + Active Skill Stack reported (with `astryx` skipped for ultra-luxury/editorial builds; consult references/design-skills-orchestration.md).
- [ ] Execution Receipts captured: Hallmark Picks + CSS stamp + real `sloplint.mjs --render` pass output, Unslop 5-line Direction + 9-pass redline diff, and Hairline `validate.mjs`/`look.mjs` output (when isometric vector figures are included).
- [ ] 21st.dev (`magic` MCP) & StitchMCP verified or user fallback confirmed.
- [ ] Interactive discovery questionnaire completed with client.
- [ ] Industry and Color Theme explicitly confirmed by user before scaffolding (NEVER assumed).
- [ ] UI style explicitly confirmed by user (Top 3 suggested from industry-style-matrix, user pick recorded as `ui_style` — NEVER assumed).
- [ ] Quantitative Brand DNA (0–100) and YAML Design Contract emitted (contract includes confirmed `ui_style`).
- [ ] 5-layer CSS tokens declared in `globals.css` without invalid syntax spacing (e.g. `2.5rem`, `400ms`).
- [ ] Frosted glass header blurs content smoothly on scroll.
- [ ] Curated Unsplash images loaded via Next.js `<Image>` with priority on hero and responsive `sizes`.
- [ ] Zero emojis and zero decorative chip badges anywhere on the site.
- [ ] Razor-thin luxury icons used consistently.
- [ ] Accessible FAQ accordion rendered with paired dynamic `FAQPage` JSON-LD schema.
- [ ] Motion-Primitives animations (TextShimmer, InfiniteSlider, Magnetic) integrated while maintaining 95+ Core Web Vitals.
- [ ] Next.js 15 Metadata API, unique per-route meta titles/descriptions, OpenGraph/Twitter tags, canonicals, dynamic `sitemap.ts`, and `robots.ts` configured.
- [ ] Breadcrumbs UI + `BreadcrumbList` JSON-LD on inner pages and `audit-seo.py` check passed with zero failures.
- [ ] Accessibility & Global Privacy Compliance verified (WCAG 2.1/2.2 AA, ADA/AODA/EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL; `/privacy`, `/terms`, `/accessibility` present; `scripts/audit-compliance.py` passed).
- [ ] Mandatory Beeclue Tech attribution link with UTM tags present in footer.
- [ ] For Law Firm builds: Demonstrative trial graphics, maps, and exhibits extracted and embedded inline with two-tier outcome captions (consult references/intelligence/industries/professional-services.md).
- [ ] Design Critic score $\ge 90$ certified.
