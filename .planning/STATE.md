---
gsd_state_version: "1.0"
milestone: v1.4.0
current_phase: "04"
current_phase_name: "GDPR, Sitemap-oprydning, Billeder og AdSense-afslag"
current_plan: "04-01"
status: human_needed
stopped_at: "2027-01-01 live-scan: 119 posts, 40K-guide annoncefri (adsbygoogle_loaded=False), /privacy-policy-2/ -> 301, /contact/ OK, Complianz blocking aktiv; Phase 4 fokuserer nu på #953/#964/#1049 billeder, /category/uncategorized/ i sitemap og AdSense-afslag (17./27. dec.). Phase 6 er sat Deferred (v2.0)."
last_updated: "2027-01-01T23:25:00.000Z"
last_activity: "2027-01-01"
last_activity_desc: "Live-scan 2027-01-01 indarbejdet; merge-konflikt løst i docs/ROADMAP.md; Phase 6 sat Deferred (v2.0)"
state_head: f086091
progress:
  total_phases: 6
  completed_phases: 2
  total_plans: 7
  completed_plans: 3
  percent: 43
---

# Projektstatus (Project State)

## Project Reference

Se: `.planning/PROJECT.md` · `.planning/ROADMAP.md` · `docs/ROADMAP.md`

**Core value:** Praktiske, IP-sikre Warhammer 40K-begynderguides, hobbyvejledninger og originalt Warpstorm sci-fi-indhold på engelsk, finansieret via GW-sikker Google AdSense (`ca-pub-3051998776166018`) på ikke-40K-indhold — uden at bryde GW's IP.
**Current focus:** **Phase 4 (`04-01-PLAN.md`)** — luk de 3 billedløse indlæg fra `2027-01-01` (`#953`, `#964`, `#1049`), fjern `/category/uncategorized/` fra Rank Math `category-sitemap.xml`, verificér samtykkeadfærd og aflæs AdSense-afslagsgrund (17./27. dec.) + billedrettigheder.

## Current Position

Phase: 04 of 6 (GDPR, Sitemap-oprydning, Billeder og AdSense-afslag)
Plan: Phase 1–2 complete (Phase 2 `02-VERIFICATION.md` genopfrisket efter `docs/ROADMAP.md`-rettelse); Phase 3's kernekrav bekræftet live 2027-01-01 (40K annoncefri, WPCode 229 slukket, `/privacy-policy-2/` 301, `/contact/` OK); Phase 4 er næste aktive plan; Phase 5 er planlagt; **Phase 6 er Deferred (v2.0)**.
Status: In progress (`human_needed` — live-rettelser og AdSense Policy Center kræver ejer)
Last activity: 2027-01-01 — Live-scan bekræftede `119` posts, `14` sider, `20` kategorier.

Progress: [████░░░░░░] 43%
Grundlag: 3 af 7 GSD-planer har summary (`01-01`, `02-01`, `03-01`) = 43 %

## Live-verificeret 1. januar 2027

- **OK live:** `HTTP 200` på `/`, `/robots.txt`, `/sitemap_index.xml`, `/ads.txt` (`pub-3051998776166018`), `/llms.txt`, `/.well-known/security.txt` (`contact@warpstorm.online`), `/contact/` (formular/mail OK).
- **40K-beskyttelse & redirects:** `/best-warhammer-40k-army-for-beginners/` har `adsbygoogle_loaded=False`; `/privacy-policy-2/` viderestiller `301` → `/privacy-policy/`. Complianz blocking aktiv (`cmplz_blocking=True`). `REST users` = `401`.
- **Indholdsmængde:** `119` publicerede posts (`0` < 300 ord i de første 100), `14` sider.
- **Note om `/go/`-links:** Det nyeste indlæg (`#953`) har `/go/`-links (`/go/drybrush-set/`, `/go/hobby-clippers/`, `/go/mini-primer/`). Kontrollér i Phase 4/5 at alle `/go/`-mål følger gældende IP- og reklamepolitik.

## Pending Todos (kun det, der reelt mangler)

- **Phase 4 (`04-01-PLAN.md`):**
  1. Sæt `featured_media` på de 3 billedløse posts fra `2027-01-01`: `#953` (`wet-palette-guide-miniatures`), `#964` (`streaking-grime-alternative`) og `#1049` (`grim-or-grime`).
  2. Udeluk `/category/uncategorized/` (`noindex`) fra Rank Math `category-sitemap.xml`.
  3. Aflæs Googles nøjagtige AdSense-afslagsgrund (17./27. dec.) og gennemgå billedrettigheder før genindsendelse.
  4. Verificér at Complianz styrer både AdSense/Site Kit og GA4 korrekt ved afvis/accept/tilbagetrækning.
- **Phase 5 (`05-01-PLAN.md`):**
  1. Udrul `deploy/css/h1-contrast-fix.css` kirurgisk efter `deploy/RUNBOOK.md` (canary + rollback).
  2. Gennemgå åbne kladder inkl. Prio 1 (`magnetic vs foam cases`, 26/12) og hub-links til Bølge 6 (`ID 233`/`235`).
- **Phase 6 (`DEFERRED — v2.0`):**
  - *How to Paint Your First Miniature* (`ID 231`) samt PDF/POD-kataloget udskydes til efter Phase 4–5.

## Blockers / Concerns

1. `3` live-posts fra `2027-01-01` mangler `featured_media` (`#953`, `#964`, `#1049`).
2. `/category/uncategorized/` (`noindex`) ligger i `category-sitemap.xml`.
3. AdSense-afslag (17./27. dec.) kræver ejerens opslag i Politikcenter/Websites + billedrettighedstjek.

## Session Continuity

Last session: 2027-01-01T23:25:00Z
Stopped at: Live-scan 2027-01-01 indarbejdet, merge-konflikt i `docs/ROADMAP.md` løst, Phase 6 sat Deferred (v2.0). Rækkefølge: nr. 4 i `command-center/.planning/PORTFOLIO-GSD-ORDER.md`.
Resume file: .planning/phases/04-gdpr-cmp-og-kontaktside/04-01-PLAN.md
