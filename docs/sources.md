# Sources

珍奶圓體 (Boba Tea) is made of two fonts, both under the SIL Open Font License
1.1. `tools/build.py` downloads each from its official release and checks its
SHA-256 before using it.

## jf open 粉圓, the Pearls

- [jf open 粉圓](https://github.com/justfont/open-huninn-font) (jf open huninn)
  2.1 by justfont, the latest release:
  [`jf-openhuninn-2.1.ttf`](https://github.com/justfont/open-huninn-font/releases/tag/v2.1).
- It is built on Kosugi Maru by MOTOYA, whose Han characters it takes under
  the Apache License 2.0, and on Varela Round by The Varela Round Project
  Authors. It adds about 2,700 characters used in Taiwan, Bopomofo and
  Taiwanese phonetic symbols.
- Reserved Font Names: `open huninn` and `huninn` (justfont), `Varela` and
  `Varela Round` (The Varela Round Project Authors).

Every glyph of 粉圓 is kept as it is: its letters, digits, kana, punctuation,
and every Han character it has.

## 資源圓體, the Milk Tea

- [資源圓體](https://github.com/CyanoHao/Resource-Han-Rounded) (Resource Han
  Rounded) 0.990 by Cyano Hao, the latest stable release: its Taiwan, mainland
  China and Korean fonts in Medium, from `RHR-TW-0.990.7z`, `RHR-CN-0.990.7z`
  and `RHR-KR-0.990.7z`. Its 1.910 is a pre-release with only variable CFF2
  fonts.
- It is a rounded version of Source Han Sans by Adobe.
- Reserved Font Name: `Source` (Adobe).

資源圓體 fills the characters 粉圓 lacks in these ranges: general punctuation
and symbols (U+2000–2BFF), CJK symbols, kana and Hangul compatibility jamo
(U+3000–33FF), CJK Unified Ideographs (U+4E00–9FFF), CJK Compatibility
Ideographs, CJK compatibility forms, full-width forms, and Hangul syllables and
jamo. These are mostly Simplified Chinese characters, rare Traditional ones and
Korean: about 24,000 glyphs. Each comes from the Taiwan font if it has the
character, then the mainland China font, then the Korean one, so a character
both fonts share keeps its Taiwan form.

CJK Extension A and the characters above the Basic Multilingual Plane are left
out, to keep the font well under the 65,535 glyphs a font can hold.

## Putting Them Together

- 資源圓體 Medium is used because its strokes come closest to 粉圓 Regular:
  measured by the ink of the same characters, Regular is about 12% lighter than
  粉圓 and Medium about 4% heavier.
- Its glyphs are scaled from 1,000 to 1,024 units per em, 粉圓's size, and
  moved down about 26 units so that the centres of common characters, such as
  一, 中 and 國, line up with 粉圓's.
- In vertical text, the filled glyphs share 粉圓's vertical origin and advance.

The result covers all of Big5, GB 2312 and the Hangul of KS X 1001: 36,242
glyphs in all.

## The Name

The name is 珍奶圓體 in Traditional Chinese, 珍奶圆体 in Simplified Chinese
and Boba Tea in English, and uses none of the Reserved Font Names above, as
the license requires of a modified font.

[Back to the README](../README.md)
