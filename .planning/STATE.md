---
gsd_state_version: "1.0"
milestone: v1.4.0
current_phase: 03
current_phase_name: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner]
status: awaiting_manual_plugin_upload
stopped_at: "Phase 3 verificeret som human_needed (03-01 live 10/12; ejer valgte ca-pub-3051998776166018 og warpstorm-adsense.zip v1.4.0 er genpakket; 03-02 afventer kun manuel wp-admin upload af warpstorm-adsense.zip v1.4.0 + warpstorm-setup.zip v2.1.0 + deaktivering af WPCode 229); Phase 4–6 fuldt planlagt"
last_updated: "2026-12-10T16:49:00.000Z"
last_activity: 2026-12-10
last_activity_desc: Updated warpstorm-adsense v1.4.0 + zip to owner-confirmed ca-pub-3051998776166018 (Plan 03-02 ready for manual wp-admin upload)
state_head: e9cc30c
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

**Core value:** Praktiske, IP-sikre Warhammer 40K-begynderguides, hobbyvejledninger og originalt Warpstorm sci-fi-indhold på engelsk, finansieret via GW-sikker Google AdSense (`warpstorm-adsense` v1.4.0, `ca-pub-3051998776166018`) på ikke-40K-indhold og senere egne digitale produkter — uden at bryde GW's IP eller overskrive live-ændringer.
**Current focus:** Phase 3 Plan `03-02` (`human_needed`) — Manuel ejer-upload i `wp-admin` af `warpstorm-adsense.zip` (`v1.4.0`, genpakket med `ca-pub-3051998776166018`) + `warpstorm-setup.zip` (`v2.1.0`) & WPCode snippet `229` afvikling; Phase 4 (`04-01`), Phase 5 (`05-01`) og Phase 6 (`06-01`) er færdigplanlagt og klar til udførelse i rækkefølge.

## Current Position

Phase: 03 of 6 (Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner])
Plan: 03-01 fuldført live (10/12); Plan 03-02 (`human_needed`, `ca-pub-3051998776166018` pakket i `.zip`) afventer manuel `wp-admin` plugin-upload + WPCode `229` deaktivering; Phase 4–6 planlagt (`04-01`, `05-01`, `06-01`)
Status: In progress (`human_needed`) — 24 WebP + 17 posts live; `warpstorm-adsense.zip` rebuilt with `ca-pub-3051998776166018`; awaiting owner manual wp-admin plugin upload
Last activity: 2026-12-10 — Opdaterede `warpstorm-adsense.php` (`v1.4.0`), genpakkede `adsense/warpstorm-adsense.zip` (`1.599 B`) og opdaterede `tools/preflight_wave5.py` samt dokumentation med ejerens beslutning `ca-pub-3051998776166018`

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
- [Phase 3 / 03-02 & 03-VERIFICATION]: Ejer besluttede 10/12 at bruge `ca-pub-3051998776166018` (`pub-3051998776166018`) i `warpstorm-adsense` v1.4.0 (`adsense/warpstorm-adsense.zip` genpakket). Plugin-zips (`warpstorm-adsense` v1.4.0 og `warpstorm-setup` v2.1.0) skal fortsat uploades manuelt i `wp-admin` (Novamira `2.0.2` på PHP `8.5.13` har `Unknown named parameter $group`-fejl i `novamira/confirmation-status` ved `03bedefc2abeea465ebddc2b5a9ade7a`), og WPCode snippet `229` skal deaktiveres (`status: human_needed`).
- [Phase 4–6 Smart Discuss & Plan]: Konsoliderede Phase 4 (`04-01-PLAN.md`: GDPR CMP på `warpstorm_adsense_consent_ready` + GA4, `/contact/` `ID 13`, Site Editor-rettelse af `/latest/` `ID 17` vs `/start-here/` `ID 212`), Phase 5 (`05-01-PLAN.md`: `ID 19–23` paritet, IP-sikring af `ID 215–217`, revision af 17 kladder `ID 231–257` og publicering af Bølge 6 non-GW `ID 233` + `ID 235`) og Phase 6 (`06-01-PLAN.md`: Hennings menneskeskabte *How to Paint Your First Miniature* `ID 231` og 100 % GW-IP-frit Gumroad/Payhip PDF/POD-katalog) til 1 sammenhængende plan pr. fase (`7` planer i alt).

### Pending Todos

- **Ejer (Henning — Plan `03-02` i `wp-admin`):**
  1. Upload og aktivér `adsense/warpstorm-adsense.zip` (`v1.4.0`, opdateret med `ca-pub-3051998776166018`) + `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) manuelt under **Plugins → Add New Plugin → Upload Plugin** (kald ikke `novamira/confirmation-status` på `03bedefc2abeea465ebddc2b5a9ade7a`).
  2. Deaktivér WPCode snippet `229` og tøm W3TC-cachen, så 40K-begynderguider (`ID 19–23`, hvor `_warpstorm_disable_ads = "1"` allerede er sat live) holdes fri for AdSense.
- **Phase 4 (`04-01-PLAN.md`):** Vælg cookie-samtykke-CMP til `warpstorm_adsense_consent_ready` + GA4, sæt offentlig kontaktvej på `/contact/` (`ID 13`) og ryd op i Site Editor (`/latest/` `ID 17` vs `/start-here/` `ID 212`).
- **Phase 5 (`05-01-PLAN.md`):** IP-sikr og repo-importér `ID 215–217`, auditér de 17 kladder (`ID 231–257`) og publicér Bølge 6 non-GW `ID 233` (`wet-palette-diy`) + `ID 235` (`the-beacons`) efter ejer-godkendelse.
- **Phase 6 (`06-01-PLAN.md`):** Henning skriver/redigerer *How to Paint Your First Miniature* (`ID 231`), og Gumroad/Payhip PDF/POD-kataloget udarbejdes uden GW-IP.

### Blockers/Concerns

- **Novamira `2.0.2` PHP `8.5` bug (`03bedefc2abeea465ebddc2b5a9ade7a`):** `novamira/confirmation-status` fejler med `Unknown named parameter $group` ved `attention: 9` plugin-installation, hvorfor plugin-upload i Plan `03-02` udføres manuelt i `wp-admin`.
- **Site-wide AdSense på 40K-sider indtil Plan `03-02`:** WPCode snippet `229` kører fortsat live indtil manuel deaktivering og aktivering af `warpstorm-adsense` v1.4.0 (som derefter læser `_warpstorm_disable_ads = "1"` på `ID 19–23`).
- **GDPR (Phase 4):** GA4 (`Site Kit` + `Meow Analytics`) kører live uden cookie-samtykke-CMP indtil `04-01-PLAN.md` gennemføres.

## Livemåling 15. december 2026

- **Fase 3.** WPCode-snippet 229 blev efter ejerens godkendelse deaktiveret med WPCode-API'et efter privat backup. Status er `draft`, koden er intakt, og cachelisten fjernede kun 229. Friske HTTP-svar på forsiden, 40K-guiden og hobbyguiden gik fra to AdSense-scripts til ét. Den resterende tag er tilføjet af Site Kit. Ældre cachesvar viste først to. Efter godkendelse af Site Kit som eneste laster blev W3 Total Cache-sidecachen tømt. Alle 31 fungerende sitemap-URL’er viste derefter præcis én Site Kit-laster. AdSense v1.4.1 og Setup v2.1.0 fremgår ikke af live pluginlisten.
- **Fase 4.** /contact/ svarer 200 uden kontaktformular eller den offentlige funktionsadresse. Initial HTML indlæser Google-tagget. Samtykkets adfærd er endnu ikke verificeret i browser.
- **Fase 5.** ID 233 og 235 er allerede live. Alle 17 ID'er er kontrolleret. 15 står som kladder. Hub-links og den nye SEO-titel på 233 udestår.
- **Fase 6.** ID 231 er fortsat en WordPress-kladde reserveret til ejeren.

## Deferred Items

| Category | Item | Status | Deferred At | Milestone |
|---|---|---|---|---|
| *(none)* | | | | |

## Session Continuity

Last session: 2026-12-10 16:49
Stopped at: Publisher-ID fastlagt af ejer til `ca-pub-3051998776166018` og genpakket i `adsense/warpstorm-adsense.zip` (`v1.4.0`); Phase 3 (`status: human_needed`) afventer nu kun manuel `wp-admin` upload af de to `.zip`-pakker + deaktivering af WPCode snippet `229` (`03-02-PLAN.md`).
Resume file: .planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md
