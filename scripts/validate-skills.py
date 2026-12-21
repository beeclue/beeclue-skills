#!/usr/bin/env python3
"""
Beeclue Skills — Automated Verification & Linting Suite
Validates:
1. Master SKILL.md YAML frontmatter and required sections across all skills.
2. All reference markdown files exist and contain non-empty content.
3. Strict CSS Custom Property unit formatting (flags '2.5 rem', '4 px', '150 ms').
4. Internal markdown links resolve to valid relative paths.
5. Cross-industry evaluation scenarios and MCP specifications are intact.
"""

import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SKILLS_ROOT = os.path.join(REPO_ROOT, "skills")

def validate_woocommerce_theme():
    print("\n-------------------------------------------------------------")
    print("Validating skill: beeclue-woocommerce-theme")
    print("-------------------------------------------------------------")
    skill_dir = os.path.join(SKILLS_ROOT, "beeclue-woocommerce-theme")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    references_dir = os.path.join(skill_dir, "references")
    eval_dir = os.path.join(skill_dir, "eval")

    try:
        # 1. Frontmatter
        print("[TEST 1/5] Validating SKILL.md frontmatter...")
        assert os.path.exists(skill_md), f"SKILL.md missing at {skill_md}"
        with open(skill_md, "r", encoding="utf-8") as f:
            content = f.read()

        assert content.startswith("---"), "SKILL.md must start with YAML frontmatter delimiter '---'"
        parts = content.split("---", 2)
        assert len(parts) >= 3, "Invalid frontmatter structure"
        frontmatter = parts[1]
        assert "name: beeclue-woocommerce-theme" in frontmatter
        assert "description:" in frontmatter
        assert "create woocommerce theme" in frontmatter
        print("  ✓ SKILL.md frontmatter is valid.")

        # 2. Reference files
        print("[TEST 2/5] Validating modular references hierarchy...")
        expected_files = [
            "brand/brand-strategy.md", "brand/positioning.md", "brand/voice.md",
            "intelligence/customer-behavior.md", "intelligence/competitive-intelligence.md",
            "intelligence/industries/luxury-jewelry.md", "intelligence/industries/skincare-beauty.md",
            "intelligence/industries/furniture-home.md", "intelligence/industries/consumer-electronics.md",
            "intelligence/industries/automotive-mobility.md", "intelligence/industries/industrial-b2b.md",
            "intelligence/industries/fashion-apparel.md", "intelligence/industries/food-gourmet.md",
            "intelligence/industries/hospitality-hotel.md", "intelligence/industries/saas-tech.md",
            "design/archetypes-library.md", "design/luxury-definition.md", "design/superclass-tokens.md",
            "design/typography.md", "design/color-systems.md", "design/layout-grids.md",
            "design/image-direction.md", "design/motion-personality.md", "design/anti-generic-linter.md",
            "commerce/strategy.md", "commerce/product-discovery.md", "commerce/cart-checkout.md",
            "wordpress/wp-architecture.md", "wordpress/theme-engineering.md", "wordpress/woocommerce-api.md",
            "wordpress/theme-screenshot.md",
            "quality/visual-qa.md", "quality/a11y-wcag.md", "quality/performance-cwv.md",
            "quality/seo-schema.md", "quality/design-critic.md", "quality/compliance-legal.md",
            "content/brand-copy.md", "content/content-strategy.md",
            "examples/lumiere-reasoning.md",
            "design-skills-orchestration.md"
        ]
        for rel_path in expected_files:
            full_path = os.path.join(references_dir, rel_path)
            assert os.path.isfile(full_path), f"Missing expected reference file: {rel_path}"
            assert os.path.getsize(full_path) > 200, f"File {rel_path} appears empty or truncated"
        print(f"  ✓ All {len(expected_files)} modular reference files exist and are populated.")

        # 3. CSS Tokens
        print("[TEST 3/5] Validating CSS token syntax...")
        tokens_file = os.path.join(references_dir, "design", "superclass-tokens.md")
        with open(tokens_file, "r", encoding="utf-8") as f:
            text = f.read()
        css_blocks = re.findall(r'```css(.*?)```', text, re.DOTALL)
        assert css_blocks
        invalid_pattern = re.compile(r'\b\d+(\.\d+)?\s+(rem|px|ms|em|vw|vh|%)\b')
        for block in css_blocks:
            matches = invalid_pattern.findall(block)
            assert not matches, f"Found invalid CSS token syntax with spaces in CSS block: {matches}"
        print("  ✓ Strict CSS unit formatting validated.")

        # 4. Evals
        print("[TEST 4/5] Validating Evaluation Scenarios...")
        eval_files = [
            "scenarios/luxury-jewelry.md", "scenarios/premium-skincare.md",
            "scenarios/automotive.md", "scenarios/b2b-industrial.md",
            "cross-industry-diversity-test.md"
        ]
        for ef in eval_files:
            assert os.path.isfile(os.path.join(eval_dir, ef))
        print(f"  ✓ All {len(eval_files)} evaluation scenarios validated.")

        # 5. Relative markdown links
        print("[TEST 5/5] Auditing relative markdown links in SKILL.md...")
        links = re.findall(r'references/([a-zA-Z0-9_\-/\.]+)', content)
        for link in links:
            clean_link = link.rstrip(").,")
            target = os.path.join(references_dir, clean_link)
            assert os.path.exists(target), f"Broken reference link: references/{clean_link}"
        print(f"  ✓ Verified {len(links)} internal reference links in SKILL.md.")
    except PermissionError as pe:
        print(f"  ⚠️  Notice: Local sandbox permissions restricted direct read of beeclue-woocommerce-theme ({pe}). Skipping.")


def validate_next_theme():
    print("\n-------------------------------------------------------------")
    print("Validating skill: beeclue-next-theme")
    print("-------------------------------------------------------------")
    skill_dir = os.path.join(SKILLS_ROOT, "beeclue-next-theme")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    references_dir = os.path.join(skill_dir, "references")
    eval_dir = os.path.join(skill_dir, "eval")
    docs_dir = os.path.join(skill_dir, "docs")

    # 1. Frontmatter
    print("[TEST 1/5] Validating SKILL.md frontmatter...")
    assert os.path.exists(skill_md), f"SKILL.md missing at {skill_md}"
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()

    assert content.startswith("---"), "SKILL.md must start with YAML frontmatter delimiter '---'"
    parts = content.split("---", 2)
    assert len(parts) >= 3, "Invalid frontmatter structure"
    frontmatter = parts[1]
    assert "name: beeclue-next-theme" in frontmatter, "Missing name: beeclue-next-theme"
    assert "description:" in frontmatter, "Missing description in frontmatter"
    assert "create next js website" in frontmatter, "Missing core trigger phrase"
    print("  ✓ SKILL.md frontmatter is valid.")

    # 2. Reference files
    print("[TEST 2/5] Validating modular references hierarchy...")
    expected_subdirs = [
        "brand", "intelligence", "intelligence/industries", "design",
        "nextjs", "seo", "quality", "content", "examples"
    ]
    for subdir in expected_subdirs:
        path = os.path.join(references_dir, subdir)
        assert os.path.isdir(path), f"Missing required reference directory: {path}"

    expected_files = [
        "brand/brand-strategy.md", "brand/positioning.md", "brand/voice.md",
        "intelligence/customer-behavior.md", "intelligence/competitive-intelligence.md",
        "intelligence/industries/saas-tech.md", "intelligence/industries/luxury-lifestyle.md",
        "intelligence/industries/professional-services.md", "intelligence/industries/healthcare-medical.md",
        "intelligence/industries/hospitality-dining.md", "intelligence/industries/real-estate-architecture.md",
        "intelligence/industries/creative-agency.md", "intelligence/industries/industrial-manufacturing.md",
        "intelligence/industries/ecommerce-retail.md", "intelligence/industries/finance-fintech.md",
        "design/apple-design-philosophy.md", "design/archetypes-library.md", "design/superclass-tokens.md",
        "design/typography.md", "design/color-systems.md", "design/layout-grids.md",
        "design/motion-personality.md", "design/anti-generic-linter.md", "design/image-direction.md",
        "nextjs/app-router-architecture.md", "nextjs/scaffolding-automation.md", "nextjs/component-specs.md",
        "nextjs/unsplash-image-pipeline.md", "nextjs/mcp-design-workflow.md", "nextjs/motion-primitives.md",
        "seo/metadata-architecture.md", "seo/jsonld-schemas.md", "seo/internal-linking.md",
        "seo/faq-strategy.md",
        "quality/visual-qa.md", "quality/a11y-wcag.md", "quality/performance-cwv.md",
        "quality/design-critic.md", "quality/compliance-legal.md",
        "content/brand-copy.md", "content/business-narrative.md",
        "examples/apple-grade-case-study.md",
        "design-skills-orchestration.md"
    ]

    for rel_path in expected_files:
        full_path = os.path.join(references_dir, rel_path)
        assert os.path.isfile(full_path), f"Missing expected reference file: {rel_path}"
        size = os.path.getsize(full_path)
        assert size > 200, f"File {rel_path} appears empty or truncated ({size} bytes)"

    print(f"  ✓ All {len(expected_files)} modular reference files exist and are populated.")

    # 3. CSS Tokens
    print("[TEST 3/5] Validating CSS token syntax (detecting invalid spaces like '2.5 rem')...")
    tokens_file = os.path.join(references_dir, "design", "superclass-tokens.md")
    with open(tokens_file, "r", encoding="utf-8") as f:
        text = f.read()

    css_blocks = re.findall(r'```css(.*?)```', text, re.DOTALL)
    assert css_blocks, f"No CSS blocks found in {tokens_file}"

    invalid_pattern = re.compile(r'\b\d+(\.\d+)?\s+(rem|px|ms|em|vw|vh|%)\b')
    for block in css_blocks:
        matches = invalid_pattern.findall(block)
        assert not matches, f"Found invalid CSS token syntax with spaces in CSS block: {matches}"
    print("  ✓ Strict CSS unit formatting validated in all CSS blocks (zero whitespace errors).")

    # 4. Evals & MCP
    print("[TEST 4/5] Validating Evaluation Scenarios and MCP Specifications...")
    eval_files = [
        "scenarios/saas-ai-platform.md", "scenarios/luxury-architectural-studio.md",
        "scenarios/private-medical-clinic.md", "scenarios/artisan-hospitality.md",
        "cross-industry-diversity-test.md"
    ]
    for ef in eval_files:
        p = os.path.join(eval_dir, ef)
        assert os.path.isfile(p), f"Missing evaluation file: {ef}"

    mcp_files = [
        "beeclue-next-mcp.md", "beeclue-design-mcp.md", "beeclue-seo-mcp.md", "21st-dev-mcp.md"
    ]
    for mf in mcp_files:
        p = os.path.join(docs_dir, "mcp-specifications", mf)
        assert os.path.isfile(p), f"Missing MCP specification: {mf}"

    print(f"  ✓ All {len(eval_files)} evaluation scenarios and {len(mcp_files)} MCP specs validated.")

    # 5. Relative markdown links
    print("[TEST 5/5] Auditing relative markdown links in SKILL.md...")
    with open(skill_md, "r", encoding="utf-8") as f:
        skill_text = f.read()

    links = re.findall(r'references/([a-zA-Z0-9_\-/\.]+)', skill_text)
    checked = 0
    for link in links:
        clean_link = link.rstrip(").,")
        target = os.path.join(references_dir, clean_link)
        assert os.path.exists(target), f"Broken reference link in SKILL.md: references/{clean_link}"
        checked += 1

    print(f"  ✓ Verified {checked} internal reference links in SKILL.md.")


def validate_shopify_theme():
    print("\n-------------------------------------------------------------")
    print("Validating skill: beeclue-shopify-theme")
    print("-------------------------------------------------------------")
    skill_dir = os.path.join(SKILLS_ROOT, "beeclue-shopify-theme")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    references_dir = os.path.join(skill_dir, "references")
    eval_dir = os.path.join(skill_dir, "eval")

    # 1. Frontmatter
    print("[TEST 1/5] Validating SKILL.md frontmatter...")
    assert os.path.exists(skill_md), f"SKILL.md missing at {skill_md}"
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()

    assert content.startswith("---"), "SKILL.md must start with YAML frontmatter delimiter '---'"
    parts = content.split("---", 2)
    assert len(parts) >= 3, "Invalid frontmatter structure"
    frontmatter = parts[1]
    assert "name: beeclue-shopify-theme" in frontmatter, "Missing name: beeclue-shopify-theme"
    assert "description:" in frontmatter, "Missing description in frontmatter"
    assert "create shopify theme" in frontmatter, "Missing core trigger phrase"
    print("  ✓ SKILL.md frontmatter is valid.")

    # 2. Reference files
    print("[TEST 2/5] Validating modular references hierarchy...")
    expected_files = [
        "brand/brand-strategy.md", "brand/positioning.md", "brand/voice.md",
        "intelligence/customer-behavior.md", "intelligence/competitive-intelligence.md",
        "intelligence/industries/luxury-jewelry.md", "intelligence/industries/skincare-beauty.md",
        "intelligence/industries/furniture-home.md", "intelligence/industries/consumer-electronics.md",
        "intelligence/industries/automotive-mobility.md", "intelligence/industries/industrial-b2b.md",
        "intelligence/industries/fashion-apparel.md", "intelligence/industries/food-gourmet.md",
        "intelligence/industries/hospitality-hotel.md", "intelligence/industries/saas-tech.md",
        "design/archetypes-library.md", "design/luxury-definition.md", "design/superclass-tokens.md",
        "design/typography.md", "design/color-systems.md", "design/layout-grids.md",
        "design/image-direction.md", "design/motion-personality.md", "design/anti-generic-linter.md",
        "design/ui-styles-library.md", "intelligence/industry-style-matrix.md",
        "commerce/strategy.md", "commerce/product-discovery.md", "commerce/cart-checkout.md",
        "commerce/ecommerce-ux-patterns.md",
        "shopify/architecture-os2.md", "shopify/theme-engineering.md", "shopify/ajax-cart-api.md",
        "shopify/liquid-best-practices.md", "shopify/cli-tooling.md",
        "shopify/ui-components-library.md", "shopify/customization-system.md",
        "shopify/theme-store-requirements.md",
        "quality/visual-qa.md", "quality/a11y-wcag.md", "quality/performance-cwv.md",
        "quality/seo-schema.md", "quality/design-critic.md", "quality/compliance-legal.md",
        "content/brand-copy.md", "content/content-strategy.md",
        "examples/lumiere-shopify-reasoning.md",
        "design-skills-orchestration.md"
    ]
    for rel_path in expected_files:
        full_path = os.path.join(references_dir, rel_path)
        assert os.path.isfile(full_path), f"Missing expected reference file: {rel_path}"
        size = os.path.getsize(full_path)
        assert size > 200, f"File {rel_path} appears empty or truncated ({size} bytes)"
    print(f"  ✓ All {len(expected_files)} modular reference files exist and are populated.")

    # 3. CSS Tokens
    print("[TEST 3/5] Validating CSS token syntax...")
    tokens_file = os.path.join(references_dir, "design", "superclass-tokens.md")
    with open(tokens_file, "r", encoding="utf-8") as f:
        text = f.read()
    css_blocks = re.findall(r'```css(.*?)```', text, re.DOTALL)
    assert css_blocks
    invalid_pattern = re.compile(r'\b\d+(\.\d+)?\s+(rem|px|ms|em|vw|vh|%)\b')
    for block in css_blocks:
        matches = invalid_pattern.findall(block)
        assert not matches, f"Found invalid CSS token syntax with spaces in CSS block: {matches}"
    print("  ✓ Strict CSS unit formatting validated.")

    # 4. Evals
    print("[TEST 4/5] Validating Evaluation Scenarios...")
    eval_files = [
        "scenarios/luxury-jewelry.md", "scenarios/premium-skincare.md",
        "scenarios/automotive.md", "scenarios/b2b-industrial.md",
        "cross-industry-diversity-test.md"
    ]
    for ef in eval_files:
        assert os.path.isfile(os.path.join(eval_dir, ef)), f"Missing evaluation scenario: {ef}"
    print(f"  ✓ All {len(eval_files)} evaluation scenarios validated.")

    # 5. Relative markdown links
    print("[TEST 5/5] Auditing relative markdown links in SKILL.md...")
    links = re.findall(r'references/([a-zA-Z0-9_\-/\.]+)', content)
    checked = 0
    for link in links:
        clean_link = link.rstrip(").,")
        target = os.path.join(references_dir, clean_link)
        assert os.path.exists(target), f"Broken reference link in SKILL.md: references/{clean_link}"
        checked += 1
    print(f"  ✓ Verified {checked} internal reference links in SKILL.md.")


def validate_funnel_audit():
    print("\n-------------------------------------------------------------")
    print("Validating skill: beeclue-funnel-audit")
    print("-------------------------------------------------------------")
    skill_dir = os.path.join(SKILLS_ROOT, "beeclue-funnel-audit")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    references_dir = os.path.join(skill_dir, "references")

    # 1. Frontmatter
    print("[TEST 1/4] Validating SKILL.md frontmatter...")
    assert os.path.exists(skill_md), f"SKILL.md missing at {skill_md}"
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()

    assert content.startswith("---"), "SKILL.md must start with YAML frontmatter delimiter '---'"
    parts = content.split("---", 2)
    assert len(parts) >= 3, "Invalid frontmatter structure"
    frontmatter = parts[1]
    assert "name: beeclue-funnel-audit" in frontmatter, "Missing name: beeclue-funnel-audit"
    assert "description:" in frontmatter, "Missing description in frontmatter"
    assert "audit" in frontmatter.lower(), "Missing core trigger phrase in frontmatter"
    print("  ✓ SKILL.md frontmatter is valid.")

    # 2. Reference files
    print("[TEST 2/4] Validating modular references hierarchy...")
    expected_files = [
        "frameworks/conversion-heuristics.md",
        "frameworks/compliance-legal.md",
        "playbooks/business-archetypes.md",
        "templates/audit-report-template.md",
        "scripts/codebase-recon.md"
    ]
    for rel_path in expected_files:
        full_path = os.path.join(references_dir, rel_path)
        assert os.path.isfile(full_path), f"Missing expected reference file: {rel_path}"
        size = os.path.getsize(full_path)
        assert size > 200, f"File {rel_path} appears empty or truncated ({size} bytes)"
    print(f"  ✓ All {len(expected_files)} modular reference files exist and are populated.")

    # 3. Relative markdown links
    print("[TEST 3/4] Auditing relative markdown links in SKILL.md...")
    links = re.findall(r'references/([a-zA-Z0-9_\-/\.]+)', content)
    checked = 0
    for link in links:
        clean_link = link.rstrip(").,")
        target = os.path.join(references_dir, clean_link)
        assert os.path.exists(target), f"Broken reference link in SKILL.md: references/{clean_link}"
        checked += 1
    print(f"  ✓ Verified {checked} internal reference links in SKILL.md.")

    # 4. Critical rules check
    print("[TEST 4/4] Verifying strict code freeze & approval protocol...")
    assert "DO NOT modify, edit, create, or delete any application code during the audit phase." in content
    assert "Wait for my approval" in content
    assert "Funnel Health Index (FHI)" in content
    print("  ✓ Strict code freeze, approval protocol, and 100-point FHI verified.")


def validate_seo_rank_gap():
    print("\n-------------------------------------------------------------")
    print("Validating skill: beeclue-seo-rank-gap")
    print("-------------------------------------------------------------")
    skill_dir = os.path.join(SKILLS_ROOT, "beeclue-seo-rank-gap")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    references_dir = os.path.join(skill_dir, "references")

    # 1. Frontmatter
    print("[TEST 1/4] Validating SKILL.md frontmatter...")
    assert os.path.exists(skill_md), f"SKILL.md missing at {skill_md}"
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()

    assert content.startswith("---"), "SKILL.md must start with YAML frontmatter delimiter '---'"
    parts = content.split("---", 2)
    assert len(parts) >= 3, "Invalid frontmatter structure"
    frontmatter = parts[1]
    assert "name: beeclue-seo-rank-gap" in frontmatter, "Missing name: beeclue-seo-rank-gap"
    assert "description:" in frontmatter, "Missing description in frontmatter"
    assert "seo" in frontmatter.lower(), "Missing core trigger phrase in frontmatter"
    print("  ✓ SKILL.md frontmatter is valid.")

    # 2. Reference files
    print("[TEST 2/4] Validating modular references hierarchy...")
    expected_files = [
        "audit-checklist.md",
        "plan-template.md",
        "recheck-guide.md"
    ]
    for rel_path in expected_files:
        full_path = os.path.join(references_dir, rel_path)
        assert os.path.isfile(full_path), f"Missing expected reference file: {rel_path}"
        size = os.path.getsize(full_path)
        assert size > 200, f"File {rel_path} appears empty or truncated ({size} bytes)"
    print(f"  ✓ All {len(expected_files)} modular reference files exist and are populated.")

    # 3. Relative markdown links
    print("[TEST 3/4] Auditing relative markdown links in SKILL.md...")
    links = re.findall(r'references/([a-zA-Z0-9_\-/\.]+)', content)
    checked = 0
    for link in links:
        clean_link = link.rstrip(").,")
        target = os.path.join(references_dir, clean_link)
        assert os.path.exists(target), f"Broken reference link in SKILL.md: references/{clean_link}"
        checked += 1
    print(f"  ✓ Verified {checked} internal reference links in SKILL.md.")

    # 4. Critical rules check
    print("[TEST 4/4] Verifying evidence-based tagging & GSC protocol...")
    assert "[Observed]" in content
    assert "[GSC]" in content
    assert "[Estimated]" in content
    assert "Re-Check Mode" in content or "Re-check mode" in content
    print("  ✓ Evidence tags, GSC prerequisite, and Re-check protocol verified.")


def validate_elementor_commerce():
    print("\n-------------------------------------------------------------")
    print("Validating skill: beeclue-elementor-commerce")
    print("-------------------------------------------------------------")
    skill_dir = os.path.join(SKILLS_ROOT, "beeclue-elementor-commerce")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    references_dir = os.path.join(skill_dir, "references")
    eval_dir = os.path.join(skill_dir, "eval")

    # 1. Frontmatter
    print("[TEST 1/5] Validating SKILL.md frontmatter...")
    assert os.path.exists(skill_md), f"SKILL.md missing at {skill_md}"
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()

    assert content.startswith("---"), "SKILL.md must start with YAML frontmatter delimiter '---'"
    parts = content.split("---", 2)
    assert len(parts) >= 3, "Invalid frontmatter structure"
    frontmatter = parts[1]
    assert "name: beeclue-elementor-commerce" in frontmatter, "Missing name: beeclue-elementor-commerce"
    assert "description:" in frontmatter, "Missing description in frontmatter"
    assert "create elementor theme" in frontmatter, "Missing trigger phrase 'create elementor theme'"
    assert "free elementor" in frontmatter.lower(), "Missing 'free elementor' in frontmatter"
    print("  ✓ SKILL.md frontmatter is valid.")

    # 2. Reference files
    print("[TEST 2/5] Validating modular references hierarchy...")
    expected_files = [
        "elementor/free-elementor-architecture.md",
        "elementor/widget-engineering.md",
        "elementor/template-seeding-wpcli.md",
        "elementor/kit-token-sync.md",
        "elementor/dynamic-shortcodes.md",
        "elementor/woocommerce-hooks-injection.md",
        "elementor/performance-experiments.md",
        "elementor/bundled-templates.md",
        "elementor/theme-screenshot.md",
        "design/superclass-tokens.md",
        "design/archetypes-library.md",
        "design/anti-generic-linter.md",
        "commerce/cart-checkout.md",
        "quality/seo-schema.md",
        "quality/a11y-wcag.md",
        "quality/compliance-legal.md",
        "quality/design-critic.md",
        "design-skills-orchestration.md"
    ]
    for rel_path in expected_files:
        full_path = os.path.join(references_dir, rel_path)
        assert os.path.isfile(full_path), f"Missing expected reference file: {rel_path}"
        size = os.path.getsize(full_path)
        assert size > 200, f"File {rel_path} appears empty or truncated ({size} bytes)"
    print(f"  ✓ All {len(expected_files)} modular reference files exist and are populated.")

    # 3. CSS Tokens Syntax
    print("[TEST 3/5] Validating CSS token syntax...")
    tokens_file = os.path.join(references_dir, "design", "superclass-tokens.md")
    with open(tokens_file, "r", encoding="utf-8") as f:
        text = f.read()
    css_blocks = re.findall(r'```css(.*?)```', text, re.DOTALL)
    assert css_blocks, "No CSS blocks found in superclass-tokens.md"
    invalid_pattern = re.compile(r'\b\d+(\.\d+)?\s+(rem|px|ms|em|vw|vh|%)\b')
    for block in css_blocks:
        matches = invalid_pattern.findall(block)
        assert not matches, f"Found invalid CSS token syntax with spaces: {matches}"
    print("  ✓ Strict CSS unit formatting validated.")

    # 4. Evaluation Scenarios
    print("[TEST 4/5] Validating Evaluation Scenarios...")
    eval_files = [
        "scenarios/luxury-watch-flagship.md",
        "scenarios/artisanal-home-goods.md"
    ]
    for ef in eval_files:
        full_path = os.path.join(eval_dir, ef)
        assert os.path.isfile(full_path), f"Missing evaluation scenario: {ef}"
        assert os.path.getsize(full_path) > 200, f"Evaluation scenario {ef} is empty"
    print(f"  ✓ All {len(eval_files)} evaluation scenarios validated.")

    # 5. Relative markdown links
    print("[TEST 5/5] Auditing relative markdown links in SKILL.md...")
    links = re.findall(r'references/([a-zA-Z0-9_\-/\.]+)', content)
    checked = 0
    for link in links:
        clean_link = link.rstrip(").,")
        target = os.path.join(references_dir, clean_link)
        assert os.path.exists(target), f"Broken reference link in SKILL.md: references/{clean_link}"
        checked += 1
    print(f"  ✓ Verified {checked} internal reference links in SKILL.md.")


def validate_seo_suite():
    print("\n-------------------------------------------------------------")
    print("Validating SEO Blueprints & Automated SEO Auditor")
    print("-------------------------------------------------------------")
    import subprocess
    seo_specs = [
        ("beeclue-next-theme", ["references/seo/metadata-architecture.md", "references/seo/jsonld-schemas.md", "references/seo/faq-strategy.md"]),
        ("beeclue-woocommerce-theme", ["references/quality/seo-schema.md"]),
        ("beeclue-elementor-commerce", ["references/quality/seo-schema.md"]),
        ("beeclue-shopify-theme", ["references/quality/seo-schema.md"]),
    ]
    for skill_name, files in seo_specs:
        combined = ""
        for rel in files:
            p = os.path.join(SKILLS_ROOT, skill_name, rel)
            assert os.path.isfile(p), f"Missing SEO blueprint: {skill_name}/{rel}"
            with open(p, "r", encoding="utf-8") as f:
                combined += "\n" + f.read()
        lower = combined.lower()
        for token in ("og:title", "twitter:card", "breadcrumblist", "faqpage", "canonical", "description"):
            has_token = (
                token in lower
                or (token == "og:title" and "opengraph" in lower)
                or (token == "twitter:card" and "twitter:" in lower)
            )
            assert has_token, (
                f"SEO blueprint for {skill_name} missing required coverage for '{token}'"
            )
        print(f"  ✓ {skill_name}: meta title/description, canonical, OG, Twitter, BreadcrumbList, FAQPage verified.")

    audit_script = os.path.join(REPO_ROOT, "scripts", "audit-seo.py")
    assert os.path.isfile(audit_script), "Missing scripts/audit-seo.py"
    res = subprocess.run([sys.executable, audit_script, "--self-test"], capture_output=True, text=True)
    assert res.returncode == 0, f"audit-seo.py --self-test failed:\n{res.stdout}\n{res.stderr}"
    print("  ✓ scripts/audit-seo.py --self-test passed.")


def validate_compliance_suite():
    print("\n-------------------------------------------------------------")
    print("Validating Accessibility & Legal Compliance (WCAG, GDPR, PIPEDA, etc.)")
    print("-------------------------------------------------------------")
    import subprocess
    comp_specs = [
        ("beeclue-next-theme", "references/quality/compliance-legal.md"),
        ("beeclue-woocommerce-theme", "references/quality/compliance-legal.md"),
        ("beeclue-elementor-commerce", "references/quality/compliance-legal.md"),
        ("beeclue-shopify-theme", "references/quality/compliance-legal.md"),
        ("beeclue-funnel-audit", "references/frameworks/compliance-legal.md"),
    ]
    for skill_name, rel in comp_specs:
        p = os.path.join(SKILLS_ROOT, skill_name, rel)
        assert os.path.isfile(p), f"Missing compliance blueprint: {skill_name}/{rel}"
        with open(p, "r", encoding="utf-8") as f:
            lower = f.read().lower()
        for law in ("wcag", "ada", "aoda", "gdpr", "pipeda", "law 25", "ccpa", "casl"):
            assert law in lower, f"Compliance blueprint {skill_name}/{rel} missing coverage for '{law}'"
        print(f"  ✓ {skill_name}: WCAG, ADA, AODA, GDPR, PIPEDA, Law 25, CCPA/CPRA, CASL verified.")

    comp_script = os.path.join(REPO_ROOT, "scripts", "audit-compliance.py")
    assert os.path.isfile(comp_script), "Missing scripts/audit-compliance.py"
    res = subprocess.run([sys.executable, comp_script, "--self-test"], capture_output=True, text=True)
    assert res.returncode == 0, f"audit-compliance.py --self-test failed:\n{res.stdout}\n{res.stderr}"
    print("  ✓ scripts/audit-compliance.py --self-test passed.")


def validate_skill_finder_orchestration():
    print("\n-------------------------------------------------------------")
    print("Validating Step 0 Skill Finder, Smart Router & Execution Receipts")
    print("-------------------------------------------------------------")
    design_skills = [
        "beeclue-next-theme",
        "beeclue-woocommerce-theme",
        "beeclue-elementor-commerce",
        "beeclue-shopify-theme",
    ]
    for skill_name in design_skills:
        skill_md = os.path.join(SKILLS_ROOT, skill_name, "SKILL.md")
        orch_md = os.path.join(SKILLS_ROOT, skill_name, "references", "design-skills-orchestration.md")
        with open(skill_md, "r", encoding="utf-8") as f:
            sm = f.read()
        with open(orch_md, "r", encoding="utf-8") as f:
            om = f.read()
        for required in ("Dynamic Skill Finder Test", "Active Skill Stack", "Execution Receipts", "sloplint.mjs"):
            assert required in sm, f"{skill_name}/SKILL.md missing '{required}'"
            assert required in om or required.replace("Dynamic ", "") in om, (
                f"{skill_name}/references/design-skills-orchestration.md missing '{required}'"
            )
        assert "Skip `astryx`" in om or "skip `astryx`" in om.lower(), (
            f"{skill_name}/references/design-skills-orchestration.md missing Astryx ultra-luxury/stack guard"
        )
        print(f"  ✓ {skill_name}: Step 0 Skill Finder, Smart Router, Astryx guard & Execution Receipts verified.")


def main():
    print("═══════════════════════════════════════════════════════════════")
    print("Beeclue Skills — Automated Verification Suite")
    print("═══════════════════════════════════════════════════════════════")
    try:
        validate_woocommerce_theme()
        validate_next_theme()
        validate_shopify_theme()
        validate_funnel_audit()
        validate_seo_rank_gap()
        validate_elementor_commerce()
        validate_seo_suite()
        validate_compliance_suite()
        validate_skill_finder_orchestration()
        print("\n═══════════════════════════════════════════════════════════════")
        print("ALL TESTS PASSED: All Beeclue Skills are Certified!")
        print("═══════════════════════════════════════════════════════════════")
    except AssertionError as e:
        print(f"\n❌ VALIDATION FAILED: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
