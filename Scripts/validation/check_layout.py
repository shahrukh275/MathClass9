"""Measure every text frame and report the ones whose text cannot fit.

This is the automated stand-in for opening the deck and eyeballing it: we have
no office renderer in the sandbox, so we measure real glyph advances with the
metric-compatible fonts shipped in Assets/Fonts (Carlito ~ Calibri,
Noto Sans Bengali ~ Nirmala UI) and compare wrapped text height to box height.
"""
import glob
import os
import sys

from PIL import ImageFont
from pptx import Presentation
from pptx.util import Emu

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = {
    "bn": os.path.join(ROOT, "Assets", "Fonts", "NotoSansBengali.ttf"),
    "en": os.path.join(ROOT, "Assets", "Fonts", "Carlito-Regular.ttf"),
}
_cache = {}
LINE_FACTOR = 1.22
EMU = 914400.0


def _font(path, size_pt):
    key = (path, round(size_pt * 4))
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, max(4, int(round(size_pt * 4))))
    return _cache[key]


def text_width_pt(text, path, size_pt):
    f = _font(path, size_pt)
    return f.getlength(text) / 4.0


def wrap_lines(text, path, size_pt, width_pt):
    if width_pt <= 1:
        return 1
    words = text.split(" ")
    lines, cur = 1, ""
    for w in words:
        trial = (cur + " " + w) if cur else w
        if text_width_pt(trial, path, size_pt) <= width_pt:
            cur = trial
        else:
            if cur:
                lines += 1
            # a single word longer than the line still occupies one line
            cur = w
    return lines


def frame_need(tf, path):
    """Total height in points needed by a text frame."""
    ml = tf.margin_left or 0
    mr = tf.margin_right or 0
    mt = tf.margin_top or 0
    mb = tf.margin_bottom or 0
    total = (mt + mb) / 12700.0  # EMU -> pt
    for p in tf.paragraphs:
        runs = [r for r in p.runs if r.text]
        if not runs:
            total += 6
            continue
        size = max((r.font.size.pt if r.font.size else 18) for r in runs)
        text = "".join(r.text for r in runs)
        width_pt = tf_width_pt(tf) - (ml + mr) / 12700.0
        lines = wrap_lines(text, path, size, width_pt)
        ls = p.line_spacing if isinstance(p.line_spacing, float) else 1.0
        total += lines * size * LINE_FACTOR * ls
        total += (p.space_after.pt if p.space_after else 0)
        total += (p.space_before.pt if p.space_before else 0)
    return total


def tf_width_pt(tf):
    return _CUR[0]


_CUR = [0.0]


def check(path, lang):
    prs = Presentation(path)
    issues = []
    for si, slide in enumerate(prs.slides, 1):
        for sh in slide.shapes:
            if not sh.has_text_frame:
                continue
            tf = sh.text_frame
            if not tf.text.strip():
                continue
            _CUR[0] = sh.width / 12700.0
            need = frame_need(tf, FONTS[lang])
            have = sh.height / 12700.0
            if need > have * 1.04 and need - have > 2:
                issues.append((si, round(need, 1), round(have, 1),
                               tf.text.strip().replace("\n", " / ")[:70]))
            if sh.has_table:
                pass
        # table cells
        for sh in slide.shapes:
            if getattr(sh, "has_table", False) and sh.has_table:
                tbl = sh.table
                for ri, row in enumerate(tbl.rows):
                    for ci, cell in enumerate(row.cells):
                        if not cell.text.strip():
                            continue
                        _CUR[0] = tbl.columns[ci].width / 12700.0
                        need = frame_need(cell.text_frame, FONTS[lang])
                        have = row.height / 12700.0
                        if need > have * 1.06 and need - have > 2:
                            issues.append((si, round(need, 1), round(have, 1),
                                           "TABLE " + cell.text.strip()[:60]))
    return issues


def main():
    total = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "PPTX", "*", "*.pptx"))):
        lang = "bn" if "Bangla" in path else "en"
        issues = check(path, lang)
        total += len(issues)
        name = os.path.relpath(path, ROOT)
        print(f"{name}: {len(issues)} overflowing text frames")
        for si, need, have, txt in issues[:40]:
            print(f"   slide {si}: need {need}pt have {have}pt :: {txt}")
    print(f"\nTOTAL overflowing frames: {total}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
