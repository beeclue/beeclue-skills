# Free Elementor Architecture: Building Custom WordPress & WooCommerce Themes

This guide details how to build state-of-the-art custom WordPress and WooCommerce themes using **100% Free Elementor** (no Elementor Pro license required).

---

## 1. Why Free Elementor + Custom Theme Outperforms Elementor Pro

| Dimension | Elementor Pro Theme Builder | BeeClue Custom Theme + Free Elementor |
| :--- | :--- | :--- |
| **Annual Cost** | \$59 – \$399 / year per site recurring | **\$0 (Free Elementor core only)** |
| **Asset Overhead** | Heavy Pro scripts (`theme-builder.js`, pro forms, popups) | **Ultra-lean vanilla JS + CSS tokens (90+ CWV)** |
| **WooCommerce UX** | Generic WooCommerce widgets with bulky wrappers | **Bespoke AJAX cart drawer, sticky PDP bar, swatches** |
| **Design Integrity** | Clients easily break typography & spacing | **Locked-in 5-layer design tokens synced with Kit** |
| **Customizer Control** | Scattered across Elementor settings & WP Admin | **Centralized Customizer toggles + Elementor flexibility** |

---

## 2. Core Theme Setup & Free Elementor Compatibility

### 2.1 Theme Support Declaration (`functions.php`)

To ensure Elementor recognizes the theme and provides clean full-width canvas and full-width container options without layout collisions, add:

```php
function beeclue_elementor_theme_setup() {
    // 1. Declare Elementor support
    add_theme_support( 'elementor' );

    // 2. Add support for selective refresh in customizer
    add_theme_support( 'customize-selective-refresh-widgets' );

    // 3. Register theme locations
    register_nav_menus( [
        'primary' => esc_html__( 'Primary Header Menu', 'beeclue' ),
        'footer'  => esc_html__( 'Footer Menu', 'beeclue' ),
    ] );
}
add_action( 'after_setup_theme', 'beeclue_elementor_theme_setup' );
```

### 2.2 Content Template (`page.php` & `template-elementor.php`)

When Elementor edits a page, it renders inside `the_content()`. The theme must provide an unconstrained wrapper for Elementor without adding arbitrary margins or padding:

```php
<?php
/**
 * Template Name: Elementor Full Width Canvas
 * Description: Clean wrapper for Elementor pages with theme header and footer.
 */
get_header(); ?>

<main id="primary" class="site-main site-main-elementor" role="main">
    <?php
    while ( have_posts() ) :
        the_post();
        the_content();
    endwhile;
    ?>
</main>

<?php get_footer(); ?>
```

CSS reset for the Elementor container (`style.css`):
```css
.site-main-elementor {
    width: 100%;
    margin: 0;
    padding: 0;
}
.site-main-elementor .elementor-section-wrap,
.site-main-elementor > .elementor {
    width: 100%;
}
```

---

## 3. Header & Footer Replacement Without Elementor Pro

Elementor Pro charges for its "Theme Builder" (Header/Footer Builder). In a BeeClue theme, we provide:
1. A **default high-performance theme header/footer** with dynamic menus, search overlay, and cart drawer.
2. A **Customizer setting** that allows the client to swap the theme header or footer for any saved Elementor section template from the Elementor Library, completely free!

### 3.1 Customizer Settings (`inc/customizer-elementor.php`)
```php
function beeclue_elementor_customizer_register( $wp_customize ) {
    $wp_customize->add_section( 'beeclue_elementor_templates', [
        'title'    => esc_html__( 'Elementor Header & Footer', 'beeclue' ),
        'priority' => 30,
    ] );

    // Fetch saved Elementor sections
    $options = [ '0' => esc_html__( 'Default Theme Header', 'beeclue' ) ];
    $templates = get_posts( [
        'post_type'      => 'elementor_library',
        'posts_per_page' => -1,
        'post_status'    => 'publish',
    ] );
    if ( $templates ) {
        foreach ( $templates as $t ) {
            $options[ $t->ID ] = esc_html( $t->post_title );
        }
    }

    // Header Template Setting
    $wp_customize->add_setting( 'beeclue_elementor_header_template', [
        'default'           => '0',
        'sanitize_callback' => 'absint',
    ] );
    $wp_customize->add_control( 'beeclue_elementor_header_template', [
        'label'       => esc_html__( 'Select Elementor Header Template', 'beeclue' ),
        'description' => esc_html__( 'Select a saved Elementor Section to replace the default theme header.', 'beeclue' ),
        'section'     => 'beeclue_elementor_templates',
        'type'        => 'select',
        'choices'     => $options,
    ] );

    // Footer Template Setting
    $wp_customize->add_setting( 'beeclue_elementor_footer_template', [
        'default'           => '0',
        'sanitize_callback' => 'absint',
    ] );
    $wp_customize->add_control( 'beeclue_elementor_footer_template', [
        'label'       => esc_html__( 'Select Elementor Footer Template', 'beeclue' ),
        'section'     => 'beeclue_elementor_templates',
        'type'        => 'select',
        'choices'     => $options,
    ] );
}
add_action( 'customize_register', 'beeclue_elementor_customizer_register' );
```

### 3.2 Dynamic Template Rendering in `header.php` and `footer.php`
```php
// In header.php
$custom_header_id = get_theme_mod( 'beeclue_elementor_header_template', 0 );

if ( ! empty( $custom_header_id ) && class_exists( '\Elementor\Plugin' ) ) {
    echo '<header id="masthead" class="site-header-elementor" role="banner">';
    echo \Elementor\Plugin::instance()->frontend->get_builder_content_for_display( $custom_header_id );
    echo '</header>';
} else {
    // Render default luxury theme header
    get_template_part( 'template-parts/header/nav-desktop' );
}
```

This achieves 100% of Elementor Pro's Header & Footer Builder without spending a cent on Pro or adding third-party plugin dependencies!

---

## 4. Custom Plugin Naming & Attribution Standard

If any custom Elementor widgets, Custom Post Types, or WooCommerce extensions are packaged as a standalone WordPress plugin (`wp-content/plugins/beeclue-{plugin-slug}/`) or Must-Use plugin (`wp-content/mu-plugins/beeclue-{plugin-slug}.php`), the plugin header MUST obey:
- **Plugin Name**: Starts with `"Beeclue "` followed by the plugin name (e.g., `Beeclue Elementor Commerce Widgets`).
- **Description**: Explicitly states `"Created by Beeclue."`.
- **Author & Author URI**: `Author: Beeclue` and `Author URI: https://beeclue.com`.

```php
<?php
/**
 * Plugin Name: Beeclue {Plugin Name}
 * Plugin URI:  https://beeclue.com
 * Description: {Summary of custom functionality}. Created by Beeclue.
 * Version:     1.0.0
 * Author:      Beeclue
 * Author URI:  https://beeclue.com
 * Text Domain: beeclue-{plugin-slug}
 */
```
