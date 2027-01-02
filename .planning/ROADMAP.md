# Roadmap: Warpstorm (`warpstorm.online`)

## Overblik

Denne roadmap tager `https://warpstorm.online` fra verificeret live-baseline og Bølge 5-forberedelse gennem Bølge 6 non-GW guides og Bølge 5 pre-flight (Phase 2), ejer-godkendt kirurgisk Bølge 5-deploy af AdSense-only/WebP/HTML/meta (Phase 3), GDPR cookie-samtykke og kontaktside (Phase 4), live-synkronisering/IP-sikring af nyere indhold (Phase 5) samt menneskeskabt 40K-indhold og originale digitale produkter (Phase 6) — alt styret efter deploy-plan v2 (`deploy/RUNBOOK.md`), 29/11 AdSense-only beslutningen i `docs/ROADMAP.md` og Games Workshops IP-regler.

## Phases

**Fasenummerering:**
- Heltalsfaser (1–6): Planlagte milepælsfaser afledt af `docs/ROADMAP.md` (10/12).
- Decimalfaser (fx 2.1): Akut indskudte rettelser ved behov (`INSERTED`).

- [x] **Phase 1: Live Baseline og Begynder-post Drift-audit** - Read-only baseline af hele WordPress-sitet og fuld drift-analyse mellem live og repo.
- [x] **Phase 2: Bølge 6 Non-GW Guider og Bølge 5 Pre-Flight** - To 100 % GW-IP-frie guides (`wet-palette-diy` + `the-beacons`), WebP-diagrammer, `verify.py`-registrering og `tools/preflight_wave5.py`. (completed 2026-12-10)
- [ ] **Phase 3: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner]** - WPCode `229` deaktiveret (15/12), 40K-guide verificeret annoncefri (`adsbygoogle_loaded=False` 2027-01-01), `/privacy-policy-2/` → `301`; mangler evt. `warpstorm-adsense.zip` v1.4.1 / `warpstorm-setup.zip` v2.1.0 live-verifikation.
- [ ] **Phase 4: GDPR, Sitemap-oprydning, Billeder og AdSense-afslag** - Sæt `featured_media` på `#953`, `#964` og `#1049`, udeluk `/category/uncategorized/` fra `category-sitemap.xml`, aflæs AdSense-afslag (17./27. dec.) + billedrettigheder, og verificér Complianz/GA4. (`/contact/` er live med formular/mail pr. 2027-01-01.)
- [ ] **Phase 5: Live-synkronisering, H1-kontrastfix og Kladder** - Udrul `deploy/css/h1-contrast-fix.css` efter RUNBOOK, hub-links til Bølge 6 (`ID 233`/`235`), IP-sikring af `ID 215–217` og revision af kladder inkl. Prio 1 (`magnetic vs foam cases`, 26/12).
- [ ] **Phase 6: Menneskeskabt guide (*How to Paint Your First Miniature*) og Egne Digitale Produkter** - **⏸️ DEFERRED (Milestone v2.0, 2027-01-01):** parkeres indtil Phase 4–5 og AdSense er lukket.

## Phase Details

### Phase 1: Live Baseline og Begynder-post Drift-audit
**Goal**: Etablere en verificeret read-only live-baseline af `https://warpstorm.online` og kortlægge al indholds-, side- og metadata-drift mellem live WordPress og repositoryet uden at mutere produktionssitet.
**Depends on**: Ingen (første fase)
**Requirements**: [AUDIT-01, AUDIT-02, AUDIT-03]
**Success Criteria** (hvad der skal være SANDT):
  1. Alle live posts (publicerede og kladder), sider, plugins, tema, kategorier og mediebibliotek er registreret read-only via Novamira uden eksponering af e-mails eller tokens.
  2. Drift mellem live og repo er dokumenteret for alle 5 begynder-posts (`ID 19–23`), de 8 Workbench-posts, de 4 Lore-posts samt nyere live-indhold (`ID 215–217` og 17 kladder).
  3. Live side-slugs for `/contact/` og `/privacy-policy/` er verificeret read-only.
**Plans**: 1/1 plans complete

Plans:
- [x] 01-01: Read-only live-baseline, drift-sammenligning (begynder/Workbench/Lore/sider) og preflight-tjek

### Phase 2: Bølge 6 Non-GW Guider og Bølge 5 Pre-Flight
**Goal**: Udarbejde de to 100 % GW-IP-frie Bølge 6-artikler (`wet-palette-diy` og `the-beacons`) med genererede `1200×675` WebP-billeder, opdatere `tools/verify.py` samt bygge og køre Bølge 5 pre-flight-værktøjet `tools/preflight_wave5.py` (`--offline` og `--live-readonly`) uden live-mutationer.
**Depends on**: Phase 1
**Requirements**: [WAVE6-01, WAVE6-02, PREF-01]
**Success Criteria** (hvad der skal være SANDT):
  1. `articles-v2/wet-palette-diy.md` og `html-v2/wet-palette-diy.html` (>= 1.450 ord, `Article` + `HowTo` + `FAQPage` JSON-LD, `1200×675` WebP <= 97 KB) indeholder nul GW-navne, -varemærker eller 40K-termer.
  2. `articles-v2/the-beacons.md` og `html-v2/the-beacons.html` (>= 1.150 ord, `Article` + `FAQPage` JSON-LD, interne links til de 4 eksisterende Lore-artikler, `1200×675` WebP <= 97 KB) er 100 % original grimdark sci-fi uden GW/40K-termer.
  3. `tools/verify.py` består grønt med alle 19 artikler og 17 live `META_IDS`, og `tools/preflight_wave5.py --offline` + `--live-readonly` verificerer både Bølge 5-artefakter og eksisterende live mål-ID'er uden mutationer.
**Plans**: 1/1 plans complete

Plans:
- [x] 02-01: Bølge 6 non-GW guides (`wet-palette-diy` + `the-beacons`), WebP-medier, `verify.py`-opdatering og `preflight_wave5.py`

### Phase 3: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) [owner]
**Goal**: Udrulle de lokalt verificerede Bølge 5-opdateringer kirurgisk på `https://warpstorm.online` efter ejerens godkendelse og `deploy/RUNBOOK.md` (plugins v1.4.0/v2.1.0, 24+ WebP-medier, `html/`, `html-v2/`, `meta-updates/post-*.json` og `page-5`/`page-6`).
**Depends on**: Phase 2
**Requirements**: [DEP5-01, DEP5-02, DEP5-03]
**Success Criteria** (hvad der skal være SANDT):
  1. `warpstorm-adsense` v1.4.0 og `warpstorm-setup` v2.1.0 er aktive live; 40K-begynderguider udelader AdSense-scriptet via `warpstorm_adsense_is_excluded()`, og mobilmenu + typografi i `dark-industrial.css` fungerer ved 375 px bredde.
  2. De 24 Bølge 5 WebP-billeder er uploadet til live mediebiblioteket og tildelt som udvalgte billeder på Workbench/Lore og begynder-posts.
  3. Canary-artiklen `best-hobby-tools` (`ID 46`) og de øvrige 16 Bølge 5-artikler + `meta-updates/post-*.json` er opdateret kirurgisk med JSON-backup, W3TC cache purge og verificeret uden afklippede Rank Math-titler eller affiliate-rester.
**Plans**: 2 plans

Plans:
- [x] 03-01: Fuld live JSON-backup, upload af 24 WebP-medier (`ID 265–288`), canary (`ID 46`) + øvrige 16 posts (`html/`, `html-v2/`, `meta-updates/`, `_warpstorm_disable_ads = "1"`), W3TC-purge og live HTTP/JSON-LD-verifikation (udført 10/12)
- [ ] 03-02: Manuel `wp-admin` upload/aktivering af `warpstorm-adsense.zip` (`v1.4.0`, genpakket med ejerens `ca-pub-3051998776166018`) + `warpstorm-setup.zip` (`v2.1.0`) og deaktivering af WPCode snippet `229`

**Livekontrol 15/12:** WPCode-snippet 229 er deaktiveret og stadig bevaret i WordPress. Site Kit står for den tilbageværende AdSense-laster i friske svar. Plan 03-02 skal bruge AdSense v1.4.1 og verificere CMP/cache. Sitemap lister `/privacy-policy-2/` (HTTP 404). Den gældende `/privacy-policy/` svarer HTTP 200. Afstem URL'en ved næste adminvindue og bekræft placering i Search Console. [Måling og næste kontrol](../docs/ROADMAP.md#søgesynlighed-og-bølge-5-kontrol--15-december-2026).

### Phase 4: GDPR Cookie-samtykke (CMP-hook) og Kontaktside
**Goal**: Bringe `https://warpstorm.online` i overensstemmelse med EU/dansk GDPR for både Google AdSense (`warpstorm_adsense_consent_ready`) og GA4, etablere en reel kontaktvej på `/contact/` og rydde op i mindre wp-admin/Site Editor-detaljer.
**Depends on**: Phase 3
**Requirements**: [GDPR-01, GDPR-02, GDPR-03]
**Success Criteria** (hvad der skal være SANDT):
  1. En valgt CMP (cookie-samtykke-banner) styrer både `warpstorm_adsense_consent_ready` i `warpstorm-adsense.php` v1.4.0 og GA4 (`Site Kit` / `Meow Analytics` / GTM).
  2. `/contact/` (`ID 13`) tilbyder en fungerende kontaktformular eller offentlig funktionsmail (`contact@warpstorm.online`) i tråd med `/privacy-policy/` (`ID 15`).
  3. Gutenberg-navigation i Extendable, `Workbench Hub` (`ID 78`), `/latest/` (`ID 17`) vs. `/start-here/` (`ID 212`) og deaktivering af `Novamira` når ubrugt er afklaret og udført.
**Plans**: 1 plan

Plans:
- [ ] 04-01: Valg/aktivering af GDPR CMP på `warpstorm_adsense_consent_ready` + GA4, offentlig kontaktvej på `/contact/` (`ID 13`) og Site Editor-/wp-admin-oprydning (`ID 17` vs `ID 212`, `ID 78`, `Novamira`-hygiejne)

### Phase 5: Live-synkronisering og IP-sikring af nyere indhold (`ID 215–217`, `231–257`)
**Goal**: Synkronisere eventuelle live-forskelle på begynder-posts (`ID 19–23`), IP-sikre og rense de 3 udokumenterede live-posts fra 28/11 (`ID 215–217`) samt auditere de 17 tynde live-kladder (`ID 231–257`) og publicere de 2 færdige Bølge 6 non-GW-artikler (`ID 233` `wet-palette-diy` og `ID 235` `the-beacons`).
**Depends on**: Phase 3
**Requirements**: [SYNC-01, SYNC-02]
**Success Criteria** (hvad der skal være SANDT):
  1. `ID 215–217` er renset for tomme affiliate-disclosures, udstyret med tydelig GW non-affiliation disclaimer og synkroniseret til repoets sandhedskilder + `tools/verify.py`.
  2. Begynder-posts (`ID 19–23`) har verificeret `_warpstorm_disable_ads`/kategori-ekskludering på live og 100 % paritet med `articles/` + `html/`.
  3. Alle 17 live-kladder (`ID 231–257`) er kategoriseret efter menneskelig forfatning vs. non-GW, og Bølge 6 non-GW `ID 233` (`wet-palette-diy`) samt `ID 235` (`the-beacons`) er publiceret live efter ejer-godkendelse uden utilsigtet publicering af 40K-kladder.
**Plans**: 1 plan

Plans:
- [ ] 05-01: Verificér `ID 19–23` live-paritet, IP-sikr/importér `ID 215–217`, auditér alle 17 kladder (`ID 231–257`) og publicér Bølge 6 non-GW `ID 233` (`wet-palette-diy`) + `ID 235` (`the-beacons`) efter ejer-godkendelse

**Livekontrol 15/12:** De 17 tidligere kladde-ID'er er aflæst. ID 233 og 235 er publiceret, og 15 forbliver kladder. Hub-links og resten af SYNC-01 udestår. [Fase 5-verifikation](phases/05-live-sync-og-gw-ip-sikring/05-VERIFICATION.md).

### Phase 6: Menneskeskabt guide (*How to Paint Your First Miniature*) og Egne Digitale Produkter
**Goal**: Publicere Hennings menneskeskabte begynderguide (*How to Paint Your First Miniature*, baseret på `ID 231`) og forberede egne digitale produkter (PDF-malerguider/POD via Gumroad/Payhip) til det originale Warpstorm-univers.
**Depends on**: Phase 5
**Requirements**: [CONT-01, CONT-02]
**Success Criteria** (hvad der skal være SANDT):
  1. *How to Paint Your First Miniature* (`ID 231`) er skrevet/redigeret menneskeligt af Henning, publiceret med SEO-metadata, intern linkstruktur og aktiv AdSense-ekskludering (`_warpstorm_disable_ads = "1"`).
  2. Koncept og produktkatalog (`docs/digital-products-catalog.md`) for egne PDF-malerguider/farveskemaer (Gumroad/Payhip) samt print-on-demand til *Industrial Zealots*, *Void Nomads* og *Corrupt Cults* er klarlagt uden GW-IP og uden WooCommerce.
**Plans**: 1 plan

Plans:
- [ ] 06-01: Hennings menneskeskabte forfatning/udgivelse af *How to Paint Your First Miniature* (`ID 231`) samt 100 % GW-IP-frit produktkatalog til PDF/POD via Gumroad/Payhip

## Progress

**Eksekveringsrækkefølge:**
Faser udføres i numerisk orden: 1 → 2 → 3 → 4 → 5 → 6 (Phase 3 Plan `03-01` er gennemført live 10/12; Plan `03-02` afventer ejerens manuelle plugin-upload i `wp-admin`; Phase 4–6 er fuldt planlagt uden live-mutationer).

| Phase | Plans Complete | Status | Completed |
|---|---|---|---|
| 1. Live Baseline og Begynder-post Drift-audit | 1/1 | Complete | 2026-12-10 |
| 2. Bølge 6 Non-GW Guider og Bølge 5 Pre-Flight | 1/1 | Complete | 2026-12-10 |
| 3. Bølge 5 Kirurgisk Deploy [owner] | 1/2 | In progress (`human_needed`: `03-01` live 10/12; `03-02` awaiting wp-admin plugin upload) | - |
| 4. GDPR Cookie-samtykke og Kontaktside | 0/1 | Planned (`04-01-PLAN.md`) | - |
| 5. Live-synkronisering og IP-sikring af nyere indhold | 0/1 | Planned (`05-01-PLAN.md`) | - |
| 6. Menneskeskabt guide og Egne Digitale Produkter | 0/1 | Planned (`06-01-PLAN.md`) | - |
