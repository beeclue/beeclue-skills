# Accessibility & Global Privacy/Legal Compliance (WCAG, ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

Every WooCommerce storefront built with `beeclue-woocommerce-theme` must comply with global accessibility and data-protection laws out of the box.

---

## 1. Accessibility Laws (WCAG 2.1 / 2.2 AA, ADA Title III, AODA, European Accessibility Act)

- **Document Language & Landmarks**: `language_attributes()` on `<html>`, `<a class="skip-link screen-reader-text" href="#main">` in `header.php`, and `<main id="main" role="main">`.
- **Contrast & Touch Targets**: Body text $\ge 4.5:1$, headings/UI borders $\ge 3.0:1$, minimum `44x44px` interactive tap targets, explicit `:focus-visible` outlines, and `@media (prefers-reduced-motion: reduce)` fallbacks.
- **Checkout & Forms**: All WooCommerce checkout, contact, and newsletter fields must have explicit `<label for="...">`, `aria-describedby` error links, and `aria-live="polite"` announcements.
- **Accessibility Statement**: Create and link `/accessibility/` (`template-accessibility.php`) in the footer detailing WCAG 2.1/2.2 AA conformance and an accommodation contact email (ADA / AODA / EAA).

---

## 2. Privacy & Anti-Spam Laws Matrix (GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

### 2.1 GDPR & ePrivacy Directive (EU / UK)
1. **Consent-Gated Scripts**: Never fire analytics (GA4, Clarity) or ad pixels (Meta, TikTok) before explicit opt-in consent (`type="text/plain" data-category="analytics"` or WP Consent API integration).
2. **Equal-Prominence Cookie Banner**: Provide `Reject All`, `Accept All`, and `Manage Preferences` with equal visual weight.
3. **Self-Hosted Fonts**: Host WOFF2 font files locally in `assets/fonts/` rather than unconsented requests to `fonts.googleapis.com`.
4. **Unchecked Opt-Ins**: Newsletter and checkout marketing checkboxes (`EmailOctopus`, `Mailchimp`, `WooCommerce Checkout`) must NEVER be pre-checked.
5. **Data Subject Rights**: WordPress Privacy Policy page (`/privacy-policy/`) must explain lawful bases, retention, WooCommerce order-data storage, and erasure/export request instructions (`wp-admin > Tools > Export/Erase Personal Data`).

### 2.2 PIPEDA & Quebec Law 25 (Canada) + CASL
1. **Meaningful Consent & Purpose Statement**: State why data is collected directly beneath contact, checkout, and newsletter forms with a link to `/privacy-policy/`.
2. **Privacy Officer Contact**: Include the Privacy Officer title and direct email on `/privacy-policy/`.
3. **CASL Express Opt-In**: Require explicit unchecked opt-in for promotional emails and honor one-click unsubscribe.

### 2.3 CCPA / CPRA (California, US)
1. **Your Privacy Choices**: Add a `"Your Privacy Choices"` footer link opening the consent preference modal.
2. **Global Privacy Control (GPC)**: Respect `navigator.globalPrivacyControl === true` in `assets/js/main.js` by automatically denying non-essential analytics/marketing cookies.

---

## 3. Mandatory Legal Pages (WP-CLI Deployment)

```bash
wp post create --post_type=page --post_title="Privacy Policy" --post_name="privacy-policy" --post_status=publish
wp post create --post_type=page --post_title="Terms of Service" --post_name="terms" --post_status=publish
wp post create --post_type=page --post_title="Accessibility Statement" --post_name="accessibility" --post_status=publish
```

---

## 4. Automated Compliance Verification Gate

```bash
SITE_URL=$(wp option get home --path=/path/to/site)
python3 scripts/audit-compliance.py --url "$SITE_URL/" "$SITE_URL/shop/" "$SITE_URL/checkout/"
```
Confirm **zero failures** across WCAG, unconsented trackers, pre-checked marketing checkboxes, and legal footer links.
