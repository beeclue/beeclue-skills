#!/usr/bin/env python3
"""
BeeClue Technical SEO & Structured Data Automated Audit Suite

Audits live URLs, XML sitemaps, or static HTML build directories for:
1. Unique, non-empty <title> (recommended 30-65 chars)
2. Unique, non-empty <meta name="description"> (recommended 70-165 chars)
3. <link rel="canonical">
4. Open Graph tags (og:title, og:description, og:type, og:url, og:image)
5. Twitter Card tags (twitter:card, twitter:title, twitter:description)
6. Breadcrumbs UI or BreadcrumbList Schema.org on inner pages
7. Syntactically valid JSON-LD (<script type="application/ld+json">) + Organization/WebSite/FAQPage/Product checks
8. Single <h1> semantic heading discipline

Usage:
    python3 scripts/audit-seo.py --self-test
    python3 scripts/audit-seo.py --html path/to/page.html
    python3 scripts/audit-seo.py --dir path/to/dist
    python3 scripts/audit-seo.py --url https://example.com
    python3 scripts/audit-seo.py --sitemap https://example.com/sitemap.xml --max-pages 25
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from typing import Dict, List, Optional, Tuple


class SEOHTMLParser(HTMLParser):
    """Lightweight standard-library HTML parser extracting SEO metadata, headings, breadcrumbs, and JSON-LD."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title_parts: List[str] = []
        self.meta_description: Optional[str] = None
        self.canonical: Optional[str] = None
        self.og: Dict[str, str] = {}
        self.twitter: Dict[str, str] = {}
        self.h1_count = 0
        self.in_jsonld = False
        self.jsonld_buffer: List[str] = []
        self.jsonld_raw: List[str] = []
        self.has_breadcrumb_nav = False
        self.has_faq_markers = False
        self.has_microdata_breadcrumb = False

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]):
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()

        if t == "title":
            self.in_title = True
        elif t == "h1":
            self.h1_count += 1
        elif t == "meta":
            name = attr_map.get("name", "").lower().strip()
            prop = attr_map.get("property", "").lower().strip()
            content = attr_map.get("content", "").strip()
            if name == "description" and content:
                self.meta_description = content
            if prop.startswith("og:") and content:
                self.og[prop] = content
            if name.startswith("twitter:") and content:
                self.twitter[name] = content
            elif prop.startswith("twitter:") and content:
                self.twitter[prop] = content
        elif t == "link":
            rel = attr_map.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical = attr_map.get("href", "").strip()
        elif t == "script":
            stype = attr_map.get("type", "").lower().strip()
            if stype == "application/ld+json":
                self.in_jsonld = True
                self.jsonld_buffer = []
        elif t == "nav":
            aria = attr_map.get("aria-label", "").lower()
            cls = attr_map.get("class", "").lower()
            if "breadcrumb" in aria or "breadcrumb" in cls:
                self.has_breadcrumb_nav = True

        # Detect microdata breadcrumbs or FAQ sections
        itemtype = attr_map.get("itemtype", "").lower()
        if "breadcrumblist" in itemtype:
            self.has_microdata_breadcrumb = True
        if "faqpage" in itemtype:
            self.has_faq_markers = True
        cls = attr_map.get("class", "").lower()
        id_attr = attr_map.get("id", "").lower()
        if "faq" in cls or "faq" in id_attr:
            self.has_faq_markers = True

    def handle_endtag(self, tag: str):
        t = tag.lower()
        if t == "title":
            self.in_title = False
        elif t == "script" and self.in_jsonld:
            self.in_jsonld = False
            raw = "".join(self.jsonld_buffer).strip()
            if raw:
                self.jsonld_raw.append(raw)
            self.jsonld_buffer = []

    def handle_data(self, data: str):
        if self.in_title:
            self.title_parts.append(data)
        if self.in_jsonld:
            self.jsonld_buffer.append(data)

    @property
    def title(self) -> str:
        return " ".join("".join(self.title_parts).split()).strip()


def extract_jsonld_types(items: List[str]) -> Tuple[List[str], List[str]]:
    """Parses JSON-LD blocks and returns (found_types, syntax_errors)."""
    found_types: List[str] = []
    errors: List[str] = []

    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            if isinstance(t, str):
                found_types.append(t)
            elif isinstance(t, list):
                found_types.extend(str(x) for x in t)
            if "@graph" in node:
                walk(node["@graph"])
            for v in node.values():
                if isinstance(v, (dict, list)):
                    walk(v)
        elif isinstance(node, list):
            for entry in node:
                walk(entry)

    for idx, raw in enumerate(items, 1):
        try:
            parsed = json.loads(raw)
            walk(parsed)
        except json.JSONDecodeError as exc:
            errors.append(f"JSON-LD block #{idx} invalid JSON: {exc}")

    return found_types, errors


def audit_html(
    html_content: str,
    label: str = "page",
    is_home: bool = True,
    require_faq: bool = False,
) -> Dict:
    """Audits a single HTML document and returns structured pass/warn/fail findings."""
    parser = SEOHTMLParser()
    parser.feed(html_content)

    failures: List[str] = []
    warnings: List[str] = []
    passes: List[str] = []

    # 1. Title
    title = parser.title
    if not title:
        failures.append("Missing or empty <title> tag.")
    else:
        passes.append(f"<title> present ({len(title)} chars): '{title[:60]}'")
        if len(title) < 25 or len(title) > 65:
            warnings.append(f"<title> length ({len(title)} chars) outside ideal 30–65 char range.")

    # 2. Meta Description
    desc = parser.meta_description
    if not desc:
        failures.append('Missing or empty <meta name="description"> tag.')
    else:
        passes.append(f'<meta name="description"> present ({len(desc)} chars).')
        if len(desc) < 70 or len(desc) > 165:
            warnings.append(f"Meta description length ({len(desc)} chars) outside ideal 70–165 char range.")

    # 3. Canonical
    if not parser.canonical:
        failures.append('Missing <link rel="canonical"> tag.')
    else:
        passes.append(f"Canonical URL present: {parser.canonical}")

    # 4. Open Graph Tags
    required_og = ["og:title", "og:description", "og:type", "og:url", "og:image"]
    missing_og = [k for k in required_og if k not in parser.og]
    if missing_og:
        failures.append(f"Missing Open Graph tag(s): {', '.join(missing_og)}")
    else:
        passes.append("All required Open Graph tags present (og:title, og:description, og:type, og:url, og:image).")

    # 5. Twitter Card Tags
    required_tw = ["twitter:card", "twitter:title", "twitter:description"]
    missing_tw = [k for k in required_tw if k not in parser.twitter]
    if missing_tw:
        failures.append(f"Missing Twitter Card tag(s): {', '.join(missing_tw)}")
    else:
        passes.append("Twitter Card tags present (twitter:card, twitter:title, twitter:description).")

    # 6. H1 Check
    if parser.h1_count == 0:
        failures.append("Missing <h1> heading.")
    elif parser.h1_count > 1:
        warnings.append(f"Found {parser.h1_count} <h1> tags; prefer exactly 1 primary <h1> per page.")
    else:
        passes.append("Exactly 1 <h1> heading present.")

    # 7. JSON-LD Validation
    schema_types, json_errors = extract_jsonld_types(parser.jsonld_raw)
    if json_errors:
        failures.extend(json_errors)
    if not parser.jsonld_raw:
        failures.append('No <script type="application/ld+json"> structured data blocks found.')
    else:
        passes.append(f"JSON-LD valid ({len(parser.jsonld_raw)} block(s), types: {', '.join(sorted(set(schema_types))) or 'none'}).")

    if is_home:
        if not any(t in schema_types for t in ("Organization", "WebSite", "LocalBusiness", "Store")):
            warnings.append("Homepage missing Organization, WebSite, or LocalBusiness JSON-LD schema.")
    else:
        has_bc_schema = "BreadcrumbList" in schema_types or parser.has_microdata_breadcrumb
        if not (parser.has_breadcrumb_nav or has_bc_schema):
            failures.append("Inner page missing both Breadcrumb navigation and BreadcrumbList schema.")
        elif not has_bc_schema:
            warnings.append("Inner page has breadcrumb nav but is missing BreadcrumbList JSON-LD schema.")
        else:
            passes.append("Breadcrumbs + BreadcrumbList schema verified on inner page.")

    # 8. FAQPage Check when FAQ section exists or is explicitly required
    if (require_faq or parser.has_faq_markers) and "FAQPage" not in schema_types:
        failures.append("Page contains FAQ markers (or requires FAQ) but is missing FAQPage JSON-LD schema.")
    elif "FAQPage" in schema_types:
        passes.append("FAQPage JSON-LD schema verified.")

    return {
        "label": label,
        "title": title,
        "description": desc or "",
        "schema_types": sorted(set(schema_types)),
        "passes": passes,
        "warnings": warnings,
        "failures": failures,
        "passed": len(failures) == 0,
    }


def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "BeeClue-SEO-Auditor/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="replace")


def check_site_uniqueness(reports: List[Dict]) -> List[str]:
    """Ensures meta titles and descriptions are not duplicated across different pages."""
    errors: List[str] = []
    seen_titles: Dict[str, str] = {}
    seen_descs: Dict[str, str] = {}
    for rep in reports:
        t = rep["title"]
        d = rep["description"]
        lbl = rep["label"]
        if t:
            if t in seen_titles:
                errors.append(f"Duplicate <title> '{t}' on '{lbl}' and '{seen_titles[t]}'.")
            else:
                seen_titles[t] = lbl
        if d:
            if d in seen_descs:
                errors.append(f"Duplicate meta description on '{lbl}' and '{seen_descs[d]}'.")
            else:
                seen_descs[d] = lbl
    return errors


def run_self_test() -> bool:
    print("Running BeeClue SEO Auditor Self-Test...")

    good_home = """<!doctype html>
    <html lang="en">
    <head>
      <title>Chronos Atelier | Bespoke Swiss Mechanical Timepieces</title>
      <meta name="description" content="Explore hand-assembled Swiss mechanical watches crafted in Geneva with Grade 5 titanium cases, sapphire crystals, and lifetime atelier servicing.">
      <link rel="canonical" href="https://chronos.example.com/">
      <meta property="og:title" content="Chronos Atelier | Bespoke Swiss Mechanical Timepieces">
      <meta property="og:description" content="Explore hand-assembled Swiss mechanical watches crafted in Geneva.">
      <meta property="og:type" content="website">
      <meta property="og:url" content="https://chronos.example.com/">
      <meta property="og:image" content="https://chronos.example.com/og-home.jpg">
      <meta name="twitter:card" content="summary_large_image">
      <meta name="twitter:title" content="Chronos Atelier | Bespoke Swiss Mechanical Timepieces">
      <meta name="twitter:description" content="Explore hand-assembled Swiss mechanical watches crafted in Geneva.">
      <script type="application/ld+json">
      {"@context":"https://schema.org","@type":"Organization","name":"Chronos Atelier","url":"https://chronos.example.com/"}
      </script>
      <script type="application/ld+json">
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Do watches include warranty?","acceptedAnswer":{"@type":"Answer","text":"Yes, a 10-year atelier warranty."}}]}
      </script>
    </head>
    <body>
      <h1>Handcrafted Mechanical Horology</h1>
      <section class="faq-section"><h2>Frequently Asked Questions</h2></section>
    </body>
    </html>"""

    good_inner = """<!doctype html>
    <html lang="en">
    <head>
      <title>Caliber 01 Chronograph | Chronos Atelier</title>
      <meta name="description" content="Detailed specifications for the Caliber 01 column-wheel chronograph in brushed Grade 5 titanium with 72-hour power reserve.">
      <link rel="canonical" href="https://chronos.example.com/watches/caliber-01">
      <meta property="og:title" content="Caliber 01 Chronograph | Chronos Atelier">
      <meta property="og:description" content="Detailed specifications for the Caliber 01 chronograph.">
      <meta property="og:type" content="product">
      <meta property="og:url" content="https://chronos.example.com/watches/caliber-01">
      <meta property="og:image" content="https://chronos.example.com/caliber-01.jpg">
      <meta name="twitter:card" content="summary_large_image">
      <meta name="twitter:title" content="Caliber 01 Chronograph | Chronos Atelier">
      <meta name="twitter:description" content="Detailed specifications for the Caliber 01 chronograph.">
      <script type="application/ld+json">
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://chronos.example.com/"},{"@type":"ListItem","position":2,"name":"Caliber 01","item":"https://chronos.example.com/watches/caliber-01"}]}
      </script>
    </head>
    <body>
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / Caliber 01</nav>
      <h1>Caliber 01 Chronograph</h1>
    </body>
    </html>"""

    bad_inner = """<!doctype html>
    <html>
    <head>
      <script type="application/ld+json">{bad json}</script>
    </head>
    <body>
      <div class="faq-accordion">FAQ</div>
    </body>
    </html>"""

    res_home = audit_html(good_home, label="/", is_home=True, require_faq=True)
    assert res_home["passed"], f"Expected good_home to pass, got: {res_home['failures']}"
    print("  ✓ Valid homepage with Organization, FAQPage, OG, Twitter, and canonical passed.")

    res_inner = audit_html(good_inner, label="/watches/caliber-01", is_home=False)
    assert res_inner["passed"], f"Expected good_inner to pass, got: {res_inner['failures']}"
    print("  ✓ Valid inner page with BreadcrumbList + OG/Twitter passed.")

    uniq_errors = check_site_uniqueness([res_home, res_inner])
    assert not uniq_errors, f"Expected unique titles/descriptions, got: {uniq_errors}"
    print("  ✓ Cross-page uniqueness check passed for distinct pages.")

    res_bad = audit_html(bad_inner, label="/broken", is_home=False)
    assert not res_bad["passed"]
    joined = " | ".join(res_bad["failures"])
    for expected in ("<title>", "description", "canonical", "Open Graph", "Twitter Card", "<h1>", "invalid JSON", "Breadcrumb", "FAQPage"):
        assert expected in joined, f"Expected failure mentioning '{expected}' in: {joined}"
    print("  ✓ Broken page accurately flagged missing metadata, OG/Twitter, breadcrumbs, FAQPage, and invalid JSON-LD.")

    print("SEO Auditor Self-Test PASSED!")
    return True


def main():
    parser = argparse.ArgumentParser(description="BeeClue Technical SEO & Structured Data Auditor")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit self-test")
    parser.add_argument("--html", type=str, help="Path to a single local HTML file to audit")
    parser.add_argument("--dir", type=str, help="Directory of static HTML files to audit")
    parser.add_argument("--url", type=str, nargs="+", help="One or more live URLs to audit")
    parser.add_argument("--sitemap", type=str, help="XML sitemap URL to crawl and audit")
    parser.add_argument("--max-pages", type=int, default=20, help="Max URLs to audit from sitemap")
    args = parser.parse_args()

    if args.self_test:
        sys.exit(0 if run_self_test() else 1)

    reports: List[Dict] = []

    if args.html:
        with open(args.html, "r", encoding="utf-8", errors="replace") as f:
            reports.append(audit_html(f.read(), label=args.html, is_home=True))

    if args.dir:
        for root, _, files in os.walk(args.dir):
            for fname in sorted(files):
                if fname.endswith(".html"):
                    fpath = os.path.join(root, fname)
                    rel = os.path.relpath(fpath, args.dir)
                    is_home = rel in ("index.html", "home.html")
                    with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                        reports.append(audit_html(f.read(), label=rel, is_home=is_home))

    if args.url:
        for idx, u in enumerate(args.url):
            html = fetch_url(u)
            is_home = idx == 0 and u.rstrip("/").count("/") <= 2
            reports.append(audit_html(html, label=u, is_home=is_home))

    if args.sitemap:
        xml_text = fetch_url(args.sitemap)
        root = ET.fromstring(xml_text)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text.strip() for el in root.findall(".//sm:loc", ns) if el.text]
        if not locs:
            locs = [el.text.strip() for el in root.findall(".//loc") if el.text]
        for idx, u in enumerate(locs[: args.max_pages]):
            try:
                html = fetch_url(u)
                is_home = idx == 0 and u.rstrip("/").count("/") <= 2
                reports.append(audit_html(html, label=u, is_home=is_home))
            except urllib.error.URLError as exc:
                reports.append({
                    "label": u,
                    "title": "",
                    "description": "",
                    "schema_types": [],
                    "passes": [],
                    "warnings": [],
                    "failures": [f"Failed to fetch {u}: {exc}"],
                    "passed": False,
                })

    if not reports:
        parser.print_help()
        sys.exit(1)

    overall_ok = True
    for rep in reports:
        print(f"\n--- SEO Audit: {rep['label']} ---")
        for p in rep["passes"]:
            print(f"  ✓ {p}")
        for w in rep["warnings"]:
            print(f"  ⚠️  {w}")
        for f_msg in rep["failures"]:
            print(f"  ❌ {f_msg}")
        if not rep["passed"]:
            overall_ok = False

    uniq_errors = check_site_uniqueness(reports)
    if uniq_errors:
        overall_ok = False
        print("\n--- Cross-Page Uniqueness ---")
        for err in uniq_errors:
            print(f"  ❌ {err}")

    sys.exit(0 if overall_ok else 1)


if __name__ == "__main__":
    main()
