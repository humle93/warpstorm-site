#!/usr/bin/env python3
"""Verification suite for warpstorm-site (Trin 3 / CI gate)."""

from __future__ import annotations

import glob
import json
import os
import re
import subprocess
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

BEGINNER_HTML = [
    "html/01-best-warhammer-40k-army-for-beginners.html",
    "html/02-how-to-start-warhammer-40k.html",
    "html/03-best-warhammer-40k-starter-set.html",
    "html/04-space-marines-beginner-army-guide.html",
    "html/05-necrons-beginner-army-guide.html",
]

WORKBENCH_SLUGS = [
    "3d-printed-terrain",
    "airbrush-for-beginners",
    "best-hobby-tools",
    "easy-weathering-techniques",
    "glowing-plasma-effects",
    "kitbashing-guide",
    "object-source-lighting",
    "rust-and-battle-damage",
    "wet-palette-diy",
]

LORE_SLUGS = [
    "chaotic-factions",
    "lost-expedition-stories",
    "the-beacons",
    "warp-travel-explained",
    "what-is-the-warpstorm",
]

WAVE6_WORKBENCH_SLUGS = {"wet-palette-diy"}
WAVE6_LORE_SLUGS = {"the-beacons"}
WAVE6_NON_GW_SLUGS = WAVE6_WORKBENCH_SLUGS | WAVE6_LORE_SLUGS

GW_FORBIDDEN_PATTERNS = [
    r"\bgames\s+workshop\b",
    r"\bwarhammer\b",
    r"\b40k\b",
    r"40,000",
    r"\bcitadel\b",
    r"\bnuln\s+oil\b",
    r"\bagrax\s+earthshade\b",
    r"\bleadbelcher\b",
    r"\bimperium\b",
    r"\bimperial\b",
    r"\bastronomican\b",
    r"\bpsykers?\b",
    r"\bgellar\b",
    r"\bastartes\b",
    r"\bspace\s+marines?\b",
    r"\bnecrons?\b",
    r"\btyranids?\b",
    r"\borks?\b",
    r"\beldar\b",
    r"\bchaos\b",
    r"\bemperor\b",
    r"\bterra\b",
    r"\bcadia\b",
    r"\bhorus\b",
    r"\bbolter\b",
    r"\bempyrean\b",
    r"\bnavigators?\b",
]

EXPECTED_IMAGE_BASES = [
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

BEGINNER_IMAGES_MAP = {
    "html/01-best-warhammer-40k-army-for-beginners.html": [
        "IMAGE-01-beginner-army-guide.webp",
        "IMAGE-02-army-comparison.webp",
        "IMAGE-03-space-marines-500-points.webp",
        "IMAGE-04-necrons-beginner.webp",
    ],
    "html/02-how-to-start-warhammer-40k.html": [
        "IMAGE-05-start-roadmap.webp",
        "IMAGE-06-first-assembly.webp",
        "IMAGE-07-growing-army.webp",
    ],
    "html/03-best-warhammer-40k-starter-set.html": [
        "IMAGE-08-starter-sets.webp",
    ],
    "html/04-space-marines-beginner-army-guide.html": [
        "IMAGE-09-space-marines-guide.webp",
        "IMAGE-10-marines-list.webp",
    ],
    "html/05-necrons-beginner-army-guide.html": [
        "IMAGE-11-necrons-guide.webp",
        "IMAGE-12-necrons-list.webp",
    ],
}

# Existing 17 published WordPress posts with Rank Math meta payloads in meta-updates/.
# Wave 6 repo drafts (wet-palette-diy, the-beacons) are not yet published live and do not carry live post-*.json IDs.
META_IDS = [19, 20, 21, 22, 23] + list(range(43, 55)) + [233, 235]
LORE_META_IDS = [47, 50, 53, 54, 235]


class ImgExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.imgs: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "img":
            self.imgs.append({k.lower(): (v or "") for k, v in attrs})


def strip_html_for_words(html_text: str) -> str:
    no_scripts = re.sub(r"<script\b[^>]*>.*?</script>", " ", html_text, flags=re.I | re.S)
    no_styles = re.sub(r"<style\b[^>]*>.*?</style>", " ", no_scripts, flags=re.I | re.S)
    plain = re.sub(r"<[^>]+>", " ", no_styles)
    return plain


def count_words(text: str) -> int:
    return len(re.findall(r"\S+", text))


def collect_ld_json_types(html_text: str, errors: list[str], label: str) -> set[str]:
    types: set[str] = set()
    scripts = re.findall(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html_text,
        flags=re.I | re.S,
    )
    if not scripts:
        errors.append(f"{label}: missing <script type=\"application/ld+json\">")
        return types

    for idx, raw in enumerate(scripts):
        try:
            data = json.loads(raw.strip())
        except json.JSONDecodeError as exc:
            errors.append(f"{label}: invalid JSON-LD block #{idx + 1}: {exc}")
            continue

        nodes = []
        if isinstance(data, dict):
            if "@graph" in data and isinstance(data["@graph"], list):
                nodes.extend(data["@graph"])
            else:
                nodes.append(data)
        elif isinstance(data, list):
            nodes.extend(data)

        for node in nodes:
            if not isinstance(node, dict):
                continue
            t = node.get("@type")
            if isinstance(t, list):
                types.update(str(x) for x in t)
            elif isinstance(t, str):
                types.add(t)

            if t == "FAQPage" or (isinstance(t, list) and "FAQPage" in t):
                me = node.get("mainEntity")
                if not isinstance(me, list) or len(me) < 3:
                    errors.append(f"{label}: FAQPage JSON-LD must have at least 3 Q&A items")
            if t == "HowTo" or (isinstance(t, list) and "HowTo" in t):
                steps = node.get("step")
                if not isinstance(steps, list) or len(steps) < 3:
                    errors.append(f"{label}: HowTo JSON-LD must have at least 3 steps")
    return types


def check_php(errors: list[str]) -> None:
    php_files = sorted(
        p for p in ROOT.rglob("*.php") if ".git" not in p.parts
    )
    if not php_files:
        errors.append("No .php files found")
        return
    for p in php_files:
        res = subprocess.run(["php", "-l", str(p)], capture_output=True, text=True)
        if res.returncode != 0:
            errors.append(f"php -l failed on {p.relative_to(ROOT)}: {res.stdout} {res.stderr}")

    adsense_php = ROOT / "adsense/warpstorm-adsense/warpstorm-adsense.php"
    if not adsense_php.exists():
        errors.append("Missing adsense/warpstorm-adsense/warpstorm-adsense.php")
    else:
        txt = adsense_php.read_text(encoding="utf-8")
        for token in [
            "warpstorm_adsense_is_excluded",
            "sanitize_text_field",
            "wp_parse_url",
            "warpstorm_adsense_enabled",
            "warpstorm_adsense_consent_ready",
            "_warpstorm_disable_ads",
        ]:
            if token not in txt:
                errors.append(f"adsense plugin missing required token: {token}")

    consent_test = subprocess.run(
        ["php", str(ROOT / "tools/test_adsense_consent.php")],
        capture_output=True, text=True,
    )
    if consent_test.returncode != 0:
        errors.append(f"AdSense consent regression failed: {consent_test.stdout} {consent_test.stderr}")

    css_src = ROOT / "deploy/css/dark-industrial.css"
    css_plg = ROOT / "deploy/plugin/warpstorm-setup/dark-industrial.css"
    if not css_src.exists() or not css_plg.exists():
        errors.append("Missing dark-industrial.css in deploy/css or plugin")
    elif css_src.read_text(encoding="utf-8") != css_plg.read_text(encoding="utf-8"):
        errors.append("deploy/css/dark-industrial.css and plugin dark-industrial.css are out of sync")


def check_security_and_cleanup(errors: list[str]) -> None:
    if not (ROOT / ".gitignore").exists():
        errors.append("Missing .gitignore")

    if (ROOT / "warpstorm").exists():
        errors.append("Legacy mirror directory warpstorm/ still exists")

    for p in ROOT.rglob("*"):
        if ".git" in p.parts:
            continue
        name = p.name
        if name.startswith(".wp-auth"):
            errors.append(f"Forbidden auth file present: {p.relative_to(ROOT)}")
        if name.startswith("sg-women"):
            errors.append(f"Stray Steamgears file present: {p.relative_to(ROOT)}")

    for ext in ("*.json", "*.html", "*.md", "*.form"):
        for p in ROOT.rglob(ext):
            if ".git" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            if "humle91@hotmail.com" in txt.lower() or "humle91%40hotmail.com" in txt.lower():
                errors.append(f"Personal email found in {p.relative_to(ROOT)}")


def check_articles(errors: list[str]) -> dict[str, int]:
    word_counts: dict[str, int] = {}

    all_html = [(rel, "beginner") for rel in BEGINNER_HTML]
    all_html += [(f"html-v2/{s}.html", "workbench") for s in WORKBENCH_SLUGS]
    all_html += [(f"html-v2/{s}.html", "lore") for s in LORE_SLUGS]

    for rel, kind in all_html:
        path = ROOT / rel
        slug = Path(rel).stem
        if not path.exists():
            errors.append(f"Missing article HTML: {rel}")
            continue

        txt = path.read_text(encoding="utf-8")
        low = txt.lower()

        if kind in ("workbench", "lore"):
            md_path = ROOT / f"articles-v2/{slug}.md"
            if not md_path.exists():
                errors.append(f"Missing Markdown source: articles-v2/{slug}.md")

        # 1. No H1 inside body
        if re.search(r"<h1[\s>]", txt, flags=re.I):
            errors.append(f"{rel}: contains <h1> inside article body")

        # 2. No visible Primary keyword / URL meta lines
        if "primary keyword:" in low:
            errors.append(f"{rel}: contains visible 'Primary keyword:' line")
        if re.search(r"<em>\s*url:\s*/", txt, flags=re.I):
            errors.append(f"{rel}: contains visible 'URL:' meta line")

        # 3. No empty affiliate disclosures
        for forbidden in [
            "affiliate links",
            "*(affiliate)*",
            "<em>(affiliate)</em>",
            "small commission at no extra cost",
            "disclosure: some links on this page are affiliate",
        ]:
            if forbidden in low:
                errors.append(f"{rel}: contains affiliate disclosure/residue ({forbidden!r})")

        # 4. No dead /shop/ links, /go/ links, or /how-to-paint-first-miniature/
        if "/shop/" in low:
            errors.append(f"{rel}: contains dead /shop/ link")
        if "/go/" in low:
            errors.append(f"{rel}: contains dead /go/ affiliate link")
        if "/how-to-paint-first-miniature/" in low:
            errors.append(f"{rel}: contains dead /how-to-paint-first-miniature/ link")

        # 5. No /workbench/<slug>/ or /lore/<slug>/ prefix links
        if re.search(r'href=["\'][^"\']*/(?:workbench|lore)/[^"\']+["\']', txt, flags=re.I):
            errors.append(f"{rel}: contains /workbench/<slug>/ or /lore/<slug>/ prefix link")

        # 6. No old brand name or GW/Citadel paint names in gear/tutorials
        if "grimdark builds" in low:
            errors.append(f"{rel}: still mentions 'Grimdark Builds'")
        for gw_prod in ("citadel", "nuln oil", "leadbelcher", "agrax earthshade"):
            if gw_prod in low:
                errors.append(f"{rel}: mentions GW/Citadel product name {gw_prod!r}")

        # 6b. Strict 100% GW-IP-free check on Wave 6 articles (both MD & HTML)
        if slug in WAVE6_NON_GW_SLUGS:
            sources_to_scan = [(rel, txt)]
            md_path = ROOT / f"articles-v2/{slug}.md"
            if md_path.exists():
                sources_to_scan.append((f"articles-v2/{slug}.md", md_path.read_text(encoding="utf-8")))
            for src_label, src_body in sources_to_scan:
                for pat in GW_FORBIDDEN_PATTERNS:
                    m = re.search(pat, src_body, flags=re.I)
                    if m:
                        errors.append(f"{src_label}: Wave 6 IP violation — forbidden GW/40K term {m.group(0)!r}")

        # 6c. Internal links check for The Beacons
        if slug == "the-beacons":
            for target_link in (
                "/what-is-the-warpstorm/",
                "/warp-travel-explained/",
                "/chaotic-factions/",
                "/lost-expedition-stories/",
            ):
                if target_link not in txt:
                    errors.append(f"{rel}: missing required Lore internal link {target_link}")

        # 7. JSON-LD checks
        ld_types = collect_ld_json_types(txt, errors, rel)
        if "Article" not in ld_types:
            errors.append(f"{rel}: JSON-LD missing Article")
        if "FAQPage" not in ld_types:
            errors.append(f"{rel}: JSON-LD missing FAQPage")
        if kind == "workbench" and "HowTo" not in ld_types:
            errors.append(f"{rel}: JSON-LD missing HowTo (required for Workbench guides)")

        # 8. Word counts
        wc = count_words(strip_html_for_words(txt))
        word_counts[rel] = wc
        if kind == "beginner" and wc < 850:
            errors.append(f"{rel}: word count {wc} < 850")
        elif slug == "wet-palette-diy" and wc < 1450:
            errors.append(f"{rel}: Wave 6 word count {wc} < 1450")
        elif kind == "workbench" and wc < 1100:
            errors.append(f"{rel}: word count {wc} < 1100")
        elif slug == "the-beacons" and wc < 1150:
            errors.append(f"{rel}: Wave 6 word count {wc} < 1150")
        elif kind == "lore" and wc < 950:
            errors.append(f"{rel}: word count {wc} < 950")

        # 9. Non-affiliation disclaimer
        if kind in ("beginner", "workbench"):
            if slug in WAVE6_WORKBENCH_SLUGS:
                if "not affiliated" not in low:
                    errors.append(f"{rel}: missing independent non-affiliation disclaimer")
            elif "games workshop" not in low or "not affiliated" not in low:
                errors.append(f"{rel}: missing Games Workshop non-affiliation disclaimer")
        elif kind == "lore":
            if "not affiliated" not in low:
                errors.append(f"{rel}: missing non-affiliation disclaimer")

        # 10. Image tags
        parser = ImgExtractor()
        parser.feed(txt)
        if not parser.imgs:
            errors.append(f"{rel}: no <img> tag found")
        else:
            if rel in BEGINNER_IMAGES_MAP:
                expected_imgs = BEGINNER_IMAGES_MAP[rel]
            else:
                expected_imgs = [f"featured/{slug}.webp"]

            srcs = [im.get("src", "") for im in parser.imgs]
            for exp in expected_imgs:
                if not any(exp in s for s in srcs):
                    errors.append(f"{rel}: missing <img> referencing {exp}")

            for im in parser.imgs:
                src = im.get("src", "")
                if not src.endswith(".webp"):
                    errors.append(f"{rel}: image src is not .webp: {src}")
                if not im.get("width") or not im.get("height"):
                    errors.append(f"{rel}: <img> missing width/height: {src}")
                if im.get("loading") != "lazy" and im.get("decoding") != "async":
                    errors.append(f"{rel}: <img> missing loading='lazy' or decoding='async': {src}")
                if not im.get("alt", "").strip():
                    errors.append(f"{rel}: <img> has empty alt text: {src}")

    return word_counts


def check_meta(errors: list[str]) -> None:
    for pid in META_IDS:
        p = ROOT / f"meta-updates/post-{pid}.json"
        if not p.exists():
            errors.append(f"Missing {p.relative_to(ROOT)}")
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{p.relative_to(ROOT)}: invalid JSON ({exc})")
            continue

        title = data.get("rank_math_title", "")
        desc = data.get("rank_math_description", "")
        kw = data.get("rank_math_focus_keyword", "")

        if not title or len(title) > 60:
            errors.append(f"{p.relative_to(ROOT)}: rank_math_title length {len(title)} not in 1..60")
        if "…" in title or "..." in title:
            errors.append(f"{p.relative_to(ROOT)}: rank_math_title contains ellipsis truncation: {title!r}")
        if not (120 <= len(desc) <= 155):
            errors.append(f"{p.relative_to(ROOT)}: rank_math_description length {len(desc)} not in 120..155")
        if not kw or not isinstance(kw, str):
            errors.append(f"{p.relative_to(ROOT)}: missing rank_math_focus_keyword")

        if pid in LORE_META_IDS:
            combined = f"{title} {desc} {kw}".lower()
            if "warhammer" in combined or "astronomican" in combined:
                errors.append(f"{p.relative_to(ROOT)}: Lore meta still contains Warhammer 40K reference")


def check_images(errors: list[str]) -> int:
    checked = 0
    max_bytes = 150 * 1024
    wave6_max_bytes = 97 * 1024
    for name in EXPECTED_IMAGE_BASES:
        p = ROOT / "images" / name
        if not p.exists():
            errors.append(f"Missing beginner WebP image: images/{name}")
            continue
        size = p.stat().st_size
        if size > max_bytes:
            errors.append(f"images/{name}: size {size} bytes > 150 KB")
        with Image.open(p) as im:
            if im.format != "WEBP" or im.mode != "RGB":
                errors.append(f"images/{name}: invalid format/mode ({im.format}/{im.mode})")
        checked += 1

    for slug in WORKBENCH_SLUGS + LORE_SLUGS:
        p = ROOT / "images/featured" / f"{slug}.webp"
        if not p.exists():
            errors.append(f"Missing featured WebP image: images/featured/{slug}.webp")
            continue
        size = p.stat().st_size
        limit = wave6_max_bytes if slug in WAVE6_NON_GW_SLUGS else max_bytes
        if size > limit:
            errors.append(f"images/featured/{slug}.webp: size {size} bytes > {limit} bytes")
        with Image.open(p) as im:
            if im.format != "WEBP" or im.mode != "RGB":
                errors.append(f"images/featured/{slug}.webp: invalid format/mode ({im.format}/{im.mode})")
            if im.size != (1200, 675):
                errors.append(f"images/featured/{slug}.webp: invalid size {im.size}, expected (1200, 675)")
        checked += 1

        if slug in WAVE6_NON_GW_SLUGS:
            root_img = ROOT / "images" / f"{slug}.webp"
            if not root_img.exists():
                errors.append(f"Missing Wave 6 WebP image: images/{slug}.webp")
            else:
                rsz = root_img.stat().st_size
                if rsz > wave6_max_bytes:
                    errors.append(f"images/{slug}.webp: size {rsz} bytes > 97 KB")
                with Image.open(root_img) as rim:
                    if rim.format != "WEBP" or rim.mode != "RGB" or rim.size != (1200, 675):
                        errors.append(f"images/{slug}.webp: invalid spec ({rim.format}/{rim.mode}/{rim.size})")
                checked += 1

    return checked


def check_zip_parity(errors: list[str], src_dir: Path, zip_path: Path, prefix: str) -> None:
    if not zip_path.exists():
        errors.append(f"Missing zip: {zip_path.relative_to(ROOT)}")
        return
    expected = {}
    for f in sorted(src_dir.iterdir()):
        if f.is_file():
            expected[f"{prefix}/{f.name}"] = f.read_bytes()

    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            errors.append(f"{zip_path.relative_to(ROOT)}: corrupted member {bad}")
            return
        actual = {name: zf.read(name) for name in zf.namelist() if not name.endswith("/")}

    if set(actual.keys()) != set(expected.keys()):
        errors.append(
            f"{zip_path.relative_to(ROOT)}: file mismatch. zip={sorted(actual.keys())} src={sorted(expected.keys())}"
        )
        return
    for name, content in expected.items():
        if actual[name] != content:
            errors.append(f"{zip_path.relative_to(ROOT)}: content mismatch for {name}")


def main() -> int:
    errors: list[str] = []
    check_php(errors)
    check_security_and_cleanup(errors)
    word_counts = check_articles(errors)
    check_meta(errors)
    img_count = check_images(errors)
    check_zip_parity(
        errors,
        ROOT / "adsense/warpstorm-adsense",
        ROOT / "adsense/warpstorm-adsense.zip",
        "warpstorm-adsense",
    )
    check_zip_parity(
        errors,
        ROOT / "deploy/plugin/warpstorm-setup",
        ROOT / "deploy/plugin/warpstorm-setup.zip",
        "warpstorm-setup",
    )

    if errors:
        print(f"VERIFY FAILED ({len(errors)} issues):")
        for e in errors:
            print(f" - {e}")
        return 1

    total_articles = len(BEGINNER_HTML) + len(WORKBENCH_SLUGS) + len(LORE_SLUGS)
    print(
        f"ALL VERIFY CHECKS PASSED ({total_articles}/{total_articles} articles, "
        f"{img_count}/{img_count} WebP images, {len(META_IDS)}/{len(META_IDS)} metadata files, "
        f"Wave 6 GW-IP-free, PHP, ZIPs, security)"
    )
    for k, v in sorted(word_counts.items()):
        print(f"  {k}: {v} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())

