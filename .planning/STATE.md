---
gsd_state_version: "1.0"
milestone: v1.4.0
current_phase: 03
current_phase_name: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner]
status: awaiting_manual_plugin_upload
stopped_at: "Phase 3 verificeret som human_needed (03-01 live 10/12; 03-02 afventer ejerens pub-ID-valg og manuelle wp-admin upload af warpstorm-adsense.zip v1.4.0 + warpstorm-setup.zip v2.1.0); Phase 4–6 fuldt planlagt (04-01, 05-01, 06-01) uden live-mutationer"
last_updated: "2026-12-10T16:18:00.000Z"
last_activity: 2026-12-10
last_activity_desc: Added 03-CONTEXT.md + 03-VERIFICATION.md (human_needed) and completed Smart Discuss & Plan for Phases 4, 5 and 6 (7 total plans)
state_head: feb554e
progress:
  total_phases: 6
  completed_phases: 2
  total_plans: 7
  completed_plans: 3
  percent: 43
---

# Projektstatus (Project State)

## Project Reference

Se: `.planning/PROJECT.md` (opdateret 2026-12-10)

**Core value:** Praktiske, IP-sikre Warhammer 40K-begynderguides, hobbyvejledninger og originalt Warpstorm sci-fi-indhold på engelsk, finansieret via GW-sikker Google AdSense (`warpstorm-adsense` v1.4.0) på ikke-40K-indhold og senere egne digitale produkter — uden at bryde GW's IP eller overskrive live-ændringer.
**Current focus:** Phase 3 Plan `03-02` (`human_needed`) — Manuel ejer-upload i `wp-admin` af `warpstorm-adsense.zip` (`v1.4.0`) + `warpstorm-setup.zip` (`v2.1.0`), publisher-ID-valg (`..6018` vs `..0338`) & WPCode snippet `229` afvikling; Phase 4 (`04-01`), Phase 5 (`05-01`) og Phase 6 (`06-01`) er færdigplanlagt og klar til udførelse i rækkefølge.

## Current Position

Phase: 03 of 6 (Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner])
Plan: 03-01 fuldført live (10/12); Plan 03-02 (`human_needed`) afventer manuel `wp-admin` plugin-upload; Phase 4–6 planlagt (`04-01`, `05-01`, `06-01`)
Status: In progress (`human_needed`) — 24 WebP + 17 posts live; awaiting owner manual wp-admin plugin upload; all 6 phases discussed & planned
Last activity: 2026-12-10 — Oprettede `03-CONTEXT.md` + `03-VERIFICATION.md` (`status: human_needed`) samt `*-CONTEXT.md` + `*-01-PLAN.md` for Phase 4 (`04-gdpr-cmp-og-kontaktside`), Phase 5 (`05-live-sync-og-gw-ip-sikring`) og Phase 6 (`06-menneskeskabt-guide-og-digitale-produkter`) med `0` live-mutationer

Progress: [████░░░░░░] 43%
Grundlag: 3 af 7 GSD-planer gennemført (`01-01`, `02-01`, `03-01`) = 43 %; faser: 2 af 6 fuldt afsluttet (Phase 1–2) = 33 %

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
| 3 | 1/2 | 32 min | 32 min (`03-02` `human_needed`: pending manual wp-admin plugin upload) |
| 4 | 0/1 | - | - (`04-01` planned) |
| 5 | 0/1 | - | - (`05-01` planned) |
| 6 | 0/1 | - | - (`06-01` planned) |

*Opdateres efter hver gennemført plan*

## Accumulated Context

### Decisions

- [Phase 1]: Read-only live-audit viste 20 publicerede posts (`19–23`, `43–54`, `215–217`), 17 kladder (`231–257`), 10 sider og 12 JPG-medier (`163–174`).
- [Phase 1 / PR #4]: Den autoritative 29/11-beslutning i `docs/ROADMAP.md` (10/12) fastlægger **AdSense-only** på ikke-40K-indhold (`warpstorm-adsense` v1.4.0) + fremtidige egne digitale produkter; affiliate-konti og `/go/`-redirects er fravalgt.
- [Phase 2]: Bølge 6-guiderne *Wet Palette DIY* og *The Beacons* udarbejdes 100 % uden GW/40K-termer; *How to Paint Your First Miniature* (`ID 231`) forbeholdes menneskelig forfatning ved Henning i Phase 6.
- [Phase 3 / 03-01]: `backups/live-20261210/` (21 backup-JSON'er + `uploaded-media-map.json`) gitignoreret (`0` backup-filer i `git status`). Alle 24 WebP'er (`ID 265–288`) + alle 17 Bølge 5-posts (`19–23`, `43–54`) udrullet via canary `ID 46`, med Extendable top-hero-deduplikering i live-payloaden (repo `html/` og `html-v2/` uændrede), Rank Math SEO og `_warpstorm_disable_ads = "1"` på `19–23`.
- [Phase 3 / 03-02 & 03-VERIFICATION]: Plugin-zips (`warpstorm-adsense` v1.4.0 og `warpstorm-setup` v2.1.0) skal uploades manuelt i `wp-admin` (Novamira `2.0.2` på PHP `8.5.13` har `Unknown named parameter $group`-fejl i `novamira/confirmation-status` ved `03bedefc2abeea465ebddc2b5a9ade7a`), og WPCode snippet `229` (`ca-pub-3051998776166018`) skal deaktiveres efter pub-ID-afklaring (`status: human_needed`).
- [Phase 4–6 Smart Discuss & Plan]: Konsoliderede Phase 4 (`04-01-PLAN.md`: GDPR CMP på `warpstorm_adsense_consent_ready` + GA4, `/contact/` `ID 13`, Site Editor-rettelse af `/latest/` `ID 17` vs `/start-here/` `ID 212`), Phase 5 (`05-01-PLAN.md`: `ID 19–23` paritet, IP-sikring af `ID 215–217`, revision af 17 kladder `ID 231–257` og publicering af Bølge 6 non-GW `ID 233` + `ID 235`) og Phase 6 (`06-01-PLAN.md`: Hennings menneskeskabte *How to Paint Your First Miniature* `ID 231` og 100 % GW-IP-frit Gumroad/Payhip PDF/POD-katalog) til 1 sammenhængende plan pr. fase (`7` planer i alt).

### Pending Todos

- **Ejer (Henning — Plan `03-02` i `wp-admin`):**
  1. Bekræft autoritativt publisher-ID (`ca-pub-3051998776166018` vs `ca-pub-8388762344150338`) og opdatér evt. `warpstorm-adsense.php` + `.zip` hvis `6018` vælges.
  2. Upload og aktivér `adsense/warpstorm-adsense.zip` (`v1.4.0`) + `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) manuelt under **Plugins → Add New Plugin → Upload Plugin** (kald ikke `novamira/confirmation-status` på `03bedefc2abeea465ebddc2b5a9ade7a`).
  3. Deaktivér WPCode snippet `229`, så 40K-begynderguider (`ID 19–23`, hvor `_warpstorm_disable_ads = "1"` allerede er sat live) holdes fri for AdSense.
- **Phase 4 (`04-01-PLAN.md`):** Vælg cookie-samtykke-CMP til `warpstorm_adsense_consent_ready` + GA4, sæt offentlig kontaktvej på `/contact/` (`ID 13`) og ryd op i Site Editor (`/latest/` `ID 17` vs `/start-here/` `ID 212`).
- **Phase 5 (`05-01-PLAN.md`):** IP-sikr og repo-importér `ID 215–217`, auditér de 17 kladder (`ID 231–257`) og publicér Bølge 6 non-GW `ID 233` (`wet-palette-diy`) + `ID 235` (`the-beacons`) efter ejer-godkendelse.
- **Phase 6 (`06-01-PLAN.md`):** Henning skriver/redigerer *How to Paint Your First Miniature* (`ID 231`), og Gumroad/Payhip PDF/POD-kataloget udarbejdes uden GW-IP.

### Blockers/Concerns

- **Novamira `2.0.2` PHP `8.5` bug (`03bedefc2abeea465ebddc2b5a9ade7a`):** `novamira/confirmation-status` fejler med `Unknown named parameter $group` ved `attention: 9` plugin-installation, hvorfor plugin-upload i Plan `03-02` udføres manuelt i `wp-admin`.
- **Site-wide AdSense på 40K-sider indtil Plan `03-02`:** WPCode snippet `229` kører fortsat live indtil manuel deaktivering og aktivering af `warpstorm-adsense` v1.4.0 (som derefter læser `_warpstorm_disable_ads = "1"` på `ID 19–23`).
- **GDPR (Phase 4):** GA4 (`Site Kit` + `Meow Analytics`) kører live uden cookie-samtykke-CMP indtil `04-01-PLAN.md` gennemføres.

## Deferred Items

| Category | Item | Status | Deferred At | Milestone |
|---|---|---|---|---|
| *(none)* | | | | |

## Session Continuity

Last session: 2026-12-10 16:18
Stopped at: Phase 3 dokumenteret med `03-CONTEXT.md` + `03-VERIFICATION.md` (`status: human_needed`, afventer manuel `wp-admin` plugin-upload i `03-02-PLAN.md`); Phase 4 (`04-01-PLAN.md`), Phase 5 (`05-01-PLAN.md`) og Phase 6 (`06-01-PLAN.md`) fuldt diskuteret og planlagt (`7` planer i alt, `0` live-mutationer).
Resume file: .planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md
