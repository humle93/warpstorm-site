# Warpstorm.online — status (10. december 2026)

Genoprettet og opdateret med både **Bølge 5 (live-udrullet 10/12 for alle 24 WebP-medier og alle 17 posts)** og **Bølge 6 (to 100 % GW-IP-frie guides klar i repo)**. Alle live-resultater er målt via Novamira og `curl` mod `https://warpstorm.online` efter fuld W3TC-cache-purge; repo-tal er målt via `python3 tools/verify.py`.

## Sitet (verificeret live-tilstand, 10/12)

| | Live |
|---|---|
| Domæne | https://warpstorm.online (TLS ok). warpstorm.dk og grimdarkbuilds.com bruges ikke |
| Hosting | Simply.com / Apache (`01-ext-simply`) · WordPress 7.2 · PHP 8.5.13 · MySQL 8.4.13 |
| Sprog / tid | `en_US` · Europe/Copenhagen |
| Tema | **Extendable 2.2.3** (block-tema, ingen klassiske menuer) |
| Plugins | Rank Math SEO 1.0.284, Site Kit 1.193.0, Meow Analytics 1.3.2, Ads.txt Manager 1.4.7, W3 Total Cache 2.11.1, Imagify 2.3.5, Really Simple Security 9.8.5, Novamira 2.0.2, Royal MCP 2.0.4, Steamgears Autopilot 7.115.0, WPCode Lite 2.4.3 (`snippet 229` aktivt indtil manuelt plugin-skifte) |
| Indhold live | **20 publicerede posts** (`19–23`, `43–54` opdateret i Bølge 5 den 10/12 + `215–217` fra 28/11), **17 kladder** (`231–257`), **10 sider** (`ID 13` `/contact/` og `ID 15` `/privacy-policy/` bevaret urørt) |
| Billeder | **24 Bølge 5 WebP-billeder** live (`ID 265–288` under `/wp-content/uploads/2026/12/`, alle `HTTP 200 image/webp`) + 12 ældre JPG'er (`ID 163–174`); 2 Bølge 6-diagrammer (`wet-palette-diy.webp`, `the-beacons.webp`) klar i repoet |

## Indhold og ordtal i repoet (19/19 artikler verificeret 10/12)

Alle 19 HTML-filer (`html/*.html` + `html-v2/*.html`) er genereret via `deploy/tools/md2html.py` uden duplikeret `<h1>` i brødteksten, uden synlige `Primary keyword:`-linjer, uden tomme affiliate-disclosures, uden `/shop/`-, `/go/`- eller `/workbench/`/`/lore/`-præfiks-links, med `width`/`height`/`loading="lazy"`/`decoding="async"` på alle `<img>`, tydelig non-affiliation disclaimer og gyldig Schema.org `application/ld+json`. På live er de 17 Bølge 5-posts udrullet med omskrevet live-URL til `/wp-content/uploads/2026/12/*.webp` og uden duplikeret top-hero-billede i brødteksten (Extendable viser `featured_media` øverst).

### Begynderguides (5) — `articles/` → `html/` (`Article` + `FAQPage` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Billeder |
|---|---|---|---|
| Best Warhammer 40K Army for Beginners (19) | `01-best-warhammer-40k-army-for-beginners` | 1.244 / 1.102 | `IMAGE-01..04-*.webp` (featured `ID 266`, `_warpstorm_disable_ads = 1`) |
| How to Start Warhammer 40K (20) | `02-how-to-start-warhammer-40k` | 1.119 / 1.023 | `IMAGE-05..07-*.webp` (featured `ID 270`, `_warpstorm_disable_ads = 1`) |
| Best Warhammer 40K Starter Set Compared (21) | `03-best-warhammer-40k-starter-set` | 988 / 908 | `IMAGE-08-starter-sets.webp` (featured `ID 273`, `_warpstorm_disable_ads = 1`) |
| Space Marines Beginner Army Guide (22) | `04-space-marines-beginner-army-guide` | 950 / 867 | `IMAGE-09..10-*.webp` (featured `ID 274`, `_warpstorm_disable_ads = 1`) |
| Necrons Beginner Army Guide (23) | `05-necrons-beginner-army-guide` | 957 / 875 | `IMAGE-11..12-*.webp` (featured `ID 276`, `_warpstorm_disable_ads = 1`) |

### Workbench-guides (9: 8 live + 1 ny Bølge 6-kladde) — `articles-v2/` → `html-v2/` (`Article` + `FAQPage` + `HowTo` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Featured WebP (`1200×675`) |
|---|---|---|---|
| Easy Weathering Techniques (43) | `easy-weathering-techniques` | 1.570 / 1.463 | `featured/easy-weathering-techniques.webp` (`ID 278` live) |
| 3D Printed Terrain (44) | `3d-printed-terrain` | 1.679 / 1.542 | `featured/3d-printed-terrain.webp` (`ID 279` live) |
| Airbrush for Beginners (45) | `airbrush-for-beginners` | 1.762 / 1.617 | `featured/airbrush-for-beginners.webp` (`ID 280` live) |
| Best Hobby Tools (46 — **Canary**) | `best-hobby-tools` | 1.664 / 1.545 | `featured/best-hobby-tools.webp` (`ID 265` live) |
| How to Paint Glowing Plasma Effects (48) | `glowing-plasma-effects` | 1.678 / 1.574 | `featured/glowing-plasma-effects.webp` (`ID 282` live) |
| Kitbashing Guide (49) | `kitbashing-guide` | 1.789 / 1.674 | `featured/kitbashing-guide.webp` (`ID 283` live) |
| Object Source Lighting (OSL) (51) | `object-source-lighting` | 1.664 / 1.540 | `featured/object-source-lighting.webp` (`ID 285` live) |
| How to Paint Rust, Chipping and Battle Damage (52) | `rust-and-battle-damage` | 1.588 / 1.481 | `featured/rust-and-battle-damage.webp` (`ID 286` live) |
| **Wet Palette DIY (Bølge 6 repo-kladde / live kladde ID 233)** | `wet-palette-diy` | **2.878 / 2.706** | `featured/wet-palette-diy.webp` + `wet-palette-diy.webp` |

### Lore-universet (5: 4 live + 1 ny Bølge 6-kladde, original grimdark sci-fi) — `articles-v2/` → `html-v2/` (`Article` + `FAQPage` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Featured WebP (`1200×675`) |
|---|---|---|---|
| The Fractured Factions of the Warpstorm (47) | `chaotic-factions` | 1.160 / 1.087 | `featured/chaotic-factions.webp` (`ID 281` live) |
| 7 Lost Expeditions Into the Warpstorm (50) | `lost-expedition-stories` | 1.379 / 1.298 | `featured/lost-expedition-stories.webp` (`ID 284` live) |
| Warp Travel Explained (53) | `warp-travel-explained` | 1.201 / 1.126 | `featured/warp-travel-explained.webp` (`ID 287` live) |
| What Is the Warpstorm? (54) | `what-is-the-warpstorm` | 1.162 / 1.095 | `featured/what-is-the-warpstorm.webp` (`ID 288` live) |
| **The Beacons of the Warpstorm (Bølge 6 repo-kladde / live kladde ID 235)** | `the-beacons` | **1.724 / 1.640** | `featured/the-beacons.webp` + `the-beacons.webp` |

## Udrullet live & resterende ejer-handling (10/12)

1. **Live-udrullet & verificeret 10/12 (24 WebP-medier + 17 Bølge 5-posts):**
   - **24 Bølge 5 WebP-billeder** uploadet til mediebiblioteket (`ID 265–288`), alle verificeret med `HTTP 200` + `content-type: image/webp` og gemt i gitignoreret `backups/live-20261210/uploaded-media-map.json`.
   - **Canary (`ID 46` `best-hobby-tools`) & øvrige 16 posts (`ID 19–23`, `43–45`, `47–54`)** opdateret kirurgisk med live WebP-URL'er, `featured_media` uden top-hero-duplikat, `Article`/`FAQPage` (+ `HowTo` på Workbench) JSON-LD og renset Rank Math-metadata (`rank_math_title`, `rank_math_description`, `rank_math_focus_keyword`).
   - **`_warpstorm_disable_ads = "1"`** sat eksplicit på alle 5 begynder-posts (`ID 19–23`).
   - **W3TC-cache flushet** og verificeret live (`HTTP 200`, `1` `<h1>`, `0` `/go/`, `0` affiliate-rester, `0` GW-produktnavne i udstyrstabeller) på alle 17 URL'er samt `/`, `/workbench/` og `/lore/`.
2. **Resterende manuel ejer-handling i `wp-admin` (plugins):**
   - Publisher-ID er bekræftet af ejeren som **`ca-pub-3051998776166018`** (`pub-3051998776166018`, matchende `Ads.txt Manager` og hidtidigt WPCode snippet `229`), og `adsense/warpstorm-adsense.zip` (`v1.4.0`, `1.599 B`) er genpakket og verificeret.
   - `adsense/warpstorm-adsense.zip` (`v1.4.0`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) skal uploades/aktiveres manuelt under **Plugins → Tilføj nyt → Upload plugin**, fordi Novamira `2.0.2` på PHP `8.5.13` rammer `Unknown named parameter $group` i `novamira/confirmation-status` ved `attention: 9` plugin-installation (`03bedefc2abeea465ebddc2b5a9ade7a`).
   - **Deaktivér derefter WPCode snippet `229`** og tøm W3TC-cachen, så 40K-sider (`ID 19–23`, `_warpstorm_disable_ads = "1"`) reelt holdes fri for AdSense.
3. **Klar i repoet (ikke deployet til live endnu):**
   - **Bølge 6 Non-GW Guides (`wet-palette-diy` + `the-beacons`):** 100 % GW-IP-frie artikler + `1200×675` WebP-illustrationer verificeret af `tools/verify.py` (`19/19`).
   - **Sikkerhed & oprydning:** `.gitignore` inkl. `backups/`, `warpstorm/` og `sg-women*` fjernet, personlig e-mail erstattet med `contact@warpstorm.online`.

## Resterende planlagte artikler & nyere live-indhold

- **Live poster fra 28/11 (ikke i repo endnu):** `ID 215` (*How to Magnetize...*), `ID 216` (*How to Base...*), `ID 217` (*How to Strip Paint...*) — afventer oprydning af tomme affiliate-disclosures og GW-disclaimer.
- **Warhammer (menneskeskabt ved Henning):** *How to Paint Your First Miniature* (`ID 231` kladde) · Your First 500-Point Game (`ID 232`) · Contrast Paints (`ID 234`) · Batch Painting (`ID 241`) · Basing Guide (`ID 242`) · Miniature Photography (`ID 243`) · 40K Glossary for Beginners (`ID 244`) · Combat Patrol Explained (`ID 245`) · Best Starter Paints (`ID 251`).
- **Workbench:** *Wet Palette DIY* (**klar i repoet**, live kladde `ID 233`).
- **Lore:** *The Beacons* (**klar i repoet**, live kladde `ID 235`) · Storm-metal (`ID 252`) · Ghost Ship Stories II (`ID 253`) · Faction Deep-Dives (`ID 254–256`) · Timeline of the Storm (`ID 257`).

## Monetisering & GDPR

- **Model (beslutning 29/11):** AdSense-only på ikke-40K-indhold (Workbench + Lore) + fremtidige egne digitale produkter (PDF-malerguider til det originale Warpstorm-univers). Ingen affiliate-links i artiklerne.
- **GDPR:** Google Analytics / AdSense må først loades efter gyldigt cookie-samtykke (`warpstorm_adsense_consent_ready` filter i `warpstorm-adsense.php` v1.4.0).

**14/12/2026 — AdSense v1.4.1 (repo, ikke live):** Samtykke er nu fail-closed; CMP skal eksplicit returnere boolean `true` via `warpstorm_adsense_consent_ready`. `warpstorm_adsense_enabled` kan kun deaktivere tilladte annoncer og kan ikke omgå IP-, preview-, feed- eller samtykkebeskyttelse. Før live-aktivering: verificér CMP-integrationen og at sidecache ikke genbruger samtykkeafhængig HTML mellem besøgende, samt at WPCode snippet 229 ikke indlæser annoncer uden om beskyttelsen. Brug den opdaterede ZIP v1.4.1, ikke historiske v1.4.0. Regression: `php tools/test_adsense_consent.php` (15 scenarier), også i `tools/verify.py`. Ingen ny live-status påstås.

## Status for Bølge 6 og de 17 tidligere kladder · 15. december 2026

WordPress viser 15 kladder og to publicerede artikler i dette udvalg. Ordtallene er målt i den lagrede WordPress-brødtekst uden HTML, script og CSS. Status blev læst via Novamira.

| ID | Slug | Status | Ord | Spor | Handling |
| --- | --- | --- | ---: | --- | --- |
| 231 | `how-to-paint-your-first-miniature` | `draft` | 366 | 40K · ejerforfatter | Reserveret til Henning i fase 6. |
| 232 | `first-500-point-game-warhammer-40k` | `draft` | 255 | 40K · ejerforfatter | Behold som kladde. |
| 233 | `wet-palette-diy` | `publish` | 2706 | Non-GW Workbench | Publiceret. Opret ikke igen. |
| 234 | `contrast-paints-for-beginners` | `draft` | 219 | 40K · ejerforfatter | Behold som kladde. |
| 235 | `the-beacons` | `publish` | 1632 | Original Lore | Publiceret. Opret ikke igen. |
| 241 | `batch-painting-miniatures` | `draft` | 262 | Workbench · GW-produktomtale | Kladde. Erstat navngivne produkter ved non-GW-redigering. |
| 242 | `miniature-basing-guide` | `draft` | 266 | Workbench | Kladde. Gennemgå værktøjseksempler. |
| 243 | `miniature-photography-for-beginners` | `draft` | 237 | Workbench | Kladde. Gennemgå eksempler og billeder. |
| 244 | `warhammer-40k-glossary-for-beginners` | `draft` | 328 | 40K · ejerforfatter | Behold som kladde. |
| 245 | `combat-patrol-boxes-explained` | `draft` | 241 | 40K · ejerforfatter | Behold som kladde. |
| 251 | `best-starter-paints-for-miniatures` | `draft` | 302 | Workbench · GW-produktomtale | Kladde. Erstat navngivne produkter ved non-GW-redigering. |
| 252 | `storm-metal-warpstorm` | `draft` | 232 | Original Lore | Kladde. Gennemgå før udgivelse. |
| 253 | `ghost-ship-stories-ii` | `draft` | 255 | Original Lore | Kladde. Gennemgå før udgivelse. |
| 254 | `the-industrial-zealots-faction-guide` | `draft` | 213 | Original Lore | Kladde. Gennemgå før udgivelse. |
| 255 | `the-void-nomads-faction-guide` | `draft` | 220 | Original Lore | Kladde. Gennemgå før udgivelse. |
| 256 | `the-corrupt-cults-faction-guide` | `draft` | 207 | Original Lore | Kladde. Gennemgå før udgivelse. |
| 257 | `warpstorm-timeline` | `draft` | 225 | Original Lore | Kladde. Gennemgå før udgivelse. |

De to Bølge 6-artikler har selvrefererende canonical, et enkelt H1, WebP-forsidebillede og forventede Article/FAQPage-schemaer. Wet Palette DIY har også HowTo. De respektive hub-links blev ikke fundet på Workbench eller Lore. Rank Math-titlen for 233 er afkortet midt i sidste ord på live-sitet. [Repoets korrigerede SEO-titel](../meta-updates/post-233.json) er klar til en særskilt live-opdatering. Metadatafilen til 235 matcher live.
