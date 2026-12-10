# Phase 6: Menneskeskabt guide (*How to Paint Your First Miniature*) og Egne Digitale Produkter - Context

**Gathered:** 2026-12-10
**Status:** Ready for execution efter Fase 5 (ingen live-mutationer udført under planlægning)

<domain>
## Phase Boundary

Fase 6 udbygger Warpstorm på begge sider af 29/11-strategien — menneskeskabt ikke-kommerciel 40K-indgangstrafik og 100 % GW-IP-fri egen monetisering — under `CONT-01` og `CONT-02`:
1. **`CONT-01` (*How to Paint Your First Miniature*, baseret på live-kladde `ID 231`):**
   - Henning skriver og/eller redigerer personligt begynderguiden *How to Paint Your First Miniature* med egne erfaringer og menneskeskabte fotos/trin (aldrig AI-genereret 40K-tekst eller -billeder jf. Games Workshops retningslinjer for fan-indhold).
   - Agenten bistår udelukkende med teknisk HTML/Gutenberg-opsætning, WebP-optimering af Hennings billeder, `Article` + `HowTo` + `FAQPage` JSON-LD, Rank Math-metadata (`meta-updates/post-231.json`), GW non-affiliation disclaimer, kontrol af at udstyrstabellen kun nævner generiske/tredjepartsmærker, aktiv AdSense-ekskludering (`_warpstorm_disable_ads = "1"`) samt genaktivering af interne links til guiden fra begynder-serien (`ID 19–23`) og `/start-here/` (`ID 212`).
2. **`CONT-02` (Egne digitale produkter & print-on-demand til Warpstorms originale univers):**
   - Koncept, produktspecifikation, repo-struktur og ekstern salgsopsætning via **Gumroad** eller **Payhip** (uden WooCommerce) for originale, 100 % GW-IP-frie digitale PDF-malerguider/farveskemaer og POD-motiver knyttet til Warpstorms tre egne fraktioner: *Industrial Zealots*, *Void Nomads* og *Corrupt Cults*.

</domain>

<decisions>
## Implementation Decisions

### Menneskeligt forfatterskab og streng 40K IP-/annoncebeskyttelse på `ID 231` (`CONT-01`)
- **D-01:** Brødtekst, maletrin og eventuelle modelfotos til *How to Paint Your First Miniature* (`ID 231`) skal leveres eller gennemredigeres menneskeligt af Henning (`.planning/REQUIREMENTS.md`: *"AI-genererede artikler/billeder til 40K fan-indhold: Uden for Scope"*). Agenten må aldrig autogenerere 40K-fanfiktion eller udgive AI-billeder af GW-figurer.
- **D-02:** Kanonisk slug fastlægges før publicering (fx `/how-to-paint-your-first-miniature/` på `ID 231`). Bemærk at `tools/verify.py` linje 305 pt. blokerer døde links til `/how-to-paint-first-miniature/`; først når `ID 231` faktisk er publiceret live (`HTTP 200`), opdateres `tools/verify.py` og de relevante interne links fra begynder-guiderne (`ID 19–23`) og `/start-here/` (`ID 212`) til den eksakte live-slug, så der aldrig opstår 404-links i mellemperioden.
- **D-03:** Ligesom `ID 19–23` skal `ID 231` bære `_warpstorm_disable_ads = "1"`, tydelig Games Workshop non-affiliation disclaimer og udelukkende generiske/tredjeparts maler- og penselanbefalinger (nul Citadel/GW-produktnavne).

### 100 % GW-IP-frie digitale produkter via Gumroad/Payhip uden WooCommerce (`CONT-02`)
- **D-04:** Salg sker udelukkende via en ekstern digital platform valgt af Henning (**Gumroad** eller **Payhip**), som håndterer EU-moms (VAT MOSS/OSS), betaling og fillevering — WooCommerce installeres **ikke** på `warpstorm.online`.
- **D-05:** Alle digitale PDF-malerguider, farveopskrifter og print-on-demand-designs (*Industrial Zealots*, *Void Nomads*, *Corrupt Cults*) skal bestå fuld regex-skanning mod `GW_FORBIDDEN_PATTERNS` fra `tools/verify.py`: nul GW-navne, nul 40K-fraktioner, nul akvæla-/inkvisitions-/Chaos-stjernesymboler, nul GW-regler, nul hærlister og nul STL-kopier af GW-modeller.
- **D-06:** Kommercielle CTA'er til egne PDF-produkter/POD placeres på Warpstorms **originale Lore-sider** (`/what-is-the-warpstorm/`, `/chaotic-factions/`, `/warp-travel-explained/`, `/lost-expedition-stories/`, `/the-beacons/`) og generiske **non-GW Workbench-sider** (`/wet-palette-diy/` m.fl.) — ikke som kommercielt salg oven på GW-specifikke 40K-artikler — og i overensstemmelse med EU 14-dages fortrydelsesvilkårene på `/terms-conditions/` (`ID 161`).

</decisions>

<specifics>
## Specific Ideas

- **Første MVP-produktpakke (Gumroad/Payhip):** En kompakt, printvenlig PDF-farveskemaguide (*Warpstorm Faction Paint Schemes Vol. 1: Industrial Zealots, Void Nomads & Corrupt Cults*) med generiske farveækvivalenter (pigmentnavne / ikke-GW hobbyfarver), vådpalet-blandingsforhold (koblet naturligt til `/wet-palette-diy/`) og forvitringsopskrifter.

</specifics>

<canonical_refs>
## Canonical References

### Roadmap, Krav & IP-regler
- `AGENTS.md` — Games Workshop IP-regler (pkt. 1–4)
- `docs/ROADMAP.md` — Næste-opgave #4 (*How to Paint Your First Miniature* `ID 231`) samt *Senere* (PDF-malerguider til Industrial Zealots, Void Nomads og Corrupt Cults via Gumroad/Payhip + POD) og *Bevidst fravalgt* (ingen WooCommerce, ingen GW-regler/hærlister/STL)
- `.planning/REQUIREMENTS.md` — `CONT-01`, `CONT-02` og *Uden for Scope*
- `articles/00-status.md` — Status for `ID 231` og øvrige artikler
- `.planning/phases/01-live-baseline-og-drift/01-01-SUMMARY.md` — Baseline for kladde `ID 231` (370 ord) og `/terms-conditions/` (`ID 161`, EU 14-dages fortrydelsesnote)
- `deploy/RUNBOOK.md` — Kirurgisk deploy, backup og W3TC cache-flush

### Kode & Verifikation
- `tools/verify.py` — `GW_FORBIDDEN_PATTERNS`, dødt-link-værn for `/how-to-paint-first-miniature/`, JSON-LD, ordtals- og WebP-kontroller

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tools/verify.py` (`GW_FORBIDDEN_PATTERNS`): Kan genbruges direkte til maskinel IP-kontrol af al produkttekst, landings-/CTA-blokke og PDF-manuskripter i Markdown før eksport til Gumroad/Payhip.
- `/terms-conditions/` (`ID 161`): Indeholder allerede engelsksprogede handels- og ansvarsvilkår inkl. EU 14-dages fortrydelsesnote (verificeret i Phase 1-auditten).

### Integration Points
- Afhænger af Fase 5 (`05-01-PLAN.md`), hvor alle 17 kladder (inkl. `ID 231`) er auditeret og hvor Bølge 6 Lore/Workbench-artiklerne (`the-beacons` og `wet-palette-diy`) er live som naturlige indgangssider for Warpstorms eget univers.

</code_context>

<deferred>
## Deferred Ideas

- `OPS-01` (Command Center-integration for `warpstorm.online`) og `CLEAN-01` (arkivering af gamle `payloads/`-mapper) hører til v2 efter v1.4.0-milepælen.

</deferred>

---

*Phase: 06-menneskeskabt-guide-og-digitale-produkter*
*Context gathered: 2026-12-10*
