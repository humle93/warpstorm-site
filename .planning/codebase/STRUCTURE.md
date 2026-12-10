# Mappestruktur (Structure)

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## Oversigt over repositoryet (`/home/antigravity/humle93/warpstorm-site`)

```text
warpstorm-site/
├── .github/workflows/ci.yml # GitHub Actions CI: kører python3 tools/verify.py
├── .gitignore               # Beskytter mod .wp-auth*, .env, caches og midlertidige filer
├── .planning/               # GSD-planlægning, kodebasekort, roadmap, fase-audits
├── AGENTS.md                # Regler for agenter (IP, deploy v2, ingen tredje kopi)
├── README.md                # Overblik over repoets struktur, checks og Bølge 5-status
├── home.html                # Forside-HTML med indlejret Dark Industrial CSS
├── articles/                # 00-status.md + 5 begynderartikler (.md, opdateret 10/12)
├── html/                    # 5 WordPress-klare HTML-filer med WebP og JSON-LD
├── articles-v2/             # 12 udvidede artikler (.md): 8 Workbench + 4 Lore (10/12)
├── html-v2/                 # 12 WordPress-klare HTML-filer med fejlfinding, FAQ og JSON-LD
├── images/                  # 12 JPG + 12 WebP begynderbilleder + featured/ (12 WebP)
├── docs/                    # ROADMAP.md (10/12), affiliate-links.*, historiske planer
├── deploy/                  # RUNBOOK.md (v2), deploy.sh (v1 spærret), CSS, setup-plugin, tools
├── tools/                   # verify.py (CI/lokal testpakke) og generate_images.py
├── meta-updates/            # 17 Rank Math SEO-meta JSON-filer (rettet 10/12, post 19-23, 43-54)
├── page-updates/            # Side-opdateringer (page-13..17) + header/footer JSON
├── payloads/                # Tidligste REST-payloads (.form, v1)
├── payloads-ready/          # Mellemliggende JSON-payloads med <!-- wp:html --> wrappers
├── payloads-final/          # Samlede .form + json/ payloads fra oktober/november
├── drive-docs/              # 13 kildetekster (.txt) kopieret fra Google Drive "Warpstorm"
└── adsense/                 # warpstorm-adsense v1.4.0 (.php + .zip): GW-sikret AdSense
```

*(Bemærk: Det tidligere `warpstorm/`-spejl — inkl. `.wp-auth-*` — samt rodfilerne `sg-women*` blev fjernet fra repoet i PR #4 `dd653d7`.)*

## Detaljeret mappebeskrivelse

### Planlægning & CI
- `.planning/` — GSD-planlægningsstruktur (`config.json`, `PROJECT.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `STATE.md`, `codebase/`, `phases/`).
- `.github/workflows/ci.yml` og `tools/` — Automatiseret kvalitets- og sikkerhedskontrol (`tools/verify.py`) samt reproducerbar billedpipeline (`tools/generate_images.py`).
- `docs/ROADMAP.md` — Repoets roadmap (opdateret 10/12 i `dd653d7` til Bølge 5 / AdSense-only-spor).
- `docs/affiliate-links.md` + `docs/affiliate-links.csv` — Tidligere kort over 34 `/go/`-affiliate-stier (bevaret i repoet, ikke udfyldt).

### Indhold, billeder og SEO-metadata
- `articles/` + `html/` — 5 begynderartikler (`867–1.102` HTML-ord i `dd653d7`, med WebP og `Article` + `FAQPage` JSON-LD) samt `articles/00-status.md`.
- `articles-v2/` + `html-v2/` — 8 Workbench-guider (`1.463–1.674` ord, `Article` + `FAQPage` + `HowTo` JSON-LD) og 4 Lore-artikler (`1.087–1.298` ord, `Article` + `FAQPage` JSON-LD).
- `images/` — 12 begynderbilleder (`.jpg` + `.webp`, `1408×768`) og `images/featured/*.webp` (12 generiske `1200×675` non-GW featured billeder).
- `meta-updates/` — 17 Rank Math SEO-payloads (`post-19..23.json`, `post-43..54.json`), rettet uden afklippede titler.
- `payloads/`, `payloads-ready/`, `payloads-final/`, `page-updates/` — Ældre REST-payloads (personlige Hotmail-adresser renset i `dd653d7`).

### Deploy og plugins
- `deploy/RUNBOOK.md` — Aktiv **deploy-plan v2** (preflight, backup, canary, kirurgiske opdateringer, rollback).
- `deploy/release1-gear-sections.json` — Kirurgiske `find`/`replace`-blokke til de 8 Workbench-posts (`ID 43–46, 48–49, 51–52`); matcher stadig live `8/8` (`occurrences = 1`).
- `deploy/css/dark-industrial.css` — Opdateret mobilvenligt og tilgængeligt stylesheet (synkroniseret med `deploy/plugin/warpstorm-setup/dark-industrial.css`).
- `deploy/plugin/warpstorm-setup/` (`v2.1.0` + `.zip`) og `adsense/warpstorm-adsense/` (`v1.4.0` + `.zip`) — Begge pakker er ZIP-paritetsverificeret i `tools/verify.py`.

---
*Strukturanalyse gennemført: 2026-12-10*
