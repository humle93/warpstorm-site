# AGENTS.md — warpstorm-site

Versionstyring for **Warpstorm**: https://warpstorm.online, en uofficiel engelsksproget
Warhammer 40K-fanside (begynderguides, Workbench-hobbyguides og et eget sci-fi-univers).
WordPress kører på Hostinger. Repoet holder artikler, deploy-payloads, planer og
design-assets — ikke WordPress-kernen selv.

Status, struktur og filoversigt: se [`README.md`](README.md). Roadmap:
[`docs/ROADMAP.md`](docs/ROADMAP.md). Status pr. post og fejl:
[`articles/00-status.md`](articles/00-status.md). Deploy: [`deploy/RUNBOOK.md`](deploy/RUNBOOK.md).

## IP-regler (ufravigelige — Games Workshop)

1. Fansiden selv (guides, lore, cosplay) er OK med tydelig disclosure og "ikke tilknyttet
   Games Workshop" på alle artikler.
2. **Shop og gear-tabeller må ALDRIG bruge Games Workshop-navne, -logoer eller -billeder** —
   kun generiske produkter og tredjepartsmærker.
3. `rel="sponsored nofollow"` på alle affiliate-links (`/go/`-stier).
4. Ingen annonceindtægt på 40K-indhold uden først at overveje GW's IP-politik (den nævner
   annonceindtægt som kommerciel brug).

## Deploy

**Ændringer går aldrig live ved at skubbe hele repoet.** Følg
[`deploy/RUNBOOK.md`](deploy/RUNBOOK.md) (deploy-plan v2: drift-tjek, backup, redirects,
canary, rollback). `v1` (`RUNBOOK-v1-grimdark.md`, `deploy.sh`) er lukket af og nægter at
køre uden `LEGACY_V1=1` — genåbn den ikke uden grund.

- `articles/` (de 5 begynderartikler) og `articles-v2/` → `html-v2/` → `payloads-final/`
  (Workbench + Lore): **md-filerne er kilden**, men det live site kan være nyere/afvige i
  småting — ændringer går live kirurgisk (find/replace pr. afsnit), ikke ved at skubbe
  hele payloads.
- `warpstorm/` er et spejl af hele repoet og skal holdes i sync eller ryddes op — opret
  ikke en tredje, uafhængig kopi.
- `adsense/` er en lille, ikke-brugt plugin — rør den ikke uden at afklare status først.

## Adgang

Live-adgang for Claude sker via Warp-connectoren (Royal MCP) og Steam/Novamira —
containerens eget netværk når ikke warpstorm.online direkte.

Sproget er dansk i dokumentation og commits, engelsk i selve sitets indhold.
