# Accessibility & WCAG 2.1/2.2 AA Compliance (Elementor + WooCommerce)

Accessibility in Free Elementor + WooCommerce themes is non-negotiable (WCAG 2.1/2.2 AA, ADA Title III, AODA, European Accessibility Act).

---

## 1. The Core WCAG AA Verification Suite

### 1.1 Skip Link, Landmarks & Focus Trap
- Include `<a class="skip-link screen-reader-text" href="#primary">` as the first focusable element in `header.php`.
- Wrap main content in `<main id="primary" role="main">`.
- All modal overlays (AJAX Cart Drawer, Search Overlay, Mobile Nav Drawer) MUST trap `Tab` / `Shift+Tab`, close on `Escape`, and restore focus to the trigger button.

### 1.2 Screen Reader Live Status (`aria-live="polite"`)
```html
<div id="a11y-live-status" class="screen-reader-text" aria-live="polite" aria-atomic="true"></div>
```
Announce cart additions, quantity changes, and free shipping threshold unlocks dynamically.

### 1.3 Physical Touch Targets & Focus Rings
- Minimum **`44x44px`** interactive tap targets on buttons, swatches, quantity steppers, and Elementor controls.
- Explicit `:focus-visible` outlines (`outline: 2px solid var(--color-action-primary); outline-offset: 2px;`)—never strip `outline: none` without a visible replacement.

### 1.4 Contrast Ratios & Reduced Motion
- Body text contrast $\ge 4.5:1$; headings and interactive borders $\ge 3.0:1$.
- Wrap CSS animations and Elementor entrance transitions in `@media (prefers-reduced-motion: reduce)` fallbacks.
