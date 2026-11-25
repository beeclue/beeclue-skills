# Custom Elementor Widget Engineering (Free Elementor API)

Free Elementor includes a complete, fully featured PHP API for registering custom widgets. This guide details how to develop custom widgets that bring the high-converting luxury components from BeeClue directly into the Elementor drag-and-drop editor.

---

## 1. Widget Registration Lifecycle

Hook into `elementor/widgets/register` (Elementor 3.5+) to register all custom widgets.

### 1.1 Category & Manager Setup (`inc/elementor/class-elementor-widgets.php`)
```php
namespace Beeclue\Elementor;

if ( ! defined( 'ABSPATH' ) ) exit;

class Widget_Manager {

    public static function init() {
        add_action( 'elementor/elements/categories_registered', [ __CLASS__, 'register_categories' ] );
        add_action( 'elementor/widgets/register', [ __CLASS__, 'register_widgets' ] );
    }

    public static function register_categories( $elements_manager ) {
        $elements_manager->add_category(
            'beeclue-commerce',
            [
                'title' => esc_html__( 'BeeClue Commerce Luxury', 'beeclue' ),
                'icon'  => 'fa fa-diamond',
            ]
        );
    }

    public static function register_widgets( $widgets_manager ) {
        require_once __DIR__ . '/widgets/class-widget-hero-split.php';
        require_once __DIR__ . '/widgets/class-widget-shipping-meter.php';
        require_once __DIR__ . '/widgets/class-widget-product-grid.php';
        require_once __DIR__ . '/widgets/class-widget-brand-story.php';
        require_once __DIR__ . '/widgets/class-widget-trust-marquee.php';

        $widgets_manager->register( new Widgets\Hero_Split_Widget() );
        $widgets_manager->register( new Widgets\Shipping_Meter_Widget() );
        $widgets_manager->register( new Widgets\Product_Grid_Widget() );
        $widgets_manager->register( new Widgets\Brand_Story_Widget() );
        $widgets_manager->register( new Widgets\Trust_Marquee_Widget() );
    }
}
Widget_Manager::init();
```

---

## 2. Widget Implementation Blueprint: Free Shipping Progress Meter

Here is the exact structure for an Elementor widget extending `\Elementor\Widget_Base`:

```php
namespace Beeclue\Elementor\Widgets;

use Elementor\Widget_Base;
use Elementor\Controls_Manager;

class Shipping_Meter_Widget extends Widget_Base {

    public function get_name() {
        return 'beeclue_shipping_meter';
    }

    public function get_title() {
        return esc_html__( 'Free Shipping Meter', 'beeclue' );
    }

    public function get_icon() {
        return 'eicon-cart-light';
    }

    public function get_categories() {
        return [ 'beeclue-commerce' ];
    }

    public function get_keywords() {
        return [ 'shipping', 'threshold', 'cart', 'conversion', 'beeclue', 'ecommerce' ];
    }

    protected function register_controls() {
        // CONTENT SECTION
        $this->start_controls_section(
            'content_section',
            [
                'label' => esc_html__( 'Threshold Settings', 'beeclue' ),
                'tab'   => Controls_Manager::TAB_CONTENT,
            ]
        );

        $this->add_control(
            'threshold_amount',
            [
                'label'       => esc_html__( 'Free Shipping Threshold ($)', 'beeclue' ),
                'type'        => Controls_Manager::NUMBER,
                'min'         => 0,
                'step'        => 5,
                'default'     => 75,
                'description' => esc_html__( 'Amount required for customer to unlock free shipping.', 'beeclue' ),
            ]
        );

        $this->add_control(
            'celebration_message',
            [
                'label'   => esc_html__( 'Celebration Message', 'beeclue' ),
                'type'    => Controls_Manager::TEXT,
                'default' => esc_html__( '🎉 Unlocked! You have earned Free Shipping!', 'beeclue' ),
            ]
        );

        $this->end_controls_section();

        // STYLE SECTION
        $this->start_controls_section(
            'style_section',
            [
                'label' => esc_html__( 'Visual Appearance', 'beeclue' ),
                'tab'   => Controls_Manager::TAB_STYLE,
            ]
        );

        $this->add_control(
            'meter_color',
            [
                'label'     => esc_html__( 'Progress Bar Color', 'beeclue' ),
                'type'      => Controls_Manager::COLOR,
                'selectors' => [
                    '{{WRAPPER}} .shipping-progress-fill' => 'background-color: {{VALUE}};',
                ],
            ]
        );

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $threshold = absint( $settings['threshold_amount'] );
        $subtotal  = ( function_exists( 'WC' ) && WC()->cart ) ? WC()->cart->get_subtotal() : 0;
        $remaining = max( 0, $threshold - $subtotal );
        $percent   = $threshold > 0 ? min( 100, round( ( $subtotal / $threshold ) * 100 ) ) : 100;
        $unlocked  = $remaining <= 0;
        ?>
        <div class="beeclue-shipping-meter-widget <?php echo $unlocked ? 'is-unlocked' : ''; ?>" data-threshold="<?php echo esc_attr( $threshold ); ?>">
            <p class="shipping-meter-text">
                <?php if ( $unlocked ) : ?>
                    <?php echo esc_html( $settings['celebration_message'] ); ?>
                <?php else : ?>
                    <?php printf( esc_html__( 'Add %s more to qualify for Free Shipping', 'beeclue' ), wc_price( $remaining ) ); ?>
                <?php endif; ?>
            </p>
            <div class="shipping-progress-track" role="progressbar" aria-valuenow="<?php echo esc_attr( $percent ); ?>" aria-valuemin="0" aria-valuemax="100">
                <div class="shipping-progress-fill" style="width: <?php echo esc_attr( $percent ); ?>%;"></div>
            </div>
        </div>
        <?php
    }
}
```

---

## 3. Best Practices for BeeClue Custom Elementor Widgets

1. **Leverage Theme CSS Variables**: In `selectors`, bind defaults to theme CSS variables (e.g. `var(--color-action-primary)` and `var(--primitive-font-heading)`) so widgets inherit the Brand DNA by default without requiring manual styling.
2. **Accessible Markup**: Always include `role="progressbar"`, `aria-valuenow`, and semantic heading tags (`<h2>`, `<h3>`).
3. **Responsive Controls**: Use `add_responsive_control()` for typography sizes, padding, and column counts to give users mobile/tablet/desktop granular control.
