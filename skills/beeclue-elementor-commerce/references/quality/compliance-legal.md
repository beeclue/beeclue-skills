# Accessibility & Global Privacy/Legal Compliance (WCAG, ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

Every Free Elementor + WooCommerce storefront built with `beeclue-elementor-commerce` must comply with global accessibility and data-protection laws without requiring paid compliance plugins.

---

## 1. Accessibility Laws (WCAG 2.1 / 2.2 AA, ADA Title III, AODA, European Accessibility Act)

- **Document Language & Landmarks**: `language_attributes()` on `<html>`, `<a class="skip-link screen-reader-text" href="#primary">` in `header.php`, and `<main id="primary" role="main">`.
- **Elementor Widget & Kit Compliance**: Bind focus outlines (`:focus-visible`), `44x44px` touch targets, `aria-live="polite"` regions, and `prefers-reduced-motion` across all custom `\Elementor\Widget_Base` widgets and seeded `.json` templates.
- **Contrast**: Body text $\ge 4.5:1$, headings/borders $\ge 3.0:1$.
- **Accessibility Statement**: Create and link `/accessibility/` in the footer detailing WCAG 2.1/2.2 AA status and an accommodation contact email (ADA / AODA / EAA).

---

## 2. Privacy & Anti-Spam Laws Matrix (GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

### 2.1 GDPR & ePrivacy Directive (EU / UK)
1. **Local GDPR Font Sovereignty**: Disable Elementor's external Google Fonts CDN ping (`add_filter( 'elementor/frontend/print_google_fonts', '__return_false' )`) and serve local WOFF2 fonts (consult `references/elementor/performance-experiments.md`).
2. **Consent-Gated Scripts**: Analytics/pixel scripts must stay blocked (`type="text/plain" data-category="analytics"`) until explicit opt-in consent, with an equal-prominence `Reject All` / `Accept All` / `Manage Preferences` banner.
3. **Unchecked Opt-Ins**: Never use pre-checked consent or newsletter checkboxes in Elementor forms or WooCommerce checkout.
4. **Data Subject Rights**: `/privacy-policy/` must state lawful basis, WooCommerce retention, and data access/erasure instructions.

### 2.2 PIPEDA & Quebec Law 25 (Canada) + CASL
1. **Purpose Statement at Collection**: Include purpose notice and `/privacy-policy/` link adjacent to every Elementor form, newsletter block, and checkout.
2. **Privacy Officer Contact**: List the Privacy Officer title and direct email on `/privacy-policy/`.
3. **CASL Express Opt-In**: Require unchecked opt-in and one-click unsubscribe on email marketing forms.

### 2.3 CCPA / CPRA (California, US)
1. **Your Privacy Choices**: Include a `"Your Privacy Choices"` link in the footer (both default theme footer and Elementor footer templates).
2. **Global Privacy Control (GPC)**: Respect `navigator.globalPrivacyControl === true` in client JS to auto-disable non-essential tracking.

---

## 3. Mandatory Legal Pages & Automated Compliance Audit

```bash
wp post create --post_type=page --post_title="Privacy Policy" --post_name="privacy-policy" --post_status=publish --path=/path/to/site
wp post create --post_type=page --post_title="Terms of Service" --post_name="terms" --post_status=publish --path=/path/to/site
wp post create --post_type=page --post_title="Accessibility Statement" --post_name="accessibility" --post_status=publish --path=/path/to/site

SITE_URL=$(wp option get home --path=/path/to/site)
python3 scripts/audit-compliance.py --url "$SITE_URL/" "$SITE_URL/shop/" "$SITE_URL/contact/"
```
Confirm **zero failures** before capturing `screenshot.png`.
