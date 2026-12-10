# Teknologistak (Stack)

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## Oversigt og afgrænsning

Dette repository (`humle93/warpstorm-site`) indeholder **ikke** WordPress-kernen. Det fungerer som planlægnings-, artikel-, payload-, CSS-, medie- og CI-verifikationsrepository for **https://warpstorm.online**. Live-telemetrien nedenfor er verificeret read-only mod produktionssitet via `novamira --site warpstorm.online`.

## Produktionsmiljø (Live på warpstorm.online)

| Lag | Teknologi / Version | Verificeret kilde |
|---|---|---|
| **Webhosting / Server** | Simply.com · Apache (historisk omtalt som Hostinger i okt. 2026-noter) | Aktiv `01-ext-simply/01-ext-simply.php` ("Site Assistant") |
| **CMS** | WordPress `7.2` (`en_US`, `Europe/Copenhagen`, permalinks `/%postname%/`, single-site) | `core/get-environment-info`, `royal-mcp/wp-get-site-info` |
| **Runtime (PHP)** | PHP `8.5.13` (`memory_limit: 2048M`, `max_upload_size: 1 GB`, `max_execution_time: 300`, `disk_free: 97 GB`) | `royal-mcp/wp-get-site-status` |
| **Database** | MySQL `8.4.13-13` | `core/get-environment-info`, `royal-mcp/wp-get-site-status` |
| **Aktivt tema** | `Extendable` `2.2.3` (Extendify block-tema, intet child-tema) | `royal-mcp/wp-get-active-theme` |

## Aktive WordPress-plugins (Live: 23 plugins + 2 drop-ins)

Målt via `royal-mcp/wp-get-plugins`:

### AI, MCP og automatisering
- **Novamira** `2.0.2` (Dynamic.ooo) — REST-first Abilities-flade med **AI Approvals ON** (`read_mode: false`, kræver godkendelse i *Novamira > AI Activity* ved skrivende kald).
- **Royal MCP – Secure AI Connector** `2.0.4` (Royal Plugins) — eksponerer WordPress-, SEO- og plugin-Abilities.
- **Steamgears Autopilot** `7.115.0` (Steamgears.eu) — aktiv multichannel growth-autopilot.
- **AI** `1.6.0`, **AI Provider for Anthropic** `1.0.6`, **AI Provider for Google** `1.3.1` — WordPress AI Client og udbyder-connectors.
- **AI Engine** `3.9.9` og **Meow Workflow** `0.1.7` (Jordy Meow).
- **Extendify WordPress Onboarding and AI Assistant** `3.3.5` samt **Site Assistant** (`01-ext-simply` `1.0.0`).

### SEO, analyse, performance og sikkerhed
- **Rank Math SEO** `1.0.284` — aktiv til metadata, sitemap, instant indexing, local SEO og schema (Redirections-modulet er **slået fra**).
- **Site Kit by Google** `1.193.0` + **Meow Analytics** `1.3.2` — GA4-sporing.
- **W3 Total Cache** `2.11.1` + drop-ins `advanced-cache.php` og `object-cache.php`.
- **Imagify** `2.3.5` — billedkomprimering og WebP/AVIF.
- **Really Simple Security** `9.8.5` — SSL og WordPress-hardening.

### Indhold, medier, snippets og annoncer
- **WPCode Lite** `2.4.3` — kode-snippets i header/footer.
- **Ads.txt Manager** `1.4.7` — håndtering af `/ads.txt`.
- **SVG Support** `2.6.4`, **Photo Engine (WP/LR Sync)** `6.6.3`, **Meow Gallery** `5.6.3`, **Meow Lightbox** `5.6.5`, **Gallery Custom Links** `2.3.7`.

### Planlagte plugins der IKKE er installeret/aktiveret på live endnu
- **Redirection** (eller aktivering af Rank Math Redirections) til eventuelle `/go/<produkt>/`-stier (afhænger af monetiseringsbeslutning mellem Affiliate vs. AdSense-only).
- **GDPR cookie-consent-plugin** (hverken Complianz, CookieYes eller Cookie Notice er installeret på live).
- **Repo-plugins afventer upload:** `adsense/warpstorm-adsense.zip` (`v1.4.0`) og `deploy/plugin/warpstorm-setup.zip` (`v2.1.0`) findes i repoet, men er endnu ikke uploadet på live.

## Repository-værktøjer, CI og aktiver (`origin/main` `dd653d7`)

- **Python 3.12 + Pillow**:
  - `tools/verify.py` — lokal og CI-testpakke (PHP lint, sikkerheds-/e-mail-tjek, 17 artiklers HTML/JSON-LD, 17 SEO-meta, 24 WebP-billeder og ZIP-paritet).
  - `tools/generate_images.py` — konverterer begynder-JPG'er til WebP og genererer 12 generiske non-GW featured WebP-billeder (`1200×675`).
  - `deploy/tools/md2html.py` — konverterer Markdown-artikler til WordPress-klar HTML med `Article`, `FAQPage` og `HowTo` JSON-LD samt WebP-billeder.
  - `deploy/tools/mkzip.py` — pakker `deploy/plugin/warpstorm-setup/` og `adsense/warpstorm-adsense/` til `.zip` med paritetskontrol.
  - `deploy/tools/ghbody.py`, `deploy/tools/patch.sh.py` — historiske hjælpescripts.
- **GitHub Actions CI:** `.github/workflows/ci.yml` kører `python3 tools/verify.py` med Python 3.12 + PHP 8.3 på alle `push` og `pull_request`.
- **POSIX Shell / Bash:** `deploy/deploy.sh` — legacy Grimdark v1-deployscript (`curl` + `jq`); spærret af `LEGACY_V1=1`-vagt (`exit 2`).
- **CSS / Designsystem:** `deploy/css/dark-industrial.css` (opdateret i `dd653d7` med system-sans brødtekst, understregede links, `:focus-visible`, `reduced-motion`, mobilmenu-sikrede selektorer; synkroniseret til `deploy/plugin/warpstorm-setup/dark-industrial.css`) samt historiske `grimdark-v1.css` og `grimdark-v1.1.css`.
- **WordPress-plugins i repoet (klar til deploy):**
  - `adsense/warpstorm-adsense/` (`v1.4.0`) — GW-sikret AdSense (`warpstorm_adsense_is_excluded()` blokerer 40K-kategorier/tags + `_warpstorm_disable_ads`, `warpstorm_adsense_consent_ready` hook, saneret `/ads.txt`).
  - `deploy/plugin/warpstorm-setup/` (`v2.1.0`) — permalinks, statisk forside, Dark Industrial CSS v2.1 og GTM `GTM-TJRRTLMH`.

---
*Stack-analyse gennemført: 2026-12-10*
