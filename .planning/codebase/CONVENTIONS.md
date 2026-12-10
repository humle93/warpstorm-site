# Konventioner og regler (Conventions)

**Analysedato:** 2026-12-10 (opdateret efter PR #4 `dd653d7`)

## 1. Sproglige konventioner

- **Dokumentation, planlægning og commits:** Altid **dansk** (tekniske termer, live post-titler, slugs og kodeidentifikatorer må stå på engelsk ved citat).
- **Live website-indhold (`https://warpstorm.online`):** Altid **engelsk (`en_US`)**. Kør aldrig legacy-scripts (`deploy/deploy.sh`), der sætter `da_DK` eller danske kategorier.

## 2. Juridiske og IP-mæssige regler (Games Workshop — ufravigelige)

1. **Tydelig fan-disclaimer:** Alle Warhammer-begynderguider og Workbench-guider skal bære tydelig non-affiliation disclaimer ("not affiliated with or endorsed by Games Workshop"); Lore-artikler bærer original-univers-disclaimer.
2. **Ingen Games Workshop-navne, -logoer eller -billeder i udstyrstabeller eller shop:** Kun generiske produkter og tredjepartsmærker (Vallejo, AK Interactive, The Army Painter, Iwata, Winsor & Newton, Bambu Lab, Tamiya m.fl.). Billeder i `images/featured/*.webp` er ligeledes 100 % non-GW og uden tekst.
3. **Menneskeskabt fan-indhold:** Nyt 40K-fanindhold (artikler og billeder) må ikke udgives som ren AI-genereret tekst/AI-billeder pga. GW's fan-politik.
4. **GW-sikret AdSense-ekskludering:** `adsense/warpstorm-adsense/warpstorm-adsense.php` (`v1.4.0`) blokerer AdSense-scripts på alle 40K-kategorier, -tags, slugs og posts med `_warpstorm_disable_ads`, samt afventer `warpstorm_adsense_consent_ready`.

## 3. HTML-, SEO- og Link-konventioner (håndhævet af `tools/verify.py`)

- **Ingen duplikeret `<h1>` i brødtekst:** Temaet `Extendable` renderer post-titlen som `<h1>`.
- **Ingen synlige meta-linjer eller tomme affiliate-disclosures:** Ingen `Primary keyword:`, `URL: /...` eller tomme "affiliate links"-bokse uden reelle partnerlinks (tjekkes af `tools/verify.py`).
- **Struktureret data & WebP:** Artikler genereret af `deploy/tools/md2html.py` indeholder gyldig `<script type="application/ld+json">` (`Article` + `FAQPage`, samt `HowTo` på Workbench) og `<img>` med `width`, `height`, `loading="lazy"` og `decoding="async"`.
- **Eventuelle affiliate-links (hvis aktiveret):** Skulle `/go/<produkt>/` tages i brug, kræves `rel="sponsored nofollow noopener"`, `target="_blank"`, ingen faste priser i brødtekst og aktiv HTTP `307`-redirect før publicering.

## 4. Deploy-, Git- og Sikkerhedskonventioner

- **Kirurgisk deploy (`deploy/RUNBOOK.md`):** Skub aldrig hele repoet blindt; tag JSON-backup før skrivning, verificér én canary-post først, og tøm W3TC-cachen efter ændringer.
- **Ingen spejle eller auth-filer i Git:** `warpstorm/` og `.wp-auth*` er forbudt i repoet (`tools/verify.py` fejler hvis de dukker op).
- **Ingen secrets eller private e-mailadresser:** Brug aldrig personlige e-mails, tokens eller passwords i dokumenter, payloads eller commits.
- **Verifikation før commit:** Kør `python3 tools/verify.py` og `php -l` på ændrede PHP-filer før commit.

---
*Konventionsanalyse gennemført: 2026-12-10*
