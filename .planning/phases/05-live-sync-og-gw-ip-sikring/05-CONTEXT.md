# Phase 5: Live-synkronisering og IP-sikring af nyere indhold (`ID 215–217`, `231–257`) - Context

**Gathered:** 2026-12-10
**Status:** Ready for execution efter Fase 3 (`03-02`) (ingen live-mutationer udført under planlægning)

<domain>
## Phase Boundary

Fase 5 lukker al resterende indholdsdrift mellem live WordPress (`https://warpstorm.online`) og git-repoet, IP-sikrer de tre nyere publicerede posts fra 28/11 (`ID 215–217`) og gennemgår/håndterer de 17 live-kladder (`ID 231–257`), herunder kontrolleret udrulning af de to færdige Bølge 6 non-GW-artikler (`ID 233` `wet-palette-diy` og `ID 235` `the-beacons`), under `SYNC-01` og `SYNC-02`:
1. **`SYNC-01` (Begynder-posts `ID 19–23` & nyere live-posts `ID 215–217`):**
   - Verificér 100 % indholdsparitet og aktiv AdSense-ekskludering (`_warpstorm_disable_ads = "1"` + `warpstorm_adsense_is_excluded()` efter `03-02`) på de 5 begynder-posts (`ID 19–23`).
   - Importer, rens og IP-sikr de 3 udokumenterede live-posts fra 28/11 (`ID 215` `how-to-magnetize-warhammer-models`, `ID 216` `how-to-base-miniatures`, `ID 217` `how-to-strip-paint-from-miniatures`): fjern deres tomme affiliate-disclosures, tilføj tydelig Games Workshop / uafhængig non-affiliation disclaimer, kontrollér at gear-/materialelister kun bruger generiske termer og tredjepartsmærker (nul Citadel/GW-produktnavne), sæt `_warpstorm_disable_ads = "1"` på `ID 215` (som har `warhammer` i slug/emne), og læg dem under versionsstyring + `tools/verify.py`.
2. **`SYNC-02` (Audit af `17` live-kladder `ID 231–257` & publicering af Bølge 6 non-GW `ID 233` / `ID 235`):**
   - Gennemgå samtlige `17` tynde live-kladder (`ID 231–235, 241–245, 251–257`, `211–370` ord fra 09/12) mod GW's IP-regler og forbuddet mod AI-genereret 40K fan-indhold: fastlås en eksplicit kladdematrix i `articles/00-status.md`, så alle 40K-relaterede kladder (inkl. `ID 231` *How to Paint Your First Miniature*) bliver stående sikkert som `draft` til menneskelig forfatning.
   - Efter ejerens godkendelse: opdatér og publicér de to færdige, 100 % GW-IP-frie Bølge 6-artikler fra repoet (`html-v2/wet-palette-diy.html` → `ID 233` og `html-v2/the-beacons.html` → `ID 235`) inkl. upload af deres `1200×675` WebP-billeder, Rank Math SEO-metadata (`meta-updates/post-233.json`, `meta-updates/post-235.json`), hub-links på `Workbench Hub` (`ID 78`) og `Lore Hub` (`ID 79`) samt W3TC cache-flush.

</domain>

<decisions>
## Implementation Decisions

### Ufravigelig GW IP- og AdSense-sikring på `ID 19–23` og `ID 215–217` (`SYNC-01`)
- **D-01:** Enhver artikel, der omtaler Warhammer 40K (herunder `ID 19–23` samt `ID 215` `how-to-magnetize-warhammer-models`, og `ID 216–217` hvis de nævner 40K/GW i brødteksten), skal have: (a) eksplicit Games Workshop non-affiliation disclaimer i bunden, (b) `_warpstorm_disable_ads = "1"` i post-meta så der aldrig vises kommercielle AdSense-annoncer på 40K-indhold, og (c) nul GW/Citadel-produktnavne (`Citadel`, `Nuln Oil`, `Agrax Earthshade`, `Leadbelcher` m.fl.) i værktøjs- og materialeanbefalinger.
- **D-02:** Alle tomme eller forældede affiliate-disclosures fra før 29/11 AdSense-only-beslutningen fjernes kirurgisk fra `ID 215–217` (med JSON-backup i `backups/` før skrivning), og deres rensede Markdown/HTML + Rank Math `meta-updates/post-215..217.json` samt `1200×675` WebP-diagrammer registreres i repoet og `tools/verify.py`, så repoet igen dækker 100 % af de publicerede posts.

### Kladdematrix for `ID 231–257` og kontrolleret Bølge 6-udgivelse (`SYNC-02`)
- **D-03:** Ingen af de øvrige 15 tynde kladder i `ID 231–257` må publiceres automatisk. Hver af de 17 kladder dokumenteres i en tabel med `ID`, `slug`, ordtal, emnekategori (`40K Beginner` vs `Generic Hobby/Workbench` vs `Original Warpstorm Lore`), AdSense-status og krav om menneskelig forfatning (`40K` kræver menneskelig tekst/foto; generiske hobby- og originale Lore-emner holdes 100 % fri for `GW_FORBIDDEN_PATTERNS`).
- **D-04:** De to lokalt verificerede Bølge 6-artikler (`wet-palette-diy` = `2.706` HTML-ord med `Article`+`HowTo`+`FAQPage` JSON-LD, og `the-beacons` = `1.640` HTML-ord med `Article`+`FAQPage` JSON-LD og links til alle 4 Lore-posts) knyttes til deres eksisterende live-kladder (`ID 233` og `ID 235`), kontrolleres for eksakt kanonisk slug (`/wet-palette-diy/` og `/the-beacons/`), udstyres med `meta-updates/post-233.json` og `meta-updates/post-235.json` (`META_IDS` i `tools/verify.py` udvides ved live-publicering) og publiceres efter samme canary-/Extendable-hero-deduplikeringsmønster som i Plan `03-01`.

</decisions>

<specifics>
## Specific Ideas

- **Extendable hero-deduplikering ved publicering af `ID 233` og `ID 235`:** Ligesom i Plan `03-01` beholdes `<figure>` øverst i repoets `html-v2/wet-palette-diy.html` og `html-v2/the-beacons.html` for `tools/verify.py`, mens det øverste hero-`<figure>` udelades i selve WordPress `post_content`-payloaden når `featured_media` sættes, så `Extendable` viser billedet netop én gang.
- **Opdatering af Hub-sider (`ID 78` og `ID 79`):** Når `ID 215–217` er IP-renset og `ID 233` (`wet-palette-diy`) + `ID 235` (`the-beacons`) er publiceret live, tilføjes de på henholdsvis `Workbench Hub` (`ID 78`) og `Lore Hub` (`ID 79`).

</specifics>

<canonical_refs>
## Canonical References

### Roadmap, Status & Baseline-audit
- `AGENTS.md` — Ufravigelige Games Workshop IP-regler (pkt. 1–4) og kirurgisk deploy-regel
- `docs/ROADMAP.md` — Næste-opgave #3 (`ID 215–217`) og #4 (Bølge 6 `wet-palette-diy` `ID 233`, `the-beacons` `ID 235`, `How to Paint...` `ID 231`)
- `articles/00-status.md` — Artikeloversigt, live-ID'er og resterende planlagte kladder
- `.planning/phases/01-live-baseline-og-drift/01-01-SUMMARY.md` — Eksakt baseline for `ID 19–23`, `ID 215–217` og de 17 kladder `ID 231–257`
- `.planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md` — Mønster for JSON-backup, WebP-upload (`if_exists=reuse`), hero-deduplikering og live-verifikation
- `deploy/RUNBOOK.md` — Deploy-plan v2

### Repo-kilder til Bølge 6 & Verifikation
- `articles-v2/wet-palette-diy.md` & `html-v2/wet-palette-diy.html` + `images/featured/wet-palette-diy.webp`
- `articles-v2/the-beacons.md` & `html-v2/the-beacons.html` + `images/featured/the-beacons.webp`
- `tools/verify.py` — `WAVE6_NON_GW_SLUGS`, `GW_FORBIDDEN_PATTERNS`, `META_IDS` og artikelkontroller

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `html-v2/wet-palette-diy.html` (`2.706` ord) og `html-v2/the-beacons.html` (`1.640` ord) samt deres `1200×675` WebP-billeder (`21.624 B` og `43.022 B`) består allerede samtlige kontroller i `tools/verify.py` inkl. `GW_FORBIDDEN_PATTERNS`.
- `backups/live-20261210/`-mønstret er gitignoreret i `.gitignore`, så nye `backups/live-<dato>/`-snapshots af `ID 215–217` og `ID 231–257` kan gemmes sikkert lokalt uden risiko for at committe rå WP-payloads.

### Integration Points
- Fase 5 forudsætter at `warpstorm-adsense` `v1.4.0` er aktiveret og WPCode `229` deaktiveret i Plan `03-02`, så `_warpstorm_disable_ads = "1"` på `ID 19–23` og `ID 215` kan verificeres i den renderede live-HTML.
- Kladde `ID 231` (*How to Paint Your First Miniature*) røres ikke indholdsmæssigt i Fase 5 ud over read-only audit/sikring af `draft`-status; selve den menneskeskabte guide tilhører Henning i Fase 6 (`06-01-PLAN.md`).

</code_context>

<deferred>
## Deferred Ideas

- Menneskeskabt udarbejdelse og udgivelse af *How to Paint Your First Miniature* (`ID 231`) samt egne digitale PDF/POD-produkter er placeret i Fase 6 (`06-01-PLAN.md`).
- Arkivering af historiske payload-mapper (`payloads/`, `payloads-ready/`) forbliver v2-krav (`CLEAN-01`).

</deferred>

---

*Phase: 05-live-sync-og-gw-ip-sikring*
*Context gathered: 2026-12-10*
