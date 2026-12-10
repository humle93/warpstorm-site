# Warpstorm (`warpstorm.online`)

## What This Is

**Warpstorm** (`https://warpstorm.online`) er en uofficiel engelsksproget Warhammer 40K-fanside og et originalt dark sci-fi-univers bestående af begynderguides, Workbench-hobbyguides (maling, værktøj, 3D-terræn, airbrush, kitbashing, DIY wet palette) og original Warpstorm-lore. Dette repository (`humle93/warpstorm-site`) indeholder artikelkilder, WebP-medier, JSON-LD HTML-eksport, plugins, pre-flight-værktøjer og CI-verifikation (`tools/verify.py`) — ikke WordPress-kernen selv.

## Core Value

At levere praktiske, IP-sikre Warhammer 40K-begynderguides, generiske hobbyvejledninger og originalt Warpstorm sci-fi-indhold på engelsk, finansieret via **GW-sikker Google AdSense på ikke-40K-indhold (Workbench + original Lore)** samt fremtidige egne digitale produkter til det originale Warpstorm-univers — uden nogensinde at krænke Games Workshops IP eller overskrive live-redigeringer.

## Business Context

- **Målgruppe:** Engelsksprogede begyndere og miniaturemalere i tabletop-hobby og originalt dark sci-fi-univers.
- **Autoritativ indtægtsmodel (29/11-beslutning i `docs/ROADMAP.md` pr. 10/12):**
  - **AdSense-only på ikke-40K-indhold:** `warpstorm-adsense` v1.4.0 (`ca-pub-8388762344150338`) indlæser **kun** annoncer på ikke-40K-artikler (Workbench + original Lore) efter gyldigt GDPR cookie-samtykke (`warpstorm_adsense_consent_ready`). Alle 40K-begynderguider udelukkes automatisk af `warpstorm_adsense_is_excluded()` og kører som organisk indgangstrafik.
  - **Senere egne produkter:** Originale PDF-malerguider og farveskemaer (Gumroad/Payhip) samt print-on-demand til Warpstorms tre egne fraktioner (*Industrial Zealots*, *Void Nomads*, *Corrupt Cults*) — uden GW-navne eller -ikonografi.
  - **Fravalgt:** Affiliate-konti, `/go/`-redirects, `docs/affiliate-links.csv`-flow og WooCommerce er bevidst fravalgt.
- **Succeskriterium:** Valideret GDPR-kompatibel AdSense-drift (`warpstorm-adsense` v1.4.0 + CMP) på ikke-40K-sider, nul GW IP-brud og voksende organisk trafik fra 100 % IP-sikre guides og original lore.
- **Strateginote:** Se [`docs/ROADMAP.md`](../docs/ROADMAP.md).

## Requirements

### Validated

- ✓ **Sitet er bygget og live** (`https://warpstorm.online`, WordPress `7.2`, `en_US`, `Europe/Copenhagen`, permalink `/%postname%/`, `Extendable 2.2.3`) — initial opsætning & live-audit
- ✓ **Begynder-billeder og medier migreret** til lokalt mediebibliotek (`ID 163–174`) med alt-tekster og udvalgte billeder på begynder-posts (`ID 19–23`) — live-oprydning 16/11
- ✓ **Juridisk basis på plads**: `Terms & Conditions` (`ID 161`), omskrevet `Privacy Policy` (`ID 15`, live slug `/privacy-policy/`) og fjernet pladsholder-e-mail fra `Contact` (`ID 13`) — live-oprydning 16/11 og 28/11
- ✓ **Bølge 5 sikkerheds-, indholds- og AdSense-forberedelse (`dd653d7`)**: `warpstorm/`-spejl (inkl. `.wp-auth*`) og `sg-women*` fjernet, personlig Hotmail renset, `tools/verify.py` + CI tilføjet, 24 WebP-billeder, `adsense` v1.4.0 (`warpstorm_adsense_is_excluded()` + consent-hook) / `warpstorm-setup` v2.1.0 bygget, 17 artikler renset for affiliate-rester og opdateret med JSON-LD — PR #4
- ✓ **Read-only live-baseline og drift-audit gennemført** for alle 20 publicerede posts, 17 kladder, 10 sider, plugins og mediebibliotek — Fase 1
- ✓ **Bølge 6 non-GW guides (`wet-palette-diy` + `the-beacons`) med WebP-medier og Bølge 5 Pre-Flight-værktøj (`tools/preflight_wave5.py`)** færdige lokalt og verificeret (`02-VERIFICATION.md`: passed) — Fase 2

### Active

- [ ] Ejer-godkendt kirurgisk deploy af Bølge 5 på live (`adsense` v1.4.0, `warpstorm-setup` v2.1.0, WebP-billeder, opdaterede `html/`, `html-v2/`, `meta-updates/post-*.json` og `page-5`/`page-6`) efter `deploy/RUNBOOK.md` (Phase 3 `[owner]`)
- [ ] Kobl GDPR cookie-samtykke-CMP på `warpstorm_adsense_consent_ready` og GA4 samt færdiggør offentlig kontaktmulighed på `/contact/` (Phase 4)
- [ ] Auditere og IP-sikre nyere live-indhold (`ID 215–217` og `ID 231–257`), synkronisere `ID 19–23` samt gennemføre wp-admin oprydning (Phase 5)
- [ ] Færdigskrive den menneskeskabte guide (*How to Paint Your First Miniature* ved Henning) og forberede egne digitale Warpstorm-produkter (Phase 6)

### Out of Scope

- **Affiliate-konti, `/go/`-redirects og `docs/affiliate-links.csv`-udrulning** — bevidst fravalgt jf. 29/11-beslutning til fordel for AdSense-only + egne digitale produkter.
- **WooCommerce-webshop på `warpstorm.online`** — ikke nødvendig ved AdSense-only og eksterne digitale platforme (Gumroad/Payhip).
- **Dubletspejlet `warpstorm/`** — permanent fjernet og forbudt af `tools/verify.py`.
- **Salg af Games Workshop-produkter, regler, hærlister eller STL-filer af GW-modeller** — overtræder Games Workshops IP-politik.
- **Publicering af ubehandlede AI-genererede 40K-artikler eller AI-billeder** — GW's fan-politik kræver menneskeskabt indhold.
- **Google AdSense på 40K-begynderartikler** — blokeret af `warpstorm_adsense_is_excluded()` pga. GW's IP-politik.
- **Blind fuld-repo-udrulning (`deploy/deploy.sh` v1)** — overskriver nyere live-indhold og sætter dansk sprog/kategorier.

## Context

- **Hosting og runtime:** Live-telemetri pr. 2026-12-10 viser Simply.com / Apache (`01-ext-simply`), WordPress `7.2`, PHP `8.5.13`, MySQL `8.4.13`, `Extendable 2.2.3`, `Rank Math SEO 1.0.284`, `Site Kit 1.193.0`, `Meow Analytics 1.3.2`, `W3 Total Cache 2.11.1`, `Novamira 2.0.2` (med **AI Approvals ON**), `Royal MCP 2.0.4` og `Steamgears Autopilot 7.115.0`.
- **Live-drift fundet ved opstart:** Sitet har pr. 2026-12-10 **20** publicerede posts (inkl. `ID 215–217` fra 28/11) og **17** tynde kladder (`ID 231–257` fra 09/12). Bølge 5's lokale repo-opdateringer (`dd653d7`) afventer ejer-godkendt kirurgisk deploy i Phase 3.

## Constraints

- **IP-lovgivning (GW):** Ingen GW-navne, -logoer eller -billeder i gear-tabeller, featured WebP-billeder eller Bølge 6 non-GW guides; tydelig non-affiliation disclaimer på alle artikler.
- **Deploy-disciplin:** Kun kirurgiske ændringer (`deploy/RUNBOOK.md` v2) med backup, canary og W3TC cache purge. Ingen live WordPress-mutationer uden eksplicit ejergodkendelse.
- **Adgangskontrol & CI:** Live-mutationer går gennem Novamira med AI Approvals ON; alle lokale ændringer skal bestå `python3 tools/verify.py`; ingen secrets, tokens eller personlige e-mails i repoet.

## Key Decisions

| Beslutning | Begrundelse | Resultat |
|---|---|---|
| Deploy-plan v2 med kirurgisk opdatering (`deploy/RUNBOOK.md`) | Live afviger fra alle repo-kopier; blind push ødelægger rettelser | ✓ God |
| Slette `warpstorm/`-spejlet og `.wp-auth-*` samt tilføje `tools/verify.py` (PR #4) | Eliminerer spejl-drift og sikkerhedshuller i Git | ✓ God |
| **AdSense-only beslutning (29/11, autoritativ i `docs/ROADMAP.md` 10/12)** | Affiliate-konti fravalgt; 40K-guider kører annoncefrit via `warpstorm_adsense_is_excluded()`, mens Workbench + Lore bærer AdSense efter CMP-samtykke | ✓ Vedtaget |
| Afgrænse GSD-planlægning til `.planning/` | Overholder reglen mod ekstra spejlmapper | ✓ God |

---
*Sidst opdateret: 2026-12-10 efter synkronisering med den autoritative 10/12 AdSense-only beslutning i `docs/ROADMAP.md`*
