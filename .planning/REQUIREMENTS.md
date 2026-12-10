# Kravspecifikation (Requirements): Warpstorm

**Defineret:** 2026-12-10
**Kerneværdi:** Praktiske, IP-sikre Warhammer 40K-begynderguides, hobbyvejledninger og originalt Warpstorm sci-fi-univers på engelsk, finansieret via GW-sikker Google AdSense (`warpstorm-adsense` v1.4.0) på ikke-40K-indhold og senere egne digitale produkter — uden at bryde GW's IP eller overskrive live-ændringer.

## v1 Krav (Fase 1–6)

### Audit og Baseline (Fase 1)

- [x] **AUDIT-01**: Read-only kortlægning af WordPress-miljø, aktive plugins, tema, permalinks, kategorier og mediebibliotek via Novamira.
- [x] **AUDIT-02**: Komplet sammenligning (slug, titel, ordtal, byte-længde, content-hash, featured media) af alle live posts og sider mod `articles/`, `articles-v2/`, `html-v2/` og `payloads-final/`.
- [x] **AUDIT-03**: Dry-run/verifikation af alle 8 Workbench-posts mod live-indhold samt kontrol af live `/contact/` og `/privacy-policy/`.

### Bølge 6 Non-GW Guider og Bølge 5 Pre-Flight (Fase 2)

- [x] **WAVE6-01**: Ny 100 % GW-IP-fri Workbench-guide `articles-v2/wet-palette-diy.md` + `html-v2/wet-palette-diy.html` (>= 1.450 ord, hydreringsfysik, bagepapir-valg, skimmelforebyggelse, fejlfindingstabel, FAQ, `Article` + `HowTo` + `FAQPage` JSON-LD, nul GW/40K-termer) samt `1200x675` WebP (<= 97 KB).
- [x] **WAVE6-02**: Ny 100 % GW-IP-fri original Warpstorm Lore-artikel `articles-v2/the-beacons.md` + `html-v2/the-beacons.html` (>= 1.150 ord, interne links til `/what-is-the-warpstorm/`, `/warp-travel-explained/`, `/chaotic-factions/`, `/lost-expedition-stories/`, `Article` + `FAQPage` JSON-LD, nul GW/40K-termer) samt `1200x675` WebP (<= 97 KB).
- [x] **PREF-01**: `tools/verify.py` registrerer `wet-palette-diy` og `the-beacons` (og skelner rent mellem 17 live `META_IDS` og Bølge 6-kladder), og `tools/preflight_wave5.py` validerer Bølge 5-artefakter (`--offline`) samt read-only live-mål (`--live-readonly`) mod `deploy/RUNBOOK.md`.

### Bølge 5 Kirurgisk Deploy (Fase 3 — Ejer-gated)

- [ ] **DEP5-01**: De lokalt byggede plugins `adsense/warpstorm-adsense.zip` (`v1.4.0`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) er uploadet, aktiveret og verificeret på live (ekskluderer AdSense fra 40K-sider og retter mobilmenu/CSS).
- [ ] **DEP5-02**: Alle 24 Bølge 5 WebP-billeder (12 begynder-WebP + 12 featured WebP) er uploadet til live mediebiblioteket med alt-tekst og korrekt `featured_media`-tildeling.
- [ ] **DEP5-03**: Opdaterede HTML-artikler (`html/`, `html-v2/`), Rank Math-metadata (`meta-updates/post-*.json`) og sideopdateringer (`page-5`/`page-6`) er rullet ud kirurgisk efter `deploy/RUNBOOK.md` (JSON-backup, canary på `ID 46`, W3TC cache purge og 375 px mobiltjek).

### GDPR Cookie-samtykke, CMP-hook og Kontaktside (Fase 4)

- [ ] **GDPR-01**: Ejer har valgt cookie-samtykke-løsning (CMP), og hooket `warpstorm_adsense_consent_ready` i `warpstorm-adsense` v1.4.0 + GA4 (`Site Kit` / `Meow Analytics` / GTM) afventer gyldigt EU/dansk GDPR-samtykke før sporing og annoncer indlæses.
- [ ] **GDPR-02**: Offentlig kontaktmulighed (WPForms-formular eller offentlig funktionsmail `contact@warpstorm.online`) er live på `/contact/` (`ID 13`) i overensstemmelse med `/privacy-policy/` (`ID 15`).
- [ ] **GDPR-03**: Site Editor- og wp-admin-oprydning gennemført: Gutenberg-navigation verificeret, `Workbench Hub` (`ID 78`) opdateret, `/latest/` (`ID 17`) afstemt med `/start-here/` (`ID 212`), og `Novamira` deaktiveret når den ikke er i brug.

### Live-synkronisering og IP-sikring af nyere indhold (Fase 5)

- [ ] **SYNC-01**: Live-indhold for begynder-posts (`ID 19–23`) og `ID 215–217` (28/11) er synkroniseret og IP-sikret (tomme affiliate-disclosures fjernet, GW non-affiliation disclaimer bekræftet, `_warpstorm_disable_ads` sat på 40K-poster).
- [ ] **SYNC-02**: De 17 tynde live-kladder (`ID 231–257`, herunder `ID 233` Wet Palette og `ID 235` The Beacons) er gennemgået mod menneskeligt forfatterskab og GW IP-regler, før noget udgives.

### Menneskeskabt Indhold og Egne Digitale Produkter (Fase 6)

- [ ] **CONT-01**: Første nye menneskeskabte 40K-guide (*How to Paint Your First Miniature*, baseret på `ID 231`) er skrevet/redigeret menneskeligt af Henning, SEO-optimeret og publiceret med gyldig intern linkstruktur og annonce-ekskludering.
- [ ] **CONT-02**: Originale digitale Warpstorm-produkter (PDF-malerguider/farveskemaer til *Industrial Zealots*, *Void Nomads* og *Corrupt Cults* via Gumroad/Payhip samt print-on-demand uden GW-IP) er forberedt efter trafikvækst.

## v2 Krav (Senere — uden for aktuel roadmap)

- **OPS-01**: Command Center-projekt opsat for `warpstorm.online` (søgeord, AI-synlighed, løbende crawl).
- **CLEAN-01**: Endelig arkivering/oprydning af overflødige historiske payload-mapper (`payloads/`, `payloads-ready/`, `deploy/payloads/`, `deploy/lib/payloads-json/`) når Bølge 5 er verificeret live.

## Uden for Scope (Out of Scope)

| Funktion / Emne | Begrundelse for udelukkelse |
|---|---|
| Affiliate-konti, `/go/`-redirects og `docs/affiliate-links.csv` | Fravalgt pr. 29/11-beslutning til fordel for AdSense-only + egne digitale produkter |
| WooCommerce-webshop | Ikke påkrævet til AdSense-only eller eksterne digitale PDF-platforme |
| Dubletspejlet `warpstorm/` | Permanent fjernet og blokeret af `tools/verify.py` |
| Salg af GW-regler, hærlister eller STL-kopier | Direkte brud på Games Workshops IP-politik |
| AI-genererede artikler/billeder til 40K fan-indhold | GW's retningslinjer kræver menneskeskabt fan-indhold |
| Google AdSense på 40K-guider (`adsense/`-plugin) | GW nævner annonceindtægt som kommerciel brug af IP; blokeret af `warpstorm_adsense_is_excluded()` |
| Blind deploy af `deploy/deploy.sh` (v1) | Overskriver engelsk site med `da_DK` og gamle payloads |

## Sporbarhed (Traceability)

| Krav | Fase | Status |
|---|---|---|
| AUDIT-01 | Phase 1 | Complete |
| AUDIT-02 | Phase 1 | Complete |
| AUDIT-03 | Phase 1 | Complete |
| WAVE6-01 | Phase 2 | Complete |
| WAVE6-02 | Phase 2 | Complete |
| PREF-01 | Phase 2 | Complete |
| DEP5-01 | Phase 3 | Pending |
| DEP5-02 | Phase 3 | Pending |
| DEP5-03 | Phase 3 | Pending |
| GDPR-01 | Phase 4 | Pending |
| GDPR-02 | Phase 4 | Pending |
| GDPR-03 | Phase 4 | Pending |
| SYNC-01 | Phase 5 | Pending |
| SYNC-02 | Phase 5 | Pending |
| CONT-01 | Phase 6 | Pending |
| CONT-02 | Phase 6 | Pending |

**Dækning:**
- v1-krav i alt: 16
- Kortlagt til faser: 16
- Ikkesporbare: 0 ✓

---
*Krav defineret: 2026-12-10*
*Sidst opdateret: 2026-12-10 efter synkronisering til 10/12 AdSense-only beslutningen*
