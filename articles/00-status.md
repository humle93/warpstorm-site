# Warpstorm.online — status (10. december 2026)

Genoprettet og opdateret efter 21/11-regressionen (`20ec64c`), som ved et uheld overskrev 16/11-live-statussen med det gamle 25/10-notat. Alle tal her er målt direkte i repoet (`python3 tools/verify.py`) eller dokumenteret fra seneste live-måling (Warp-MCP 16/11).

## Sitet (seneste kendte live-tilstand, 16/11)

| | Live |
|---|---|
| Domæne | https://warpstorm.online (TLS ok). warpstorm.dk og grimdarkbuilds.com bruges ikke |
| Hosting | Hostinger · WordPress 7.1.4 · PHP 8.5 · MySQL 8.4 · 110 GB fri |
| Sprog / tid | `en_US` · Europe/Copenhagen |
| Tema | **Extendable 2.2.0** (ikke TT5 som i planen fra oktober) |
| Plugins | Rank Math, Site Kit, Meow Analytics, Ads.txt Manager, W3 Total Cache, Imagify, Really Simple Security, Royal MCP m.fl. |
| Kategorier | Hobby 8 · Guides 3 · Armies 3 · Lore 3 · News 0 · Strategy 0 (ingen `/workbench/`- eller `/lore/`-URL-præfikser) |
| Billeder | 12 begynderbilleder uploadet til mediebiblioteket 16/11 (id 163–174); 24 optimerede WebP-billeder klar i repoet (`images/`) |

## Indhold og ordtal i repoet (17/17 artikler opdateret 10/12)

Alle 17 HTML-filer (`html/*.html` + `html-v2/*.html`) er genereret via `deploy/tools/md2html.py` uden duplikeret `<h1>` i brødteksten, uden synlige `Primary keyword:`-linjer, uden tomme affiliate-disclosures, uden `/shop/`-, `/go/`- eller `/workbench/`/`/lore/`-præfiks-links, med `width`/`height`/`loading="lazy"`/`decoding="async"` på alle `<img>`, tydelig Games Workshop non-affiliation disclaimer og gyldig Schema.org `application/ld+json`.

### Begynderguides (5) — `articles/` → `html/` (`Article` + `FAQPage` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Billeder |
|---|---|---|---|
| Best Warhammer 40K Army for Beginners (19) | `01-best-warhammer-40k-army-for-beginners` | 1.244 / 1.102 | `IMAGE-01..04-*.webp` |
| How to Start Warhammer 40K (20) | `02-how-to-start-warhammer-40k` | 1.119 / 1.023 | `IMAGE-05..07-*.webp` |
| Best Warhammer 40K Starter Set Compared (21) | `03-best-warhammer-40k-starter-set` | 988 / 908 | `IMAGE-08-starter-sets.webp` |
| Space Marines Beginner Army Guide (22) | `04-space-marines-beginner-army-guide` | 950 / 867 | `IMAGE-09..10-*.webp` |
| Necrons Beginner Army Guide (23) | `05-necrons-beginner-army-guide` | 957 / 875 | `IMAGE-11..12-*.webp` |

### Workbench-guides (8) — `articles-v2/` → `html-v2/` (`Article` + `FAQPage` + `HowTo` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Featured WebP (`1200×675`) |
|---|---|---|---|
| Easy Weathering Techniques (43) | `easy-weathering-techniques` | 1.570 / 1.463 | `featured/easy-weathering-techniques.webp` |
| 3D Printed Terrain (44) | `3d-printed-terrain` | 1.679 / 1.542 | `featured/3d-printed-terrain.webp` |
| Airbrush for Beginners (45) | `airbrush-for-beginners` | 1.762 / 1.617 | `featured/airbrush-for-beginners.webp` |
| Best Hobby Tools (46) | `best-hobby-tools` | 1.664 / 1.545 | `featured/best-hobby-tools.webp` |
| How to Paint Glowing Plasma Effects (48) | `glowing-plasma-effects` | 1.678 / 1.574 | `featured/glowing-plasma-effects.webp` |
| Kitbashing Guide (49) | `kitbashing-guide` | 1.789 / 1.674 | `featured/kitbashing-guide.webp` |
| Object Source Lighting (OSL) (51) | `object-source-lighting` | 1.664 / 1.540 | `featured/object-source-lighting.webp` |
| How to Paint Rust, Chipping and Battle Damage (52) | `rust-and-battle-damage` | 1.588 / 1.481 | `featured/rust-and-battle-damage.webp` |

### Lore-universet (4, original grimdark sci-fi) — `articles-v2/` → `html-v2/` (`Article` + `FAQPage` JSON-LD)

| Post (WP id) | Filnavn | Ord (MD / HTML) | Featured WebP (`1200×675`) |
|---|---|---|---|
| The Fractured Factions of the Warpstorm (47) | `chaotic-factions` | 1.160 / 1.087 | `featured/chaotic-factions.webp` |
| 7 Lost Expeditions Into the Warpstorm (50) | `lost-expedition-stories` | 1.379 / 1.298 | `featured/lost-expedition-stories.webp` |
| Warp Travel Explained (53) | `warp-travel-explained` | 1.201 / 1.126 | `featured/warp-travel-explained.webp` |
| What Is the Warpstorm? (54) | `what-is-the-warpstorm` | 1.162 / 1.095 | `featured/what-is-the-warpstorm.webp` |

## Udført i Bølge 5 (10/12 — klar i repo, afventer kirurgisk deploy)

1. **Sikkerhed & oprydning:** `.gitignore` tilføjet; det forældede `warpstorm/`-spejl (inkl. `.wp-auth-juno`, `.wp-auth-online` og gamle billeder) og `sg-women*` fjernet med `git rm`; personlig Hotmail-adresse erstattet med `contact@warpstorm.online` / kontaktformular i `payloads-final/` og `payloads/`.
2. **GW-sikret AdSense (`warpstorm-adsense` v1.4.0):** `$_SERVER['REQUEST_URI']` saneret med `sanitize_text_field( wp_unslash(...) )` + `wp_parse_url(..., PHP_URL_PATH)`. Tilføjet `warpstorm_adsense_is_excluded()` (udelukker 40K-kategorier/tags + `_warpstorm_disable_ads` + filter `warpstorm_adsense_enabled` + consent-hook `warpstorm_adsense_consent_ready`). Zip genbygget og verificeret.
3. **Mobilvenlig læsbar CSS & setup-plugin (`warpstorm-setup` v2.1.0):** `body` skiftet fra `Courier New` til system-sans (`Inter, system-ui, ...`); monospace bevaret på `code, pre`; link-understregning genskabt i brødtekst; `:focus-visible`, `prefers-reduced-motion`, `.wp-block-table` horizontal scroll og indsnævrede `.wp-block-group`/`button`-selektorer så Extendables mobilmenu ikke ødelægges. `warpstorm-setup.php` bumpet til `2.1.0` (fra eksisterende `2.0.0`), CSS synkroniseret og zip genbygget.
4. **Indhold, SEO & 24 WebP-billeder:** Alle 17 artikler opdateret (AdSense-only jf. 29/11-beslutning, ingen tomme affiliate-disclosures eller GW-produktnavne i udstyrstabeller), alle 17 `meta-updates/post-*.json` omskrevet uden `…`-afklipning og med 124–140 tegns beskrivelser, 12 begynder-JPG'er konverteret til `<= 95 KB` WebP (`1408×768`) og 12 nye generiske `1200×675` WebP featured-billeder (`<= 55 KB`, 0 tekst, 0 GW-ikoner) genereret.
5. **CI & Verifikation:** `tools/verify.py` og `.github/workflows/ci.yml` oprettet og kørt grønt lokalt.

## Resterende planlagte artikler (forslag fra 25/10 — ikke påbegyndt)

- Warhammer: How to Paint Your First Miniature · Your First 500-Point Game · 40K Glossary for Beginners · Best Starter Paints · Combat Patrol Explained
- Workbench: Wet Palette DIY · Batch Painting · Basing Guide · Contrast Paints · Miniature Photography
- Lore: The Beacons · Storm-metal · Ghost Ship Stories II · Faction Deep-Dives (Zealots, Nomads, Cults) · Timeline of the Storm

## Monetisering & GDPR

- **Model (beslutning 29/11):** AdSense-only på ikke-40K-indhold (Workbench + Lore) + fremtidige egne digitale produkter (PDF-malerguider til det originale Warpstorm-univers). Ingen affiliate-links i artiklerne.
- **GDPR:** Google Analytics / AdSense må først loades efter gyldigt cookie-samtykke (`warpstorm_adsense_consent_ready` filter i `warpstorm-adsense.php` v1.4.0).