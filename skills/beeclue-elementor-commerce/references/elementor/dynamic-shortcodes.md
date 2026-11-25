# Dynamic WooCommerce Shortcodes: "Dynamic Tags" Without Elementor Pro

Elementor Pro charges a recurring annual subscription for "Dynamic Tags" (the ability to insert live product titles, prices, stock statuses, or custom metadata into arbitrary headings, buttons, and text fields).

The BeeClue theme provides a dedicated PHP shortcode engine (`inc/elementor/class-dynamic-shortcodes.php`) that allows clients to use dynamic WooCommerce data directly inside Free Elementor widgets for \$0.

---

## 1. Available Shortcode Index

| Shortcode | Parameters | Output Example | Description |
| :--- | :--- | :--- | :--- |
| `[beeclue_product_title]` | `id=""` (optional) | *Chronograph No. 01* | Outputs the current (or specified) product title. |
| `[beeclue_product_price]` | `id=""`, `type="formatted\|regular\|sale"` | *\$1,250.00* | Outputs dynamic formatted price with currency symbol. |
| `[beeclue_product_add_to_cart]` | `id=""`, `text="Add to Bag"` | `<button class="btn btn-primary ...">` | Renders an accessible AJAX add-to-cart button. |
| `[beeclue_stock_status]` | `id=""` | `<span class="badge-stock in-stock">In Stock</span>` | Real-time stock status badge (In Stock, Low Stock, Backorder). |
| `[beeclue_product_sku]` | `id=""` | *SKU: CHR-01-TITANIUM* | Outputs product SKU. |
| `[beeclue_free_shipping_remaining]` | `threshold="75"` | *\$24.50* | Real-time remaining spend to unlock free shipping. |
| `[beeclue_product_meta]` | `key="material"`, `id=""` | *Grade 5 Titanium* | Outputs arbitrary custom field / post meta. |

---

## 2. Server-Side Implementation (`inc/elementor/class-dynamic-shortcodes.php`)

```php
namespace Beeclue\Elementor;

if ( ! defined( 'ABSPATH' ) ) exit;

class Dynamic_Shortcodes {

    public static function init() {
        add_shortcode( 'beeclue_product_title', [ __CLASS__, 'render_title' ] );
        add_shortcode( 'beeclue_product_price', [ __CLASS__, 'render_price' ] );
        add_shortcode( 'beeclue_product_add_to_cart', [ __CLASS__, 'render_add_to_cart' ] );
        add_shortcode( 'beeclue_stock_status', [ __CLASS__, 'render_stock_status' ] );
        add_shortcode( 'beeclue_product_sku', [ __CLASS__, 'render_sku' ] );
        add_shortcode( 'beeclue_free_shipping_remaining', [ __CLASS__, 'render_shipping_remaining' ] );
        add_shortcode( 'beeclue_product_meta', [ __CLASS__, 'render_meta' ] );
    }

    private static function get_product( $atts ) {
        $id = ! empty( $atts['id'] ) ? absint( $atts['id'] ) : get_the_ID();
        return function_exists( 'wc_get_product' ) ? wc_get_product( $id ) : false;
    }

    public static function render_title( $atts ) {
        $product = self::get_product( $atts );
        return $product ? esc_html( $product->get_name() ) : '';
    }

    public static function render_price( $atts ) {
        $product = self::get_product( $atts );
        if ( ! $product ) return '';
        $type = $atts['type'] ?? 'formatted';
        if ( $type === 'regular' ) return wc_price( $product->get_regular_price() );
        if ( $type === 'sale' && $product->is_on_sale() ) return wc_price( $product->get_sale_price() );
        return $product->get_price_html();
    }

    public static function render_add_to_cart( $atts ) {
        $product = self::get_product( $atts );
        if ( ! $product || ! $product->is_purchasable() ) return '';
        $text = ! empty( $atts['text'] ) ? esc_html( $atts['text'] ) : esc_html__( 'Add to Bag', 'beeclue' );
        return sprintf(
            '<a href="%s" data-quantity="1" class="btn btn-primary add_to_cart_button ajax_add_to_cart" data-product_id="%d" data-product_sku="%s" aria-label="%s">%s</a>',
            esc_url( $product->add_to_cart_url() ),
            esc_attr( $product->get_id() ),
            esc_attr( $product->get_sku() ),
            esc_attr( sprintf( __( 'Add %s to your bag', 'beeclue' ), $product->get_name() ) ),
            $text
        );
    }

    public static function render_stock_status( $atts ) {
        $product = self::get_product( $atts );
        if ( ! $product ) return '';
        if ( ! $product->is_in_stock() ) {
            return '<span class="badge badge-stock out-of-stock">' . esc_html__( 'Out of Stock', 'beeclue' ) . '</span>';
        }
        $stock = $product->get_stock_quantity();
        if ( $stock && $stock <= 5 ) {
            return sprintf( '<span class="badge badge-stock low-stock">' . esc_html__( 'Only %d left', 'beeclue' ) . '</span>', $stock );
        }
        return '<span class="badge badge-stock in-stock">' . esc_html__( 'In Stock', 'beeclue' ) . '</span>';
    }

    public static function render_sku( $atts ) {
        $product = self::get_product( $atts );
        return ( $product && $product->get_sku() ) ? esc_html( $product->get_sku() ) : '';
    }

    public static function render_shipping_remaining( $atts ) {
        $threshold = ! empty( $atts['threshold'] ) ? floatval( $atts['threshold'] ) : 75.0;
        $subtotal  = ( function_exists( 'WC' ) && WC()->cart ) ? WC()->cart->get_subtotal() : 0.0;
        $remaining = max( 0.0, $threshold - $subtotal );
        return wc_price( $remaining );
    }

    public static function render_meta( $atts ) {
        $key = ! empty( $atts['key'] ) ? sanitize_key( $atts['key'] ) : '';
        if ( empty( $key ) ) return '';
        $id = ! empty( $atts['id'] ) ? absint( $atts['id'] ) : get_the_ID();
        $val = get_post_meta( $id, $key, true );
        return is_string( $val ) ? esc_html( $val ) : '';
    }
}
Dynamic_Shortcodes::init();
```

---

## 3. How to Use in the Free Elementor Editor

1. Open any page in Free Elementor.
2. Drag a standard **Heading** widget into the canvas.
3. In the Title text field, enter: `[beeclue_product_title id="42"]`.
4. In an adjacent **Text Editor** widget, enter: `Starting at [beeclue_product_price id="42"] • [beeclue_stock_status id="42"]`.
5. On render, WordPress seamlessly replaces the shortcodes with live, cached WooCommerce data.
