---
phase: 03-wave5-surgical-deploy
verified: 2026-12-10T16:49:00Z
status: human_needed
score: 2/3 must-haves verified (03-01 WebP + 17 posts live 100 % verificeret; pub-ID fastlagt til ca-pub-3051998776166018; 03-02 wp-admin plugin-upload & WPCode 229 afventer ejer)
covered_files:
  - .planning/phases/03-wave5-surgical-deploy/03-01-PLAN.md
  - .planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md
  - .planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md
  - .planning/phases/03-wave5-surgical-deploy/03-CONTEXT.md
  - adsense/warpstorm-adsense.zip
  - adsense/warpstorm-adsense/warpstorm-adsense.php
  - deploy/RUNBOOK.md
  - deploy/plugin/warpstorm-setup.zip
  - deploy/plugin/warpstorm-setup/dark-industrial.css
  - deploy/plugin/warpstorm-setup/warpstorm-setup.php
  - tools/preflight_wave5.py
  - tools/verify.py
covered_digest: "v4:sha256:c7d83b2e57322efefc6b73ba9be53c392cdd41661116506dc85676160e449e61"
behavior_unverified: 1
---

# Phase 3: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) — Verifikationsrapport

**Phase Goal:** Udrulle de lokalt verificerede Bølge 5-opdateringer kirurgisk på `https://warpstorm.online` efter ejerens godkendelse og `deploy/RUNBOOK.md` (plugins v1.4.0/v2.1.0, 24+ WebP-medier, `html/`, `html-v2/`, `meta-updates/post-*.json` og `page-5`/`page-6`).
**Verificeret:** 2026-12-10T16:49:00Z
**Status:** human_needed

## Opnåelse af mål (Goal Achievement)

### Observerbare sandheder (Observable Truths)

| # | Sandhed | Status | Evidens |
|---|---|---|---|
| 1 | Fuld gitignoreret lokal JSON-backup (`backups/live-20261210/`, 21 filer) blev gemt før første skrivning, og alle 24 Bølge 5 WebP-billeder er uploadet til live mediebiblioteket (`ID 265–288`) med `HTTP/2 200` (`image/webp`) og tildelt som `featured_media` (`03-01` / `DEP5-02`). | ✓ VERIFIED | Verificeret live 10/12 under `novamira_review.request_id='w5content'`: 12 begynder-WebP (`ID 266–277`) og 12 Workbench/Lore WebP (`ID 265`, `278–288`) svarer `24/24 HTTP/2 200`; `git status` har `0` backup-filer. |
| 2 | Canary-artiklen `best-hobby-tools` (`ID 46`) og de øvrige 16 Bølge 5-posts (`ID 19–23`, `43–45`, `47–54`) + `meta-updates/post-*.json` er opdateret kirurgisk med W3TC cache-flush, `Article`/`FAQPage`/`HowTo` JSON-LD, Extendable top-hero-deduplikering i live-payloaden, `_warpstorm_disable_ads = "1"` på `ID 19–23`, `0` `/go/`-links og `0` affiliate-rester (`03-01` / `DEP5-03`). | ✓ VERIFIED | Live HTTP- og DB-verifikation 10/12: samtlige 17 Bølge 5-URL'er + `/`, `/workbench/` og `/lore/` (`20/20`) svarer `HTTP 200` med gyldig JSON-LD, uafklippede Rank Math-titler, `1` `<h1>`, `1` hero-billede og urørte `/contact/` (`ID 13`) samt `/privacy-policy/` (`ID 15`). |
| 3 | `warpstorm-adsense` `v1.4.0` (`ca-pub-3051998776166018` / `pub-3051998776166018`, bekræftet af ejer 10/12 og genpakket i `adsense/warpstorm-adsense.zip`) og `warpstorm-setup` `v2.1.0` er uploadet og aktiveret live, WPCode snippet `229` er deaktiveret så 40K-sider udelader AdSense, og `dark-industrial.css` + mobilmenu fungerer ved 375 px (`03-02` / `DEP5-01`). | ⏳ HUMAN NEEDED | Publisher-ID er bekræftet (`ca-pub-3051998776166018`), og begge `.zip`-pakker er 100 % verificeret offline (`php -l`, `verify.py` zip-paritet, `preflight_wave5.py --offline`), men live-upload via Novamira `2.0.2` på PHP `8.5.13` udløser `Unknown named parameter $group` i `novamira/confirmation-status` (`03bedefc2abeea465ebddc2b5a9ade7a`). Afventer Hennings manuelle upload i `wp-admin` + deaktivering af WPCode `229` jf. `03-02-PLAN.md`. |

**Score:** 2/3 fasetruths verificeret live (`03-01`); publisher-ID er lukket (`ca-pub-3051998776166018`); 1 fasetruth afventer manuel ejer-upload i `wp-admin` (`03-02`).

### Påkrævede artefakter (Required Artifacts)

| Artefakt | Forventet | Status | Detaljer |
|---|---|---|---|
| `.planning/phases/03-wave5-surgical-deploy/03-CONTEXT.md` | Fasedecisioner og split mellem `03-01` og `03-02` | ✓ EXISTS + SUBSTANTIVE | Dokumenterer Extendable hero-deduplikering, beskyttede ID'er, `ca-pub-3051998776166018` og Novamira PHP 8.5 `$group`-fejlen |
| `.planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md` | Verifikationsrapport for live Bølge 5 indholds-/WebP-deploy | ✓ EXISTS + SUBSTANTIVE | Fuld dokumentation af `ID 265–288` og alle 17 posts (`ID 19–23`, `43–54`) |
| `.planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md` | Ejer-plan (`autonomous: false`) for manuel `wp-admin` plugin-upload | ✓ EXISTS + SUBSTANTIVE | Trinvise instruktioner til zip-upload (`ca-pub-3051998776166018`) og WPCode `229` deaktivering |
| `adsense/warpstorm-adsense.zip` | Pakket `warpstorm-adsense` `v1.4.0` (`1.599 B`, `ca-pub-3051998776166018`) | ✓ EXISTS + SUBSTANTIVE | Består `php -l`, `preflight_wave5.py --offline` og 1:1 `check_zip_parity` i `tools/verify.py` |
| `deploy/plugin/warpstorm-setup.zip` | Pakket `warpstorm-setup` `v2.1.0` (`5.601 B`) | ✓ EXISTS + SUBSTANTIVE | Består `php -l`, CSS-paritet og 1:1 `check_zip_parity` i `tools/verify.py` |

## Kravdækning (Requirements Coverage)

| Krav | Status | Blokering / Næste skridt |
|---|---|---|
| `DEP5-01`: Upload, aktivering og live-verifikation af `warpstorm-adsense.zip` (`v1.4.0`, `ca-pub-3051998776166018`) + `warpstorm-setup.zip` (`v2.1.0`) | ⏳ HUMAN NEEDED | Ejer uploader begge `.zip` manuelt i `wp-admin → Plugins → Add New Plugin → Upload Plugin` og slår WPCode snippet `229` fra (`03-02-PLAN.md`) |
| `DEP5-02`: Upload af alle 24 Bølge 5 WebP-billeder med alt-tekst og `featured_media`-tildeling | ✓ SATISFIED | Alle 24 WebP (`ID 265–288`) live på `/wp-content/uploads/2026/12/*.webp` (`24/24 HTTP/2 200`) |
| `DEP5-03`: Kirurgisk udrulning af 17 artikler (`html/`, `html-v2/`) + Rank Math (`meta-updates/post-*.json`) via JSON-backup, canary `ID 46` og W3TC flush | ✓ SATISFIED | Alle 17 posts live (`20/20` URL'er `HTTP 200`, gyldig JSON-LD, `_warpstorm_disable_ads = "1"` sat på `ID 19–23`; 375 px CSS efterkontrolleres ved `03-02`) |

## Menneskelig verifikation påkrævet (Plan `03-02` i `wp-admin`)

1. **Upload og aktivér de to færdigpakkede plugin-zips manuelt i `wp-admin`:**
   - Gå til `wp-admin → Plugins → Add New Plugin → Upload Plugin` og upload/aktivér `adsense/warpstorm-adsense.zip` (`v1.4.0`, opdateret med ejerens `ca-pub-3051998776166018`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`). *(Kald ikke `novamira/confirmation-status` på `03bedefc2abeea465ebddc2b5a9ade7a` pga. Novamira `2.0.2` PHP `8.5.13` `$group`-fejlen).*
2. **Deaktivér WPCode snippet `229` og flush W3TC-cache:**
   - Slå snippet `229` fra i `wp-admin → Code Snippets` og tøm W3TC-cachen, så `/best-warhammer-40k-army-for-beginners/` (`ID 19–23`) ikke længere udskriver `adsbygoogle.js`, mens `/best-hobby-tools/` (`ID 46`) gør (`ca-pub-3051998776166018`), og verificér mobilmenuen ved `375 px`.

## Gaps Summary

**Ingen indholds- eller repo-mangler.** Hele Bølge 5's indholds-, WebP- og Rank Math-udrulning (`03-01`) kører verificeret i produktion på `https://warpstorm.online`, og publisher-ID-spørgsmålet er lukket (`ca-pub-3051998776166018` pakket i `adsense/warpstorm-adsense.zip`). Kun det manuelle `wp-admin` plugin-upload af de to `.zip`-filer og deaktivering af WPCode snippet `229` i `03-02-PLAN.md` udestår (`status: human_needed`).

---
*Verificeret: 2026-12-10T16:49:00Z*
*Verifikator: Antigravity subagent*


## Ny delverifikation 15. december 2026

Efter ejerens godkendelse er WPCode-snippet 229 deaktiveret med WPCode-API'et efter backup. WordPress viste `draft`, koden var uændret, og kun 229 forsvandt fra WPCode-cachen. Friske svar på 40K-guiden og hobbyguiden viste én AdSense-laster, identificeret som Site Kit via kildekodens HTML-kommentar. Ejeren har valgt at beholde Site Kit. Efter tømning af W3 Total Cache-sidecachen viste alle 31 fungerende sitemap-URL’er kun Site Kit-lasteren. Setup v2.1.0 og bevis for samtykke og 40K-ekskludering udestår. AdSense v1.4.1 er staged og kræver en opsætning som bevarer Site Kit uden en ekstra AdSense-laster. Fase 3 forbliver `human_needed`.
