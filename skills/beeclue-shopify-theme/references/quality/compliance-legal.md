# Accessibility & Global Privacy/Legal Compliance (WCAG, ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

Every Shopify Online Store 2.0 storefront built with `beeclue-shopify-theme` must comply with global accessibility and privacy regulations.

---

## 1. Accessibility Laws (WCAG 2.1 / 2.2 AA, ADA Title III, AODA, European Accessibility Act)

- **Document Language & Landmarks**: `<html lang="{{ request.locale.iso_code }}">`, `<a class="skip-to-content-link" href="#MainContent">`, and `<main id="MainContent" role="main">` in `layout/theme.liquid`.
- **Keyboard & Screen Readers**: Focus traps in `cart-drawer.liquid` and predictive search overlays, `aria-live="polite"` announcements, explicit `:focus-visible` outlines, and `@media (prefers-reduced-motion: reduce)` fallbacks.
- **Touch Targets & Contrast**: Minimum `24px–44px` interactive tap targets; body text $\ge 4.5:1$, headings/borders $\ge 3.0:1$.
- **Accessibility Statement**: Link `/pages/accessibility` in `sections/footer.liquid` stating WCAG 2.1/2.2 AA conformance and an accommodation contact email (ADA / AODA / EAA).

---

## 2. Privacy & Anti-Spam Laws Matrix (GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

### 2.1 Shopify Customer Privacy API & GDPR / ePrivacy
1. **Consent-Gated Custom Scripts**: Custom analytics/pixel scripts in theme files must respect `window.Shopify.customerPrivacy.userCanBeTracked()` and never fire prior to opt-in consent in EU/UK/Canada regions.
2. **Font Privacy**: Use Shopify's `font_picker` (`{{ font | font_face: font_display: 'swap' }}` served from Shopify CDN) rather than unconsented third-party Google Fonts links.
3. **Unchecked Opt-Ins**: Newsletter (`sections/newsletter.liquid`, `sections/footer.liquid`) and customer signup forms must never pre-check marketing consent boxes.

### 2.2 PIPEDA & Quebec Law 25 (Canada) + CASL
1. **Purpose & Privacy Notice**: Display collection purpose and link to `{{ shop.privacy_policy.url }}` directly adjacent to newsletter and contact forms.
2. **Privacy Officer Contact**: Ensure the store's Privacy Policy (`/policies/privacy-policy`) names the Privacy Officer contact email.
3. **CASL Express Opt-In**: Require explicit unchecked opt-in for email marketing.

### 2.3 CCPA / CPRA (California, US)
1. **Your Privacy Choices**: Render Shopify's native Data Sale Opt-Out / `"Your Privacy Choices"` link (`routes.root_url | append: 'pages/your-privacy-choices'` or Shopify Privacy & Compliance policy link) in `sections/footer.liquid`.
2. **Global Privacy Control (GPC)**: Respect `navigator.globalPrivacyControl === true` alongside Shopify's Customer Privacy API.

---

## 3. Mandatory Legal Links in `sections/footer.liquid`

Render Shopify's `shop.policies` loop plus `/pages/accessibility`:
- `shop.privacy_policy`
- `shop.terms_of_service`
- `shop.refund_policy`
- `/pages/accessibility`

---

## 4. Automated Compliance Verification Gate

```bash
python3 scripts/audit-compliance.py --url http://127.0.0.1:9292 http://127.0.0.1:9292/collections/all
```
Confirm **zero failures** alongside `shopify theme check`.
