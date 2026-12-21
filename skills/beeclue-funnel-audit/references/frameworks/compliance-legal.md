# Accessibility & Regulatory Compliance Audit Framework (WCAG, ADA, AODA, EAA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL)

Use this framework during `beeclue-funnel-audit` to evaluate both **conversion friction** and **legal/accessibility exposure** without breaking layout or UX.

---

## 1. Accessibility Laws Audit (WCAG 2.1 / 2.2 AA, ADA Title III, AODA, EAA)

Inspect codebase and rendered DOM for:
1. **Document & Landmarks**: `<html lang="...">`, skip-to-content link, single `<main>` landmark, logical heading hierarchy (`h1` -> `h2` -> `h3` without skips).
2. **Forms & Lead Capture**: Every `<input>`, `<select>`, `<textarea>` has a programmatic `<label>` / `aria-label`, clear inline error text linked via `aria-describedby`, and `aria-live="polite"` status updates.
3. **Keyboard & Focus**: No `outline: none` / `outline: 0` without `:focus-visible` styling; modals/drawers trap focus and close on `Escape`; `prefers-reduced-motion: reduce` respected.
4. **Contrast & Touch Targets**: Body text $\ge 4.5:1$, UI borders/large text $\ge 3.0:1$, mobile touch targets $\ge 44 \times 44\text{px}$.
5. **Accessibility Statement**: `/accessibility` page linked in footer with accommodation contact channel.

---

## 2. Privacy & Anti-Spam Laws Audit

### 2.1 GDPR & ePrivacy (EU / UK)
- Are GA4, Meta Pixel, TikTok, LinkedIn, or Hotjar scripts blocked until opt-in consent?
- Do `Reject All` and `Accept All` have equal prominence (no dark-pattern consent walls or above-the-fold mobile viewport takeover)?
- Are Google Fonts self-hosted rather than leaking visitor IPs to `fonts.googleapis.com`?
- Are all marketing/consent checkboxes unchecked by default?

### 2.2 PIPEDA & Quebec Law 25 (Canada) + CASL
- Does every form state its collection purpose and link to `/privacy`?
- Does `/privacy` identify a Privacy Officer contact email/title and data withdrawal process?
- Do email signup flows satisfy CASL express opt-in (unchecked box, sender identity, unsubscribe notice)?

### 2.3 CCPA / CPRA (California, US)
- Does the footer provide a `"Your Privacy Choices"` / `"Do Not Sell or Share"` link?
- Does the client respect `navigator.globalPrivacyControl === true`?

---

## 3. Automated Compliance Verification Command

Run during Step 1 (Reconnaissance) or verification against the local build / staging URL:
```bash
python3 scripts/audit-compliance.py --url <TARGET_URL>
# Or against local static output:
python3 scripts/audit-compliance.py --dir <BUILD_DIR>
```
Record all `FAIL` and `WARN` items as `[Observed]` findings in the Funnel Audit Report with remediation priority.
