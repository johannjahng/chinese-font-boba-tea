# Design Rules

## The Font

- 珍奶圓體 is jf open 粉圓 with the characters it lacks filled in from
  資源圓體. Every glyph 粉圓 has stays as 粉圓 draws it; 資源圓體 only adds
  characters 粉圓 doesn't have.
- The filled glyphs come from 資源圓體 Medium, the weight closest to 粉圓
  Regular, and line up with 粉圓's ideographs in size and position, so that a
  line mixing both reads as one font.
- A character both of 資源圓體's Chinese fonts have keeps its Taiwan form.
  Simplified characters come from its mainland China font and Hangul from its
  Korean font.
- The font covers Traditional Chinese, Simplified Chinese, Japanese kana,
  Korean and Latin, so that one font is enough for all of them.

## Weights

- Every glyph comes from a published source font: 粉圓 or 資源圓體. No glyph or
  weight is made by machine, such as by thickening or thinning outlines;
  scaling and moving a source glyph to line it up is all the build does to it.
- 珍奶圓體 comes only in the weights 粉圓 itself comes in. 粉圓 has only
  Regular, so 珍奶圓體 is Regular only. A weight is added when 粉圓 publishes
  it, with the 資源圓體 weight closest to it as the fill.

## The Name

- The font is called 珍奶圓體 in Traditional Chinese, 珍奶圆体 in Simplified
  Chinese and Boba Tea in English: 粉圓 is the pearls and 資源圓體 the milk tea.
  The English name has no "Rounded", since boba are round already, and says
  "boba", not "bubble".
- The file is `BobaTea-Regular.ttf`, and the PostScript name
  `BobaTea-Regular`.
- No name uses a Reserved Font Name of a source font: `open huninn`, `huninn`,
  `Varela`, `Varela Round` or `Source`.

## License

- The font and the scripts that build it are under the SIL Open Font License
  1.1, the license of both source fonts and its latest version. `OFL.txt` lists
  every copyright holder of the source fonts, and `Kosugi-Maru-Apache-2.0.txt`
  comes with it for the Kosugi Maru parts of 粉圓.

[Back to the README](../README.md)
