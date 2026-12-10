# Eksterne integrationer

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## 1. Novamira & Royal MCP (Live-styring)

- **Forbindelse:** `novamira` CLI (`@novamira/cli` 1.4.0) mod `https://warpstorm.online` via WordPress Abilities REST API (`/wp-json/wp-abilities/v1/...`).
- **Autorisation:** OAuth 2.0 `device_code` med scope `full_access`. Containeren i udviklingsmiljøet har ikke direkte HTTP-adgang til admin-handlinger uden om godkendt CLI/connector.
- **Sikkerhedskontrol (AI Approvals ON):** Novamira 2.0.2 kører med AI-godkendelser aktiveret. Alle muterende/destruktive Abilities kræver `novamira_review`-metadata og menneskelig godkendelse i *Novamira > AI Activity*. Read-only Abilities (`annotations.readonly: true`) kan køres frit til audit.
- **Tilgængelige Abilities:** 675 registrerede Abilities i alt, bl.a. `royal-mcp/*`, `rank-math/*`, `core/*`, `novamira/*` og `wpcode/*`.

## 2. SEO & Sitemap — Rank Math SEO (`1.0.284`)

Verificeret via `rank-math/get-settings`:
- **Aktive moduler:** `ai-visibility`, `content-ai`, `analytics`, `instant-indexing`, `link-counter`, `local-seo`, `rich-snippet`, `role-manager`, `seo-analysis`, `sitemap`.
- **Deaktiverede moduler:** `redirections` (`false`), `404-monitor` (`false`), `image-seo` (`false`), `link-genius` (`false`), `llms-txt` (`false`), `news-sitemap` (`false`), `podcast` (`false`), `video-sitemap` (`false`), `web-stories` (`false`), `woocommerce` (`false`).
- **Kendt fejl:** `rank-math/get-redirections` fejler med HTTP 500 (`array_map(): Argument #2 ($array) must be of type array, null given`), så længe `redirections`-modulet er deaktiveret.
- **Repo-metadata (`meta-updates/post-*.json`):** Opdateret i `dd653d7` (17 filer med rettede titler uden afklipning og 124–140 tegns beskrivelser), afventer deploy til live.

## 3. Trafikmåling, AdSense & Samtykke

- **Google Analytics 4:** Kører live via både **Site Kit by Google** (`1.193.0`) og **Meow Analytics** (`1.3.2`).
- **Google Tag Manager:** Container-ID `GTM-TJRRTLMH` er indbygget i `deploy/plugin/warpstorm-setup/warpstorm-setup.php` (`v2.1.0`, ikke uploadet på live).
- **Google AdSense (`adsense/warpstorm-adsense/` v1.4.0):** Opdateret 10/12 med ejer-bekræftet publisher-ID `ca-pub-3051998776166018` (`pub-3051998776166018`), GW-IP-ekskludering (`warpstorm_adsense_is_excluded()`), samtykke-hook (`warpstorm_adsense_consent_ready`), saneret `/ads.txt` og genpakket `adsense/warpstorm-adsense.zip`. På live er `Ads.txt Manager 1.4.7` og WPCode snippet `229` aktive indtil manuel upload af `warpstorm-adsense.zip` i `wp-admin`.
- **GDPR / Cookie-samtykke:** **Ikke integreret på live.** Hverken Complianz, CookieYes eller Cookie Notice er installeret endnu, selvom GA4 er aktivt.

## 4. Affiliate-netværk vs. AdSense-only beslutning

- **Strategisk divergens i repoet:**
  - `docs/affiliate-links.md`, `docs/affiliate-links.csv` (34 produkter med tom `affiliate_url` og `YOUR-AMAZON-TAG`) og `deploy/release1-gear-sections.json` (38 `/go/`-links til 8 Workbench-guides) forbereder Amazon Associates / Wayland Games / Element Games affiliate.
  - Samtidig dokumenterer `dd653d7` (`docs/ROADMAP.md` & `README.md`), at affiliate-konti blev fravalgt 29/11 til fordel for **AdSense-only** på ikke-40K-indhold (Workbench + Lore) og fjernede `/go/`-links fra `html-v2/`.
  - **Afventer ejerafklaring (Fase 2):** Skal produktionen følge den oprindelige Affiliate Release 1-vej (Fase 2–3) eller PR #4's AdSense-only Bølge 5-deploy (eller en kombination på Workbench)?

## 5. Medier, billedoptimering og cache

- **Imagify (`2.3.5`):** Aktiv billedkomprimering på live.
- **Live-mediebibliotek vs. repo:** På live ligger 12 ældre JPG-begynderbilleder (`ID 163–174`, `IMAGE-01..12.jpg`). I repoet (`dd653d7`) ligger nu **24 optimerede WebP-billeder** (`12` begynder-WebP + `12` generiske `images/featured/*.webp` til Workbench/Lore), som endnu ikke er uploadet på live.
- **W3 Total Cache (`2.11.1`):** Aktiv side-, objekt- og database-cache via `advanced-cache.php` og `object-cache.php`. Kræver cache-tømning efter enhver live-opdatering.

## 6. CI & Eksterne kilder

- **GitHub Actions CI (`.github/workflows/ci.yml`):** Verificerer `tools/verify.py` på alle push/PR'er.
- **Google Drive ("Warpstorm") & Printify/Gumroad/Payhip:** `drive-docs/` spejler kildetekster; salgskanaler til eget univers er planlagt til senere faser (`WooCommerce` er ikke installeret).

---
*Integrationsanalyse gennemført: 2026-12-10*
