# warpstorm-site

Versionstyring for **Warpstorm**: https://warpstorm.online, en uofficiel engelsksproget Warhammer 40K-begynderhub kombineret med Workbench-hobbyguides og det originale dark sci-fi-univers **Warpstorm**. WordPress kører på Hostinger (Extendable-tema). Repoet holder artikler, deploy-payloads, plugins, billeder, planer og automatiske verifikationstests — ikke WordPress-kernen selv.

**Status (10/12 2026):** Live med 17 posts, 9 sider og 12 mediefiler (seneste live-måling 16/11). I repoet er Bølge 5 netop gennemført og lokalt verificeret: sikkerhedsoprydning, GW-sikker AdSense v1.4.0, mobilvenlig CSS (`warpstorm-setup` v2.1.0), udbyggede guides/lore med JSON-LD (`Article`, `FAQPage`, `HowTo`), rensede Rank Math-metadata (`meta-updates/post-*.json`), 24 optimerede WebP-billeder og automatisk verifikation via `tools/verify.py`.

Roadmap: [`docs/ROADMAP.md`](docs/ROADMAP.md) · status pr. post og ordtal: [`articles/00-status.md`](articles/00-status.md) · deploy: [`deploy/RUNBOOK.md`](deploy/RUNBOOK.md).

## Struktur

- `articles/` — de 5 begynderartikler (Markdown) + `00-status.md` (projektstatus).
- `html/` — konverterede WordPress-ready HTML-filer (`01..05`) med WebP-billeder (`width`/`height`/`loading="lazy"`) og `Article` + `FAQPage` JSON-LD.
- `articles-v2/` → `html-v2/` — 8 Workbench-guides og 4 originale Warpstorm Lore-artikler med fejlfindingstabeller, oversigtstabeller, FAQ og `Article` + `FAQPage` (+ `HowTo` på Workbench) JSON-LD.
- `images/` — 12 begynderbilleder (`IMAGE-01..12-*.webp`, `1408×768`, `<= 95 KB`) og 12 generiske non-GW featured billeder (`images/featured/<slug>.webp`, `1200×675`, `<= 100 KB`).
- `meta-updates/` — 17 Rank Math SEO-payloads (`post-19..23.json`, `post-43..54.json`), alle uden afklippede titler og med beskrivelser på 124–140 tegn.
- `adsense/` — `warpstorm-adsense` v1.4.0 (+ `.zip`): GW-sikker AdSense (ekskluderer 40K-kategorier/-tags og `_warpstorm_disable_ads`, saneret `/ads.txt`, consent-hook `warpstorm_adsense_consent_ready`).
- `deploy/` — `RUNBOOK.md` (deploy-plan v2), `css/dark-industrial.css` (mobilvenlig, tilgængelig typografi og scoped Extendable-regler), `plugin/warpstorm-setup/` (v2.1.0 + `.zip`), `tools/md2html.py` og `tools/mkzip.py`.
- `tools/` — `verify.py` (lokal og CI-testpakke) og `generate_images.py` (reproducerbar WebP-konvertering/generering).
- `.github/workflows/ci.yml` — kører `python3 tools/verify.py` på `push` og `pull_request`.
- `docs/` — `ROADMAP.md` samt historiske planer (`warpstorm-grimdark-plan.md`, `kickoff-drejebog.md`, ældre affiliate-noter).
- `payloads-final/`, `payloads/`, `payloads-ready/`, `page-updates/`, `drive-docs/` — eksisterende payloads og kildekoncepter (personlige kontaktoplysninger renset).

## Verifikation

Kør alle lokale kontroller før commit/deploy:

```bash
python3 tools/verify.py
find . -name "*.php" -not -path "./.git/*" -exec php -l {} +
```

Regenerering efter ændringer i Markdown, CSS eller plugins:

```bash
python3 deploy/tools/md2html.py --all
python3 deploy/tools/mkzip.py
```

## Bindinger (IP- og monetiseringsregler)

- **Uofficiel fanside:** Tydelig Games Workshop non-affiliation disclaimer på alle begynder- og Workbench-guides samt original-univers-disclaimer på Lore.
- **Ingen GW/Citadel-produktnavne i udstyrstabeller:** Kun generiske produkter og tredjepartsmærker (Vallejo, AK Interactive, The Army Painter, Iwata, Winsor & Newton m.fl.).
- **AdSense-only på ikke-40K-indhold (beslutning 29/11):** Tomme affiliate-disclosures og `/go/`-links er fjernet fra alle 17 artikler. `warpstorm-adsense` v1.4.0 blokerer AdSense-scripts på alle 40K-kategorier/-tags og posts med `_warpstorm_disable_ads`, så kun Workbench/Lore viser annoncer (efter cookie-samtykke).

## Noter

- Live-adgang sker via Royal MCP (`Warp`-connector) og følger `deploy/RUNBOOK.md` (kirurgisk opdatering og backup) — skub aldrig hele repoet blindt til produktion.
