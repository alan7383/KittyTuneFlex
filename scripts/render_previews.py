# SPDX-License-Identifier: OFL-1.1
"""Render the README specimens from the bundled variable font."""

from __future__ import annotations

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image, ImageDraw

from render_compare import SheetCanvas, find_skia_toolchain, run_pil_backend, run_skia_backend


ROOT = Path(__file__).resolve().parents[1]
FONT_PATH = ROOT / "fonts/KittyTuneFlex.ttf"
PREVIEWS_DIR = ROOT / "previews"
WIDTH = 1440

INK = "#18251e"
PAPER = "#f5ebdc"
CREAM = "#fff7e9"
LIME = "#ddecaa"
LAVENDER = "#e4d8f7"
PLUM = "#29243a"

ALPHABET = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def lettering(sheet, sample, x, baseline, size, color=INK, **style):
    sheet.text(sample, x, baseline, size, color=0xFF000000 | int(color[1:], 16), **style)


def board(layers, name, height, background):
    sheet = SheetCanvas(WIDTH, height, layers / name, bg=0)
    sheet.start()
    return sheet, Image.new("RGB", (WIDTH, height), background)


def disc(draw, x, y, radius, *, fill=None, outline=None, width=1):
    draw.ellipse(
        (x - radius, y - radius, x + radius, y + radius),
        fill=fill, outline=outline, width=width,
    )


def cover(layers):
    sheet = SheetCanvas(WIDTH, 700, layers / "hero_specimen.png", bg=0)
    sheet.start()
    y, x = np.ogrid[:sheet.height, :sheet.width]
    light = np.exp(-(((x - 1130) / 610) ** 2 + ((y - 260) / 510) ** 2))
    palette = np.array([16, 24, 20]) + light[:, :, None] * [14, 20, 12]
    grain = np.random.default_rng(21).integers(-1, 2, (sheet.height, sheet.width, 1))
    background = Image.fromarray(np.clip(palette + grain, 0, 255).astype(np.uint8))
    art = ImageDraw.Draw(background)

    x, y = 1170, 350
    disc(art, x + 8, y + 10, 319, fill="#111a15")
    disc(art, x, y, 316, fill="#233328", outline="#7b9069", width=2)
    for index, radius in enumerate(range(187, 314, 6)):
        disc(art, x, y, radius, outline="#405343" if index % 3 else "#4c6250")
    for radius in (211, 261, 300):
        art.arc((x-radius, y-radius, x+radius, y+radius), 210, 267, fill="#6a8065", width=2)
    disc(art, x, y, 179, fill=LIME)
    disc(art, x, y, 160, outline="#aabc7e", width=2)
    art.line((74, 566, 744, 566), fill="#586f59", width=2)

    lettering(sheet, "KittyTune Flex", 74, 103, 39, CREAM, wght=675, rond=100)
    lettering(sheet, "Привет!", 64, 393, 179, CREAM, wght=860, rond=100, opsz=22)
    lettering(sheet, "Cyrillic for Google Sans Flex", 77, 468, 32, "#cfddc3", wght=460)
    lettering(sheet, "Аа   Жж   Фф   Щщ   Ъъ   Яя", 77, 628, 34, LIME, wght=515)
    lettering(sheet, "Ж", x, y + 101, 281, "#233328", align="center", wght=816, rond=100, opsz=48)
    return sheet, background


def languages(layers):
    sheet, background = board(layers, "sheet_languages.png", 858, PAPER)
    art = ImageDraw.Draw(background)
    art.rounded_rectangle((740, 43, 1394, 815), radius=32, fill=PLUM)

    lettering(sheet, "Cyrillic in use", 72, 112, 28, "#793c31", wght=645)
    lettering(sheet, "Слушай", 62, 302, 145, wght=810, rond=100, opsz=20)
    lettering(sheet, "своё.", 66, 444, 156, wght=810, rond=100, opsz=20)
    lettering(sheet, "KittyTune Mix · Ночной эфир", 75, 533, 33, wght=475, opsz=14)

    beat = (8, 18, 32, 16, 48, 68, 35, 11, 27, 57, 78, 43, 26, 63, 103, 62, 24,
            39, 75, 52, 18, 34, 67, 45, 18, 28, 12)
    for i, level in enumerate(beat):
        x = 76 + i * 21
        art.rounded_rectangle((x, 699 - level, x + 8, 699 + level), radius=4, fill="#a84c37")

    lettering(sheet, "Liner notes", 791, 123, 36, CREAM, wght=670)
    samples = [
        ("Українська", "Київ після дощу"),
        ("Беларуская", "Ціхі вечар"),
        ("Српски", "Ноћни програм"),
        ("Български", "След полунощ"),
        ("Қазақша", "Кешкі әуен"),
        ("Татарча", "Яңа җырлар"),
    ]
    for i, (language, phrase) in enumerate(samples):
        y = 179 + i * 101
        lettering(sheet, language, 793, y, 22, "#d9c3f4", wght=560, opsz=14)
        lettering(sheet, phrase, 791, y + 47, 42, CREAM, wght=553, rond=100, opsz=14)
        if i < len(samples) - 1:
            art.line((793, y + 68, 1345, y + 68), fill="#574763", width=1)
    return sheet, background


def side_by_side(sheet, x, top, width, title, word, size, color, labels, styles):
    lettering(sheet, title, x + 30, top + 44, 24, color, wght=650)
    for portion, label, style in zip((.27, .73), labels, styles):
        center = x + width * portion
        lettering(sheet, word, center, top + 142, size, color, align="center", **style)
        lettering(sheet, label, center, top + 178, 21, color, align="center", wght=540)


def axes(layers):
    sheet, background = board(layers, "sheet_multiaxis.png", 1010, LAVENDER)
    art = ImageDraw.Draw(background)
    lettering(sheet, "Six axes", 55, 109, 76, PLUM, wght=770, rond=100)
    art.rounded_rectangle((55, 155, 757, 486), radius=26, fill=PLUM)
    lettering(sheet, "Weight  /  wght", 90, 214, 28, CREAM, wght=645)
    for x, wght in ((223, 250), (589, 900)):
        lettering(sheet, "Ритм", x, 385, 117, CREAM, align="center", wght=wght)
        lettering(sheet, str(wght), x, 443, 23, "#dbcbed", align="center", wght=540)

    art.rounded_rectangle((779, 155, 1385, 486), radius=26, fill="#f2b591")
    lettering(sheet, "Width  /  wdth", 815, 214, 28, PLUM, wght=645)
    for y, width in ((326, 65), (442, 151)):
        lettering(sheet, "Волна", 810, y, 101, PLUM, wght=505, wdth=width)
        lettering(sheet, str(width), 1343, y, 23, PLUM, align="right", wght=540)

    panels = [
        (55, 511, "#e1edba", INK, "Roundness  /  ROND", "Пульс", 77, ("0", "100"),
         (dict(wght=820, rond=0), dict(wght=820, rond=100))),
        (732, 511, "#faf2e4", PLUM, "Slant  /  slnt", "Эхо", 94, ("0", "−10"),
         (dict(wght=625, slnt=0), dict(wght=625, slnt=-10))),
        (55, 749, "#faf2e4", PLUM, "Optical size  /  opsz", "Форма", 77, ("6", "144"),
         (dict(wght=490, opsz=6), dict(wght=490, opsz=144))),
        (732, 749, "#3e3650", CREAM, "Grade  /  GRAD", "Джаз", 85, ("0", "100"),
         (dict(wght=400, grad=0), dict(wght=400, grad=100))),
    ]
    for x, y, backdrop, color, title, word, size, labels, styles in panels:
        width = 653
        art.rounded_rectangle((x, y, x + width, y + 206), radius=26, fill=backdrop)
        side_by_side(sheet, x, y, width, title, word, size, color, labels, styles)
    return sheet, background


def alphabet(layers):
    sheet, background = board(layers, "sheet_alphabet.png", 876, "#f7efdf")
    art = ImageDraw.Draw(background)
    art.rounded_rectangle((45, 43, 489, 831), radius=30, fill="#cd623e")
    art.arc((-220, 458, 500, 1165), 201, 291, fill="#f09470", width=2)
    art.arc((-205, 482, 475, 1138), 200, 294, fill="#f09470", width=2)
    art.arc((-183, 506, 452, 1111), 200, 295, fill="#f09470", width=2)
    # Cover the part of the arcs that extends beyond the colored panel.
    art.rectangle((0, 831, WIDTH, 875), fill="#f7efdf")
    art.rectangle((0, 43, 44, 831), fill="#f7efdf")

    lettering(sheet, "А", 267, 418, 360, CREAM, align="center", wght=780, rond=100)
    lettering(sheet, "я", 279, 748, 415, "#542a20", align="center", wght=420, slnt=-10, opsz=42)

    lettering(sheet, "А–Я", 548, 143, 87, wght=760, rond=100)
    lettering(sheet, "Russian alphabet", 553, 192, 27, "#6a5147", wght=500)
    for chart, title, top, weight in (
        (ALPHABET, "Uppercase", 267, 670),
        (ALPHABET.lower(), "Lowercase", 589, 500),
    ):
        lettering(sheet, title, 552, top, 23, "#743a2d", wght=620)
        for row in range(3):
            for column, glyph in enumerate(chart[row * 11:(row + 1) * 11]):
                lettering(sheet, glyph, 575 + column * 73, top + 78 + row * 77, 62,
                          align="center", wght=weight, rond=100)
    art.line((550, 518, 1359, 518), fill="#dccaad", width=1)
    return sheet, background


def extended(layers):
    sheet, background = board(layers, "sheet_extended.png", 786, "#242036")
    art = ImageDraw.Draw(background)
    art.rounded_rectangle((51, 169, 674, 728), radius=34, fill="#e9cef9")
    for radius in (164, 181, 198, 215):
        disc(art, 362, 424, radius, outline="#d0aee4")
    disc(art, 586, 260, 14, fill="#d1934f")
    disc(art, 151, 577, 8, fill="#76608d")

    lettering(sheet, "Deep cuts", 48, 113, 78, CREAM, wght=775, rond=100)
    lettering(sheet, "ꙮ", 362, 515, 315, PLUM, align="center", wght=690, rond=100, opsz=48)
    lettering(sheet, "Multiocular O", 362, 669, 27, PLUM, align="center", wght=650)
    lettering(sheet, "U+A66E", 362, 699, 21, "#68517a", align="center", wght=520)

    groups = [
        ("More Cyrillic", "Є   Ї   Љ   Ә   Ө", LIME),
        ("Historical letters", "Ѣ   Ѳ   Ѧ   Ѫ   Ꙗ", "#eed2f8"),
        ("Combining marks", "А\u0483    д\u2DE3    а\u2DF6    о\u0489", "#f8c6a5"),
    ]
    for i, (label, sample, color) in enumerate(groups):
        top = 213 + i * 181
        lettering(sheet, label, 732, top, 25, "#d3bddb", wght=560)
        lettering(sheet, sample, 728, top + 109, 84, color, wght=585, opsz=22, rond=100)
        if i < len(groups) - 1:
            art.line((732, top + 145, 1377, top + 145), fill="#5b4c6d")
    return sheet, background


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=PREVIEWS_DIR)
    output = parser.parse_args().out_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(prefix="kittytune-specimens-") as directory:
        layers = Path(directory)
        boards = [make(layers) for make in (cover, languages, axes, alphabet, extended)]
        sheets = [sheet for sheet, _ in boards]
        for sheet in sheets:
            sheet.finish()
        toolchain = find_skia_toolchain()
        if toolchain:
            run_skia_backend(FONT_PATH, sheets, False, toolchain)
        else:
            run_pil_backend(FONT_PATH, sheets, False)
        for sheet, background in boards:
            with Image.open(sheet.out_path) as lettering_layer:
                background.paste(lettering_layer, (0, 0), lettering_layer.getchannel("A"))
            background.save(output / sheet.out_path.name, optimize=True)
    print(f"Rendered {len(boards)} specimens in {output}")


if __name__ == "__main__":
    main()
