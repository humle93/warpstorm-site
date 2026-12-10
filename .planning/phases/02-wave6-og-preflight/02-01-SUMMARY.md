---
phase: 02-wave6-og-preflight
plan: 01
subsystem: content-and-preflight
tags:
  - adsense-only
  - wave6
  - ip-compliance
  - preflight
  - gsd-sync
provides:
  - Synkroniseret .planning/ til 10/12 AdSense-only beslutningen (ekskl. affiliate/CSV/WooCommerce/warpstorm-spejl)
  - To 100 % GW-IP-frie Bølge 6-artikler (wet-palette-diy og the-beacons) inkl. HTML + Schema.org JSON-LD + 1200x675 WebP-illustrationer
  - Udvidet tools/verify.py (19/19 artikler, 28/28 WebP, 17/17 live meta, streng Bølge 6 IP-kontrol)
  - Nyt Bølge 5 Pre-Flight-værktøj tools/preflight_wave5.py (--offline og --live-readonly)
affects:
  - Phase 3 (Bølge 5 ejer-gated kirurgisk deploy — nu fuldt pre-flight-valideret)
  - Phase 4 (GDPR CMP-hook & /contact/)
  - Phase 5 (Nyere live-indhold ID 215-217 & kladde-audit ID 231-257)
tech-stack:
  added: []
  patterns:
    - Streng regex-håndhævet 100 % GW-IP-fri validering på Bølge 6 non-GW guides
    - Read-only Novamira Ability whitelist i tools/preflight_wave5.py (0 live mutationer)
key-files:
  created:
    - articles-v2/wet-palette-diy.md
    - html-v2/wet-palette-diy.html
    - articles-v2/the-beacons.md
    - html-v2/the-beacons.html
    - images/featured/wet-palette-diy.webp
    - images/wet-palette-diy.webp
    - images/featured/the-beacons.webp
    - images/the-beacons.webp
    - tools/preflight_wave5.py
    - .planning/phases/02-wave6-og-preflight/02-01-PLAN.md
    - .planning/phases/02-wave6-og-preflight/02-01-SUMMARY.md
    - .planning/phases/02-wave6-og-preflight/02-VERIFICATION.md
  modified:
    - .planning/PROJECT.md
    - .planning/REQUIREMENTS.md
    - .planning/ROADMAP.md
    - .planning/STATE.md
    - .planning/config.json
    - tools/generate_images.py
    - deploy/tools/md2html.py
    - tools/verify.py
    - docs/ROADMAP.md
    - articles/00-status.md
    - README.md
key-decisions:
  - "Beholdt 17 live META_IDS i tools/verify.py adskilt fra de 2 nye Bølge 6-kladder (wet-palette-diy, the-beacons), så verify.py skelner rent mellem live meta-updates og repo-udkast."
  - "Indførte WAVE6_NON_GW_SLUGS + GW_FORBIDDEN_PATTERNS i tools/verify.py for maskinelt at garantere 0 GW/40K/Citadel-termer i både Markdown og HTML."
  - "Genererede både images/featured/<slug>.webp (brugt af md2html.py og verify.py) og images/<slug>.webp i 1200x675 <= 43 KB."
duration: 15min
completed: 2026-12-10
status: complete
---

# Phase 2: Bølge 6 Non-GW Guider og Bølge 5 Pre-Flight Summary

**Gennemførte fuld GSD-synkronisering til 10/12 AdSense-only beslutningen, udarbejdede de to 100 % GW-IP-frie Bølge 6-artikler (`wet-palette-diy` og `the-beacons`) med `1200×675` WebP-illustrationer, udvidede `tools/verify.py` til 19/19 artikler og leverede Bølge 5 pre-flight-værktøjet `tools/preflight_wave5.py` med grøn `--offline` og `--live-readonly` verifikation (0 live-mutationer).**

## Resultater og målinger

- **`articles-v2/wet-palette-diy.md` + `html-v2/wet-palette-diy.html`:** `2.878` MD-ord / `2.706` HTML-ord (`>= 1.450`), dækker DIY-bygning, hydreringsfysik, bagepapir-valg (inkl. vanddråbetest), skimmelforebyggelse (kobber/oligodynamisk effekt, destilleret vand, citronsyre/eddike), fejlfindingstabel, 6 FAQ-svar, `Article` + `FAQPage` + `HowTo` (7 trin) JSON-LD og `wet-palette-diy.webp` (`1200×675`, `21.624` bytes). `0` GW/40K-termer.
- **`articles-v2/the-beacons.md` + `html-v2/the-beacons.html`:** `1.724` MD-ord / `1.640` HTML-ord (`>= 1.150`), original dark sci-fi lore om Anchor Beacons langs Warpstorm-randen, sektortabel, hobby-terræn-hook, 5 FAQ-svar, interne links til `/what-is-the-warpstorm/`, `/warp-travel-explained/`, `/chaotic-factions/` og `/lost-expedition-stories/`, `Article` + `FAQPage` JSON-LD og `the-beacons.webp` (`1200×675`, `43.022` bytes). `0` GW/40K-termer.
- **`tools/verify.py`:** Bestod med `ALL VERIFY CHECKS PASSED (19/19 articles, 28/28 WebP images, 17/17 live meta, Wave 6 GW-IP-free, PHP, ZIPs, security)`.
- **`tools/preflight_wave5.py --offline`:** `PREFLIGHT PASSED` — bekræftede `warpstorm-adsense.zip` v1.4.0 (`1.599 B`), `warpstorm-setup.zip` v2.1.0 (`5.601 B`), CSS-synkronisering, `17/17` Bølge 5 HTML + meta JSON-payloads, `28` WebP-aktiver (`<= 100 KB`) samt `RUNBOOK.md`/`LEGACY_V1`-spærring.
- **`tools/preflight_wave5.py --live-readonly`:** `PREFLIGHT PASSED` (0 mutationer) — bekræftede read-only via Novamira at `https://warpstorm.online` (`WP 7.2`, `en_US`) har alle `17/17` Bølge 5 mål-ID'er publiceret, `10/10` kernesider, `17` kladder (inkl. `ID 233`/`235`), `12` JPG-medier og aktive plugins (`rank-math`, `w3-total-cache`), mens upload af `warpstorm-adsense` v1.4.0 og `warpstorm-setup` v2.1.0 korrekt afventer ejer-godkendelse i Phase 3.

## Afvigelser fra plan

Ingen — *How to Paint Your First Miniature* (`ID 231`) blev bevidst efterladt urørt til Hennings menneskelige forfatning, og nul live WordPress-mutationer blev udført.
