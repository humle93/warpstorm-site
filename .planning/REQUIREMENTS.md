# REQUIREMENTS — warpstorm-site

Status: open / met / dropped. »Roadmap #n« henviser til tabellen *Næste* i `docs/ROADMAP.md`.

## Indtægt

- REQ-1 Affiliate-konti (Amazon Associates, Wayland Games; Awin valgfrit) og rigtige `affiliate_url` i CSV'en (roadmap #1). **open, ejer** — 34 af 34 rækker bærer stadig `YOUR-AMAZON-TAG` (01-12-2026)
- REQ-2 Release 1: Redirection aktivt, 34 redirects (307) og otte kirurgiske gear-sektioner live (roadmap #2). **open** — Redirection-pluginnet er **ikke aktivt** (Warp-MCP 01-12-2026)
- REQ-3 Gear-tabeller i begynder-posts uden GW-produktnavne (roadmap #6). **open**

## Jura

- REQ-4 Cookie-samtykke før GA4 (roadmap #3). **open** — GDPR-krav
- REQ-5 Offentlig kontaktmulighed (roadmap #4). **open, ejer**
- REQ-6 Privacy-slug `privacy-policy`, menu i Site Editor (roadmap #5). **open, ejer**

## Indhold

- REQ-7 Repoet indeholder kilden til alt publiceret indhold. **open** — live har 20 posts; repoet har 17. Post 215–217 (magnetize, basing, strip paint; 28-11) findes kun i WordPress
- REQ-8 Udvalgte billeder på alle posts (roadmap #8). **open** — 15 af 20 publicerede posts har intet udvalgt billede (de 12 Workbench/Lore + 215–217)
- REQ-9 »How to Paint Your First Miniature« skrevet af ejeren (roadmap #7). **open, ejer**

## Repo-hygiejne

- REQ-10 Kun én payload-kæde (`articles-v2/` → `html-v2/` → `payloads-final/` + `deploy/`); `payloads/`, `payloads-ready/`, `deploy/payloads/`, `deploy/lib/payloads-json/` og spejlet `warpstorm/` er fjernet. **open**
- REQ-11 `articles/00-status.md` og `docs/ROADMAP.md` matcher live. **open** — status-filen er fra 25-10 og ROADMAP fra 16-11
