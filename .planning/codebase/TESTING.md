# Test og verifikation (Testing)

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## Automatiserede test- og CI-kontroller i repositoryet

Efter PR #4 (`dd653d7`) har repoet nu en fuld Python-verifikationspakke og GitHub Actions CI:

- **Kommando:** `python3 tools/verify.py` (køres automatisk af `.github/workflows/ci.yml` på `push` og `pull_request` med Python `3.12` + `pillow` + PHP `8.3`).
- **Kontroller i `tools/verify.py`:**
  1. `check_php`: `php -l` på alle `.php`-filer, påkrævede sikkerheds- og GW-ekskluderingstokens i `adsense/warpstorm-adsense.php` samt byte-paritet mellem `deploy/css/dark-industrial.css` og plugin-kopien.
  2. `check_security_and_cleanup`: Tilstedeværelse af `.gitignore`, fravær af `warpstorm/`-spejlet, `.wp-auth*`, `sg-women*` og personlig e-mail i `*.json`, `*.html`, `*.md`, `*.form`.
  3. `check_articles`: Alle 17 artikler (`5` begynder + `8` Workbench + `4` Lore) må ikke have `<h1>` i brødtekst, synlige `Primary keyword:`/`URL:`-linjer, tomme affiliate-disclosures, døde `/shop/`- eller `/workbench/`/`/lore/`-præfiks-links, og skal have gyldig `JSON-LD` (`Article`, `FAQPage` ≥ 3 spørgsmål, `HowTo` ≥ 3 trin på Workbench) samt `<img>`-attributter på begynderguider.
  4. `check_meta`: Alle 17 `meta-updates/post-*.json` (ID 19–23, 43–54) uden afklippede titler og med 124–140 tegns beskrivelser.
  5. `check_images`: Alle 24 WebP-billeder (`12` begynder + `12` featured `1200×675`) findes og overholder filstørrelsesgrænser.
  6. `check_zip_parity`: Eksakt fil- og indholdsparitet mellem kildefiler og `adsense/warpstorm-adsense.zip` samt `deploy/plugin/warpstorm-setup.zip`.
- **Legacy v1-spærring:** `bash deploy/deploy.sh` returnerer exit code `2` uden `LEGACY_V1=1`.

## Operationel verifikation mod live (Deploy-plan v2 — `deploy/RUNBOOK.md`)

1. **Preflight & drift-tjek før skrivning (`dry_run`):**
   - Kontrollér `wp-get-site-info` (`https://warpstorm.online`, `en_US`) og eksisterende post-ID'er + `content_hash`.
   - Ved kirurgisk `wp-replace-in-post` (fx `deploy/release1-gear-sections.json`): kræv præcis `occurrences === 1`.
2. **Canary- og render-verifikation:**
   - Tøm W3 Total Cache (`fc-purge-url` / cache clear) efter skrivning.
   - Kør `royal-mcp/wp-verify-rendered-page` på ændrede URL'er (HTTP `200`, selektorkontrol).
   - Kontrollér mobilvisning ved `375 px` bredde (ingen horisontal side-overflow, fungerende mobilmenu).

## Read-only live-verifikation udført i Fase 1 (2026-12-10)

- `novamira --site warpstorm.online doctor --json` (18 `pass`, 1 lokal `credential.backend` `warn`).
- Read-only Abilities (`novamira/agent-context`, `core/get-environment-info`, `royal-mcp/wp-get-*`, `rank-math/get-settings`): 20 publicerede posts, 17 kladder, 10 sider, 23 plugins + 2 drop-ins og 12 mediefiler verificeret uden mutationer.
- `python3 tools/verify.py` kørt lokalt efter rebase på `dd653d7`: `ALL VERIFY CHECKS PASSED`.

---
*Test- og verifikationsanalyse gennemført: 2026-12-10*
