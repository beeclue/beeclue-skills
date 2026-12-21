# Accessibility & Global Privacy/Legal Compliance (WCAG, ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

Every website, storefront, and funnel built or audited with BeeClue skills must be compliant by design across global accessibility and data-protection laws.

---

## 1. Accessibility Laws (WCAG 2.1 / 2.2 AA, ADA Title III, AODA, European Accessibility Act)

| Requirement | Technical Standard |
| :--- | :--- |
| **Document Language** | `<html lang="en">` (or active locale) explicitly set on every page (WCAG 3.1.1). |
| **Skip Navigation & Landmarks** | First focusable element is `<a class="skip-link" href="#main">Skip to content</a>`; wrap primary content in `<main id="main">` (WCAG 2.4.1 / 1.3.1). |
| **Contrast & Motion** | Body text $\ge 4.5:1$, large text/UI borders $\ge 3.0:1$; `@media (prefers-reduced-motion: reduce)` disables non-essential animation (WCAG 1.4.3 / 2.3.3). |
| **Keyboard Focus & Traps** | Visible `:focus-visible` outlines (`outline: 2px solid ...`) on all interactive controls; `Tab`/`Shift+Tab`/`Escape` focus trap in modals & drawers (WCAG 2.1.2 / 2.4.7). |
| **Touch Targets** | Interactive controls $\ge 44 \times 44\text{px}$ (minimum 24px CSS px for WCAG 2.2 AA Target Size). |
| **Forms, Labels & Errors** | Every `<input>`, `<select>`, `<textarea>` has a programmatic `<label for="...">` or `aria-label`; errors bind via `aria-describedby` + `aria-live="polite"` (WCAG 3.3.1 / 3.3.2 / 4.1.2). |
| **Images & Media** | Informative images carry descriptive `alt`; purely decorative SVGs/images carry `aria-hidden="true"` or `alt=""` (WCAG 1.1.1). |
| **Accessibility Statement** | Dedicated `/accessibility` route linked in footer stating WCAG 2.1/2.2 AA target, known limitations, and a contact channel for accommodation requests (ADA / AODA / EAA). |

---

## 2. Privacy & Anti-Spam Laws Matrix

### 2.1 GDPR & ePrivacy Directive (EU / UK)
1. **Prior Opt-In Consent for Non-Essential Scripts**: Analytics (GA4, Clarity, Hotjar) and ad pixels (Meta, LinkedIn, TikTok) MUST NOT execute on page load before explicit consent (`type="text/plain" data-category="analytics"` or Consent Mode v2 denied by default).
2. **Equal-Prominence Cookie Banner**: `Reject All`, `Accept All`, and `Manage Preferences` buttons must have equal visual hierarchy—never hide "Reject" behind multi-click dark patterns.
3. **Self-Hosted Fonts (Zero CDN IP Leakage)**: Host WOFF2 fonts locally rather than pinging `fonts.googleapis.com` without consent.
4. **Unchecked Consent Checkboxes**: Forms collecting personal data or marketing opt-in must never use pre-checked `<input type="checkbox" checked>`.
5. **Data Subject Rights**: `/privacy` page must explain lawful basis, retention periods, third-party processors, and how users exercise access, rectification, portability, and erasure rights.

### 2.2 PIPEDA & Quebec Law 25 (Canada) + CASL
1. **Meaningful Consent & Purpose Notice**: Every lead, checkout, or newsletter form must state *why* data is collected right next to the form and link to `/privacy`.
2. **Privacy Officer Contact (PIPEDA / Law 25)**: `/privacy` must list the title/name and direct contact email of the organization's Privacy Officer / Person in Charge of Personal Information Protection.
3. **CASL Express Opt-In**: Email marketing checkboxes must be unchecked by default, include clear sender identity, and provide one-click unsubscribe on every message.

### 2.3 CCPA / CPRA (California, US)
1. **Notice at Collection & Footer Link**: Provide a `"Your Privacy Choices"` (or `"Do Not Sell or Share My Personal Information"`) footer link opening the preference center.
2. **Global Privacy Control (GPC)**: Respect `navigator.globalPrivacyControl === true` in client JS by automatically opting the visitor out of analytics/advertising sharing without prompting.

```javascript
// Respect CCPA/CPRA Global Privacy Control (GPC) automatically
if (navigator.globalPrivacyControl === true) {
  window.__beeclueConsent = { necessary: true, analytics: false, marketing: false };
}
```

---

## 3. Mandatory Legal Pages & Footer Links

Every flagship website must generate and link in the footer:
- `/privacy` (Privacy Policy covering GDPR, PIPEDA, Law 25, CCPA/CPRA)
- `/terms` (Terms of Service / Terms of Sale)
- `/accessibility` (Accessibility Statement for WCAG 2.1/2.2 AA, ADA, AODA, EAA)
- `#privacy-choices` / Cookie Preferences button (re-opens consent manager)

---

## 4. Automated Compliance Verification Gate

Before certifying any build, run the automated compliance auditor against the rendered HTML or local server URL:

```bash
python3 scripts/audit-compliance.py --url http://localhost:3000 http://localhost:3000/contact
# Or on static HTML output:
python3 scripts/audit-compliance.py --dir ./out
```

Confirm **zero failures** for `<html lang>`, skip links, `<main>` landmarks, image `alt`s, labeled inputs, `:focus-visible` outlines, zero unconsented tracking scripts, zero pre-checked consent checkboxes, and valid legal links.
