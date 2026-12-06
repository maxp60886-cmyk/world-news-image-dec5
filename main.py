#!/usr/bin/env python3
"""Sum up 5 December's world news in one image (make.fun, $100, 50 places).

Writes one PNG to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png):
1024 x 1024, under 1 MiB, no network, deterministic — running it twice
writes the same bytes.

The news is the real news of Saturday 5 December 2026, as reported that
day by the public wires (Reuters / AFP / AP, via the day's news roundups):
  1. A truck fire in a highway tunnel in Fujian, China, killed 26 people.
  2. A Russian missile hit a shopping centre in Kyiv, killing at least
     4 people and wounding 12.
  3. Militants took about 30 hostages at the Reko Diq copper-gold mine
     in Pakistan, including at least two Australians; three foreign
     nationals were killed in the security operation.
  4. A US F-16 fighter crashed near the Strait of Hormuz; the pilot was
     rescued. Iran later claimed it was downed by friendly fire.
  5. An explosion at the Russian nuclear research centre in Sarov killed
     five people.
  6. Armed men killed at least 30 people in attacks on villages in
     Plateau State, central Nigeria.
Plus the day's markets (S&P 500 -1.47%, Nasdaq -2.37%, Nikkei -2.70%,
gold +0.33%, Brent $91.63) and the US storm (tornado risk in the South,
heavy snow in the Rockies).

Layout: a newspaper front page — masthead, one lead story, five more
stories with colour-coded kickers, a markets/weather strip.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 22, 48)
GOLD = (212, 175, 55)
PAPER = (250, 247, 238)
INK = (22, 22, 28)
GREY = (100, 100, 110)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
BLUE = (30, 80, 160)
PURPLE = (110, 60, 150)
GREEN = (30, 120, 60)
ORANGE = (190, 100, 20)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_S = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_story(draw, x, y, w, kicker, color, headline, body, head_size=28, body_size=18):
    draw.rectangle([x, y, x + w, y + 6], fill=color)
    draw.text((x, y + 14), kicker, font=font(FONT_B, 18), fill=color)
    yy = y + 42
    for line in wrap(draw, headline, font(FONT_S, head_size), w):
        draw.text((x, yy), line, font=font(FONT_S, head_size), fill=INK)
        yy += head_size + 6
    yy += 4
    for line in wrap(draw, body, font(FONT_R, body_size), w):
        draw.text((x, yy), line, font=font(FONT_R, body_size), fill=(60, 60, 70))
        yy += body_size + 7
    return yy


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((36, 18), "THE WORLD IN ONE PAGE", font=font(FONT_B, 44), fill=(255, 255, 255))
    d.text((36, 76), "SATURDAY 5 DECEMBER 2026  •  THE DAY'S WORLD NEWS",
           font=font(FONT_B, 20), fill=GOLD)
    d.rectangle([0, 118, W, 124], fill=GOLD)

    # --- lead story: Fujian tunnel fire ---
    y = draw_story(
        d, 36, 150, 952, "CHINA  •  LEAD STORY", RED,
        "Tunnel truck fire kills 26 in Fujian",
        "A truck caught fire inside a highway tunnel in Fujian province, "
        "killing at least 26 people — the day's deadliest single incident.",
        head_size=40, body_size=21)
    d.line([36, y + 8, 988, y + 8], fill=(200, 195, 180), width=2)

    # --- five more stories, two columns ---
    col_w, gap = 464, 24
    left_x, right_x = 36, 36 + col_w + gap
    top = y + 26
    draw_story(d, left_x, top, col_w, "UKRAINE", BLUE,
               "Missile hits Kyiv shopping centre",
               "A Russian missile struck the Oasis shopping centre in Kyiv, "
               "killing at least four people and wounding 12.")
    draw_story(d, left_x, top + 192, col_w, "PAKISTAN", ORANGE,
               "30 hostages taken at Reko Diq mine",
               "Militants seized about 30 hostages at the Reko Diq mine, "
               "including two Australians; three foreign nationals were killed.")
    draw_story(d, left_x, top + 192 + 192, col_w, "NIGERIA", GREEN,
               "At least 30 killed in village attacks",
               "Armed men attacked villages in Plateau State, central Nigeria, "
               "killing at least 30 people over Thursday and Friday.")
    draw_story(d, right_x, top, col_w, "STRAIT OF HORMUZ", TEAL,
               "US F-16 crashes; pilot rescued",
               "A US F-16 crashed near the Strait of Hormuz; the pilot was "
               "rescued off Oman. Iran later claimed friendly fire downed it.")
    draw_story(d, right_x, top + 192, col_w, "RUSSIA", PURPLE,
               "Blast kills five at nuclear centre",
               "Five people died in an explosion at the nuclear research "
               "centre in Sarov, Russia.")
    draw_story(d, right_x, top + 192 + 192, col_w, "UNITED STATES", RED,
               "Waltz named press secretary",
               "President Trump named UN Ambassador Mike Waltz the next White "
               "House press secretary, starting 1 January.")

    # --- markets / weather strip ---
    strip_y = top + 192 + 192 + 192 - 6
    d.rectangle([0, strip_y, W, strip_y + 88], fill=NAVY)
    d.text((36, strip_y + 12), "MARKETS  •  5 DEC",
           font=font(FONT_B, 18), fill=GOLD)
    d.text((36, strip_y + 40),
           "S&P 500 7,297  −1.47%    Nasdaq 24,187  −2.37%    Nikkei 59,945  −2.70%",
           font=font(FONT_B, 22), fill=(255, 255, 255))
    d.text((36, strip_y + 64),
           "Gold $3,783  +0.33%    Brent $91.63  −1.41%    •    Storm: tornado risk in the US South, heavy snow in the Rockies",
           font=font(FONT_R, 17), fill=(200, 210, 235))
    d.text((36, H - 30),
           "Compiled from public news wires (Reuters / AFP / AP), 5 December 2026.",
           font=font(FONT_R, 15), fill=GREY)
    d.text((988, H - 30), "1/1", font=font(FONT_R, 15), fill=GREY, anchor="ra")

    img.save(os.path.join(out_dir, "entry.png"), "PNG")


if __name__ == "__main__":
    main()
