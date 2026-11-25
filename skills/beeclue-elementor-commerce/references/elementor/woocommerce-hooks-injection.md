# WooCommerce Hook Injection: Custom Sections Without Elementor Pro

Elementor Pro charges for the "WooCommerce Builder" to customize Single Product pages (PDP) and Shop Catalog Archives. 

The BeeClue theme provides native **Elementor Hook Ingestion** via `inc/elementor/class-woocommerce-hooks.php`. This allows store owners to build visual sections in Free Elementor and inject them seamlessly into WooCommerce templates via native action hooks and the WordPress Customizer.

---

## 1. Supported Injection Locations

```
┌────────────────────────────────────────────────────────┐
│ SHOP ARCHIVE PAGE                                      │
├────────────────────────────────────────────────────────┤
│ [Top Banner Section]        (woocommerce_before_shop_loop)
│ Product Catalog Grid Loop   (Standard WooCommerce Loop)│
│ [Bottom Editorial Banner]   (woocommerce_after_shop_loop)
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│ SINGLE PRODUCT PAGE (PDP)                              │
├────────────────────────────────────────────────────────┤
│ Gallery + Primary Add-to-Bag Summary                   │
│ [Custom Narrative Story Tab] (woocommerce_product_tabs)│
│ [Above-Related Banner]      (woocommerce_after_single_product_summary)
│ Related Products Grid                                  │
└────────────────────────────────────────────────────────┘
```

---

## 2. Customizer Controls (`inc/customizer-elementor-hooks.php`)

```php
function beeclue_register_elementor_hook_controls( $wp_customize ) {
    $wp_customize->add_section( 'beeclue_elementor_hooks', [
        'title'       => esc_html__( 'WooCommerce Elementor Sections', 'beeclue' ),
        'description' => esc_html__( 'Inject saved Elementor sections into WooCommerce templates without Elementor Pro.', 'beeclue' ),
        'priority'    => 35,
    ] );

    // Fetch saved Elementor sections
    $options = [ '0' => esc_html__( '— None (Disabled) —', 'beeclue' ) ];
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

    // 1. Shop Top Banner
    $wp_customize->add_setting( 'beeclue_shop_top_section', [ 'default' => '0', 'sanitize_callback' => 'absint' ] );
    $wp_customize->add_control( 'beeclue_shop_top_section', [
        'label'       => esc_html__( 'Shop Archive: Top Story Banner', 'beeclue' ),
        'section'     => 'beeclue_elementor_hooks',
        'type'        => 'select',
        'choices'     => $options,
    ] );

    // 2. Shop Bottom Banner
    $wp_customize->add_setting( 'beeclue_shop_bottom_section', [ 'default' => '0', 'sanitize_callback' => 'absint' ] );
    $wp_customize->add_control( 'beeclue_shop_bottom_section', [
        'label'       => esc_html__( 'Shop Archive: Bottom Editorial Banner', 'beeclue' ),
        'section'     => 'beeclue_elementor_hooks',
        'type'        => 'select',
        'choices'     => $options,
    ] );

    // 3. Single Product: Brand Story Tab
    $wp_customize->add_setting( 'beeclue_pdp_story_tab_section', [ 'default' => '0', 'sanitize_callback' => 'absint' ] );
    $wp_customize->add_control( 'beeclue_pdp_story_tab_section', [
        'label'       => esc_html__( 'Single Product: Narrative Tab Section', 'beeclue' ),
        'description' => esc_html__( 'Adds a custom "Brand Story" tab to all single product pages powered by this Elementor section.', 'beeclue' ),
        'section'     => 'beeclue_elementor_hooks',
        'type'        => 'select',
        'choices'     => $options,
    ] );

    // 4. Single Product: Above Related Products Banner
    $wp_customize->add_setting( 'beeclue_pdp_above_related_section', [ 'default' => '0', 'sanitize_callback' => 'absint' ] );
    $wp_customize->add_control( 'beeclue_pdp_above_related_section', [
        'label'       => esc_html__( 'Single Product: Above Related Banner', 'beeclue' ),
        'section'     => 'beeclue_elementor_hooks',
        'type'        => 'select',
        'choices'     => $options,
    ] );
}
add_action( 'customize_register', 'beeclue_register_elementor_hook_controls' );
```

---

## 3. Hook Ingestion Engine (`inc/elementor/class-woocommerce-hooks.php`)

```php
namespace Beeclue\Elementor;

if ( ! defined( 'ABSPATH' ) ) exit;

class WooCommerce_Hooks {

    public static function init() {
        // Shop Archive Hooks
        add_action( 'woocommerce_before_shop_loop', [ __CLASS__, 'render_shop_top' ], 5 );
        add_action( 'woocommerce_after_shop_loop', [ __CLASS__, 'render_shop_bottom' ], 25 );

        // Single Product Hooks
        add_filter( 'woocommerce_product_tabs', [ __CLASS__, 'inject_product_story_tab' ] );
        add_action( 'woocommerce_after_single_product_summary', [ __CLASS__, 'render_pdp_above_related' ], 15 );
    }

    private static function render_template( $template_id ) {
        if ( ! empty( $template_id ) && class_exists( '\Elementor\Plugin' ) ) {
            echo '<div class="beeclue-injected-elementor-section beeclue-section-' . esc_attr( $template_id ) . '">';
            echo \Elementor\Plugin::instance()->frontend->get_builder_content_for_display( $template_id );
            echo '</div>';
        }
    }

    public static function render_shop_top() {
        if ( is_shop() || is_product_category() ) {
            $template_id = get_theme_mod( 'beeclue_shop_top_section', 0 );
            self::render_template( $template_id );
        }
    }

    public static function render_shop_bottom() {
        if ( is_shop() || is_product_category() ) {
            $template_id = get_theme_mod( 'beeclue_shop_bottom_section', 0 );
            self::render_template( $template_id );
        }
    }

    public static function inject_product_story_tab( $tabs ) {
        $template_id = get_theme_mod( 'beeclue_pdp_story_tab_section', 0 );
        if ( ! empty( $template_id ) ) {
            $tabs['beeclue_story_tab'] = [
                'title'    => esc_html__( 'Provenance & Craft', 'beeclue' ),
                'priority' => 20,
                'callback' => function() use ( $template_id ) {
                    self::render_template( $template_id );
                },
            ];
        }
        return $tabs;
    }

    public static function render_pdp_above_related() {
        $template_id = get_theme_mod( 'beeclue_pdp_above_related_section', 0 );
        self::render_template( $template_id );
    }
}
WooCommerce_Hooks::init();
```
