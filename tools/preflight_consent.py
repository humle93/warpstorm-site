#!/usr/bin/env python3
"""Offline, non-mutating activation gate. Exit 1 for known unsafe patterns.

This is a conservative source check, not proof of CMP integration or live compliance.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def findings(ads, setup):
    result = []
    if not re.search(r"apply_filters\s*\(\s*['\"]warpstorm_adsense_consent_ready['\"]\s*,\s*false\s*\)", ads):
        result.append("ADS-01: no explicit fail-closed advertising consent default")
    if re.search(r"return\s*!\s*\$enabled\s*;", ads):
        result.append("ADS-02: enabled filter can override hard exclusion")
    if "googletagmanager.com/gtm.js" in setup or "googletagmanager.com/ns.html" in setup:
        result.append("GTM-01: GTM loaders present; require separate reviewed consent integration (including noscript)")
    return result

def main():
    try:
        ads = (ROOT / "adsense/warpstorm-adsense/warpstorm-adsense.php").read_text(encoding="utf-8")
        setup = (ROOT / "deploy/plugin/warpstorm-setup/warpstorm-setup.php").read_text(encoding="utf-8")
    except OSError as exc:
        print("BLOCKED: " + str(exc), file=sys.stderr)
        return 2
    errors = findings(ads, setup)
    for error in errors:
        print("BLOCKED: " + error)
    print("Source gate only; CMP, cache, ZIP parity and live checks remain mandatory.")
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
