# Warpstorm.online — status (10. december 2026)

Genoprettet og opdateret med både **Bølge 5**, **Bølge 6 (to 100 % GW-IP-frie guides)** og **live read-only verifikation** via Novamira (`tools/preflight_wave5.py --live-readonly`, nul live-mutationer). Alle tal er målt direkte i repoet (`python3 tools/verify.py`) eller read-only mod `https://warpstorm.online`.

## Sitet (verificeret read-only live-tilstand, 10/12)

| | Live |
|---|---|
| Domæne | https://warpstorm.online (TLS ok). warpstorm.dk og grimdarkbuilds.com bruges ikke |
| Hosting | Simply.com / Apache (`01-ext-simply`) · WordPress 7.2 · PHP 8.5.13 · MySQL 8.4.13 |
| Sprog / tid | `en_US` · Europe/Copenhagen |
| Tema | **Extendable 2.2.3** (block-tema, ingen klassiske menuer) |
| Plugins | Rank Math SEO 1.0.284, Site Kit 1.193.0, Meow Analytics 1.3.2, Ads.txt Manager 1.4.7, W3 Total Cache 2.11.1, Imagify 2.3.5, Really Simple Security 9.8.5, Novamira 2.0.2, Royal MCP 2.0.4, Steamgears Autopilot 7.115.0 |
| Indhold live | **20 publicerede posts** (`19–23`, `43–54` samt `215–217` fra 28/11), **17 kladder** (`231–257` fra 09/12), **10 sider** |
| Billeder | 12 begynder-JPG'er i mediebiblioteket (`ID 163–174`, `0` WebP live endnu); **28 optimerede WebP-filer** klar i repoet (`images/`) |

## Indhold og ordtal i repoet (19/19 artikler verificeret 10/12)

Alle 19 HTML-filer (`html/*.html` + `html-v2/*.html`) er genereret via `deploy/tools/md2html.py` uden duplikeret `<h1>` i brødteksten, uden synlige `Primary keyword:`-linjer, uden tomme affiliate-disclosures, uden `/shop/`-, `/go/`- eller `/workbench/`/`/lore/`-præfiks-links, med `width`/`height`/`loading="lazy"`/`decoding="async"` på alle `<img>`, tydelig non-affiliation disclaimer og gyldig Schema.org `application/ld+json`.

### Begynderguides (5) — `articles/` → `html/` (`Article` + `FAQPage` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Billeder |
|---|---|---|---|
| Best Warhammer 40K Army for Beginners (19) | `01-best-warhammer-40k-army-for-beginners` | 1.244 / 1.102 | `IMAGE-01..04-*.webp` |
| How to Start Warhammer 40K (20) | `02-how-to-start-warhammer-40k` | 1.119 / 1.023 | `IMAGE-05..07-*.webp` |
| Best Warhammer 40K Starter Set Compared (21) | `03-best-warhammer-40k-starter-set` | 988 / 908 | `IMAGE-08-starter-sets.webp` |
| Space Marines Beginner Army Guide (22) | `04-space-marines-beginner-army-guide` | 950 / 867 | `IMAGE-09..10-*.webp` |
| Necrons Beginner Army Guide (23) | `05-necrons-beginner-army-guide` | 957 / 875 | `IMAGE-11..12-*.webp` |

### Workbench-guides (9: 8 live + 1 ny Bølge 6-kladde) — `articles-v2/` → `html-v2/` (`Article` + `FAQPage` + `HowTo` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Featured WebP (`1200×675`) |
|---|---|---|---|
| Easy Weathering Techniques (43) | `easy-weathering-techniques` | 1.570 / 1.463 | `featured/easy-weathering-techniques.webp` |
| 3D Printed Terrain (44) | `3d-printed-terrain` | 1.679 / 1.542 | `featured/3d-printed-terrain.webp` |
| Airbrush for Beginners (45) | `airbrush-for-beginners` | 1.762 / 1.617 | `featured/airbrush-for-beginners.webp` |
| Best Hobby Tools (46 — **Canary**) | `best-hobby-tools` | 1.664 / 1.545 | `featured/best-hobby-tools.webp` |
| How to Paint Glowing Plasma Effects (48) | `glowing-plasma-effects` | 1.678 / 1.574 | `featured/glowing-plasma-effects.webp` |
| Kitbashing Guide (49) | `kitbashing-guide` | 1.789 / 1.674 | `featured/kitbashing-guide.webp` |
| Object Source Lighting (OSL) (51) | `object-source-lighting` | 1.664 / 1.540 | `featured/object-source-lighting.webp` |
| How to Paint Rust, Chipping and Battle Damage (52) | `rust-and-battle-damage` | 1.588 / 1.481 | `featured/rust-and-battle-damage.webp` |
| **Wet Palette DIY (Bølge 6 repo-kladde / live kladde ID 233)** | `wet-palette-diy` | **2.878 / 2.706** | `featured/wet-palette-diy.webp` + `wet-palette-diy.webp` |

### Lore-universet (5: 4 live + 1 ny Bølge 6-kladde, original grimdark sci-fi) — `articles-v2/` → `html-v2/` (`Article` + `FAQPage` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Featured WebP (`1200×675`) |
|---|---|---|---|
| The Fractured Factions of the Warpstorm (47) | `chaotic-factions` | 1.160 / 1.087 | `featured/chaotic-factions.webp` |
| 7 Lost Expeditions Into the Warpstorm (50) | `lost-expedition-stories` | 1.379 / 1.298 | `featured/lost-expedition-stories.webp` |
| Warp Travel Explained (53) | `warp-travel-explained` | 1.201 / 1.126 | `featured/warp-travel-explained.webp` |
| What Is the Warpstorm? (54) | `what-is-the-warpstorm` | 1.162 / 1.095 | `featured/what-is-the-warpstorm.webp` |
| **The Beacons of the Warpstorm (Bølge 6 repo-kladde / live kladde ID 235)** | `the-beacons` | **1.724 / 1.640** | `featured/the-beacons.webp` + `the-beacons.webp` |

## Udført i Bølge 5 & Bølge 6 (10/12 — klar i repo, afventer ejer-godkendt kirurgisk deploy)

1. **Sikkerhed & oprydning:** `.gitignore` tilføjet; det forældede `warpstorm/`-spejl (inkl. `.wp-auth-juno`, `.wp-auth-online` og gamle billeder) og `sg-women*` fjernet med `git rm`; personlig Hotmail-adresse erstattet med `contact@warpstorm.online` / kontaktformular i `payloads-final/` og `payloads/`.
2. **GW-sikret AdSense (`warpstorm-adsense` v1.4.0):** `$_SERVER['REQUEST_URI']` saneret med `sanitize_text_field( wp_unslash(...) )` + `wp_parse_url(..., PHP_URL_PATH)`. Tilføjet `warpstorm_adsense_is_excluded()` (udelukker 40K-kategorier/tags + `_warpstorm_disable_ads` + filter `warpstorm_adsense_enabled` + consent-hook `warpstorm_adsense_consent_ready`). Zip genbygget og verificeret.
3. **Mobilvenlig læsbar CSS & setup-plugin (`warpstorm-setup` v2.1.0):** `body` skiftet fra `Courier New` til system-sans (`Inter, system-ui, ...`); monospace bevaret på `code, pre`; link-understregning genskabt i brødtekst; `:focus-visible`, `prefers-reduced-motion`, `.wp-block-table` horizontal scroll og indsnævrede `.wp-block-group`/`button`-selektorer så Extendables mobilmenu ikke ødelægges. `warpstorm-setup.php` bumpet til `2.1.0`, CSS synkroniseret og zip genbygget.
4. **Indhold, SEO & 24 Bølge 5 WebP-billeder:** 17 eksisterende artikler opdateret (AdSense-only jf. 29/11-beslutning, ingen tomme affiliate-disclosures eller GW-produktnavne i udstyrstabeller), alle 17 `meta-updates/post-*.json` omskrevet uden `…`-afklipning og med 124–140 tegns beskrivelser, 12 begynder-WebP (`<= 95 KB`, `1408×768`) og 12 generiske `1200×675` WebP featured-billeder (`<= 55 KB`) genereret.
5. **Bølge 6 Non-GW Guides (`wet-palette-diy` + `the-beacons`):** To 100 % GW-IP-frie artikler (nul GW-navne, varemærker eller 40K-termer) genereret med `Article` + `FAQPage` (+ `HowTo` på Wet Palette) JSON-LD, samt nye `1200×675` dark-industrial WebP-illustrationer (`wet-palette-diy.webp` `21,6 KB` og `the-beacons.webp` `43,0 KB`).
6. **CI, Verifikation & Pre-Flight (`tools/verify.py` + `tools/preflight_wave5.py`):** `tools/verify.py` udvidet til 19/19 artikler og streng GW-IP-kontrol på Bølge 6; `tools/preflight_wave5.py` validerer Bølge 5-artefakter (`--offline`) samt read-only live-mål (`--live-readonly`) mod `deploy/RUNBOOK.md`.

## Resterende planlagte artikler & nyere live-indhold

- **Live poster fra 28/11 (ikke i repo endnu):** `ID 215` (*How to Magnetize...*), `ID 216` (*How to Base...*), `ID 217` (*How to Strip Paint...*) — afventer oprydning af tomme affiliate-disclosures og GW-disclaimer.
- **Warhammer (menneskeskabt ved Henning):** *How to Paint Your First Miniature* (`ID 231` kladde) · Your First 500-Point Game (`ID 232`) · Contrast Paints (`ID 234`) · Batch Painting (`ID 241`) · Basing Guide (`ID 242`) · Miniature Photography (`ID 243`) · 40K Glossary for Beginners (`ID 244`) · Combat Patrol Explained (`ID 245`) · Best Starter Paints (`ID 251`).
- **Workbench:** *Wet Palette DIY* (**klar i repoet**, live kladde `ID 233`).
- **Lore:** *The Beacons* (**klar i repoet**, live kladde `ID 235`) · Storm-metal (`ID 252`) · Ghost Ship Stories II (`ID 253`) · Faction Deep-Dives (`ID 254–256`) · Timeline of the Storm (`ID 257`).

## Monetisering & GDPR

- **Model (beslutning 29/11):** AdSense-only på ikke-40K-indhold (Workbench + Lore) + fremtidige egne digitale produkter (PDF-malerguider til det originale Warpstorm-univers). Ingen affiliate-links i artiklerne.
- **GDPR:** Google Analytics / AdSense må først loades efter gyldigt cookie-samtykke (`warpstorm_adsense_consent_ready` filter i `warpstorm-adsense.php` v1.4.0).