# SPDX-License-Identifier: OFL-1.1
"""Generate high-resolution specimen sheets for KittyTune Flex using Skia + HarfBuzz."""

from __future__ import annotations

import sys
from pathlib import Path

from fontTools.ttLib import TTFont

SCRIPTS_DIR = Path(__file__).resolve().parent
ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

from render_compare import (  # noqa: E402
    SheetCanvas,
    find_skia_toolchain,
    run_pil_backend,
    run_skia_backend,
)

FONT_PATH = ROOT / "fonts" / "KittyTuneFlex.ttf"
PREVIEWS_DIR = ROOT / "previews"

BG_DARK = 0xFF0D1117
CARD_DARK = 0xFF161B22
BORDER_DARK = 0xFF262C36
TEXT_PRIMARY = 0xFFF0F6FC
TEXT_MUTED = 0xFF8B949E
TEXT_DIM = 0xFF6E7681
ACCENT = 0xFF79C0FF
ACCENT_WARM = 0xFFD2A8FF
ACCENT_GREEN = 0xFF7EE787


def build_hero_specimen(out_path: Path) -> SheetCanvas:
    c = SheetCanvas(1600, 760, out_path, bg=BG_DARK)
    c.start()

    # Subtle top accent bar and frame
    c.rect(40, 36, 1520, 688, fill=CARD_DARK, stroke=BORDER_DARK, stroke_w=1.5)
    c.rect(40, 36, 1520, 4, fill=ACCENT)

    c.text("KITTYTUNE FLEX", 84, 96, 16, color=ACCENT, wght=700, wdth=110)
    c.text("OFL-1.1  /  6 VARIABLE AXES  /  509 CYRILLIC CODEPOINTS", 1516, 96, 14, color=TEXT_DIM, align="right", wght=600)

    c.text("Привет Google Sans", 84, 212, 92, color=TEXT_PRIMARY, wght=650, rond=35, opsz=72)
    c.text("Музыка без границ.", 84, 326, 86, color=ACCENT_WARM, wght=500, rond=80, opsz=72)

    c.line(84, 376, 1516, 376, BORDER_DARK, 1.5)

    # Alphabet showcase line
    c.text("Аа Бб Вв Гг Дд Ее Ёё Жж Зз Ии Йй Кк Лл Мм", 84, 444, 34, color=TEXT_PRIMARY, wght=450)
    c.text("Нн Оо Пп Рр Сс Тт Уу Фф Хх Цц Чч Шш Щщ Ъъ Ыы Ьь Ээ Юю Яя", 84, 498, 30, color=TEXT_MUTED, wght=400)

    c.line(84, 536, 1516, 536, BORDER_DARK, 1.5)

    # Style strip
    styles = [
        ("Thin 100", "Привет", dict(wght=100)),
        ("Regular 400", "Привет", dict(wght=400)),
        ("Bold 700", "Привет", dict(wght=700)),
        ("Black 1000", "Привет", dict(wght=1000)),
        ("Rounded", "Привет", dict(wght=600, rond=100)),
        ("Italic -10", "Привет", dict(wght=500, slnt=-10)),
    ]
    col_w = 1432 / len(styles)
    for i, (label, sample, kw) in enumerate(styles):
        x = 84 + i * col_w
        c.text(label, x, 580, 14, color=TEXT_DIM, wght=600)
        c.text(sample, x, 646, 44, color=TEXT_PRIMARY, **kw)

    c.finish()
    return c


def build_axes_specimen(out_path: Path) -> SheetCanvas:
    c = SheetCanvas(1600, 1080, out_path, bg=BG_DARK)
    c.start()

    c.text("Six-Axis Variable Interpolation", 56, 78, 36, color=TEXT_PRIMARY, wght=700)
    c.text("Native Google Sans Flex master anatomy across every Cyrillic glyph", 56, 114, 18, color=TEXT_MUTED, wght=400)

    rows = [
        ("wght", "Weight  1 - 1000", [
            ("100", dict(wght=100)),
            ("300", dict(wght=300)),
            ("400", dict(wght=400)),
            ("600", dict(wght=600)),
            ("800", dict(wght=800)),
            ("1000", dict(wght=1000)),
        ], "Жизнь HАH"),
        ("wdth", "Width  25 - 151", [
            ("50", dict(wdth=50, wght=500)),
            ("75", dict(wdth=75, wght=500)),
            ("100", dict(wdth=100, wght=500)),
            ("125", dict(wdth=125, wght=500)),
            ("151", dict(wdth=151, wght=500)),
        ], "Дёготь"),
        ("ROND", "Roundness  0 - 100", [
            ("0", dict(rond=0, wght=700)),
            ("25", dict(rond=25, wght=700)),
            ("50", dict(rond=50, wght=700)),
            ("75", dict(rond=75, wght=700)),
            ("100", dict(rond=100, wght=700)),
        ], "Фёдор OВO"),
        ("slnt", "Slant  0 to -10", [
            ("0", dict(slnt=0, wght=500)),
            ("-2.5", dict(slnt=-2.5, wght=500)),
            ("-5", dict(slnt=-5, wght=500)),
            ("-7.5", dict(slnt=-7.5, wght=500)),
            ("-10", dict(slnt=-10, wght=500)),
        ], "Щука nаn"),
        ("GRAD", "Grade  0 - 100", [
            ("0", dict(grad=0, wght=500)),
            ("35", dict(grad=35, wght=500)),
            ("70", dict(grad=70, wght=500)),
            ("100", dict(grad=100, wght=500)),
        ], "Музыка 2026"),
        ("opsz", "Optical Size  6 - 144", [
            ("6", dict(opsz=6, wght=500)),
            ("18", dict(opsz=18, wght=500)),
            ("48", dict(opsz=48, wght=500)),
            ("144", dict(opsz=144, wght=500)),
        ], "Привет Мир"),
    ]

    y = 148
    card_h = 142
    for tag, title, stops, sample in rows:
        c.rect(56, y, 1488, card_h, fill=CARD_DARK, stroke=BORDER_DARK, stroke_w=1.2)
        c.text(tag, 82, y + 48, 26, color=ACCENT, wght=700)
        c.text(title, 82, y + 78, 15, color=TEXT_MUTED, wght=500)

        start_x = 340
        avail = 1176
        step_w = avail / len(stops)
        for i, (lbl, kw) in enumerate(stops):
            sx = start_x + i * step_w
            c.text(lbl, sx, y + 36, 13, color=TEXT_DIM, wght=600)
            c.text(sample, sx, y + 96, 28, color=TEXT_PRIMARY, **kw)
        y += card_h + 14

    c.finish()
    return c


def build_alphabet_specimen(out_path: Path) -> SheetCanvas:
    c = SheetCanvas(1600, 1260, out_path, bg=BG_DARK)
    c.start()

    c.text("Complete Modern Cyrillic Inventory", 56, 78, 36, color=TEXT_PRIMARY, wght=700)
    c.text("Uppercase, lowercase, and Slavic/Turkic/Serbian additions paired with native Latin stems", 56, 114, 18, color=TEXT_MUTED)

    upper = list("АБВГҐДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯЄІЇЎЂЉЊЋЏӨҮ₽")
    lower = list("абвгґдеёжзийклмнопрстуфхцчшщъыьэюяєіїўђљњћџөү")

    def draw_grid(title: str, glyphs: list[str], top_y: float, wght: float) -> float:
        c.text(title, 56, top_y, 20, color=ACCENT, wght=700)
        cols = 15
        cell_w = 96
        cell_h = 92
        gap = 4
        gx0 = 56
        gy0 = top_y + 20
        for idx, ch in enumerate(glyphs):
            row = idx // cols
            col = idx % cols
            x = gx0 + col * (cell_w + gap)
            y = gy0 + row * (cell_h + gap)
            c.rect(x, y, cell_w, cell_h, fill=CARD_DARK, stroke=BORDER_DARK, stroke_w=1.0)
            c.text(ch, x + cell_w / 2, y + 58, 44, color=TEXT_PRIMARY, align="center", wght=wght)
            c.text(f"U+{ord(ch):04X}", x + cell_w / 2, y + 82, 11, color=TEXT_DIM, align="center", wght=500)
        rows_count = (len(glyphs) + cols - 1) // cols
        return gy0 + rows_count * (cell_h + gap) + 28

    next_y = draw_grid("Uppercase & Currency (wght 500)", upper, 166, 500)
    next_y = draw_grid("Lowercase (wght 450)", lower, next_y + 10, 450)

    # Rhythm & proportion comparison
    c.rect(56, next_y + 6, 1488, 224, fill=CARD_DARK, stroke=BORDER_DARK, stroke_w=1.2)
    c.text("Latin-Cyrillic Rhythm & Proportion Check", 82, next_y + 42, 18, color=ACCENT_GREEN, wght=700)
    c.text("HАH  OВO  HГH  HДH  HЖH  OЗO  HИH  HКH  HЛH  HПH  OСO  OФO  HЯH", 82, next_y + 102, 34, color=TEXT_PRIMARY, wght=500)
    c.text("nаn  nбn  oвo  nгn  nдn  nжn  oзo  nиn  nкn  nлn  nпn  oсo  oфo  nяn", 82, next_y + 162, 34, color=TEXT_MUTED, wght=450)
    c.text("H, O, n, o are native Google Sans Flex Latin glyphs; Cyrillic stems, bowls, arches, and ink traps match their exact master geometry.", 82, next_y + 206, 14, color=TEXT_DIM)

    c.finish()
    return c


def build_extended_specimen(out_path: Path) -> SheetCanvas:
    c = SheetCanvas(1600, 1020, out_path, bg=BG_DARK)
    c.start()

    c.text("Extended, Historical & Combining Cyrillic", 56, 78, 36, color=TEXT_PRIMARY, wght=700)
    c.text("Full coverage across Cyrillic (0400-04FF), Supplement, Extended-A/B/C, and Titlo marks", 56, 114, 18, color=TEXT_MUTED)

    groups = [
        (
            "Turkic, Caucasian & Slavic Extensions (0400-04FF)",
            "Ғғ  Ҙҙ  Ққ  Ңң  Үү  Ұұ  Һһ  Әә  Өө  Җҗ  Ӄӄ  Ӈӈ  Ӌӌ  Ӏӏ  Ѓѓ  Ќќ  Ѐѐ  Ѝѝ  Ӑӑ  Ӓӓ  Ӗӗ  Ӯӯ  Ӱӱ  Ӳӳ  Ӵӵ  Ӹӹ",
            32,
        ),
        (
            "Cyrillic Supplement & Komi / Abkhaz / Aleut",
            "Ԁԁ  Ԃԃ  Ԅԅ  Ԇԇ  Ԉԉ  Ԋԋ  Ԍԍ  Ԏԏ  Ԑԑ  Ԓԓ  Ԕԕ  Ԗԗ  Ԙԙ  Ԛԛ  Ԝԝ  Ԟԟ  Ԡԡ  Ԣԣ  Ԥԥ  Ԧԧ  Ԩԩ  Ԫԫ  Ԭԭ  Ԯԯ",
            32,
        ),
        (
            "Historical Church Slavonic & Multiocular O",
            "Ѣѣ  Ѳѳ  Ѵѵ  Ѧѧ  Ѫѫ  Ѯѯ  Ѱѱ  Ҁҁ  Ҩҩ  Ҿҿ  Ꙁꙁ  Ꙋꙋ  Ꙑꙑ  Ꙗꙗ  Ꙩꙩ  Ꙭꙭ  ꙮ  Ꚁꚁ  Ꚉꚉ  Ꚛꚛ  ᲀᲁᲂᲃᲄᲅᲆᲇᲈ",
            32,
        ),
        (
            "Combining Diacritics, Titlo & Superscript Letters",
            "А\u030F  А\u0311  А\u0483  А\u0484  А\u0485  А\u0486  А\u0487  о\u0488  с\u0489  д\u2DE3  а\u2DF6  е\u2DF7  о\uA670  с\uA671  а\uFE2E  б\uFE2F",
            36,
        ),
    ]

    y = 154
    for title, content, size in groups:
        c.rect(56, y, 1488, 188, fill=CARD_DARK, stroke=BORDER_DARK, stroke_w=1.2)
        c.text(title, 82, y + 40, 18, color=ACCENT_WARM, wght=700)
        # Split into 2 lines if long
        tokens = content.split("  ")
        mid = len(tokens) // 2
        line1 = "  ".join(tokens[:mid])
        line2 = "  ".join(tokens[mid:])
        c.text(line1, 82, y + 98, size, color=TEXT_PRIMARY, wght=450)
        c.text(line2, 82, y + 152, size, color=TEXT_PRIMARY, wght=450)
        y += 206

    c.finish()
    return c


def build_multilingual_specimen(out_path: Path) -> SheetCanvas:
    c = SheetCanvas(1600, 960, out_path, bg=BG_DARK)
    c.start()

    c.text("Multilingual Typesetting", 56, 78, 36, color=TEXT_PRIMARY, wght=700)
    c.text("Real-world UI and editorial text across Cyrillic-script languages", 56, 114, 18, color=TEXT_MUTED)

    samples = [
        ("Russian", "Включай любимую музыку и слушай без ограничений.", dict(wght=500, rond=25)),
        ("Ukrainian", "Зберігай улюблені треки та ділися настроєм із друзями.", dict(wght=500, rond=25)),
        ("Belarusian", "Утульны гук і хуткі пошук у любым кутку свету.", dict(wght=500, rond=25)),
        ("Serbian", "Ђурђевдан је донео нове мелодије и чист ритам.", dict(wght=500, rond=25)),
        ("Bulgarian", "Щастливи звуци и плавна типография за всеки екран.", dict(wght=500, rond=25)),
        ("Kazakh", "Әсем әуен мен сапалы дыбыс әрбір тыңдарманға арналған.", dict(wght=500, rond=25)),
        ("Tatar", "Матур көйләр һәм яңа җырлар һәрвакыт яныңда.", dict(wght=500, rond=25)),
    ]

    y = 154
    row_h = 104
    for lang, sentence, kw in samples:
        c.rect(56, y, 1488, row_h, fill=CARD_DARK, stroke=BORDER_DARK, stroke_w=1.2)
        c.text(lang.upper(), 82, y + 36, 13, color=ACCENT, wght=700)
        c.text(sentence, 82, y + 78, 30, color=TEXT_PRIMARY, **kw)
        y += row_h + 12

    c.finish()
    return c


def main() -> None:
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    sheets = [
        build_hero_specimen(PREVIEWS_DIR / "hero_specimen.png"),
        build_axes_specimen(PREVIEWS_DIR / "specimen_axes.png"),
        build_alphabet_specimen(PREVIEWS_DIR / "specimen_alphabet.png"),
        build_extended_specimen(PREVIEWS_DIR / "specimen_extended.png"),
        build_multilingual_specimen(PREVIEWS_DIR / "specimen_multilingual.png"),
    ]
    toolchain = find_skia_toolchain()
    if toolchain is not None:
        print("Rendering previews with Skia + HarfBuzz...")
        run_skia_backend(FONT_PATH, sheets, False, toolchain)
    else:
        print("Rendering previews with Pillow FreeType fallback...")
        run_pil_backend(FONT_PATH, sheets, verify=False)

    font = TTFont(FONT_PATH)
    print(f"Generated {len(sheets)} preview sheets for {len(font.getGlyphOrder())} glyphs.")


if __name__ == "__main__":
    main()
