# GSD recovery checkpoint — 2026-12-13

Base: 9ed256745ca5f631b1e16f2b1f61549e984e3fc8. Phase 3 / 03-02 remains human_needed; do not mark complete.

## P0: pause the old activation runbook
- ADS-01: consent_ready defaults to true in AdSense v1.4.0.
- ADS-02: the enabled filter receives the exclusion result but can override it with true. Hard IP/admin/feed/preview/consent exclusions must take precedence.
- GTM-01: Setup v2.1.0 injects GTM JS and a noscript iframe without a consent gate.
- Existing WPCode 229 and other analytics sources were reported active on December 10, not reverified today.
- Novamira confirmation-status error remains unverified as fixed. Do not retry the old request or disable Novamira.

## Offline next steps
1. Run python3 tools/preflight_consent.py (expected nonzero against base). This is a conservative source audit, not a behavioral test or a full consent validator.
2. Implement fail-closed AdSense consent and non-overridable exclusions, remove direct GTM loaders until CMP integration is verified. Keep ownership meta and ads.txt separate. Test missing/denied/granted consent, hard exclusions despite enabled=true, cached pages, previews and noscript. Prefer a single CMP-managed tracking owner; do not invent a consent cookie.
3. Rebuild both ZIPs, update plugin versions, preflight expectations and runbook together; verify byte-for-byte parity, PHP lint and the existing offline preflight.
4. Reconcile plan 06 and older instructions with owner's newer network-wide passive-only policy: display ads + eligible affiliate only, no WooCommerce, POD, digital product storefront, MWAPI or paid AI. Preserve the stricter Warpstorm IP exclusions and leave affiliate disabled pending a site-specific policy reconciliation. Never publish new content automatically.
5. After owner approval and access, inventory all active tracking sources, safely retire WPCode 229, verify denied/granted and withdrawal on cached and uncached requests, then inspect mobile layout at 375px. No live changes were made by this checkpoint.

## Acceptance
No plugin activation, public publishing, paid calls, or change to main from this draft. Offline source gate does not establish legal compliance. Phase 4 preparation may continue offline, but live completion remains blocked.