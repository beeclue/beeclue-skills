# beeclue-elementor-commerce

> **BeeClue Elementor Commerce Design Intelligence System** by **Beeclue Tech**.  
> Transforms raw client requirements into state-of-the-art, high-converting WooCommerce storefronts and custom Elementor themes using **100% Free Elementor (Zero Elementor Pro Required)**.

```
                  ┌─────────────────────────────────────────────────────────┐
                  │    beeclue-elementor-commerce (Master Orchestrator)     │
                  │    26-Step Elementor Commerce Design Pipeline           │
                  └───────────────────────────┬─────────────────────────────┘
                                              │
         ┌───────────────────┬────────────────┼─────────────────┬───────────────────┐
         ▼                   ▼                ▼                 ▼                   ▼
    Brand Layer     Theme Layer          Kit Layer        Widget Layer       Quality Layer
   (DNA Vectors,   (Clean Scaffolding,  (5-Layer Token   (Custom PHP        (Anti-Generic,
    Contract)       AJAX Cart Drawer)    Kit Sync)        \Widget_Base)      Design Critic)
```

---

## Overview

Most Elementor websites suffer from "page builder rot": chaotic inline font styles, conflicting colors, sluggish Core Web Vitals, and expensive recurring Elementor Pro license fees (\$59–\$399/year).

`beeclue-elementor-commerce` solves this by introducing a **hybrid agency architecture**:
1. **100% Free Elementor Core**: No Elementor Pro license required. Clients save money and eliminate third-party lock-in.
2. **Custom Theme Scaffolding**: The theme natively provides the critical infrastructure: 5-layer CSS tokens, dynamic AJAX cart drawer with free shipping progress bar, sticky single-product buy bar, accessible swatches, and clean semantic containers.
3. **Elementor Global Kit Synchronization**: Automatically syncs brand design tokens directly into Elementor's active Default Kit (`_elementor_page_settings`), locking in typography and color palettes across the visual builder.
4. **Dynamic Tags Without Pro**: Suite of lightweight dynamic shortcodes (`[beeclue_product_title]`, `[beeclue_product_price]`, `[beeclue_stock_status]`, `[beeclue_product_meta]`) enabling dynamic content in Free Elementor widgets.
5. **WooCommerce Hook Injection**: Customizer controls allowing saved Elementor sections to be injected above/below shop catalogs and inside single-product narrative tabs without Elementor Pro.
6. **Core Web Vitals Performance Flags**: Automated WP-CLI switches for modern Flexbox Containers, nested elements, optimized assets, and local GDPR-compliant typography.
7. **Bespoke Custom PHP Widgets**: Extends `\Elementor\Widget_Base` under a dedicated `"BeeClue Commerce"` panel:
   - Free Shipping Progress Meter with real-time balance calculations.
   - Asymmetric Editorial Split Hero with fluid typography.
   - High-Converting Product Catalog Grid with visual swatches and AJAX quick-add.
   - Brand Provenance Story chapters.
   - Accessible Social Proof & Trust Marquees.
8. **Automated WP-CLI Seeding & Bundled JSON Templates**: Programmatically seeds sections via CLI or provides 1-click importable `.json` templates in `assets/elementor-templates/`.
9. **Zero-Pro Header & Footer Replacements**: Built-in Customizer selectors allow clients to replace default theme headers and footers with any saved Elementor section for free.
10. **Anti-Generic Linter & Design Critic**: Guarantees zero AI design clichés and requires a 100-point critic score $\ge 90$.

---

## Directory Architecture

This skill is completely self-contained within this directory:

```
beeclue-elementor-commerce/
├── SKILL.md                          # Master Orchestrator (26-step pipeline)
├── README.md                         # This documentation file
├── eval/                             # Evaluation scenarios & benchmarks
│   └── scenarios/
│       ├── luxury-watch-flagship.md
│       └── artisanal-home-goods.md
└── references/
    ├── elementor/                    # Free Elementor architecture, widgets, WP-CLI seeding, Kit sync
    │   ├── free-elementor-architecture.md
    │   ├── widget-engineering.md
    │   ├── template-seeding-wpcli.md
    │   ├── kit-token-sync.md
    │   ├── dynamic-shortcodes.md
    │   ├── woocommerce-hooks-injection.md
    │   ├── performance-experiments.md
    │   ├── bundled-templates.md
    │   └── theme-screenshot.md
    ├── design/                       # Archetypes, 5-layer tokens, anti-generic linter
    │   ├── superclass-tokens.md
    │   ├── archetypes-library.md
    │   └── anti-generic-linter.md
    ├── commerce/                     # AJAX cart drawer & sticky PDP engineering
    │   └── cart-checkout.md
    └── quality/                      # Technical SEO, WCAG, Legal Compliance & Design Critic rubric
        ├── seo-schema.md
        ├── a11y-wcag.md
        ├── compliance-legal.md
        └── design-critic.md
```

---

## Triggers

Activate this skill when you want to create an Elementor-powered WooCommerce theme or landing pages without Elementor Pro:
- *"create elementor theme"*
- *"elementor woocommerce"*
- *"free elementor store"*
- *"elementor custom sections"*
- *"beeclue elementor"*
- *"build elementor shop"*
- *"custom elementor theme"*
