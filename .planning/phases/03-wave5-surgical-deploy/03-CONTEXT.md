# Phase 3: Bølge 5 Kirurgisk Deploy (`adsense`, `warpstorm-setup`, WebP, HTML & Meta) - Context

**Gathered:** 2026-12-10
**Status:** In progress — Plan `03-01` (24 WebP + 17 posts + Rank Math + `_warpstorm_disable_ads`) er gennemført og verificeret live 10/12; publisher-ID er fastlagt til `ca-pub-3051998776166018` (`adsense/warpstorm-adsense.zip` genpakket), og Plan `03-02` afventer kun ejerens manuelle `wp-admin` plugin-upload + deaktivering af WPCode `229` (`status: human_needed`)

<domain>
## Phase Boundary

Fase 3 udruller de lokalt verificerede Bølge 5-forbedringer kirurgisk på `https://warpstorm.online` efter `deploy/RUNBOOK.md` (deploy-plan v2) og 29/11 AdSense-only beslutningen under `DEP5-01`..`DEP5-03`:
1. **`DEP5-02` & `DEP5-03` (Plan `03-01` — FULDFØRT LIVE 2026-12-10):** Fuld gitignoreret JSON-backup i `backups/live-20261210/` (21 filer), upload af alle 24 Bølge 5 WebP-medier (`ID 265–288`), kirurgisk canary-deploy på `ID 46` (`best-hobby-tools`) efterfulgt af de øvrige 16 Bølge 5-posts (`ID 19–23`, `43–45`, `47–54`) med `Article`/`FAQPage`/`HowTo` JSON-LD, Rank Math-metadata (`meta-updates/post-*.json`), `featured_media` uden Extendable top-hero-duplikat, `_warpstorm_disable_ads = "1"` på begynder-posts (`ID 19–23`) og W3TC cache-flush.
2. **`DEP5-01` (Plan `03-02` — AFVENTER EJER I `wp-admin`):** Publisher-ID er bekræftet af ejeren som `ca-pub-3051998776166018` (`pub-3051998776166018`) og indbygget i `adsense/warpstorm-adsense.zip` (`v1.4.0`). Udestår manuel upload og aktivering af `adsense/warpstorm-adsense.zip` (`v1.4.0`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) i `wp-admin`, deaktivering af site-wide WPCode snippet `229` samt live-verifikation af AdSense-ekskludering på 40K-sider og 375 px mobilmenu/CSS.

</domain>

<decisions>
## Implementation Decisions

### Kirurgisk indholds- og medie-udrulning (`03-01` — gennemført)
- **D-01:** Aldrig blind fuld-site deploy (`deploy/deploy.sh` v1 forbliver låst bag `LEGACY_V1=1`). Alle live-skrivninger indledes med fuld lokal JSON-backup i `backups/live-20261210/` (gitignoreret i `.gitignore`, `0` backup-filer i git).
- **D-02:** Da blok-temaet `Extendable` automatisk renderer `featured_media` øverst på enkeltposts (`wp-block-post-featured-image`), fjernes det duplikerede øverste hero-`<figure>` kun i selve live-payloaden til WordPress, mens repoets `html/` og `html-v2/` bevares uændrede som kildesandhed for `tools/verify.py`.
- **D-03:** Beskyttede live-ressourcer røres ikke i Fase 3: `/contact/` (`ID 13`, 252 B), `/privacy-policy/` (`ID 15`, 1.756 B), bruger `ID 1` og plugin `novamira` (`2.0.2`).
- **D-04:** `_warpstorm_disable_ads = "1"` sættes eksplicit i post-meta på alle 5 begynder-posts (`ID 19–23`), så 40K-artikler straks ekskluderes af `warpstorm_adsense_is_excluded()`, så snart `warpstorm-adsense` `v1.4.0` aktiveres og WPCode `229` slås fra.

### Manuel `wp-admin` plugin-upload pga. Novamira PHP 8.5.13 bug (`03-02` — udestår)
- **D-05:** Novamira `2.0.2` under PHP `8.5.13` fejler i `novamira/confirmation-status` med `Unknown named parameter $group` på `attention: 9` plugin-installationer (`request_id: 03bedefc2abeea465ebddc2b5a9ade7a`). Der må derfor ikke kaldes `novamira/confirmation-status` på denne request; i stedet uploader ejeren (Henning) begge `.zip`-pakker direkte via `wp-admin → Plugins → Add New Plugin → Upload Plugin`.
- **D-06:** Henning har den 10/12 fastlagt `ca-pub-3051998776166018` (`pub-3051998776166018`, matchende `Ads.txt Manager` og hidtidigt WPCode snippet `229`) som det autoritative publisher-ID for `warpstorm.online`. `adsense/warpstorm-adsense/warpstorm-adsense.php` er opdateret og genpakket til `adsense/warpstorm-adsense.zip` (`1.599 B`), verificeret med `tools/verify.py` (1:1 zip-paritet) og `tools/preflight_wave5.py --offline`.
- **D-07:** Site-wide WPCode snippet `229` må først deaktiveres i samme arbejdsgang som aktivering af `warpstorm-adsense` `v1.4.0`, så ikke-40K Workbench- og Lore-sider bevarer AdSense uden udfald, mens 40K-begynderguider (`ID 19–23`) samtidig renses for `adsbygoogle.js`.

</decisions>

<specifics>
## Specific Ideas

- **Live efterkontrol efter `03-02`:** Flush W3TC-cache, hent `/best-warhammer-40k-army-for-beginners/` (`ID 19`) og bekræft `0` forekomster af `adsbygoogle.js`, hent `/best-hobby-tools/` (`ID 46`) og `/what-is-the-warpstorm/` (`ID 54`) og bekræft aktivt AdSense-tag (eller `warpstorm_adsense_consent_ready`-gating i Fase 4), samt kontrollér `dark-industrial.css` og mobilmenu ved `375 px` viewport.

</specifics>

<canonical_refs>
## Canonical References

### Runbook, Roadmap & Planer
- `deploy/RUNBOOK.md` — Deploy-plan v2 (backup, canary `ID 46`, W3TC flush, rollback)
- `docs/ROADMAP.md` — Status pr. 10. december 2026 og næste ejer-handling i `wp-admin`
- `articles/00-status.md` — Post-for-post live-status og ordtal
- `.planning/phases/03-wave5-surgical-deploy/03-01-PLAN.md` — Plan for indholds- og WebP-udrulning
- `.planning/phases/03-wave5-surgical-deploy/03-01-SUMMARY.md` — Verifikationsrapport for de 24 WebP (`ID 265–288`) og 17 posts
- `.planning/phases/03-wave5-surgical-deploy/03-02-PLAN.md` — Ejer-handlingsplan for manuel plugin-upload og WPCode `229`

### Plugins & Verifikation
- `adsense/warpstorm-adsense/warpstorm-adsense.php` & `adsense/warpstorm-adsense.zip` — GW-sikker AdSense `v1.4.0`
- `deploy/plugin/warpstorm-setup/` & `deploy/plugin/warpstorm-setup.zip` — `warpstorm-setup` `v2.1.0` (`dark-industrial.css`)
- `tools/verify.py` — Offline CI-gate (inkl. PHP-lint, zip-paritet, GW-IP og sikkerhedstjek)
- `tools/preflight_wave5.py` — Bølge 5 pre-flight validator (`--offline` og `--live-readonly`)

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tools/verify.py` (`check_zip_parity()`): Verificerer byte-for-byte at `adsense/warpstorm-adsense.zip` og `deploy/plugin/warpstorm-setup.zip` matcher deres kilde-mapper 1:1.
- `adsense/warpstorm-adsense/warpstorm-adsense.php`: Eksponerer allerede `warpstorm_adsense_is_excluded()`, `_warpstorm_disable_ads` og filteret `warpstorm_adsense_consent_ready` (som Fase 4 kobler GDPR-CMP på).

### Integration Points
- Plan `03-02` er den direkte bro til Fase 4 (`04-01-PLAN.md`, som kobler CMP på `warpstorm_adsense_consent_ready`) og Fase 5 (`05-01-PLAN.md`, som verificerer fuld live-paritet og AdSense-frihed på 40K-indhold).

</code_context>

<deferred>
## Deferred Ideas

- Cookie-samtykke-CMP koblet på `warpstorm_adsense_consent_ready` + GA4 og offentlig kontaktvej på `/contact/` (`ID 13`) hører til Fase 4 (`04-01-PLAN.md`).
- IP-oprydning af de 3 nyere posts fra 28/11 (`ID 215–217`) og gennemgang af de 17 kladder (`ID 231–257`) hører til Fase 5 (`05-01-PLAN.md`).

</deferred>

---

*Phase: 03-wave5-surgical-deploy*
*Context gathered: 2026-12-10*
