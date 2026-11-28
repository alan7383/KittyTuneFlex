# KittyTune Flex

![Привет! A KittyTune Flex specimen with a large Cyrillic Ж on a Material shape.](previews/hero.webp)

I made KittyTune Flex for KittyTune so the menus, playlists and artist names could use the same typeface in Cyrillic. It starts with Google Sans Flex 3.007 and adds the letters and marks I needed, plus a few that were too good to leave out.

## Get the font

[TTF for installing](fonts/KittyTuneFlex.ttf) · [WOFF2 for the web](fonts/KittyTuneFlex.woff2) · [Download a release](https://github.com/alan7383/KittyTuneFlex/releases/latest)

## In use

![Cyrillic in use, with a Russian headline and samples in Ukrainian, Belarusian, Serbian, Bulgarian, Kazakh and Tatar.](previews/languages.webp)

All six axes work in Cyrillic. The rounded `Пульс` below shows the setting KittyTune uses for headings.

![The same words shown at different weights, widths, slants, roundness, grades and optical sizes.](previews/axes.webp)

## The alphabet and a few rarities

![The Russian alphabet in uppercase and lowercase.](previews/alphabet.webp)

![Extended Cyrillic, historical letters, combining marks and a large multiocular O.](previews/extended.webp)

<details>
<summary>Web and Compose examples</summary>

Use the WOFF2 with `@font-face`.

```css
@font-face {
  font-family: "KittyTune Flex";
  src: url("./fonts/KittyTuneFlex.woff2") format("woff2");
  font-weight: 1 1000;
  font-stretch: 25% 151%;
  font-style: oblique 0deg 10deg;
  font-display: swap;
}

body {
  font-family: "KittyTune Flex", sans-serif;
}

h1, h2 {
  font-variation-settings: "ROND" 100;
}
```

For Compose Multiplatform, put the TTF in `composeResources/font` as `kittytune_flex.ttf`.

```kotlin
val kittyTuneFlex = FontFamily(
    Font(
        resource = Res.font.kittytune_flex,
        variationSettings = FontVariation.Settings(
            FontVariation.weight(400),
            FontVariation.Setting("opsz", 14f),
            FontVariation.Setting("ROND", 100f),
        )
    )
)
```

| Axis | Range | Default |
| --- | --- | --- |
| Weight `wght` | 1 to 1000 | 400 |
| Width `wdth` | 25 to 151 | 100 |
| Slant `slnt` | −10 to 0 | 0 |
| Roundness `ROND` | 0 to 100 | 0 |
| Grade `GRAD` | 0 to 100 | 0 |
| Optical size `opsz` | 6 to 144 | 18 |

</details>

## Build it

With Python 3.10 or later, run these from the repo root.

```sh
python -m pip install fonttools brotli pillow numpy
python scripts/build_cyrillic.py
python -m fontTools.ttLib.woff2 compress fonts/KittyTuneFlex.ttf
```

The specimens in `previews/` are rendered with Compose Desktop and MaterialKolor. You need JDK 21.

```sh
cd tools/specimens
./gradlew run
```

## Credits

Thanks for going through the letters with me, [@dyr00l](https://github.com/dyr00l).

You can see it in the KittyTune apps. [Android](https://github.com/alan7383/kittytune) · [Desktop](https://github.com/alan7383/KittyTuneDesktop) · [Web](https://github.com/alan7383/kittytune-website)

The original typeface is [Google Sans Flex](https://github.com/googlefonts/googlesans-flex). The font is available under the [SIL Open Font License 1.1](OFL.txt).
