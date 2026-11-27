# KittyTune Flex

**KittyTune Flex** is an open-source Cyrillic extension of **Google Sans Flex 3.007**, built natively in the font's six-axis variable master space.

![KittyTune Flex Specimen](previews/hero_specimen.png)

## Why This Exists

Official `Google Sans Flex` still lacks Cyrillic coverage, causing Android, web, and desktop interfaces to fall back to mismatched system fonts whenever Cyrillic text appears alongside Latin UI elements. People have been running into this across the ecosystem:

- [google/fonts#10631](https://github.com/google/fonts/issues/10631): Google Sans Flex missing Cyrillic support
- [r/pixel_phones](https://www.reddit.com/r/pixel_phones/comments/1u8bhp8/google_uses_different_font_for_cyrillic_characters/): Google uses a different fallback font for Cyrillic characters
- [r/android_beta](https://www.reddit.com/r/android_beta/comments/1mqo2su/cyrillic_font_is_disgusting/): Cyrillic fallback mismatch in Android UI

KittyTune Flex constructs every Cyrillic glyph directly in Google Sans Flex's native master geometry, matching the stems, bowls, arches, ink traps, and six-axis interpolation of the original Latin typeface.

## Variable Axes

KittyTune Flex preserves all **6 variable axes** of Google Sans Flex 3.007:

| Axis | Name | Range | Default |
| :--- | :--- | :--- | :--- |
| `wght` | Weight | `1` – `1000` | `400` |
| `wdth` | Width | `25` – `151` | `100` |
| `slnt` | Slant | `-10` – `0` | `0` |
| `ROND` | Roundness | `0` – `100` | `0` |
| `GRAD` | Grade | `0` – `100` | `0` |
| `opsz` | Optical Size | `6` – `144` | `18` |

## Character Coverage

- **1,134** total glyphs / **1,029** Unicode codepoints / **509** Cyrillic codepoints
- **Modern Cyrillic**: Russian, Ukrainian, Belarusian, Serbian, Bulgarian, Macedonian, Kazakh, Tatar, Bashkir, Kyrgyz, Mongolian, and more
- **Cyrillic Extended (`0400–04FF`) & Supplement (`0500–052F`)**
- **Historical & Extended-A/B/C**: Yat (`Ѣѣ`), Fita (`Ѳѳ`), Izhitsa (`Ѵѵ`), Yus (`Ѧѧ Ѫѫ`), Multiocular O (`ꙮ`), Abkhaz/Komi/Church Slavonic letters, and combining Titlo/superscript marks
- **Currency & Latin**: Ruble (`₽`) plus the complete original Latin, numeric, and punctuation set from Google Sans Flex 3.007

## Specimen Sheets

All sheets below are rendered directly with Skia + HarfBuzz.

### Multi-Axis Stress Test (`wght`, `wdth`, `ROND`, `slnt`, `opsz`, `GRAD`)

![Multi-Axis Stress Sheet](previews/sheet_multiaxis.png)

### Uppercase Cyrillic vs. Native Latin Reference

![Uppercase Contact Sheet](previews/sheet_uppercase.png)

### Lowercase Cyrillic vs. Native Latin Reference

![Lowercase Contact Sheet](previews/sheet_lowercase.png)

### Extended, Historical & Combining Cyrillic

![Extended Cyrillic Sheet](previews/sheet_extended.png)

### Multilingual Typesetting

![Multilingual Sheet](previews/sheet_languages.png)

## Usage

### Download

Download the latest package from [GitHub Releases](https://github.com/alan7383/KittyTuneFlex/releases/latest) or grab individual files in [`fonts/`](fonts/):
- [`fonts/KittyTuneFlex.ttf`](fonts/KittyTuneFlex.ttf): Desktop, Android, Compose, and OS installation
- [`fonts/KittyTuneFlex.woff2`](fonts/KittyTuneFlex.woff2): Web (`@font-face`)

### CSS (Web)

```css
@font-face {
  font-family: "KittyTune Flex";
  src: url("./fonts/KittyTuneFlex.woff2") format("woff2-variations");
  font-weight: 1 1000;
  font-stretch: 25% 151%;
  font-style: oblique 0deg 10deg;
  font-display: swap;
}

body {
  font-family: "KittyTune Flex", sans-serif;
  font-variation-settings: "opsz" 14, "ROND" 0;
}

h1, h2 {
  font-family: "KittyTune Flex", sans-serif;
  font-variation-settings: "opsz" 14, "ROND" 100;
}
```

### Jetpack Compose / Compose Multiplatform

```kotlin
val kittyTuneFlex = FontFamily(
    Font(
        resource = Res.font.kittytune_flex,
        variationSettings = FontVariation.Settings(
            FontVariation.weight(400),
            FontVariation.Setting("opsz", 14f),
            FontVariation.Setting("ROND", 0f),
        )
    )
)
```

## Building From Source

Requires Python 3.10+ and `fonttools`:

```bash
pip install fonttools brotli pillow numpy
python scripts/build_cyrillic.py
```

To regenerate the preview specimen sheets (uses Skia + HarfBuzz when a local Skiko/Gradle cache is present, with a Pillow FreeType fallback):

```bash
python scripts/render_previews.py
```

## Credits

- **Cyrillic design & variable font engineering**: Built for the KittyTune ecosystem ([Android](https://github.com/alan7383/kittytune), [Desktop](https://github.com/alan7383/KittyTuneDesktop), and [Website](https://github.com/alan7383/kittytune-website))
- **Letterform reviews & feedback**: Special thanks to [@dyr00l](https://github.com/dyr00l) for reviewing every character, proportion, and spacing pass throughout development
- **Upstream typeface**: Google LLC / The Google Sans Flex Project Authors

## License

Licensed under the **SIL Open Font License, Version 1.1 (OFL-1.1)**. See [OFL.txt](OFL.txt) for full terms.
