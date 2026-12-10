#!/usr/bin/env python3
"""Convert 12 beginner JPGs to <=95 KB WebP and generate 12 non-GW 1200x675 featured WebPs."""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
IMAGES_DIR = ROOT / "images"
FEATURED_DIR = IMAGES_DIR / "featured"

MAX_BEGINNER_BYTES = 95 * 1024
MAX_FEATURED_BYTES = 100 * 1024


def save_webp_under_limit(img: Image.Image, dest: Path, max_bytes: int) -> int:
    rgb = img.convert("RGB")
    for q in (86, 80, 74, 68, 62, 56, 50, 44, 38):
        rgb.save(dest, format="WEBP", quality=q, method=6)
        size = dest.stat().st_size
        if size <= max_bytes:
            return size
    # Fallback resize-free lower quality if needed
    for q in (32, 26, 20):
        rgb.save(dest, format="WEBP", quality=q, method=6)
        size = dest.stat().st_size
        if size <= max_bytes:
            return size
    return dest.stat().st_size


def convert_beginner_images() -> list[tuple[str, int]]:
    results = []
    for jpg in sorted(IMAGES_DIR.glob("IMAGE-*.jpg")):
        webp = jpg.with_suffix(".webp")
        with Image.open(jpg) as im:
            rgb = im.convert("RGB")
            if rgb.size != (1408, 768):
                rgb = rgb.resize((1408, 768), Image.Resampling.LANCZOS)
            size = save_webp_under_limit(rgb, webp, MAX_BEGINNER_BYTES)
        results.append((webp.name, size))
    return results


def make_base_canvas(seed: int, bg_top=(11, 7, 16), bg_bot=(21, 16, 31)) -> Image.Image:
    w, h = 1200, 675
    img = Image.new("RGB", (w, h), bg_top)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        r = int(bg_top[0] * (1 - t) + bg_bot[0] * t)
        g = int(bg_top[1] * (1 - t) + bg_bot[1] * t)
        b = int(bg_top[2] * (1 - t) + bg_bot[2] * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b))

    rng = random.Random(seed)
    # Subtle atmospheric dust/stars
    for _ in range(260):
        x = rng.randint(0, w - 1)
        y = rng.randint(0, h - 1)
        v = rng.randint(25, 95)
        draw.point((x, y), fill=(v, v, min(255, v + 20)))
    return img


def add_glow(base: Image.Image, center: tuple[int, int], radius: int, color: tuple[int, int, int], intensity: float = 0.85) -> Image.Image:
    layer = Image.new("RGB", base.size, (0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center
    for step in range(8, 0, -1):
        frac = step / 8.0
        r = int(radius * frac)
        c = tuple(int(ch * (1.0 - frac * 0.75) * intensity) for ch in color)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    layer = layer.filter(ImageFilter.GaussianBlur(radius=max(12, radius // 4)))
    # Additive screen blend
    b_px = base.load()
    l_px = layer.load()
    w, h = base.size
    for y in range(h):
        for x in range(w):
            br, bg, bb = b_px[x, y]
            lr, lg, lb = l_px[x, y]
            b_px[x, y] = (min(255, br + lr), min(255, bg + lg), min(255, bb + lb))
    return base


def draw_panel_lines(draw: ImageDraw.ImageDraw, w: int, h: int, color=(61, 44, 82)) -> None:
    for x in range(120, w, 240):
        draw.line([(x, 0), (x, h)], fill=color, width=1)
    for y in range(112, h, 225):
        draw.line([(0, y), (w, y)], fill=color, width=1)


def gen_featured(slug: str) -> Image.Image:
    w, h = 1200, 675
    seed = sum((i + 1) * ord(c) for i, c in enumerate(slug))
    rng = random.Random(seed)

    if slug == "glowing-plasma-effects":
        img = make_base_canvas(seed, (9, 8, 18), (18, 15, 32))
        img = add_glow(img, (600, 338), 280, (0, 220, 255), 0.75)
        img = add_glow(img, (600, 338), 150, (180, 255, 255), 0.9)
        d = ImageDraw.Draw(img)
        for i in range(-4, 5):
            x = 600 + i * 54
            d.rounded_rectangle([x - 18, 235, x + 18, 440], radius=14, fill=(10, 45, 60), outline=(0, 240, 255), width=2)
            d.rounded_rectangle([x - 8, 260, x + 8, 415], radius=7, fill=(210, 255, 255))
        d.rectangle([160, 470, 1040, 520], fill=(22, 18, 34), outline=(61, 44, 82), width=2)

    elif slug == "easy-weathering-techniques":
        img = make_base_canvas(seed, (22, 19, 28), (12, 10, 16))
        d = ImageDraw.Draw(img)
        draw_panel_lines(d, w, h, (55, 48, 66))
        # Vertical grime streaks
        for _ in range(55):
            x = rng.randint(60, w - 60)
            y1 = rng.randint(80, 320)
            y2 = y1 + rng.randint(100, 300)
            d.line([(x, y1), (x, y2)], fill=(rng.randint(35, 65), rng.randint(25, 42), rng.randint(20, 35)), width=rng.randint(2, 5))
        # Sponge stippling along edges
        for _ in range(380):
            x = rng.choice([rng.randint(100, 1100)])
            y = rng.choice([112, 337, 562]) + rng.randint(-14, 14)
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(164, 92, 48))

    elif slug == "rust-and-battle-damage":
        img = make_base_canvas(seed, (24, 14, 16), (12, 10, 16))
        img = add_glow(img, (420, 320), 230, (196, 109, 62), 0.55)
        img = add_glow(img, (800, 410), 190, (165, 75, 32), 0.5)
        d = ImageDraw.Draw(img)
        draw_panel_lines(d, w, h, (72, 44, 38))
        # Diagonal metallic gouges and chips
        for _ in range(18):
            x1 = rng.randint(120, 1000)
            y1 = rng.randint(90, 540)
            dx = rng.randint(45, 130)
            dy = rng.randint(-35, 35)
            d.line([(x1, y1), (x1 + dx, y1 + dy)], fill=(45, 22, 14), width=8)
            d.line([(x1 + 2, y1 - 2), (x1 + dx + 2, y1 + dy - 2)], fill=(215, 222, 232), width=2)
        for rx, ry in [(240, 160), (960, 160), (240, 515), (960, 515)]:
            d.ellipse([rx - 10, ry - 10, rx + 10, ry + 10], fill=(80, 74, 86), outline=(196, 109, 62), width=2)

    elif slug == "object-source-lighting":
        img = make_base_canvas(seed, (7, 5, 12), (14, 10, 22))
        img = add_glow(img, (320, 300), 340, (255, 138, 42), 0.75)
        img = add_glow(img, (860, 360), 260, (0, 210, 255), 0.5)
        d = ImageDraw.Draw(img)
        # Faceted monolith silhouette catching directional light
        d.polygon([(520, 580), (620, 130), (740, 180), (690, 580)], fill=(38, 28, 48), outline=(140, 95, 70))
        d.polygon([(520, 580), (620, 130), (595, 145), (495, 580)], fill=(215, 118, 48))
        d.polygon([(740, 180), (775, 220), (725, 580), (690, 580)], fill=(20, 95, 125))

    elif slug == "kitbashing-guide":
        img = make_base_canvas(seed, (10, 18, 24), (8, 12, 18))
        d = ImageDraw.Draw(img)
        # Cutting mat grid (no text/numbers)
        for x in range(0, w, 40):
            d.line([(x, 0), (x, h)], fill=(20, 45, 56), width=1)
        for y in range(0, h, 40):
            d.line([(0, y), (w, y)], fill=(20, 45, 56), width=1)
        # Modular silhouette assembly shapes + copper pins
        d.rounded_rectangle([240, 180, 480, 480], radius=12, fill=(24, 30, 42), outline=(0, 240, 255), width=2)
        d.polygon([(560, 160), (740, 220), (740, 460), (560, 510)], fill=(30, 26, 46), outline=(138, 63, 252), width=2)
        d.rectangle([820, 240, 980, 420], fill=(34, 24, 28), outline=(196, 109, 62), width=2)
        d.line([(480, 330), (560, 330)], fill=(196, 109, 62), width=4)
        d.line([(740, 330), (820, 330)], fill=(0, 240, 255), width=4)

    elif slug == "3d-printed-terrain":
        img = make_base_canvas(seed, (12, 12, 22), (20, 18, 30))
        img = add_glow(img, (600, 420), 260, (0, 240, 255), 0.45)
        d = ImageDraw.Draw(img)
        # Architectural gothic/industrial arch & stepped ruin walls
        d.rectangle([180, 160, 360, 560], fill=(32, 30, 44), outline=(85, 80, 110), width=2)
        d.rectangle([840, 200, 1020, 560], fill=(32, 30, 44), outline=(85, 80, 110), width=2)
        d.rectangle([360, 240, 840, 560], fill=(24, 22, 34), outline=(65, 62, 88), width=2)
        d.chord([440, 290, 760, 660], 180, 360, fill=(11, 9, 18), outline=(0, 240, 255), width=2)
        # Subtle FDM layer lines across terrain walls
        for y in range(168, 560, 8):
            d.line([(182, y), (1018, y)], fill=(38, 36, 52), width=1)

    elif slug == "best-hobby-tools":
        img = make_base_canvas(seed, (14, 11, 22), (8, 7, 13))
        img = add_glow(img, (600, 180), 340, (240, 246, 255), 0.4)
        d = ImageDraw.Draw(img)
        # Wet palette tray
        d.rounded_rectangle([180, 220, 560, 500], radius=16, fill=(24, 22, 36), outline=(138, 63, 252), width=3)
        for i, col in enumerate([(138, 63, 252), (0, 240, 255), (196, 109, 62), (210, 220, 235)]):
            cx = 250 + i * 78
            d.ellipse([cx - 26, 330, cx + 26, 382], fill=col)
        # Three fine brush silhouettes (#0, #1, #2)
        for i, dy in enumerate([230, 330, 430]):
            d.line([(650, dy + 40), (1020, dy - 35)], fill=(196, 109, 62), width=6 - i)
            d.line([(980, dy - 27), (1045, dy - 40)], fill=(225, 230, 240), width=4 - i)

    elif slug == "airbrush-for-beginners":
        img = make_base_canvas(seed, (10, 8, 18), (18, 14, 28))
        img = add_glow(img, (720, 340), 310, (138, 63, 252), 0.65)
        img = add_glow(img, (720, 260), 210, (0, 240, 255), 0.55)
        d = ImageDraw.Draw(img)
        # Smooth zenithal spray cone from top-left toward shaded sphere
        d.polygon([(140, 120), (880, 180), (760, 520)], fill=(28, 22, 44))
        for r in range(170, 10, -4):
            t = 1 - (r / 170)
            c = (int(30 + 180 * t), int(35 + 195 * t), int(65 + 190 * t))
            d.ellipse([720 - r, 360 - r, 720 + r, 360 + r], fill=c)

    elif slug == "what-is-the-warpstorm":
        img = make_base_canvas(seed, (8, 4, 16), (16, 8, 28))
        img = add_glow(img, (600, 338), 360, (138, 63, 252), 0.85)
        img = add_glow(img, (620, 320), 220, (0, 240, 255), 0.75)
        d = ImageDraw.Draw(img)
        # Swirling cosmic rift arcs (no text)
        for i in range(18):
            ang = i * 0.35
            rx = 120 + i * 22
            ry = 60 + i * 12
            col = (0, 240, 255) if i % 2 == 0 else (177, 74, 238)
            d.arc([600 - rx, 338 - ry, 600 + rx, 338 + ry], start=int(math.degrees(ang)), end=int(math.degrees(ang) + 150), fill=col, width=3)

    elif slug == "warp-travel-explained":
        img = make_base_canvas(seed, (6, 8, 18), (12, 16, 32))
        for bx, by in [(240, 440), (600, 320), (960, 210)]:
            img = add_glow(img, (bx, by), 150, (0, 240, 255), 0.7)
        d = ImageDraw.Draw(img)
        # Shifting energy lanes between three beacon nodes
        for offset in (-28, -10, 0, 14, 30):
            pts = [(100, 500 + offset), (380, 400 + offset), (600, 320 + offset // 2), (840, 250 - offset), (1100, 160 - offset)]
            d.line(pts, fill=(138, 63, 252) if offset else (0, 240, 255), width=2 if offset else 3)
        for bx, by in [(240, 440), (600, 320), (960, 210)]:
            d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(230, 255, 255))

    elif slug == "chaotic-factions":
        img = make_base_canvas(seed, (10, 8, 14), (16, 12, 24))
        img = add_glow(img, (220, 338), 220, (196, 109, 62), 0.7)
        img = add_glow(img, (600, 338), 220, (0, 240, 255), 0.65)
        img = add_glow(img, (980, 338), 220, (177, 74, 238), 0.75)
        d = ImageDraw.Draw(img)
        # Three distinct geometric monolith pillars (no franchise icons)
        d.rectangle([120, 120, 320, 555], outline=(196, 109, 62), width=3)
        d.polygon([(600, 110), (720, 338), (600, 565), (480, 338)], outline=(0, 240, 255), width=3)
        d.ellipse([860, 218, 1100, 458], outline=(177, 74, 238), width=3)

    elif slug == "lost-expedition-stories":
        img = make_base_canvas(seed, (7, 6, 14), (18, 12, 28))
        img = add_glow(img, (600, 360), 300, (138, 63, 252), 0.6)
        d = ImageDraw.Draw(img)
        # Seven drifting hull silhouettes fading into the storm
        for idx in range(7):
            cx = 160 + idx * 145
            cy = 240 + int(math.sin(idx * 0.9) * 90)
            scale = 1.0 - idx * 0.05
            hl = int(52 * scale)
            hw = int(14 * scale)
            d.polygon([(cx - hl, cy), (cx + hl, cy - hw // 2), (cx + hl - 10, cy + hw), (cx - hl + 12, cy + hw)],
                      fill=(35, 30, 48), outline=(0, 240, 255) if idx == 6 else (138, 63, 252))
            d.line([(cx - hl - 60, cy + 3), (cx - hl, cy + 3)], fill=(80, 55, 130), width=1)

    elif slug == "wet-palette-diy":
        img = make_base_canvas(seed, (10, 8, 18), (18, 13, 28))
        img = add_glow(img, (580, 355), 310, (0, 220, 255), 0.42)
        img = add_glow(img, (440, 320), 260, (138, 63, 252), 0.48)
        d = ImageDraw.Draw(img)
        # Subtle workbench grid
        for x in range(0, w, 48):
            d.line([(x, 0), (x, h)], fill=(24, 19, 36), width=1)
        for y in range(0, h, 48):
            d.line([(0, y), (w, y)], fill=(24, 19, 36), width=1)

        # Layer 1: Dark airtight tray base (bottom isometric/angled card)
        d.rounded_rectangle([180, 400, 960, 560], radius=18, fill=(24, 19, 38), outline=(138, 63, 252), width=3)
        d.rounded_rectangle([205, 420, 935, 540], radius=12, fill=(17, 13, 27), outline=(61, 44, 82), width=2)

        # Layer 2: Hydrated sponge slab + copper antimicrobial disc
        d.rounded_rectangle([225, 345, 915, 475], radius=12, fill=(24, 48, 72), outline=(0, 210, 245), width=2)
        for sx in range(250, 900, 28):
            for sy in range(365, 462, 22):
                if (sx + sy) % 3 == 0:
                    d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(40, 92, 128))
        # Copper antimicrobial disc tucked in sponge corner
        d.ellipse([785, 372, 875, 452], fill=(168, 86, 44), outline=(228, 148, 92), width=3)
        d.ellipse([802, 388, 858, 436], fill=(196, 109, 62), outline=(242, 180, 128), width=1)

        # Upward vapor-hydration micro-droplets between sponge and parchment
        for dx in range(275, 760, 58):
            d.line([(dx, 355), (dx, 305)], fill=(0, 240, 255), width=2)
            d.polygon([(dx, 296), (dx - 6, 309), (dx + 6, 309)], fill=(0, 240, 255))

        # Layer 3: Semi-permeable unbleached parchment membrane
        d.polygon([(210, 165), (930, 165), (960, 295), (240, 295)], fill=(216, 206, 224), outline=(166, 155, 184), width=2)
        d.polygon([(905, 165), (930, 165), (955, 220)], fill=(178, 164, 198))

        # Blended acrylic paint wells + gradient smear on parchment
        swatches = [
            (315, 225, 36, (138, 63, 252)),
            (435, 232, 32, (0, 225, 255)),
            (565, 226, 34, (196, 109, 62)),
            (695, 234, 30, (238, 228, 248)),
        ]
        for px, py, pr, col in swatches:
            d.ellipse([px - pr - 6, py - pr // 2 - 4, px + pr + 6, py + pr // 2 + 4], fill=(190, 180, 204))
            d.ellipse([px - pr, py - pr // 2, px + pr, py + pr // 2], fill=col)

        # Smooth wet-blend ribbon between cyan and violet
        for step in range(44):
            t = step / 43.0
            rx = int(345 + t * 115)
            ry = 258
            rc = (int(138 * (1 - t) + 0 * t), int(63 * (1 - t) + 225 * t), int(252 * (1 - t) + 255 * t))
            d.ellipse([rx - 10, ry - 7, rx + 10, ry + 7], fill=rc)

        # Precision brush handle silhouette resting right
        d.line([(975, 505), (1095, 155)], fill=(196, 109, 62), width=10)
        d.line([(1082, 192), (1106, 122)], fill=(220, 228, 240), width=7)
        d.line([(1100, 138), (1114, 98)], fill=(0, 240, 255), width=3)

    elif slug == "the-beacons":
        img = make_base_canvas(seed, (7, 5, 14), (16, 10, 30))
        img = add_glow(img, (600, 220), 340, (138, 63, 252), 0.65)
        for bx, by, rad in [(250, 270, 145), (600, 185, 185), (950, 295, 145)]:
            img = add_glow(img, (bx, by), rad, (0, 240, 255), 0.72)

        d = ImageDraw.Draw(img)
        # Swirling rift harmonic arcs in deep space
        for idx in range(9):
            rx = 220 + idx * 55
            ry = 75 + idx * 24
            col = (138, 63, 252) if idx % 2 == 0 else (45, 125, 165)
            d.arc([600 - rx, 190 - ry, 600 + rx, 190 + ry], start=190, end=355, fill=col, width=2)

        # Triangulation beams linking the three Anchor Beacon spires
        nodes = [(250, 270), (600, 185), (950, 295)]
        for i in range(len(nodes)):
            x1, y1 = nodes[i]
            x2, y2 = nodes[(i + 1) % len(nodes)]
            d.line([(x1, y1), (x2, y2)], fill=(0, 240, 255), width=3)
            d.line([(x1, y1 + 4), (x2, y2 + 4)], fill=(177, 74, 238), width=1)

        # Three dark-industrial orbital monolith spires (no text, no GW icons)
        spire_specs = [
            (250, 270, 42, 620),
            (600, 185, 56, 650),
            (950, 295, 42, 620),
        ]
        for cx, core_y, half_w, bottom_y in spire_specs:
            # Outer hull tower
            d.polygon(
                [
                    (cx - half_w // 2, core_y + 30),
                    (cx + half_w // 2, core_y + 30),
                    (cx + half_w, bottom_y),
                    (cx - half_w, bottom_y),
                ],
                fill=(22, 18, 34),
                outline=(78, 58, 108),
            )
            # Crown prongs framing the beacon core
            d.polygon([(cx - half_w // 2, core_y + 30), (cx - half_w // 2 - 12, core_y - 42), (cx - 12, core_y - 12)], fill=(30, 24, 46), outline=(196, 109, 62))
            d.polygon([(cx + half_w // 2, core_y + 30), (cx + half_w // 2 + 12, core_y - 42), (cx + 12, core_y - 12)], fill=(30, 24, 46), outline=(196, 109, 62))
            # Copper structural bands
            for band_y in range(core_y + 85, bottom_y - 40, 75):
                d.line([(cx - half_w + 10, band_y), (cx + half_w - 10, band_y)], fill=(196, 109, 62), width=3)
            # Luminous cyan resonance core
            d.ellipse([cx - 22, core_y - 22, cx + 22, core_y + 22], fill=(0, 220, 255), outline=(220, 255, 255), width=2)
            d.ellipse([cx - 10, core_y - 10, cx + 10, core_y + 10], fill=(235, 255, 255))

    else:
        img = make_base_canvas(seed)

    return img


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Convert beginner JPGs and generate featured WebP images.")
    parser.add_argument("--slug", action="append", help="Generate only the specified featured slug(s).")
    parser.add_argument("--skip-beginner", action="store_true", help="Skip beginner JPG->WebP conversion.")
    args = parser.parse_args()

    FEATURED_DIR.mkdir(parents=True, exist_ok=True)
    if not args.skip_beginner:
        beg = convert_beginner_images()
        print(f"Converted {len(beg)} beginner images to WebP:")
        for name, sz in beg:
            print(f"  {name}: {sz} bytes")

    all_slugs = [
        "3d-printed-terrain",
        "airbrush-for-beginners",
        "best-hobby-tools",
        "easy-weathering-techniques",
        "glowing-plasma-effects",
        "kitbashing-guide",
        "object-source-lighting",
        "rust-and-battle-damage",
        "wet-palette-diy",
        "chaotic-factions",
        "lost-expedition-stories",
        "the-beacons",
        "warp-travel-explained",
        "what-is-the-warpstorm",
    ]
    slugs = args.slug if args.slug else all_slugs
    wave6_slugs = {"wet-palette-diy", "the-beacons"}
    print(f"Generated {len(slugs)} featured WebP images:")
    for slug in slugs:
        im = gen_featured(slug)
        out = FEATURED_DIR / f"{slug}.webp"
        limit = 97 * 1024 if slug in wave6_slugs else MAX_FEATURED_BYTES
        sz = save_webp_under_limit(im, out, limit)
        print(f"  featured/{slug}.webp: {im.size} {im.mode} {sz} bytes")
        if slug in wave6_slugs:
            root_out = IMAGES_DIR / f"{slug}.webp"
            root_sz = save_webp_under_limit(im, root_out, limit)
            print(f"  {slug}.webp: {im.size} {im.mode} {root_sz} bytes")


if __name__ == "__main__":
    main()

