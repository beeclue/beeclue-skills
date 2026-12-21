# SEO Architecture & JSON-LD Structured Data

Every BeeClue Shopify storefront is architected for maximum organic search indexing and rich snippet visibility across Google and modern AI search engines.

---

## 1. Dynamic JSON-LD Schema Snippet (`snippets/json-ld.liquid`)

Rendered in `layout/theme.liquid` via `{% render 'json-ld' %}`:

```liquid
{%- comment -%}
  Dynamic JSON-LD Structured Data Engine
{%- endcomment -%}

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": {{ shop.name | json }},
  "url": {{ shop.url | append: page.url | json }},
  {% if settings.logo != blank %}
    "logo": {{ settings.logo | image_url: width: 500 | prepend: 'https:' | json }},
  {% endif %}
  "sameAs": [
    {{ settings.social_instagram_link | json }},
    {{ settings.social_facebook_link | json }},
    {{ settings.social_twitter_link | json }}
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": {{ shop.name | json }},
  "url": {{ shop.url | json }},
  "potentialAction": {
    "@type": "SearchAction",
    "target": {{ shop.url | append: routes.search_url | append: '?q={search_term_string}' | json }},
    "query-input": "required name=search_term_string"
  }
}
</script>

{%- if request.page_type == 'product' -%}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": {{ product.title | json }},
  "description": {{ product.description | strip_html | truncatewords: 60 | json }},
  "image": [
    {{ product.featured_image | image_url: width: 1200 | prepend: 'https:' | json }}
  ],
  "sku": {{ product.selected_or_first_available_variant.sku | default: product.id | json }},
  "brand": {
    "@type": "Brand",
    "name": {{ product.vendor | default: shop.name | json }}
  },
  "offers": [
    {%- for variant in product.variants -%}
      {
        "@type": "Offer",
        "name": {{ variant.title | json }},
        "price": {{ variant.price | divided_by: 100.00 | json }},
        "priceCurrency": {{ cart.currency.iso_code | json }},
        "availability": "{% if variant.available %}https://schema.org/InStock{% else %}https://schema.org/OutOfStock{% endif %}",
        "url": {{ shop.url | append: variant.url | json }},
        "sku": {{ variant.sku | default: variant.id | json }}
      }{%- unless forloop.last -%},{%- endunless -%}
    {%- endfor -%}
  ]
}
</script>
{%- endif -%}

{%- if request.page_type == 'article' -%}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": {{ article.title | json }},
  "image": [
    {{ article.image | image_url: width: 1200 | prepend: 'https:' | json }}
  ],
  "datePublished": {{ article.published_at | date: '%Y-%m-%dT%H:%M:%SZ' | json }},
  "dateModified": {{ article.updated_at | default: article.published_at | date: '%Y-%m-%dT%H:%M:%SZ' | json }},
  "author": {
    "@type": "Person",
    "name": {{ article.author | json }}
  },
  "publisher": {
    "@type": "Organization",
    "name": {{ shop.name | json }}
  }
}
</script>
{%- endif -%}

{%- unless request.page_type == 'index' -%}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": {{ 'general.breadcrumbs.home' | t | default: 'Home' | json }},
      "item": {{ shop.url | json }}
    }
    {%- if request.page_type == 'product' and collection -%}
      ,{
        "@type": "ListItem",
        "position": 2,
        "name": {{ collection.title | json }},
        "item": {{ shop.url | append: collection.url | json }}
      }
      ,{
        "@type": "ListItem",
        "position": 3,
        "name": {{ product.title | json }},
        "item": {{ canonical_url | json }}
      }
    {%- elsif request.page_type == 'collection' -%}
      ,{
        "@type": "ListItem",
        "position": 2,
        "name": {{ collection.title | json }},
        "item": {{ canonical_url | json }}
      }
    {%- else -%}
      ,{
        "@type": "ListItem",
        "position": 2,
        "name": {{ page_title | json }},
        "item": {{ canonical_url | json }}
      }
    {%- endif -%}
  ]
}
</script>
{%- endunless -%}
```

---

## 2. Open Graph & Twitter Card Meta Tags (`snippets/social-meta-tags.liquid`)

Render in `layout/theme.liquid` inside `<head>` via `{% render 'social-meta-tags' %}`:

```liquid
{%- assign og_title = page_title | default: shop.name -%}
{%- assign og_url = canonical_url | default: request.origin -%}
{%- assign og_description = page_description | default: shop.description | default: shop.name -%}
{%- assign og_type = 'website' -%}

{%- if request.page_type == 'product' -%}
  {%- assign og_type = 'product' -%}
{%- elsif request.page_type == 'article' -%}
  {%- assign og_type = 'article' -%}
{%- endif -%}

<meta property="og:site_name" content="{{ shop.name | escape }}">
<meta property="og:url" content="{{ og_url | escape }}">
<meta property="og:title" content="{{ og_title | escape }}">
<meta property="og:type" content="{{ og_type }}">
<meta property="og:description" content="{{ og_description | strip_html | truncate: 160 | escape }}">
{%- if page_image -%}
  <meta property="og:image" content="https:{{ page_image | image_url: width: 1200 }}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
{%- endif -%}

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{{ og_title | escape }}">
<meta name="twitter:description" content="{{ og_description | strip_html | truncate: 160 | escape }}">
{%- if page_image -%}
  <meta name="twitter:image" content="https:{{ page_image | image_url: width: 1200 }}">
{%- endif -%}
```

---

## 3. Per-Page Meta Title & Description Strategy + `FAQPage` Schema

1. **Unique Per-Page Meta Titles (50–60 chars) & Descriptions (140–160 chars)**: Configure SEO fields in Shopify Admin (`metafields` / template copy / `en.default.json`) for Home, Collections, Products, Articles, and FAQ pages.
2. **Paired `FAQPage` JSON-LD (`sections/faq-accordion.liquid`)**: Generate the `FAQPage` `<script type="application/ld+json">` loop directly from `section.blocks` inside `sections/faq-accordion.liquid` so visible Q&A blocks and Schema.org markup stay 100% synchronized.

---

## 4. Automated SEO Verification Gate

Run the automated SEO audit against your `shopify theme dev` preview URLs before certifying:

```bash
python3 scripts/audit-seo.py --url http://127.0.0.1:9292 http://127.0.0.1:9292/collections/all http://127.0.0.1:9292/pages/faq
```
