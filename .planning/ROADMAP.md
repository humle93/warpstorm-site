# ROADMAP — warpstorm-site (GSD)

Skrevet 01-12-2026. Ordnet efter forventet værdi.

## Milepæl M1 — Første indtægt

| # | Fase | Mål | Færdig når | Hvem |
| --- | --- | --- | --- | --- |
| 01 | `repo-sandhed` | Repoet og status-filerne matcher live: post 215–217 trukket ned, `00-status.md` og ROADMAP opdateret. | Hver publiceret post har en md-kilde; tal i ROADMAP = `wp_count_posts` | Agent (Warp-MCP, kun læsning) |
| 02 | `affiliate-konti` | Konti oprettet og CSV udfyldt (REQ-1). | 0 rækker med `YOUR-AMAZON-TAG` | Ejer |
| 03 | `release-1` | Redirection aktiveret, redirects og gear-sektioner live efter RUNBOOK v2 (REQ-2). | Hver `/go/` → 307 til rigtig URL; `wp_verify_rendered_page` på de otte posts; canary og rollback dokumenteret | Agent efter fase 02 |
| 04 | `samtykke-og-kontakt` | Cookie-banner før GA4 og en kontaktside (REQ-4, REQ-5). | GA4 indlæses ikke før samtykke; kontaktsiden er live | Ejer vælger, agent sætter op |

## Milepæl M2 — Indhold, der kan findes

| # | Fase | Mål | Færdig når | Hvem |
| --- | --- | --- | --- | --- |
| 05 | `begynder-gear` | Gear-tabeller i begynder-posts (REQ-3). | Tabeller live, ingen GW-navne, `rel` verificeret | Agent |
| 06 | `billeder` | Udvalgte billeder på alle posts (REQ-8). | `featured_media` ≠ 0 på alle publicerede posts | Ejer leverer egne fotos |
| 07 | `forste-miniature` | Ejerskrevet artikel om første miniature (REQ-9). | Publiceret og linket fra de to artikler, der nævner emnet | Ejer skriver, agent redigerer |

## Milepæl M3 — Oprydning

| # | Fase | Mål | Færdig når |
| --- | --- | --- | --- |
| 08 | `repo-oprydning` | Én payload-kæde (REQ-10). | De forældede mapper er slettet i én commit; RUNBOOK peger kun på det der er tilbage |

## Værdirangering (01-12-2026)

| Rang | Punkt | Hvorfor |
| --- | --- | --- |
| 1 | Affiliate-konti + release 1 | Al indtægt hænger på dem, og 180-dages-uret starter først ved release 1. |
| 2 | Repo-sandhed | Live er tre posts foran repoet; kirurgiske deploys forudsætter at kilden er rigtig. |
| 3 | Samtykke | GA4 kører uden banner i EU — et juridisk krav, ikke en senere-ting. |
