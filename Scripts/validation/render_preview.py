"""Approximate PNG preview of a generated deck, for visual QA only.

Draws shapes in z-order with the metric-compatible fonts, so layout balance,
spacing and overlap problems can be judged without an office suite. Not a
pixel-exact PowerPoint renderer.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.enum.text import PP_ALIGN

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DPI = 110
EMU = 914400.0
FONTS = {
    "bn": os.path.join(ROOT, "Assets", "Fonts", "NotoSansBengali.ttf"),
    "en": os.path.join(ROOT, "Assets", "Fonts", "Carlito-Regular.ttf"),
}
_fc = {}


def font(path, pt, bold=False):
    key = (path, int(pt * 2), bold)
    if key not in _fc:
        try:
            _fc[key] = ImageFont.truetype(path, max(6, int(pt * DPI / 72)))
        except Exception:
            _fc[key] = ImageFont.load_default()
    return _fc[key]


def px(v):
    return int(round(v / EMU * DPI))


def wrap(draw, text, fnt, max_w):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w) if cur else w
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def rgb(color, default=(0, 0, 0)):
    try:
        c = color.rgb
        return (c[0], c[1], c[2])
    except Exception:
        return default


def render(path, out_dir, indices, lang):
    prs = Presentation(path)
    W, H = px(prs.slide_width), px(prs.slide_height)
    os.makedirs(out_dir, exist_ok=True)
    made = []
    for i, slide in enumerate(prs.slides, 1):
        if indices and i not in indices:
            continue
        img = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(img)
        for sh in slide.shapes:
            x, y = px(sh.left or 0), px(sh.top or 0)
            w, h = px(sh.width or 0), px(sh.height or 0)
            if getattr(sh, "has_table", False) and sh.has_table:
                tbl = sh.table
                cy = y
                for ri, row in enumerate(tbl.rows):
                    cx = x
                    rh = px(row.height)
                    for ci, cell in enumerate(row.cells):
                        cw = px(tbl.columns[ci].width)
                        fill = (255, 255, 255)
                        try:
                            if cell.fill.type is not None:
                                fill = rgb(cell.fill.fore_color, (255, 255, 255))
                        except Exception:
                            pass
                        d.rectangle([cx, cy, cx + cw, cy + rh], fill=fill,
                                    outline=(210, 216, 224))
                        txt = cell.text
                        if txt:
                            runs = [r for p in cell.text_frame.paragraphs for r in p.runs]
                            pt = runs[0].font.size.pt if runs and runs[0].font.size else 11
                            col = rgb(runs[0].font.color, (0, 0, 0)) if runs else (0, 0, 0)
                            fnt = font(FONTS[lang], pt)
                            d.text((cx + 5, cy + max(2, (rh - pt * DPI / 72) // 2)), txt,
                                   font=fnt, fill=col)
                        cx += cw
                    cy += rh
                continue
            fill = None
            try:
                if sh.fill.type is not None:
                    fill = rgb(sh.fill.fore_color, None)
            except Exception:
                fill = None
            outline = None
            try:
                if sh.line.color and sh.line.color.type is not None:
                    outline = rgb(sh.line.color, None)
            except Exception:
                outline = None
            if fill or outline:
                d.rounded_rectangle([x, y, x + w, y + h], radius=min(8, h // 4),
                                    fill=fill, outline=outline)
            if not sh.has_text_frame or not sh.text_frame.text.strip():
                continue
            tf = sh.text_frame
            cy = y + px(tf.margin_top or 0)
            avail = w - px((tf.margin_left or 0) + (tf.margin_right or 0))
            for p in tf.paragraphs:
                runs = [r for r in p.runs if r.text]
                if not runs:
                    cy += 6
                    continue
                pt = max((r.font.size.pt if r.font.size else 14) for r in runs)
                fnt = font(FONTS[lang], pt, any(r.font.bold for r in runs))
                text = "".join(r.text for r in runs)
                col = rgb(runs[0].font.color, (0, 0, 0))
                for line in wrap(d, text, fnt, avail):
                    tw = d.textlength(line, font=fnt)
                    tx = x + px(tf.margin_left or 0)
                    if p.alignment == PP_ALIGN.CENTER:
                        tx = x + (w - tw) / 2
                    elif p.alignment == PP_ALIGN.RIGHT:
                        tx = x + w - tw - px(tf.margin_right or 0)
                    d.text((tx, cy), line, font=fnt, fill=col)
                    cy += pt * DPI / 72 * 1.18
                cy += (p.space_after.pt if p.space_after else 0) * DPI / 72
        out = os.path.join(out_dir, f"slide-{i:02d}.png")
        img.save(out)
        made.append(out)
    return made


if __name__ == "__main__":
    deck = sys.argv[1]
    lang = "bn" if "Bangla" in deck else "en"
    idx = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 else set()
    out_dir = os.path.join(ROOT, ".tmp", "preview")
    for p in render(deck, out_dir, idx, lang):
        print(p)
