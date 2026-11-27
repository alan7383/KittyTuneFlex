# SPDX-License-Identifier: OFL-1.1
"""Generate clean, editorial specimen sheets for KittyTune Flex using Skia + HarfBuzz."""

from __future__ import annotations

import sys
from pathlib import Path

from fontTools.ttLib import TTFont

SCRIPTS_DIR = Path(__file__).resolve().parent
ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

from render_compare import (  # noqa: E402
    LOWER_TOKENS,
    UPPER_TOKENS,
    SheetCanvas,
    build_contact_sheet,
    build_extended_sheet,
    build_multiaxis_sheet,
    find_skia_toolchain,
    run_pil_backend,
    run_skia_backend,
)

FONT_PATH = ROOT / "fonts" / "KittyTuneFlex.ttf"
PREVIEWS_DIR = ROOT / "previews"


def build_hero_specimen(out_path: Path) -> SheetCanvas:
    """Minimal light specimen showcasing KittyTune's exact Flex typography (opsz=14, ROND=100 headlines + ROND=0 body)."""
    c = SheetCanvas(1680, 740, out_path, bg=0xFFF8FAFC)
    c.start()

    c.rect(28, 28, 1624, 684, fill=0xFFFFFFFF, stroke=0xFFCBD5E1, stroke_w=1.5)

    # Top metadata line (body style: ROND=0, opsz=14)
    c.text("KITTYTUNE FLEX", 64, 72, 14, color=0xFF2563EB, wght=700, opsz=14, rond=0)
    c.text(
        "Google Sans Flex 3.007  |  Cyrillic Extension  |  509 Cyrillic Codepoints  |  OFL-1.1",
        1616,
        72,
        14,
        color=0xFF64748B,
        align="right",
        wght=400,
        opsz=14,
        rond=0,
    )
    c.line(64, 92, 1616, 92, 0xFFE2E8F0, 1.0)

    # KittyTune headline style (ROND=100, opsz=14 — matching Type.kt customFamilyRounded)
    c.text("Привет, KittyTune Flex.", 64, 198, 86, color=0xFF090D16, wght=700, opsz=14, rond=100)
    c.text("Музыка без границ — native Cyrillic in six variable axes.", 64, 266, 32, color=0xFF475569, wght=400, opsz=14, rond=100)

    c.line(64, 304, 1616, 304, 0xFFE2E8F0, 1.0)

    # Alphabet overview (matching KittyTune body & headline contrast)
    c.text("UPPERCASE & LOWERCASE  (wght=400, opsz=14, ROND=0)", 64, 342, 12.5, color=0xFF64748B, wght=600, opsz=14, rond=0)
    c.text("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ  ЄІЇЎЂЉЊЋЏӨҮ₽", 64, 386, 28, color=0xFF0F172A, wght=400, opsz=14, rond=0)
    c.text("абвгдеёжзийклмнопрстуфхцчшщъыьэюя  єіїўђљњћџөү", 64, 434, 28, color=0xFF334155, wght=400, opsz=14, rond=0)

    c.line(64, 474, 1616, 474, 0xFFE2E8F0, 1.0)

    # KittyTune project weights & axes strip
    c.text("VARIABLE AXES & KITTYTUNE STYLES  (opsz=14)", 64, 510, 12.5, color=0xFF64748B, wght=600, opsz=14, rond=0)
    styles = [
        ("wght=300", "Привет", dict(wght=300, rond=0, slnt=0, wdth=100)),
        ("wght=400", "Привет", dict(wght=400, rond=0, slnt=0, wdth=100)),
        ("wght=700", "Привет", dict(wght=700, rond=0, slnt=0, wdth=100)),
        ("wght=900", "Привет", dict(wght=900, rond=0, slnt=0, wdth=100)),
        ("ROND=100", "Привет", dict(wght=700, rond=100, slnt=0, wdth=100)),
        ("slnt=-10", "Привет", dict(wght=400, rond=0, slnt=-10, wdth=100)),
    ]
    col_w = 1552 / len(styles)
    for i, (label, sample, kw) in enumerate(styles):
        x = 64 + i * col_w
        c.text(label, x, 550, 13, color=0xFF64748B, wght=600, opsz=14, rond=0)
        c.text(sample, x, 616, 48, color=0xFF090D16, opsz=14, **kw)

    c.line(64, 650, 1616, 650, 0xFFE2E8F0, 1.0)
    c.text(
        "Built in native Google Sans Flex master anatomy — matching H / O / n / o stems, bowls, arches, and ink traps.",
        64,
        684,
        14,
        color=0xFF475569,
        wght=400,
        opsz=14,
        rond=0,
    )

    c.finish()
    return c


def build_languages_specimen(out_path: Path) -> SheetCanvas:
    """Clean light editorial sheet showing multilingual Cyrillic typesetting in KittyTune's style."""
    samples = [
        ("Russian", "wght=400 / 700", "Привет, KittyTune Flex — Включай любимую музыку и слушай без ограничений."),
        ("Ukrainian", "wght=400 / 700", "Зберігай улюблені треки та ділися настроєм із друзями щодня."),
        ("Belarusian", "wght=400 / 700", "Утульны гук і хуткі пошук у любым кутку свету."),
        ("Serbian", "wght=400 / 700", "Ђурђевдан је донео нове мелодије, чист ритам и љубав."),
        ("Bulgarian", "wght=400 / 700", "Щастливи звуци и плавна типография за всеки екран."),
        ("Kazakh", "wght=400 / 700", "Әсем әуен мен сапалы дыбыс әрбір тыңдарманға арналған."),
        ("Tatar", "wght=400 / 700", "Матур көйләр һәм яңа җырлар һәрвакыт яныңда."),
        ("Kyrgyz", "wght=400 / 700", "Кыргызча музыка жана үн сапаты ар дайым жогорку деңгээлде."),
    ]

    width = 1680
    margin = 28
    header_h = 84
    row_h = 104
    gap = 10
    total_h = margin * 2 + header_h + 12 + len(samples) * (row_h + gap)

    c = SheetCanvas(width=width, height=total_h, out_path=out_path, bg=0xFFF8FAFC)
    c.start()

    c.rect(margin, margin, width - 2 * margin, header_h - 12, fill=0xFFFFFFFF, stroke=0xFFCBD5E1, stroke_w=1.5)
    c.text("Multilingual Cyrillic Typesetting", margin + 18, margin + 32, 22, color=0xFF0F172A, wght=700, opsz=18, rond=100)
    c.text(
        "KittyTune Flex  |  Headlines in ROND=100 (opsz=14, wght=700) & body text in ROND=0 (opsz=14, wght=400)",
        margin + 18,
        margin + 58,
        14,
        color=0xFF475569,
        wght=400,
        opsz=14,
    )

    y = margin + header_h + 12
    for lang, note, sentence in samples:
        c.rect(margin, y, width - 2 * margin, row_h, fill=0xFFFFFFFF, stroke=0xFFE2E8F0, stroke_w=1.2)
        c.rect(margin, y, 170, row_h, fill=0xFFF1F5F9, stroke=0xFFE2E8F0, stroke_w=1.0)
        c.text(lang, margin + 18, y + 44, 16, color=0xFF0F172A, wght=700, opsz=14, rond=100)
        c.text(note, margin + 18, y + 68, 12, color=0xFF64748B, wght=500, opsz=14, rond=0)

        # Headline weight (ROND=100, wght=700) and Body weight (ROND=0, wght=400)
        c.text(sentence, margin + 194, y + 42, 23, color=0xFF090D16, wght=700, opsz=14, rond=100)
        c.text(sentence, margin + 194, y + 80, 23, color=0xFF334155, wght=400, opsz=14, rond=0)
        y += row_h + gap

    c.finish()
    return c


def main() -> None:
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    # Remove old dark-theme PNGs if present
    for old in ("specimen_axes.png", "specimen_alphabet.png", "specimen_extended.png", "specimen_multilingual.png"):
        p = PREVIEWS_DIR / old
        if p.exists():
            p.unlink()

    font = TTFont(FONT_PATH)
    cmap = font.getBestCmap() or {}
    rev_latin = {cmap[ord(ch)]: ch for ch in "ABEKMHOPCTXaeopcyxSIJsijYhIlGQqWw" if ord(ch) in cmap}

    sheets = [
        build_hero_specimen(PREVIEWS_DIR / "hero_specimen.png"),
        build_contact_sheet(
            PREVIEWS_DIR / "sheet_uppercase.png",
            "Uppercase Cyrillic vs Native Latin Reference",
            "KittyTune Flex  |  Size: 64px  |  Regular (400) & Bold (700)  |  opsz=18, wdth=100, ROND=0",
            UPPER_TOKENS,
            cmap,
            rev_latin,
            font_size=64.0,
            is_lower=False,
        ),
        build_contact_sheet(
            PREVIEWS_DIR / "sheet_lowercase.png",
            "Lowercase Cyrillic vs Native Latin Reference",
            "KittyTune Flex  |  Size: 64px  |  Regular (400) & Bold (700)  |  opsz=18, wdth=100, ROND=0",
            LOWER_TOKENS,
            cmap,
            rev_latin,
            font_size=64.0,
            is_lower=True,
        ),
        build_multiaxis_sheet(PREVIEWS_DIR / "sheet_multiaxis.png", "KittyTune Flex", "OFL-1.1"),
        build_extended_sheet(PREVIEWS_DIR / "sheet_extended.png", "KittyTune Flex", "OFL-1.1"),
        build_languages_specimen(PREVIEWS_DIR / "sheet_languages.png"),
    ]

    toolchain = find_skia_toolchain()
    if toolchain is not None:
        print("Rendering previews with Skia + HarfBuzz...")
        run_skia_backend(FONT_PATH, sheets, False, toolchain)
    else:
        print("Rendering previews with Pillow FreeType fallback...")
        run_pil_backend(FONT_PATH, sheets, False)

    print(f"Generated {len(sheets)} preview sheets for {len(font.getGlyphOrder())} glyphs.")


if __name__ == "__main__":
    main()
