---
phase: 03-wave5-surgical-deploy
plan: 01
subsystem: deploy
tags:
  - novamira-approvals
  - backup
  - wave5
  - adsense
  - preflight
provides:
  - Tilføjet backups/ til .gitignore og verificeret 0 staged backup-filer i git
  - Komplet gitignoreret lokal JSON-backup i backups/live-20261210/ (21 gyldige JSON-filer: 17 posts, 10 sider, plugins, 12 medier, manifest)
  - Første Bølge 5-mutation staged i Novamira-sandkassen (wp-content/novamira-sandbox/warpstorm-adsense-1.4.0.zip) og afventer ejer-godkendelse i Novamira > AI Activity
  - Afdækket live-drift på WPCode snippet 229 (site-wide AdSense pub-3051998776166018), Ads.txt Manager og Extendable global-styles-inline-css
affects:
  - Phase 3 (afventer ejerens godkendelse i Novamira > AI Activity før resterende Bølge 5-udrulning)
  - Phase 4 (afklaring af AdSense publisher-ID og deaktivering af site-wide WPCode snippet 229 på 40K-sider)
tech-stack:
  added: []
  patterns:
    - Read-only preflight + fuld lokal JSON-backup før første skrivning
    - Novamira v2 AI Approvals respekt (pending_confirmation stopper kørsel uden dublet-spam)
key-files:
  created:
    - .planning/phases/03-wave5-surgical-deploy/03-01-PLAN.md
    - .planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md
  modified:
    - .gitignore
    - docs/ROADMAP.md
    - .planning/ROADMAP.md
    - .planning/STATE.md
    - .planning/state.json
key-decisions:
  - "Stoppet straks ved state: pending_confirmation fra novamira/run-wp-cli (request_id: 03bedefc2abeea465ebddc2b5a9ade7a) uden forsøg på omgåelse eller ekstra kø-kald."
  - "Ikke overskrevet /privacy-policy/ (ID 15, 1.756 B live) eller /contact/ (ID 13, 252 B live) med kortere payloads fra payloads-final/."
  - "Dokumenteret kritisk AdSense publisher-ID-drift mellem live (WPCode snippet 229 + Ads.txt Manager: pub-3051998776166018) og repoets warpstorm-adsense v1.4.0 (pub-8388762344150338)."
duration: 12min
completed: 2026-12-10
status: awaiting_owner_approval
---

# Phase 3 Plan 01: Bølge 5 Kirurgisk Deploy — Backup & Novamira AI Approvals Summary

**Fuld lokal JSON-backup (`backups/live-20261210/`, 21 filer) er taget og verificeret, `warpstorm-adsense.zip` (`v1.4.0`, `1.599 B`) er uploadet til Novamira-sandkassen, og plugin-installationen afventer ejerens godkendelse i `Novamira > AI Activity` (`state: "pending_confirmation"`, `request_id: 03bedefc2abeea465ebddc2b5a9ade7a`) — med nul ændringer på live posts, sider, aktive plugins eller medier.**

## Novamira AI Approvals Status (Handling påkrævet af ejer)

- **Bekræftelseslink:** https://warpstorm.online/wp-admin/admin.php?page=novamira-ai-activity&request=03bedefc2abeea465ebddc2b5a9ade7a
- **Generel AI Activity-oversigt:** https://warpstorm.online/wp-admin/admin.php?page=novamira-ai-activity
- **Novamira confirmation `request_id`:** `03bedefc2abeea465ebddc2b5a9ade7a` (`state: "pending_confirmation"`, `attention: 9`, `cutoff: 8`)
- **Agent `novamira_review.request_id`:** `wave5-surgical-20261210`
- **Staged arkiv på server (ikke installeret endnu):** `wp-content/novamira-sandbox/warpstorm-adsense-1.4.0.zip` (`1.599 B`, uploadet via `novamira/create-upload-link` + `PUT`, `group_id: 0402d658412d952e00f0e6ad2c6df83a`)
- **Afventende handling:** `novamira/run-wp-cli` → `["plugin", "install", "/var/www/warpstorm.dk/warpstorm.online/wp-content/novamira-sandbox/warpstorm-adsense-1.4.0.zip", "--force", "--activate"]`
- **Verificeret via `novamira/confirmation-status`:** Bekræftet som eneste åbne anmodning (`state: "pending_confirmation"`, oprettet `2026-12-10T12:15:14Z`). Ingen yderligere muterende kald blev sendt.

## Lokal JSON-backup (`backups/live-20261210/`, gitignoreret)

Samtlige 21 JSON-filer er skrevet, læst tilbage og valideret som ikke-tom gyldig JSON (`backups/` tilføjet `.gitignore`):

| Indhold | Fil(er) | Omfang |
|---|---|---|
| 17 Bølge 5-posts | `post-19-best-warhammer-40k-army-for-beginners.json` .. `post-54-what-is-the-warpstorm.json` | Rå `content`, `content_hash`, `featured_media`, Rank Math SEO-meta, `_warpstorm_disable_ads` og taksonomi-termer |
| 10 sider | `pages.json` (`25.964 B`) | Liste + fuld individuel `content`/`content_hash` og SEO-meta for `ID 13, 14, 15, 16, 17, 18, 78, 79, 161, 212` |
| Plugins | `plugins.json` (`17.498 B`) | 23 installerede plugins + 2 drop-ins (`advanced-cache.php`, `object-cache.php`) |
| Mediebibliotek | `media-before.json` (`3.267 B`) | Alle 12 eksisterende JPG-vedhæftninger (`ID 163–174`) |
| Manifest | `manifest.json` (`23.291 B`) | Tidsstempel, site-info, byte-størrelser og opsummering |

## Vigtige live-fund fra Step 1–3 (før deploy fortsættes)

1. **AdSense publisher-ID-drift & site-wide WPCode snippet `229` (kritisk IP-fund):**
   - På live kører **WPCode Lite** et aktivt `site_wide_header`-snippet **`ID 229`** (*"Google AdSense · Warpstorm · …6018"*, opdateret `2026-12-08T23:10:07Z`), som injicerer `ca-pub-3051998776166018` på **alle** sider — verificeret via `curl` på `/best-warhammer-40k-army-for-beginners/`! Samtidig serverer `Ads.txt Manager` `google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0`.
   - Repoets `adsense/warpstorm-adsense/warpstorm-adsense.php` (`v1.4.0`) bruger derimod det ældre ID `ca-pub-8388762344150338` (fra inaktivt snippet `121`).
   - **Konsekvens:** Når Phase 3 fortsættes, bør Henning bekræfte om `pub-3051998776166018` er det autoritative AdSense-ID (så `warpstorm-adsense.php` opdateres til `6018`), og **WPCode snippet `229` skal deaktiveres**, så 40K-begynderguider reelt holdes fri for AdSense.
2. **`_warpstorm_disable_ads` & kategorier på `ID 19–23`:**
   - Begynder-posts `19–23` har kategorierne `getting-started`, `guides`, `armies` (ikke `warhammer-40k`) og aktuelt `_warpstorm_disable_ads = ""`. Slug-regex i `v1.4.0` fanger `19–23`, men ved Step 4d bør `_warpstorm_disable_ads = "1"` sættes eksplicit på `ID 19–23`.
3. **Billed-URL'er & Extendable featured image:**
   - Repoets `html/*.html` og `html-v2/*.html` bruger `/wp-content/uploads/IMAGE-*.webp` og `/wp-content/uploads/featured/*.webp` af hensyn til `tools/verify.py`. Ved live-udrulning skal både `<img src>` og JSON-LD `"image"` omskrives til de faktiske uploadede `source_url`'er (typisk `/wp-content/uploads/2026/12/<filnavn>.webp`).
   - Bemærk også at Extendable viser `featured_media` øverst på enkeltposts (`ID 19–23` har i dag fjernet det første inline-billede i live-HTML for at undgå duplikat øverst).
4. **Live `/privacy-policy/` (`ID 15`) og `/contact/` (`ID 13`):**
   - `ID 15` (`1.756 B` live) er langt rigere og nyere (16/11 GDPR-tekst) end `payloads-final/json/page-6-privacy-policy.json` (`399 B`) og må ikke overskrives i Bølge 5.
5. **Extendable Global Styles CSS:**
   - Live `global-styles-inline-css` indeholder allerede ældre `DARK INDUSTRIAL & COSMIC RIFT THEME`-regler, mens `warpstorm-setup` `v2.1.0` lægger den rensede, mobilvenlige `dark-industrial.css` på som enqueueet stylesheet (`ws-dark-industrial`).

## Næste skridt (efter godkendelse i `Novamira > AI Activity`)

1. Ejer klikker på bekræftelseslinket for `03bedefc2abeea465ebddc2b5a9ade7a` i **Novamira → AI Activity** (og overvejer evt. lavere approval-niveau / bekræfter `pub-3051998776166018` vs. `pub-8388762344150338` + deaktivering af WPCode snippet `229`).
2. Næste agent-pas henter resultatet via `novamira/confirmation-status`, rydder `wp-content/novamira-sandbox/warpstorm-adsense-1.4.0.zip` op via `novamira/delete-file`, og udfører Step 4a (`warpstorm-setup.zip` `v2.1.0`), Step 4b (24 WebP-billeder + `uploaded-media-map.json`), Step 4c (canary på `ID 46`), Step 4d (16 øvrige posts), Step 4e (W3TC cache flush + live HTTP 200 / AdSense-ekskluderingstjek) og Step 4f (`03-02-SUMMARY.md`).
