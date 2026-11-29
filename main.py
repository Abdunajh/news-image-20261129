"""World News in One Image - 29 November 2026.

Draws a 1024x1024 PNG summing up six world-news stories first reported
on Sunday 29 November 2026. Deterministic: no network, no randomness,
no timestamps. Writes to MAKEFUN_OUTPUT_DIR/entry.png.
"""

import os
import shutil

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 36

PAPER = (247, 243, 234)
INK = (20, 38, 63)
BODY = (51, 48, 42)
RULE = (201, 194, 180)
NAVY = (20, 38, 63)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)

STORIES = [
    (
        "DIPLOMACY",
        (31, 78, 121),
        "US envoys: Europe to join next Ukraine talks",
        "After meeting Putin in Moscow, Kushner says Europe will join "
        "the next round and the sides are working toward the war's "
        "biggest prisoner swap.",
    ),
    (
        "ELECTION",
        (140, 29, 47),
        "Spain votes in snap election; right leads polls",
        "38.7 million Spaniards vote for all 350 Congress seats. Final "
        "polls put the conservative PP ahead of Sanchez's Socialists, "
        "with Vox in third.",
    ),
    (
        "UKRAINE WAR",
        (154, 107, 0),
        "Ukraine's huge drone raid hits Moscow area",
        "Kyiv says it sent more than 460 drones at the Moscow region, "
        "shutting airports; Russian strikes killed at least 10 civilians "
        "in Ukraine.",
    ),
    (
        "AFGHANISTAN",
        (46, 107, 52),
        "Blast at Afghan school kills 10, wounds 110",
        "An explosion near a school in Kunar province killed at least 10 "
        "people, mostly children, and wounded more than 110, officials "
        "said.",
    ),
    (
        "EARTHQUAKE",
        (91, 74, 138),
        "Magnitude 5.0 quake shakes Los Angeles",
        "A magnitude 5.0 earthquake struck off Manhattan Beach. No "
        "casualties or major damage were reported.",
    ),
    (
        "GAZA",
        (14, 107, 107),
        "Israeli strike kills two MSF aid workers",
        "Two Doctors Without Borders staff were killed in an Israeli "
        "strike on a clinic in Gaza, the aid group said.",
    ),
]

FONT_DIR = "/usr/share/fonts/truetype/liberation"


def load_font(bold, size):
    names = []
    if bold:
        names.append("LiberationSans-Bold.ttf")
    else:
        names.append("LiberationSans-Regular.ttf")
    for name in names:
        path = os.path.join(FONT_DIR, name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, font, max_width, fill, spacing):
    lines = wrap_text(draw, text, font, max_width)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y


def draw_story(draw, x, y, width, story):
    tag, color, headline, summary = story
    kicker_font = load_font(True, 21)
    head_font = load_font(True, 31)
    body_font = load_font(False, 23)
    draw.text((x, y), tag, font=kicker_font, fill=color)
    y += 30
    draw.line([(x, y), (x + 54, y)], fill=color, width=3)
    y += 12
    y = draw_wrapped(draw, x, y, headline, head_font, width, INK, 7)
    y += 8
    draw_wrapped(draw, x, y, summary, body_font, width, BODY, 6)


def draw_masthead(draw):
    draw.rectangle([0, 0, WIDTH, 120], fill=NAVY)
    draw.line([(0, 120), (WIDTH, 120)], fill=GOLD, width=4)
    small_font = load_font(False, 24)
    big_font = load_font(True, 56)
    label = "WORLD NEWS IN ONE IMAGE"
    label_w = draw.textlength(label, font=small_font)
    draw.text(((WIDTH - label_w) / 2, 14), label, font=small_font, fill=GOLD)
    date_text = "SUNDAY 29 NOVEMBER 2026"
    date_w = draw.textlength(date_text, font=big_font)
    draw.text(((WIDTH - date_w) / 2, 48), date_text, font=big_font, fill=WHITE)


def draw_footer(draw):
    foot_font = load_font(False, 20)
    note = "Six stories first reported on 29 November 2026"
    note_w = draw.textlength(note, font=foot_font)
    draw.text(((WIDTH - note_w) / 2, 984), note, font=foot_font, fill=BODY)


def build_image():
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    col_width = (WIDTH - 2 * MARGIN - 24) // 2
    row_height = 262
    row_gap = 20
    top = 140
    for index, story in enumerate(STORIES):
        col = index % 2
        row = index // 2
        x = MARGIN + col * (col_width + 24)
        y = top + row * (row_height + row_gap)
        tag_color = story[1]
        draw.rounded_rectangle(
            [x - 10, y - 12, x + col_width + 10, y + row_height - 10],
            radius=12,
            fill=WHITE,
            outline=(221, 214, 196),
            width=1,
        )
        draw.line(
            [(x + 2, y - 12), (x + col_width - 2, y - 12)],
            fill=tag_color,
            width=4,
        )
        draw_story(draw, x, y, col_width, story)
    draw_footer(draw)
    return image


def clear_contents(path):
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    image = build_image()
    image.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()

