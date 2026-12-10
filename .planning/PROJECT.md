# Warpstorm (`warpstorm.online`)

## What This Is

**Warpstorm** (`https://warpstorm.online`) er en uofficiel engelsksproget Warhammer 40K-fanside og et originalt dark sci-fi-univers bestående af begynderguides, Workbench-hobbyguides (maling, værktøj, 3D-terræn, airbrush, kitbashing) og original Warpstorm-lore. Dette repository (`humle93/warpstorm-site`) indeholder artikelkilder, WebP-medier, JSON-LD HTML-eksport, plugins og CI-verifikation (`tools/verify.py`) — ikke WordPress-kernen selv.

## Core Value

At levere praktiske, IP-sikre Warhammer 40K-begynderguides og hobbyvejledninger på engelsk, der konverterer læsere til indtægt på ikke-40K hobbyudstyr/indhold og egne Warpstorm-produkter — uden nogensinde at krænke Games Workshops IP eller overskrive live-redigeringer.

## Business Context

- **Målgruppe:** Engelsksprogede begyndere og miniaturemalere i Warhammer 40K og dark sci-fi tabletop-hobby.
- **Indtægtsmodel (afventer endelig ejerafklaring i Phase 2):**
  - *Spor A (oprindelig roadmap / `deploy/release1-gear-sections.json`):* Affiliate-provision via `/go/<produkt>/` (Amazon Associates, Wayland Games).
  - *Spor B (PR #4 `dd653d7` / 29/11-beslutning i `docs/ROADMAP.md`):* GW-sikker AdSense-only (`warpstorm-adsense` v1.4.0) på ikke-40K-indhold (Workbench + original Lore), mens 40K-artikler kører annoncefrit; suppleret med senere digitale produkter.
- **Succeskriterium:** Valideret GDPR-kompatibel indtægtsstrøm uden GW IP-brud (mindst 3 kvalificerede salg / stabil AdSense-RPM efter valg af spor).
- **Strateginote:** Se [`docs/ROADMAP.md`](../docs/ROADMAP.md) og [`docs/affiliate-links.md`](../docs/affiliate-links.md).

## Requirements

### Validated

- ✓ **Sitet er bygget og live** (`https://warpstorm.online`, WordPress `7.2`, `en_US`, `Europe/Copenhagen`, permalink `/%postname%/`, `Extendable 2.2.3`) — initial opsætning & live-audit
- ✓ **Begynder-billeder og medier migreret** til lokalt mediebibliotek (`ID 163–174`) med alt-tekster og udvalgte billeder på begynder-posts (`ID 19–23`) — live-oprydning 16/11
- ✓ **Juridisk basis på plads**: `Terms & Conditions` (`ID 161`), omskrevet `Privacy Policy` (`ID 15`, live slug `/privacy-policy/`), `Affiliate Disclosure` (`ID 16`) og fjernet pladsholder-e-mail fra `Contact` (`ID 13`) — live-oprydning 16/11 og 28/11
- ✓ **Bølge 5 sikkerheds- og repo-oprydning (`dd653d7`)**: `warpstorm/`-spejl (inkl. `.wp-auth*`) og `sg-women*` fjernet, personlig Hotmail renset, `tools/verify.py` + CI tilføjet, 24 WebP-billeder samt `adsense` v1.4.0 / `warpstorm-setup` v2.1.0 bygget — PR #4
- ✓ **Read-only live-baseline og drift-audit gennemført** for alle 20 publicerede posts, 17 kladder, 10 sider, plugins, mediebibliotek og 8/8 Release 1 `find`-blokke — Fase 1

### Active

- [ ] Afklare monetiseringsspor (Affiliate-konti + `docs/affiliate-links.csv` vs. Bølge 5 AdSense-only) med ejeren (Fase 2)
- [ ] Aktivere redirect-håndtering (`/go/<produkt>/` → HTTP 307) og udrulle Release 1 gear-tabeller (eller Bølge 5 Workbench/AdSense-deploy efter Fase 2-beslutning) (Fase 3)
- [ ] Sikre GDPR cookie-samtykke til GA4 (`Site Kit` / `Meow Analytics` / `warpstorm_adsense_consent_ready`) og færdiggøre offentlig kontaktmulighed på `/contact/` (Fase 4)
- [ ] Synkronisere live begynder-posts (`ID 19–23`), nyere live-posts (`ID 215–217`) og repoets Bølge 5-artikler/meta før kirurgisk opdatering (Fase 5)
- [ ] Færdigskrive første nye menneskeskabte guide (*How to Paint Your First Miniature*), vurdere/omskrive de 17 kladder og uploade/tildele udvalgte WebP-billeder til Workbench, Lore og nyere poster (Fase 6)

### Out of Scope

- **Salg af Games Workshop-produkter, regler, hærlister eller STL-filer af GW-modeller** — overtræder Games Workshops IP-politik.
- **Publicering af ubehandlede AI-genererede 40K-artikler eller AI-billeder** — GW's fan-politik kræver menneskeskabt indhold.
- **Google AdSense på 40K-begynderartikler** — blokeret af `warpstorm_adsense_is_excluded()` pga. GW's IP-politik.
- **Blind fuld-repo-udrulning (`deploy/deploy.sh` v1)** — overskriver nyere live-indhold og sætter dansk sprog/kategorier.
- **STL-Patreon med egne modeller** — fravalgt som aktivt arbejde frem for skalerbar guide-indtægt.

## Context

- **Hosting og runtime:** Live-telemetri pr. 2026-12-10 viser Simply.com / Apache (`01-ext-simply`), WordPress `7.2`, PHP `8.5.13`, MySQL `8.4.13`, `Extendable 2.2.3`, `Rank Math SEO 1.0.284`, `Site Kit 1.193.0`, `Meow Analytics 1.3.2`, `W3 Total Cache 2.11.1`, `Novamira 2.0.2` (med **AI Approvals ON**), `Royal MCP 2.0.4` og `Steamgears Autopilot 7.115.0`.
- **Live-drift fundet ved opstart:** Sitet har pr. 2026-12-10 **20** publicerede posts (inkl. `ID 215–217` fra 28/11) og **17** tynde kladder (`ID 231–257` fra 09/12), som ikke er registreret i `README.md` eller `docs/ROADMAP.md` (selv efter PR #4 `dd653d7`). Desuden er Bølge 5's lokale repo-opdateringer (`dd653d7`) endnu ikke deployet live.

## Constraints

- **IP-lovgivning (GW):** Ingen GW-navne, -logoer eller -billeder i gear-tabeller, featured WebP-billeder eller shop; tydelig uofficiel fanside-disclaimer på alle 40K/Workbench-artikler.
- **Deploy-disciplin:** Kun kirurgiske ændringer (`RUNBOOK.md` v2) med backup, canary og W3TC cache purge.
- **Adgangskontrol & CI:** Live-mutationer går gennem Novamira med AI Approvals ON; alle lokale ændringer skal bestå `python3 tools/verify.py`; ingen secrets, tokens eller personlige e-mails i repoet.

## Key Decisions

| Beslutning | Begrundelse | Resultat |
|---|---|---|
| Deploy-plan v2 med kirurgisk `find`/`replace` (`RUNBOOK.md`) | Live afviger fra alle repo-kopier; blind push ødelægger rettelser | ✓ God |
| Slette `warpstorm/`-spejlet og `.wp-auth-*` samt tilføje `tools/verify.py` (PR #4) | Eliminerer spejl-drift og sikkerhedshuller i Git | ✓ God |
| Reconcile Bølge 5 (`dd653d7`) AdSense-only vs. Affiliate Release 1 i Phase 2 | `docs/ROADMAP.md` (`dd653d7`) skiftede til AdSense-only, mens live har 0 AdSense og stadig passer på `release1-gear-sections.json` | — Afventer ejer (Phase 2) |
| Afgrænse GSD-planlægning til `.planning/` | Overholder reglen mod ekstra spejlmapper | ✓ God |

---
*Sidst opdateret: 2026-12-10 efter rebase på PR #4 (`dd653d7`) og Fase 1 audit*
