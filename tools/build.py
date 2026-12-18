"""Build 珍奶圓體 (Boba Tea) into build/: jf open 粉圓 with the characters it lacks from 資源圓體.

    uv run python tools/build.py

jf open 粉圓 (the tapioca pearls) is made for Taiwan and lacks most Simplified Chinese characters,
rare Traditional ones and Korean. The build keeps every glyph 粉圓 has, and fills the rest of the
CJK ideographs, Hangul and symbols from 資源圓體 (Resource Han Rounded, the milk tea) in its Medium
weight, whose strokes come closest to 粉圓 Regular: its Taiwan font first, then its mainland China
font for Simplified characters, then its Korean font for Hangul. The filled glyphs are scaled to
粉圓's units per em and moved to line up with its ideographs.
"""

import hashlib
import pathlib
import shutil
import statistics
import tomllib
import urllib.request
from dataclasses import dataclass

import py7zr
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
OUT = ROOT / "build"
FILE_NAME = "BobaTea-Regular.ttf"
LICENSES = ("OFL.txt", "Kosugi-Maru-Apache-2.0.txt")


@dataclass(frozen=True)
class Download:
    url: str
    sha256: str

    @property
    def name(self) -> str:
        return self.url.rsplit("/", 1)[-1]


HUNINN = Download(
    "https://github.com/justfont/open-huninn-font/releases/download/v2.1/jf-openhuninn-2.1.ttf",
    "9d5bf4932d31fe94c18cd8cfddc98bc1b14ce10f4e354c682179db290a99c825",
)
RESOURCE_HAN_ROUNDED = {
    region: Download(
        f"https://github.com/CyanoHao/Resource-Han-Rounded/releases/download/v0.990/RHR-{region}-0.990.7z", sha
    )
    for region, sha in (
        ("TW", "44cdea2dad5947b45f674a10e25d0a44845dd4d832531fb1b9774a691189bc36"),
        ("CN", "e7005f7b4a7a0b8352d32c4a1358ff47564eb73be7fdb2db00d9f792755e9dc7"),
        ("KR", "e609a97c76c7529484667d70199c6db74460ebe66fcc9bb3a09e65032d62b8ec"),
    )
}
# CJK Extension A and the planes above the BMP are left out to stay well under the 65,535 glyphs a
# font can hold.
FILL = [
    (0x2000, 0x2BFF),
    (0x3000, 0x33FF),
    (0x4E00, 0x9FFF),
    (0xAC00, 0xD7A3),
    (0x1100, 0x11FF),
    (0xA960, 0xA97F),
    (0xD7B0, 0xD7FF),
    (0xF900, 0xFAFF),
    (0xFE30, 0xFE4F),
    (0xFF00, 0xFFEF),
]
# 國 counts twice, as it has since 1.000: another list moves every filled glyph by a fraction of a unit.
ALIGN = "一二三中國大人山水火木日月口田目耳手心言門雨金國家學東南西北"

FAMILY = "Boba Tea"
POSTSCRIPT = "BobaTea-Regular"
LOCAL_FAMILIES = {0x404: "珍奶圓體", 0xC04: "珍奶圓體", 0x1404: "珍奶圓體", 0x804: "珍奶圆体", 0x1004: "珍奶圆体"}
HOME = "https://github.com/johannjahng/chinese-font-boba-tea"
COPYRIGHT = (
    "Copyright 2026 Johann 約翰 (Boba Tea). "
    "Copyright 2020-2024 justfont Co., LTD. (jf open huninn), with Reserved Font Names 'open huninn' and 'huninn'. "
    "Copyright 2011-2016 The Varela Round Project Authors, with Reserved Font Names 'Varela' and 'Varela Round'. "
    "Copyright 2010 MOTOYA CO.,LTD. (Kosugi Maru, Apache-2.0). "
    "Copyright 2018-2022 Cyano Hao (Resource Han Rounded). "
    "Portions Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'."
)
REPLACED_NAMES = {0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 21, 22, 25}


def version() -> str:
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]


def fetch(download: Download, cache: pathlib.Path = CACHE) -> pathlib.Path:
    path = cache / "downloads" / download.name
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_name(path.name + ".part")
        request = urllib.request.Request(download.url, headers={"User-Agent": "boba-tea-build"})
        with urllib.request.urlopen(request) as response, part.open("wb") as out:
            shutil.copyfileobj(response, out, 1 << 20)
        part.replace(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != download.sha256:
        path.unlink()
        raise ValueError(f"{download.name}: SHA-256 {digest}, expected {download.sha256}")
    return path


def unpack(archive: pathlib.Path, member: str, cache: pathlib.Path = CACHE) -> pathlib.Path:
    folder = cache / "files" / archive.stem
    if not (folder / member).exists():
        with py7zr.SevenZipFile(archive) as z:
            z.extract(path=folder, targets=[member])
    return folder / member


def bounds(font: TTFont, char: str) -> tuple[int, int]:
    glyph = font["glyf"][font.getBestCmap()[ord(char)]]
    glyph.recalcBounds(font["glyf"])
    return glyph.yMin, glyph.yMax


def merge(base: TTFont, fills: list[TTFont]) -> int:
    """Add the characters of FILL that base lacks, each from the first of fills that has it."""
    base_cmap = base.getBestCmap()
    fill_cmaps = [f.getBestCmap() for f in fills]
    align = [c for c in ALIGN if ord(c) in base_cmap and ord(c) in fill_cmaps[0]]
    upm = base["head"].unitsPerEm
    scale = upm / fills[0]["head"].unitsPerEm
    shift = statistics.median(sum(bounds(base, c)) / 2 - sum(bounds(fills[0], c)) / 2 * scale for c in align)
    # The filled glyphs share the vertical origin and advance of 粉圓's ideographs.
    vmtx = base["vmtx"]
    origin = statistics.median(bounds(base, c)[1] + vmtx[base_cmap[ord(c)]][1] for c in align)
    advance = statistics.median(vmtx[base_cmap[ord(c)]][0] for c in align)

    glyf, hmtx = base["glyf"], base["hmtx"]
    added: dict[int, str] = {}
    for cp in (cp for lo, hi in FILL for cp in range(lo, hi + 1)):
        if cp in base_cmap:
            continue
        found = next(((f, m[cp]) for f, m in zip(fills, fill_cmaps) if cp in m), None)
        if found is None:
            continue
        source, name = found
        scale = upm / source["head"].unitsPerEm
        recording = DecomposingRecordingPen(source.getGlyphSet())
        source.getGlyphSet()[name].draw(recording)
        pen = TTGlyphPen(None)
        recording.replay(TransformPen(pen, (scale, 0, 0, scale, 0, shift)))
        glyph = pen.glyph()
        glyph.recalcBounds(glyf)
        new = f"uni{cp:04X}"
        glyf[new] = glyph
        drawn = glyph.numberOfContours != 0
        hmtx[new] = (round(source["hmtx"][name][0] * scale), glyph.xMin if drawn else 0)
        vmtx[new] = (round(advance), round(origin - glyph.yMax) if drawn else 0)
        added[cp] = new

    order = glyf.glyphOrder
    assert len(order) == len(set(order)) == len(glyf.glyphs)
    base.setGlyphOrder(order)
    for table in base["cmap"].tables:
        if table.isUnicode() and table.format in (4, 12):
            table.cmap.update(added)
    if "post" in base and base["post"].formatType == 2:
        base["post"].extraNames = []
        base["post"].mapping = {}
    base["maxp"].numGlyphs = len(order)
    return len(added)


def rename(font: TTFont, font_version: str) -> None:
    os2 = font["OS/2"]
    os2.recalcUnicodeRanges(font)
    os2.recalcCodePageRanges(font)
    os2.achVendID = "NONE"
    names = {
        0: COPYRIGHT,
        1: FAMILY,
        2: "Regular",
        3: f"{font_version};NONE;{POSTSCRIPT}",
        4: f"{FAMILY} Regular",
        5: f"Version {font_version}",
        6: POSTSCRIPT,
        9: "justfont; Cyano Hao; merged by Johann 約翰",
        10: "jf open huninn 2.1 with the characters it lacks from Resource Han Rounded 0.990 Medium.",
        11: HOME,
        13: "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
        "This license is available with a FAQ at: https://openfontlicense.org",
        14: "https://openfontlicense.org",
    }
    table = font["name"]
    for name_id in REPLACED_NAMES:
        table.removeNames(nameID=name_id)
    for name_id, text in names.items():
        table.setName(text, name_id, 3, 1, 0x409)
    for language, local in LOCAL_FAMILIES.items():
        table.setName(local, 1, 3, 1, language)
        table.setName(local, 4, 3, 1, language)
    font["head"].fontRevision = float(font_version)


def main() -> None:
    font_version = version()
    base = TTFont(fetch(HUNINN))
    fills = [
        TTFont(unpack(fetch(download), f"ResourceHanRounded{region}-Medium.ttf"))
        for region, download in RESOURCE_HAN_ROUNDED.items()
    ]
    added = merge(base, fills)
    rename(base, font_version)
    OUT.mkdir(exist_ok=True)
    path = OUT / FILE_NAME
    base.save(path)
    for license_file in LICENSES:
        shutil.copyfile(ROOT / license_file, OUT / license_file)
    glyphs = len(base.getGlyphOrder())
    print(f"{FILE_NAME} {font_version}: {glyphs} glyphs, {added} filled, {path.stat().st_size // 1024} KiB")


if __name__ == "__main__":
    main()
