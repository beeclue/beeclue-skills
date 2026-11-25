# Bundled Elementor JSON Template Library

To support store owners and non-technical clients who prefer the WordPress Admin UI over running CLI scripts, every BeeClue Elementor theme scaffolds an `assets/elementor-templates/` directory containing export-ready `.json` files.

---

## 1. Directory Structure

```
beeclue-{random-word}-theme/
└── assets/
    └── elementor-templates/
        ├── 01-editorial-split-hero.json
        ├── 02-brand-provenance-chapter.json
        ├── 03-luxury-collection-showcase.json
        ├── 04-curated-editorial-journal.json
        └── 05-interactive-faq-accordion.json
```

Clients can import these directly via **WP Admin > Templates > Saved Templates > Import Templates**.

---

## 2. Standard Elementor Template JSON Specification

Each `.json` file adheres strictly to the official Elementor export schema:

```json
{
  "version": "0.4",
  "title": "[BeeClue] Editorial Split Hero",
  "type": "container",
  "content": [
    {
      "id": "beeclue_hero_root",
      "elType": "container",
      "isInner": false,
      "settings": {
        "flex_direction": "row",
        "flex_wrap": "wrap",
        "align_items": "center",
        "justify_content": "space-between",
        "padding": { "unit": "rem", "top": "6", "right": "3", "bottom": "6", "left": "3", "isLinked": false },
        "background_background": "classic",
        "background_color": "#F7F4EF"
      },
      "elements": [
        {
          "id": "hero_col_text",
          "elType": "container",
          "isInner": true,
          "settings": {
            "width": { "unit": "%", "size": 52 },
            "flex_direction": "column",
            "align_items": "flex-start"
          },
          "elements": [
            {
              "id": "hero_eyebrow",
              "elType": "widget",
              "widgetType": "heading",
              "settings": {
                "title": "Bespoke Horology",
                "header_size": "span",
                "typography_typography": "custom",
                "typography_font_size": { "unit": "rem", "size": 0.875 },
                "typography_letter_spacing": { "unit": "px", "size": 2.5 },
                "typography_text_transform": "uppercase",
                "title_color": "#C8602A"
              }
            },
            {
              "id": "hero_title",
              "elType": "widget",
              "widgetType": "heading",
              "settings": {
                "title": "Mastering the Art of Pure Time.",
                "header_size": "h1",
                "typography_typography": "custom",
                "typography_font_family": "Cormorant Garamond",
                "typography_font_size": { "unit": "rem", "size": 3.75 },
                "typography_line_height": { "unit": "em", "size": 1.1 },
                "title_color": "#1B1816"
              }
            },
            {
              "id": "hero_cta_btn",
              "elType": "widget",
              "widgetType": "button",
              "settings": {
                "text": "Discover Collection",
                "link": { "url": "/shop" },
                "size": "md",
                "button_text_color": "#FFFFFF",
                "background_color": "#1B1816",
                "border_radius": { "unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": true }
              }
            }
          ]
        },
        {
          "id": "hero_col_image",
          "elType": "container",
          "isInner": true,
          "settings": {
            "width": { "unit": "%", "size": 44 }
          },
          "elements": [
            {
              "id": "hero_feature_img",
              "elType": "widget",
              "widgetType": "image",
              "settings": {
                "image": {
                  "url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=1200&q=85"
                },
                "image_size": "full"
              }
            }
          ]
        }
      ]
    }
  ]
}
```

---

## 3. Automated One-Click Import via WP-CLI

You can batch-import all bundled templates during deployment with a simple loop:

```bash
TEMPLATE_DIR="wp-content/themes/beeclue-{random-word}-theme/assets/elementor-templates"

for file in "$TEMPLATE_DIR"/*.json; do
  [ -f "$file" ] || continue
  TITLE=$(grep -o '"title": "[^"]*' "$file" | head -1 | cut -d'"' -f4)
  CONTENT=$(python3 -c "import json; f=open('$file'); d=json.load(f); print(json.dumps(d.get('content', [])))")

  POST_ID=$(wp post create \
    --post_type=elementor_library \
    --post_title="$TITLE" \
    --post_status=publish \
    --porcelain)

  wp post meta set "$POST_ID" _elementor_edit_mode "builder"
  wp post meta set "$POST_ID" _elementor_template_type "container"
  wp post meta set "$POST_ID" _elementor_version "3.24.0"
  wp post meta set "$POST_ID" _elementor_data "$CONTENT"

  echo "✓ Imported $TITLE (ID: $POST_ID)"
done
```
