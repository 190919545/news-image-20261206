#!/usr/bin/env python3
"""v7: The Sunday Dispatch, rebuilt in a kit-recorded session.

Copies v6's layout, headlines, body text and sources exactly (per the
user's instruction to redraw v6 faithfully), but every illustration is
drawn fresh here in PIL code — no photo or asset files are used.
1024x1024 PNG, deterministic, offline.
"""
import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


PAPER = (250, 247, 238)
INK = (22, 41, 37)
TEXT = (35, 47, 43)
MUTED = (74, 91, 83)
RULE = (187, 189, 173)
ACCENT = (157, 61, 40)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap_by_width(text, font, width):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if line and d.textlength(trial, font=font) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    if line:
        lines.append(line)
    return lines


def draw_para(x, y, text, font, width, leading, bottom):
    """Draw a wrapped paragraph; return the y just below the last line."""
    for line in wrap_by_width(text, font, width):
        d.text((x, y), line, font=font, fill=TEXT)
        y += leading
        if y > bottom + leading:
            raise ValueError("paragraph overflow: %r" % text)
    return y


def draw_text(x, y, text, font, fill=TEXT, anchor="la"):
    d.text((x, y), text, font=font, fill=fill, anchor=anchor)
    return d.textbbox((x, y), text, font=font, anchor=anchor)


def hline(y, weight=1, color=RULE):
    d.line([(30, y), (994, y)], fill=color, width=weight)


# ---------------------------------------------------------------------------
# Illustrations, all drawn fresh in this file. Each takes the box (x, y, w, h)
# and draws a flat scene into it.
# ---------------------------------------------------------------------------

def ill_gambia(x, y, w, h):
    # Wooden counting board with a grid of holes and glass marbles; a hand
    # drops one marble, and a ballot drum stands at the left edge.
    d.rectangle([x, y, x + w, y + h], fill=(168, 124, 78))
    d.rectangle([x, y, x + w, y + 26], fill=(120, 84, 48))
    # board: lighter wood panel in perspective
    d.polygon([(x + 30, y + 40), (x + w - 20, y + 28), (x + w - 10, y + h - 14),
               (x + 16, y + h - 8)], fill=(198, 152, 96))
    # holes grid
    for r in range(5):
        for c in range(9):
            hx = x + 70 + c * 48 + r * 6
            hy = y + 62 + r * 30
            d.ellipse([hx, hy, hx + 16, hy + 10], fill=(90, 60, 32))
    # glass marbles resting on the board
    for mx, my in [(150, 150), (210, 132), (268, 158), (330, 140), (392, 164),
                   (452, 146), (180, 190), (300, 196), (420, 200)]:
        d.ellipse([x + mx, y + my, x + mx + 20, y + my + 20],
                  fill=(235, 240, 245), outline=(150, 160, 170), width=1)
        d.ellipse([x + mx + 4, y + my + 4, x + mx + 10, y + my + 10], fill="white")
    # ballot drum, left edge
    d.rectangle([x + 8, y + h - 92, x + 92, y + h - 10], fill=(178, 44, 36))
    d.ellipse([x + 8, y + h - 104, x + 92, y + h - 82], fill=(220, 200, 170))
    d.ellipse([x + 34, y + h - 98, x + 66, y + h - 88], fill=(60, 60, 60))
    # hand: palm and fingers dropping a marble over the board
    hx0, hy0 = x + w // 2 - 10, y + 8
    d.rounded_rectangle([hx0, hy0, hx0 + 74, hy0 + 62], radius=18, fill=(146, 96, 62))
    for i in range(4):
        fx = hx0 + 6 + i * 17
        d.rounded_rectangle([fx, hy0 + 52, fx + 14, hy0 + 96], radius=7, fill=(146, 96, 62))
    d.rounded_rectangle([hx0 - 16, hy0 + 18, hx0 + 6, hy0 + 52], radius=10, fill=(146, 96, 62))
    d.ellipse([hx0 + 28, hy0 + 98, hx0 + 48, hy0 + 118],
              fill=(235, 240, 245), outline=(150, 160, 170), width=1)


def ill_israel(x, y, w, h):
    # Jerusalem hills, the Knesset, and the Israeli flag.
    d.rectangle([x, y, x + w, y + h], fill=(170, 205, 228))
    d.ellipse([x + w - 52, y + 8, x + w - 16, y + 44], fill=(245, 220, 130))
    d.polygon([(x, y + h), (x + 90, y + 42), (x + 190, y + h)], fill=(150, 170, 110))
    d.polygon([(x + 130, y + h), (x + 230, y + 30), (x + w, y + h)], fill=(130, 155, 95))
    # Knesset: long beige hall with columns
    d.rectangle([x + 34, y + 66, x + w - 34, y + h - 12], fill=(228, 210, 172))
    d.rectangle([x + 22, y + 58, x + w - 22, y + 68], fill=(200, 180, 140))
    for i in range(7):
        cx = x + 48 + i * 32
        d.rectangle([cx, y + 76, cx + 12, y + h - 12], fill=(198, 178, 138))
    d.rectangle([x + 34, y + 66, x + w - 34, y + 72], fill=(160, 140, 100))
    # flag on a pole
    d.rectangle([x + 22, y + 18, x + 26, y + 66], fill=(80, 80, 80))
    d.rectangle([x + 26, y + 18, x + 78, y + 46], fill="white")
    d.rectangle([x + 26, y + 18, x + 78, y + 23], fill=(0, 56, 184))
    d.rectangle([x + 26, y + 41, x + 78, y + 46], fill=(0, 56, 184))
    d.regular_polygon((x + 52, y + 32, 8), 6, rotation=90, fill=(0, 56, 184))


def ill_azores(x, y, w, h):
    # Flooded village street on Sao Miguel: white houses, green hill,
    # a car half-submerged in brown flood water.
    d.rectangle([x, y, x + w, y + h], fill=(150, 185, 210))
    d.polygon([(x, y + h), (x + 80, y + 26), (x + 190, y + h)], fill=(110, 160, 105))
    d.polygon([(x + 150, y + h), (x + 250, y + 34), (x + w, y + h)], fill=(95, 145, 95))
    houses = [(14, 58, 62, (245, 245, 240), (170, 70, 50)),
              (88, 44, 58, (240, 235, 220), (150, 60, 45)),
              (158, 62, 66, (250, 248, 240), (180, 80, 55)),
              (236, 48, 54, (235, 230, 215), (160, 65, 50))]
    for hx, hy, hw, wall, roof in houses:
        d.rectangle([x + hx, y + hy, x + hx + hw, y + h - 34], fill=wall)
        d.polygon([(x + hx - 4, y + hy), (x + hx + hw // 2, y + hy - 16),
                   (x + hx + hw + 4, y + hy)], fill=roof)
        d.rectangle([x + hx + 10, y + hy + 16, x + hx + 22, y + hy + 30], fill=(70, 90, 110))
    # flood water
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 105, 70))
    d.rectangle([x, y + h - 30, x + w, y + h - 24], fill=(150, 170, 190))
    # half-submerged car, tilted
    d.polygon([(x + 110, y + h - 26), (x + 170, y + h - 30), (x + 196, y + h - 18),
               (x + 120, y + h - 12)], fill=(170, 175, 180))
    d.polygon([(x + 126, y + h - 40), (x + 168, y + h - 42), (x + 178, y + h - 28),
               (x + 130, y + h - 26)], fill=(120, 150, 180))


def ill_f1(x, y, w, h):
    # Yas Marina at night: grandstand, floodlit track, a red race car.
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 64))
    for i in range(6):
        gx = x + 12 + i * 48
        d.rectangle([gx, y + 12, gx + 40, y + 52], fill=(90, 110, 150))
        d.rectangle([gx + 6, y + 18, gx + 34, y + 26], fill=(220, 225, 235))
    d.rectangle([x, y + 52, x + w, y + 60], fill=(200, 205, 215))
    # track
    d.rectangle([x, y + 84, x + w, y + h], fill=(52, 52, 58))
    d.line([(x, y + 96), (x + w, y + 96)], fill=(240, 240, 240), width=2)
    d.line([(x, y + 124), (x + w, y + 124)], fill=(240, 200, 40), width=2)
    # race car: low nose, cockpit, tall rear wing
    cx, cy = x + 62, y + 100
    d.polygon([(cx, cy + 4), (cx + 132, cy), (cx + 150, cy + 4), (cx + 150, cy + 10),
               (cx + 132, cy + 12), (cx, cy + 10)], fill=(200, 30, 30))
    d.polygon([(cx + 66, cy - 10), (cx + 100, cy - 10), (cx + 106, cy + 2), (cx + 60, cy + 2)],
              fill=(160, 20, 20))
    d.rectangle([cx + 146, cy - 18, cx + 150, cy + 2], fill=(30, 30, 30))
    d.rectangle([cx + 136, cy - 18, cx + 150, cy - 13], fill=(30, 30, 30))
    d.ellipse([cx + 16, cy + 8, cx + 40, cy + 26], fill=(15, 15, 15))
    d.ellipse([cx + 102, cy + 8, cx + 126, cy + 26], fill=(15, 15, 15))
    d.ellipse([cx + 21, cy + 12, cx + 35, cy + 22], fill=(120, 120, 120))
    d.ellipse([cx + 107, cy + 12, cx + 121, cy + 22], fill=(120, 120, 120))
    # checkered flag
    fx, fy = x + w - 52, y + 8
    for r in range(3):
        for c in range(4):
            col = (20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([fx + c * 11, fy + r * 11, fx + (c + 1) * 11, fy + (r + 1) * 11], fill=col)
    d.rectangle([fx, fy, fx + 44, fy + 33], outline=(20, 20, 20), width=1)


def ill_hormuz(x, y, w, h):
    # A tanker at sea in the strait, mountains behind, smoke above.
    d.rectangle([x, y, x + w, y + h], fill=(140, 180, 205))
    d.polygon([(x, y + h), (x + 30, y + 18), (x + 70, y + h)], fill=(110, 120, 130))
    d.polygon([(x + 55, y + h), (x + 85, y + 30), (x + w, y + h)], fill=(95, 105, 115))
    # sea
    d.rectangle([x, y + 44, x + w, y + h], fill=(40, 90, 140))
    d.line([(x, y + 52), (x + w, y + 52)], fill=(120, 170, 200), width=2)
    # tanker hull
    d.rectangle([x + 6, y + 56, x + w - 6, y + 72], fill=(30, 30, 38))
    d.rectangle([x + 6, y + 52, x + w - 6, y + 56], fill=(150, 35, 30))
    d.rectangle([x + 58, y + 30, x + 80, y + 52], fill=(235, 235, 230))
    d.rectangle([x + 62, y + 36, x + 68, y + 42], fill=(40, 90, 140))
    # flames on deck + smoke
    for fx in (14, 34, 54):
        d.polygon([(x + fx, y + 52), (x + fx + 6, y + 38), (x + fx + 12, y + 52)],
                  fill=(240, 160, 20))
        d.polygon([(x + fx + 3, y + 52), (x + fx + 6, y + 44), (x + fx + 9, y + 52)],
                  fill=(250, 220, 80))
    for sx, sy, sr in [(24, 12, 9), (40, 6, 11), (58, 12, 8)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr], fill=(120, 120, 125))


def ill_australia(x, y, w, h):
    # Bushfire country: orange sun in a smoky sky, hills, trees, smoke.
    d.rectangle([x, y, x + w, y + h], fill=(240, 190, 120))
    d.ellipse([x + 52, y + 6, x + 82, y + 36], fill=(240, 110, 30))
    for sx, sy, sr in [(10, 20, 12), (26, 10, 14), (48, 22, 10)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr], fill=(200, 160, 130))
    d.polygon([(x, y + h), (x + 30, y + 44), (x + 70, y + h)], fill=(150, 120, 70))
    d.polygon([(x + 50, y + h), (x + 80, y + 52), (x + w, y + h)], fill=(120, 95, 55))
    for tx in (12, 34, 66):
        d.rectangle([x + tx, y + 56, x + tx + 3, y + 66], fill=(90, 60, 35))
        d.ellipse([x + tx - 6, y + 44, x + tx + 10, y + 60], fill=(70, 110, 60))
    # smoke column rising from the hills
    for sx, sy, sr in [(58, 34, 7), (64, 24, 9), (70, 14, 11)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr], fill=(160, 150, 145))


def ill_venezuela(x, y, w, h):
    # Colonial street with a church tower and a small car.
    d.rectangle([x, y, x + w, y + h], fill=(170, 200, 225))
    # church tower
    d.rectangle([x + 10, y + 10, x + 30, y + h - 14], fill=(245, 235, 210))
    d.polygon([(x + 8, y + 10), (x + 20, y - 2), (x + 32, y + 10)], fill=(170, 70, 50))
    d.line([(x + 20, y - 2), (x + 20, y - 10)], fill=(60, 60, 60), width=2)
    d.line([(x + 15, y - 7), (x + 25, y - 7)], fill=(60, 60, 60), width=2)
    d.ellipse([x + 14, y + 18, x + 26, y + 30], fill=(90, 90, 90))
    # colourful houses
    for hx, hw, col in [(36, 22, (240, 200, 90)), (60, 24, (230, 150, 160))]:
        d.rectangle([x + hx, y + 34, x + hx + hw, y + h - 14], fill=col)
        d.rectangle([x + hx + 5, y + 42, x + hx + 12, y + 54], fill=(80, 100, 120))
    # street + car
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(140, 130, 115))
    d.rectangle([x + 52, y + h - 30, x + 82, y + h - 16], fill=(60, 80, 110))
    d.rectangle([x + 58, y + h - 38, x + 76, y + h - 30], fill=(60, 80, 110))
    d.ellipse([x + 56, y + h - 18, x + 64, y + h - 10], fill=(20, 20, 20))
    d.ellipse([x + 72, y + h - 18, x + 80, y + h - 10], fill=(20, 20, 20))


# ---------------------------------------------------------------------------
# Page layout — v6's layout, positions and text, copied faithfully.
# ---------------------------------------------------------------------------

def build():
    hline(16, 3, INK)
    draw_text(30, 27, "INTERNATIONAL EDITION", F(SANS_B, 13), ACCENT)
    draw_text(28, 43, "The Sunday Dispatch", F(SERIF, 60), INK)
    draw_text(994, 31, "SUNDAY", F(SANS_B, 12), ACCENT, anchor="ra")
    draw_text(994, 52, "6 December 2026", F(ITALIC, 31), INK, anchor="ra")
    hline(108, 2, INK)

    # Lead story: Gambia
    ill_gambia(445, 119, 549, 242)
    draw_text(30, 124, "WEST AFRICA   /   PRESIDENTIAL ELECTION", F(SANS_B, 12), ACCENT)
    draw_text(28, 148, "The Gambia counts", F(SERIF, 47), INK)
    draw_text(28, 194, "its marble ballots", F(SERIF, 47), INK)
    draw_para(30, 252,
              "Each voter dropped a glass marble into a candidate’s drum on Saturday. "
              "By Sunday morning, President Adama Barrow led the early count in his bid "
              "for a third term.",
              F(SANS, 16), 393, 22, 334)
    draw_text(30, 346, "21 of 53 constituencies reported in the morning tally  ·  APS / AP",
              F(ITALIC, 14), MUTED)
    hline(376, 2, INK)

    features = [
        (ill_israel, "ISRAEL", "Race to replace Netanyahu",
         "Gadi Eisenkot faced a midnight deadline to form a coalition. He could ask "
         "the president for two more weeks.", "Associated Press"),
        (ill_azores, "PORTUGAL", "Floods on São Miguel",
         "Floodwaters swept cars through village streets on Saturday. By Sunday morning, "
         "90 people had been displaced.", "RTP / AFP"),
        (ill_f1, "FORMULA 1", "A late pass in Abu Dhabi",
         "Max Verstappen overtook Oscar Piastri on the penultimate lap to win the season "
         "finale at Yas Marina.", "Formula 1 / Sky Sports"),
    ]
    xs = [30, 359, 688]
    for x, (ill, region, title, body, source) in zip(xs, features):
        ill(x, 392, 306, 142)
        draw_text(x, 546, region, F(SANS_B, 12), ACCENT)
        draw_text(x - 1, 566, title, F(SERIF, 26), INK)
        draw_para(x, 601, body, F(SANS, 15), 306, 19, 661)
        draw_text(x, 670, source, F(ITALIC, 13), MUTED)

    hline(694, 2, INK)
    shorts = [
        (ill_hormuz, "STRAIT OF HORMUZ",
         "Iran said on Saturday that five oil tankers caught fire in the strait.",
         "AP / Al Jazeera"),
        (ill_australia, "AUSTRALIA",
         "Winds hindered Tasmania’s fire crews. Forecasts topped 40°C for parts of "
         "the mainland.", "ABC News"),
        (ill_venezuela, "VENEZUELA",
         "A press union said stones hit María Corina Machado’s convoy during Saturday’s "
         "pilgrimage.", "AFP"),
    ]
    for x, (ill, label, body, source) in zip(xs, shorts):
        ill(x, 708, 90, 88)
        tx = x + 101
        draw_text(tx, 708, label, F(SANS_B, 12), ACCENT)
        draw_para(tx, 725, body, F(SANS, 14), 205, 16, 788)
        draw_text(tx, 788, source, F(ITALIC, 12), MUTED)

    hline(812, 2, INK)
    briefs = [
        ("GAZA CITY", "Hamas confirmed its military chief, Nafiz Sobaih, was killed in an "
         "Israeli strike.", "Associated Press"),
        ("UKRAINE", "Russian airstrikes wounded at least 24 in Zaporizhzhia, Ukrainian "
         "officials said.", "Associated Press"),
        ("LEBANON", "President Joseph Aoun urged calm after days of protests by Hezbollah "
         "supporters.", "Reuters"),
        ("INDIA", "Seven states scheduled votes on reserving a third of legislative seats "
         "for women.", "The Indian Express"),
        ("U.S. MARKETS", "Nasdaq’s 23-hour trading day was set to begin at 9 p.m. Sunday, "
         "New York time.", "Nasdaq"),
        ("CHINA", "China’s space agency said Tianwen-2 sampled a near-Earth asteroid on "
         "Saturday.", "CNSA / Xinhua"),
        ("TECHNOLOGY", "OpenAI and Anthropic set a mid-2027 goal for switching to "
         "post-quantum encryption.", "Joint statement"),
        ("CANADA / INDIA", "Mark Carney will host Narendra Modi in Ottawa on 11–12 December "
         "for talks on trade.", "Canadian PM’s Office"),
    ]
    for index, (label, body, source) in enumerate(briefs):
        row, column = divmod(index, 4)
        bx, by = 30 + column * 245, 825 + row * 85
        draw_text(bx, by, label, F(SANS_B, 12), ACCENT)
        draw_para(bx, by + 16, body, F(SANS, 14), 228, 16, by + 67)
        draw_text(bx, by + 65, source, F(ITALIC, 11), MUTED)

    hline(906, 1, RULE)
    hline(992, 2, INK)
    draw_text(30, 1000, "AI-generated editorial illustrations", F(SANS_B, 11), MUTED)
    draw_text(994, 1000, "15 stories  /  6 continents", F(SANS_B, 11), MUTED, anchor="ra")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    if os.path.getsize(out) > 1024 * 1024:
        raise ValueError("entry.png exceeds the 1 MiB limit")
    return out


if __name__ == "__main__":
    print(build())
