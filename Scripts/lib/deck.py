"""Low-level slide composition helpers.

Everything here is deliberately dumb and explicit so that generated decks stay
predictable: no placeholders, no inherited layout surprises, and navigation that
is wired through real slide relationships (which PowerPoint resolves natively).
"""
import math
import os
import re

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Emu, Inches, Pt

from . import theme as T


def _apply_font(run, name):
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        for el in rPr.findall(qn(tag)):
            rPr.remove(el)
    run.font.name = name
    latin = rPr.find(qn("a:latin"))
    if latin is None:
        return
    cs = rPr.makeelement(qn("a:cs"), {"typeface": name})
    ea = rPr.makeelement(qn("a:ea"), {"typeface": name})
    latin.addnext(cs)
    latin.addnext(ea)


def fit_size(text, w_in, h_in, base=18, minimum=10.5, line=1.35):
    size = base
    while size > minimum:
        cpl = max(8, int(w_in * 72 / (0.52 * size)))
        lines = 0
        for chunk in str(text).split("\n"):
            lines += max(1, math.ceil(len(chunk) / cpl))
        if lines * size * line / 72 <= h_in:
            return size
        size -= 0.5
    return minimum


def _no_shadow(shape):
    try:
        shape.shadow.inherit = False
    except Exception:
        pass


def rect(slide, x, y, w, h, fill=None, line=None, line_w=1.0, shape=MSO_SHAPE.RECTANGLE,
         radius=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    _no_shadow(s)
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(line_w)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            s.adjustments[0] = radius
        except Exception:
            pass
    s.text_frame.word_wrap = True
    return s


def line(slide, x1, y1, x2, y2, color=T.LINE, width=1.25):
    from pptx.util import Inches as I
    c = slide.shapes.add_connector(1, I(x1), I(y1), I(x2), I(y2))  # straight
    c.line.color.rgb = color
    c.line.width = Pt(width)
    return c


def textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    return tf


BN_CHAR = re.compile(r"[\u0980-\u09FF]")
MATH_ONLY = set("±²³¹′→∅∈∉∓√∩∪∴≈≠≤≥⊂⊆✓⟹⟺½¼⅓⅔∠△≅Σθπ⊥∥∼⇒")


def split_script(text):
    """Split a chunk into (script, piece) so each piece can use a font that has
    the glyphs. 'bn' is Bengali script, 'lat' is Latin letters, digits and
    punctuation, and 'math' is notation that Cambria Math owns — the Bangla font
    has no glyph for characters such as U+2205 or U+222A, and PowerPoint would
    otherwise substitute an unpredictable face for them.
    """
    out, buf, cur = [], "", None
    for ch in text:
        script = "bn" if BN_CHAR.match(ch) else "math" if ch in MATH_ONLY else "lat"
        if cur is None or script == cur:
            buf += ch
        else:
            out.append((cur, buf))
            buf, cur = ch, script
        cur = script
    if buf:
        out.append((cur, buf))
    return out

SUP = {"⁰":"0","¹":"1","²":"2","³":"3","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9",
       "⁺":"+","⁻":"−","⁼":"=","ⁿ":"n","ᵐ":"m","ʳ":"r","ˣ":"x","ᵖ":"p","ᵃ":"a","ᵇ":"b",
       "ᶜ":"c","ᵈ":"d","ᵏ":"k","ʸ":"y","ᵗ":"t","ᵍ":"g","ʰ":"h","ʲ":"j","ˡ":"l","ˢ":"s",
       "ᵘ":"u","ᵛ":"v","ʷ":"w","ᶻ":"z","ᵒ":"o","ᶠ":"f","ⁱ":"i"}
SUB = {"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9",
       "₊":"+","₋":"−","ₙ":"n","ₓ":"x","ₘ":"m"}


def segments(text):
    """Split text into (kind, chunk) with kind in normal/sup/sub.

    True superscript runs are used instead of Unicode superscript characters
    because the Bangla font has no glyphs for characters such as U+1D50 and
    they would fall back to a box.
    """
    out, buf, kind = [], "", "n"
    for ch in text:
        k = "sup" if ch in SUP else "sub" if ch in SUB else "n"
        mapped = SUP.get(ch) or SUB.get(ch) or ch
        if k != kind:
            if buf:
                out.append((kind, buf))
            buf, kind = "", k
        buf += mapped
    if buf:
        out.append((kind, buf))
    return out

def write(tf, text, size=16, color=T.DARK, bold=False, italic=False, font=None,
          align=PP_ALIGN.LEFT, space_after=4, space_before=0, first=False,
          bullet=None, line_spacing=1.0):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)
    if line_spacing:
        p.line_spacing = line_spacing
    body = f"{bullet}  {text}" if bullet else text
    base = font or T.FONT_EN
    for kind, chunk in segments(body):
        for script, piece in split_script(chunk):
            run = p.add_run()
            run.text = piece
            run.font.size = Pt(size * (0.72 if kind != "n" else 1.0))
            if kind == "sup":
                run.font._element.set("baseline", "30000")
            elif kind == "sub":
                run.font._element.set("baseline", "-25000")
            run.font.bold = bold
            run.font.italic = italic
            run.font.color.rgb = color
            if script == "math":
                _apply_font(run, T.FONT_MATH)
            elif script == "bn":
                # Bengali glyphs live only in the Bengali face; an English deck
                # still carries a few Bengali runs (the language switch badge).
                _apply_font(run, T.FONT_BN)
            elif base == T.FONT_BN and script == "lat":
                _apply_font(run, T.FONT_EN)
            else:
                _apply_font(run, base)
    return p


ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
METRIC_FONT = {"bn": os.path.join(ROOT, "Assets", "Fonts", "NotoSansBengali.ttf"),
               "en": os.path.join(ROOT, "Assets", "Fonts", "Carlito-Regular.ttf")}
LINE_FACTOR = 1.22          # same value check_layout.py uses to measure frames
_metric_cache = {}


def measured_lines(text, size, width_in, lang="en"):
    """Wrapped line count with the metric-compatible fonts, so a frame we size
    here is exactly the frame check_layout.py will measure."""
    from PIL import ImageFont
    path = METRIC_FONT[lang]
    key = (path, int(round(size * 4)))
    if key not in _metric_cache:
        _metric_cache[key] = ImageFont.truetype(path, max(4, int(round(size * 4))))
    f = _metric_cache[key]
    width_pt = width_in * 72.0
    words = text.split(" ")
    lines, cur = 1, ""
    for w in words:
        trial = (cur + " " + w) if cur else w
        if f.getlength(trial) / 4.0 <= width_pt:
            cur = trial
        else:
            if cur:
                lines += 1
            cur = w
    return lines


def add_run(p, text, size=16, color=T.DARK, bold=False, italic=False, font=None):
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    _apply_font(run, font or T.FONT_EN)
    return run


def timing_xml(groups):
    """`<p:timing>` that reveals shape groups one click at a time.

    Each group is a list of shape ids shown together (a card and its text land on
    the same click). PowerPoint hides an entrance target until its effect runs,
    so the slide starts clean and every click exposes the next written line.
    """
    clicks = []
    nid = 10
    for group in groups:
        outer, inner = nid, nid + 1
        nid += 2
        effects = []
        for sid in group:
            eff, setid = nid, nid + 1
            nid += 2
            effects.append(
                f'<p:par><p:cTn id="{eff}" presetID="1" presetClass="entr" '
                f'presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{setid}" dur="1" fill="hold">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>'
                f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
                f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
                f'</p:childTnLst></p:cTn></p:par>')
        clicks.append(
            f'<p:par><p:cTn id="{outer}" fill="hold">'
            f'<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{inner}" fill="hold">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'{"".join(effects)}'
            f'</p:childTnLst></p:cTn></p:par>'
            f'</p:childTnLst></p:cTn></p:par>')
    return parse_xml(
        f'<p:timing {nsdecls("p", "a")}><p:tnLst><p:par>'
        f'<p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        f'<p:childTnLst><p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
        f'{"".join(clicks)}'
        f'</p:childTnLst></p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')


class Deck:
    """Builds one chapter deck and resolves navigation in a second pass."""

    def __init__(self, prs, lang, chapter, title, other_deck, total_chapters=17):
        self.prs = prs
        self.lang = lang
        self.chapter = chapter
        self.title = title
        self.other_deck = other_deck
        self.font = T.FONT_BN if lang == "bn" else T.FONT_EN
        self.total_chapters = total_chapters
        self.slides = []
        self._links = []          # (shape, target_index)
        self._ext_links = []      # (run, address)
        self._clicks = {}         # slide element -> [[shape_id, ...], ...]
        self.sections = []        # (label, slide_index)

    # ---------------------------------------------------------------- basics
    def blank(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        bg = rect(s, 0, 0, T.SLIDE_W, T.SLIDE_H, fill=T.WHITE)
        bg.text_frame.text = ""
        self.slides.append(s)
        return s

    @property
    def n(self):
        return len(self.slides)

    def link_to(self, shape, index):
        self._links.append((shape, index))

    # ---------------------------------------------------------------- animation
    def click(self, slide, *shapes):
        """Reveal these shapes together on the next click of the slide show."""
        ids = [sh.shape_id for sh in shapes if sh is not None]
        if ids:
            self._clicks.setdefault(slide._element, []).append(ids)

    def step_rows(self, slide, x, y, w, items, size=13.5, gap=0.10,
                  bullet="{}.", color=T.DARK, max_h=None, min_size=10.0, bullets=None):
        """One written line per item, each inside its own frame.

        Separate frames are what makes per-line animation possible: a single
        text frame would have to be animated by paragraph range, which is far
        more fragile in the file format. Returns (shapes, total_height).
        """
        marks = bullets if bullets is not None else [bullet.format(i)
                                                     for i in range(1, len(items) + 1)]
        text_w = max(0.5, w - 0.08)

        def heights_at(sz):
            return [(measured_lines((f"{m}  {it}" if m else it), sz, text_w, self.lang)
                     * sz * LINE_FACTOR + 4) / 72.0 for it, m in zip(items, marks)]

        chosen, heights = size, heights_at(size)
        while True:
            total = sum(heights) + gap * max(0, len(items) - 1)
            if max_h is None or total <= max_h or chosen <= min_size:
                break
            chosen = round(chosen - 0.5, 2)
            heights = heights_at(chosen)
        shapes = []
        cur = y
        for it, m, h in zip(items, marks, heights):
            tf = textbox(slide, x, cur, w, h)
            write(tf, it, size=chosen, color=color, font=self.font, first=True,
                  space_after=0, bullet=m or None, line_spacing=1.0)
            shapes.append(tf._parent)
            cur += h + gap
        return shapes, cur - y - (gap if items else 0)

    # ---------------------------------------------------------------- chrome
    def header(self, slide, kicker, title, accent=T.TEAL):
        rect(slide, 0, 0, T.SLIDE_W, 0.92, fill=T.NAVY)
        rect(slide, 0, 0.92, T.SLIDE_W, 0.055, fill=accent)
        badge = rect(slide, 0.42, 0.19, 0.54, 0.54, fill=accent, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
                     radius=0.18)
        tf = badge.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(tf, f"{self.chapter:02d}", size=17, color=T.WHITE, bold=True, font=self.font,
              align=PP_ALIGN.CENTER, first=True, space_after=0)
        tf2 = textbox(slide, 1.08, 0.10, 9.5, 0.30)
        write(tf2, kicker.upper(), size=10.5, color=RGBColor(0x9F, 0xC3, 0xCE), bold=True,
              font=self.font, first=True, space_after=0)
        tf3 = textbox(slide, 1.08, 0.34, 10.05, 0.52, anchor=MSO_ANCHOR.MIDDLE)
        tsize = fit_size(title, 9.9, 0.46, base=21, minimum=12.5)
        write(tf3, title, size=tsize, color=T.WHITE, bold=True, font=self.font, first=True,
              space_after=0)
        self.lang_badge(slide)

    def lang_badge(self, slide, x=11.55, y=0.19, w=1.36, h=0.54):
        """Cross-deck language switch (opens the sibling edition)."""
        target = "বাংলা" if self.lang == "en" else "English"
        b = rect(slide, x, y, w, h, fill=T.TEAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.22)
        tf = b.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = write(tf, target, size=12.5, color=T.WHITE, bold=True, font=self.font,
                  align=PP_ALIGN.CENTER, first=True, space_after=0)
        self._ext_links.append((b, self.other_deck))
        return b

    def footer(self, slide, nav=True):
        idx = self.n - 1
        rect(slide, 0, T.SLIDE_H - 0.46, T.SLIDE_W, 0.46, fill=T.LIGHT)
        rect(slide, 0, T.SLIDE_H - 0.46, T.SLIDE_W, 0.02, fill=T.LINE)
        tf = textbox(slide, 0.42, T.SLIDE_H - 0.42, 6.4, 0.36, anchor=MSO_ANCHOR.MIDDLE)
        write(tf, f"CH{self.chapter:02d} · {self.title} · {T.DECK_LABEL[self.lang]}",
              size=9.5, color=T.GRAY, font=self.font, first=True, space_after=0)
        tf2 = textbox(slide, 6.6, T.SLIDE_H - 0.42, 1.9, 0.36, anchor=MSO_ANCHOR.MIDDLE)
        pageno = (f"স্লাইড {idx + 1}" if self.lang == "bn" else f"slide {idx + 1}")
        write(tf2, pageno, size=9.5, color=T.GRAY,
              font=self.font, align=PP_ALIGN.CENTER, first=True, space_after=0)
        if nav:
            self.nav_button(slide, 10.35, T.SLIDE_H - 0.42, 0.95, 0.34,
                            "« " + ("পূর্ব" if self.lang == "bn" else "Prev"), idx - 1)
            self.nav_button(slide, 11.37, T.SLIDE_H - 0.42, 0.95, 0.34,
                            ("পরবর্তী" if self.lang == "bn" else "Next") + " »", idx + 1)
            home = rect(slide, 12.39, T.SLIDE_H - 0.42, 0.78, 0.34, fill=T.NAVY,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
            htf = home.text_frame
            htf.vertical_anchor = MSO_ANCHOR.MIDDLE
            write(htf, ("সূচি" if self.lang == "bn" else "Index"), size=8.5, color=T.WHITE,
                  bold=True, font=self.font, align=PP_ALIGN.CENTER, first=True, space_after=0)
            self.link_to(home, 1)

    def nav_button(self, slide, x, y, w, h, label, target):
        b = rect(slide, x, y, w, h, fill=T.WHITE, line=T.LINE, line_w=0.75,
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.22)
        tf = b.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Inches(0.01)
        write(tf, label, size=9.5, color=T.NAVY, bold=True, font=self.font,
              align=PP_ALIGN.CENTER, first=True, space_after=0)
        self.link_to(b, target)
        return b

    def button(self, slide, x, y, w, h, label, fill=T.TEAL, color=T.WHITE, size=12):
        b = rect(slide, x, y, w, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.22)
        tf = b.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(tf, label, size=size, color=color, bold=True, font=self.font,
              align=PP_ALIGN.CENTER, first=True, space_after=0)
        return b

    # ---------------------------------------------------------------- pieces
    def card(self, slide, x, y, w, h, fill=T.LIGHT, line=T.LINE, bar=None):
        c = rect(slide, x, y, w, h, fill=fill, line=line, line_w=0.75,
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.045)
        if bar:
            rect(slide, x, y, 0.075, h, fill=bar)
        return c

    def card_group(self, slide, x, y, w, h, fill=T.LIGHT, line=T.LINE, bar=None):
        """Every shape card() just added, so it can be revealed as one unit."""
        before = len(slide.shapes)
        self.card(slide, x, y, w, h, fill, line, bar)
        return [slide.shapes[i] for i in range(before, len(slide.shapes))]

    def page_badge(self, slide, page, x=None, y=None, w=1.28, h=0.3, text=None):
        label = text or (f"পৃষ্ঠা {page}" if self.lang == "bn" else f"p. {page}")
        x = x if x is not None else T.SLIDE_W - 1.72
        y = y if y is not None else 1.14
        b = rect(slide, x, y, w, h, fill=T.AMBER_LIGHT, line=T.AMBER, line_w=0.75,
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
        tf = b.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(tf, label, size=9, color=T.AMBER, bold=True, font=self.font,
              align=PP_ALIGN.CENTER, first=True, space_after=0)
        return b

    def bullets(self, slide, x, y, w, h, items, size=15, color=T.DARK, gap=5,
                bullet="•", base=None):
        tf = textbox(slide, x, y, w, h)
        if base:
            size = fit_size("\n".join(items), w, h, base=base, minimum=10.5)
        for i, it in enumerate(items):
            if isinstance(it, tuple):
                head, body = it
                p = write(tf, "", size=size, color=color, font=self.font, first=(i == 0),
                          space_after=gap)
                add_run(p, f"{bullet}  ", size=size, color=T.TEAL, bold=True, font=self.font)
                add_run(p, head, size=size, color=T.NAVY, bold=True, font=self.font)
                add_run(p, body, size=size, color=color, font=self.font)
            else:
                write(tf, str(it), size=size, color=color, font=self.font,
                      first=(i == 0), space_after=gap, bullet=bullet)
        return tf

    def numbered(self, slide, x, y, w, h, items, size=15, color=T.DARK, gap=5, base=None):
        tf = textbox(slide, x, y, w, h)
        if base:
            size = fit_size("\n".join(items), w, h, base=base, minimum=10.5)
        for i, it in enumerate(items):
            write(tf, str(it), size=size, color=color, font=self.font, first=(i == 0),
                  space_after=gap, bullet=f"{i + 1}.")
        return tf

    def formula_box(self, slide, x, y, w, h, expr, label=None, size=None, fill=T.TEAL_LIGHT,
                    accent=T.TEAL):
        self.card(slide, x, y, w, h, fill=fill, line=accent, bar=accent)
        ty = y + 0.08
        if label:
            tf = textbox(slide, x + 0.2, ty, w - 0.3, 0.26)
            write(tf, label, size=10, color=accent, bold=True, font=self.font, first=True,
                  space_after=0)
            ty += 0.26
        tf = textbox(slide, x + 0.2, ty, w - 0.34, h - (ty - y) - 0.08)
        s = size or fit_size(expr, w - 0.4, h - (ty - y) - 0.1, base=17, minimum=10.5)
        write(tf, expr, size=s, color=T.NAVY, bold=True, font=self.font, first=True,
              space_after=0, line_spacing=1.15)

    def table(self, slide, x, y, w, rows, col_w, header=True, size=11.5, row_h=0.34,
              align=None):
        n_rows = len(rows)
        n_cols = len(rows[0])
        shp = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w),
                                     Inches(row_h * n_rows))
        tbl = shp.table
        for j, cw in enumerate(col_w):
            tbl.columns[j].width = Inches(cw)
        for i, row in enumerate(rows):
            tbl.rows[i].height = Inches(row_h)
            for j, val in enumerate(row):
                cell = tbl.cell(i, j)
                cell.margin_left = cell.margin_right = Inches(0.05)
                cell.margin_top = cell.margin_bottom = Inches(0.02)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame
                tf.word_wrap = True
                is_head = header and i == 0
                p = write(tf, str(val), size=size,
                          color=T.WHITE if is_head else T.DARK, bold=is_head,
                          font=self.font, first=True, space_after=0)
                if align and j < len(align) and align[j]:
                    p.alignment = align[j]
                cell.fill.solid()
                cell.fill.fore_color.rgb = T.NAVY if is_head else (
                    T.LIGHT if i % 2 else T.WHITE)
        return tbl

    def tree(self, slide, x, y, w, h, nodes, edges, size=9.5, box_h=0.34):
        """nodes: {key: (cx, cy)} in 0..1 local coords; edges: [(a,b)]."""
        by = {}
        for key, (cx, cy) in nodes.items():
            bw = 0.92
            bx = x + cx * (w - bw)
            byy = y + cy * h
            b = rect(slide, bx, byy, bw, box_h, fill=T.WHITE, line=T.TEAL, line_w=0.9,
                     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.16)
            tf = b.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = Inches(0.01)
            write(tf, key, size=size, color=T.NAVY, bold=True, font=self.font,
                  align=PP_ALIGN.CENTER, first=True, space_after=0)
            by[key] = (bx, byy, bw, box_h)
        for a, bkey in edges:
            ax, ay, aw, ah = by[a]
            bx, byy, bw, bh = by[bkey]
            line(slide, ax + aw / 2, ay + ah, bx + bw / 2, byy, color=T.LINE, width=1.1)

    # ---------------------------------------------------------------- finalise
    def finalize(self, other_deck_slide_numbers=None):
        for shape, index in self._links:
            if 0 <= index < len(self.slides):
                try:
                    shape.click_action.target_slide = self.slides[index]
                except Exception:
                    pass
            else:
                # no such slide: drop the control rather than leave a dead button
                try:
                    el = shape._element
                    el.getparent().remove(el)
                except Exception:
                    pass
        for shape, address in self._ext_links:
            if not address:
                continue
            try:
                shape.click_action.hyperlink.address = address
            except Exception:
                pass
        for sld, groups in self._clicks.items():
            if not groups:
                continue
            for old in sld.findall(qn("p:timing")):
                sld.remove(old)
            timing = timing_xml(groups)
            ext = sld.find(qn("p:extLst"))
            if ext is not None:
                ext.addprevious(timing)
            else:
                sld.append(timing)
