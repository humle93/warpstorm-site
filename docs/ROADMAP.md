# Warpstorm — Roadmap

Status pr. **10. december 2026**. Sitet er live på https://warpstorm.online (verificeret read-only via Novamira 10/12: 20 publicerede posts `ID 19–23`, `43–54`, `215–217`, 17 kladder `ID 231–257`, 10 sider og 12 JPG-mediefiler). I repoet er både **Bølge 5** og **Bølge 6 (to 100 % GW-IP-frie non-GW-guides)** samt det nye pre-flight-værktøj `tools/preflight_wave5.py` afsluttet lokalt og verificeret grønt med `python3 tools/verify.py` (19/19 artikler, 28/28 WebP-filer, 17/17 live meta) samt `preflight_wave5.py --offline` og `--live-readonly` — klar til næste ejer-godkendte kirurgiske deploy efter [`deploy/RUNBOOK.md`](../deploy/RUNBOOK.md).
Detaljer pr. post og ordtal: [`articles/00-status.md`](../articles/00-status.md).

## Mål (endgoal)

**Warpstorm skal være den mest brugbare begynder- og hobbyside for grimdark-miniaturer på engelsk, finansieret via GW-sikker Google AdSense på ikke-40K-indhold (Workbench + original Lore) samt egne digitale produkter til det originale Warpstorm-univers — uden at bygge kommerciel drift på Games Workshops IP.**

Hvorfor den vej (opdateret efter 29/11-beslutningen): GW's IP-politik nævner annonceindtægt eksplicit på 40K-baseret materiale, og affiliate-konti blev fravalgt til fordel for ren AdSense-only drift. Derfor kører 40K-begynderguider **uden** annoncer (`warpstorm_adsense_is_excluded()` i `warpstorm-adsense` v1.4.0) som organisk indgangstrafik, mens hobbyteknik (airbrush, værktøj, rust, OSL, 3D-terræn, DIY wet palette) og Warpstorms originale sci-fi-univers bærer AdSense-indtægterne (efter cookie-samtykke).

## Færdigt

| Dato | Hvad | Verifikation |
|---|---|---|
| 25/10 | Sitet bygget live: 17 posts (5 begynder, 8 Workbench, 4 Lore), sider, kategorier, Rank Math, Site Kit (GA4) | `wp_get_posts` → 17 `publish` |
| 16/11 | Projektstatus målt live og dokumenteret | `articles/00-status.md` (`f2d649e`) |
| 16/11 | Deploy-plan v2 oprettet (`deploy/RUNBOOK.md`), v1 (`deploy.sh`) spærret; live-rettelser på `/`, `/terms-conditions/`, privatlivspolitik og mediefiler | `wp_verify_rendered_page` 16/11 |
| 10/12 | **Bølge 5 — Sikkerhed & oprydning (repo):** `.gitignore` oprettet, dubletspejl `warpstorm/` (inkl. `.wp-auth*`) og `sg-women*` fjernet via `git rm`, personlig Hotmail-adresse erstattet med `contact@warpstorm.online` | `python3 tools/verify.py` |
| 10/12 | **Bølge 5 — GW-sikker AdSense v1.4.0 & mobilvenlig CSS (`warpstorm-setup` v2.1.0):** saneret `REQUEST_URI`, `warpstorm_adsense_is_excluded()`, consent-hook, sans-serif læsbarhed, link-understregninger, `:focus-visible`, `reduced-motion`, mobilmenu-sikrede selektorer, matchende `.zip`-pakker | `php -l` (`0` fejl) + `python3 tools/verify.py` |
| 10/12 | **Bølge 5 — Indhold, SEO, JSON-LD & 24 WebP-billeder (repo):** 17/17 artikler renset (AdSense-only, 0 `<h1>`, 0 døde links, GW-disclaimer, `Article`+`FAQPage`+`HowTo` JSON-LD), 17/17 `meta-updates/*.json` rettet, 24 WebP-billeder (`<= 97 KB`), CI workflow tilføjet | `python3 tools/verify.py` |
| 10/12 | **Bølge 6 — To 100 % GW-IP-frie non-GW-guides (repo):** `wet-palette-diy` (`2.878` MD / `2.706` HTML ord, `Article`+`HowTo`+`FAQPage` JSON-LD) og `the-beacons` (`1.724` MD / `1.640` HTML ord, `Article`+`FAQPage` JSON-LD, interne links til alle 4 eksisterende Lore-artikler), plus `1200×675` WebP-diagrammer (`<= 43 KB`) og udvidet `tools/verify.py` | `python3 tools/verify.py` → `ALL VERIFY CHECKS PASSED` (`19/19`) |
| 10/12 | **Bølge 5 Pre-Flight-værktøj (`tools/preflight_wave5.py`):** `--offline` validerer zip-paritet `v1.4.0`/`v2.1.0`, `html/`, `html-v2/`, `meta-updates/*.json` og `images/**/*.webp` mod `RUNBOOK.md`; `--live-readonly` bekræfter 17/17 live mål-ID'er + 10 sider + plugins uden mutationer | `preflight_wave5.py --offline` & `--live-readonly` → `PREFLIGHT PASSED` |
| 10/12 | **Bølge 5 Backup & Novamira AI Approval-gate (Fase 3 init):** `backups/` gitignoreret, komplet lokal JSON-backup gemt i `backups/live-20261210/` (21 filer), `warpstorm-adsense-1.4.0.zip` (`1.599 B`) staged i Novamira-sandkassen; installation afventer ejer-klik i `Novamira > AI Activity` (`request_id: 03bedefc2abeea465ebddc2b5a9ade7a`) | `backups/live-20261210/manifest.json` + `novamira/confirmation-status` (`pending_confirmation`) |

## Næste (anbefalet rækkefølge)

| # | Opgave | Hvem | Status i dag | Hvorfor nu |
|---|---|---|---|---|
| 1 | **Godkend & aktivér plugin-zips på live** (`adsense/warpstorm-adsense.zip` v1.4.0 + `deploy/plugin/warpstorm-setup.zip` v2.1.0) | Henning (`Novamira > AI Activity`) + agent | `warpstorm-adsense-1.4.0.zip` staged i sandkasse; **afventer klik** på [AI Activity (`03bedefc2abeea465ebddc2b5a9ade7a`)](https://warpstorm.online/wp-admin/admin.php?page=novamira-ai-activity&request=03bedefc2abeea465ebddc2b5a9ade7a). OBS: aktivt WPCode snippet `229` injicerer p.t. `ca-pub-3051998776166018` site-wide og skal afstemmes/slås fra | Aktiverer GW-IP-ekskludering af AdSense og retter mobilmenu + læsbarhed |
| 2 | **Upload WebP-billeder & deploy opdateret indhold/meta kirurgisk** (`html/`, `html-v2/`, `meta-updates/post-*.json`, canary `ID 46`) | Agent via Novamira (efter pkt. 1) + `RUNBOOK.md` | Fuld JSON-backup i `backups/live-20261210/` klar (`21` filer); `ID 15`/`ID 13` bevares urørt | Retter afklippede Rank Math-titler, fjerner tomme affiliate-disclosures, tilføjer JSON-LD og WebP-billeder med verificerede live-URL'er |
| 3 | **Cookie-samtykke (GDPR)** koblet på `warpstorm_adsense_consent_ready` og GA4 | Henning vælger CMP, Claude forbinder hook | Hook indbygget i `warpstorm-adsense.php` v1.4.0 | GDPR-krav for EU-besøgende før AdSense/GA4 kører |
| 4 | **Småting i wp-admin & nyere live-indhold (`ID 215–217`):** offentlig kontaktvej på `/contact/`, menu i Site Editor, IP-rensning af `ID 215–217`, deaktiver Novamira når ubrugt | Henning + Claude | `/privacy-policy/` allerede rettet live; øvrige punkter udestår | Lukker manglende kontaktvej, GW-disclaimer på `215–217` og sikkerhedshygiejne |
| 5 | **Nye artikler (Bølge 6):** *Wet Palette DIY* (`ID 233`) & *The Beacons* (`ID 235`) klar i repoet; *How to Paint Your First Miniature* (`ID 231`) forbeholdt Henning | Claude (repo-udkast færdige) + Henning (menneskelig 40K-guide) | `wet-palette-diy` & `the-beacons` verificeret i repo; `How to Paint...` afventer Henning | Udvider ikke-40K AdSense-indhold og bevarer menneskeligt forfatterskab på 40K |

## Senere

- **Digitale produkter til eget univers:** PDF-malerguider og farveskemaer til Industrial Zealots, Void Nomads og Corrupt Cults via Gumroad/Payhip.
- **Print-on-demand** med originale Warpstorm-motiver (uden GW-navne og -ikonografi).
- **Command Center-integration** for warpstorm.online (søgeord, AI-synlighed, løbende crawl).
- **Oprydning i ældre payload-mapper:** Når de opdaterede `html/`, `html-v2/` og `meta-updates/` er verificeret live, kan forældede `payloads/` og `payloads-ready/` arkiveres/slettes.

## Bevidst fravalgt

- Affiliate-konti, `docs/affiliate-links.csv`-udrulning og `/go/`-redirects (fravalgt til fordel for AdSense-only + egne digitale produkter, jf. 29/11-beslutning).
- WooCommerce-webshop (unødvendig ved AdSense-only og eksterne digitale PDF-platforme).
- Salg af regler, hærlister eller STL-filer af GW-modeller (IP).
- AdSense-annoncer på 40K-begynderguider (udelukkes automatisk af `warpstorm_adsense_is_excluded()`).

## Sådan holder vi den ærlig

1. Hvert punkt har en status, der skelner mellem **klar/verificeret i repoet** og **verificeret live**.
2. `python3 tools/verify.py` og `python3 tools/preflight_wave5.py --offline` skal køre grønt før commit/deploy.
3. `docs/ROADMAP.md`, `README.md` og `articles/00-status.md` opdateres i samme commit som koden.
