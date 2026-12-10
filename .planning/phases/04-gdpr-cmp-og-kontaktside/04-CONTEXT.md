# Phase 4: GDPR Cookie-samtykke (CMP-hook) og Kontaktside - Context

**Gathered:** 2026-12-10
**Status:** Ready for execution efter Plan `03-02` (ingen live-mutationer udført under planlægning)

<domain>
## Phase Boundary

Fase 4 bringer `https://warpstorm.online` i fuld EU/dansk GDPR-overensstemmelse for både Google AdSense og GA4, etablerer en reel offentlig kontaktvej på `/contact/` (`ID 13`) og rydder op i Site Editor- og `wp-admin`-detaljer under `GDPR-01`..`GDPR-03`:
1. **`GDPR-01`:** Ejer vælger og aktiverer en GDPR/TCF v2.2-kompatibel cookie-samtykkeløsning (CMP), som styrer både `warpstorm_adsense_consent_ready`-filteret i `warpstorm-adsense` (`v1.4.0`) og GA4 (`Site Kit by Google` / `Meow Analytics` / Google Consent Mode v2), så hverken annoncer eller analytics indlæses uden forudgående samtykke for EU-besøgende.
2. **`GDPR-02`:** `/contact/` (`ID 13`, aktuelt 252 B placeholder: *"A contact form is on its way..."*) opdateres kirurgisk med en fungerende kontaktformular (fx WPForms Lite) og/eller den offentlige funktionsadresse `contact@warpstorm.online` i fuld overensstemmelse med `/privacy-policy/` (`ID 15`, 1.756 B) og `/terms-conditions/` (`ID 161`).
3. **`GDPR-03`:** Oprydning i `Extendable` Site Editor og `wp-admin`: kontrol af Gutenberg-navigation (desktop + 375 px mobilmenu), opdatering af `Workbench Hub` (`ID 78`) og `Lore Hub` (`ID 79`), afstemning af `/latest/` (`ID 17`, som stadig bærer gammel `<h1>Start Here</h1>`-overskrift) over for `/start-here/` (`ID 212`), samt sikkerhedsrutine for deaktivering af `Novamira` når den ikke er i aktiv brug.

</domain>

<decisions>
## Implementation Decisions

### Samtykkestyring for både AdSense og GA4 (`GDPR-01`)
- **D-01:** `warpstorm-adsense` `v1.4.0` indeholder allerede filteret `apply_filters( 'warpstorm_adsense_consent_ready', true )`. Når CMP'en vælges af Henning (fx Google AdSense europæisk TCF v2.2-meddelelse med Consent Mode v2, CookieYes eller Complianz), skal standardadfærden for ikke-samtykkede EU-besøgende enten blokere scriptudskrivning via `warpstorm_adsense_consent_ready` eller håndhæve Google Consent Mode v2 (`ad_storage: 'denied'`, `analytics_storage: 'denied'`, `ad_user_data: 'denied'`, `ad_personalization: 'denied'`) med tydelig »Reject / Afvis« på første bannerlag.
- **D-02:** Undgå dobbeltsporing i GA4: Phase 1-auditten påviste både `Site Kit by Google 1.193.0` og `Meow Analytics 1.3.2` aktive samtidig på live. Under CMP-koblingen afklares om begge skal forblive aktive, og det sikres at den aktive GA4-integration respekterer Consent Mode v2 / CMP-blokering før samtykke.
- **D-03:** Selv når en besøgende giver fuldt cookie-samtykke, må AdSense **aldrig** indlæses på 40K-sider (`warpstorm_adsense_is_excluded()` har altid forrang over cookie-samtykke af hensyn til Games Workshops IP-politik).

### Offentlig kontaktvej uden personlig e-mail (`GDPR-02`)
- **D-04:** Kun funktionsadressen `contact@warpstorm.online` (og/eller en spam-sikret kontaktformular på `/contact/` `ID 13`) må optræde i repoet og på live-sitet — aldrig private e-mailadresser (håndhæves maskinelt af `check_security_and_cleanup()` i `tools/verify.py`).
- **D-05:** Før `/contact/` (`ID 13`) opdateres på live, gemmes eksisterende JSON-backup af `ID 13` i den gitignorerede `backups/`-mappe jf. `deploy/RUNBOOK.md`, og `/privacy-policy/` (`ID 15`) tjekkes read-only så dens henvisning til `/contact/` og beskrivelse af valgt CMP/GA4 stemmer overens.

### Kirurgisk Site Editor- og `wp-admin`-oprydning (`GDPR-03`)
- **D-06:** `Extendable` (`2.2.3`) er et blok-tema uden klassiske `wp-get-menus`-menuer. Navigationsrettelser i `wp_navigation` / header template-parts foretages kirurgisk med forudgående backup og efterfølgende 375 px mobilmenu-kontrol.
- **D-07:** `/latest/` (`ID 17`) skal enten renses for den forældede `<h1>Start Here</h1>`-markup og vise et reelt overblik over de seneste guider eller omdirigeres/afstemmes tydeligt mod `/start-here/` (`ID 212`), så de to sider ikke konkurrerer om samme overskrift og formål.
- **D-08:** `Novamira` deaktiveres aldrig midt i en aktiv MCP-session; deaktivering når den ikke er i brug udføres som sidste manuelle sikkerhedsskridt af ejeren i `wp-admin` ved afslutning af et deploy-vindue.

</decisions>

<specifics>
## Specific Ideas

- **Privatvindue-verifikation af CMP:** Test i inkognito/privat browser mod `/best-hobby-tools/` (`ID 46`, ikke-40K) og `/` (`ID 18`): (1) før klik på banner må ingen ikke-nødvendige GA4/AdSense-cookies sættes, (2) klik på »Reject« fastholder nul annonce-/analytics-sporing, (3) klik på »Accept« tillader AdSense på `/best-hobby-tools/`, mens `/best-warhammer-40k-army-for-beginners/` (`ID 19`) fortsat har `0` AdSense-scripts.

</specifics>

<canonical_refs>
## Canonical References

### Roadmap, Krav & Baseline-audit
- `docs/ROADMAP.md` — Næste-opgave #2 (Cookie-samtykke GDPR) og #3 (`/contact/`, menu i Site Editor, deaktiver Novamira når ubrugt)
- `.planning/REQUIREMENTS.md` — `GDPR-01`, `GDPR-02`, `GDPR-03`
- `.planning/phases/01-live-baseline-og-drift/01-01-SUMMARY.md` — Live-audit af aktive plugins (`Site Kit`, `Meow Analytics`, intet CMP-plugin) og de 10 live sider (`ID 13` `contact`, `ID 15` `privacy-policy`, `ID 17` `latest`, `ID 78` `workbench`, `ID 79` `lore`, `ID 212` `start-here`)
- `deploy/RUNBOOK.md` — Regler for JSON-backup før live-skrivning, W3TC flush og verifikation

### Plugin-kode & Verifikation
- `adsense/warpstorm-adsense/warpstorm-adsense.php` — `warpstorm_adsense_consent_ready`-filter og `warpstorm_adsense_is_excluded()`
- `deploy/plugin/warpstorm-setup/` — `dark-industrial.css` (mobilmenu- og typografiregler)
- `tools/verify.py` — Håndhæver tilstedeværelse af `warpstorm_adsense_consent_ready` i `warpstorm-adsense.php`, zip-paritet og forbud mod private e-mails

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `adsense/warpstorm-adsense/warpstorm-adsense.php`: Eksponerer `warpstorm_adsense_consent_ready`. Hvis CMP-koblingen kræver en lille PHP-tilføjelse i `warpstorm-adsense.php` eller `warpstorm-setup.php`, skal den tilhørende `.zip` genpakkes, så `tools/verify.py` (`check_zip_parity`) forbliver grøn.

### Integration Points
- Afhænger direkte af Plan `03-02` (manuel upload af `warpstorm-adsense` `v1.4.0` + `warpstorm-setup` `v2.1.0` og deaktivering af WPCode `229`).

</code_context>

<deferred>
## Deferred Ideas

- Tilføjelse af Bølge 6-links (`wet-palette-diy` og `the-beacons`) på `Workbench Hub` (`ID 78`) og `Lore Hub` (`ID 79`) udføres først, når de to Bølge 6-kladder publiceres i Fase 5 (`05-01-PLAN.md`), så hub-siderne aldrig linker til upublicerede URL'er.

</deferred>

---

*Phase: 04-gdpr-cmp-og-kontaktside*
*Context gathered: 2026-12-10*
