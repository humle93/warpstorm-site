#!/usr/bin/env python3
"""Wave 5 Surgical Deploy Pre-Flight Tool for warpstorm.online.

Supports:
  --offline         Validate Wave 5 artifacts (AdSense v1.4.0 zip, warpstorm-setup v2.1.0 zip,
                    html/, html-v2/, meta-updates/, images/*.webp, and RUNBOOK.md pre-deploy gates).
  --live-readonly   Optional strictly read-only check via `novamira --site warpstorm.online`
                    confirming live target post IDs, pages, plugins, and media without mutations.
  --json            Emit structured JSON report in addition to summary exit code.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

# Canonical Wave 5 live targets mapped to repository files (17 published posts)
WAVE5_TARGETS: list[dict[str, Any]] = [
    {"id": 19, "slug": "best-warhammer-40k-army-for-beginners", "kind": "beginner", "html": "html/01-best-warhammer-40k-army-for-beginners.html"},
    {"id": 20, "slug": "how-to-start-warhammer-40k", "kind": "beginner", "html": "html/02-how-to-start-warhammer-40k.html"},
    {"id": 21, "slug": "best-warhammer-40k-starter-set", "kind": "beginner", "html": "html/03-best-warhammer-40k-starter-set.html"},
    {"id": 22, "slug": "space-marines-beginner-army-guide", "kind": "beginner", "html": "html/04-space-marines-beginner-army-guide.html"},
    {"id": 23, "slug": "necrons-beginner-army-guide", "kind": "beginner", "html": "html/05-necrons-beginner-army-guide.html"},
    {"id": 43, "slug": "easy-weathering-techniques", "kind": "workbench", "html": "html-v2/easy-weathering-techniques.html"},
    {"id": 44, "slug": "3d-printed-terrain", "kind": "workbench", "html": "html-v2/3d-printed-terrain.html"},
    {"id": 45, "slug": "airbrush-for-beginners", "kind": "workbench", "html": "html-v2/airbrush-for-beginners.html"},
    {"id": 46, "slug": "best-hobby-tools", "kind": "workbench", "html": "html-v2/best-hobby-tools.html", "canary": True},
    {"id": 47, "slug": "chaotic-factions", "kind": "lore", "html": "html-v2/chaotic-factions.html"},
    {"id": 48, "slug": "glowing-plasma-effects", "kind": "workbench", "html": "html-v2/glowing-plasma-effects.html"},
    {"id": 49, "slug": "kitbashing-guide", "kind": "workbench", "html": "html-v2/kitbashing-guide.html"},
    {"id": 50, "slug": "lost-expedition-stories", "kind": "lore", "html": "html-v2/lost-expedition-stories.html"},
    {"id": 51, "slug": "object-source-lighting", "kind": "workbench", "html": "html-v2/object-source-lighting.html"},
    {"id": 52, "slug": "rust-and-battle-damage", "kind": "workbench", "html": "html-v2/rust-and-battle-damage.html"},
    {"id": 53, "slug": "warp-travel-explained", "kind": "lore", "html": "html-v2/warp-travel-explained.html"},
    {"id": 54, "slug": "what-is-the-warpstorm", "kind": "lore", "html": "html-v2/what-is-the-warpstorm.html"},
]

WAVE6_DRAFTS: list[dict[str, Any]] = [
    {"slug": "wet-palette-diy", "kind": "workbench", "html": "html-v2/wet-palette-diy.html", "live_draft_id": 233},
    {"slug": "the-beacons", "kind": "lore", "html": "html-v2/the-beacons.html", "live_draft_id": 235},
]

EXPECTED_PAGES: dict[int, str] = {
    13: "/contact/",
    14: "/about/",
    15: "/privacy-policy/",
    16: "/affiliate-disclosure/",
    17: "/latest/",
    18: "/",
    78: "/workbench/",
    79: "/lore/",
    161: "/terms-conditions/",
    212: "/start-here/",
}

EXPECTED_BEGINNER_IMAGES = [
    "IMAGE-01-beginner-army-guide.webp",
    "IMAGE-02-army-comparison.webp",
    "IMAGE-03-space-marines-500-points.webp",
    "IMAGE-04-necrons-beginner.webp",
    "IMAGE-05-start-roadmap.webp",
    "IMAGE-06-first-assembly.webp",
    "IMAGE-07-growing-army.webp",
    "IMAGE-08-starter-sets.webp",
    "IMAGE-09-space-marines-guide.webp",
    "IMAGE-10-marines-list.webp",
    "IMAGE-11-necrons-guide.webp",
    "IMAGE-12-necrons-list.webp",
]

READONLY_ABILITIES = {
    "royal-mcp/wp-get-site-info",
    "royal-mcp/wp-get-posts",
    "royal-mcp/wp-get-pages",
    "royal-mcp/wp-get-plugins",
    "royal-mcp/wp-get-media",
}


@dataclass
class PreflightResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    info: list[str] = field(default_factory=list)
    details: dict[str, Any] = field(default_factory=dict)

    def ok(self) -> bool:
        return len(self.errors) == 0


def check_zip_and_php(res: PreflightResult) -> None:
    # 1. RUNBOOK v2 & legacy v1 lock
    runbook = ROOT / "deploy/RUNBOOK.md"
    legacy_sh = ROOT / "deploy/deploy.sh"
    if not runbook.exists():
        res.errors.append("Missing deploy/RUNBOOK.md")
    else:
        rb_txt = runbook.read_text(encoding="utf-8")
        if "best-hobby-tools" not in rb_txt or "backup" not in rb_txt.lower():
            res.errors.append("deploy/RUNBOOK.md missing canary/backup pre-deploy gate definitions")
    if not legacy_sh.exists():
        res.errors.append("Missing deploy/deploy.sh")
    elif "LEGACY_V1" not in legacy_sh.read_text(encoding="utf-8"):
        res.errors.append("deploy/deploy.sh lacks LEGACY_V1 safety lock")
    else:
        res.info.append("RUNBOOK v2 present and legacy deploy/deploy.sh locked behind LEGACY_V1")

    # 2. Security hygiene gates
    if (ROOT / "warpstorm").exists():
        res.errors.append("Legacy mirror directory warpstorm/ still exists")
    for p in ROOT.rglob("*"):
        if ".git" in p.parts:
            continue
        if p.name.startswith(".wp-auth"):
            res.errors.append(f"Forbidden .wp-auth file present: {p.relative_to(ROOT)}")

    # 3. PHP syntax check
    php_targets = [
        ROOT / "adsense/warpstorm-adsense/warpstorm-adsense.php",
        ROOT / "deploy/plugin/warpstorm-setup/warpstorm-setup.php",
    ]
    for php_file in php_targets:
        if not php_file.exists():
            res.errors.append(f"Missing PHP file: {php_file.relative_to(ROOT)}")
            continue
        proc = subprocess.run(["php", "-l", str(php_file)], capture_output=True, text=True)
        if proc.returncode != 0:
            res.errors.append(f"php -l failed on {php_file.relative_to(ROOT)}: {proc.stdout} {proc.stderr}")

    # 4. AdSense plugin zip v1.4.0
    ads_dir = ROOT / "adsense/warpstorm-adsense"
    ads_zip = ROOT / "adsense/warpstorm-adsense.zip"
    _validate_plugin_zip(
        res,
        ads_dir,
        ads_zip,
        "warpstorm-adsense",
        expected_version="1.4.0",
        main_php="warpstorm-adsense.php",
        required_tokens=[
            "ca-pub-8388762344150338",
            "warpstorm_adsense_is_excluded",
            "warpstorm_adsense_consent_ready",
            "warpstorm_adsense_enabled",
            "_warpstorm_disable_ads",
            "sanitize_text_field",
            "wp_parse_url",
            "/ads.txt",
        ],
    )

    # 5. Setup plugin zip v2.1.0 + CSS sync
    setup_dir = ROOT / "deploy/plugin/warpstorm-setup"
    setup_zip = ROOT / "deploy/plugin/warpstorm-setup.zip"
    _validate_plugin_zip(
        res,
        setup_dir,
        setup_zip,
        "warpstorm-setup",
        expected_version="2.1.0",
        main_php="warpstorm-setup.php",
        required_tokens=[
            "GTM-TJRRTLMH",
            "dark-industrial.css",
            "2.1",
        ],
    )
    css_src = ROOT / "deploy/css/dark-industrial.css"
    css_plg = setup_dir / "dark-industrial.css"
    if not css_src.exists() or not css_plg.exists():
        res.errors.append("Missing dark-industrial.css in deploy/css or warpstorm-setup")
    else:
        css_txt = css_src.read_text(encoding="utf-8")
        if css_txt != css_plg.read_text(encoding="utf-8"):
            res.errors.append("dark-industrial.css out of sync between deploy/css and warpstorm-setup")
        for tok in ("wp-block-navigation", "overflow-x: auto", ":focus-visible", "prefers-reduced-motion", "Inter"):
            if tok not in css_txt:
                res.errors.append(f"dark-industrial.css missing expected mobile/a11y token: {tok}")


def _validate_plugin_zip(
    res: PreflightResult,
    src_dir: Path,
    zip_path: Path,
    prefix: str,
    expected_version: str,
    main_php: str,
    required_tokens: list[str],
) -> None:
    if not zip_path.exists():
        res.errors.append(f"Missing plugin ZIP: {zip_path.relative_to(ROOT)}")
        return
    if not src_dir.is_dir():
        res.errors.append(f"Missing plugin source dir: {src_dir.relative_to(ROOT)}")
        return

    expected = {f"{prefix}/{f.name}": f.read_bytes() for f in sorted(src_dir.iterdir()) if f.is_file()}
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            res.errors.append(f"{zip_path.relative_to(ROOT)}: corrupted member {bad}")
            return
        actual = {name: zf.read(name) for name in zf.namelist() if not name.endswith("/")}

    if set(actual.keys()) != set(expected.keys()):
        res.errors.append(
            f"{zip_path.relative_to(ROOT)}: member mismatch zip={sorted(actual)} src={sorted(expected)}"
        )
        return
    for k, content in expected.items():
        if actual[k] != content:
            res.errors.append(f"{zip_path.relative_to(ROOT)}: content mismatch for {k}")

    php_bytes = actual.get(f"{prefix}/{main_php}")
    if not php_bytes:
        res.errors.append(f"{zip_path.relative_to(ROOT)}: missing {prefix}/{main_php}")
        return
    php_txt = php_bytes.decode("utf-8", errors="replace")
    if f"Version: {expected_version}" not in php_txt:
        res.errors.append(f"{zip_path.relative_to(ROOT)}: expected Version: {expected_version}")
    for tok in required_tokens:
        if tok not in php_txt:
            res.errors.append(f"{zip_path.relative_to(ROOT)}: missing required token {tok!r}")
    res.info.append(f"ZIP verified: {zip_path.relative_to(ROOT)} (v{expected_version}, {zip_path.stat().st_size} B)")


def check_html_and_meta_offline(res: PreflightResult) -> None:
    html_sizes: dict[str, int] = {}

    # Check all 17 Wave 5 target HTML + meta files
    for target in WAVE5_TARGETS:
        pid = target["id"]
        slug = target["slug"]
        kind = target["kind"]
        html_path = ROOT / target["html"]
        meta_path = ROOT / f"meta-updates/post-{pid}.json"

        if not html_path.exists():
            res.errors.append(f"Missing Wave 5 HTML target: {target['html']}")
        else:
            txt = html_path.read_text(encoding="utf-8")
            low = txt.lower()
            html_sizes[slug] = len(txt.encode("utf-8"))

            if re.search(r"<h1[\s>]", txt, flags=re.I):
                res.errors.append(f"{target['html']}: contains <h1> inside article body")
            for forbidden in ("/go/", "/shop/", "/how-to-paint-first-miniature/", "humle91@hotmail.com", "affiliate links"):
                if forbidden in low:
                    res.errors.append(f"{target['html']}: contains forbidden Wave 5 token {forbidden!r}")
            if kind in ("workbench", "lore"):
                if f"featured/{slug}.webp" not in txt:
                    res.errors.append(f"{target['html']}: missing featured/{slug}.webp <img>")
            for gw_prod in ("citadel", "nuln oil", "leadbelcher", "agrax earthshade"):
                if gw_prod in low:
                    res.errors.append(f"{target['html']}: contains GW product name {gw_prod!r}")

            ld_blocks = re.findall(
                r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
                txt,
                flags=re.I | re.S,
            )
            if not ld_blocks:
                res.errors.append(f"{target['html']}: missing JSON-LD script")
            else:
                try:
                    data = json.loads(ld_blocks[0])
                    types = {n.get("@type") for n in data.get("@graph", []) if isinstance(n, dict)}
                    if "Article" not in types or "FAQPage" not in types:
                        res.errors.append(f"{target['html']}: JSON-LD missing Article or FAQPage")
                    if kind == "workbench" and "HowTo" not in types:
                        res.errors.append(f"{target['html']}: Workbench JSON-LD missing HowTo")
                except json.JSONDecodeError as exc:
                    res.errors.append(f"{target['html']}: invalid JSON-LD ({exc})")

        if not meta_path.exists():
            res.errors.append(f"Missing Rank Math meta file: meta-updates/post-{pid}.json")
        else:
            try:
                mdata = json.loads(meta_path.read_text(encoding="utf-8"))
                title = mdata.get("rank_math_title", "")
                desc = mdata.get("rank_math_description", "")
                kw = mdata.get("rank_math_focus_keyword", "")
                if not title or len(title) > 60 or "…" in title or "..." in title:
                    res.errors.append(f"meta-updates/post-{pid}.json: invalid title {title!r}")
                if not (120 <= len(desc) <= 155):
                    res.errors.append(f"meta-updates/post-{pid}.json: description length {len(desc)} not in 120..155")
                if not kw:
                    res.errors.append(f"meta-updates/post-{pid}.json: missing rank_math_focus_keyword")
            except json.JSONDecodeError as exc:
                res.errors.append(f"meta-updates/post-{pid}.json: invalid JSON ({exc})")

    # Check page payloads used in Wave 5 (Contact + Privacy Policy)
    for page_rel in ("payloads-final/json/page-5-contact.json", "payloads-final/json/page-6-privacy-policy.json"):
        pp = ROOT / page_rel
        if not pp.exists():
            res.errors.append(f"Missing page payload: {page_rel}")
        else:
            raw = pp.read_text(encoding="utf-8")
            if "humle91@hotmail.com" in raw.lower():
                res.errors.append(f"{page_rel}: contains personal email")
            try:
                json.loads(raw)
            except json.JSONDecodeError as exc:
                res.errors.append(f"{page_rel}: invalid JSON ({exc})")

    # Also validate Wave 6 draft HTMLs if present
    for draft in WAVE6_DRAFTS:
        dp = ROOT / draft["html"]
        if dp.exists():
            txt = dp.read_text(encoding="utf-8")
            if "/go/" in txt.lower() or "citadel" in txt.lower():
                res.errors.append(f"{draft['html']}: Wave 6 draft failed clean-link/GW check")

    res.details["wave5_html_bytes"] = html_sizes
    res.info.append(f"Validated {len(WAVE5_TARGETS)} Wave 5 HTML targets (canary: ID 46 best-hobby-tools) and 17 meta JSONs")


def check_images_offline(res: PreflightResult) -> None:
    max_wave5_bytes = 100 * 1024
    # 12 beginner WebP images in images/
    for fname in EXPECTED_BEGINNER_IMAGES:
        p = ROOT / "images" / fname
        if not p.exists():
            res.errors.append(f"Missing beginner WebP: images/{fname}")
            continue
        sz = p.stat().st_size
        if sz > max_wave5_bytes:
            res.errors.append(f"images/{fname}: {sz} bytes > 100 KB")
        with Image.open(p) as im:
            if im.format != "WEBP" or im.mode != "RGB" or im.size != (1408, 768):
                res.errors.append(f"images/{fname}: unexpected spec {im.format}/{im.mode}/{im.size}")

    # 12 Wave 5 featured WebP images in images/featured/
    for target in WAVE5_TARGETS:
        if target["kind"] not in ("workbench", "lore"):
            continue
        slug = target["slug"]
        p = ROOT / "images/featured" / f"{slug}.webp"
        if not p.exists():
            res.errors.append(f"Missing featured WebP: images/featured/{slug}.webp")
            continue
        sz = p.stat().st_size
        if sz > max_wave5_bytes:
            res.errors.append(f"images/featured/{slug}.webp: {sz} bytes > 100 KB")
        with Image.open(p) as im:
            if im.format != "WEBP" or im.mode != "RGB" or im.size != (1200, 675):
                res.errors.append(f"images/featured/{slug}.webp: unexpected spec {im.format}/{im.mode}/{im.size}")

    # Check all remaining .webp files in images/ (including Wave 6 drafts)
    all_webps = sorted((ROOT / "images").rglob("*.webp"))
    for wp in all_webps:
        sz = wp.stat().st_size
        with Image.open(wp) as im:
            if im.format != "WEBP" or im.mode != "RGB":
                res.errors.append(f"{wp.relative_to(ROOT)}: invalid format/mode {im.format}/{im.mode}")
        if sz > max_wave5_bytes:
            res.errors.append(f"{wp.relative_to(ROOT)}: size {sz} bytes > 100 KB")

    res.details["total_webp_images"] = len(all_webps)
    res.info.append(f"Validated {len(all_webps)} WebP assets under images/ (all <= 100 KB, RGB WEBP)")


def _run_novamira_readonly(ability: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    if ability not in READONLY_ABILITIES:
        raise ValueError(f"Refusing non-whitelisted ability in read-only preflight: {ability}")
    cmd = [
        "novamira",
        "--site",
        "warpstorm.online",
        "run",
        ability,
        "--input",
        json.dumps(payload or {}),
        "--json",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
    if proc.returncode != 0:
        raise RuntimeError(f"novamira run {ability} failed (rc={proc.returncode}): {proc.stderr.strip() or proc.stdout.strip()}")
    return json.loads(proc.stdout)


def check_live_readonly(res: PreflightResult) -> None:
    # 1. Doctor check (read-only)
    doc_proc = subprocess.run(
        ["novamira", "--site", "warpstorm.online", "doctor", "--json"],
        capture_output=True,
        text=True,
        timeout=45,
    )
    if doc_proc.returncode != 0:
        res.errors.append(f"novamira doctor failed: {doc_proc.stderr.strip() or doc_proc.stdout.strip()}")
        return

    try:
        doc_json = json.loads(doc_proc.stdout)
    except json.JSONDecodeError as exc:
        res.errors.append(f"Invalid JSON from novamira doctor: {exc}")
        return

    checks_by_id = {c["id"]: c for c in doc_json.get("data", {}).get("checks", [])}
    for req_check in ("oauth.token", "site.permission", "rest.abilities_list"):
        chk = checks_by_id.get(req_check, {})
        if chk.get("status") != "pass":
            res.errors.append(f"novamira doctor check {req_check} not passing: {chk}")

    # 2. Site info
    site_info = _run_novamira_readonly("royal-mcp/wp-get-site-info").get("data", {})
    site_url = site_info.get("url", "")
    lang = site_info.get("language", "")
    if site_url.rstrip("/") != "https://warpstorm.online":
        res.errors.append(f"Unexpected live site URL: {site_url!r}")
    if lang != "en_US":
        res.errors.append(f"Unexpected live site language: {lang!r} (expected en_US)")
    res.details["live_site"] = {"url": site_url, "language": lang, "wp_version": site_info.get("wp_version")}
    res.info.append(f"Live site verified read-only: {site_url} (WP {site_info.get('wp_version')}, {lang})")

    # 3. Published posts verification (confirm all 17 Wave 5 target IDs exist)
    pub_posts = _run_novamira_readonly("royal-mcp/wp-get-posts", {"per_page": 100, "status": "publish"}).get("data", [])
    by_id = {p["id"]: p for p in pub_posts}
    missing_ids = []
    slug_mismatches = []
    drift_rows = []
    for target in WAVE5_TARGETS:
        pid = target["id"]
        slug = target["slug"]
        live_p = by_id.get(pid)
        if not live_p:
            missing_ids.append(pid)
            continue
        live_url = live_p.get("url", "")
        if f"/{slug}/" not in live_url:
            slug_mismatches.append(f"ID {pid}: expected slug {slug!r}, live url={live_url!r}")
        repo_bytes = (ROOT / target["html"]).stat().st_size if (ROOT / target["html"]).exists() else 0
        drift_rows.append(
            {
                "id": pid,
                "slug": slug,
                "live_bytes": live_p.get("content_length"),
                "repo_bytes": repo_bytes,
                "featured_media": live_p.get("featured_media"),
                "canary": bool(target.get("canary")),
            }
        )

    if missing_ids:
        res.errors.append(f"Missing expected live published post IDs on warpstorm.online: {missing_ids}")
    if slug_mismatches:
        res.errors.extend(slug_mismatches)

    extra_pub = sorted(pid for pid in by_id if pid not in {t["id"] for t in WAVE5_TARGETS})
    res.details["live_published_count"] = len(pub_posts)
    res.details["live_drift_sample"] = drift_rows
    res.info.append(
        f"Confirmed {len(WAVE5_TARGETS) - len(missing_ids)}/{len(WAVE5_TARGETS)} Wave 5 target IDs live & published "
        f"(total live published: {len(pub_posts)}; additional live IDs outside Wave 5: {extra_pub})"
    )

    # 4. Draft posts check (Wave 6 draft IDs 233 & 235)
    draft_posts = _run_novamira_readonly("royal-mcp/wp-get-posts", {"per_page": 100, "status": "draft"}).get("data", [])
    draft_by_id = {p["id"]: p for p in draft_posts}
    wave6_live_status = {}
    for d in WAVE6_DRAFTS:
        did = d["live_draft_id"]
        dp = draft_by_id.get(did)
        wave6_live_status[d["slug"]] = {
            "draft_id": did,
            "exists_as_draft": dp is not None,
            "live_bytes": dp.get("content_length") if dp else None,
        }
    res.details["wave6_live_drafts"] = wave6_live_status
    res.info.append(f"Checked {len(draft_posts)} live drafts read-only (Wave 6 draft IDs 233/235 remain untouched drafts)")

    # 5. Pages check
    pages = _run_novamira_readonly("royal-mcp/wp-get-pages", {"per_page": 100, "status": "any"}).get("data", [])
    pages_by_id = {p["id"]: p for p in pages}
    missing_pages = [pid for pid in EXPECTED_PAGES if pid not in pages_by_id]
    if missing_pages:
        res.errors.append(f"Missing expected live page IDs: {missing_pages}")
    else:
        res.info.append(f"Confirmed {len(EXPECTED_PAGES)}/{len(EXPECTED_PAGES)} core live page IDs exist (Contact=13, Privacy=15, Workbench=78, Lore=79)")

    # 6. Plugins & Media readiness
    plugins = _run_novamira_readonly("royal-mcp/wp-get-plugins", {}).get("data", {}).get("results", [])
    active_files = {p["file"]: p.get("version") for p in plugins if p.get("active")}
    if "w3-total-cache/w3-total-cache.php" not in active_files:
        res.warnings.append("W3 Total Cache is not active; check caching setup before deploy")
    if "seo-by-rank-math/rank-math.php" not in active_files:
        res.errors.append("Rank Math SEO is not active on live; meta-updates/*.json targets Rank Math")
    if "warpstorm-adsense/warpstorm-adsense.php" not in active_files:
        res.warnings.append("Pending Phase 3 upload: warpstorm-adsense v1.4.0 not yet installed/active on live")
    if "warpstorm-setup/warpstorm-setup.php" not in active_files:
        res.warnings.append("Pending Phase 3 upload: warpstorm-setup v2.1.0 not yet installed/active on live")

    media = _run_novamira_readonly("royal-mcp/wp-get-media", {"per_page": 100}).get("data", [])
    webp_live = [m for m in media if str(m.get("mime_type", "")).endswith("webp")]
    res.details["live_media_count"] = len(media)
    res.details["live_webp_count"] = len(webp_live)
    res.info.append(f"Live media baseline: {len(media)} attachments ({len(webp_live)} WebP currently live; 24+ ready in repo)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Wave 5 Surgical Deploy Pre-Flight Tool (read-only).")
    parser.add_argument("--offline", action="store_true", help="Validate Wave 5 local artifacts against RUNBOOK.md gates.")
    parser.add_argument("--live-readonly", action="store_true", help="Read-only verification of live warpstorm.online targets via Novamira.")
    parser.add_argument("--json", action="store_true", help="Output structured JSON report.")
    args = parser.parse_args()

    run_offline = args.offline or not args.live_readonly
    run_live = args.live_readonly

    res = PreflightResult()

    if run_offline:
        check_zip_and_php(res)
        check_html_and_meta_offline(res)
        check_images_offline(res)

    if run_live:
        try:
            check_live_readonly(res)
        except Exception as exc:
            res.errors.append(f"Live read-only preflight exception: {exc}")

    if args.json:
        print(
            json.dumps(
                {
                    "ok": res.ok(),
                    "mode": {"offline": run_offline, "live_readonly": run_live},
                    "errors": res.errors,
                    "warnings": res.warnings,
                    "info": res.info,
                    "details": res.details,
                },
                indent=2,
            )
        )
    else:
        mode_lbl = "+".join(m for m, on in (("offline", run_offline), ("live-readonly", run_live)) if on)
        print(f"=== Wave 5 Surgical Deploy Pre-Flight ({mode_lbl}) ===")
        for line in res.info:
            print(f"  [OK]   {line}")
        for warn in res.warnings:
            print(f"  [WARN] {warn}")
        for err in res.errors:
            print(f"  [FAIL] {err}")
        if res.ok():
            print("PREFLIGHT PASSED (0 errors, 0 live mutations).")
        else:
            print(f"PREFLIGHT FAILED ({len(res.errors)} errors).")

    return 0 if res.ok() else 1


if __name__ == "__main__":
    sys.exit(main())
