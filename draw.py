#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed strings, fixed geometry, no randomness, no network,
no system time. Run: python3 draw.py  ->  writes entry.png next to itself.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (163, 22, 33)
NAVY = (31, 78, 121)
GOLD = (201, 162, 39)
SLATE = (51, 65, 85)
LIGHT = (233, 228, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, text, cx, y, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame: double rule.
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=1)

    # ---- Masthead ----
    f_kick = font(SANS_B, 20)
    f_name = font(SERIF_B, 66)
    f_date = font(SANS_B, 26)
    centered(d, "ONE IMAGE  •  THE DAY'S NEWS FROM EVERY CONTINENT", W // 2, 36, f_kick, RED)
    centered(d, "THE WORLD TODAY", W // 2, 62, f_name, INK)
    centered(d, "FRIDAY  27  NOVEMBER  2026", W // 2, 138, f_date, INK)
    d.line([(36, 176), (W - 36, 176)], fill=INK, width=3)
    d.line([(36, 182), (W - 36, 182)], fill=INK, width=1)

    # ---- Lead story: New Zealand ----
    f_h1 = font(SERIF_B, 46)
    f_sub = font(SANS, 23)
    y = 198
    centered(d, "NEW ZEALAND HUNG:", W // 2, y, f_h1, INK)
    centered(d, "COALITION ONE SEAT SHORT", W // 2, y + 52, f_h1, RED)
    sub = "Final count gives Luxon's coalition 65 of 130 seats. Seven-seat newcomer"
    sub2 = "Opportunity — led by Qiulae Wong — now holds the balance of power."
    centered(d, sub, W // 2, y + 116, f_sub, INK)
    centered(d, sub2, W // 2, y + 146, f_sub, INK)

    # ---- 130-seat parliament bar ----
    bx, bw, by, bh = 36, W - 72, 398, 48
    seats = [
        ("National 40", 40, (31, 78, 121)),
        ("ACT 13", 13, (91, 141, 184)),
        ("NZF 12", 12, (42, 127, 111)),
        ("7", 7, (201, 162, 39)),
        ("Labour 36", 36, (192, 57, 43)),
        ("Green 17", 17, (46, 125, 50)),
        ("5", 5, (123, 31, 162)),
    ]
    x = bx
    f_bar = font(SANS_B, 14)
    for label, n, color in seats:
        seg_w = bw * n / 130.0
        d.rectangle([x, by, x + seg_w - 1, by + bh], fill=color, outline=PAPER, width=1)
        tw = d.textlength(label, font=f_bar)
        if tw <= seg_w - 6:
            d.text((x + (seg_w - tw) / 2, by + 15), label, font=f_bar, fill=(255, 255, 255))
        x += seg_w
    # Majority marker at 66/130 (red line; explained in the legend below).
    mx = bx + bw * 66 / 130.0
    d.line([(mx, by - 8), (mx, by + bh + 8)], fill=RED, width=3)
    d.polygon([(mx - 7, by - 8), (mx + 7, by - 8), (mx, by - 18)], fill=RED)
    # Legend under the bar.
    f_leg = font(SANS, 17)
    leg1 = "Coalition 65: National 40  •  ACT 13  •  NZ First 12        Opportunity 7 — kingmaker"
    leg2 = "Opposition 58: Labour 36  •  Green 17  •  Te Pati Maori 5        Red line marks 66 for a majority"
    centered(d, leg1, W // 2, by + bh + 16, f_leg, INK)
    centered(d, leg2, W // 2, by + bh + 40, f_leg, INK)
    d.line([(36, 508), (W - 36, 508)], fill=INK, width=2)

    # ---- Two middle columns: storm (left) and Gulf (right) ----
    col_y = 516
    col_h = 244
    mid_x = W // 2
    d.line([(mid_x, col_y), (mid_x, col_y + col_h)], fill=INK, width=1)

    f_h2 = font(SERIF_B, 27)
    f_body = font(SANS, 18)
    f_body_b = font(SANS_B, 18)

    # Left: Thanksgiving storm.
    lx = 36
    lw = mid_x - lx - 24
    d.text((lx, col_y), "THANKSGIVING STORM", font=f_h2, fill=NAVY)
    d.text((lx, col_y + 34), "BATTERS US EAST COAST", font=f_h2, fill=NAVY)
    body = ("More than 400 flights cancelled and 900,000 homes "
            "and businesses without power as 70 mph winds flood "
            "the coast. Macy's 100th parade postponed — a first.")
    draw_lines(d, wrap(d, body, f_body, lw), lx, col_y + 76, f_body, leading=23)

    # Storm pictogram below the text.
    sx, sy = lx + 8, col_y + 178
    d.ellipse([sx, sy, sx + 90, sy + 34], fill=SLATE)
    d.ellipse([sx + 48, sy - 14, sx + 138, sy + 30], fill=SLATE)
    d.ellipse([sx + 96, sy, sx + 170, sy + 34], fill=SLATE)
    d.rectangle([sx + 6, sy + 26, sx + 164, sy + 36], fill=SLATE)
    bolt = [(sx + 96, sy + 34), (sx + 78, sy + 54), (sx + 90, sy + 54),
            (sx + 76, sy + 70), (sx + 106, sy + 48), (sx + 94, sy + 48)]
    d.polygon(bolt, fill=(232, 184, 32))
    for rx in (sx + 10, sx + 44, sx + 140, sx + 162):
        d.line([(rx, sy + 42), (rx - 6, sy + 56)], fill=(90, 120, 160), width=3)

    # Right: Gulf escalation.
    rx = mid_x + 24
    rw = W - 36 - rx
    d.text((rx, col_y), "GULF IN FLAMES", font=f_h2, fill=RED)
    gulf = [
        ("KUWAIT", (163, 22, 33),
         "Iranian drones kill 2 Italian technicians; Tehran denies any role."),
        ("SAUDI ARABIA", (120, 72, 20),
         "Houthi strike on the Jazan refinery kills 1 worker; output halted."),
        ("GAZA", (31, 78, 121),
         "Israeli strikes kill 10 people in Gaza."),
    ]
    gy = col_y + 42
    for place, color, text in gulf:
        d.rectangle([rx, gy + 2, rx + 14, gy + 16], fill=color)
        d.text((rx + 22, gy), place, font=f_body_b, fill=INK)
        lines = wrap(d, text, f_body, rw - 22)
        draw_lines(d, lines, rx + 22, gy + 23, f_body, leading=22)
        gy += 23 + 22 * len(lines) + 6

    d.line([(36, 772), (W - 36, 772)], fill=INK, width=2)

    # ---- Also today strip ----
    ay = 786
    f_h3 = font(SANS_B, 22)
    d.text((36, ay), "ALSO ON 27 NOVEMBER", font=f_h3, fill=RED)
    d.line([(36, ay + 30), (W - 36, ay + 30)], fill=INK, width=1)
    items = [
        ("TRUMP", "urges Putin to halt aggression in Europe; backs Jensen Huang at Nvidia."),
        ("BRITAIN", "net migration falls to its lowest in nearly 30 years."),
        ("ARGENTINA", "bans the central bank from printing money to fund the government."),
        ("UKRAINE", "Zelenskyy warns of new large-scale Russian strikes in coming days."),
        ("NORTH KOREA", "Kim Jong Un vows to build more nuclear weapons."),
    ]
    iy = ay + 42
    f_item = font(SANS, 19)
    f_item_b = font(SANS_B, 19)
    for lead, text in items:
        d.rectangle([36, iy + 3, 48, iy + 15], fill=NAVY)
        d.text((56, iy), lead, font=f_item_b, fill=INK)
        lead_w = d.textlength(lead + "  ", font=f_item_b)
        lines = wrap(d, text, f_item, W - 36 - 56 - lead_w)
        draw_lines(d, lines, 56 + lead_w, iy, f_item, leading=24)
        iy += 24 * len(lines) + 4

    # ---- Footer ----
    d.line([(36, 972), (W - 36, 972)], fill=INK, width=1)
    f_foot = font(SANS, 15)
    centered(d, "Sources: Reuters, Associated Press, The Wall Street Journal, 1News, Gulf News.",
             W // 2, 982, f_foot, (90, 90, 90))

    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
    print("wrote", OUT)
