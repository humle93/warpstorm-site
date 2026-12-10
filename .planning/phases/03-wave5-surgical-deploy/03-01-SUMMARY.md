---
phase: 03-wave5-surgical-deploy
plan: 01
subsystem: deploy
tags:
  - novamira-approvals
  - backup
  - wave5
  - webp
  - rank-math
  - json-ld
  - adsense
  - preflight
provides:
  - Tilføjet backups/ til .gitignore og verificeret 0 staged backup-filer i git
  - Komplet gitignoreret lokal JSON-backup i backups/live-20261210/ (21 gyldige JSON-filer: 17 posts, 10 sider, plugins, 12 medier, manifest)
  - Uploadet og HTTP-200-verificeret alle 24 Bølge 5 WebP-billeder (ID 265–288) med kortlagt backups/live-20261210/uploaded-media-map.json
  - Udrullet og live-verificeret canary ID 46 (best-hobby-tools) + øvrige 16 Bølge 5-posts (ID 19–23, 43–45, 47–54) med live WebP-URL'er, featured_media uden top-hero-duplikat, Article/FAQPage/HowTo JSON-LD og Rank Math-metadata
  - Sat _warpstorm_disable_ads = "1" eksplicit på alle 5 begynder-posts (ID 19–23) og flushet W3TC-cache
affects:
  - Phase 3 Plan 03-02 (resterende manuel ejer-upload i wp-admin af warpstorm-adsense.zip v1.4.0 + warpstorm-setup.zip v2.1.0 & deaktivering af WPCode snippet 229)
  - Phase 4 (GDPR CMP-hook + offentlig kontaktvej på /contact/)
tech-stack:
  added: []
  patterns:
    - Read-only preflight + fuld lokal JSON-backup før første skrivning
    - Idempotent WebP-upload via royal-mcp/wp-upload-media (if_exists=reuse) + curl HTTP 200 image/webp check
    - Kirurgisk canary-først deploy (ID 46) med Extendable featured_media-deduplikering i live-payloaden (uden at ændre repoets html/ og html-v2/)
key-files:
  created:
    - .planning/phases/03-wave5-surgical-deploy/03-01-PLAN.md
    - .planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md
    - .planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md
  modified:
    - .gitignore
    - docs/ROADMAP.md
    - articles/00-status.md
    - README.md
    - .planning/ROADMAP.md
    - .planning/STATE.md
    - .planning/state.json
key-decisions:
  - "Indhold og medier (24 WebP + 17 posts + Rank Math + _warpstorm_disable_ads = '1' på 19–23) udrullet og verificeret live 10/12 under novamira_review.request_id='w5content'."
  - "Plugin-zips (warpstorm-adsense v1.4.0 og warpstorm-setup v2.1.0) efterladt urørt på live til manuel wp-admin upload (Plan 03-02), da Novamira 2.0.2 på PHP 8.5.13 har en kendt Unknown named parameter $group-fejl i novamira/confirmation-status på request_id 03bedefc2abeea465ebddc2b5a9ade7a."
  - "Ikke overskrevet /privacy-policy/ (ID 15, 1.756 B live) eller /contact/ (ID 13, 252 B live)."
  - "Extendable renderer automatisk featured_media øverst på enkeltposts; derfor fjernes kun det øverste hero-<figure> i live-payloaden til WordPress mens repoets html/ og html-v2/ forbliver uændrede for verify.py."
duration: 32min
completed: 2026-12-10
status: completed_content_and_media
---

# Phase 3 Plan 01: Bølge 5 Backup, 24 WebP-medier & 17 Posts Live-udrulning — Summary

**Alle 24 Bølge 5 WebP-billeder (`ID 265–288`) og alle 17 Bølge 5-posts (`ID 19–23`, `43–54`) er udrullet og verificeret live den 10. december 2026 med renset AdSense-only HTML, `Article`/`FAQPage` (+ `HowTo`) JSON-LD, opdateret Rank Math-metadata, `featured_media` uden top-hero-duplikat og `_warpstorm_disable_ads = "1"` på begynder-guides (`19–23`) — mens manuel `wp-admin` upload af `warpstorm-adsense.zip` (`v1.4.0`) + `warpstorm-setup.zip` (`v2.1.0`) og deaktivering af WPCode snippet `229` er udskilt til Plan `03-02`.**

## Live-udrullet & Verificeret (10/12 2026)

1. **Lokal JSON-backup (`backups/live-20261210/`, gitignoreret):**
   - 21 backup-JSON'er (`post-19..23`, `post-43..54`, `pages.json`, `plugins.json`, `media-before.json`, `manifest.json`) + `uploaded-media-map.json` (24 WebP-kortlægninger). `git status` viser 0 backup-filer.
2. **Step 4b — 24 Bølge 5 WebP-medier uploadet (`ID 265–288`):**
   - 12 begynder-WebP'er (`IMAGE-01-beginner-army-guide.webp` .. `IMAGE-12-necrons-list.webp`, `ID 266–277`).
   - 12 Workbench/Lore featured WebP'er (`best-hobby-tools.webp` = `ID 265`; øvrige `43–45`, `47–54` = `ID 278–288`).
   - Samtlige 24 URL'er under `/wp-content/uploads/2026/12/*.webp` verificeret via `curl -sSI` → `24/24 HTTP/2 200` (`content-type: image/webp`).
3. **Step 4c — Canary Deploy på `ID 46` (`best-hobby-tools`):**
   - HTML fra `html-v2/best-hobby-tools.html` omskrevet med live `source_url` (`ID 265`), pakket i `<!-- wp:html -->`, med duplikeret øverste hero-`<figure>` fjernet i live-payloaden så Extendables `wp-block-post-featured-image` viser billedet præcis én gang øverst.
   - Rank Math SEO opdateret (`Best Hobby Tools for Miniature Painting | Warpstorm`, `134` tegns description, focus keyword `miniature painting tools`), cache flushet (`steamgears-tools/flush-caches`), og live-verificeret på både `?nocache=...` og kanonisk URL: `HTTP 200`, `1` `<h1>` (`0` i `.entry-content`), `1` hero `<img>` (`0` i `.entry-content`), `Article`+`HowTo`+`FAQPage` JSON-LD med HTTP-200 WebP `"image"`, `0` `/go/`, `0` affiliate-rester, `0` GW-produktnavne.
4. **Step 4d & 4e — Resterende 16 Bølge 5-posts (`ID 19–23`, `43–45`, `47–54`) & Fuld Live-verifikation:**
   - Alle 11 øvrige Workbench/Lore-posts (`43–45`, `47–54`) og 5 begynder-posts (`19–23`) opdateret med live WebP-URL'er (inkl. sekundære billeder `IMAGE-02, 03, 04, 06, 07, 10, 12` i `19, 20, 22, 23`), `featured_media` (`19→266`, `20→270`, `21→273`, `22→274`, `23→276`) og Rank Math-metadata fra `meta-updates/post-*.json`.
   - `_warpstorm_disable_ads = "1"` sat eksplicit og verificeret i databasen på alle 5 begynder-posts (`19–23`).
   - W3TC-cache flushet; alle 17 Wave 5 URL'er + `/`, `/workbench/` og `/lore/` (`20/20`) returnerer `HTTP 200`, `0` `/go/`-links, `0` affiliate-rester, gyldig JSON-LD og `HTTP 200` WebP-billeder.
   - Sider `ID 13` (`/contact/`), `ID 15` (`/privacy-policy/`), bruger `ID 1`, plugin `novamira` (`2.0.2`) og WPCode snippet `229` er bevaret urørt.

## Resterende Ejer-handling (Plan `03-02`: Manuel `wp-admin` Plugin-upload)

- **Årsag til manuel handling:** Novamira `2.0.2` på PHP `8.5.13` har en kendt `Unknown named parameter $group`-fejl i `novamira/confirmation-status` ved `attention: 9` plugin-installation (`request_id: 03bedefc2abeea465ebddc2b5a9ade7a`), så plugin-zips efterlades urørt til manuel upload i `wp-admin`.
- **Hvad Henning mangler at gøre i `wp-admin`:**
  1. Bekræft autoritativt AdSense publisher-ID: `ca-pub-3051998776166018` (brugt af aktivt WPCode snippet `229` + `Ads.txt Manager`) vs `ca-pub-8388762344150338` (pt. i `warpstorm-adsense.php` `v1.4.0`).
  2. Upload og aktivér `adsense/warpstorm-adsense.zip` (`v1.4.0`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) under **Plugins → Add New Plugin → Upload Plugin**.
  3. Deaktivér WPCode snippet `229`, så 40K-begynderguider (`ID 19–23`, som nu har `_warpstorm_disable_ads = "1"` live) ikke længere får site-wide AdSense-scripts.
