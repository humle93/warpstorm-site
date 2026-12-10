# Bekymringer, teknisk gæld og risici (Concerns)

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## 1. Strategisk & driftsmæssig afklaring efter PR #4 (`dd653d7`)

- **Monetiseringskonflikt i repositoryet (kræver ejerbekræftelse i Fase 2):**
  - `origin/main` (`dd653d7`, 10/12) ændrede `docs/ROADMAP.md`, `README.md`, `html/`, `html-v2/` og `adsense/warpstorm-adsense/` (`v1.4.0`) til **AdSense-only på ikke-40K-indhold** (jf. dokumenteret 29/11-beslutning) og fjernede `/go/`-links samt tomme affiliate-disclosures fra de 17 artikler.
  - Samtidig indeholder repoet fortsat `deploy/release1-gear-sections.json` og `docs/affiliate-links.csv` (34 produkter med tom `affiliate_url` og `YOUR-AMAZON-TAG`), og nærværende GSD-roadmap indeholder Affiliate-faserne 2, 3 og 5.
  - **Konsekvens:** Før noget monetiseringsindhold skubbes live, skal ejeren endeligt bekræfte ruten: (A) Affiliate Release 1 + Redirection, (B) AdSense-only Bølge 5 (`adsense` v1.4.0 + nye `html/`/`html-v2/`), eller (C) kombineret model.
- **Bølge 5 (`dd653d7`) er kun i repoet — IKKE live endnu:** Live-sitet (`https://warpstorm.online`) kører pr. 2026-12-10 stadig uden `warpstorm-adsense` v1.4.0, uden `warpstorm-setup` v2.1.0, uden de 24 nye WebP-billeder, uden JSON-LD fra `html/`/`html-v2/` og med de gamle Rank Math-titler og kortere artikeltekster (`452–750` ord på Workbench/Lore mod `1.087–1.674` ord i repoet).

## 2. Juridiske og compliance-mæssige blokeringer på live (Høj prioritet)

- **GDPR / Cookie-samtykke mangler på live:** `Site Kit by Google 1.193.0` og `Meow Analytics 1.3.2` sender GA4-data, mens der **ikke** er installeret noget cookie-samtykke-plugin (hverken Complianz, CookieYes eller Cookie Notice). Også `warpstorm-adsense` v1.4.0 forventer en samtykke-integration via hooket `warpstorm_adsense_consent_ready`.
- **Manglende kontaktmulighed (`Contact`, side ID 13):** Live `https://warpstorm.online/contact/` (252 B) siger stadig *"A contact form is on its way..."* uden formular eller offentlig e-mailadresse, selvom `Privacy Policy` (`ID 15`) og `Terms & Conditions` (`ID 161`) henviser til den. *(Note: privat Hotmail i legacy repo-payloads blev renset i `dd653d7`).*
- **Games Workshop IP-risiko på nyere live-indhold:**
  - De 3 udokumenterede live-posts fra 28/11 (`ID 215, 216, 217`) mangler den eksplicitte "not affiliated with or endorsed by Games Workshop"-footer (særligt `ID 215` nævner "Warhammer" i titel/slug og har en tom affiliate-disclosure øverst).
  - De 17 tynde kladder (`ID 231–257`, 211–370 ord) oprettet 09/12 på live må **ikke** udgives uden menneskelig forfatning/redigering pga. GW's krav om menneskeskabt fan-indhold.

## 3. Live-drift som repoets Bølge 5-docs endnu ikke kender

- **3 nye publicerede posts (`ID 215–217`, 28/11) og 17 kladder (`ID 231–257`, 09/12):** Hverken `README.md`, `docs/ROADMAP.md` (`dd653d7`) eller `articles/00-status.md` (`dd653d7`) registrerer disse 20 nyere poster/kladder på live, fordi PR #4 byggede på et 16/11-snapshot (17 posts).
- **Live-side status afviger fra `docs/ROADMAP.md`:**
  - `Privacy Policy` (`ID 15`) ligger **allerede** på `/privacy-policy/` på live (rettet 28/11), så det punkt i `docs/ROADMAP.md` er allerede løst.
  - `Workbench Hub` (`ID 78`) linker kun de oprindelige 8 guider og mangler `ID 215–217`.
  - `Latest Guides` (`ID 17`, `/latest/`) indeholder fortsat gammel `Start Here`-HTML, selvom `/start-here/` (`ID 212`) nu eksisterer separat.
  - Hosting-telemetri viser `01-ext-simply` (Simply.com), hvor repo-docs stadig skriver Hostinger.

## 4. Sikkerhed, medier og infrastruktur

- **Manglende featured images på live:** Kun begynder-posts (`ID 19–23`) har udvalgte billeder (`163, 167, 170, 171, 173`). Alle 8 Workbench, 4 Lore, 3 nyere posts (`215–217`) og 17 kladder har `featured_media: 0` på live (selvom 12 `images/featured/*.webp` nu ligger klar i repoet).
- **Kraftige AI/kode-plugins på produktion:** `Novamira 2.0.2` (med **AI Approvals ON**), `Steamgears Autopilot 7.115.0` og `AI Engine 3.9.9` er aktive i produktion; uautoriseret auto-publicering fra AI-plugins bør undgås.
- **Løst i PR #4 (`dd653d7`):** Det gamle `warpstorm/`-spejl, `.wp-auth-*`-filer, `sg-women*` og privat e-mail i legacy payloads er nu slettet/renset og beskyttet af `tools/verify.py` + CI.

---
*Bekymringsanalyse gennemført: 2026-12-10*
