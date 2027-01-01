# Warpstorm — Roadmap

Statusgrundlag: **10. december 2026**; strategisk opdatering **17. december 2026**. Se daterede liveopdateringer nedenfor. Sitet er live på https://warpstorm.online (`20` publicerede posts `ID 19–23`, `43–54`, `215–217`, `17` kladder `ID 231–257`, `10` sider). **Live-udrullet og verificeret 10/12:** alle **24 Bølge 5 WebP-billeder** (`ID 265–288`) og alle **17 Bølge 5-posts** (`ID 19–23`, `43–54`) kører nu live med renset AdSense-only HTML, `Article`/`FAQPage` (+ `HowTo`) JSON-LD, opdateret Rank Math-metadata, `featured_media` uden top-hero-duplikat samt `_warpstorm_disable_ads = "1"` på alle 5 begynder-posts (`19–23`). Publisher-ID til AdSense er bekræftet af ejeren som **`ca-pub-3051998776166018`** (`pub-3051998776166018`) og pakket i `adsense/warpstorm-adsense.zip` (`v1.4.1`, repo build; ikke live-verificeret). **Resterende ejer-handling i `wp-admin`:** manuel upload/aktivering af `warpstorm-adsense.zip` (`v1.4.1`) + `warpstorm-setup.zip` (`v2.1.0`) og deaktivering af WPCode snippet `229`, idet Novamira `2.0.2` på PHP `8.5.13` har en kendt `Unknown named parameter $group`-fejl i `novamira/confirmation-status` for `request_id: 03bedefc2abeea465ebddc2b5a9ade7a`. Bølge 6 (`wet-palette-diy` + `the-beacons`) er fortsat verificeret lokalt i repoet.
Detaljer pr. post og ordtal: [`articles/00-status.md`](../articles/00-status.md).

**Seneste indholdsstatus (15/12):** `22` publicerede posts og `15` kladder. To Wave 6-posts (`wet-palette-diy`, `the-beacons`) er publiceret. Behold 10/12-statuslinjerne nedenfor som deployhistorik; de ældre tællinger er afløst. Se [`articles/00-status.md`](../articles/00-status.md).

## Mål (endgoal)

**Warpstorm skal være den mest brugbare begynder- og hobbyside for grimdark-miniaturer på engelsk, finansieret via GW-sikker Google AdSense på ikke-40K-indhold (Workbench + original Lore) samt egne digitale produkter til det originale Warpstorm-univers — uden at bygge kommerciel drift på Games Workshops IP.**

Hvorfor den vej (opdateret efter 29/11-beslutningen): GW's IP-politik nævner annonceindtægt eksplicit på 40K-baseret materiale, og affiliate-konti blev fravalgt til fordel for ren AdSense-only drift. Derfor kører 40K-begynderguider **uden** annoncer (`warpstorm_adsense_is_excluded()` i `warpstorm-adsense` v1.4.1 + `_warpstorm_disable_ads = "1"` sat live på `ID 19–23`) som organisk indgangstrafik, mens hobbyteknik (airbrush, værktøj, rust, OSL, 3D-terræn, DIY wet palette) og Warpstorms originale sci-fi-univers bærer AdSense-indtægterne (efter cookie-samtykke).

## Færdigt

| Dato | Hvad | Verifikation |
|---|---|---|
| 25/10 | Sitet bygget live: 17 posts (5 begynder, 8 Workbench, 4 Lore), sider, kategorier, Rank Math, Site Kit (GA4) | `wp_get_posts` → 17 `publish` |
| 16/11 | Projektstatus målt live og dokumenteret | `articles/00-status.md` (`f2d649e`) |
| 16/11 | Deploy-plan v2 oprettet (`deploy/RUNBOOK.md`), v1 (`deploy.sh`) spærret; live-rettelser på `/`, `/terms-conditions/`, privatlivspolitik og mediefiler | `wp_verify_rendered_page` 16/11 |
| 10/12 | **Bølge 5 — Sikkerhed & oprydning (repo):** `.gitignore` oprettet, dubletspejl `warpstorm/` (inkl. `.wp-auth*`) og `sg-women*` fjernet via `git rm`, personlig Hotmail-adresse erstattet med `contact@warpstorm.online` | `python3 tools/verify.py` |
| 10/12 | **Bølge 5 — GW-sikker AdSense v1.4.0 (`ca-pub-3051998776166018`) & mobilvenlig CSS (`warpstorm-setup` v2.1.0):** ejer-bekræftet publisher-ID `ca-pub-3051998776166018` (`pub-3051998776166018`), saneret `REQUEST_URI`, `warpstorm_adsense_is_excluded()`, consent-hook, sans-serif læsbarhed, link-understregninger, `:focus-visible`, `reduced-motion`, mobilmenu-sikrede selektorer, matchende `.zip`-pakker | `php -l` (`0` fejl) + `python3 tools/verify.py` + `preflight_wave5.py --offline` |
| 10/12 | **Bølge 5 — Indhold, SEO, JSON-LD & 24 WebP-billeder (repo):** 17/17 artikler renset (AdSense-only, 0 `<h1>`, 0 døde links, GW-disclaimer, `Article`+`FAQPage`+`HowTo` JSON-LD), 17/17 `meta-updates/*.json` rettet, 24 WebP-billeder (`<= 97 KB`), CI workflow tilføjet | `python3 tools/verify.py` |
| 10/12 | **Bølge 6 — To 100 % GW-IP-frie non-GW-guides (repo):** `wet-palette-diy` (`2.878` MD / `2.706` HTML ord, `Article`+`HowTo`+`FAQPage` JSON-LD) og `the-beacons` (`1.724` MD / `1.640` HTML ord, `Article`+`FAQPage` JSON-LD, interne links til alle 4 eksisterende Lore-artikler), plus `1200×675` WebP-diagrammer (`<= 43 KB`) og udvidet `tools/verify.py` | `python3 tools/verify.py` → `ALL VERIFY CHECKS PASSED` (`19/19`) |
| 10/12 | **Bølge 5 Pre-Flight & Fuld JSON-Backup:** `tools/preflight_wave5.py` validerer `--offline` & `--live-readonly`; gitignoreret lokal JSON-backup gemt i `backups/live-20261210/` (21 filer) | `preflight_wave5.py` + `backups/live-20261210/manifest.json` |
| 10/12 | **Bølge 5 Live-udrulning — 24 WebP-billeder & 17 Posts (`ID 19–23`, `43–54`):** Alle 24 WebP'er uploadet (`ID 265–288`, `HTTP 200 image/webp`), canary `ID 46` (`best-hobby-tools`) + resterende 16 posts opdateret kirurgisk med live WebP-URL'er, `featured_media` uden top-hero-duplikat, Rank Math SEO-meta, `Article`/`FAQPage`/`HowTo` JSON-LD og `_warpstorm_disable_ads = "1"` på `ID 19–23`; W3TC-cache flushet | `curl` `HTTP 200` på alle 24 WebP'er, 17/17 posts + `/`, `/workbench/`, `/lore/` (`0` `/go/`, `0` GW-produktnavne) + DB read-verify |

## Næste (anbefalet rækkefølge)

| # | Opgave | Hvem | Status i dag | Hvorfor nu |
|---|---|---|---|---|
| 1 | **Manuel upload & aktivering af plugin-zips i `wp-admin` (`adsense/warpstorm-adsense.zip` v1.4.1 + `deploy/plugin/warpstorm-setup.zip` v2.1.0)** | Henning (`wp-admin → Plugins`) | **Udestår manuelt (Plan `03-02`):** Publisher-ID er bekræftet som `ca-pub-3051998776166018` og pakket i `adsense/warpstorm-adsense.zip` (v1.4.1). Novamira `2.0.2` på PHP `8.5.13` fejler på `confirmation-status` (`Unknown named parameter $group` på `03bedefc2abeea465ebddc2b5a9ade7a`), så begge `.zip`-pakker skal uploades manuelt i `wp-admin`, hvorefter **WPCode snippet `229` deaktiveres** | Aktiverer GW-IP-ekskludering (`_warpstorm_disable_ads = "1"` er allerede sat live på `ID 19–23`) samt mobilmenu + læsbarhed |
| 2 | **Cookie-samtykke (GDPR)** koblet på `warpstorm_adsense_consent_ready` og GA4 | Henning vælger CMP, Claude forbinder hook | Hook indbygget i `warpstorm-adsense.php` v1.4.1 | GDPR-krav for EU-besøgende før AdSense/GA4 kører |
| 3 | **Småting i wp-admin & nyere live-indhold (`ID 215–217`):** offentlig kontaktvej på `/contact/`, menu i Site Editor, IP-rensning af `ID 215–217`, deaktiver Novamira når ubrugt | Henning + Claude | `/privacy-policy/` (`ID 15`) og `/contact/` (`ID 13`) bevaret urørt; `ID 215–217` udestår til Fase 5 | Lukker manglende kontaktvej, GW-disclaimer på `215–217` og sikkerhedshygiejne |
| 4 | **Bølge 6 og næste guide** | Henning + agent | *Wet Palette DIY* og *The Beacons* er begge publiceret. Tilføj links fra de respektive hubs. *How to Paint Your First Miniature* ligger som kladde til Henning. | Afslutter de resterende indholdskrav |

## Søgesynlighed og Bølge 5-kontrol · 15. december 2026

`site:warpstorm.online` og domænesøgningen viste omtale på tredjepartssider. Ingen af resultaterne viste en side fra Warpstorm. Ejerens Search Console-ejendom kan afklare status pr. URL med [URL Inspection](https://support.google.com/webmasters/answer/12482179).

- [robots.txt](https://warpstorm.online/robots.txt) annoncerer [sitemap_index.xml](https://warpstorm.online/sitemap_index.xml) med tre gyldige XML-undersitemaps og 32 URL'er. 31 returnerede HTTP 200 med selvrefererende canonical og uden `noindex`. `/privacy-policy-2/` returnerede HTTP 404. Den [gældende politik](https://warpstorm.online/privacy-policy/) returnerede HTTP 200.
- **Fase 3 · Plan 03-02.** Brug AdSense v1.4.1 med samtykkekontrol og Setup v2.1.0 ved det næste adminvindue. CMP, sidecache, liveaktivering og deaktivering af WPCode `229` udestår. Afstem den forældede privatlivs-URL med WordPress, behold den gældende politik, og kontrollér efter cachetømning at sitemappet kun indeholder den gældende URL. Bevar en vej videre fra den gamle URL med omdirigering til den gældende politik.
- **Indekseringskontrol.** Inspicér forsiden og [Start Here](https://warpstorm.online/start-here/) i Search Console og kontrollér at sitemap er behandlet.

## Drift efter deaktivering af WPCode 229 · 15. december 2026

Ejerens godkendte deaktivering satte WPCode-snippet 229 til kladde og bevarede koden. Kun 229 forsvandt fra WPCode-cachen. Friske svar viser én AdSense-laster, identificeret som Site Kit via HTML-kommentaren omkring scriptet. Den findes også på 40K-guiden. Ældre cachesvar viste begge lastere. GA-tagget var til stede. Ads-aktivering efter samtykke og IP-ekskluderingen er fortsat åbne.

Ejeren valgte at beholde Site Kit og holde WPCode 229 deaktiveret. W3 Total Cache's sidecache blev tømt. Efter tømningen viste alle 31 fungerende sitemap-URL'er nøjagtig én AdSense-laster fra Site Kit. Den gamle `/privacy-policy-2/` returnerer stadig 404. Site Kit leverer også lasteren på 40K-guiden, så ekskluderingen og samtykket skal stadig verificeres.

Wave 6-artiklerne er begge live. Femten andre indlæg i kladdeudvalget blev bekræftet som kladder. Se [artikelstatus](../articles/00-status.md#status-for-bølge-6-og-de-17-tidligere-kladder--15-december-2026).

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

**14/12/2026 — AdSense v1.4.1 (repo, ikke live):** Samtykke er nu fail-closed; CMP skal eksplicit returnere boolean `true` via `warpstorm_adsense_consent_ready`. `warpstorm_adsense_enabled` kan kun deaktivere tilladte annoncer og kan ikke omgå IP-, preview-, feed- eller samtykkebeskyttelse. Før live-aktivering: verificér CMP-integrationen og at sidecache ikke genbruger samtykkeafhængig HTML mellem besøgende, samt at WPCode snippet 229 ikke indlæser annoncer uden om beskyttelsen. Brug den opdaterede ZIP v1.4.1, ikke historiske v1.4.0. Regression: `php tools/test_adsense_consent.php` (15 scenarier), også i `tools/verify.py`. Ingen ny live-status påstås.
## Business, keywords and AEO · 17 December 2026

The current strategy brief is [`BUSINESS-SEO-AEO-PLAN-2026-12-17.md`](BUSINESS-SEO-AEO-PLAN-2026-12-17.md). It keeps the business model AdSense-only on consent-approved non-GW content, protects the ad-free 40K funnel, and records the missing GSC/earnings baseline instead of guessing. Live deployment gates and IP rules above remain authoritative.

## 2026-12-18

- `deploy/css/h1-contrast-fix.css`: kontrastfix til artikel-H1 (mørk på mørk). Klar som kladde, IKKE udrullet. Udrulning via RUNBOOK (canary + rollback).

## Live-scan 1. januar 2027

**Faktisk tilstand målt live over HTTPS + WP REST (1. januar 2027):**

- **Publiceret indhold:** `119` publicerede indlæg, `14` sider og `20` kategorier (`0` indlæg under 300 ord i de første 100 indlæg).
- **Verificeret live OK:** `HTTP 200` på `/`, `/robots.txt`, `/sitemap_index.xml`, `/ads.txt` (`pub-3051998776166018`), `/llms.txt` og `/.well-known/security.txt` (`contact@warpstorm.online`). `/best-warhammer-40k-army-for-beginners/` er bekræftet **annoncefri** (`adsbygoogle_loaded=False`). `/privacy-policy-2/` viderestiller til `/privacy-policy/` (`HTTP 301` → `200`). `/contact/` har formular/mail. Complianz blocking aktiv (`cmplz_blocking=True`). `REST users` returnerer `401`.
- **Åbne fejl fundet live:**
  1. `3` nye posts fra `2027-01-01` mangler `featured_media` (`img=0`): `#953` (`wet-palette-guide-miniatures`), `#964` (`streaking-grime-alternative`) og `#1049` (`grim-or-grime`).
  2. `/category/uncategorized/` (`noindex`) optræder stadig i `category-sitemap.xml`.
  3. Aflæs Googles præcise AdSense-afslagsgrund (17./27. dec.) og gennemgå billedrettigheder før ny AdSense-vurdering.
  4. `deploy/css/h1-contrast-fix.css` og Prio 1-kladde (`magnetic vs foam cases`, 26/12) afventer gennemgang/udrulning i Phase 5.

