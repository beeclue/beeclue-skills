# Beeclue Reels v1.0

Plan a first Instagram Reel, develop a customer-specific creative blueprint, or review a new cut against an earlier version. The skill uses the active customer's materials and keeps their profile in their own project.

## Install

```sh
npx skills add beeclue/beeclue-skills --skill beeclue-reels --agent codex
```

## Try it

- **New brand** — “Use $beeclue-reels to interview me about my bakery and build a blueprint. Ask about anything missing from my brief.”
- **Creative direction** — “Use $beeclue-reels to pitch three visual treatments for the same 30-second bakery story. Stop at the concept boards.”
- **Production** — “Use $beeclue-reels to produce our chosen concept with the project’s local tools. Save a new version and review subtitle timing.”
- **Comparison** — “Use $beeclue-reels to compare these two cuts at matching timestamps. Keep the originals intact.”

## Scope

This is a guidance skill. Rendering requires a separate production environment. The package includes [onboarding](references/discovery.md) and [production checks](references/production.md). It ships without customer blueprints, brand assets, media, rendering scripts or credentials.

## Review checklist

For a new customer, verify that the agent asks about missing brand decisions and records open questions. For a returning customer, check that it reuses confirmed preferences and keeps experiments separate. A review-only request should leave the source files unchanged.
