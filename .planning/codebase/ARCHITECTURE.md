# Arkitektur

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## Overordnet mønster

**Markdown → HTML (+ JSON-LD/WebP) generatorpipeline lokalt i repoet kombineret med kirurgisk live-opdatering (deploy-plan v2).**

Repositoryet adskiller indholdsforfatning, validering (`tools/verify.py`) og plugin-bygning fra selve WordPress-driften. Fordi det levende site har fået direkte redigeringer og nye poster (`16/11`, `19/11`, `27–28/11` og `09/12`), må repoet aldrig skubbes blindt — al produktionsudrulning skal foregå kirurgisk med drift-tjek og backup.

## Konceptuelle lag

### 1. Redaktionelle tema-spor (Indholdsarkitektur)
1. **Warhammer 40K Begynderhub (`articles/`, live ID 19–23):** Tiltrækker organisk trafik; bærer uofficiel GW-disclaimer og ekskluderes fra AdSense af `warpstorm_adsense_is_excluded()` (og må aldrig bruge GW-navne i udstyrstabeller).
2. **Workbench Hobbyguides (`articles-v2/`, live ID 43–46, 48–49, 51–52 + nyere ID 215–217):** Generisk miniature-værktøj, maling, airbrush og 3D-terræn.
3. **Original Warpstorm Lore (`articles-v2/`, live ID 47, 50, 53–54):** Eget dark sci-fi-univers uden fremmed IP — egnet til både ikke-40K-monetisering og fremtidige digitale produkter.

### 2. Repoets pipeline-lag (efter Bølge 5 / `dd653d7`)
```text
articles/ (.md)     ──► deploy/tools/md2html.py ──► html/ (.html + WebP + JSON-LD)
articles-v2/ (.md)  ──► deploy/tools/md2html.py ──► html-v2/ (.html + JSON-LD)
images/ (.jpg)      ──► tools/generate_images.py ──► images/*.webp + images/featured/*.webp
deploy/plugin/ + adsense/ ──► deploy/tools/mkzip.py ──► *.zip
                                  │
                                  ▼
                         tools/verify.py (CI gate)
```
- **Sandhedskilde efter `dd653d7`:** `articles/` → `html/`, `articles-v2/` → `html-v2/`, `meta-updates/` og `images/*.webp` er opdateret i Bølge 5 (10/12), mens det tidligere `warpstorm/`-spejl er slettet.
- **Parallelt/legacy deploy-spor:** `deploy/release1-gear-sections.json` og `docs/affiliate-links.csv` ligger fortsat i repoet til eventuel Affiliate Release 1 (hvis ejeren fastholder affiliate-sporet frem for AdSense-only), mens `payloads/`, `payloads-ready/`, `payloads-final/` og `deploy/payloads/` repræsenterer ældre REST-payloads.

### 3. Live WordPress-arkitektur (`warpstorm.online`)
- **Block-tema (`Extendable 2.2.3`):** Ingen klassiske PHP-navigationsmenuer (`wp-get-menus` returnerer `[]`); navigation og skabeloner redigeres via Gutenberg Site Editor.
- **Indhold og taksonomi:** Permalinks `/%postname%/`, statisk forside (`Home`, ID 18), oversigt (`Latest Guides`, ID 17) og hub-sider (`/start-here/`, `/workbench/`, `/lore/`). 13 blogkategorier samt 20 publicerede posts og 17 kladder pr. 2026-12-10.

## Dataflow ved udrulning (Deploy-plan v2 — `deploy/RUNBOOK.md`)

1. **Strategiafklaring & Forudsætninger (Ejer):** Afklar Affiliate (`docs/affiliate-links.csv`) vs. AdSense-only Bølge 5-deploy (`adsense` v1.4.0 + `html/`/`html-v2/`), og vælg GDPR cookie-samtykke-løsning.
2. **Preflight & drift-tjek (Read-only):** Hent live `post_content` og `content_hash`; ved kirurgiske afsnitsudskiftninger (`release1-gear-sections.json`) kræves `expected_count: 1`.
3. **Backup:** Gem live HTML, titel, slug og `modified` i JSON før skrivning; WordPress-revisioner giver hurtig rollback.
4. **Canary + Cache purge:** Udrul ændring til én post (`best-hobby-tools`, ID 46) først, tøm W3TC-cache og verificér renderet DOM + mobilvisning (375 px) før batch til de øvrige poster.

## Fejlhåndtering og sikkerhedsgates

- **CI-port (`tools/verify.py`):** Afviser manglende `.gitignore`, genopstået `warpstorm/`-spejl, `.wp-auth*`-filer, `sg-women*`, privat e-mail, ugyldig JSON-LD, manglende WebP-billeder, `php -l`-fejl og ZIP-drift.
- **v1-spærring:** `deploy/deploy.sh` afbryder med `exit 2` uden `LEGACY_V1=1`.
- **AI Approvals Gate:** Novamira 2.0.2 kræver eksplicit menneskelig godkendelse i *Novamira > AI Activity* ved enhver live-mutation.

---
*Arkitekturanalyse gennemført: 2026-12-10*
