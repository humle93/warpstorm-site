# Roadmap: Warpstorm (`warpstorm.online`)

## Overblik

Denne roadmap tager `https://warpstorm.online` fra verificeret live-baseline og drift-kortlægning gennem affiliate-aktivering (Release 1), GDPR- og kontaktcompliance, synkronisering og monetisering af begynder-guiderne samt menneskeskabt indholds- og billedudbygning — alt styret efter deploy-plan v2 (`deploy/RUNBOOK.md`) og Games Workshops IP-regler.

## Phases

**Fasenummerering:**
- Heltalsfaser (1–6): Planlagte milepælsfaser afledt af `docs/ROADMAP.md`.
- Decimalfaser (fx 2.1): Akut indskudte rettelser ved behov (`INSERTED`).

- [x] **Phase 1: Live Baseline og Begynder-post Drift-audit** - Read-only baseline af hele WordPress-sitet og fuld drift-analyse mellem live og repo.
- [ ] **Phase 2: Affiliate-konti og CSV URL'er [owner]** - Ejer-oprettelse af Amazon/Wayland affiliate-konti og udfyldning af alle 34 `affiliate_url`-rækker.
- [ ] **Phase 3: Release 1: Workbench Gear-tabeller og Redirection** - Redirect-plugin/modul, 34 `/go/` (307) redirects og kirurgisk canary-udrulning til 8 Workbench-guides.
- [ ] **Phase 4: GDPR Cookie-samtykke og Kontaktside** - Cookie-samtykke-banner for GA4, offentlig kontaktformular/e-mail på `/contact/` og Site Editor-oprydning.
- [ ] **Phase 5: Begynder-posts: Synkronisering og Kirurgiske Gear-tabeller** - Synkronisering af nyere live begynder-posts til repo samt IP-sikre starter-gear-tabeller.
- [ ] **Phase 6: Nye menneskeskabte artikler og Udvalgte billeder** - Menneskeskabt "How to Paint Your First Miniature", revision af kladder og egne featured images.

## Phase Details

### Phase 1: Live Baseline og Begynder-post Drift-audit
**Goal**: Etablere en verificeret read-only live-baseline af `https://warpstorm.online` og kortlægge al indholds-, side- og metadata-drift mellem live WordPress og repositoryet uden at mutere produktionssitet.
**Depends on**: Ingen (første fase)
**Requirements**: [AUDIT-01, AUDIT-02, AUDIT-03]
**Success Criteria** (hvad der skal være SANDT):
  1. Alle live posts (publicerede og kladder), sider, plugins, tema, kategorier og mediebibliotek er registreret read-only via Novamira uden eksponering af e-mails eller tokens.
  2. Drift mellem live og repo er dokumenteret for alle 5 begynder-posts (`ID 19–23`), de 8 Workbench-posts, de 4 Lore-posts samt nyere live-indhold (`ID 215–217` og 17 kladder).
  3. Alle 8 `find`-blokke i `deploy/release1-gear-sections.json` er testet mod live-HTML og bekræftet kompatible (`expected_count: 1`), og side-slugs for `/contact/` og `/privacy-policy/` er verificeret.
**Plans**: 1 plan

Plans:
- [x] 01-01: Read-only live-baseline, drift-sammenligning (begynder/Workbench/Lore/sider) og Release 1 preflight-tjek

### Phase 2: Affiliate-konti og CSV URL'er [owner]
**Goal**: Sikre aktive affiliate-partnerkonti hos Amazon Associates og Wayland Games (samt valgfrit Element Games via Awin) og få udfyldt gyldige destinations-URL'er for alle 34 produkter i `docs/affiliate-links.csv`.
**Depends on**: Phase 1
**Requirements**: [AFF-01, AFF-02]
**Success Criteria** (hvad der skal være SANDT):
  1. Ejer har aktive affiliate-tags/konti hos Amazon Associates og Wayland Games (eller godkendt alternativ).
  2. Alle 34 rækker i `docs/affiliate-links.csv` har en gyldig, ikke-tom `affiliate_url` uden `YOUR-AMAZON-TAG`-pladsholdere.
**Plans**: 1 plan

Plans:
- [ ] 02-01: Ejer-checkliste for affiliate-tilmelding og validering af udfyldt `docs/affiliate-links.csv`

### Phase 3: Release 1: Workbench Gear-tabeller og Redirection
**Goal**: Aktivere central 307-redirect-styring for alle 34 `/go/<produkt>/`-stier og udrulle Release 1 gear-tabeller med 38 `rel="sponsored nofollow noopener"`-links til alle 8 Workbench-guides via canary-metoden.
**Depends on**: Phase 2
**Requirements**: [REL1-01, REL1-02, REL1-03, REL1-04]
**Success Criteria** (hvad der skal være SANDT):
  1. Et redirect-system (`Redirection`-plugin eller Rank Math Redirections) er aktivt på live og serverer HTTP `307` til de korrekte `affiliate_url`-mål på alle 34 `/go/<produkt>/`-stier.
  2. Canary-artiklen `best-hobby-tools` (`ID 46`) er opdateret kirurgisk, W3TC-cachen er tømt, og den renderede side viser 4 kolonner, 6 `/go/`-links og fungerende `#gear`-anker uden horisontal overflow ved 375 px.
  3. Alle 8 Workbench-posts (`ID 43–46, 48–49, 51–52`) er opdateret med JSON-backup, verificeret med 38 `/go/`-links i alt og dokumenteret i `articles/00-status.md`.
**Plans**: 2 plans

Plans:
- [ ] 03-01: Installér/aktivér redirect-håndtering, opret 34 `/go/` 307-redirects og kør preflight + JSON-backup
- [ ] 03-02: Canary-udrulning (`ID 46`), batch-udrulning af øvrige 7 Workbench-guides, cache purge og fuld verifikation

### Phase 4: GDPR Cookie-samtykke og Kontaktside
**Goal**: Bringe `https://warpstorm.online` i overensstemmelse med EU/dansk GDPR for Google Analytics 4, etablere en fungerende kontaktvej på `/contact/` og rydde op i mindre live-navigation/hub-detaljer.
**Depends on**: Phase 1
**Requirements**: [COMP-01, COMP-02, COMP-03]
**Success Criteria** (hvad der skal være SANDT):
  1. Besøgende fra EU/Danmark møder et fungerende cookie-samtykke-banner, og GA4-sporing (`Site Kit` / `Meow Analytics` / evt. GTM) afventer gyldigt samtykke.
  2. `/contact/` (`ID 13`) tilbyder en reel kontaktformular eller offentlig kontaktadresse, der matcher henvisningerne i `/privacy-policy/` og `/terms-conditions/`.
  3. Gutenberg-navigation i Extendable, `/latest/` (`ID 17`) vs. `/start-here/` (`ID 212`), `Workbench Hub` (`ID 78`) og Novamira-adgangspolitik er afklaret og opdateret.
**Plans**: 2 plans

Plans:
- [ ] 04-01: Valg, installation og konfiguration af cookie-samtykke-plugin med GA4-samtykkeintegration
- [ ] 04-02: Opsætning af offentlig kontaktformular/-adresse på `/contact/` og Site Editor-/hub-oprydning

### Phase 5: Begynder-posts: Synkronisering og Kirurgiske Gear-tabeller
**Goal**: Synkronisere live-udgaverne af de 5 begynder-posts (`ID 19–23`), nyere live-posts (`ID 215–217`) og `kitbashing-guide.md` tilbage i repositoryet og derefter tilføje IP-sikre starter-udstyrstabeller (uden GW-navne) på begynder-guiderne.
**Depends on**: Phase 3
**Requirements**: [BEG-01, BEG-02, BEG-03]
**Success Criteria** (hvad der skal være SANDT):
  1. Repositoryets `articles/`, `articles-v2/kitbashing-guide.md` og kanoniske JSON-kilder matcher det verificerede live-indhold uden at udvide `warpstorm/`-spejlet.
  2. De 5 begynder-posts (`ID 19–23`) indeholder nye starter-gear-tabeller med udelukkende generiske/tredjepartsprodukter og gyldige `/go/`-307-redirects.
  3. Alle opdaterede begynder-posts er verificeret renderede efter W3TC cache purge med intakt affiliate-disclosure og GW-disclaimer.
**Plans**: 2 plans

Plans:
- [ ] 05-01: Hent og synkronisér live begynder-posts (`ID 19–23`), `ID 215–217` og `kitbashing-guide.md` til repo
- [ ] 05-02: Design IP-sikre starter-gear-tabeller, opret nye `/go/`-redirects og rul ud kirurgisk på `ID 19–23`

### Phase 6: Nye menneskeskabte artikler og Udvalgte billeder
**Goal**: Publicere den første nye menneskeskabte guide (*How to Paint Your First Miniature*), kvalitetssikre de 17 kladder og nyere poster for menneskeligt forfatterskab/IP-compliance og tilføje egne udvalgte billeder på alle manglende artikler.
**Depends on**: Phase 5
**Requirements**: [CONT-01, CONT-02, CONT-03]
**Success Criteria** (hvad der skal være SANDT):
  1. *How to Paint Your First Miniature* er skrevet/redigeret menneskeligt, publiceret med SEO-metadata og sammenkoblet fra begynder-guiderne.
  2. Alle eksisterende kladder (`ID 231–257`) og `ID 215–217` er gennemgået mod reglen om menneskeskabt 40K-indhold og fuld GW-disclaimer før eventuel udgivelse.
  3. De 12 Workbench-/Lore-posts (samt `ID 215–217`) har originale, Imagify-optimerede `featured_media`-billeder med beskrivende alt-tekst.
**Plans**: 2 plans

Plans:
- [ ] 06-01: Menneskelig forfatning/redigering og publicering af *How to Paint Your First Miniature* samt IP-/kladderevision
- [ ] 06-02: Upload og tildeling af egne udvalgte billeder (`featured_media`) med alt-tekst til Workbench, Lore og nyere poster

## Progress

**Eksekveringsrækkefølge:**
Faser udføres i numerisk orden: 1 → 2 → 3 → 4 → 5 → 6 (Phase 4 er teknisk uafhængig af Phase 2–3 og kan afvikles sideløbende med ejerens affiliate-godkendelse).

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Live Baseline og Begynder-post Drift-audit | 1/1 | Complete | 2026-12-10 |
| 2. Affiliate-konti og CSV URL'er [owner] | 0/1 | Not started | - |
| 3. Release 1: Workbench Gear-tabeller og Redirection | 0/2 | Not started | - |
| 4. GDPR Cookie-samtykke og Kontaktside | 0/2 | Not started | - |
| 5. Begynder-posts: Synkronisering og Kirurgiske Gear-tabeller | 0/2 | Not started | - |
| 6. Nye menneskeskabte artikler og Udvalgte billeder | 0/2 | Not started | - |
