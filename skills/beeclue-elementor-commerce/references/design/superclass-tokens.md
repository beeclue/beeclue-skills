# 5-Layer Design Token Architecture

The BeeClue 5-Layer Token Architecture creates a mathematical, unbreakable connection between brand strategy and frontend execution.

> [!IMPORTANT]
> **Strict Syntax Rule**: Always write valid CSS unit formatting without spaces (e.g. `2.5rem`, `16px`, `150ms`, `0px`). Never write `2.5 rem`, `16 px`, or `150 ms`.

---

## 1. The 5-Layer Token Pyramid

```
┌─────────────────────────────────────────────────────────────┐
│ LAYER 4: EXPERIENCE TOKENS (Motion, pacing, narrative)      │
├─────────────────────────────────────────────────────────────┤
│ LAYER 3: COMPONENT TOKENS (Elementor widgets, cards, bars)  │
├─────────────────────────────────────────────────────────────┤
│ LAYER 2: SEMANTIC TOKENS (Role-based: surface, text, action)│
├─────────────────────────────────────────────────────────────┤
│ LAYER 1: PRIMITIVE TOKENS (Raw values: hex, font families)  │
├─────────────────────────────────────────────────────────────┤
│ LAYER 0: BRAND DNA (Quantitative coordinates: 0–100)        │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Token Definitions in CSS

```css
:root {
    /* LAYER 0: BRAND DNA COORDINATES */
    --brand-dna-luxury: 85;
    --brand-dna-minimalism: 80;
    --brand-dna-heritage: 75;

    /* LAYER 1: PRIMITIVES */
    --primitive-neutral-0: #ffffff;
    --primitive-neutral-50: #f7f4ef;
    --primitive-neutral-100: #e8e4dc;
    --primitive-neutral-800: #2c2825;
    --primitive-neutral-900: #1b1816;
    --primitive-accent-500: #c8602a;
    --primitive-font-heading: 'Cormorant Garamond', Georgia, serif;
    --primitive-font-body: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;

    /* LAYER 2: SEMANTICS */
    --color-bg-canvas: var(--primitive-neutral-50);
    --color-surface-base: var(--primitive-neutral-0);
    --color-text-primary: var(--primitive-neutral-900);
    --color-text-muted: #736b63;
    --color-action-primary: var(--primitive-neutral-900);
    --color-action-hover: var(--primitive-accent-500);
    --color-border-subtle: rgba(27, 24, 22, 0.12);

    /* Fluid Typography */
    --text-hero: clamp(2.75rem, 6vw, 4.75rem);
    --text-section: clamp(1.875rem, 3.5vw, 2.75rem);
    --text-body: clamp(0.938rem, 1vw, 1.063rem);

    /* LAYER 3: COMPONENTS (Synced with Elementor) */
    --header-height: 76px;
    --container-max-width: 1240px;
    --product-card-radius: 0px;
    --button-radius: 0px;
    --cart-drawer-width: 440px;
    --shipping-bar-height: 8px;

    /* LAYER 4: EXPERIENCE TOKENS */
    --section-spacing: clamp(5rem, 10vw, 10rem);
    --motion-duration-fast: 150ms;
    --motion-duration-base: 250ms;
    --motion-ease-velvet: cubic-bezier(0.25, 1, 0.5, 1);
}
```
