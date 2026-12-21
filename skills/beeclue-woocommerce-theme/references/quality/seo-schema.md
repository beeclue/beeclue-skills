# Technical SEO, Metadata, Open Graph, Breadcrumbs, FAQ & JSON-LD Architecture

Every BeeClue WooCommerce storefront is engineered for dominant organic search visibility across Google, Bing, and AI answer engines—covering per-page keyword-optimized meta titles & descriptions, Open Graph & Twitter tags, canonical URLs, full-taxonomy breadcrumbs, paired FAQ accordions, and validated JSON-LD schemas.

---

## 1. Per-Page Meta Title, Meta Description & Keyword Matrix (`inc/seo.php`)

Before generating theme copy, determine the primary search intent for each page type and emit unique, length-calibrated `<title>` (50–60 chars) and `<meta name="description">` (140–160 chars) tags:

| Screen / Template | Title Formula (50–60 chars) | Meta Description Formula (140–160 chars) | Required Schemas |
| :--- | :--- | :--- | :--- |
| **Front Page** | `{Brand} — {Primary Category & Craft}` | Core value prop, flagship products, shipping/guarantee | `Organization`, `WebSite`, `FAQPage` |
| **Shop & Categories (`taxonomy-product_cat.php`)** | `{Category Name} \| Shop {Brand}` | Category curation, materials, price/shipping benefit | `BreadcrumbList`, `CollectionPage` |
| **Single Product (`single-product.php`)** | `{Product Title} — {Key Material/Benefit} \| {Brand}` | Product differentiator, sizing/craft, warranty & shipping | `BreadcrumbList`, `Product`, `FAQPage` |
| **Blog / Journal (`single.php`)** | `{Post Title} \| {Brand} Journal` | Article takeaway or post excerpt (`wp_trim_words`) | `BreadcrumbList`, `Article` |
| **FAQ Page (`template-faq.php`)** | `Frequently Asked Questions \| {Brand}` | Shipping, returns, sizing, materials, support summary | `BreadcrumbList`, `FAQPage` |

### SEO Plugin Conflict Guard
If the store owner later activates Yoast SEO (`WPSEO_VERSION`) or Rank Math (`RANK_MATH_VERSION`), the theme automatically defers meta tag generation to the active SEO plugin while preserving theme schema helpers where needed:

```php
function beeclue_has_external_seo_plugin() {
    return defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' ) || defined( 'AIOSEO_VERSION' );
}
```

---

## 2. Dynamic Meta Description, Canonical, Open Graph & Twitter Cards (`inc/seo.php`)

```php
add_filter( 'pre_get_document_title', function( $title ) {
    if ( beeclue_has_external_seo_plugin() ) {
        return $title;
    }
    if ( is_front_page() ) {
        return get_bloginfo( 'name' ) . ' — ' . get_bloginfo( 'description' );
    }
    return $title;
} );

add_action( 'wp_head', function() {
    if ( beeclue_has_external_seo_plugin() ) {
        return;
    }

    $site_name = get_bloginfo( 'name' );
    $url       = is_front_page() ? home_url( '/' ) : get_permalink();
    $title     = wp_get_document_title();
    $og_type   = is_singular( 'post' ) ? 'article' : ( is_singular( 'product' ) ? 'product' : 'website' );
    $image     = has_post_thumbnail() ? get_the_post_thumbnail_url( get_the_ID(), 'full' ) : get_site_icon_url( 512 );

    if ( is_singular() && has_excerpt() ) {
        $description = wp_strip_all_tags( get_the_excerpt() );
    } elseif ( is_tax( 'product_cat' ) && term_description() ) {
        $description = wp_strip_all_tags( term_description() );
    } elseif ( is_singular() ) {
        $description = wp_trim_words( wp_strip_all_tags( get_post_field( 'post_content', get_the_ID() ) ), 24, '...' );
    } else {
        $description = get_bloginfo( 'description' );
    }
    $description = mb_substr( trim( $description ), 0, 160 );
    ?>
    <meta name="description" content="<?php echo esc_attr( $description ); ?>">
    <link rel="canonical" href="<?php echo esc_url( $url ); ?>">

    <!-- Open Graph -->
    <meta property="og:site_name" content="<?php echo esc_attr( $site_name ); ?>">
    <meta property="og:type" content="<?php echo esc_attr( $og_type ); ?>">
    <meta property="og:title" content="<?php echo esc_attr( $title ); ?>">
    <meta property="og:description" content="<?php echo esc_attr( $description ); ?>">
    <meta property="og:url" content="<?php echo esc_url( $url ); ?>">
    <?php if ( $image ) : ?>
    <meta property="og:image" content="<?php echo esc_url( $image ); ?>">
    <?php endif; ?>

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="<?php echo esc_attr( $title ); ?>">
    <meta name="twitter:description" content="<?php echo esc_attr( $description ); ?>">
    <?php if ( $image ) : ?>
    <meta name="twitter:image" content="<?php echo esc_url( $image ); ?>">
    <?php endif; ?>
    <?php
}, 2 );
```

---

## 3. Dynamic JSON-LD Schema Engine (`Organization`, `WebSite`, `Product`, Full `BreadcrumbList`, `FAQPage`)

```php
add_action( 'wp_head', function() {
    $schemas = [];

    // 1. Organization & WebSite
    $org = [
        '@type' => 'Organization',
        'name'  => get_bloginfo( 'name' ),
        'url'   => home_url( '/' ),
    ];
    if ( has_custom_logo() ) {
        $logo_id = get_theme_mod( 'custom_logo' );
        $org['logo'] = wp_get_attachment_image_url( $logo_id, 'full' );
    }

    $schemas[] = [
        '@context'        => 'https://schema.org',
        '@type'           => 'WebSite',
        'name'            => get_bloginfo( 'name' ),
        'url'             => home_url( '/' ),
        'publisher'       => $org,
        'potentialAction' => [
            '@type'       => 'SearchAction',
            'target'      => home_url( '/?s={search_term_string}' ),
            'query-input' => 'required name=search_term_string',
        ],
    ];

    // 2. Single Product Schema
    if ( is_singular( 'product' ) ) {
        global $product;
        if ( $product ) {
            $product_schema = [
                '@context'    => 'https://schema.org',
                '@type'       => 'Product',
                'name'        => $product->get_name(),
                'description' => wp_strip_all_tags( $product->get_short_description() ?: $product->get_description() ),
                'image'       => wp_get_attachment_url( $product->get_image_id() ),
                'sku'         => $product->get_sku() ?: 'SKU-' . $product->get_id(),
                'offers'      => [
                    '@type'         => 'Offer',
                    'url'           => get_permalink(),
                    'priceCurrency' => get_woocommerce_currency(),
                    'price'         => $product->get_price(),
                    'availability'  => $product->is_in_stock() ? 'https://schema.org/InStock' : 'https://schema.org/OutOfStock',
                ],
            ];
            if ( $product->get_review_count() > 0 ) {
                $product_schema['aggregateRating'] = [
                    '@type'       => 'AggregateRating',
                    'ratingValue' => $product->get_average_rating(),
                    'reviewCount' => $product->get_review_count(),
                ];
            }
            $schemas[] = $product_schema;
        }
    }

    // 3. Full-Hierarchy BreadcrumbList on Inner Pages
    if ( ! is_front_page() ) {
        $items = [
            [ '@type' => 'ListItem', 'position' => 1, 'name' => __( 'Home', 'beeclue' ), 'item' => home_url( '/' ) ],
        ];
        $pos = 2;

        if ( is_tax( 'product_cat' ) ) {
            $term = get_queried_object();
            foreach ( array_reverse( get_ancestors( $term->term_id, 'product_cat' ) ) as $ancestor_id ) {
                $anc = get_term( $ancestor_id, 'product_cat' );
                $items[] = [ '@type' => 'ListItem', 'position' => $pos++, 'name' => $anc->name, 'item' => get_term_link( $anc ) ];
            }
            $items[] = [ '@type' => 'ListItem', 'position' => $pos++, 'name' => $term->name, 'item' => get_term_link( $term ) ];
        } elseif ( is_singular( 'product' ) ) {
            $terms = get_the_terms( get_the_ID(), 'product_cat' );
            if ( ! empty( $terms ) && ! is_wp_error( $terms ) ) {
                $primary = $terms[0];
                $items[] = [ '@type' => 'ListItem', 'position' => $pos++, 'name' => $primary->name, 'item' => get_term_link( $primary ) ];
            }
            $items[] = [ '@type' => 'ListItem', 'position' => $pos++, 'name' => get_the_title(), 'item' => get_permalink() ];
        } else {
            $items[] = [ '@type' => 'ListItem', 'position' => $pos++, 'name' => wp_get_document_title(), 'item' => get_permalink() ];
        }

        $schemas[] = [
            '@context'        => 'https://schema.org',
            '@type'           => 'BreadcrumbList',
            'itemListElement' => $items,
        ];
    }

    foreach ( $schemas as $item ) {
        echo '<script type="application/ld+json">' . wp_json_encode( $item, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . '</script>' . "\n";
    }
}, 5 );
```

---

## 4. Accessible FAQ Accordion + Paired `FAQPage` JSON-LD (`template-parts/ui/faq-accordion.php`)

To prevent schema drift, render both the accessible FAQ `<details>`/`<button>` accordion and the `FAQPage` JSON-LD from the exact same PHP array:

```php
function beeclue_render_faq_section( array $faqs, $heading = 'Frequently Asked Questions' ) {
    if ( empty( $faqs ) ) return;

    $faq_schema = [
        '@context'   => 'https://schema.org',
        '@type'      => 'FAQPage',
        'mainEntity' => array_map( function( $item ) {
            return [
                '@type'          => 'Question',
                'name'           => wp_strip_all_tags( $item['question'] ),
                'acceptedAnswer' => [
                    '@type' => 'Answer',
                    'text'  => wp_strip_all_tags( $item['answer'] ),
                ],
            ];
        }, $faqs ),
    ];
    ?>
    <section class="beeclue-faq-section" aria-label="<?php echo esc_attr( $heading ); ?>">
        <h2><?php echo esc_html( $heading ); ?></h2>
        <div class="faq-accordion-list">
            <?php foreach ( $faqs as $idx => $item ) : ?>
                <details class="faq-item" <?php echo $idx === 0 ? 'open' : ''; ?>>
                    <summary class="faq-question"><?php echo esc_html( $item['question'] ); ?></summary>
                    <div class="faq-answer"><?php echo wp_kses_post( wpautop( $item['answer'] ) ); ?></div>
                </details>
            <?php endforeach; ?>
        </div>
        <script type="application/ld+json"><?php echo wp_json_encode( $faq_schema, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ); ?></script>
    </section>
    <?php
}
```

---

## 5. Automated SEO Verification Gate

After activating the theme and seeding pages/products via WP-CLI, run the automated SEO audit across Home, Shop, Product, FAQ, and Blog URLs:

```bash
SITE_URL=$(wp option get home --path=/path/to/site)
python3 scripts/audit-seo.py --url "$SITE_URL/" "$SITE_URL/shop/" "$SITE_URL/faq/"
```

Confirm zero failures for `<title>`, `<meta name="description">`, `<link rel="canonical">`, `og:*`, `twitter:*`, `BreadcrumbList`, and `FAQPage` JSON-LD before capturing `screenshot.png`.
