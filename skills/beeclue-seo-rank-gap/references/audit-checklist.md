# Audit Checklist

Use this for every site in the comparison (the user's site and each competitor), in both audit and re-check modes. Using the same criteria every time is what makes before/after comparisons meaningful.

## Contents
- Competitor selection
- Fetch plan per site
- Factors and scoring
- Authority and trust signals (estimation methods)
- Own-site GSC factors
- Tool limits and fallbacks

## Competitor selection

1. Run 2 to 3 searches with different phrasings, always including the location: "[keyword] [city]", "best [service] [city]", "[service] company [city]".
2. Walk the organic results top to bottom and keep results that are **direct business competitors**: companies selling the same service to the same kind of customer.
3. Skip and record separately as "SERP landscape": directories (Clutch, Yelp, YellowPages, etc.), marketplaces, review sites, listicle/blog articles, news, forums, social profiles, and the user's own site.
4. Prefer sites that appear in more than one of the searches. A site ranking in all phrasings is a more reliable "doing best" signal than one that appears once.
5. Take the top 3 that remain. If fewer than 3 direct competitors appear, use as many as you found and say so.
6. Note the approximate rank position each held in the first search, as `[Estimated]`.

## Fetch plan per site

Fetch these pages (3 to 5 per site is enough):

1. Homepage
2. The page that best matches the target keyword (a service page, or the homepage if none exists; note if none exists, which is itself a finding)
3. One supporting page: about, a second service page, or a case study
4. `/sitemap.xml` and `/robots.txt` (see fallbacks below if the fetch is rejected)

Record for each page: title tag, meta description, H1, H2 list, approximate word count, JSON-LD schema types present, internal link count to key pages, primary calls to action, and visible trust signals.

## Factors and scoring

Score each factor 0, 1, or 2 per site (0 = absent or poor, 1 = present but weak, 2 = strong). Record the evidence for each score in one line. Total the scores for a quick comparison, but the written evidence matters more than the total.

**Relevance and on-page**
1. Title tag targets the keyword and location naturally
2. H1 and heading structure match search intent
3. A dedicated page exists for the target keyword (not just the homepage)
4. Content depth and specificity (covers process, pricing signals, FAQs, proof, not just generic copy)
5. Location signals on the page (city and region mentioned, service area, local address, location landing pages)
6. Meta description is compelling and relevant (affects CTR)

**Structure and technical** (as far as observable)
7. Structured data: Organization or LocalBusiness, Service, FAQ, Review schema present and valid-looking
8. Site architecture: clear service pages, logical internal linking, reasonable URL structure
9. Sitemap exists, is referenced in robots.txt, and lists the key pages
10. Crawlability: no accidental noindex, no blocking in robots.txt, pages return 200
11. HTTPS and canonical tags correct
12. Mobile and speed indicators (viewport tag, image weight clues, heavy scripts). Mark true speed as `[Not measured]` and recommend PageSpeed Insights for the real numbers

**Authority and trust**
13. Reviews and testimonials visible on site (count and quality)
14. Case studies, portfolio, or proof of results
15. Brand and mention footprint (see estimation methods below)
16. Quality of inbound references visible through search (see below)
17. Presence in relevant directories and profiles (Google Business Profile, industry directories)

**Content and freshness**
18. Blog or resource content related to the topic, and its recency
19. Content breadth: number of indexed pages as a rough size proxy
20. Evidence of ongoing maintenance (recent dates, updated copyright year, recent posts)

**Conversion** (affects how well rankings turn into leads, noted but not scored as a ranking factor)
- Clear CTA above the fold, contact options, forms, phone number visible

## Authority and trust signals (estimation methods)

True backlink data is not available through these tools. Use the following indirect methods and label results `[Estimated]`:

- Search `"brand name"` and `"domain.com"` (excluding the domain itself) to gauge how often the brand is mentioned elsewhere and in what kind of sources (news, directories, industry sites, social).
- Search `site:domain.com` for a rough count of indexed pages. Treat the number as approximate.
- Search for the brand plus "reviews" to see presence on review platforms.
- Check whether the site appears in relevant "best of" listicles for the keyword and location.
- Note the age of the business or domain if stated on the site (for example "since 2012"). Domain age alone is weak evidence, so mention it only as context.

Say plainly that these are rough signals. If the user needs real backlink data, suggest a dedicated backlink checker as a follow-up.

## Own-site GSC factors

For the user's site only, add these from Search Console:

- Average position, impressions, clicks, CTR for each target keyword (last 90 days, with the prior 90 days for trend)
- Top 10 queries and top 10 pages by clicks
- Queries ranking at positions 4 to 20 with meaningful impressions (opportunities)
- Pages with high impressions and CTR under about 2 percent (snippet problems)
- Indexing and sitemap status if exposed by the tools
- Whether the page you believe should rank for the keyword is the page Google actually shows (query-to-page mapping). Mismatches, such as the homepage ranking where a service page should, are a common cause of weak rankings.

## Tool limits and fallbacks

- `web_fetch` may reject URLs that were not provided by the user or returned by search. If `/sitemap.xml` or `/robots.txt` is rejected, say so and fall back to `site:domain.com` searches for an index-size estimate, and mark sitemap and robots findings `[Not measured]`.
- Pages that require JavaScript to render may fetch as nearly empty. If a fetched page looks suspiciously thin, note that the content may be client-rendered and that search engines may or may not see it as the user sees it. This is a finding worth flagging for the user's own site.
- If a competitor page cannot be fetched at all (blocked, login wall), record it as `[Not measured]` and use search snippets instead.
- Search results are not personalized to the user's physical location. State this limitation once.
