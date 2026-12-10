---
phase: 03-wave5-surgical-deploy
verified: 2026-12-10T16:18:00Z
status: human_needed
score: 2/3 must-haves verified (03-01 WebP + 17 posts live 100 % verificeret; 03-02 wp-admin plugin-upload & pub-ID afventer ejer)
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
covered_digest: "v4:sha256:abc27bf60b59751cb6b8918be7bfde3669fb6a9cd4e78efb59b34e340b037e77"
behavior_unverified: 1
---

# Phase 3: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) — Verifikationsrapport

**Phase Goal:** Udrulle de lokalt verificerede Bølge 5-opdateringer kirurgisk på `https://warpstorm.online` efter ejerens godkendelse og `deploy/RUNBOOK.md` (plugins v1.4.0/v2.1.0, 24+ WebP-medier, `html/`, `html-v2/`, `meta-updates/post-*.json` og `page-5`/`page-6`).
**Verificeret:** 2026-12-10T16:18:00Z
**Status:** human_needed

## Opnåelse af mål (Goal Achievement)

### Observerbare sandheder (Observable Truths)

| # | Sandhed | Status | Evidens |
|---|---|---|---|
| 1 | Fuld gitignoreret lokal JSON-backup (`backups/live-20261210/`, 21 filer) blev gemt før første skrivning, og alle 24 Bølge 5 WebP-billeder er uploadet til live mediebiblioteket (`ID 265–288`) med `HTTP/2 200` (`image/webp`) og tildelt som `featured_media` (`03-01` / `DEP5-02`). | ✓ VERIFIED | Verificeret live 10/12 under `novamira_review.request_id='w5content'`: 12 begynder-WebP (`ID 266–277`) og 12 Workbench/Lore WebP (`ID 265`, `278–288`) svarer `24/24 HTTP/2 200`; `git status` har `0` backup-filer. |
| 2 | Canary-artiklen `best-hobby-tools` (`ID 46`) og de øvrige 16 Bølge 5-posts (`ID 19–23`, `43–45`, `47–54`) + `meta-updates/post-*.json` er opdateret kirurgisk med W3TC cache-flush, `Article`/`FAQPage`/`HowTo` JSON-LD, Extendable top-hero-deduplikering i live-payloaden, `_warpstorm_disable_ads = "1"` på `ID 19–23`, `0` `/go/`-links og `0` affiliate-rester (`03-01` / `DEP5-03`). | ✓ VERIFIED | Live HTTP- og DB-verifikation 10/12: samtlige 17 Bølge 5-URL'er + `/`, `/workbench/` og `/lore/` (`20/20`) svarer `HTTP 200` med gyldig JSON-LD, uafklippede Rank Math-titler, `1` `<h1>`, `1` hero-billede og urørte `/contact/` (`ID 13`) samt `/privacy-policy/` (`ID 15`). |
| 3 | `warpstorm-adsense` `v1.4.0` og `warpstorm-setup` `v2.1.0` er uploadet og aktiveret live (efter ejerens valg af publisher-ID `ca-pub-3051998776166018` vs `ca-pub-8388762344150338`), WPCode snippet `229` er deaktiveret så 40K-sider udelader AdSense, og `dark-industrial.css` + mobilmenu fungerer ved 375 px (`03-02` / `DEP5-01`). | ⏳ HUMAN NEEDED | Begge `.zip`-pakker er 100 % verificeret offline (`php -l`, `verify.py` zip-paritet, `preflight_wave5.py --offline`), men live-upload via Novamira `2.0.2` på PHP `8.5.13` udløser `Unknown named parameter $group` i `novamira/confirmation-status` (`03bedefc2abeea465ebddc2b5a9ade7a`). Afventer Hennings manuelle upload i `wp-admin` jf. `03-02-PLAN.md`. |

**Score:** 2/3 fasetruths verificeret live (`03-01`); 1 fasetruth afventer manuel ejer-handling i `wp-admin` (`03-02`).

### Påkrævede artefakter (Required Artifacts)

| Artefakt | Forventet | Status | Detaljer |
|---|---|---|---|
| `.planning/phases/03-wave5-surgical-deploy/03-CONTEXT.md` | Fasedecisioner og split mellem `03-01` og `03-02` | ✓ EXISTS + SUBSTANTIVE | Dokumenterer Extendable hero-deduplikering, beskyttede ID'er og Novamira PHP 8.5 `$group`-fejlen |
| `.planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md` | Verifikationsrapport for live Bølge 5 indholds-/WebP-deploy | ✓ EXISTS + SUBSTANTIVE | Fuld dokumentation af `ID 265–288` og alle 17 posts (`ID 19–23`, `43–54`) |
| `.planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md` | Ejer-plan (`autonomous: false`) for manuel `wp-admin` plugin-upload | ✓ EXISTS + SUBSTANTIVE | Trinvise instruktioner til publisher-ID, zip-upload og WPCode `229` deaktivering |
| `adsense/warpstorm-adsense.zip` | Pakket `warpstorm-adsense` `v1.4.0` (1.599 B) | ✓ EXISTS + SUBSTANTIVE | Består `php -l` og 1:1 `check_zip_parity` i `tools/verify.py` |
| `deploy/plugin/warpstorm-setup.zip` | Pakket `warpstorm-setup` `v2.1.0` (5.601 B) | ✓ EXISTS + SUBSTANTIVE | Består `php -l`, CSS-paritet og 1:1 `check_zip_parity` i `tools/verify.py` |

## Kravdækning (Requirements Coverage)

| Krav | Status | Blokering / Næste skridt |
|---|---|---|
| `DEP5-01`: Upload, aktivering og live-verifikation af `warpstorm-adsense.zip` (`v1.4.0`) + `warpstorm-setup.zip` (`v2.1.0`) | ⏳ HUMAN NEEDED | Ejer vælger `ca-pub-3051998776166018` vs `ca-pub-8388762344150338`, uploader begge `.zip` manuelt i `wp-admin → Plugins → Add New Plugin → Upload Plugin` og slår WPCode snippet `229` fra (`03-02-PLAN.md`) |
| `DEP5-02`: Upload af alle 24 Bølge 5 WebP-billeder med alt-tekst og `featured_media`-tildeling | ✓ SATISFIED | Alle 24 WebP (`ID 265–288`) live på `/wp-content/uploads/2026/12/*.webp` (`24/24 HTTP/2 200`) |
| `DEP5-03`: Kirurgisk udrulning af 17 artikler (`html/`, `html-v2/`) + Rank Math (`meta-updates/post-*.json`) via JSON-backup, canary `ID 46` og W3TC flush | ✓ SATISFIED | Alle 17 posts live (`20/20` URL'er `HTTP 200`, gyldig JSON-LD, `_warpstorm_disable_ads = "1"` sat på `ID 19–23`; 375 px CSS efterkontrolleres ved `03-02`) |

## Menneskelig verifikation påkrævet (Plan `03-02` i `wp-admin`)

1. **Bekræft Google AdSense publisher-ID:**
   - Beslut om `ca-pub-3051998776166018` (anvendt i WPCode snippet `229` og `Ads.txt Manager`) eller `ca-pub-8388762344150338` (pt. i `warpstorm-adsense.php`) skal bruges. Hvis `6018` vælges, opdateres `warpstorm-adsense.php` og `adsense/warpstorm-adsense.zip` genpakkes før upload.
2. **Upload og aktivér de to plugin-zips manuelt i `wp-admin`:**
   - Gå til `wp-admin → Plugins → Add New Plugin → Upload Plugin` og upload/aktivér `adsense/warpstorm-adsense.zip` (`v1.4.0`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`). *(Kald ikke `novamira/confirmation-status` på `03bedefc2abeea465ebddc2b5a9ade7a` pga. Novamira `2.0.2` PHP `8.5.13` `$group`-fejlen).*
3. **Deaktivér WPCode snippet `229` og flush W3TC-cache:**
   - Slå snippet `229` fra i `wp-admin → Code Snippets` og tøm W3TC-cachen, så `/best-warhammer-40k-army-for-beginners/` (`ID 19–23`) ikke længere udskriver `adsbygoogle.js`, mens `/best-hobby-tools/` (`ID 46`) gør, og verificér mobilmenuen ved `375 px`.

## Gaps Summary

**Ingen indholds- eller repo-mangler.** Hele Bølge 5's indholds-, WebP- og Rank Math-udrulning (`03-01`) kører verificeret i produktion på `https://warpstorm.online`. Kun det manuelle `wp-admin` plugin-upload og publisher-ID-valget i `03-02-PLAN.md` udestår (`status: human_needed`).

---
*Verificeret: 2026-12-10T16:18:00Z*
*Verifikator: Antigravity subagent*
