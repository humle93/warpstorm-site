# warpstorm-site

Versionstyring for **Warpstorm**: https://warpstorm.online, en uofficiel engelsksproget Warhammer 40K-begynderhub kombineret med Workbench-hobbyguides og det originale dark sci-fi-univers **Warpstorm**. WordPress kører på Simply.com (Extendable-tema). Repoet holder artikler, deploy-payloads, plugins, billeder, pre-flight-værktøjer, planer og automatiske verifikationstests — ikke WordPress-kernen selv.

**Statusgrundlag (10/12 2026; planopdatering 17/12):** Live med 20 publicerede posts (`19–23`, `43–54`, `215–217`), 17 kladder (`231–257`), 10 sider og 24 Bølge 5 WebP-billeder (`ID 265–288`). **Deployet og verificeret live 10/12:** alle 24 WebP-billeder samt alle 17 Bølge 5-posts (`19–23`, `43–54`) er opdateret kirurgisk med AdSense-only HTML, `Article`/`FAQPage`/`HowTo` JSON-LD, Rank Math-metadata, `featured_media` uden top-hero-duplikat og `_warpstorm_disable_ads = "1"` på begynder-guides (`19–23`). Publisher-ID er bekræftet af ejeren som `ca-pub-3051998776166018` og genpakket i `adsense/warpstorm-adsense.zip` (`v1.4.1`, repo build; not live-verified). **Udestående ejer-handling i `wp-admin`:** manuel upload/aktivering af `warpstorm-adsense.zip` (`v1.4.1`) + `warpstorm-setup.zip` (`v2.1.0`) samt deaktivering af WPCode snippet `229`. **Bølge 6** (`wet-palette-diy` og `the-beacons` + WebP-illustrationer) er klar og verificeret lokalt i repoet.

**Seneste indholdsstatus (15/12):** 22 publicerede posts (de 20 tidligere live + `wet-palette-diy` og `the-beacons`) og 15 kladder, jf. [`articles/00-status.md`](articles/00-status.md). Tallene i statusafsnittet ovenfor er historik fra 10/12.

Roadmap: [`docs/ROADMAP.md`](docs/ROADMAP.md) · status pr. post og ordtal: [`articles/00-status.md`](articles/00-status.md) · deploy: [`deploy/RUNBOOK.md`](deploy/RUNBOOK.md).

## Struktur

- `articles/` — de 5 begynderartikler (Markdown) + `00-status.md` (projektstatus).
- `html/` — konverterede WordPress-ready HTML-filer (`01..05`) med WebP-billeder (`width`/`height`/`loading="lazy"`) og `Article` + `FAQPage` JSON-LD.
- `articles-v2/` → `html-v2/` — 9 Workbench-guides (8 live + Bølge 6 `wet-palette-diy`) og 5 originale Warpstorm Lore-artikler (4 live + Bølge 6 `the-beacons`) med tabeller, FAQ og `Article` + `FAQPage` (+ `HowTo` på Workbench) JSON-LD.
- `images/` — 12 begynderbilleder (`IMAGE-01..12-*.webp`, `1408×768`, `<= 95 KB`), 14 generiske non-GW featured billeder (`images/featured/<slug>.webp`, `1200×675`, `<= 100 KB`) samt `images/wet-palette-diy.webp` og `images/the-beacons.webp` (`1200×675`, `<= 43 KB`).
- `meta-updates/` — 17 Rank Math SEO-payloads (`post-19..23.json`, `post-43..54.json`), alle uden afklippede titler og med beskrivelser på 124–140 tegn.
- `adsense/` — `warpstorm-adsense` v1.4.1 (+ `.zip`; repo build, awaiting owner activation): GW-sikker AdSense (ekskluderer 40K-kategorier/-tags og `_warpstorm_disable_ads`, saneret `/ads.txt`, consent-hook `warpstorm_adsense_consent_ready`).
- `deploy/` — `RUNBOOK.md` (deploy-plan v2), `css/dark-industrial.css` (mobilvenlig, tilgængelig typografi og scoped Extendable-regler), `plugin/warpstorm-setup/` (v2.1.0 + `.zip`), `tools/md2html.py` og `tools/mkzip.py`.
- `tools/` — `verify.py` (lokal og CI-testpakke), `preflight_wave5.py` (Bølge 5 pre-flight `--offline` / `--live-readonly`) og `generate_images.py` (reproducerbar WebP-konvertering/generering).
- `.github/workflows/ci.yml` — kører `python3 tools/verify.py` på `push` og `pull_request`.
- `docs/` — `ROADMAP.md` samt historiske planer (`warpstorm-grimdark-plan.md`, `kickoff-drejebog.md`, ældre affiliate-noter).
- `payloads-final/`, `payloads/`, `payloads-ready/`, `page-updates/`, `drive-docs/` — eksisterende payloads og kildekoncepter (personlige kontaktoplysninger renset).

## Verifikation

Kør alle lokale kontroller før commit/deploy:

```bash
python3 tools/verify.py
python3 tools/preflight_wave5.py --offline
python3 tools/preflight_wave5.py --live-readonly   # valgfri read-only live-kontrol via Novamira
find . -name "*.php" -not -path "./.git/*" -exec php -l {} +
```

Regenerering efter ændringer i Markdown, CSS eller plugins:

```bash
python3 deploy/tools/md2html.py --all
python3 deploy/tools/mkzip.py
```

## Bindinger (IP- og monetiseringsregler)

- **Uofficiel fanside:** Tydelig non-affiliation disclaimer på alle begynder-, Workbench- og Lore-artikler; Bølge 6-guider (`wet-palette-diy`, `the-beacons`) er 100 % fri for Games Workshop/40K-termer.
- **Ingen GW/Citadel-produktnavne i udstyrstabeller:** Kun generiske produkter og tredjepartsmærker (Vallejo, AK Interactive, The Army Painter, Iwata, Winsor & Newton m.fl.).
- **AdSense-only på ikke-40K-indhold (beslutning 29/11):** Tomme affiliate-disclosures og `/go/`-links er fjernet fra alle artikler. `warpstorm-adsense` v1.4.1 er beregnet til at blokere AdSense-scripts på alle 40K-kategorier/-tags og posts med `_warpstorm_disable_ads`, så kun Workbench/Lore viser annoncer (efter cookie-samtykke).

## Noter

- Live-adgang sker via Novamira / Royal MCP og følger `deploy/RUNBOOK.md` (kirurgisk opdatering og backup) — skub aldrig hele repoet blindt til produktion.

**14/12/2026 — AdSense v1.4.1 (repo, ikke live):** Samtykke er nu fail-closed; CMP skal eksplicit returnere boolean `true` via `warpstorm_adsense_consent_ready`. `warpstorm_adsense_enabled` kan kun deaktivere tilladte annoncer og kan ikke omgå IP-, preview-, feed- eller samtykkebeskyttelse. Før live-aktivering: verificér CMP-integrationen og at sidecache ikke genbruger samtykkeafhængig HTML mellem besøgende, samt at WPCode snippet 229 ikke indlæser annoncer uden om beskyttelsen. Brug den opdaterede ZIP v1.4.1, ikke historiske v1.4.0. Regression: `php tools/test_adsense_consent.php` (15 scenarier), også i `tools/verify.py`. Ingen ny live-status påstås.
Forretning, keywords og AEO: [plan 17/12/2026](docs/BUSINESS-SEO-AEO-PLAN-2026-12-17.md) — AdSense-only på godkendt non-GW-indhold, IP-grænser, søgeordsklynger og verificeringsgates.

