# Core Web Vitals & Elementor Performance Experiments

By default, an out-of-the-box Elementor installation can suffer from excessive DOM depth and unminified assets. To guarantee **90+ Core Web Vitals (CWV)** on mobile, the BeeClue deployment pipeline enforces automated performance switches via WP-CLI and decouples external font loading.

---

## 1. Automated WP-CLI Performance Flags

Execute these flags immediately after installing Free Elementor:

```bash
# 1. Activate Flexbox Containers (Reduces DOM nesting by up to 40% vs legacy sections/columns)
wp option update elementor_experiment-container active --path=/path/to/site

# 2. Activate Nested Elements (Allows cleaner container hierarchies)
wp option update elementor_experiment-nested-elements active --path=/path/to/site

# 3. Optimized Asset Loading (Only load widget JS/CSS on pages where the widget actually exists)
wp option update elementor_experiment-e_optimized_assets_loading active --path=/path/to/site

# 4. Optimized CSS Loading (Splits styles into micro-files and defers non-critical CSS)
wp option update elementor_experiment-e_optimized_css_loading active --path=/path/to/site

# 5. Inline SVG Icons (Replaces heavy FontAwesome font-icon webfonts with inline SVGs)
wp option update elementor_experiment-e_font_icon_svg active --path=/path/to/site

# 6. Improved Asset Loading (Eliminates render-blocking stylesheets)
wp option update elementor_experiment-additional_custom_breakpoints active --path=/path/to/site
```

---

## 2. GDPR-Compliant Local Font Loading (Zero CLS)

Elementor by default enqueues fonts from `fonts.googleapis.com` during frontend page rendering. This causes two major issues:
1. **GDPR Non-Compliance**: IP addresses of European visitors are sent to US Google servers without prior consent.
2. **Cumulative Layout Shift (CLS)**: As external fonts load, text reflows unpredictably.

### Theme Decoupling Strategy (`functions.php`)
```php
// 1. Completely disable Elementor's external Google Fonts loading
add_filter( 'elementor/frontend/print_google_fonts', '__return_false' );

// 2. Preload and self-host brand fonts locally in theme
function beeclue_enqueue_local_fonts() {
    ?>
    <link rel="preload" href="<?php echo esc_url( get_theme_file_uri( 'assets/fonts/cormorant-garamond-v19-latin-regular.woff2' ) ); ?>" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="<?php echo esc_url( get_theme_file_uri( 'assets/fonts/plus-jakarta-sans-v8-latin-regular.woff2' ) ); ?>" as="font" type="font/woff2" crossorigin>
    <?php
}
add_action( 'wp_head', 'beeclue_enqueue_local_fonts', 1 );
```

In `style.css`, declare `@font-face` rules with `font-display: swap`:
```css
@font-face {
    font-family: 'Cormorant Garamond';
    font-style: normal;
    font-weight: 400;
    font-display: swap;
    src: url('assets/fonts/cormorant-garamond-v19-latin-regular.woff2') format('woff2');
}

@font-face {
    font-family: 'Plus Jakarta Sans';
    font-style: normal;
    font-weight: 400;
    font-display: swap;
    src: url('assets/fonts/plus-jakarta-sans-v8-latin-regular.woff2') format('woff2');
}
```

---

## 3. DOM Depth Ceiling ($\le 4$ Levels)

When authoring Elementor sections:
- **Maximum Container Nesting**: Never exceed 2 nested containers (`Parent Container > Column Container > Widget`).
- **Zero Div-Wrappers**: Never inject arbitrary wrappers around Elementor widgets.
- Target: Total DOM elements on homepage $< 800$.
