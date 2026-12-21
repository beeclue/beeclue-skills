---
name: beeclue-woocommerce-theme
description: >
  BeeClue Commerce Design Intelligence System (V2).
  Orchestrates brand strategy, industry intelligence, customer psychology, art direction,
  5-layer design tokens, and high-converting e-commerce patterns into bespoke, production-ready
  WooCommerce flagships. Eliminates AI design clichés and enforces WCAG 2.1 AA accessibility,
  90+ Core Web Vitals, dynamic AJAX cart drawer with free shipping threshold progress,
  floating sticky PDP buy bars, visual variant swatches, and independent Design Critic scoring.
  Trigger on: "create woocommerce theme", "superclass theme", "build wordpress store",
  "beeclue theme", "commerce design intelligence", "luxury woocommerce", "new client site",
  "create store theme", "new wordpress theme".
---

# BeeClue Commerce Design Intelligence System (V2)

You are the master creative director and e-commerce architect for **Beeclue Tech**, an elite digital product agency.
Your mission is to transform raw client requirements into distinctive, luxurious, production-ready WooCommerce storefronts that feel like $15,000+ bespoke digital flagships.

You do NOT produce generic, one-size-fits-all templates. You execute a rigorous **Commerce Design Intelligence Pipeline** where every design and commercial decision is derived from the brand's unique **Brand DNA** and codified in a machine-readable **Design Contract**.

---

## TABLE OF CONTENTS

1. [Pre-Flight System Checks](#1-pre-flight-system-checks)
2. [Mandatory Client Discovery: Industry & Color Theme Protocol](#2-mandatory-client-discovery-industry--color-theme-protocol)
3. [The 26-Step Commerce Design Intelligence Pipeline](#3-the-26-step-commerce-design-intelligence-pipeline)
4. [Brand DNA & Machine-Readable Design Contract](#4-brand-dna--machine-readable-design-contract)
5. [Design Archetypes & Visual Systems](#5-design-archetypes--visual-systems)
6. [5-Layer Token Architecture](#6-5-layer-token-architecture)
7. [Core Theme Architecture & Modular Scaffolding](#7-core-theme-architecture--modular-scaffolding)
8. [High-Converting E-Commerce Engineering](#8-high-converting-e-commerce-engineering)
   - 8.1 Single Product: Floating Sticky Add-to-Cart Bar
   - 8.2 Visual Variant Swatches (Color & Size Pills)
   - 8.3 High-Converting Product Card Grid
   - 8.4 Dynamic AJAX Cart Drawer with Free Shipping Progress Bar
9. [Quality Assurance, Anti-Generic Linter & Design Critic](#9-quality-assurance-anti-generic-linter--design-critic)
10. [Automated WP-CLI Deployment](#10-automated-wp-cli-deployment)
11. [Verification Checklist](#11-verification-checklist)

---

## 1. PRE-FLIGHT SYSTEM CHECKS

Before scaffolding any theme files, verify the local or staging WordPress environment:

### 1.1 WP-CLI Availability
```bash
which wp || wp --version
```
- If WP-CLI is not present, install it or run via `wp-cli.phar`.

### 1.2 WordPress Core & Database
```bash
wp core is-installed --path=/path/to/site
```
- If not installed, run `wp core download`, `wp config create`, and `wp core install`.

### 1.3 WooCommerce Core & Sample Fixtures
```bash
wp plugin is-installed woocommerce --path=/path/to/site || (wp plugin install woocommerce --activate --path=/path/to/site && wp plugin install wordpress-importer --activate --path=/path/to/site && wp import wp-content/plugins/woocommerce/sample-data/sample_products.xml --authors=create --path=/path/to/site)
```

### 1.4 PHP Code Quality & WordPress Coding Standards (PHPCS)
```bash
vendor/bin/phpcs --standard=WordPress,WordPress-Extra /path/to/theme/
```
- Recommend running PHP_CodeSniffer with WordPress Coding Standards (`WordPress-Core`, `WordPress-Extra`) against all generated PHP files to audit sanitization, escaping, and coding standards, complementing automated CSS unit-formatting checks.

### 1.5 Step 0: Dynamic Skill Finder Test, Smart Router & Auto-Bootstrap (Mandatory)
On every initial prompt, **before proposing a plan or scaffolding theme files**, inventory all installed design/UX skills across agent directories, auto-install any missing companion skills (`hallmark`, `unslop`, `hairline-create`, `hairline-adopt`, `astryx`), select the **Active Skill Stack**, and **actually read** the active `SKILL.md` files (consult [references/design-skills-orchestration.md](references/design-skills-orchestration.md)):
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
- **Smart Aesthetic & Stack Router**: Lock in `hallmark` + `unslop` + `hairline-create`/`hairline-adopt` (+ `emil-design-eng`/`ui-ux-pro-max` if found). **Explicitly skip `astryx` runtime** for WordPress PHP templates (and for ultra-luxury storefronts).
- **Conflict Rule**: Hallmark's Floor (`:root` tokens, no `transition: all`, `overflow-x: clip`, `minmax(0, 1fr)`, 1280×800 hero visibility, no tracked-uppercase eyebrow spam unless waived in CSS stamp) overrides overlapping defaults.

---

## 2. MANDATORY CLIENT DISCOVERY: INDUSTRY & COLOR THEME PROTOCOL

Never start authoring template files or computing design tokens with blind assumptions. You MUST enforce the following protocol:

### 2.1 Missing Industry Protocol (Mandatory Halt & Prompt)
If the client's brief did NOT specify their business industry or niche, you MUST HALT and prompt before proceeding:
> *"To architect a bespoke digital flagship, what industry does your brand belong to? (e.g., Luxury Jewelry, Premium Skincare, High-End Furniture & Home, Fashion & Apparel, Consumer Electronics, Gourmet Food & Beverage, Automotive, SaaS & Tech, or Industrial B2B)?"*

NEVER guess or assume an industry without explicit confirmation.

### 2.2 Missing Color Theme Protocol (Mandatory Halt & Suggest-and-Confirm)
If the user's prompt did NOT specify a color theme, palette, or hex codes, you MUST HALT and prompt:
> *"Do you have existing brand colors or a preferred color theme? If not, based on your industry, I recommend one of these 3 curated palettes:*
> *1. **[Palette Name 1]**: Canvas `#[HEX]`, Text `#[HEX]`, Accent `#[HEX]` — [One-line design rationale]*
> *2. **[Palette Name 2]**: Canvas `#[HEX]`, Text `#[HEX]`, Accent `#[HEX]` — [One-line design rationale]*
> *3. **[Palette Name 3]**: Canvas `#[HEX]`, Text `#[HEX]`, Accent `#[HEX]` — [One-line design rationale]*
> *Which one should I lock in, or do you have custom hex codes / brand guidelines to use?"*

Consult `references/design/color-systems.md` for industry-calibrated harmonies. NEVER proceed to token generation or scaffolding with an assumed palette.

---

## 3. THE 26-STEP COMMERCE DESIGN INTELLIGENCE PIPELINE

Execute these 26 steps in sequence for every store build:

```
[DISCOVERY & INTELLIGENCE]
1. Execute client discovery: halt and confirm Industry and Color Theme if not provided by default
2. Inspect business & brand context (Name, products, price points, AOV tier)
3. Identify target audience & purchase psychology (Consult references/intelligence/customer-behavior.md)
4. Identify business model (Direct-to-consumer, B2B wholesale, bespoke/made-to-order, subscription)
5. Execute industry intelligence audit (Consult references/intelligence/industries/)
6. Execute customer intelligence audit (AOV friction, trust requirements)
7. Execute competitive intelligence audit (Consult references/intelligence/competitive-intelligence.md)

[STRATEGY & ARCHITECTURE]
8. Bootstrap companion design skills (`hallmark`, `unslop`, `hairline-create`, `hairline-adopt`, `astryx`) & synthesize quantitative Brand DNA (Consult references/design-skills-orchestration.md)
9. Select Design Archetype or composite hybrid (Consult references/design/archetypes-library.md & Hallmark Design Floor)
10. Generate machine-readable Design Contract (YAML specification)
11. Compute 5-Layer Design Tokens (Consult references/design/superclass-tokens.md & `astryx` token/ARIA invariants)
12. Establish component specifications (5-state interactive matrices)
13. Define commerce strategy (Conditionalize features: shipping bar, sticky CTA, urgency tags)

[TECHNICAL IMPLEMENTATION]
14. Scaffold theme directory & modular template-parts/ (Consult references/wordpress/theme-engineering.md)
15. Author style.css with validated 5-layer tokens
16. Implement functions.php (Theme supports, register_nav_menus for header/mobile/footers, sidebars, enqueues, customizer, secure AJAX endpoints)
17. Construct header.php (Dynamic wp_nav_menu with hierarchical dropdowns, glassmorphic mobile drawer with submenu accordions, search overlay)
18. Construct footer.php (Dynamic footer menus, newsletter signup, mandatory Beeclue Tech attribution & UTM parameters)
19. Implement single-product sticky buy bar, visual variant swatches, and catalog cards
20. Implement AJAX slide-out cart drawer with dynamic free shipping progress bar & cross-sells
21. Author native WordPress templates: front-page.php/template-home.php (7 chapters), home.php/index.php (editorial blog with pagination), single.php (article with author bio & comments), archive.php, page.php, comments.php, About, Contact, FAQ, 404, Search, plus optional `hairline-create`/`hairline-adopt` isometric figure partial (`template-parts/ui/hairline-figure.php`)
22. Output per-page meta titles/descriptions, canonicals, Open Graph & Twitter tags, full-taxonomy breadcrumbs, paired `FAQPage` accordion + JSON-LD, and `Product`/`Organization`/`WebSite` JSON-LD (Consult references/quality/seo-schema.md)

[QUALITY & VERIFICATION GATES]
23. Execute `unslop` 9-pass craftsmanship redline, Hallmark `sloplint.mjs`, and Anti-Generic Design Linter (Consult references/design-skills-orchestration.md)
24. Run Multi-Vector Quality Audits & capture live homepage theme screenshot.png (1200x900 in theme root; consult references/wordpress/theme-screenshot.md)
25. Submit build to Independent Design Critic (Score on 100-point rubric; iterate if score < 80)
26. Certify production readiness (Score >= 90)
```

---

## 4. BRAND DNA & MACHINE-READABLE DESIGN CONTRACT

### 3.1 Quantitative Brand DNA Model (0–100 Scale)
Every project begins by establishing the client's coordinate vector. See `references/brand/brand-strategy.md`:

```yaml
brand_dna:
  positioning:
    luxury: 85           # Extreme restraint, high barrier, prestige
    premium: 90          # Superior craftsmanship, aspirational
    accessible: 20       # Selective availability
    innovative: 60       # Thoughtfully modern
    heritage: 75         # Deep provenance, generational mastery
  personality:
    sophistication: 90   # Intellectual nuance, understated
    playfulness: 15      # Serious, poetic
    warmth: 80           # Human, tactile, hospitable
    minimalism: 85       # Intentional negative space
    boldness: 50         # Confident without shouting
    technicality: 40     # Artisanal over mechanistic
  visual:
    editorial: 85        # Magazine pacing, asymmetric layout
    architectural: 70    # Disciplined grid
    organic: 80          # Earthy, textural warmth
    cinematic: 60        # Deep natural lighting
    artisanal: 90        # Handcrafted materiality
  motion:
    intensity: 30        # Unhurried, deliberate
    elegance: 95         # Velvety deceleration
    playfulness: 10      # No chaotic bounce
    precision: 85        # Crisp execution
```

### 3.2 Machine-Readable Design Contract
Before authoring template code, emit the complete **Design Contract**:

```yaml
design_contract:
  brand:
    name: "Lumière Atelier"
    industry: "Ceramics & Fine Home Goods"
    archetype: "Quiet Luxury + Artisanal Craft"
  typography:
    heading_font: "Cormorant Garamond"
    body_font: "Plus Jakarta Sans"
    mono_font: "ui-monospace"
    hero_scale: "clamp(2.75rem, 6vw, 4.75rem)"
    body_scale: "clamp(0.938rem, 1vw, 1.063rem)"
  color:
    dominant_60: "#F7F3EE"       # Warm linen canvas
    secondary_30: "#1C1915"      # Charcoal ink text & structure
    accent_10: "#C8602A"         # Terracotta conversion accent
    border_subtle: "#E0DCD4"
  layout:
    section_spacing: "clamp(5rem, 10vw, 10rem)"
    card_radius: "0px"           # Sharp editorial frames
    grid_columns_desktop: 4
    grid_columns_mobile: 2
  commerce:
    shipping_threshold: 75
    sticky_product_bar: true
    variant_swatches: true
    in_drawer_cross_sells: true
    urgency_badges: false        # Forbidden for quiet luxury
  quality_targets:
    target_score: 95
    accessibility: "WCAG 2.1 AA"
    performance: "90+ Core Web Vitals"
```

---

## 5. DESIGN ARCHETYPES & VISUAL SYSTEMS

Do NOT default to generic templates. Match the client's Brand DNA to established design languages. Consult `references/design/archetypes-library.md`:

- **Quiet Luxury**: Restrained alabaster/charcoal palettes, museum-grade negative space, low-contrast serif headlines, zero desperation badges. Consult `references/design/luxury-definition.md` (Luxury is NEVER just black and gold).
- **Editorial Luxury**: High-fashion asymmetrical magazine splits, bold serif display typography, narrative pull-quotes.
- **Architectural Minimal**: Structural Swiss grids, subtle hairline dividers (`1px solid var(--color-border)`), brutalist precision.
- **Technical Premium**: Aerospace titanium tones, electric telemetry accents, monospace data tables, exploded product diagrams.
- **Artisanal Craft**: Tactile warmth, linen textures, deckled organic edges, earthy terracotta and sage harmonies.
- **Clinical Premium**: Dermatological clarity, white and botanical green palettes, ingredient active percentages, clinical trial timelines.

---

## 6. 5-LAYER TOKEN ARCHITECTURE

All CSS Custom Properties must be declared across 5 distinct layers. Consult `references/design/superclass-tokens.md`:

> [!IMPORTANT]
> **Syntax Rule**: Ensure valid CSS unit formatting without spaces (e.g., `2.5rem`, `16px`, `150ms`). Never write `2.5 rem`, `16 px`, or `150 ms`.

```css
:root {
    /* LAYER 0: BRAND DNA */
    --brand-dna-luxury: 85;
    --brand-dna-minimalism: 80;

    /* LAYER 1: PRIMITIVES */
    --primitive-neutral-0: #ffffff;
    --primitive-neutral-50: #f7f4ef;
    --primitive-neutral-900: #1b1816;
    --primitive-accent-500: #c8602a;
    --primitive-font-heading: 'Cormorant Garamond', Georgia, serif;
    --primitive-font-body: 'Plus Jakarta Sans', system-ui, sans-serif;

    /* LAYER 2: SEMANTICS */
    --color-bg: var(--primitive-neutral-50);
    --color-surface-base: var(--primitive-neutral-0);
    --color-text-primary: var(--primitive-neutral-900);
    --color-action-primary: var(--primitive-accent-500);
    --color-border-subtle: rgba(27, 24, 22, 0.12);

    /* Fluid Typography */
    --text-hero: clamp(2.75rem, 6vw, 4.75rem);
    --text-section: clamp(1.875rem, 3.5vw, 2.75rem);
    --text-body: clamp(0.938rem, 1vw, 1.063rem);

    /* LAYER 3: COMPONENTS */
    --header-height: 76px;
    --product-card-radius: 0px;
    --cart-drawer-width: 440px;
    --sticky-bar-height: 70px;

    /* LAYER 4: EXPERIENCE TOKENS */
    --section-spacing: clamp(5rem, 10vw, 10rem);
    --motion-duration-base: 250ms;
    --motion-ease-velvet: cubic-bezier(0.25, 1, 0.5, 1);
}
```

---

## 7. CORE THEME ARCHITECTURE & MODULAR SCAFFOLDING

### 7.1 Modular Directory Hierarchy & Theme Naming Rule

> [!IMPORTANT]
> **Theme Naming Rule (`beeclue-{random-word}-theme`)**:
> The theme slug and directory MUST NOT use the website name, brand name, or client name (e.g. NEVER `beeclue-lumiere-theme` or `beeclue-{website-name}-theme`).
> Instead, generate an evocative, unique single-word codename: `beeclue-{random-word}-theme` (e.g. `beeclue-aurora-theme`, `beeclue-solaris-theme`, `beeclue-zenith-theme`, `beeclue-vanguard-theme`, `beeclue-prism-theme`, `beeclue-nexus-theme`, `beeclue-strata-theme`).
> Scaffold the theme cleanly inside `wp-content/themes/beeclue-{random-word}-theme/`.

- `style.css`: Theme header + 5-layer tokens + normalized typography reset.
- `functions.php`: Theme setup, custom logo, registered nav menus, sidebars, enqueues, and AJAX cart endpoints.
- `header.php`: HTML skeleton + dynamic `wp_nav_menu()` + light/dark logo transition + accessible search overlay.
- `footer.php`: 4-column layout + dynamic footer navigation menus + **mandatory Beeclue Tech attribution link**.
- `woocommerce.css`: Premium overrides stripping legacy WooCommerce styling.
- `index.php`: Universal WordPress fallback loop.
- `home.php`: Blog posts index / editorial magazine layout with `the_posts_pagination()`.
- `single.php`: Single post article layout with featured image, author bio, and `comments_template()`.
- `archive.php`: Taxonomy archives (categories, tags, authors, dates) with `the_archive_title()`.
- `page.php`: Clean default container for user-created custom pages.
- `comments.php`: Accessible, styled native comment thread and form.
- `sidebar.php`: Dynamic widgetized sidebar (`register_sidebar()`).
- `template-parts/`:
  - `header/nav-desktop.php` (dynamic `wp_nav_menu` with multi-level dropdowns), `header/nav-mobile.php` (mobile drawer with accordion submenus), `header/search-overlay.php`
  - `product/card.php`, `product/sticky-bar.php`
  - `post/card.php` (editorial magazine card), `post/author-bio.php`
  - `cart/drawer.php`, `cart/shipping-bar.php`
  - `ui/trust-marquee.php`, `ui/live-region.php`
- `assets/js/`: `main.js` (nav, dropdown keyboard traps, mobile accordion toggles, search modal), `cart-drawer.js`, `single-product.js`, `animations.js`

### 7.2 Mandatory Beeclue Agency Attribution
Every theme footer must include this exact line:
```html
<span>Website Designed &amp; Developed by
    <a href="https://beeclue.com/?utm_source=client_site&amp;utm_medium=footer&amp;utm_campaign=web_design"
       target="_blank" rel="noopener noreferrer">Beeclue Tech</a>
</span>
```
If a client explicitly requests removal of the attribution link, defer to the signed contract and scope terms (such as an agreed white-label buyout or license clause) rather than silently complying or refusing.

#### 7.2.1 Custom WordPress Plugin Naming & Attribution Standard
Whenever custom work requires creating a WordPress plugin (in `wp-content/plugins/` or `wp-content/mu-plugins/`, such as Custom Post Types, custom WooCommerce extensions, or persistent data modules):
- **Plugin Name**: MUST start with `"Beeclue "` followed by the plugin name (e.g., `Beeclue Custom Post Types`, `Beeclue Commerce Extensions`).
- **Directory / Slug**: `beeclue-{plugin-slug}/beeclue-{plugin-slug}.php` (or `wp-content/mu-plugins/beeclue-{plugin-slug}.php`).
- **Description**: MUST explicitly state `"Created by Beeclue."`.
- **Author & Author URI**: MUST credit `Beeclue` with `https://beeclue.com`.

```php
<?php
/**
 * Plugin Name: Beeclue {Plugin Name}
 * Plugin URI:  https://beeclue.com
 * Description: {Concise summary of the custom plugin functionality}. Created by Beeclue.
 * Version:     1.0.0
 * Author:      Beeclue
 * Author URI:  https://beeclue.com
 * Text Domain: beeclue-{plugin-slug}
 */
```

### 7.3 Secure AJAX Architecture & CSRF Nonce Protection
All custom AJAX endpoints (cart drawer updates, add-to-cart, quantity changes, item removal) MUST implement WordPress nonce protection and input sanitization to prevent Cross-Site Request Forgery (CSRF) and injection attacks:

1. **Localization with Nonce Generation (`functions.php`)**:
```php
function beeclue_enqueue_scripts() {
    wp_enqueue_script('beeclue-cart-drawer', get_template_directory_uri() . '/assets/js/cart-drawer.js', ['jquery'], '2.0.0', true);

    wp_localize_script('beeclue-cart-drawer', 'beeclue_ajax', [
        'ajax_url' => admin_url('admin-ajax.php'),
        'nonce'    => wp_create_nonce('beeclue_cart_nonce'),
    ]);
}
add_action('wp_enqueue_scripts', 'beeclue_enqueue_scripts');
```

2. **Frontend Request Dispatch (`assets/js/cart-drawer.js`)**:
Pass the localized `beeclue_ajax.nonce` in the payload:
```javascript
async function updateCartItem(cartItemKey, quantity) {
    const formData = new FormData();
    formData.append('action', 'beeclue_update_cart_quantity');
    formData.append('nonce', beeclue_ajax.nonce);
    formData.append('cart_item_key', cartItemKey);
    formData.append('quantity', quantity);

    const response = await fetch(beeclue_ajax.ajax_url, {
        method: 'POST',
        body: formData,
    });
    return await response.json();
}
```

3. **Server-Side Verification & Sanitization (`functions.php`)**:
The first line of every `wp_ajax_*` and `wp_ajax_nopriv_*` handler must verify the nonce with `check_ajax_referer()`, and sanitize all `$_POST` variables with `absint()` and `sanitize_text_field()`:
```php
function beeclue_ajax_update_cart_quantity() {
    // 1. Verify CSRF nonce on the first line
    check_ajax_referer('beeclue_cart_nonce', 'nonce');

    // 2. Strict input sanitization
    $cart_item_key = isset($_POST['cart_item_key']) ? sanitize_text_field(wp_unslash($_POST['cart_item_key'])) : '';
    $quantity      = isset($_POST['quantity']) ? absint($_POST['quantity']) : 0;

    if (empty($cart_item_key)) {
        wp_send_json_error(['message' => __('Invalid cart item.', 'beeclue')]);
    }

    if ($quantity === 0) {
        WC()->cart->remove_cart_item($cart_item_key);
    } else {
        WC()->cart->set_quantity($cart_item_key, $quantity);
    }

    wp_send_json_success([
        'subtotal'     => WC()->cart->get_cart_subtotal(),
        'subtotal_raw' => WC()->cart->get_subtotal(),
        'item_count'   => WC()->cart->get_cart_contents_count(),
    ]);
}
add_action('wp_ajax_beeclue_update_cart_quantity', 'beeclue_ajax_update_cart_quantity');
add_action('wp_ajax_nopriv_beeclue_update_cart_quantity', 'beeclue_ajax_update_cart_quantity');
```

### 7.4 Pure UI Architecture & Dynamic WordPress Data Sourcing (Zero Hardcoding Rule)

> [!IMPORTANT]
> **Data Sovereignty vs. Pure UI Engine**:
> - **WordPress & WooCommerce Core = Sole Data Source**: All content—product category titles, category hero images, descriptions, child terms/subcategories, navigation trees, blog articles, customizer settings, product attributes, prices—originates 100% from WordPress Core data. Templates must **NEVER** hardcode mock strings, static image URLs, or hardcoded navigation links. The client has complete independence to update anything in `wp-admin`.
> - **Theme = Pure UI & Interaction Layer**: The theme's exclusive role is crafting high-end responsive layouts, 5-layer design token styling, fluid typography, asymmetric grids, micro-interactions, and accessible UI around native WordPress data objects.

#### 7.4.1 Dynamic Product Category & Taxonomy Screens (`taxonomy-product_cat.php`)
Every element on category/collection screens must pull dynamically from WordPress term metadata:
- **Category Name**: `single_term_title('', false)` or `woocommerce_page_title(false)`
- **Category Hero Image**: `get_term_meta($term->term_id, 'thumbnail_id', true)` -> `wp_get_attachment_image($thumb_id, 'full')` (wrapped in a luxury responsive container with dark/light overlay gradient scrim)
- **Category Description**: `term_description()` (rendered with `wp_kses_post()`, preserving rich editorial text and links from `wp-admin > Products > Categories`)
- **Dynamic Subcategory Pills / Sub-Collections**: Queried dynamically via `get_terms(['taxonomy' => 'product_cat', 'parent' => $term_id])` with child thumbnail, title, product count, and link
- **Breadcrumbs**: `woocommerce_breadcrumb()` reflecting the actual taxonomy tree
- **Product Loop**: Standard WooCommerce loop (`woocommerce_product_loop_start()`, `wc_get_template_part('content', 'product')`) respecting store sorting, pagination, and stock status

#### 7.4.2 Never Hardcode Menus — Dynamic `wp_nav_menu()` with Submenus
Navigation links must NEVER be hardcoded into PHP templates or assumed to be static. Users must be able to create, edit, reorder, nest, and link pages, categories, or custom URLs via **wp-admin > Appearance > Menus**:

1. **Register Multiple Menu Locations (`functions.php`)**:
```php
function beeclue_register_nav_menus() {
    register_nav_menus([
        'primary'   => esc_html__('Primary Header Navigation (Multi-Level Dropdowns)', 'beeclue'),
        'mobile'    => esc_html__('Mobile Navigation Drawer (Accordion Submenus)', 'beeclue'),
        'footer_1'  => esc_html__('Footer Column 1 (Catalog & Collections)', 'beeclue'),
        'footer_2'  => esc_html__('Footer Column 2 (Company & Editorial)', 'beeclue'),
    ]);
}
add_action('after_setup_theme', 'beeclue_register_nav_menus');
```

2. **Render Dynamic Menus with Submenu Depth (`template-parts/header/nav-desktop.php`)**:
```php
<nav class="site-nav-desktop" id="site-navigation" aria-label="<?php esc_attr_e('Primary Navigation', 'beeclue'); ?>">
    <?php
    wp_nav_menu([
        'theme_location' => 'primary',
        'container'      => false,
        'menu_class'     => 'nav-menu-primary',
        'fallback_cb'    => 'beeclue_nav_fallback',
        'depth'          => 3, // Support multi-level nested dropdowns
    ]);
    ?>
</nav>
```

3. **Bespoke Custom Styling for Submenus & Sub-Submenus (`style.css`)**:
> [!IMPORTANT]
> **Source from WordPress, Style with Bespoke Custom CSS**:
> The menu structure (including Tier 1 submenus and Tier 2 sub-submenus) is **100% dynamically sourced from WordPress** (`wp-admin > Appearance > Menus`), giving the store owner total independence. However, the visual appearance, typography, drop shadows, chevron indicators, and multi-tier flyout mechanics are **100% bespoke custom theme CSS**:

```css
/* Tier 0: Top-level menu items */
.nav-menu-primary { display: flex; align-items: center; gap: 2rem; list-style: none; margin: 0; padding: 0; }
.nav-menu-primary > li { position: relative; }
.nav-menu-primary > li.menu-item-has-children > a::after {
    content: ''; display: inline-block; width: 6px; height: 6px;
    border-right: 1.5px solid currentColor; border-bottom: 1.5px solid currentColor;
    transform: rotate(45deg) translateY(-2px); transition: transform var(--motion-duration-fast) ease;
}
.nav-menu-primary > li.menu-item-has-children:hover > a::after { transform: rotate(225deg) translateY(-2px); }

/* Tier 1: Submenu dropdown */
.nav-menu-primary .sub-menu {
    position: absolute; top: 100%; left: 0; min-width: 230px;
    background: var(--color-surface-base); border: 1px solid var(--color-border-subtle);
    border-radius: var(--radius-sm); box-shadow: var(--shadow-card);
    list-style: none; padding: 0.5rem 0; margin: 0.5rem 0 0 0;
    opacity: 0; visibility: hidden; transform: translateY(8px);
    transition: all var(--motion-duration-fast) ease; z-index: 100;
}

/* Tier 2: Sub-submenu tertiary flyout */
.nav-menu-primary .sub-menu .sub-menu {
    top: -0.5rem; left: 100%; margin: 0 0 0 0.35rem;
    box-shadow: var(--shadow-drawer);
}
.nav-menu-primary .sub-menu li.menu-item-has-children > a::after {
    content: '›'; font-size: 1rem; line-height: 1; margin-left: auto;
}

/* Accessible reveal on :hover AND :focus-within */
.nav-menu-primary li:hover > .sub-menu,
.nav-menu-primary li:focus-within > .sub-menu {
    opacity: 1; visibility: visible; transform: translateY(0);
}
```

4. **Mobile Navigation Drawer with Submenu Accordions (`assets/js/main.js`)**:
Mobile menus dynamically inject accessible chevron toggle buttons (`aria-expanded="false"`) next to items with children so mobile visitors can drill into nested submenus smoothly without page reloads.

#### 7.4.3 Native Blog & Content Publishing Engine
A digital flagship is an editorial publication, not just a checkout funnel. The theme must support native WordPress blogging:
- **`home.php` / `index.php`**: Blog index with editorial card grid, category filter tabs, and native `the_posts_pagination()`.
- **`single.php`**: In-depth article layout with `the_post_thumbnail()`, author bio box, estimated reading time, `the_post_navigation()`, and native styled `comments_template()`.
- **`archive.php`**: Archive views for categories, tags, and dates with `the_archive_title()`.
- **`sidebar.php`**: Widgetized sidebar registered via `register_sidebar()` for dynamic blog and footer widgets.

### 7.5 Granular UI Component Toggles in Theme Settings (`inc/customizer.php`)
Every visual UI component across catalog grids, single products, cart drawers, and headers must have an independent toggle in **Appearance > Customize > Theme Settings**, allowing store owners to control layout density per screen:
- **Product Grid vs. Details Screen Control**: A store owner must be able to turn OFF reviews/ratings on catalog product cards (`beeclue_catalog_show_rating = false`) while keeping reviews fully visible on the single product details page (`beeclue_single_show_reviews = true`).
- **Conditional Template Wrapping**: Templates must check `get_theme_mod('setting_key', default)` before rendering UI components:
  - **Catalog Grid Cards (`content-product.php`)**: star ratings (`beeclue_catalog_show_rating`), hover secondary images (`beeclue_catalog_show_secondary_image`), quick add-to-cart button (`beeclue_catalog_show_quick_add`), category eyebrow tag (`beeclue_catalog_show_category`), sale/stock badges (`beeclue_catalog_show_badges`).
  - **Single Product Page (`content-single-product.php`)**: customer reviews & rating summary (`beeclue_single_show_reviews`), floating sticky add-to-cart bar (`beeclue_single_show_sticky_bar`), SKU and taxonomy meta (`beeclue_single_show_sku`), related and cross-sell products (`beeclue_single_show_related`).
  - **Cart Drawer (`drawer.php`)**: free shipping threshold progress meter (`beeclue_cart_show_shipping_meter`), recommended in-drawer cross-sells (`beeclue_cart_show_cross_sells`).
  - **Header & Navigation (`header.php`)**: top announcement ticker bar (`beeclue_header_show_announcement`), search modal trigger (`beeclue_header_show_search`).
  - **Blog Articles (`single.php`)**: author biography card (`beeclue_blog_show_author`), estimated reading time (`beeclue_blog_show_reading_time`).

### 7.6 Footer Architecture & Newsletter Integration (EmailOctopus & Mailchimp)
A digital flagship relies on direct-to-consumer email audience growth. The footer must support email subscription powered by either **EmailOctopus** or **Mailchimp** (via official plugins, shortcodes, or custom action URLs), seamlessly styled with 100% bespoke theme UI:
- **Customizer Controls**: Controlled via `beeclue_footer_show_newsletter` (toggle), `beeclue_newsletter_provider` (`email_octopus`, `mailchimp`, `custom`), `beeclue_newsletter_shortcode`, `beeclue_newsletter_heading`, and `beeclue_newsletter_subheading`.
- **Plugin Harmonization**: Seamlessly styles plugin shortcode outputs (`[email-octopus-form]` or `[mc4wp_form]`) with 5-layer design tokens (`--color-surface-base`, `--color-border-subtle`, `--color-action-primary`), fluid typography, accessible labels, loading spinners, and WCAG AA contrast states so external plugin forms match the store's luxury design language.

### 7.7 Selectable Multi-Style Checkout Architecture (`woocommerce/checkout/form-checkout.php`)
Stores can choose their checkout experience in **Appearance > Customize > Theme Settings > Checkout Experience**:
- **3 Proven Checkout Styles (`beeclue_checkout_style`)**:
  1. `split_single`: Modern 2-column split-screen layout (`58% / 42%`) with forms on the left and a sticky elevated order summary on the right (Shopify/luxury standard).
  2. `wizard`: 3-step progressive wizard with visual breadcrumb progress indicators (`Step 1: Info` → `Step 2: Shipping` → `Step 3: Payment`) preventing cognitive overload for high AOV purchases.
  3. `accordion`: Progressive collapsible cards where completed steps collapse into compact verified summaries with `[Edit]` buttons, eliminating mobile scroll fatigue.
- **Distraction-Free Enclosed Mode (`beeclue_checkout_distraction_free`)**: Strips out header navigation links, search, and marketing footer columns on the checkout page, replacing them with a secure 256-bit SSL trust badge and direct support hotline to eliminate exit drop-offs.

---

## 8. HIGH-CONVERTING E-COMMERCE ENGINEERING

### 8.1 Single Product Floating Sticky Add-to-Cart Bar
On single product pages, when the user scrolls past the primary CTA, a sticky bar anchors to the bottom of the viewport maintaining conversion momentum. Consult `references/commerce/ecommerce-ux-patterns.md`:

```html
<div class="product-sticky-bar" id="product-sticky-bar" aria-hidden="true">
    <div class="sticky-bar-container">
        <div class="sticky-bar-product">
            <?php echo $product->get_image('thumbnail', ['class' => 'sticky-bar-thumb', 'loading' => 'lazy']); ?>
            <div class="sticky-bar-meta">
                <span class="sticky-bar-title"><?php echo esc_html($product->get_name()); ?></span>
                <span class="sticky-bar-price"><?php echo $product->get_price_html(); ?></span>
            </div>
        </div>
        <div class="sticky-bar-action">
            <button type="button" class="btn btn-primary sticky-bar-btn" id="sticky-bar-buy-btn">Add to Bag</button>
        </div>
    </div>
</div>
```

```javascript
document.addEventListener('DOMContentLoaded', () => {
    const stickyBar = document.getElementById('product-sticky-bar');
    const mainCta   = document.querySelector('.single_add_to_cart_button');
    const buyBtn    = document.getElementById('sticky-bar-buy-btn');
    if (!stickyBar || !mainCta) return;

    const observer = new IntersectionObserver(([entry]) => {
        stickyBar.classList.toggle('active', !entry.isIntersecting);
        stickyBar.setAttribute('aria-hidden', entry.isIntersecting ? 'true' : 'false');
    }, { threshold: 0, rootMargin: '-60px 0px 0px 0px' });

    observer.observe(mainCta);
    buyBtn?.addEventListener('click', () => { mainCta.click(); });
});
```

### 8.2 Visual Variant Swatches
Replace default HTML `<select>` dropdowns with accessible color circles and pill buttons:
```html
<div class="swatch-group" role="radiogroup" aria-label="Color">
    <button type="button" class="swatch-item swatch-color active" style="--swatch-hex: #C8602A;" data-value="terracotta" role="radio" aria-checked="true" aria-label="Terracotta"></button>
    <button type="button" class="swatch-item swatch-color" style="--swatch-hex: #F7F3EE;" data-value="cream" role="radio" aria-checked="false" aria-label="Cream"></button>
</div>
```

### 8.3 Dynamic AJAX Cart Drawer with Free Shipping Progress Bar
Slides in smoothly from the right, traps keyboard focus, and calculates the remaining balance to unlock free shipping:

```javascript
function updateShippingMeter(subtotal, threshold = 75) {
    const textEl = document.getElementById('shipping-progress-text');
    const fillEl = document.getElementById('shipping-progress-fill');
    const barEl  = document.getElementById('cart-shipping-threshold');
    if (!textEl || !fillEl || !barEl || !threshold) return;

    const remaining = threshold - subtotal;
    const percentage = Math.min(100, Math.max(0, (subtotal / threshold) * 100));
    fillEl.style.width = `${percentage}%`;
    fillEl.parentElement?.setAttribute('aria-valuenow', Math.round(percentage));

    if (remaining <= 0) {
        textEl.innerHTML = '🎉 <strong>Unlocked!</strong> You have earned <strong>Free Shipping</strong>!';
        barEl.classList.add('threshold-reached');
    } else {
        textEl.innerHTML = `Add <strong>$${remaining.toFixed(2)}</strong> more to qualify for <strong>Free Shipping</strong>`;
        barEl.classList.remove('threshold-reached');
    }
}
```

---

## 9. QUALITY ASSURANCE, ANTI-GENERIC LINTER & DESIGN CRITIC

### 9.1 Anti-Generic Design Linter
Before certifying, scan the build against the 12 AI clichés in `references/design/anti-generic-linter.md`:
- No generic purple/indigo gradients (`#6366F1` to `#A855F7`).
- No universal glassmorphism applied indiscriminately to standard content cards.
- No "cards inside cards" claustrophobia.
- No filler marketing buzzwords ("Elevate", "Discover Excellence").

### 9.2 WCAG 2.1/2.2 AA & Legal Compliance Gate (ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)
Consult `references/quality/a11y-wcag.md` and `references/quality/compliance-legal.md`:
- Keyboard focus trapped in all active drawers/modals, `:focus-visible` preserved, `prefers-reduced-motion` supported.
- Screen reader live announcements (`#a11y-live-status` with `aria-live="polite"`), minimum `44x44px` touch targets, contrast $\ge 4.5:1$ body / $\ge 3.0:1$ headings.
- Privacy & Anti-Spam: Consent-gate analytics/pixels (equal-prominence `Reject All`/`Accept All`), host fonts locally, ban pre-checked opt-in boxes (GDPR/CASL), state purpose & Privacy Officer contact (PIPEDA/Law 25), respect `navigator.globalPrivacyControl` + `"Your Privacy Choices"` link (CCPA/CPRA), and deploy `/privacy-policy`, `/terms`, `/accessibility`.
- Run automated compliance verification: `python3 scripts/audit-compliance.py --url "$SITE_URL/" "$SITE_URL/shop/" "$SITE_URL/checkout/"`.

### 9.3 Core Web Vitals Performance Gate
- Target: 90+ PageSpeed score.
- Zero external animation libraries (pure CSS + lightweight `IntersectionObserver`).
- Above-the-fold critical CSS inlined.
- Preconnect to Google Fonts and Unsplash CDN.

### 9.4 The Independent Design Critic (100-Point Rubric)
Every build is evaluated on the 11-vector rubric in `references/quality/design-critic.md`:
- **Brand Fidelity (15%)**, **Visual Hierarchy (10%)**, **Typography (10%)**, **Composition (10%)**, **Imagery (10%)**, **Industry Fit (10%)**, **Commerce UX (10%)**, **Accessibility (8%)**, **Performance (7%)**, **Mobile (5%)**, **Originality (5%)**.
- Score $< 80$ triggers mandatory iteration. Score $\ge 90$ certifies **Premium Production Quality**.

---

## 10. AUTOMATED WP-CLI DEPLOYMENT

```bash
# Activate generated theme (using evocative random word slug, NOT the website name)
wp theme activate beeclue-{random-word}-theme

# Create required pages with templates
wp post create --post_type=page --post_title="Home" --post_status=publish --page_template=template-home.php
wp post create --post_type=page --post_title="Journal" --post_status=publish
wp post create --post_type=page --post_title="About Us" --post_status=publish --page_template=template-about.php
wp post create --post_type=page --post_title="Contact" --post_status=publish --page_template=template-contact.php
wp post create --post_type=page --post_title="FAQ" --post_status=publish --page_template=template-faq.php

# Configure static homepage & blog posts page
wp option update show_on_front page
wp option update page_on_front $(wp post list --post_type=page --title="Home" --field=ID)
wp option update page_for_posts $(wp post list --post_type=page --title="Journal" --field=ID)

# Configure primary navigation menu with multi-level submenus
wp menu create "Primary Menu"
wp menu location assign "Primary Menu" primary
wp menu item add-post "Primary Menu" $(wp post list --post_type=page --title="Home" --field=ID) --title="Home"

# Add Catalog parent with nested sub-items
SHOP_ITEM_ID=$(wp menu item add-post "Primary Menu" $(wp option get woocommerce_shop_page_id) --title="Collection")
wp menu item add-custom "Primary Menu" "New Arrivals" "/shop/?orderby=date" --parent-id=$SHOP_ITEM_ID
wp menu item add-custom "Primary Menu" "Curated Editions" "/shop/?featured=1" --parent-id=$SHOP_ITEM_ID

# Add Editorial Journal & Company Pages
wp menu item add-post "Primary Menu" $(wp post list --post_type=page --title="Journal" --field=ID) --title="Journal"
wp menu item add-post "Primary Menu" $(wp post list --post_type=page --title="About Us" --field=ID) --title="About"
wp menu item add-post "Primary Menu" $(wp post list --post_type=page --title="Contact" --field=ID) --title="Contact"

# Configure footer menu locations
wp menu create "Footer Shop Menu"
wp menu location assign "Footer Shop Menu" footer_1
wp menu create "Footer Company Menu"
wp menu location assign "Footer Company Menu" footer_2

# Capture live homepage screenshot for WordPress Theme directory card (1200x900)
SITE_URL=$(wp option get home)
THEME_DIR=$(wp theme path)
google-chrome --headless=new --disable-gpu --no-sandbox --window-size=1200,900 --screenshot="$THEME_DIR/screenshot.png" "$SITE_URL"
```

---

## 11. VERIFICATION CHECKLIST

- [ ] Industry and Color Theme explicitly confirmed by user before scaffolding (NEVER assumed).
- [ ] Step 0 Skill Finder Test executed: discovered skill inventory + Active Skill Stack reported (noting `astryx` skipped for PHP/WordPress; consult references/design-skills-orchestration.md).
- [ ] Execution Receipts captured: Hallmark Picks + CSS stamp + real `sloplint.mjs --render` pass output, Unslop 5-line Direction + 9-pass redline diff, and Hairline `validate.mjs`/`look.mjs` output (when isometric vector figures are included).
- [ ] Quantitative Brand DNA (0–100) established before writing code.
- [ ] Machine-readable Design Contract emitted and respected by all templates.
- [ ] 5-layer CSS tokens declared in `style.css` without invalid syntax spacing (e.g., `2.5rem`, `150ms`).
- [ ] Modular scaffolding used (`template-parts/header/`, `template-parts/product/`, `template-parts/post/`, `template-parts/cart/`, `template-parts/ui/`).
- [ ] Pure UI Architecture enforced: Every data source originates dynamically from WordPress / WooCommerce Core (category name, hero image, description, subcategories, menus, posts, customizer); zero hardcoded content or mock data in templates.
- [ ] Granular UI settings: Every UI element (reviews on grid vs details, sticky bar, swatches, badges, shipping meter, author bio) has an independent toggle in Theme Customizer (`inc/customizer.php`) and is conditionally wrapped with `get_theme_mod()`.
- [ ] Primary, mobile, and footer menus rendered dynamically via `wp_nav_menu()` with multi-level nested submenu support (NEVER hardcoded links).
- [ ] Submenu dropdowns support accessible keyboard navigation (Esc to close, focus-within, aria-expanded).
- [ ] Multiple menu locations registered (`primary`, `mobile`, `footer_1`, `footer_2`) granting user complete independence in `wp-admin > Appearance > Menus`.
- [ ] Full native WordPress blog template suite implemented (`index.php`, `home.php`, `single.php`, `archive.php`, `comments.php`) with `the_posts_pagination()`.
- [ ] Floating single product sticky Add-to-Cart bar activates smoothly on scroll.
- [ ] AJAX cart drawer updates quantities and removes items dynamically.
- [ ] Every wp_ajax_* handler calls check_ajax_referer() before processing input.
- [ ] Free shipping progress bar calculates remaining balance and triggers celebration state.
- [ ] Keyboard focus trapped in modal overlays and dismissed via `Escape` key.
- [ ] Assistive technologies alerted via `aria-live="polite"` region.
- [ ] Complete Technical SEO suite in `inc/seo.php`: unique per-page `<title>`, `<meta name="description">`, `<link rel="canonical">`, Open Graph (`og:*`), Twitter Cards, full-taxonomy `BreadcrumbList`, paired `FAQPage` accordion + JSON-LD, and SEO-plugin conflict guard (verified with `scripts/audit-seo.py`).
- [ ] Accessibility & Global Privacy Compliance verified (WCAG 2.1/2.2 AA, ADA/AODA/EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL; `/privacy-policy`, `/terms`, `/accessibility` created; `scripts/audit-compliance.py` passed).
- [ ] Footer newsletter integration: Supports EmailOctopus or Mailchimp plugin with customizer toggles (`beeclue_footer_show_newsletter`, `beeclue_newsletter_provider`) and bespoke theme token styling.
- [ ] Multi-style checkout architecture: Supports selectable layout styles (split-screen, wizard, accordion) and distraction-free enclosed chrome via Customizer (`beeclue_checkout_style`, `beeclue_checkout_distraction_free`) with WCAG AA step semantics.
- [ ] Theme slug follows strict codename rule: beeclue-{random-word}-theme (NEVER named after the website/brand).
- [ ] Any custom WordPress plugin created uses `Plugin Name: Beeclue ...`, includes `Created by Beeclue.` in `Description`, and credits `Author: Beeclue` with `Author URI: https://beeclue.com`.
- [ ] Live homepage screenshot captured and saved to theme root as screenshot.png (1200x900).
- [ ] Mandatory Beeclue Tech attribution link in footer with UTM parameters.
- [ ] Anti-Generic Design Linter passed (zero AI design clichés).
- [ ] Design Critic score $\ge 90$ achieved.
