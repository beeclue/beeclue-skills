# Automated Elementor Template Seeding with WP-CLI

This reference provides the automation blueprints to seed pre-designed luxury Elementor section templates and complete page layouts into any WordPress site using **WP-CLI** and Free Elementor.

---

## 1. How Elementor Stores Templates in WordPress

Elementor stores template sections, containers, and pages as custom posts with post type `elementor_library`:

| Post Meta Key | Required Value | Description |
| :--- | :--- | :--- |
| `_elementor_edit_mode` | `"builder"` | Informs Elementor that the post was created in the builder |
| `_elementor_template_type` | `"section"`, `"container"`, or `"page"` | The template category shown in Elementor Library |
| `_elementor_version` | e.g. `"3.24.0"` | The Elementor version compatibility string |
| `_elementor_data` | `[{"id":"...", "elType":"...", ...}]` | JSON string of the layout tree and widget settings |

---

## 2. WP-CLI Seeding Script: Seeding a Bespoke Hero Chapter

```bash
#!/usr/bin/env bash
# Seed an Editorial Hero Section into Elementor Library
WP_PATH="/var/www/html"

# 1. Create the post in elementor_library
TEMPLATE_ID=$(wp post create \
  --path="$WP_PATH" \
  --post_type=elementor_library \
  --post_title="[BeeClue] Editorial Asymmetrical Hero" \
  --post_status=publish \
  --porcelain)

# 2. Assign Elementor Builder Metadata
wp post meta set "$TEMPLATE_ID" _elementor_edit_mode "builder" --path="$WP_PATH"
wp post meta set "$TEMPLATE_ID" _elementor_template_type "section" --path="$WP_PATH"
wp post meta set "$TEMPLATE_ID" _elementor_version "3.24.0" --path="$WP_PATH"

# 3. Inject Layout JSON (Flexbox Container with Heading, Description & Button)
cat << 'EOF' > /tmp/elementor_hero_data.json
[
  {
    "id": "beeclue_hero_container",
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
        "id": "hero_text_col",
        "elType": "container",
        "isInner": true,
        "settings": {
          "width": { "unit": "%", "size": 55 },
          "flex_direction": "column"
        },
        "elements": [
          {
            "id": "hero_eyebrow",
            "elType": "widget",
            "widgetType": "heading",
            "settings": {
              "title": "Maison de Haute Horlogerie",
              "header_size": "span",
              "typography_typography": "custom",
              "typography_font_size": { "unit": "rem", "size": 0.875 },
              "typography_letter_spacing": { "unit": "px", "size": 2.5 },
              "typography_text_transform": "uppercase",
              "title_color": "#C8602A"
            }
          },
          {
            "id": "hero_headline",
            "elType": "widget",
            "widgetType": "heading",
            "settings": {
              "title": "Sculpted by hand. Governed by time.",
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
              "text": "Explore The 2026 Collection",
              "link": { "url": "/shop" },
              "size": "md",
              "button_text_color": "#FFFFFF",
              "background_color": "#1B1816",
              "border_radius": { "unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": true }
            }
          }
        ]
      }
    ]
  }
]
EOF

wp post meta set "$TEMPLATE_ID" _elementor_data "$(cat /tmp/elementor_hero_data.json)" --path="$WP_PATH"
rm -f /tmp/elementor_hero_data.json

echo "✓ Successfully seeded Elementor Section: ID $TEMPLATE_ID"
```

---

## 3. Creating Full Pages Composed of Elementor Sections

To create a full Elementor homepage composed of multiple seeded sections:

```bash
# Create the page
PAGE_ID=$(wp post create \
  --path="$WP_PATH" \
  --post_type=page \
  --post_title="Flagship Home" \
  --post_status=publish \
  --page_template=template-elementor.php \
  --porcelain)

wp post meta set "$PAGE_ID" _elementor_edit_mode "builder" --path="$WP_PATH"
wp post meta set "$PAGE_ID" _elementor_template_type "page" --path="$WP_PATH"
wp post meta set "$PAGE_ID" _elementor_version "3.24.0" --path="$WP_PATH"

# Set as static front page
wp option update show_on_front page --path="$WP_PATH"
wp option update page_on_front "$PAGE_ID" --path="$WP_PATH"
```
