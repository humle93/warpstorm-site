# Kravspecifikation (Requirements): Warpstorm

**Defineret:** 2026-12-10
**Kerneværdi:** Praktiske, IP-sikre Warhammer 40K-begynderguides og hobbyvejledninger på engelsk, der konverterer til affiliate-salg på tredjepartsudstyr og originale Warpstorm-produkter uden at bryde GW's IP eller overskrive live-ændringer.

## v1 Krav (Fase 1–6)

### Audit og Baseline (Fase 1)

- [x] **AUDIT-01**: Read-only kortlægning af WordPress-miljø, aktive plugins, tema, permalinks, kategorier og mediebibliotek via Novamira.
- [x] **AUDIT-02**: Komplet sammenligning (slug, titel, ordtal, byte-længde, content-hash, featured media) af alle live posts og sider mod `articles/`, `articles-v2/`, `html-v2/` og `payloads-final/`.
- [x] **AUDIT-03**: Dry-run/substring-verifikation af alle 8 `find`-strenge i `deploy/release1-gear-sections.json` mod live-indhold (`expected_count: 1`) samt kontrol af live `/contact/` og `/privacy-policy/`.

### Affiliate-forberedelse (Fase 2 — Ejer)

- [ ] **AFF-01**: Ejer har oprettet og godkendt affiliate-konti hos Amazon Associates og Wayland Games (samt valgfrit Element Games via Awin).
- [ ] **AFF-02**: Alle 34 rækker i `docs/affiliate-links.csv` har gyldige, testede mål-URL'er i kolonnen `affiliate_url` (uden `YOUR-AMAZON-TAG`-pladsholdere).

### Release 1: Workbench Gear-tabeller og Redirects (Fase 3)

- [ ] **REL1-01**: Redirect-håndtering er aktiv live (enten `Redirection`-plugin installeret eller Rank Math `redirections`-modul aktiveret) uden fejl.
- [ ] **REL1-02**: Alle 34 `/go/<produkt>/` HTTP `307`-redirects i gruppen "Affiliate" er oprettet og verificeret før indholdsændringer.
- [ ] **REL1-03**: Canary-udrulning på `best-hobby-tools` (ID 46) gennemført med JSON-backup, `expected_count: 1`, W3TC cache purge, `rel="sponsored nofollow noopener"` og 375 px mobiltjek.
- [ ] **REL1-04**: Resterende 7 Workbench-guides (ID 43, 44, 45, 48, 49, 51, 52) opdateret kirurgisk med i alt 38 verificerede `/go/`-links og opdateret `articles/00-status.md`.

### GDPR-compliance og Kontaktside (Fase 4)

- [ ] **COMP-01**: Cookie-samtykke-banner valgt og opsat korrekt på live, så GA4 (`Site Kit` / `Meow Analytics` / evt. GTM) respekterer EU/dansk GDPR-samtykke.
- [ ] **COMP-02**: Offentlig kontaktmulighed (WPForms-formular eller offentlig funktionsmail) er live på `/contact/` (`ID 13`) i overensstemmelse med `/privacy-policy/` (`ID 15`).
- [ ] **COMP-03**: Mindre Site Editor-/oprydningsopgaver gennemført: Gutenberg-navigation verificeret, `Workbench Hub` (`ID 78`) vurderet for `ID 215–217`, `/latest/` (`ID 17`) ryddet/afstemt med `/start-here/` (`ID 212`), og Novamira-sikkerhedspolitik afklaret.

### Begynder-posts: Synkronisering og Gear-tabeller (Fase 5)

- [ ] **BEG-01**: Live-indhold for de 5 begynder-posts (`ID 19–23`), de 3 nyere posts (`ID 215–217`) og `kitbashing-guide.md`-tilbagefaldet er synkroniseret rent med repoets sandhedskilder (uden at røre legacy `warpstorm/`-spejlet unødigt).
- [ ] **BEG-02**: IP-sikre starter-udstyrstabeller (værktøj, maling, pensler fra tredjepartsmærker — **nul** GW-produktnavne) er forberedt med `/go/`-redirects i CSV.
- [ ] **BEG-03**: Kirurgiske gear-opdateringer rullet ud og verificeret på begynder-posts (`ID 19–23`) inkl. fuld W3TC cache purge.

### Menneskeskabt Indhold og Udvalgte Billeder (Fase 6)

- [ ] **CONT-01**: Første nye menneskeskabte guide (*How to Paint Your First Miniature*, baseret på behov/kladdetitel `ID 231`) er skrevet/redigeret menneskeligt, SEO-optimeret og publiceret med gyldig intern linkstruktur.
- [ ] **CONT-02**: De øvrige 16 tynde kladder (`ID 232–257`) samt de 3 nyere posts (`ID 215–217`) er auditeret for menneskeligt forfatterskab og GW IP-disclaimer, før noget udgives eller opdateres.
- [ ] **CONT-03**: Egne hobbyfotos/udvalgte billeder (`featured_media`) er uploadet (med alt-tekst og Imagify-optimering) til de 12 Workbench-/Lore-posts og nyere guider.

## v2 Krav (Senere — uden for aktuel roadmap)

- **MON-01**: Digitale maleguider og farveskemaer (PDF) til Warpstorms tre egne fraktioner via Gumroad/Payhip (efter trafikvækst).
- **MON-02**: Print-on-demand merchandise med originale Warpstorm-motiver (35 Printify-designs fra Drive uden GW-navne/ikonografi).
- **OPS-01**: Command Center-projekt opsat for `warpstorm.online` (søgeord, AI-synlighed, crawl).
- **CLEAN-01**: Endelig oprydning af overflødige payload-kopier (`payloads/`, `payloads-ready/`, `deploy/payloads/`, `deploy/lib/payloads-json/`) og `warpstorm/`-spejlet efter Release 1.

## Uden for Scope (Out of Scope)

| Funktion / Emne | Begrundelse for udelukkelse |
|---|---|
| Salg af GW-regler, hærlister eller STL-kopier | Direkte brud på Games Workshops IP-politik |
| AI-genererede artikler/billeder til 40K fan-indhold | GW's retningslinjer kræver menneskeskabt fan-indhold |
| Google AdSense på 40K-guider (`adsense/`-plugin) | GW nævner annonceindtægt som kommerciel brug af IP |
| STL-Patreon med egne figurer | Kræver fuldtidsproduktion frem for skalerbar guide-indtægt |
| Blind deploy af `deploy/deploy.sh` (v1) | Overskriver engelsk site med `da_DK` og gamle payloads |

## Sporbarhed (Traceability)

| Krav | Fase | Status |
|---|---|---|
| AUDIT-01 | Phase 1 | Complete |
| AUDIT-02 | Phase 1 | Complete |
| AUDIT-03 | Phase 1 | Complete |
| AFF-01 | Phase 2 | Pending |
| AFF-02 | Phase 2 | Pending |
| REL1-01 | Phase 3 | Pending |
| REL1-02 | Phase 3 | Pending |
| REL1-03 | Phase 3 | Pending |
| REL1-04 | Phase 3 | Pending |
| COMP-01 | Phase 4 | Pending |
| COMP-02 | Phase 4 | Pending |
| COMP-03 | Phase 4 | Pending |
| BEG-01 | Phase 5 | Pending |
| BEG-02 | Phase 5 | Pending |
| BEG-03 | Phase 5 | Pending |
| CONT-01 | Phase 6 | Pending |
| CONT-02 | Phase 6 | Pending |
| CONT-03 | Phase 6 | Pending |

**Dækning:**
- v1-krav i alt: 18
- Kortlagt til faser: 18
- Ikkesporbare: 0 ✓

---
*Krav defineret: 2026-12-10*
*Sidst opdateret: 2026-12-10 efter initial kravkortlægning*
