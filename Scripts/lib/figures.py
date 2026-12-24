"""Minimal geometric figure renderer.

Figures are described in the content JSON in normalised coordinates (0..1 across
the figure box, y downwards) and drawn with native PowerPoint shapes, so they stay
editable and scale with the slide. Only the primitives a school geometry figure
needs are supported: segments, polygons, circles, labelled points, dots, right-angle
markers and arcs.

Spec examples::

    {"prims": [
        {"t": "poly", "p": [[0.1, 0.8], [0.9, 0.8], [0.55, 0.2]]},
        {"t": "circle", "c": [0.5, 0.5], "r": 0.18},
        {"t": "seg", "p": [0.1, 0.8, 0.9, 0.8], "dash": true},
        {"t": "dot", "at": [0.55, 0.2]},
        {"t": "label", "at": [0.55, 0.2], "text": "A", "dx": 0.03, "dy": -0.09},
        {"t": "right", "at": [0.1, 0.8], "s": 0.06, "rot": 0},
        {"t": "arc", "at": [0.5, 0.5], "r": 0.1, "a1": 200, "a2": 340}
    ]}
"""
import math

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

from . import theme as T

INK = RGBColor(0x1E, 0x3A, 0x5F)


def _pt(box, p):
    x, y, w, h = box
    return Inches(x + p[0] * w), Inches(y + p[1] * h)


def _poly(slide, box, pts, close=True, fill=None, line=INK, width=1.5):
    # coordinates are already EMU, so one local unit is one EMU
    fb = slide.shapes.build_freeform(*_pt(box, pts[0]), scale=1.0)
    fb.add_line_segments([_pt(box, p) for p in pts[1:]], close=close)
    shape = fb.convert_to_shape()
    if fill is None:
        shape.fill.background()
    else:
        if isinstance(fill, str):
            fill = RGBColor.from_string(fill)
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = line
    shape.line.width = Pt(width)
    shape.shadow.inherit = False
    return shape


def _seg(slide, box, x1, y1, x2, y2, dash=False, width=1.5, color=INK):
    ln = slide.shapes.add_connector(1, *_pt(box, (x1, y1)), *_pt(box, (x2, y2)))
    ln.line.color.rgb = color
    ln.line.width = Pt(width)
    if dash:
        from pptx.enum.dml import MSO_LINE_DASH_STYLE
        ln.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    return ln


def _label(slide, box, at, text, dx=0.0, dy=0.0, size=13, color=INK, bold=True,
           outer=None):
    x, y, w, h = box
    tw, th = 0.5, 0.24
    left = x + (at[0] + dx) * w - tw / 2
    top = y + (at[1] + dy) * h - th / 2
    if outer:  # keep the label inside the figure frame, never straddling its border
        ox, oy, ow, oh = outer
        left = min(max(left, ox + 0.04), ox + ow - tw - 0.04)
        top = min(max(top, oy + 0.03), oy + oh - th - 0.03)
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(tw), Inches(th))
    tf = tb.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = "Cambria Math"
    return tb


def _dot(slide, box, at, r=0.0055):
    x, y, w, h = box
    d = MSO_SHAPE.OVAL
    sh = slide.shapes.add_shape(d, Inches(x + at[0] * w - r * w), Inches(y + at[1] * h - r * h),
                                Inches(2 * r * w), Inches(2 * r * h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = INK
    sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def _right_angle(slide, box, at, s=0.05, flip_x=1, flip_y=-1):
    x, y = at
    pts = [(x + s * flip_x, y), (x + s * flip_x, y + s * flip_y), (x, y + s * flip_y)]
    return _poly(slide, box, pts, close=False, width=1.0)


def _circle(slide, box, c, r, dash=False):
    x, y, w, h = box
    # a circle must stay round: size it from the smaller side of the box
    rr = r * min(w, h)
    rx = ry = rr
    sh = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + c[0] * w - rx), Inches(y + c[1] * h - ry),
                                Inches(2 * rx), Inches(2 * ry))
    sh.fill.background()
    sh.line.color.rgb = INK
    sh.line.width = Pt(1.5)
    if dash:
        from pptx.enum.dml import MSO_LINE_DASH_STYLE
        sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    sh.shadow.inherit = False
    return sh


def _arc(slide, box, at, r, a1, a2, size=9):
    """Small angle marker: a rounded arc approximated by a short polyline."""
    steps = 10
    pts = []
    for i in range(steps + 1):
        a = math.radians(a1 + (a2 - a1) * i / steps)
        pts.append([at[0] + r * math.cos(a), at[1] - r * math.sin(a)])
    return _poly(slide, box, pts, close=False, width=1.0)


def draw(slide, spec, box, caption=None, lang="bn"):
    """Draw ``spec['prims']`` inside ``box`` = (x_in, y_in, w_in, h_in)."""
    x, y, w, h = box
    frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(w), Inches(h))
    frame.fill.solid()
    frame.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    frame.line.color.rgb = T.LINE
    frame.line.width = Pt(0.75)
    frame.shadow.inherit = False
    frame.adjustments[0] = 0.03
    pad = 0.16
    inner = (x + pad, y + pad, w - 2 * pad, h - 2 * pad)
    for pr in spec.get("prims", []):
        t = pr["t"]
        if t == "poly":
            _poly(slide, inner, pr["p"], close=pr.get("close", True),
                  fill=pr.get("fill"))
        elif t == "seg":
            _seg(slide, inner, *pr["p"], dash=pr.get("dash", False),
                 width=pr.get("w", 1.5))
        elif t == "circle":
            _circle(slide, inner, pr["c"], pr["r"], dash=pr.get("dash", False))
        elif t == "dot":
            _dot(slide, inner, pr["at"])
        elif t == "label":
            _label(slide, inner, pr["at"], pr["text"], pr.get("dx", 0.0), pr.get("dy", -0.09),
                   size=pr.get("size", 13), outer=(x, y, w, h))
        elif t == "right":
            _right_angle(slide, inner, pr["at"], s=pr.get("s", 0.05),
                         flip_x=pr.get("fx", 1), flip_y=pr.get("fy", -1))
        elif t == "arc":
            _arc(slide, inner, pr["at"], pr["r"], pr["a1"], pr["a2"])
        else:
            raise ValueError(f"unknown figure primitive: {t}")
    if caption:
        tb = slide.shapes.add_textbox(Inches(x), Inches(y + h + 0.04), Inches(w), Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = 0
        write = tf.paragraphs[0]
        r = write.add_run()
        r.text = caption
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.color.rgb = T.GRAY
        r.font.name = "Nirmala UI" if lang == "bn" else "Calibri"
