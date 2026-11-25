# High-Converting Commerce Architecture: Cart & Checkout

A luxury WooCommerce store must never rely on WooCommerce's default `/cart/` reload page. The BeeClue theme provides an ultra-fast AJAX slide-out cart drawer with dynamic shipping calculations that functions smoothly alongside Free Elementor pages.

---

## 1. AJAX Cart Drawer Architecture

- **Slide-out Trigger**: Clicking any cart icon in the theme header or within an Elementor custom widget opens the drawer via vanilla JS.
- **Dynamic Updates**: Uses WooCommerce fragment refresh (`wc_fragment_refresh`) and custom `wp_ajax_beeclue_update_cart_quantity` endpoints with CSRF nonces.
- **Free Shipping Threshold Progress Bar**: Calculates remaining spend in real-time and transitions into a celebration state once unlocked.

### JavaScript Shipping Calculation (`assets/js/cart-drawer.js`)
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

## 2. Single Product Page (PDP) Sticky Buy Bar

When users scroll past the native WooCommerce "Add to Cart" button, an accessible floating bar anchors to the bottom of the viewport:
- Displays product thumbnail, title, formatted price, and "Add to Bag" button.
- Synchronizes with variant selections.
- Keyboard accessible with `aria-hidden` attributes.
