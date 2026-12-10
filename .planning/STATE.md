---
gsd_state_version: "1.0"
milestone: v1.4.0
current_phase: 03
current_phase_name: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner]
status: awaiting_manual_plugin_upload
stopped_at: "Phase 3 Plan 03-01 fuldført live (24 WebP-medier ID 265–288 + 17 posts HTML/JSON-LD/Rank Math/featured_media/_warpstorm_disable_ads='1'); Plan 03-02 afventer manuel wp-admin upload af warpstorm-adsense.zip v1.4.0 + warpstorm-setup.zip v2.1.0 & pub-ID-afklaring"
last_updated: "2026-12-10T15:07:00.000Z"
last_activity: 2026-12-10
last_activity_desc: Wave 5 24 WebP images and 17 posts deployed and verified live; manual wp-admin plugin zip upload remains in 03-02
state_head: d5bc575
progress:
  total_phases: 6
  completed_phases: 2
  total_plans: 10
  completed_plans: 3
  percent: 33
---

# Projektstatus (Project State)

## Project Reference

Se: `.planning/PROJECT.md` (opdateret 2026-12-10)

**Core value:** Praktiske, IP-sikre Warhammer 40K-begynderguides, hobbyvejledninger og originalt Warpstorm sci-fi-indhold på engelsk, finansieret via GW-sikker Google AdSense (`warpstorm-adsense` v1.4.0) på ikke-40K-indhold og senere egne digitale produkter — uden at bryde GW's IP eller overskrive live-ændringer.
**Current focus:** Phase 3 Plan `03-02` — Manuel ejer-upload i `wp-admin` af `warpstorm-adsense.zip` (`v1.4.0`) + `warpstorm-setup.zip` (`v2.1.0`) & WPCode snippet `229` afvikling (indhold + WebP + Rank Math fra `03-01` er live 10/12).

## Current Position

Phase: 03 of 6 (Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner])
Plan: 03-01 fuldført live (10/12); Plan 03-02 oprettet til manuel `wp-admin` plugin-upload
Status: In progress — 24 WebP + 17 posts live; awaiting owner manual wp-admin plugin upload
Last activity: 2026-12-10 — Alle 24 Bølge 5 WebP-billeder (`ID 265–288`) og alle 17 Bølge 5-posts (`ID 19–23`, `43–54`) udrullet og verificeret live (`HTTP 200`, JSON-LD, Rank Math, `featured_media`, `_warpstorm_disable_ads = "1"` på `19–23`)

Progress: [███░░░░░░░] 33%
Grundlag: 2 af 6 faser færdige (Phase 1–2) = 33 %; planer: 3 af 10 i `.planning/ROADMAP.md` (`01-01`, `02-01`, `03-01`) = 30 %

## Performance Metrics

**Velocity:**
- Total plans completed: 3
- Average duration: 22 min
- Total execution time: 1.08 hours

**By Phase:**

| Phase | Plans | Total | Avg/Plan |
|---|---|---|---|
| 1 | 1/1 | 18 min | 18 min |
| 2 | 1/1 | 15 min | 15 min |
| 3 | 1/2 | 32 min | 32 min (03-02 pending manual wp-admin plugin upload) |

*Opdateres efter hver gennemført plan*

## Accumulated Context

### Decisions

- [Phase 1]: Read-only live-audit viste 20 publicerede posts (`19–23`, `43–54`, `215–217`), 17 kladder (`231–257`), 10 sider og 12 JPG-medier (`163–174`).
- [Phase 1 / PR #4]: Den autoritative 29/11-beslutning i `docs/ROADMAP.md` (10/12) fastlægger **AdSense-only** på ikke-40K-indhold (`warpstorm-adsense` v1.4.0) + fremtidige egne digitale produkter; affiliate-konti og `/go/`-redirects er fravalgt.
- [Phase 2]: Bølge 6-guiderne *Wet Palette DIY* og *The Beacons* udarbejdes 100 % uden GW/40K-termer; *How to Paint Your First Miniature* (`ID 231`) forbeholdes menneskelig forfatning ved Henning i Phase 6.
- [Phase 3 / 03-01]: `backups/live-20261210/` (21 backup-JSON'er + `uploaded-media-map.json`) gitignoreret (`0` backup-filer i `git status`). Alle 24 WebP'er (`ID 265–288`) + alle 17 Bølge 5-posts (`19–23`, `43–54`) udrullet via canary `ID 46`, med Extendable top-hero-deduplikering i live-payloaden (repo `html/` og `html-v2/` uændrede), Rank Math SEO og `_warpstorm_disable_ads = "1"` på `19–23`.
- [Phase 3 / 03-02]: Plugin-zips (`warpstorm-adsense` v1.4.0 og `warpstorm-setup` v2.1.0) skal uploades manuelt i `wp-admin` (Novamira `2.0.2` på PHP `8.5.13` har `Unknown named parameter $group`-fejl i `novamira/confirmation-status` ved `03bedefc2abeea465ebddc2b5a9ade7a`), og WPCode snippet `229` (`ca-pub-3051998776166018`) skal deaktiveres efter pub-ID-afklaring.
- [Phase 3 / beskyttelse]: `ID 13` (`/contact/`), `ID 15` (`/privacy-policy/`), bruger `ID 1` og plugin `novamira` bevaret helt urørt.

### Pending Todos

- **Ejer (Henning — Plan `03-02` i `wp-admin`):**
  1. Bekræft autoritativt publisher-ID (`ca-pub-3051998776166018` vs `ca-pub-8388762344150338`) og opdatér evt. `warpstorm-adsense.php` + `.zip` hvis `6018` vælges.
  2. Upload og aktivér `adsense/warpstorm-adsense.zip` (`v1.4.0`) + `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) manuelt under **Plugins → Add New Plugin → Upload Plugin** (kald ikke `novamira/confirmation-status` på `03bedefc2abeea465ebddc2b5a9ade7a`).
  3. Deaktivér WPCode snippet `229`, så 40K-begynderguider (`ID 19–23`, hvor `_warpstorm_disable_ads = "1"` allerede er sat live) holdes fri for AdSense.
- Ejer (Henning — Phase 4/6): Vælge cookie-samtykke-CMP til `warpstorm_adsense_consent_ready` + GA4, sætte offentlig kontaktvej på `/contact/` og skrive/redigere *How to Paint Your First Miniature*.

### Blockers/Concerns

- **Novamira `2.0.2` PHP `8.5` bug (`03bedefc2abeea465ebddc2b5a9ade7a`):** `novamira/confirmation-status` fejler med `Unknown named parameter $group` ved `attention: 9` plugin-installation, hvorfor plugin-upload i Plan `03-02` udføres manuelt i `wp-admin`.
- **Site-wide AdSense på 40K-sider indtil Plan `03-02`:** WPCode snippet `229` kører fortsat live indtil manuel deaktivering og aktivering af `warpstorm-adsense` v1.4.0 (som derefter læser `_warpstorm_disable_ads = "1"` på `ID 19–23`).
- **GDPR (Phase 4):** GA4 (`Site Kit` + `Meow Analytics`) kører live uden cookie-samtykke-CMP.

## Deferred Items

| Category | Item | Status | Deferred At | Milestone |
|---|---|---|---|---|
| *(none)* | | | | |

## Session Continuity

Last session: 2026-12-10 15:07
Stopped at: Phase 3 Plan 03-01 fuldført live (24 WebP-medier + 17 posts + Rank Math + `_warpstorm_disable_ads = "1"`); Plan 03-02 afventer manuel `wp-admin` upload af plugin-zips + WPCode `229` afvikling.
Resume file: .planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md
