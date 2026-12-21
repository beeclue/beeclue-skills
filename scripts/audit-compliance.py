#!/usr/bin/env python3
"""
BeeClue Accessibility & Regulatory Compliance Automated Audit Suite

Checks HTML pages, static builds, or live URLs against:
1. WCAG 2.1 / 2.2 AA (ADA Title III, AODA, European Accessibility Act):
   - <html lang="..."> attribute
   - Skip-to-content navigation link
   - <main> / role="main" landmark
   - Image alt attributes
   - Form control labeling (<label for>, wrapping <label>, aria-label, aria-labelledby)
   - Accessible button/link names
   - Heading hierarchy (h1 presence, no skipped heading levels)
   - CSS focus ring discipline (no `outline: none`/`0` without `:focus-visible`)
2. Privacy & Anti-Spam Laws (GDPR, ePrivacy, PIPEDA, Quebec Law 25, CCPA/CPRA, CASL):
   - Blocks unconsented tracking scripts (GA4, Meta Pixel, LinkedIn, TikTok) unless consent-gated
   - Flags unconsented external Google Fonts CDN links (fonts.googleapis.com)
   - Bans pre-checked marketing/consent checkboxes (GDPR + CASL express opt-in)
   - Verifies required legal routes/links (Privacy Policy, Terms, Accessibility / Privacy Choices)

Usage:
    python3 scripts/audit-compliance.py --self-test
    python3 scripts/audit-compliance.py --html path/to/index.html
    python3 scripts/audit-compliance.py --dir path/to/dist
    python3 scripts/audit-compliance.py --url https://example.com
"""

import argparse
import os
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from typing import Dict, List, Optional, Set, Tuple


TRACKER_DOMAINS = (
    "googletagmanager.com",
    "google-analytics.com",
    "connect.facebook.net",
    "analytics.tiktok.com",
    "snap.licdn.com",
    "static.hotjar.com",
    "clarity.ms",
)

CONSENT_SCRIPT_ATTRS = ("data-cookieconsent", "data-category", "data-consent", "data-cookiecategory")


class ComplianceHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.html_lang: Optional[str] = None
        self.has_skip_link = False
        self.has_main_landmark = False
        self.images_missing_alt: List[str] = []
        self.headings: List[int] = []

        self.label_for_ids: Set[str] = set()
        self.label_depth = 0
        self.inputs_to_check: List[Dict] = []

        self.in_button_or_link: Optional[Dict] = None
        self.empty_interactives: List[str] = []

        self.links: List[str] = []
        self.unconsented_trackers: List[str] = []
        self.external_google_fonts: List[str] = []
        self.prechecked_checkboxes: List[str] = []
        self.inline_styles: List[str] = []
        self.in_style = False
        self.style_buffer: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]):
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()

        if t == "html":
            self.html_lang = attr_map.get("lang", "").strip()
        elif t == "main" or attr_map.get("role", "").lower() == "main":
            self.has_main_landmark = True
        elif t == "label":
            self.label_depth += 1
            if attr_map.get("for"):
                self.label_for_ids.add(attr_map["for"].strip())
        elif t in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append(int(t[1]))
        elif t == "img":
            has_alt = any(k.lower() == "alt" for k, _ in attrs)
            aria_hidden = attr_map.get("aria-hidden", "").lower() == "true"
            role_pres = attr_map.get("role", "").lower() in ("presentation", "none")
            if not has_alt and not (aria_hidden or role_pres):
                self.images_missing_alt.append(attr_map.get("src", "(inline img)")[:60])
        elif t in ("input", "select", "textarea"):
            itype = attr_map.get("type", "text").lower().strip()
            if t == "input" and itype in ("hidden", "submit", "button", "reset", "image"):
                return
            self.inputs_to_check.append({
                "tag": t,
                "type": itype,
                "id": attr_map.get("id", "").strip(),
                "name": attr_map.get("name", "").strip(),
                "aria_label": attr_map.get("aria-label", "").strip(),
                "aria_labelledby": attr_map.get("aria-labelledby", "").strip(),
                "wrapped_in_label": self.label_depth > 0,
            })
            if t == "input" and itype == "checkbox":
                has_checked = any(k.lower() == "checked" for k, _ in attrs)
                if has_checked:
                    self.prechecked_checkboxes.append(attr_map.get("name") or attr_map.get("id") or "checkbox")
        elif t == "a":
            href = attr_map.get("href", "").strip()
            if href:
                self.links.append(href.lower())
            cls = attr_map.get("class", "").lower()
            if href.startswith("#") and ("skip" in cls or href in ("#main", "#maincontent", "#primary", "#content")):
                self.has_skip_link = True
            self.in_button_or_link = {
                "tag": "a",
                "text": [],
                "has_aria": bool(attr_map.get("aria-label") or attr_map.get("aria-labelledby") or attr_map.get("title")),
                "has_img_alt": False,
                "ref": href[:40] or "<a>",
            }
        elif t == "button":
            self.in_button_or_link = {
                "tag": "button",
                "text": [],
                "has_aria": bool(attr_map.get("aria-label") or attr_map.get("aria-labelledby") or attr_map.get("title")),
                "has_img_alt": False,
                "ref": attr_map.get("id") or attr_map.get("class") or "<button>",
            }
        elif t == "script":
            src = attr_map.get("src", "").lower()
            stype = attr_map.get("type", "").lower()
            is_consent_gated = (stype == "text/plain") or any(a in attr_map for a in CONSENT_SCRIPT_ATTRS)
            if src and any(dom in src for dom in TRACKER_DOMAINS) and not is_consent_gated:
                self.unconsented_trackers.append(src[:80])
        elif t == "link":
            href = attr_map.get("href", "").lower()
            if "fonts.googleapis.com" in href or "fonts.gstatic.com" in href:
                self.external_google_fonts.append(href[:80])
        elif t == "style":
            self.in_style = True
            self.style_buffer = []

        if self.in_button_or_link is not None and t == "img" and attr_map.get("alt"):
            self.in_button_or_link["has_img_alt"] = True

    def handle_endtag(self, tag: str):
        t = tag.lower()
        if t == "label" and self.label_depth > 0:
            self.label_depth -= 1
        elif t in ("a", "button") and self.in_button_or_link and self.in_button_or_link["tag"] == t:
            txt = "".join(self.in_button_or_link["text"]).strip()
            if not (txt or self.in_button_or_link["has_aria"] or self.in_button_or_link["has_img_alt"]):
                self.empty_interactives.append(f"<{t}> ({self.in_button_or_link['ref']})")
            self.in_button_or_link = None
        elif t == "style" and self.in_style:
            self.in_style = False
            self.inline_styles.append("".join(self.style_buffer))
            self.style_buffer = []

    def handle_data(self, data: str):
        if self.in_button_or_link is not None:
            self.in_button_or_link["text"].append(data)
        if self.in_style:
            self.style_buffer.append(data)


def audit_compliance_html(html_content: str, label: str = "page", extra_css: str = "") -> Dict:
    parser = ComplianceHTMLParser()
    parser.feed(html_content)

    failures: List[str] = []
    warnings: List[str] = []
    passes: List[str] = []

    # --- WCAG 2.1 / 2.2 AA Checks ---
    if not parser.html_lang:
        failures.append("WCAG 3.1.1: Missing <html lang='...'> attribute.")
    else:
        passes.append(f"WCAG 3.1.1: <html lang='{parser.html_lang}'> declared.")

    if not parser.has_skip_link:
        failures.append("WCAG 2.4.1: Missing skip-to-content link (e.g. <a class='skip-link' href='#main'>).")
    else:
        passes.append("WCAG 2.4.1: Skip-to-content link present.")

    if not parser.has_main_landmark:
        failures.append("WCAG 1.3.1: Missing <main> or role='main' landmark.")
    else:
        passes.append("WCAG 1.3.1: <main> landmark present.")

    if parser.images_missing_alt:
        failures.append(f"WCAG 1.1.1: {len(parser.images_missing_alt)} image(s) missing alt attribute: {', '.join(parser.images_missing_alt[:3])}")
    else:
        passes.append("WCAG 1.1.1: All non-decorative images include alt attributes.")

    unlabeled = []
    for inp in parser.inputs_to_check:
        has_label = (
            inp["wrapped_in_label"]
            or (inp["id"] and inp["id"] in parser.label_for_ids)
            or bool(inp["aria_label"])
            or bool(inp["aria_labelledby"])
        )
        if not has_label:
            unlabeled.append(inp["name"] or inp["id"] or inp["tag"])
    if unlabeled:
        failures.append(f"WCAG 3.3.2 / 4.1.2: Unlabeled form field(s): {', '.join(unlabeled)}")
    elif parser.inputs_to_check:
        passes.append("WCAG 3.3.2: All form controls have programmatic labels.")

    if parser.empty_interactives:
        failures.append(f"WCAG 4.1.2: Interactive element(s) missing accessible name: {', '.join(parser.empty_interactives[:3])}")

    # Heading hierarchy
    if not parser.headings or 1 not in parser.headings:
        failures.append("WCAG 1.3.1: Missing <h1> heading.")
    else:
        skipped = []
        for prev, curr in zip(parser.headings, parser.headings[1:]):
            if curr - prev > 1:
                skipped.append(f"h{prev}->h{curr}")
        if skipped:
            warnings.append(f"WCAG 1.3.1: Skipped heading level(s): {', '.join(skipped)}")
        else:
            passes.append("WCAG 1.3.1: Heading hierarchy valid without skipped levels.")

    # CSS focus ring & reduced motion
    all_css = "\n".join(parser.inline_styles) + "\n" + extra_css
    if re.search(r'outline\s*:\s*(none|0)\b', all_css, re.IGNORECASE) and ":focus-visible" not in all_css:
        failures.append("WCAG 2.4.7: CSS uses 'outline: none/0' without ':focus-visible' replacement.")

    # --- Privacy & Regulatory Compliance (GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL) ---
    if parser.unconsented_trackers:
        failures.append(
            f"GDPR / ePrivacy / PIPEDA: Unconsented third-party tracking script(s) loaded without consent gating: {', '.join(parser.unconsented_trackers)}"
        )
    else:
        passes.append("GDPR / ePrivacy: Zero unconsented third-party tracking scripts detected.")

    if parser.external_google_fonts:
        warnings.append(
            f"GDPR (LG Munich): External Google Fonts CDN link detected ({', '.join(parser.external_google_fonts)}); prefer self-hosted local WOFF2 fonts."
        )
    else:
        passes.append("GDPR Font Sovereignty: No external Google Fonts CDN calls detected.")

    if parser.prechecked_checkboxes:
        failures.append(
            f"GDPR / CASL / PIPEDA: Pre-checked checkbox(es) forbidden for consent/marketing opt-in: {', '.join(parser.prechecked_checkboxes)}"
        )
    else:
        passes.append("GDPR / CASL: No pre-checked consent checkboxes detected.")

    # Required legal links
    links_joined = " ".join(parser.links)
    has_privacy = ("privacy" in links_joined)
    has_terms = ("terms" in links_joined)
    has_a11y_page = ("accessibility" in links_joined)
    missing_legal = []
    if not has_privacy:
        missing_legal.append("Privacy Policy (/privacy)")
    if not has_terms:
        missing_legal.append("Terms (/terms)")
    if missing_legal:
        failures.append(f"GDPR / PIPEDA / CCPA: Missing required legal link(s): {', '.join(missing_legal)}")
    else:
        passes.append("GDPR / PIPEDA / CCPA: Privacy Policy and Terms links present.")

    if not has_a11y_page:
        warnings.append("ADA / AODA / EAA: Recommended /accessibility statement link not found in page links.")
    else:
        passes.append("ADA / AODA / EAA: Accessibility statement link present.")

    return {
        "label": label,
        "passes": passes,
        "warnings": warnings,
        "failures": failures,
        "passed": len(failures) == 0,
    }


def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "BeeClue-Compliance-Auditor/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="replace")


def run_self_test() -> bool:
    print("Running BeeClue Accessibility & Legal Compliance Auditor Self-Test...")

    compliant_html = """<!doctype html>
    <html lang="en">
    <head>
      <title>Atelier Studio</title>
      <style>
        a:focus-visible, button:focus-visible { outline: 2px solid #1b1816; outline-offset: 2px; }
      </style>
      <script type="text/plain" data-category="analytics" src="https://www.googletagmanager.com/gtag/js?id=G-TEST"></script>
    </head>
    <body>
      <a class="skip-link" href="#main">Skip to main content</a>
      <main id="main">
        <h1>Crafted Objects</h1>
        <h2>Newsletter</h2>
        <img src="/chair.jpg" alt="Hand-turned oak chair in morning light">
        <form>
          <label for="email">Email Address</label>
          <input id="email" name="email" type="email">
          <label><input type="checkbox" name="marketing_consent"> I consent to receive updates (unsubscribe anytime).</label>
          <button type="submit">Subscribe</button>
        </form>
      </main>
      <footer>
        <a href="/privacy">Privacy Policy</a>
        <a href="/terms">Terms of Service</a>
        <a href="/accessibility">Accessibility Statement</a>
        <a href="#privacy-choices">Your Privacy Choices</a>
      </footer>
    </body>
    </html>"""

    non_compliant_html = """<!doctype html>
    <html>
    <head>
      <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter">
      <script src="https://www.googletagmanager.com/gtag/js?id=G-LEAK"></script>
      <style>
        * { outline: none; }
      </style>
    </head>
    <body>
      <img src="/hero.jpg">
      <form>
        <input type="email" name="email">
        <input type="checkbox" name="newsletter_optin" checked>
        <button type="submit"></button>
      </form>
    </body>
    </html>"""

    res_ok = audit_compliance_html(compliant_html, label="compliant")
    assert res_ok["passed"], f"Expected compliant HTML to pass, got failures: {res_ok['failures']}"
    print("  ✓ Compliant HTML passed WCAG 2.1 AA, GDPR, PIPEDA, CCPA, CASL, and ADA/AODA checks.")

    res_bad = audit_compliance_html(non_compliant_html, label="non_compliant")
    assert not res_bad["passed"]
    joined = " | ".join(res_bad["failures"])
    for expected in (
        "WCAG 3.1.1",
        "WCAG 2.4.1",
        "WCAG 1.3.1",
        "WCAG 1.1.1",
        "WCAG 3.3.2",
        "WCAG 4.1.2",
        "WCAG 2.4.7",
        "GDPR / ePrivacy / PIPEDA",
        "GDPR / CASL / PIPEDA",
        "Missing required legal link",
    ):
        assert expected in joined, f"Expected failure '{expected}' in: {joined}"
    assert any("Google Fonts CDN" in w for w in res_bad["warnings"]), "Expected Google Fonts CDN GDPR warning"
    print("  ✓ Non-compliant HTML accurately caught all WCAG, unconsented tracker, pre-checked opt-in, and missing legal link violations.")

    print("Compliance Auditor Self-Test PASSED!")
    return True


def main():
    parser = argparse.ArgumentParser(description="BeeClue Accessibility & Legal Compliance Auditor")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit self-test")
    parser.add_argument("--html", type=str, help="Path to local HTML file to audit")
    parser.add_argument("--dir", type=str, help="Directory of static HTML/CSS files to audit")
    parser.add_argument("--url", type=str, nargs="+", help="One or more live URLs to audit")
    args = parser.parse_args()

    if args.self_test:
        sys.exit(0 if run_self_test() else 1)

    reports: List[Dict] = []

    if args.html:
        with open(args.html, "r", encoding="utf-8", errors="replace") as f:
            reports.append(audit_compliance_html(f.read(), label=args.html))

    if args.dir:
        extra_css = ""
        for root, _, files in os.walk(args.dir):
            for fname in sorted(files):
                if fname.endswith(".css"):
                    with open(os.path.join(root, fname), "r", encoding="utf-8", errors="replace") as cf:
                        extra_css += "\n" + cf.read()
        for root, _, files in os.walk(args.dir):
            for fname in sorted(files):
                if fname.endswith(".html"):
                    fpath = os.path.join(root, fname)
                    rel = os.path.relpath(fpath, args.dir)
                    with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                        reports.append(audit_compliance_html(f.read(), label=rel, extra_css=extra_css))

    if args.url:
        for u in args.url:
            reports.append(audit_compliance_html(fetch_url(u), label=u))

    if not reports:
        parser.print_help()
        sys.exit(1)

    overall_ok = True
    for rep in reports:
        print(f"\n--- Compliance Audit: {rep['label']} ---")
        for p in rep["passes"]:
            print(f"  ✓ {p}")
        for w in rep["warnings"]:
            print(f"  ⚠️  {w}")
        for f_msg in rep["failures"]:
            print(f"  ❌ {f_msg}")
        if not rep["passed"]:
            overall_ok = False

    sys.exit(0 if overall_ok else 1)


if __name__ == "__main__":
    main()
