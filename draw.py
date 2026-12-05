#!/usr/bin/env python3
"""Draw entry.png: a front-page summary of world news for 5 December 2026.

Deterministic: no clock, no randomness, no network. Output is a fixed
1024x1024 PNG.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 18, 18)
GREY = (96, 90, 80)
RULE = (180, 172, 156)
DARK = (32, 30, 28)
GOLD = (176, 132, 30)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill, spacing=6):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def atom_icon(draw, cx, cy, r, colour):
    # Radiation trefoil: three 60-degree sectors around a centre disc.
    for start in (270, 30, 150):
        draw.pieslice(
            [cx - r, cy - r, cx + r, cy + r],
            start=start,
            end=start + 60,
            fill=colour,
        )
    draw.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28], fill=BG)
    draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=colour)


def draw():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 36
    right = W - mx

    # ---------- Masthead ----------
    d.text((mx, 26), "THE WORLD TODAY", font=font(SERIF_B, 66), fill=INK)
    d.line([(mx, 108), (right, 108)], fill=INK, width=3)
    d.line([(mx, 113), (right, 113)], fill=INK, width=1)
    d.text((mx, 122), "Saturday, 5 December 2026", font=font(SERIF_B, 26), fill=RED)
    d.text((right, 122), "WORLD NEWS  •  ONE IMAGE", font=font(SANS_B, 20), fill=GREY, anchor="ra")

    # ---------- Lead story: Sarov ----------
    ly = 160
    d.text((mx, ly), "LEAD STORY", font=font(SANS_B, 18), fill=RED)
    d.text((mx, ly + 24), "BLAST AT RUSSIA'S", font=font(SERIF_B, 42), fill=INK)
    d.text((mx, ly + 68), "NUCLEAR HEART", font=font(SERIF_B, 42), fill=INK)
    d.text((mx, ly + 112), "KILLS FIVE", font=font(SERIF_B, 42), fill=RED)
    lead_w = 600
    y = ly + 168
    y = para(
        d,
        (mx, y),
        "An explosion and fire at the secretive Sarov nuclear-weapons "
        "research centre killed five staff on Thursday evening. Officials "
        "blame a gunpowder charge that detonated by itself; radiation "
        "levels are normal.",
        font(SANS, 20),
        lead_w,
        INK,
    )
    d.text(
        (mx, y + 6),
        "SAROV, RUSSIA  •  ROSATOM  •  AP / REUTERS",
        font=font(SANS_B, 16),
        fill=GREY,
    )
    # Radiation icon on the right of the lead
    atom_icon(d, 872, 290, 72, RED)
    d.text((810, 378), "VNIIEF, SAROV", font=font(SANS_B, 16), fill=GREY, anchor="ma")

    d.line([(mx, 460), (right, 460)], fill=RULE, width=2)

    # ---------- 2x2 grid ----------
    cells = [
        (
            "KYIV UNDER FIRE",
            "Russian drone strikes killed at least 25 people across "
            "Ukraine on Wednesday. A drone blast in central Kyiv damaged "
            "the German embassy and the National Opera House.",
            "embassy",
        ),
        (
            "BITCOIN BELOW $50,000",
            "Bitcoin fell under $50,000 for the first time in months as "
            "mounting encryption-security worries sent crypto fear to a "
            "record low.",
            "coin",
        ),
        (
            "US JOBS SHOCK",
            "America unexpectedly lost jobs in November, yet unemployment "
            "fell to 4%. The mixed report complicates the Federal "
            "Reserve's next rate decision.",
            "chart",
        ),
        (
            "INDIA RAISES RATES",
            "The Reserve Bank of India lifted its repo rate by 50 basis "
            "points to 6% to tame inflation, its sharpest move in the "
            "current cycle.",
            "bank",
        ),
    ]
    gx, gy = mx, 478
    cw, ch = 468, 176
    gap = 16
    for i, (head, body, kind) in enumerate(cells):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=RULE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 8], fill=RED)
        tx = cx + 16
        ty = cy + 20
        d.text((tx, ty), head, font=font(SERIF_B, 24), fill=INK)
        para(d, (tx, ty + 38), body, font(SANS, 18), cw - 132, INK, spacing=4)
        # small icon at right
        ix, iy = cx + cw - 62, cy + 128
        if kind == "embassy":
            d.rectangle([ix - 26, iy - 8, ix + 26, iy + 26], outline=INK, width=3)
            d.polygon([(ix - 32, iy - 8), (ix, iy - 30), (ix + 32, iy - 8)], outline=INK, width=3)
            d.line([(ix, iy - 30), (ix, iy - 44)], fill=INK, width=3)
        elif kind == "coin":
            d.ellipse([ix - 30, iy - 30, ix + 30, iy + 30], outline=GOLD, width=4)
            d.text((ix, iy - 22), "B", font=font(SANS_B, 42), fill=GOLD, anchor="ma")
        elif kind == "chart":
            bars = [14, 26, 20, 38]
            for j, bh in enumerate(bars):
                d.rectangle(
                    [ix - 34 + j * 18, iy + 24 - bh, ix - 20 + j * 18, iy + 24],
                    fill=RED if j == 3 else INK,
                )
        elif kind == "bank":
            d.polygon([(ix - 34, iy), (ix, iy - 30), (ix + 34, iy)], outline=INK, width=3)
            for j in (-22, 0, 22):
                d.line([(ix + j, iy + 4), (ix + j, iy + 26)], fill=INK, width=3)
            d.line([(ix - 34, iy + 30), (ix + 34, iy + 30)], fill=INK, width=3)

    d.line([(mx, 858), (right, 858)], fill=RULE, width=2)

    # ---------- Bottom band ----------
    by = 868
    d.rectangle([mx, by, right, 982], fill=DARK)
    d.text((mx + 18, by + 12), "ALSO TODAY", font=font(SANS_B, 18), fill=(232, 196, 90))
    para(
        d,
        (mx + 18, by + 42),
        "CHESS: Gukesh drew Game 9 with Sindarov; Sindarov keeps a "
        "two-point lead at the World Championship.",
        font(SANS, 18),
        430,
        (240, 236, 226),
        spacing=4,
    )
    para(
        d,
        (mx + 500, by + 42),
        "WASHINGTON: Ex-Trump adviser John Bolton was sentenced to six "
        "months in prison for keeping classified documents.",
        font(SANS, 18),
        430,
        (240, 236, 226),
        spacing=4,
    )
    d.text(
        (mx, 994),
        "Sources: AP, Reuters, BBC, WSJ, The Hindu  •  Compiled 5 December 2026",
        font=font(SANS, 15),
        fill=GREY,
    )

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    draw()
    print("entry.png written")
