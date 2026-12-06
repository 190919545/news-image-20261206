#!/usr/bin/env python3
"""v2: more refined one-page news summary, 1024x1024 PNG, deterministic, offline."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(p, s): return ImageFont.truetype(p, s)

BG = (247, 243, 236)
PAPER = (255, 255, 255)
INK = (20, 20, 20)
GREY = (100, 100, 100)
RED = (178, 24, 24)
DARKRED = (140, 18, 18)
NAVY = (27, 58, 95)
GOLD = (176, 124, 24)
LINE = (210, 203, 190)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap_text(text, width):
    out = []
    for para in text.split("\n"):
        out.extend(textwrap.wrap(para, width=width) or [""])
    return out

def draw_wrapped(xy, text, f, fill, width, lh):
    x, y = xy
    for line in wrap_text(text, width):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y

# top bar
d.rectangle([0, 0, W, 48], fill=INK)
d.text((28, 12), "WORLD  NEWS", font=F(SANS_B, 22), fill="white")
d.text((W-28, 13), "SUNDAY  •  6  DECEMBER  2026", font=F(SANS_B, 18), fill=(220, 220, 220), anchor="ra")

# masthead
d.text((28, 62), "The world in one page", font=F(SERIF, 56), fill=INK)
d.text((28, 124), "Six stories that defined Sunday, 6 December 2026", font=F(SERIF_R, 22), fill=GREY)
d.text((W-28, 124), "$100 prize  •  50 places", font=F(SANS, 15), fill=GREY, anchor="ra")
d.rectangle([28, 158, W-28, 162], fill=RED)
d.rectangle([28, 166, W-28, 167], fill=INK)

# ---- lead story ----
y = 182
d.rectangle([28, y, W-28, y+172], fill=PAPER, outline=LINE, width=1)
d.rectangle([28, y, W-28, y+6], fill=RED)
# left text
d.text((48, y+20), "TOP STORY  •  PAKISTAN", font=F(SANS_B, 17), fill=RED)
d.text((48, y+44), "8 hostages killed in attack", font=F(SERIF, 35), fill=INK)
d.text((48, y+82), "on Reko Diq copper and gold mine", font=F(SERIF, 35), fill=INK)
draw_wrapped((48, y+126), "Gunmen stormed the Barrick-run mine in Balochistan. Over 1,000 workers evacuated; all seven attackers killed.", F(SANS, 16), (70, 70, 70), 68, 21)
# right stat panel
px0, px1 = 724, W-48
d.rectangle([px0, y+16, px1, y+156], fill=(255, 241, 241), outline=(230, 180, 180), width=1)
d.text(((px0+px1)//2, y+26), "8", font=F(SERIF, 62), fill=RED, anchor="ma")
d.text(((px0+px1)//2, y+92), "HOSTAGES KILLED", font=F(SANS_B, 14), fill=DARKRED, anchor="ma")
d.line([px0+24, y+118, px1-24, y+118], fill=(230, 180, 180), width=1)
d.text(((px0+px1)//2, y+126), "1,000+  evacuated  •  7 attackers killed", font=F(SANS, 12), fill=(90, 60, 60), anchor="ma")

# ---- grid ----
stories = [
    ("01", "HORMUZ", RED, "Five tankers on fire",
     "Iran said five tankers caught fire in the Strait of Hormuz. A US F-16 went down; its pilot was rescued.",
     "5 TANKERS  •  STRAIT OF HORMUZ"),
    ("02", "GAZA", RED, "Hamas military chief killed",
     "Israel said it killed the military chief of Hamas in Gaza.",
     "GAZA  •  ISRAEL ANNOUNCES"),
    ("03", "UKRAINE", NAVY, "12 killed as dam is targeted",
     "Russian strikes killed 12 and hit Kyiv and the Kaniv dam. The Zaporizhzhia nuclear plant is back on the grid.",
     "12 KILLED  •  KANIV DAM HIT"),
    ("04", "UNITED STATES", NAVY, "Firing-squad execution",
     "First US military firing-squad execution since WWII. Senate leader Schumer said he will retire in 2028.",
     "FIRST SINCE WWII  •  SCHUMER RETIRES"),
    ("05", "CHINA", NAVY, "26 killed in tunnel fire",
     "At least 26 people, most of them bus passengers, were killed after a truck caught fire in a Fujian tunnel.",
     "26 KILLED  •  FUJIAN, CHINA"),
    ("06", "AUSTRALIA", GOLD, "Under-16 social ban bites",
     "The under-16 social-media ban hit 1.5m accounts, as a 40°C heatwave raised bushfire warnings across states.",
     "1.5M ACCOUNTS  •  40°C HEATWAVE"),
]
gx, gy = 28, 372
cw, ch, gap = 464, 176, 16
for i, (num, tag, color, head, body, stat) in enumerate(stories):
    x = gx + (i % 2) * (cw + gap)
    yy = gy + (i // 2) * (ch + 12)
    d.rectangle([x, yy, x+cw, yy+ch], fill=PAPER, outline=LINE, width=1)
    d.rectangle([x, yy, x+cw, yy+5], fill=color)
    # number badge
    d.ellipse([x+16, yy+18, x+48, yy+50], fill=color)
    d.text((x+32, yy+23), num, font=F(SANS_B, 16), fill="white", anchor="ma")
    d.text((x+60, yy+24), tag, font=F(SANS_B, 15), fill=color)
    hl = wrap_text(head, 30)
    hy = yy+56
    for line in hl:
        d.text((x+16, hy), line, font=F(SERIF, 25), fill=INK)
        hy += 30
    draw_wrapped((x+16, hy+2), body, F(SANS, 15), (70, 70, 70), 52, 20)
    # stat footer inside card
    d.line([x+16, yy+ch-28, x+cw-16, yy+ch-28], fill=LINE, width=1)
    d.text((x+16, yy+ch-22), stat, font=F(SANS_B, 11), fill=GREY)

# ---- also strip ----
y2 = gy + 3*ch + 2*12 + 12
d.rectangle([28, y2, W-28, y2+46], fill=NAVY)
d.text((44, y2+14), "ALSO:   Houthis threaten Riyadh    •    MI6: conflicts are merging    •    Nvidia chief grilled    •    Papua toll 62",
       font=F(SANS_B, 14), fill="white")

# ---- footer ----
d.line([28, y2+62, W-28, y2+62], fill=INK, width=1)
d.text((28, y2+74), "Sources: AP  •  NYT  •  BBC  •  Reuters  —  compiled on 6 December 2026", font=F(SANS, 14), fill=GREY)
d.text((W-28, y2+74), "6 DEC 2026", font=F(SANS_B, 14), fill=GREY, anchor="ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, format="PNG", optimize=True)
print(out, os.path.getsize(out), "bytes")
