#!/usr/bin/env python3
"""Convert Warpstorm Markdown articles to WordPress-ready HTML + Schema.org JSON-LD.

Uses repo-relative paths, omits <h1> from article bodies, adds width/height/
loading="lazy"/decoding="async" on images, and extracts Article, FAQPage, and
(for Workbench guides) HowTo JSON-LD directly from Markdown structure.
"""

from __future__ import annotations

import argparse
import glob
import json
import re
from pathlib import Path
from typing import Any

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "articles"
ART_V2 = ROOT / "articles-v2"
HTML_DIR = ROOT / "html"
HTML_V2_DIR = ROOT / "html-v2"
IMG_DIR = ROOT / "images"
OUT = ROOT / "deploy/payloads/articles"
BASE_UPLOAD = "/wp-content/uploads/"
SITE_URL = "https://warpstorm.online"

WORKBENCH_SLUGS = {
    "3d-printed-terrain",
    "airbrush-for-beginners",
    "best-hobby-tools",
    "easy-weathering-techniques",
    "glowing-plasma-effects",
    "kitbashing-guide",
    "object-source-lighting",
    "rust-and-battle-damage",
    "wet-palette-diy",
}

CATS = {
    "01-best-warhammer-40k-army-for-beginners": ["Guides"],
    "02-how-to-start-warhammer-40k": ["Guides"],
    "03-best-warhammer-40k-starter-set": ["Guides"],
    "04-space-marines-beginner-army-guide": ["Armies"],
    "05-necrons-beginner-army-guide": ["Armies"],
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(s: str) -> str:
    return esc(s).replace('"', "&quot;")


def strip_md(s: str) -> str:
    s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def resolve_image_dims(src: str) -> tuple[int, int]:
    rel = src
    if rel.startswith(BASE_UPLOAD):
        rel = rel[len(BASE_UPLOAD) :]
    rel = rel.lstrip("/")
    cand = IMG_DIR / rel
    if cand.exists():
        with Image.open(cand) as im:
            return im.size
    if "featured/" in rel:
        return (1200, 675)
    return (1408, 768)


def inline(s: str, collected_imgs: list[str] | None = None) -> str:
    def _img(m: re.Match[str]) -> str:
        alt = esc_attr(m.group(1).strip())
        raw_src = m.group(2).strip()
        src = raw_src if raw_src.startswith(("http://", "https://", "/")) else f"{BASE_UPLOAD}{raw_src}"
        w, h = resolve_image_dims(raw_src)
        if collected_imgs is not None:
            collected_imgs.append(src)
        return (
            f'<figure class="wp-block-image"><img src="{esc_attr(src)}" alt="{alt}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"/></figure>'
        )

    s = esc(s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", _img, s)
    s = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>',
        s,
    )
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def cell(s: str) -> str:
    return inline(s.strip())


def heading_id_attr(heading_text: str) -> str:
    low = heading_text.lower()
    if any(
        k in low
        for k in (
            "recommended ",
            "product roundup",
            "equipment",
            "hobby supplies",
            "printers and filaments",
        )
    ):
        return ' id="gear"'
    if "three starter boxes at a glance" in low:
        return ' id="compare"'
    return ""


def extract_faqs(lines: list[str]) -> list[dict[str, Any]]:
    faqs: list[dict[str, Any]] = []
    in_faq = False
    cur_q: str | None = None
    cur_a: list[str] = []

    def _flush() -> None:
        nonlocal cur_q, cur_a
        if cur_q and cur_a:
            faqs.append(
                {
                    "@type": "Question",
                    "name": strip_md(cur_q),
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": strip_md(" ".join(cur_a)),
                    },
                }
            )
        cur_q = None
        cur_a = []

    for raw in lines:
        st = raw.strip()
        if st.startswith("## "):
            if in_faq:
                _flush()
                break
            if st[3:].strip().lower().startswith("faq"):
                in_faq = True
            continue
        if not in_faq or not st:
            continue
        if st.startswith("### "):
            _flush()
            cur_q = st[4:].strip()
        elif re.match(r"^\*\*[^*]+\*\*$", st):
            _flush()
            cur_q = st[2:-2].strip()
        elif cur_q:
            cur_a.append(st)

    _flush()
    return faqs


def extract_howto_steps(lines: list[str]) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    cur_heading: str | None = None
    cur_buf: list[str] = []

    skip_prefixes = (
        "faq",
        "continue",
        "recommended",
        "product roundup",
        "troubleshooting",
        "what you need",
        "essential tools",
    )

    def _flush() -> None:
        nonlocal cur_heading, cur_buf
        if cur_heading and cur_buf:
            low = cur_heading.lower()
            if not any(low.startswith(p) for p in skip_prefixes):
                text = strip_md(" ".join(cur_buf))
                if len(text) >= 40:
                    steps.append(
                        {
                            "@type": "HowToStep",
                            "position": len(steps) + 1,
                            "name": strip_md(cur_heading),
                            "text": text[:500],
                        }
                    )
        cur_heading = None
        cur_buf = []

    for raw in lines:
        st = raw.strip()
        if st.startswith("# "):
            continue
        if re.match(r"^\*URL:.*Primary keyword:.*\*$", st, flags=re.I):
            continue
        if st.startswith("## "):
            _flush()
            cur_heading = st[3:].strip()
            continue
        if st.startswith("### ") and cur_heading and "trinity" in cur_heading.lower():
            # Allow substeps under Holy Trinity
            _flush()
            cur_heading = st[4:].strip()
            continue
        if cur_heading and st and not st.startswith(("|", ">", "![", "---")):
            cur_buf.append(re.sub(r"^(-\s+|\d+\.\s+)", "", st))

    _flush()
    return steps


def build_json_ld(
    lines: list[str],
    title: str,
    slug: str,
    excerpt: str,
    image_srcs: list[str],
    is_workbench: bool,
) -> str:
    abs_images = [
        src if src.startswith("http") else f"{SITE_URL}{src}" for src in image_srcs
    ]
    if not abs_images:
        abs_images = [f"{SITE_URL}/wp-content/uploads/featured/{slug}.webp"]

    graph: list[dict[str, Any]] = [
        {
            "@type": "Article",
            "headline": title,
            "description": excerpt,
            "image": abs_images,
            "author": {"@type": "Organization", "name": "Warpstorm"},
            "publisher": {
                "@type": "Organization",
                "name": "Warpstorm",
                "url": SITE_URL,
            },
            "mainEntityOfPage": {
                "@type": "WebPage",
                "@id": f"{SITE_URL}/{slug}/",
            },
        }
    ]

    faqs = extract_faqs(lines)
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": faqs})

    if is_workbench:
        steps = extract_howto_steps(lines)
        if steps:
            graph.append(
                {
                    "@type": "HowTo",
                    "name": title,
                    "description": excerpt,
                    "image": abs_images[0],
                    "step": steps,
                }
            )

    payload = {"@context": "https://schema.org", "@graph": graph}
    return '<script type="application/ld+json">\n' + json.dumps(payload, ensure_ascii=False, indent=2) + "\n</script>"


def convert(text: str, slug: str = "", is_workbench: bool = False) -> tuple[str, str, str]:
    lines = text.splitlines()
    out: list[str] = []
    collected_imgs: list[str] = []
    title = ""
    excerpt_src = ""
    i, n = 0, len(lines)

    while i < n:
        st = lines[i].strip()
        if not st:
            i += 1
            continue
        if st.startswith("# ") and not title:
            title = st[2:].strip()
            i += 1
            continue
        if re.match(r"^\*URL:.*Primary keyword:.*\*$", st, flags=re.I):
            i += 1
            continue
        if st.startswith("### "):
            out.append(f"<h3>{inline(st[4:], collected_imgs)}</h3>")
            i += 1
            continue
        if st.startswith("## "):
            htext = st[3:].strip()
            attr = heading_id_attr(htext)
            out.append(f"<h2{attr}>{inline(htext, collected_imgs)}</h2>")
            i += 1
            continue
        if st == "---":
            out.append('<hr class="wp-block-separator has-alpha-channel-opacity"/>')
            i += 1
            continue
        if st.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f'<blockquote class="wp-block-quote"><p>{inline(" ".join(buf), collected_imgs)}</p></blockquote>')
            continue
        if st.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            body = [r for k, r in enumerate(rows) if k != 1]
            if not body:
                continue
            ncols = len(body[0].strip("|").split("|"))
            thead = ""
            tbody_rows = []
            for k, r in enumerate(body):
                cells = [cell(c) for c in r.strip("|").split("|")]
                if len(cells) < ncols:
                    cells += [""] * (ncols - len(cells))
                if k == 0:
                    thead = "<thead><tr>" + "".join(f"<th>{c}</th>" for c in cells[:ncols]) + "</tr></thead>"
                else:
                    tbody_rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells[:ncols]) + "</tr>")
            table_html = f'<table>{thead}<tbody>{"".join(tbody_rows)}</tbody></table>'
            out.append(f'<figure class="wp-block-table">{table_html}</figure>')
            continue
        if st.startswith("- "):
            buf = []
            while i < n and lines[i].strip().startswith("- "):
                buf.append(f"<li>{inline(lines[i].strip()[2:], collected_imgs)}</li>")
                i += 1
            out.append(f'<ul>{"".join(buf)}</ul>')
            continue
        if re.match(r"^\d+\.\s+", st):
            buf = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                buf.append(f"<li>{inline(item, collected_imgs)}</li>")
                i += 1
            out.append(f'<ol>{"".join(buf)}</ol>')
            continue

        buf = [st]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if not nxt or re.match(r"^(#|\||- |\d+\.\s+|>|!\[|---$)", nxt):
                break
            buf.append(nxt)
            i += 1
        p = inline(" ".join(buf), collected_imgs)
        if "Short answer:" in p and not excerpt_src:
            excerpt_src = re.sub(r"<[^>]+>", "", p).replace("Short answer:", "").strip()
        if p.startswith("<figure") and p.endswith("</figure>"):
            out.append(p)
        else:
            out.append(f"<p>{p}</p>")

    ex = excerpt_src or ""
    if len(ex) > 290:
        ex = ex[:290].rsplit(" ", 1)[0] + " …"

    if slug:
        out.append(build_json_ld(lines, title, slug, ex, collected_imgs, is_workbench))

    return title, "\n".join(out), ex


def build_all() -> dict[str, Any]:
    written = []
    OUT.mkdir(parents=True, exist_ok=True)

    # Beginner articles -> html/*.html and deploy/payloads/articles/*.json
    for path in sorted(ART.glob("0[1-5]*.md")):
        base = path.stem
        slug = re.sub(r"^\d+-", "", base)
        text = path.read_text(encoding="utf-8")
        title, html, ex = convert(text, slug=slug, is_workbench=False)
        html_out = HTML_DIR / f"{base}.html"
        html_out.write_text(html + "\n", encoding="utf-8")
        payload = {
            "title": title,
            "slug": slug,
            "status": "draft",
            "content": html,
            "excerpt": ex,
            "categories": CATS.get(base, ["Guides"]),
        }
        p_out = OUT / f"{slug}.json"
        p_out.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        written.append({"file": str(html_out.relative_to(ROOT)), "title": title, "html_bytes": len(html)})

    # Workbench + Lore articles -> html-v2/*.html
    for path in sorted(ART_V2.glob("*.md")):
        slug = path.stem
        text = path.read_text(encoding="utf-8")
        title, html, _ = convert(text, slug=slug, is_workbench=(slug in WORKBENCH_SLUGS))
        html_out = HTML_V2_DIR / f"{slug}.html"
        html_out.write_text(html + "\n", encoding="utf-8")
        written.append({"file": str(html_out.relative_to(ROOT)), "title": title, "html_bytes": len(html)})

    return {"written": written}


def main(_input=None):
    return build_all()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Warpstorm Markdown articles to HTML + JSON-LD.")
    parser.add_argument("--all", action="store_true", help="Regenerate all beginner and v2 HTML files.")
    _ = parser.parse_args()
    res = build_all()
    print(f"Generated {len(res['written'])} HTML files.")
