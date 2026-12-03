#!/usr/bin/env python3
"""Render the Route B news image for make.fun news-image-20261203.

Top-story-led layout: masthead + hero (Kim-Xi summit), 12 illustrated
cards, 27 one-line stories, a numbers bar, a UTC timeline, a numbered
world map, a DATE CHECK box, and a footer defining CLAIM.

Draws everything with PIL from the named-dict ledger in stories.py.
No network, no external assets. Output: entry.png, 1024x1024, <=1 MiB.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories as S

W, H = 1024, 1024
BG = (246, 241, 231)
INK = (22, 19, 14)
RED = (163, 22, 33)
NAVY = (22, 50, 79)
GOLD = (196, 154, 43)
CARD_BG = (255, 253, 248)
CARD_LINE = (216, 207, 186)
MUTED = (90, 84, 70)
WHITE = (255, 255, 255)

F_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_S = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, f, max_w, max_lines):
    """Wrap to at most max_lines; ellipsize the last line if truncated."""
    lines = wrap(draw, text, f, max_w)
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    last = out[-1]
    while last and draw.textlength(last + "…", font=f) > max_w:
        last = last[:-1].rsplit(" ", 1)[0] if " " in last else last[:-1]
    out[-1] = last + "…"
    return out


def one_line(draw, text, f, max_w):
    """Single line, ellipsized to max_w."""
    if draw.textlength(text, font=f) <= max_w:
        return text
    t = text
    while t and draw.textlength(t + "…", font=f) > max_w:
        t = t[:-1]
    return t + "…"


def draw_icon(d, kind, x, y, s, color):
    """Small geometric glyph, drawn in a s x s box at (x, y)."""
    if kind == "burst":  # explosion / missile burst
        cx, cy = x + s // 2, y + s // 2
        for ang in range(0, 360, 30):
            import math
            r1, r2 = s * 0.18, s * 0.48
            a = math.radians(ang)
            d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                    cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
                   fill=color, width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)
    elif kind == "boat":
        d.polygon([(x + 2, y + s * 0.62), (x + s - 2, y + s * 0.62),
                   (x + s * 0.78, y + s - 3), (x + s * 0.22, y + s - 3)],
                  fill=color)
        d.polygon([(x + s * 0.5, y + 2), (x + s * 0.5, y + s * 0.58),
                   (x + s * 0.86, y + s * 0.58)], fill=color)
        d.line([x + 1, y + s - 1, x + s - 1, y + s - 1], fill=color, width=2)
    elif kind == "satellite":
        d.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                    fill=color)
        d.rectangle([x + 1, y + s * 0.42, x + s * 0.34, y + s * 0.58], fill=color)
        d.rectangle([x + s * 0.66, y + s * 0.42, x + s - 1, y + s * 0.58],
                    fill=color)
        d.line([x + s * 0.5, y + s * 0.62, x + s * 0.72, y + s - 2],
               fill=color, width=2)
    elif kind == "tanker":
        d.polygon([(x + 1, y + s * 0.55), (x + s - 1, y + s * 0.55),
                   (x + s * 0.88, y + s - 3), (x + s * 0.12, y + s - 3)],
                  fill=color)
        d.rectangle([x + s * 0.62, y + s * 0.28, x + s * 0.8, y + s * 0.55],
                    fill=color)
        d.line([x + s * 0.7, y + 2, x + s * 0.7, y + s * 0.28], fill=color, width=2)
    elif kind == "reel":
        cx, cy = x + s // 2, y + s // 2
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=color, width=2)
        for dx, dy in [(-5, -5), (5, -5), (-5, 5), (5, 5)]:
            d.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
                      fill=color)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=color)
    elif kind == "bowl":
        d.arc([x + 2, y + s * 0.45, x + s - 2, y + s - 2], 0, 180, fill=color,
              width=2)
        d.line([x + s * 0.3, y + 3, x + s * 0.62, y + s * 0.5], fill=GOLD, width=2)
        d.line([x + s * 0.42, y + 3, x + s * 0.74, y + s * 0.5], fill=GOLD, width=2)
        d.ellipse([x + s * 0.38, y + s * 0.42, x + s * 0.62, y + s * 0.58],
                  fill=color)
    elif kind == "phone":
        d.arc([x + 3, y + 3, x + s - 3, y + s - 3], 200, 340, fill=color, width=3)
        d.ellipse([x + 3, y + s * 0.55, x + 9, y + s * 0.55 + 6], fill=color)
        d.ellipse([x + s - 9, y + 3, x + s - 3, y + 9], fill=color)
    elif kind == "dish":
        d.arc([x + 2, y + 2, x + s - 2, y + s * 0.7], 180, 360, fill=color, width=3)
        d.line([x + s * 0.5, y + s * 0.42, x + s * 0.82, y + s - 3],
               fill=color, width=2)
        d.ellipse([x + s * 0.76, y + s - 8, x + s * 0.88, y + s - 2], fill=color)
    elif kind == "gavel":
        d.line([x + 4, y + s - 5, x + s - 4, y + 5], fill=color, width=3)
        d.rectangle([x + s * 0.42, y + 2, x + s * 0.82, y + 10], fill=color)
        d.line([x + 3, y + s - 3, x + s * 0.45, y + s - 3], fill=color, width=3)
    elif kind == "dome":
        d.pieslice([x + s * 0.22, y + 2, x + s * 0.78, y + s * 0.55], 180, 360,
                   fill=color)
        d.rectangle([x + s * 0.18, y + s * 0.55, x + s * 0.82, y + s * 0.62],
                    fill=color)
        for i in range(4):
            px = x + s * (0.24 + i * 0.18)
            d.line([px, y + s * 0.62, px, y + s - 3], fill=color, width=2)
    elif kind == "bat":
        d.line([x + s * 0.62, y + 3, x + s * 0.38, y + s * 0.62], fill=color,
               width=3)
        d.rectangle([x + s * 0.28, y + s * 0.58, x + s * 0.52, y + s - 3],
                    fill=color)
        d.ellipse([x + s * 0.66, y + s * 0.66, x + s * 0.82, y + s * 0.82],
                  fill=RED)
    elif kind == "probe":
        d.ellipse([x + s * 0.36, y + s * 0.36, x + s * 0.64, y + s * 0.64],
                  fill=color)
        d.rectangle([x + 1, y + s * 0.44, x + s * 0.32, y + s * 0.56], fill=color)
        d.rectangle([x + s * 0.68, y + s * 0.44, x + s - 1, y + s * 0.56],
                    fill=color)
        d.arc([x + s * 0.1, y + s * 0.1, x + s * 0.9, y + s * 0.9], 200, 330,
              fill=GOLD, width=2)


def draw_hero_art(d, x0, y0, w, h):
    """Stylised Great Hall of the People scene: columns, flags, red carpet,
    armoured train. Abstract geometry only — no faces, no photographs."""
    # sky
    for i in range(h):
        t = i / h
        r = int(NAVY[0] + (38 - NAVY[0]) * t)
        g = int(NAVY[1] + (72 - NAVY[1]) * t)
        b = int(NAVY[2] + (110 - NAVY[2]) * t)
        d.line([(x0, y0 + i), (x0 + w, y0 + i)], fill=(r, g, b))
    # gold sun disc
    d.ellipse([x0 + w - 66, y0 + 12, x0 + w - 26, y0 + 52], fill=GOLD)
    # hall: roof + columns
    hx0, hx1 = x0 + 14, x0 + w - 14
    hy = y0 + h - 58
    d.polygon([(hx0 - 6, hy), (hx1 + 6, hy), (hx0 + 30, hy - 22),
               (hx1 - 30, hy - 22)], fill=(196, 154, 43))
    d.rectangle([hx0, hy, hx1, hy + 6], fill=(232, 214, 170))
    for i in range(6):
        cx = hx0 + 16 + i * ((hx1 - hx0 - 32) / 5)
        d.rectangle([cx - 4, hy + 6, cx + 4, y0 + h - 26], fill=(232, 214, 170))
    d.rectangle([hx0, y0 + h - 26, hx1, y0 + h - 22], fill=(232, 214, 170))
    # flags on poles
    for fx, col in [(x0 + 26, RED), (x0 + w - 40, (200, 30, 40))]:
        d.line([fx, y0 + 14, fx, y0 + 52], fill=GOLD, width=2)
        d.rectangle([fx, y0 + 14, fx + 26, y0 + 28], fill=col)
        d.ellipse([fx + 4, y0 + 18, fx + 8, y0 + 22], fill=GOLD)
    # red carpet
    d.polygon([(x0 + w * 0.32, y0 + h - 22), (x0 + w * 0.68, y0 + h - 22),
               (x0 + w * 0.78, y0 + h), (x0 + w * 0.22, y0 + h)], fill=RED)
    d.line([(x0 + w * 0.32, y0 + h - 22), (x0 + w * 0.22, y0 + h)], fill=GOLD,
           width=2)
    d.line([(x0 + w * 0.68, y0 + h - 22), (x0 + w * 0.78, y0 + h)], fill=GOLD,
           width=2)
    # armoured train, bottom-left
    tx, ty = x0 + 8, y0 + h - 20
    d.rectangle([tx, ty, tx + 92, ty + 18], fill=(30, 60, 50))
    for i in range(5):
        d.rectangle([tx + 8 + i * 17, ty + 5, tx + 19 + i * 17, ty + 12],
                    fill=(240, 220, 140))
    d.ellipse([tx + 12, ty + 18, tx + 20, ty + 22], fill=INK)
    d.ellipse([tx + 68, ty + 18, tx + 76, ty + 22], fill=INK)


def draw_map(d, x0, y0, w, h):
    """Stylised world strip: ocean, rough continent blobs, numbered dots."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 228, 238))
    land = (198, 188, 158)
    # North America
    d.polygon([(x0 + w * 0.02, y0 + h * 0.30), (x0 + w * 0.10, y0 + h * 0.12),
               (x0 + w * 0.24, y0 + h * 0.10), (x0 + w * 0.27, y0 + h * 0.30),
               (x0 + w * 0.20, y0 + h * 0.48), (x0 + w * 0.08, y0 + h * 0.48)],
              fill=land)
    # South America
    d.polygon([(x0 + w * 0.24, y0 + h * 0.55), (x0 + w * 0.31, y0 + h * 0.52),
               (x0 + w * 0.33, y0 + h * 0.72), (x0 + w * 0.28, y0 + h * 0.92),
               (x0 + w * 0.24, y0 + h * 0.78)], fill=land)
    # Europe
    d.polygon([(x0 + w * 0.47, y0 + h * 0.14), (x0 + w * 0.56, y0 + h * 0.10),
               (x0 + w * 0.59, y0 + h * 0.26), (x0 + w * 0.52, y0 + h * 0.34),
               (x0 + w * 0.47, y0 + h * 0.26)], fill=land)
    # Africa
    d.polygon([(x0 + w * 0.48, y0 + h * 0.40), (x0 + w * 0.60, y0 + h * 0.38),
               (x0 + w * 0.63, y0 + h * 0.58), (x0 + w * 0.58, y0 + h * 0.82),
               (x0 + w * 0.52, y0 + h * 0.66), (x0 + w * 0.47, y0 + h * 0.52)],
              fill=land)
    # Asia
    d.polygon([(x0 + w * 0.60, y0 + h * 0.10), (x0 + w * 0.82, y0 + h * 0.06),
               (x0 + w * 0.97, y0 + h * 0.16), (x0 + w * 0.94, y0 + h * 0.38),
               (x0 + w * 0.82, y0 + h * 0.42), (x0 + w * 0.70, y0 + h * 0.34),
               (x0 + w * 0.60, y0 + h * 0.26)], fill=land)
    # Australia
    d.ellipse([x0 + w * 0.82, y0 + h * 0.62, x0 + w * 0.93, y0 + h * 0.78],
              fill=land)
    f_num = font(F_B, 9)
    for num, _name, fx, fy in S.MAP_POINTS:
        cx, cy = x0 + int(w * fx), y0 + int(h * fy)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=WHITE, width=1)
        tw = d.textlength(str(num), font=f_num)
        d.text((cx - tw / 2, cy - 5), str(num), font=f_num, fill=WHITE)


def render(path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------- header ----------
    d.rectangle([0, 0, W, 4], fill=RED)
    d.text((10, 8), "THE WORLD IN ONE PICTURE", font=font(F_SB, 20), fill=INK)
    d.text((10, 32), "THURSDAY 3 DECEMBER 2026", font=font(F_B, 28), fill=NAVY)
    right = ("ONE DAY · ONE IMAGE   |   40 STORIES · 10 REGIONS · 19 FIELDS\n"
             "BUILT 3 DEC 2026, ~00:30 UTC — THE DAY IS STILL UNFOLDING;\n"
             "EVENING REFRESH TO FOLLOW")
    d.multiline_text((W - 10, 8), right, font=font(F_R, 11), fill=MUTED,
                     align="right", spacing=3, anchor="ra")
    d.line([(10, 70), (W - 10, 70)], fill=INK, width=2)
    d.line([(10, 73), (W - 10, 73)], fill=INK, width=1)

    # ---------- hero ----------
    hx, hy, hw, hh = 10, 78, W - 20, 172
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=NAVY)
    draw_hero_art(d, hx + 8, hy + 8, 300, hh - 16)
    tx = hx + 322
    d.text((tx, hy + 10), S.HERO["kicker"], font=font(F_B, 12), fill=GOLD)
    head_lines = fit_lines(d, S.HERO["headline"], font(F_B, 24), 668, 2)
    y = hy + 30
    for ln in head_lines:
        d.text((tx, y), ln, font=font(F_B, 24), fill=WHITE)
        y += 29
    sub_lines = fit_lines(d, S.HERO["sub"], font(F_R, 13), 668, 3)
    y += 2
    for ln in sub_lines:
        d.text((tx, y), ln, font=font(F_R, 13), fill=(225, 230, 235))
        y += 17
    why_lines = fit_lines(d, S.HERO["why"], font(F_B, 11), 668, 2)
    for ln in why_lines:
        d.text((tx, y), ln, font=font(F_B, 11), fill=(240, 200, 90))
        y += 15
    d.text((tx, y + 2), S.HERO["facts"], font=font(F_B, 10),
           fill=(200, 210, 220))

    # ---------- 12 cards ----------
    cw, ch, gap = 246, 126, 8
    for i, c in enumerate(S.CARDS):
        row, col = divmod(i, 4)
        x0 = 10 + col * (cw + gap)
        y0 = 254 + row * (ch + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD_BG,
                    outline=CARD_LINE, width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 19], fill=c["color"])
        d.text((x0 + 6, y0 + 4), f"{c['region']} · {c['field']}",
               font=font(F_B, 10), fill=WHITE)
        dw = d.textlength(c["date"], font=font(F_B, 10))
        d.text((x0 + cw - dw - 6, y0 + 4), c["date"], font=font(F_B, 10),
               fill=WHITE)
        hl = fit_lines(d, c["headline"], font(F_B, 13), cw - 12, 2)
        y = y0 + 24
        for ln in hl:
            d.text((x0 + 6, y), ln, font=font(F_B, 13), fill=INK)
            y += 16
        sl = fit_lines(d, c["summary"], font(F_R, 11), cw - 12, 2)
        for ln in sl:
            d.text((x0 + 6, y), ln, font=font(F_R, 11), fill=(40, 36, 28))
            y += 14
        wl = fit_lines(d, c["why"], font(F_B, 10), cw - 34, 1)
        for ln in wl:
            d.text((x0 + 6, y + 1), ln, font=font(F_B, 10), fill=RED)
        draw_icon(d, c["icon"], x0 + cw - 28, y0 + ch - 30, 24, c["color"])
        # source strip
        d.line([(x0 + 6, y0 + ch - 17), (x0 + cw - 6, y0 + ch - 17)],
               fill=CARD_LINE, width=1)
        lab = f"{c['label']} — {c['outlet']}"
        lab = one_line(d, lab, font(F_B, 9), cw - 40)
        d.text((x0 + 6, y0 + ch - 14), lab, font=font(F_B, 9), fill=MUTED)

    # ---------- one-liners ----------
    oy = 652
    d.text((10, oy), "MORE OF THE DAY — 27 STORIES IN ONE LINE",
           font=font(F_B, 13), fill=INK)
    d.line([(10, oy + 18), (W - 10, oy + 18)], fill=INK, width=1)
    col_w = 330
    for i, (txt, _field) in enumerate(S.ONELINERS):
        col, row = divmod(i, 9)
        x0 = 10 + col * (col_w + 7)
        y0 = oy + 24 + row * 13
        line = one_line(d, "• " + txt, font(F_R, 10), col_w)
        d.text((x0, y0), line, font=font(F_R, 10), fill=(40, 36, 28))

    # ---------- numbers bar ----------
    ny = 796
    d.rectangle([10, ny, W - 10, ny + 40], fill=INK)
    d.text((20, ny + 12), "THE DAY\nIN NUMBERS", font=font(F_B, 10), fill=GOLD)
    seg_w = (W - 20 - 130) / len(S.NUMBERS)
    for i, (big, label) in enumerate(S.NUMBERS):
        x0 = 140 + i * seg_w
        d.text((x0, ny + 3), big, font=font(F_B, 15), fill=WHITE)
        lab = one_line(d, label, font(F_R, 9), seg_w - 8)
        d.text((x0, ny + 22), lab, font=font(F_R, 9), fill=(200, 200, 200))
        if i:
            d.line([(x0 - 6, ny + 5), (x0 - 6, ny + 35)], fill=(90, 90, 90),
                   width=1)

    # ---------- timeline ----------
    ty = 840
    d.text((10, ty), "THE DAY IN UTC", font=font(F_B, 11), fill=INK)
    d.line([(10, ty + 16), (W - 10, ty + 16)], fill=INK, width=2)
    seg = (W - 20) / len(S.TIMELINE)
    for i, (t, label) in enumerate(S.TIMELINE):
        x0 = 10 + i * seg
        d.ellipse([x0 + 4, ty + 20, x0 + 12, ty + 28], fill=RED)
        d.text((x0 + 2, ty + 30), t, font=font(F_B, 9), fill=RED)
        ll = one_line(d, label, font(F_R, 9), seg - 6)
        d.text((x0 + 2, ty + 41), ll, font=font(F_R, 9), fill=INK)

    # ---------- bottom row: map + date check ----------
    by = 894
    bh = 90
    # map panel
    mx, mw = 10, 352
    d.rectangle([mx, by, mx + mw, by + bh], fill=CARD_BG, outline=CARD_LINE)
    d.text((mx + 6, by + 3), "THE DAY ON THE MAP", font=font(F_B, 10), fill=INK)
    draw_map(d, mx + 6, by + 16, mw - 12, bh - 42)
    key1 = "1 BEIJING  2 KYIV  3 NOUADHIBOU  4 CAPE TOWN  5 MEXICO CITY"
    key2 = "6 ALEUTIANS  7 NEW DELHI  8 JERUSALEM  9 ARABIAN SEA  10 WASHINGTON"
    d.text((mx + 6, by + bh - 24), one_line(d, key1, font(F_R, 8), mw - 12),
           font=font(F_R, 8), fill=MUTED)
    d.text((mx + 6, by + bh - 13), one_line(d, key2, font(F_R, 8), mw - 12),
           font=font(F_R, 8), fill=MUTED)
    # date-check panel
    dx = mx + mw + 8
    dw = W - 10 - dx
    d.rectangle([dx, by, dx + dw, by + bh], fill=(255, 244, 224),
                outline=(196, 154, 43), width=1)
    d.text((dx + 6, by + 3), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=font(F_B, 10), fill=RED)
    excl = "  ·  ".join(f"{t} ({r.split(';')[0]})" for t, r in S.EXCLUDED)
    el = fit_lines(d, excl, font(F_R, 9), dw - 12, 2)
    yy = by + 16
    for ln in el:
        d.text((dx + 6, yy), ln, font=font(F_R, 9), fill=INK)
        yy += 12

    # ---------- footer ----------
    fy = 988
    d.line([(10, fy), (W - 10, fy)], fill=INK, width=1)
    f1 = ("CLAIM = stated by one side or source, not yet confirmed.  REPORTED = corroborated by "
          "multiple outlets.  OFFICIAL = stated by a government, agency or the family concerned.")
    d.text((10, fy + 5), one_line(d, f1, font(F_B, 9), W - 20),
           font=font(F_B, 9), fill=INK)
    f2 = ("Sources: Reuters · AP · BBC · WSJ · NASA · EUNAVFOR · IOM · SAPS · Oxford UP · Xinhua · USGS — "
          "full story ledger with URLs: stories.md  ·  Route B (top-story-led)  ·  make.fun news-image-20261203")
    d.text((10, fy + 18), one_line(d, f2, font(F_R, 9), W - 20),
           font=font(F_R, 9), fill=MUTED)

    img.save(path, "PNG", optimize=True)
    return img


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(out)
    print("wrote", out)
