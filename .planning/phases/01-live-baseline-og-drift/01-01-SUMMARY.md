---
phase: 01-live-baseline-og-drift
plan: 01
subsystem: audit
tags:
  - wordpress
  - novamira
  - drift-audit
  - release1-preflight
provides:
  - Komplet read-only live-baseline af https://warpstorm.online (20 publicerede posts, 17 kladder, 10 sider, 23 plugins + 2 drop-ins)
  - Eksakt indholds- og hash-sammenligning mellem live WordPress og repo (inkl. Bølge 5 html/ og html-v2/ fra dd653d7 samt payloads-final/)
  - Verificeret preflight for alle 8 Workbench find-blokke i deploy/release1-gear-sections.json (8/8 matcher nøjagtig 1 gang)
affects:
  - Phase 2 (ejer-afhængig affiliate-opsætning / AdSense-only afklaring)
  - Phase 3 (Release 1 Workbench-udrulning)
  - Phase 4 (GDPR & Contact-side)
  - Phase 5 (Begynder-posts repo-synkronisering)
tech-stack:
  added: []
  patterns:
    - Read-only WordPress-inspektion via Novamira Abilities (royal-mcp/*, rank-math/*, core/*)
    - Lokal SHA-256 og substring-verifikation mod release1-gear-sections.json + tools/verify.py
key-files:
  created:
    - .planning/phases/01-live-baseline-og-drift/01-01-PLAN.md
    - .planning/phases/01-live-baseline-og-drift/01-01-SUMMARY.md
    - .planning/phases/01-live-baseline-og-drift/01-VERIFICATION.md
  modified:
    - .planning/ROADMAP.md
    - .planning/STATE.md
    - .planning/REQUIREMENTS.md
key-decisions:
  - "Alle 8 Workbench-posts (ID 43-46, 48-49, 51-52) matcher fortsat release1-gear-sections.json præcis 1 gang på live trods redigeringerne 19/11."
  - "PR #4 (dd653d7) landede på origin/main med Bølge 5 (AdSense-only html/html-v2, 24 WebP, tools/verify.py, fjernet warpstorm/-spejl), men er endnu ikke deployet live."
  - "Privacy Policy (ID 15) ligger allerede på /privacy-policy/ på live; Contact (ID 13) mangler derimod fortsat formular/e-mail."
  - "Live indeholder 3 udokumenterede publicerede posts (ID 215-217 fra 28/11) og 17 tynde kladder (ID 231-257 fra 09/12), som kræver menneskelig revision og IP-kontrol før Phase 5/6."
duration: 18min
completed: 2026-12-10
status: complete
---

# Phase 1: Live Baseline og Begynder-post Drift-audit Summary

**Komplet read-only live-audit af `https://warpstorm.online` bekræfter `8/8` grønne drift-tjek på Release 1 Workbench-blokkene, afdækker fuld live-vs-repo-drift (inkl. PR #4 `dd653d7` Bølge 5-opdateringerne, som endnu ikke er deployet live) og afslører 3 nye publicerede poster (`ID 215–217`) samt 17 tynde kladder (`ID 231–257`).**

## Performance

- **Varighed:** ~18 min (inkl. rebase og verifikation mod `origin/main` `dd653d7`)
- **Opgaver fuldført:** 2 af 2
- **Live mutationer udført:** 0 (100 % read-only Abilities)

## Live Miljø & Plugins (Baseline 2026-12-10)

- **Site & Runtime:** `https://warpstorm.online` · WordPress `7.2` · PHP `8.5.13` · MySQL `8.4.13-13` · Simply.com / Apache (`01-ext-simply` aktiv) · `en_US` · `Europe/Copenhagen` · permalinks `/%postname%/`.
- **Tema & Navigation:** `Extendable` `2.2.3` (block-tema, intet child-tema). Klassiske menuer (`wp-get-menus`): `[]` (styres via Site Editor).
- **Kerne-plugins aktive:** `Novamira 2.0.2` (AI Approvals **ON**), `Royal MCP 2.0.4`, `Steamgears Autopilot 7.115.0`, `Rank Math SEO 1.0.284`, `Site Kit by Google 1.193.0`, `Meow Analytics 1.3.2`, `W3 Total Cache 2.11.1` (+ `advanced-cache.php` & `object-cache.php`), `Imagify 2.3.5`, `Really Simple Security 9.8.5`, `WPCode Lite 2.4.3`, `Ads.txt Manager 1.4.7`, `AI 1.6.0`, `AI Engine 3.9.9`.
- **Manglende plugins / moduler på live:**
  - `Redirection` er **ikke** installeret, og Rank Math `redirections`-modulet er `false` (`rank-math/get-redirections` kaster HTTP 500 PHP `TypeError`).
  - Intet cookie-samtykke-plugin (Complianz, CookieYes eller Cookie Notice) er installeret, selvom GA4 kører live.
  - Repo-pakkerne fra `dd653d7` (`adsense/warpstorm-adsense.zip` v1.4.0 og `deploy/plugin/warpstorm-setup.zip` v2.1.0) er ikke uploadet til live.
- **Mediebibliotek:** 12 ældre JPG-billeder (`ID 163–174`, `IMAGE-01` til `IMAGE-12`) på live under `/wp-content/uploads/2026/11/` med udfyldte alt-tekster. De 24 nye WebP-billeder i `images/` fra `dd653d7` er endnu ikke uploadet til live.

## Drift-analyse: 20 Publicerede Posts (Live vs. Repo inkl. PR #4 `dd653d7`)

| ID | Live Slug | Live Bytes / Ord | Live SHA-256 (12) / WP-hash | Repo `html/` / `html-v2/` (`dd653d7`) | `featured_media` | `/go/` | Release 1 `find` | Drift-status |
|---|---|---|---|---|---|---|---|---|
| 19 | `best-warhammer-40k-army-for-beginners` | 9.457 B / 1.123 ord | `f6629ccd66aa` (`0cd81240c273`) | `html/` 13.487 B / 1.102 ord (WebP + JSON-LD) | `163` | 0 | — | **Høj drift** (live har `<!-- wp:html -->`, `grim-*`, JPG; repo har WebP + JSON-LD + `dd653d7`-opdatering) |
| 20 | `how-to-start-warhammer-40k` | 8.238 B / 1.041 ord | `12c4be8daa22` (`95a6f7b02515`) | `html/` 11.958 B / 1.023 ord (WebP + JSON-LD) | `167` | 0 | — | **Høj drift** (live rettet 16/11 & 19/11; repo opdateret i `dd653d7`) |
| 21 | `best-warhammer-40k-starter-set` | 6.689 B / 869 ord | `847e4f44ffcf` (`2e38276d720c`) | `html/` 10.538 B / 908 ord (WebP + JSON-LD) | `170` | 0 | — | **Høj drift** (live har `#compare`-CTA og ingen inline-billeder; repo har WebP + JSON-LD) |
| 22 | `space-marines-beginner-army-guide` | 7.045 B / 844 ord | `b3b3562db32f` (`35ce83bd117b`) | `html/` 10.953 B / 867 ord (WebP + JSON-LD) | `171` | 0 | — | **Høj drift** (live har `grim-*` og JPG; repo opdateret i `dd653d7`) |
| 23 | `necrons-beginner-army-guide` | 6.984 B / 857 ord | `fdcef860a4c6` (`b9a42c895cbb`) | `html/` 10.885 B / 875 ord (WebP + JSON-LD) | `173` | 0 | — | **Høj drift** (live har `grim-*` og JPG; repo opdateret i `dd653d7`) |
| 43 | `easy-weathering-techniques` | 4.743 B / 607 ord | `849b8273d835` (`11fa790fa22c`) | `html-v2/` 18.233 B / 1.463 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet med HowTo/FAQ JSON-LD i `dd653d7`) |
| 44 | `3d-printed-terrain` | 5.910 B / 665 ord | `13bffff56c8a` (`187912c3a5b1`) | `html-v2/` 18.798 B / 1.542 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet i `dd653d7`) |
| 45 | `airbrush-for-beginners` | 5.617 B / 687 ord | `a25f7a02eabe` (`d752919faf61`) | `html-v2/` 20.800 B / 1.617 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet i `dd653d7`) |
| 46 | `best-hobby-tools` | 5.333 B / 679 ord | `2e1ba0557d9e` (`5f9679f4ff0d`) | `html-v2/` 18.837 B / 1.545 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet i `dd653d7`) |
| 47 | `chaotic-factions` | 4.490 B / 485 ord | `d30597543cb2` (`61e990aeb5ae`) | `html-v2/` 12.664 B / 1.087 ord | `0` | 0 | — | **Moderat/høj drift** (live ændret 27/11; repo udvidet i `dd653d7`) |
| 48 | `glowing-plasma-effects` | 5.639 B / 750 ord | `e20b65235bff` (`0ceb79ddc6d9`) | `html-v2/` 20.232 B / 1.574 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet i `dd653d7`) |
| 49 | `kitbashing-guide` | 5.350 B / 622 ord | `c966f7e798e7` (`768577079270`) | `html-v2/` 21.305 B / 1.674 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo rettet + udvidet i `dd653d7`) |
| 50 | `lost-expedition-stories` | 4.915 B / 627 ord | `f8793b3df237` (`fb8d43247f3f`) | `html-v2/` 13.570 B / 1.298 ord | `0` | 0 | — | **Moderat/høj drift** (live ændret 27/11; repo udvidet i `dd653d7`) |
| 51 | `object-source-lighting` | 5.625 B / 698 ord | `31980870dd93` (`a65f5f5fa43a`) | `html-v2/` 19.631 B / 1.540 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet i `dd653d7`) |
| 52 | `rust-and-battle-damage` | 5.085 B / 641 ord | `83eaae1df939` (`cd4bc7d2c120`) | `html-v2/` 19.135 B / 1.481 ord | `0` | 0 | **1 match** ✓ | **Moderat/høj drift** (live er kort 19/11-udgave; repo udvidet i `dd653d7`) |
| 53 | `warp-travel-explained` | 3.583 B / 452 ord | `3c2e9e00e3f1` (`99a0b21a2f16`) | `html-v2/` 12.551 B / 1.126 ord | `0` | 0 | — | **Moderat/høj drift** (live ændret 27/11; repo udvidet i `dd653d7`) |
| 54 | `what-is-the-warpstorm` | 3.991 B / 537 ord | `4a4140f7a272` (`7df19b4723fd`) | `html-v2/` 12.157 B / 1.095 ord | `0` | 0 | — | **Moderat/høj drift** (live ændret 27/11; repo udvidet i `dd653d7`) |
| 215 | `how-to-magnetize-warhammer-models` | 8.470 B / 1.300 ord | `8e70b76a9f99` (`9db498e1b5f3`) | **Ikke i repo** | `0` | 0 | — | **Udokumenteret live-post** (28/11); har tom affiliate-disclosure, mangler GW-trademark-footer |
| 216 | `how-to-base-miniatures` | 7.001 B / 1.040 ord | `e791132d436a` (`73c13c80dc34`) | **Ikke i repo** | `0` | 0 | — | **Udokumenteret live-post** (28/11); har tom affiliate-disclosure, mangler GW-footer |
| 217 | `how-to-strip-paint-from-miniatures` | 6.357 B / 887 ord | `24e8d57a960f` (`95176de44d95`) | **Ikke i repo** | `0` | 0 | — | **Udokumenteret live-post** (28/11); har tom affiliate-disclosure, mangler GW-footer |

### Nøglevurdering af posts, kladder & PR #4 (`dd653d7`)
- **Release 1 Preflight er 100 % GRØN på live-indholdet:** Alle 8 `find`-strenge i `deploy/release1-gear-sections.json` matcher **præcis 1 gang** i live `post_content` (trods ændringerne 19/11).
- **Strategisk spørgsmål rejst efter PR #4 (`dd653d7`):** PR #4 skiftede repoets `docs/ROADMAP.md` og `html/`/`html-v2/` til **AdSense-only på ikke-40K-indhold** (beslutning 29/11) og fjernede `/go/`-links lokalt, mens live stadig har det gamle indhold og `release1-gear-sections.json` stadig matcher live `8/8`. Ejeren bør i Phase 2 bekræfte endeligt valg mellem Affiliate-sporet (Fase 2–3) og PR #4's Bølge 5 AdSense-only-udrulning.
- **17 Draft-posts (`ID 231–235, 241–245, 251–257`, oprettet 2026-12-09):** Korte kladder på `211–370` ord (`1.565–2.966 B`), `featured_media: 0`, svarende til titlerne i `articles/00-status.md` "Resterende planlagte artikler" (herunder `ID 231` *How to Paint Your First Miniature: A Step-by-Step Beginner Guide*, `370 ord`). Må ikke udgives uredigeret pga. reglen om menneskeskabt 40K fan-indhold.
- **Kvalitets-scanning:** `0` forekomster på alle 20 publicerede posts af *Grimdark Builds*, `juno.page`, `PLACEHOLDER`, `/shop/`, `YOUR-AMAZON-TAG` eller private e-mailadresser.

## Audit af 10 Live Sider (`wp-get-pages`, `status: any`)

| ID | Live Slug | Titel | Bytes / Ord | Ændret (UTC) | Status & Fund |
|---|---|---|---|---|---|
| 13 | `contact` | `Contact` | 252 B / 40 ord | `2026-11-16T03:58:33Z` | Pladsholder-e-mail fjernet, men **ingen formular eller offentlig e-mail** endnu ("A contact form is on its way..."). |
| 14 | `about` | `About` | 733 B / 91 ord | `2026-10-25T12:35:53Z` | Publiceret, henviser til `/affiliate-disclosure/` og `/contact/`. |
| 15 | `privacy-policy` | `Privacy Policy` | 1.756 B / 259 ord | `2026-11-28T10:51:42Z` | **Slug allerede rettet til `/privacy-policy/`**. Henviser til `/contact/`, GA4 og GDPR-rettigheder. |
| 16 | `affiliate-disclosure` | `Affiliate Disclosure` | 658 B / 94 ord | `2026-10-25T12:29:51Z` | Publiceret med GW-disclaimer. |
| 17 | `latest` | `Latest Guides` | 1.384 B / 97 ord | `2026-11-27T14:23:41Z` | Indeholder stadig gammel `<h1>Start Here</h1>`-HTML, selvom `/start-here/` (`ID 212`) nu findes separat. |
| 18 | `(home)` | `Home` | 1.385 B / 101 ord | `2026-11-27T14:23:48Z` | Statisk forside med `.grim-hero`, 4 `.sg-stations` og GW-disclaimer. |
| 78 | `workbench` | `Workbench Hub` | 707 B / 45 ord | `2026-11-27T14:23:40Z` | Linker de 8 oprindelige Workbench-guider; mangler `ID 215–217`. |
| 79 | `lore` | `Lore Hub` | 514 B / 46 ord | `2026-11-27T14:23:39Z` | Linker de 4 Lore-artikler + original-univers disclaimer. |
| 161 | `terms-conditions` | `Terms & Conditions` | 1.464 B / 208 ord | `2026-11-16T03:56:18Z` | Komplet engelsk handels-/ansvarsside med EU 14-dages fortrydelsesnote. |
| 212 | `start-here` | `Start Here` | 1.516 B / 111 ord | `2026-11-20T09:24:54Z` | Publiceret onboarding-hub. *(1 ekstra side findes i papirkurven).* |

## Beslutninger og Afvigelser

- **Ingen kode-/indholdsmutationer udført:** Alt arbejde overholdt 100 % read-only-reglen.
- **Rebase på PR #4 (`dd653d7`):** Repoets Bølge 5-forbedringer (`tools/verify.py`, 24 WebP, `adsense` v1.4.0, `warpstorm-setup` v2.1.0, fjernet `warpstorm/`-spejl) er indarbejdet i kodebasekortet uden at røre filer uden for `.planning/`.
- **Opdateret roadmap-virkelighed:** `docs/ROADMAP.md` pkt. 4/5's note om `privacy-slug` er allerede løst på live (`ID 15` = `/privacy-policy/`), mens `Contact` (`ID 13`), cookie-samtykke, monetiseringsafklaring og `ID 215–217` / `ID 231–257` håndteres i Phase 2–6.

## Klar til næste fase (Next Phase Readiness)

- **Phase 2 (`[owner]`) er blokerende for Phase 3:** Ejer (Henning) skal endeligt bekræfte monetiseringsspor (Affiliate-konti + `docs/affiliate-links.csv` vs. PR #4 Bølge 5 AdSense-only) før indholds-/plugin-udrulning i Phase 3.
- **Phase 4 er teknisk klar til planlægning/forberedelse sideløbende:** Cookie-samtykke-valg (`warpstorm_adsense_consent_ready` + GA4) og WPForms/kontaktløsning på `/contact/` afhænger ikke af affiliate-kontiene.
