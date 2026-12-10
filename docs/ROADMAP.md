# Warpstorm — Roadmap

Status pr. **10. december 2026**. Sitet er live på https://warpstorm.online (17 posts, 9 sider, 12 mediefiler ved seneste live-måling 16/11 via Warp-MCP). Bølge 5 er netop afsluttet lokalt i repoet på branchen `feat/security-seo-guides-webp` og verificeret med `python3 tools/verify.py` — klar til næste kirurgiske deploy efter [`deploy/RUNBOOK.md`](../deploy/RUNBOOK.md).
Detaljer pr. post og ordtal: [`articles/00-status.md`](../articles/00-status.md).

## Mål (endgoal)

**Warpstorm skal være den mest brugbare begynder- og hobbyside for grimdark-miniaturer på engelsk, finansieret via GW-sikker Google AdSense på ikke-40K-indhold (Workbench + original Lore) samt egne digitale produkter til det originale Warpstorm-univers — uden at bygge kommerciel drift på Games Workshops IP.**

Hvorfor den vej (opdateret efter 29/11-beslutningen): GW's IP-politik nævner annonceindtægt eksplicit på 40K-baseret materiale, og affiliate-konti blev fravalgt til fordel for ren AdSense-only drift. Derfor kører 40K-begynderguider **uden** annoncer (`warpstorm_adsense_is_excluded()` i `warpstorm-adsense` v1.4.0) som organisk indgangstrafik, mens hobbyteknik (airbrush, værktøj, rust, OSL, 3D-terræn) og Warpstorms originale sci-fi-univers bærer AdSense-indtægterne (efter cookie-samtykke).

## Færdigt

| Dato | Hvad | Verifikation |
|---|---|---|
| 25/10 | Sitet bygget live: 17 posts (5 begynder, 8 Workbench, 4 Lore), sider, kategorier, Rank Math, Site Kit (GA4) | `wp_get_posts` → 17 `publish` |
| 16/11 | Projektstatus målt live og dokumenteret | `articles/00-status.md` (`f2d649e`) |
| 16/11 | Deploy-plan v2 oprettet (`deploy/RUNBOOK.md`), v1 (`deploy.sh`) spærret; live-rettelser på `/`, `/terms-conditions/`, privatlivspolitik og mediefiler | `wp_verify_rendered_page` 16/11 |
| 10/12 | **Bølge 5 — Sikkerhed & oprydning (repo):** `.gitignore` oprettet, dubletspejl `warpstorm/` (inkl. `.wp-auth*`) og `sg-women*` fjernet via `git rm`, personlig Hotmail-adresse erstattet med `contact@warpstorm.online` | `python3 tools/verify.py` |
| 10/12 | **Bølge 5 — GW-sikker AdSense v1.4.0 & mobilvenlig CSS (`warpstorm-setup` v2.1.0):** saneret `REQUEST_URI`, `warpstorm_adsense_is_excluded()`, consent-hook, sans-serif læsbarhed, link-understregninger, `:focus-visible`, `reduced-motion`, mobilmenu-sikrede selektorer, matchende `.zip`-pakker | `php -l` (`0` fejl) + `python3 tools/verify.py` |
| 10/12 | **Bølge 5 — Indhold, SEO, JSON-LD & 24 WebP-billeder (repo):** 17/17 artikler renset (AdSense-only, 0 `<h1>`, 0 døde links, GW-disclaimer, `Article`+`FAQPage`+`HowTo` JSON-LD), 17/17 `meta-updates/*.json` rettet, 24 WebP-billeder (`<= 97 KB`), CI workflow tilføjet | `python3 tools/verify.py` → `ALL VERIFY CHECKS PASSED` |

## Næste (anbefalet rækkefølge)

| # | Opgave | Hvem | Status i dag | Hvorfor nu |
|---|---|---|---|---|
| 1 | **Upload opdaterede plugin-zips på live** (`adsense/warpstorm-adsense.zip` v1.4.0 + `deploy/plugin/warpstorm-setup.zip` v2.1.0) | Henning / Royal MCP | Zips bygget og verificeret lokalt | Aktiverer GW-IP-ekskludering af AdSense og retter mobilmenu + læsbarhed |
| 2 | **Upload 24 WebP-billeder & deploy opdateret indhold/meta kirurgisk** (`html/`, `html-v2/`, `meta-updates/post-*.json`, `page-5`/`page-6`) | Claude via Royal MCP + `RUNBOOK.md` | Klar i repoet | Retter afklippede Rank Math-titler, fjerner tomme affiliate-disclosures, tilføjer JSON-LD og billeder på Workbench/Lore |
| 3 | **Cookie-samtykke (GDPR)** koblet på `warpstorm_adsense_consent_ready` og GA4 | Henning vælger CMP, Claude forbinder hook | Hook indbygget i `warpstorm-adsense.php` v1.4.0 | GDPR-krav for EU-besøgende før AdSense/GA4 kører |
| 4 | **Småting i wp-admin:** privacy-slug → `privacy-policy`, menu i Site Editor, deaktiver Novamira når ubrugt | Henning | Uændret siden 16/11 | 10–15 min. oprydning i driftssikkerhed |
| 5 | **Nye artikler (næste indholdsbølge):** "How to Paint Your First Miniature", "Wet Palette DIY", "The Beacons" | Henning + Claude | Planlagt | Udvider organisk søgetrafik og intern linkstyrke |

## Senere

- **Digitale produkter til eget univers:** PDF-malerguider og farveskemaer til Industrial Zealots, Void Nomads og Corrupt Cults via Gumroad/Payhip.
- **Print-on-demand** med originale Warpstorm-motiver (uden GW-navne og -ikonografi).
- **Command Center-integration** for warpstorm.online (søgeord, AI-synlighed, løbende crawl).
- **Oprydning i ældre payload-mapper:** Når de opdaterede `html/`, `html-v2/` og `meta-updates/` er verificeret live, kan forældede `payloads/` og `payloads-ready/` arkiveres/slettes.

## Bevidst fravalgt

- Affiliate-konti og `/go/`-redirects (fravalgt til fordel for AdSense-only + egne digitale produkter, jf. 29/11-beslutning).
- Salg af regler, hærlister eller STL-filer af GW-modeller (IP).
- AdSense-annoncer på 40K-begynderguider (udelukkes automatisk af `warpstorm_adsense_is_excluded()`).

## Sådan holder vi den ærlig

1. Hvert punkt har en status, der skelner mellem **klar/verificeret i repoet** og **verificeret live**.
2. `python3 tools/verify.py` skal køre grønt før commit og i GitHub Actions CI.
3. `docs/ROADMAP.md`, `README.md` og `articles/00-status.md` opdateres i samme commit som koden.
