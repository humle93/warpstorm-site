# Warpstorm.online — business, keywords and AEO plan

**Date:** 17 Dec 2026 · **Site language:** English · **Documentation:** Danish.

## Business plan and IP boundary

Warpstorm combines beginner-facing Warhammer 40K content, model-agnostic hobby Workbench guides, and an original dark-sci-fi setting. The selected model is AdSense only on eligible non-GW content, with potential future digital products based solely on original Warpstorm IP. No affiliate links, `/go/` redirects, or WooCommerce. 40K beginner pages remain ad-free as configured; do not place third-party IP names, logos, images or product tables in the shop/gear surfaces. Keep the un-affiliated-with-Games-Workshop disclosure visible.

Latest content status (15 Dec): 22 posts published (the 20 previously live plus `wet-palette-diy` and `the-beacons`), 15 drafts and 10 pages. The 24 Wave 5 WebPs and 17 Wave 5 posts were live-verified on 10 Dec. The 15 Dec sitemap listed 31/32 working URLs; `/privacy-policy-2/` returned 404 while `/privacy-policy/` was live. CMP/consent, ad plugin activation, cache behavior and AdSense exclusion still need verification. Two Wave 6 articles (Wet Palette DIY and The Beacons) are published per 15 Dec post-status check. No fresh GSC baseline or verified AdSense earnings are documented. See [`ROADMAP.md`](ROADMAP.md) and [`articles/00-status.md`](../articles/00-status.md).

**Next business gates:** (1) resolve duplicate/404 privacy URL while preserving a redirect, (2) owner activates the current consent-safe plugins and disables the old WPCode ad loader, (3) verify CMP blocks ads/analytics before consent and that cache does not mix consent states, (4) verify no ads on 40K pages and ads only on eligible non-GW pages, (5) inspect indexing and capture GSC/GA4 baseline, (6) test original digital products only after demand and IP review. Do not count pageviews as earnings; use AdSense reports after approval.

Track monthly: eligible non-GW impressions, AdSense RPM/earnings, organic clicks by content silo, consent rate, indexed pages, and conversions on original digital products (if introduced). 40K SEO traffic is tracked separately from monetized inventory.

## Keyword clusters

No measured GSC query baseline is present in the latest evidence. The following are page/topic mappings from existing content, not ranked-volume opportunities:

| Cluster | Existing focus | Pages/topics | Monetization boundary |
|---|---|---|---|
| Beginner discovery | Warhammer 40K army/start/starter set/Space Marines/Necrons for beginners | `articles/01–05` | Organic discovery only; no ads or commercial gear tables |
| Hobby Workbench | miniature painting tools; easy weathering; airbrush for beginners; 3D printed terrain; glowing plasma; kitbashing; OSL; rust/battle damage; wet palette DIY | `articles-v2/` | AdSense eligible only after consent + page-level exclusion checks; no GW-specific commercial product tables |
| Original Warpstorm lore | what is the Warpstorm; Warp travel; factions; lost expeditions; The Beacons | `/lore/` cluster | Future original digital guides/products may be tested; no borrowed game IP |

Prioritize original Workbench and Lore pages for business value; retain beginner pages as an organic funnel with the no-ads configuration. Avoid creating more near-duplicate beginner articles until GSC reveals actual query coverage.

## AEO / content standards

- Start with a clear, self-contained answer, then give reproducible steps, materials, examples or original lore context.
- For Workbench how-to content, state tools/materials, sequence, likely failure points and safety notes; do not claim hands-on testing unless documented.
- For original Lore, make the setting's entities and terminology consistent across text, image captions and internal links.
- For Warhammer fan guides, keep non-affiliation disclosure and avoid commercial placements/ads; check current IP policy before expanding monetization.
- Use FAQ/HowTo schema only where it matches visible, useful content. AEO does not warrant extra schema. Search Console AI-performance and Bing citation reports are optional measurement surfaces, not rankings.

## Measurement checklist

1. Verify the 31 working sitemap URLs and remove the stale 404 URL from sitemap while retaining an appropriate redirect.
2. Verify AdSense and CMP after owner plugin action; test consent/no-consent states and cache separately.
3. Confirm ad exclusion on all 40K posts, including after cache purge.
4. Connect GSC/GA4 and record a first full 28-day baseline by page and query.
5. If available, record Google AI-feature performance and Bing AI citations separately from Search CTR.

**Sources:** `docs/ROADMAP.md` dated checks; `articles/00-status.md`; `deploy/RUNBOOK.md`; Google Search Central [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); Microsoft Bing [AI Performance preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/).

## 90-day decision cycle

Start day 0 after consent and eligible ad inventory are verified. Days 0–30: resolve the stale privacy URL and activate only the current consent-safe plugin build; test cache, consent states and 40K exclusions. Days 31–60: establish GSC/GA4 and AdSense baselines, then refresh existing non-GW Workbench/Lore pages with measurable impressions. Days 61–90: compare eligible-page earnings/RPM and documented costs; decide whether to maintain or expand original Lore/digital products. If consent, indexing or AdSense data is absent, mark **hold**. Warhammer 40K pages remain outside ad monetization.
