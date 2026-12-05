#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 one-page newspaper (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), (250, 246, 236))
d = ImageDraw.Draw(img)
INK = (20, 20, 20)
RED = (178, 34, 34)
NAVY = (24, 48, 96)
TEAL = (14, 90, 86)
GOLD = (176, 132, 30)

def wrap(text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, fnt, x, y, maxw, leading, color=INK):
    for ln in wrap(text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y

def card(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(255, 255, 255),
                        outline=(190, 185, 170), width=2)
    d.rectangle([x, y, x + w, y + 8], fill=accent)

M = 28
# ---- Masthead ----
d.text((W // 2, 26), "THE SUNDAY GLOBE", font=font(SERIF_B, 62),
       fill=INK, anchor="mt")
d.text((W // 2, 100), "SUNDAY 6 DECEMBER 2026  •  ONE PAGE  •  THE WHOLE WORLD",
       font=font(SANS_B, 17), fill=RED, anchor="mt")
d.line([M, 132, W - M, 132], fill=INK, width=3)
d.line([M, 138, W - M, 138], fill=INK, width=1)

# ---- Lead story: Gambia ----
lx, ly, lw, lh = M, 152, W - 2 * M, 250
card(lx, ly, lw, lh, RED)
d.text((lx + 18, ly + 20), "LEAD  •  AFRICA", font=font(SANS_B, 15), fill=RED)
d.text((lx + 18, ly + 44), "Gambia votes by marble as Barrow",
       font=font(SERIF_B, 34), fill=INK)
d.text((lx + 18, ly + 84), "seeks a third term",
       font=font(SERIF_B, 34), fill=INK)
body = ("More than 1.1 million Gambians cast glass marbles into drums for "
        "seven candidates in a single-round presidential vote. Incumbent "
        "Adama Barrow is favoured, with results expected tonight.")
para(body, font(SANS, 17), lx + 18, ly + 132, 640, 23)
d.text((lx + 18, ly + 218), "Source: Reuters / Associated Press  •  6 December 2026",
       font=font(SANS_B, 14), fill=(90, 90, 90))
# marble-drum art on the right
for i, col in enumerate([(178, 34, 34), (24, 48, 96), (14, 90, 86)]):
    cx = lx + 700 + i * 88
    d.ellipse([cx, ly + 130, cx + 64, ly + 194], fill=col, outline=INK, width=2)
    d.ellipse([cx + 20, ly + 104, cx + 44, ly + 128], fill=(240, 240, 240),
              outline=INK, width=2)
d.text((lx + 690, ly + 204), "1,773 polling stations",
       font=font(SANS_B, 14), fill=(90, 90, 90))

# ---- Row 2: two cards ----
ry, rh = 420, 238
cw = (W - 2 * M - 16) // 2
# Hormuz
x = M
card(x, ry, cw, rh, NAVY)
d.text((x + 16, ry + 20), "MIDDLE EAST", font=font(SANS_B, 14), fill=NAVY)
d.text((x + 16, ry + 42), "Iran says it seized an",
       font=font(SERIF_B, 25), fill=INK)
d.text((x + 16, ry + 72), "unmanned US vessel",
       font=font(SERIF_B, 25), fill=INK)
para("Iran's Revolutionary Guards say they took an unmanned American boat "
     "in the Strait of Hormuz, days after a US F-16 went down nearby and "
     "its pilot was rescued.",
     font(SANS, 16), x + 16, ry + 110, cw - 32, 21)
d.text((x + 16, ry + 206), "Source: Malay Mail / Reuters  •  6 Dec 2026",
       font=font(SANS_B, 13), fill=(90, 90, 90))
# China tunnel fire
x = M + cw + 16
card(x, ry, cw, rh, TEAL)
d.text((x + 16, ry + 20), "CHINA", font=font(SANS_B, 14), fill=TEAL)
d.text((x + 16, ry + 42), "Tunnel fire in Fujian",
       font=font(SERIF_B, 25), fill=INK)
d.text((x + 16, ry + 72), "kills 26 people",
       font=font(SERIF_B, 25), fill=INK)
para("A truck fire in the Jikeng tunnel trapped dozens of travellers in "
     "eastern China, in the deadliest tunnel blaze in years, state media "
     "reported.",
     font(SANS, 16), x + 16, ry + 110, cw - 32, 21)
d.text((x + 16, ry + 206), "Source: South China Morning Post  •  6 Dec 2026",
       font=font(SANS_B, 13), fill=(90, 90, 90))

# ---- Row 3: three cards ----
ry3, rh3 = 676, 268
cw3 = (W - 2 * M - 32) // 3
# F1
x = M
card(x, ry3, cw3, rh3, GOLD)
d.text((x + 14, ry3 + 18), "SPORT", font=font(SANS_B, 13), fill=GOLD)
d.text((x + 14, ry3 + 40), "Norris on pole for",
       font=font(SERIF_B, 21), fill=INK)
d.text((x + 14, ry3 + 64), "Abu Dhabi finale",
       font=font(SERIF_B, 21), fill=INK)
para("Lando Norris beat McLaren team-mate Oscar Piastri to pole for the "
     "season-ending Abu Dhabi Grand Prix, locking out the front row at "
     "Yas Marina.",
     font(SANS, 15), x + 14, ry3 + 96, cw3 - 28, 20)
d.text((x + 14, ry3 + 236), "Source: PA Media  •  6 Dec 2026",
       font=font(SANS_B, 12), fill=(90, 90, 90))
# US jobs
x = M + cw3 + 16
card(x, ry3, cw3, rh3, NAVY)
d.text((x + 14, ry3 + 18), "ECONOMY", font=font(SANS_B, 13), fill=NAVY)
d.text((x + 14, ry3 + 40), "US sheds 6,000 jobs",
       font=font(SERIF_B, 21), fill=INK)
d.text((x + 14, ry3 + 64), "as rate dips to 4%",
       font=font(SERIF_B, 21), fill=INK)
para("The US economy lost 6,000 jobs in November while unemployment "
     "edged down to 4%, a surprise for markets days before the Federal "
     "Reserve's rate decision.",
     font(SANS, 15), x + 14, ry3 + 96, cw3 - 28, 20)
d.text((x + 14, ry3 + 236), "Source: Associated Press  •  6 Dec 2026",
       font=font(SANS_B, 12), fill=(90, 90, 90))
# G20 invites
x = M + 2 * (cw3 + 16)
card(x, ry3, cw3, rh3, RED)
d.text((x + 14, ry3 + 18), "DIPLOMACY", font=font(SANS_B, 13), fill=RED)
d.text((x + 14, ry3 + 40), "Trump invites Tinubu",
       font=font(SERIF_B, 21), fill=INK)
d.text((x + 14, ry3 + 64), "and Ruto to G20",
       font=font(SERIF_B, 21), fill=INK)
para("President Donald Trump invited Nigeria's Bola Tinubu and Kenya's "
     "William Ruto as guests to the G20 summit in Miami, planned for "
     "14-15 December.",
     font(SANS, 15), x + 14, ry3 + 96, cw3 - 28, 20)
d.text((x + 14, ry3 + 236), "Source: ThisDay  •  6 Dec 2026",
       font=font(SANS_B, 12), fill=(90, 90, 90))

# ---- Footer ----
d.line([M, 966, W - M, 966], fill=INK, width=1)
d.text((W // 2, 976),
       "All stories dated Sunday 6 December 2026. Every story names its source above.",
       font=font(SANS, 13), fill=(90, 90, 90), anchor="mt")

img.save("/home/hatch/workspace/makefun/batch-new-20261206-0053/repos/news-today-one-image/entry.png",
         optimize=True)
print("saved")
