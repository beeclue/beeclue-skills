# Elementor Global Kit Token Synchronization

Elementor Free uses an **Active Default Kit** post (stored in `wp_posts` with `post_type=elementor_library` and taxonomy `elementor_library_type=kit`) to manage its global site settings. This reference explains how to synchronize BeeClue's 5-Layer Design Tokens with Elementor's Kit so Elementor's default palette and font selectors mirror the brand contract.

---

## 1. Locating the Active Kit Post ID

```php
$kit_id = get_option( 'elementor_active_kit' );
if ( ! $kit_id ) {
    // Fallback: search for existing kit or create one
    $kits = get_posts( [
        'post_type'      => 'elementor_library',
        'meta_key'       => '_elementor_template_type',
        'meta_value'     => 'kit',
        'posts_per_page' => 1,
        'post_status'    => 'publish',
    ] );
    $kit_id = ! empty( $kits ) ? $kits[0]->ID : 0;
}
```

---

## 2. Syncing Global Colors & Global Typography

When the theme sets up or the Customizer saves, update the kit's `_elementor_page_settings` meta:

```php
function beeclue_sync_brand_tokens_to_elementor_kit( $brand_tokens ) {
    $kit_id = get_option( 'elementor_active_kit' );
    if ( ! $kit_id ) return;

    $settings = get_post_meta( $kit_id, '_elementor_page_settings', true ) ?: [];

    // 1. Sync 4 System Colors
    $settings['system_colors'] = [
        [
            '_id'   => 'primary',
            'title' => esc_html__( 'Primary (Action)', 'beeclue' ),
            'color' => $brand_tokens['color_action_primary'] ?? '#1B1816',
        ],
        [
            '_id'   => 'secondary',
            'title' => esc_html__( 'Secondary (Muted)', 'beeclue' ),
            'color' => $brand_tokens['color_text_muted'] ?? '#736B63',
        ],
        [
            '_id'   => 'text',
            'title' => esc_html__( 'Body Text', 'beeclue' ),
            'color' => $brand_tokens['color_text_primary'] ?? '#1B1816',
        ],
        [
            '_id'   => 'accent',
            'title' => esc_html__( 'Brand Accent', 'beeclue' ),
            'color' => $brand_tokens['color_accent'] ?? '#C8602A',
        ],
    ];

    // 2. Custom Palette Extension
    $settings['custom_colors'] = [
        [
            '_id'   => 'beeclue_canvas',
            'title' => esc_html__( 'Canvas Neutral', 'beeclue' ),
            'color' => $brand_tokens['color_bg_canvas'] ?? '#F7F4EF',
        ],
        [
            '_id'   => 'beeclue_border',
            'title' => esc_html__( 'Subtle Border', 'beeclue' ),
            'color' => $brand_tokens['color_border'] ?? 'rgba(27, 24, 22, 0.12)',
        ],
    ];

    // 3. Sync Typography
    $settings['system_typography'] = [
        [
            '_id'                    => 'primary',
            'title'                  => esc_html__( 'Primary Heading', 'beeclue' ),
            'typography_font_family' => $brand_tokens['font_heading'] ?? 'Cormorant Garamond',
            'typography_font_weight' => '400',
        ],
        [
            '_id'                    => 'secondary',
            'title'                  => esc_html__( 'Secondary Subheading', 'beeclue' ),
            'typography_font_family' => $brand_tokens['font_heading'] ?? 'Cormorant Garamond',
            'typography_font_weight' => '500',
        ],
        [
            '_id'                    => 'text',
            'title'                  => esc_html__( 'Body Text', 'beeclue' ),
            'typography_font_family' => $brand_tokens['font_body'] ?? 'Plus Jakarta Sans',
            'typography_font_weight' => '400',
        ],
        [
            '_id'                    => 'accent',
            'title'                  => esc_html__( 'Accent & Eyebrow', 'beeclue' ),
            'typography_font_family' => $brand_tokens['font_body'] ?? 'Plus Jakarta Sans',
            'typography_font_weight' => '600',
            'typography_text_transform' => 'uppercase',
        ],
    ];

    // 4. Set Container Layout Defaults (1200px Max Width)
    $settings['container_width'] = [
        'unit' => 'px',
        'size' => 1240,
    ];

    update_post_meta( $kit_id, '_elementor_page_settings', $settings );

    // Clear Elementor CSS cache so styles recompile
    if ( class_exists( '\Elementor\Plugin' ) ) {
        \Elementor\Plugin::$instance->files_manager->clear_cache();
    }
}
```

This guarantees that any Elementor heading or text widget added by the client defaults to the exact brand typography and color palette without configuration mistakes.
