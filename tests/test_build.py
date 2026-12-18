import hashlib
import io
import pathlib
import re

import py7zr
import pytest
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

import build

Box = tuple[int, int, int, int]


def box(x0: int, y0: int, x1: int, y1: int):
    pen = TTGlyphPen(None)
    pen.moveTo((x0, y0))
    pen.lineTo((x0, y1))
    pen.lineTo((x1, y1))
    pen.lineTo((x1, y0))
    pen.closePath()
    return pen.glyph()


def make_font(upm: int, chars: dict[str, Box], origin: int | None = None) -> TTFont:
    names = {c: f"g{ord(c):04X}" for c in chars}
    builder = FontBuilder(upm, isTTF=True)
    builder.setupGlyphOrder([".notdef", *names.values()])
    builder.setupCharacterMap({ord(c): n for c, n in names.items()})
    builder.setupGlyf({".notdef": TTGlyphPen(None).glyph(), **{names[c]: box(*b) for c, b in chars.items()}})
    builder.setupHorizontalMetrics({".notdef": (upm, 0), **{names[c]: (upm, b[0]) for c, b in chars.items()}})
    builder.setupHorizontalHeader(ascent=upm * 7 // 8, descent=-upm // 8)
    if origin is not None:
        metrics = {".notdef": (upm, 0), **{names[c]: (upm, origin - b[3]) for c, b in chars.items()}}
        builder.setupVerticalMetrics(metrics)
        builder.setupVerticalHeader(ascent=upm // 2, descent=-upm // 2)
    builder.setupNameTable({"familyName": "Test", "styleName": "Regular"})
    builder.setupOS2()
    builder.setupPost()
    data = io.BytesIO()
    builder.save(data)
    data.seek(0)
    return TTFont(data)


def bounds(font: TTFont, char: str) -> Box:
    glyf = font["glyf"]
    glyph = glyf[font.getBestCmap()[ord(char)]]
    glyph.recalcBounds(glyf)
    return glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax


def test_version_is_a_font_version():
    assert re.fullmatch(r"\d+\.\d{3}", build.version())


def test_merge_fills_what_the_base_lacks():
    base = make_font(1000, {"一": (100, 300, 900, 400), "國": (100, -50, 900, 750), "A": (50, 0, 550, 700)}, origin=880)
    first = make_font(2000, {"一": (200, 700, 1800, 900), "國": (200, 0, 1800, 1600), "国": (200, 0, 1800, 1600)})
    second = make_font(500, {"国": (0, 0, 10, 10), "한": (50, 0, 450, 400), "B": (0, 0, 10, 10)})
    kept = bounds(base, "一")

    assert build.merge(base, [first, second]) == 2

    cmap = base.getBestCmap()
    assert ord("B") not in cmap
    assert bounds(base, "一") == kept
    # Half size, and 50 units down so that the centres of 一 and 國 line up with the base's.
    assert bounds(base, "国") == (100, -50, 900, 750)
    assert base["hmtx"][cmap[ord("国")]] == (1000, 100)
    assert base["vmtx"][cmap[ord("国")]] == (1000, 880 - 750)
    # 한 comes from the second font, which is drawn at another size: scaled like the first.
    assert bounds(base, "한") == (100, -50, 900, 750)
    assert all(table.cmap[ord("한")] == "uniD55C" for table in base["cmap"].tables)


def test_rename_names_the_font_boba_tea():
    font = make_font(1000, {"一": (100, 300, 900, 400)})

    build.rename(font, "1.234")

    name = font["name"]
    assert name.getName(1, 3, 1, 0x409).toUnicode() == "Boba Tea"
    assert name.getName(4, 3, 1, 0x409).toUnicode() == "Boba Tea Regular"
    assert name.getName(5, 3, 1, 0x409).toUnicode() == "Version 1.234"
    assert name.getName(6, 3, 1, 0x409).toUnicode() == "BobaTea-Regular"
    assert name.getName(1, 3, 1, 0x404).toUnicode() == "珍奶圓體"
    assert name.getName(1, 3, 1, 0x804).toUnicode() == "珍奶圆体"
    assert font["head"].fontRevision == pytest.approx(1.234, abs=1e-4)
    assert "Test" not in {record.toUnicode() for record in name.names}


def test_rename_uses_no_reserved_font_name():
    font = make_font(1000, {"一": (100, 300, 900, 400)})

    build.rename(font, "1.000")

    reserved = ("open huninn", "huninn", "varela", "source")
    names = [r.toUnicode().lower() for r in font["name"].names if r.nameID in (1, 3, 4, 6, 16, 17)]
    assert names and not [n for n in names if any(word in n for word in reserved)]


def test_fetch_checks_the_hash(tmp_path: pathlib.Path):
    source = tmp_path / "font.ttf"
    source.write_bytes(b"pearls")
    good = build.Download(source.as_uri(), hashlib.sha256(b"pearls").hexdigest())
    bad = build.Download(source.as_uri(), "0" * 64)

    assert build.fetch(good, tmp_path / "cache").read_bytes() == b"pearls"
    with pytest.raises(ValueError, match="SHA-256"):
        build.fetch(bad, tmp_path / "other")
    assert not (tmp_path / "other" / "downloads" / "font.ttf").exists()


def test_unpack_takes_one_member(tmp_path: pathlib.Path):
    archive = tmp_path / "fonts.7z"
    with py7zr.SevenZipFile(archive, "w") as z:
        z.writestr(b"tea", "Tea-Medium.ttf")
        z.writestr(b"milk", "Tea-Regular.ttf")

    path = build.unpack(archive, "Tea-Medium.ttf", tmp_path / "cache")

    assert path.read_bytes() == b"tea"
    assert [p.name for p in path.parent.iterdir()] == ["Tea-Medium.ttf"]


def test_github_can_tell_the_license():
    # GitHub names the license only when the copyright lines are all it has to skip, and when no
    # other file at the top looks like a license.
    text = (build.ROOT / "OFL.txt").read_text(encoding="utf-8")
    head, body = text.split("This Font Software is licensed", 1)
    assert all(line.startswith("Copyright (c) ") for line in head.splitlines() if line)
    official = "SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007"
    assert official in body
    others = [p.name for p in build.ROOT.iterdir() if re.search(r"licen[sc]e|copy(ing|right)", p.name, re.I)]
    assert others == []
