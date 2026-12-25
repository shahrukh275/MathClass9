"""Compose one chapter deck (single language) from the chapter JSON."""
import math
import re

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from lib import figures
from lib import theme as T
from lib.deck import Deck, add_run, fit_size, rect, textbox, write

KIND = {
    "definition": {"bn": "সংজ্ঞা", "en": "Definition"},
    "rule": {"bn": "নিয়ম", "en": "Rule"},
    "property": {"bn": "বিধি", "en": "Property"},
    "theorem": {"bn": "উপপাদ্য / প্রতিজ্ঞা", "en": "Theorem"},
    "classification": {"bn": "শ্রেণিবিন্যাস", "en": "Classification"},
    "method": {"bn": "পদ্ধতি", "en": "Method"},
    "note": {"bn": "মন্তব্য", "en": "Note"},
}

TREE_NODES = {
    "বাস্তব সংখ্যা": (4 / 8, 0.00),
    "মূলদ": (2 / 8, 0.19),
    "অমূলদ": (7 / 8, 0.19),
    "পূর্ণসংখ্যা": (1 / 8, 0.38),
    "ভগ্নাংশ": (4 / 8, 0.38),
    "ধনাত্মক": (0 / 8, 0.57),
    "0": (1 / 8, 0.57),
    "ঋণাত্মক": (2 / 8, 0.57),
    "সাধারণ": (3 / 8, 0.57),
    "দশমিক": (5 / 8, 0.57),
    "অনাবৃত্ত (অমূলদ)": (7 / 8, 0.57),
    "মৌলিক": (0 / 8, 0.76),
    "1": (1 / 8, 0.76),
    "যৌগিক": (2 / 8, 0.76),
    "প্রকৃত": (3 / 8, 0.76),
    "অপ্রকৃত": (4 / 8, 0.76),
    "সসীম": (5 / 8, 0.76),
    "আবৃত্ত": (6 / 8, 0.76),
}
TREE_EDGES = [
    ("বাস্তব সংখ্যা", "মূলদ"), ("বাস্তব সংখ্যা", "অমূলদ"),
    ("মূলদ", "পূর্ণসংখ্যা"), ("মূলদ", "ভগ্নাংশ"),
    ("পূর্ণসংখ্যা", "ধনাত্মক"), ("পূর্ণসংখ্যা", "0"), ("পূর্ণসংখ্যা", "ঋণাত্মক"),
    ("ধনাত্মক", "মৌলিক"), ("ধনাত্মক", "1"), ("ধনাত্মক", "যৌগিক"),
    ("ভগ্নাংশ", "সাধারণ"), ("ভগ্নাংশ", "দশমিক"),
    ("সাধারণ", "প্রকৃত"), ("সাধারণ", "অপ্রকৃত"),
    ("দশমিক", "সসীম"), ("দশমিক", "আবৃত্ত"),
    ("অমূলদ", "অনাবৃত্ত (অমূলদ)"),
]
TREE_EN = {
    "বাস্তব সংখ্যা": "Real", "মূলদ": "Rational", "অমূলদ": "Irrational",
    "পূর্ণসংখ্যা": "Integer", "ভগ্নাংশ": "Fraction", "ধনাত্মক": "Positive",
    "0": "Zero", "ঋণাত্মক": "Negative", "সাধারণ": "Common", "দশমিক": "Decimal",
    "অনাবৃত্ত (অমূলদ)": "Non-recurring", "মৌলিক": "Prime", "1": "One",
    "যৌগিক": "Composite", "প্রকৃত": "Proper", "অপ্রকৃত": "Improper",
    "সসীম": "Finite", "আবৃত্ত": "Recurring",
}

LBL = {
    "bn": {"given": "দেওয়া আছে", "required": "নির্ণয় করতে হবে", "concept": "সম্পর্কিত ধারণা",
           "formula": "ব্যবহৃত সূত্র / নিয়ম", "steps": "ধাপে ধাপে সমাধান", "answer": "উত্তর",
           "check": "যাচাই", "mistakes": "সাধারণ ভুল ও সতর্কতা", "check_q": "ধারণা যাচাই",
           "answers": "উত্তরমালা", "summary": "সারসংক্ষেপ ও পুনরালোচনা",
           "assessment": "নিজেকে যাচাই করো", "refs": "তথ্যসূত্র ও পাঠ্যপুস্তক রেফারেন্স",
           "exercise": "পাঠ্যপুস্তকের অনুশীলন", "practice": "অনুশীলন প্রশ্ন",
           "alt": "বিকল্প সমাধান", "alt_show": "বিকল্প সমাধান দেখুন",
           "alt_hide": "« মূল সমাধানে ফিরে যাও", "solution": "ধাপে ধাপে সমাধান",
           "concept_map": "বিষয়ের ধারণা-তালিকা", "marks": "নম্বর", "outcomes": "শিখনফল",
           "prereq": "পূর্বজ্ঞান", "contents": "এই অধ্যায়ে যা যা থাকছে",
           "start": "শুরু করি", "page": "পৃষ্ঠা", "verified": "যাচাইকৃত",
           "pattern": "বোর্ড-ধাঁচ", "board_q": "বোর্ড প্রশ্ন", "method": "পদ্ধতি", "statement": "বিবৃতি",
           "proof": "প্রমাণ", "formulas": "সূত্রসমূহ", "chapter": "অধ্যায়",
           "contd": "(চলবে)", "detail": "বিস্তারিত ব্যাখ্যা",
           "why_step": "কেন ও কীভাবে — ধাপে ধাপে", "eg": "উদাহরণ",
           "try": "নিজে করো", "uses": "কোথায় কাজে লাগে",
           "detail_note": "এই ব্যাখ্যা ও অনুশীলনটি পাঠ্যপুস্তকের ধারণাটি বোঝার জন্য অতিরিক্ত সহায়তা; মূল কথা উপরের স্লাইডে পাঠ্যপুস্তকের ভাষায় দেওয়া আছে।",
           "symbols": "চিহ্ন ও প্রতীক", "symbol": "প্রতীক", "meaning": "অর্থ",
           "examiner": "পরীক্ষকের ফাঁদ ও নম্বর রক্ষার সতর্কতা",
           "examiner_how": "এই অধ্যায়ে নম্বর কোথায় হারায়",
           "examiner_law": "সূত্রের সাথে যাচাই করা সতর্কতা",
           "examiner_note": "এই তালিকাটি অধ্যায়টি পড়ার সময় লিখে রাখা হয়েছে; এটি কোনো অফিসিয়াল মার্কিং স্কিম নয়, তাই নির্দিষ্ট নম্বর কাটার দাবি করা হয় না।",
           "analysis": "এই অধ্যায়ের প্রশ্ন-বিশ্লেষণ", "q_type": "প্রশ্নের ধরন",
           "q_count": "সংখ্যা", "q_marks": "নম্বর বিভাজন",
           "q_board": "এখানে যাচাইকৃত বোর্ড প্রশ্ন আছে",
           "q_noboard": "এই অধ্যায়ে এখনো যাচাইকৃত বোর্ড প্রশ্ন যোগ করা হয়নি — সব প্রশ্ন পাঠ্যপুস্তকভিত্তিক বা পাঠ্যপুস্তক-ধাঁচ অনুশীলন, এবং সেগুলোকে বোর্ড প্রশ্ন বলে দাবি করা হয় না।"},
    "en": {"given": "Given", "required": "To find", "concept": "Concept used",
           "formula": "Formula / rule used", "steps": "Step-by-step solution", "answer": "Answer",
           "check": "Check", "mistakes": "Common mistakes and cautions", "check_q": "Concept check",
           "answers": "Answer key", "summary": "Summary and revision",
           "assessment": "Check yourself", "refs": "Sources and textbook references",
           "exercise": "Textbook exercise", "practice": "Practice question",
           "alt": "Alternative solution", "alt_show": "View alternative solutions",
           "alt_hide": "« Back to main solution", "solution": "Step-by-step solution",
           "concept_map": "Concept list for this topic", "marks": "Marks", "outcomes": "Learning outcomes",
           "prereq": "Prerequisite knowledge", "contents": "What this chapter covers",
           "start": "Start", "page": "Page", "verified": "verified",
           "pattern": "board pattern", "board_q": "board question", "method": "Method", "statement": "Statement",
           "proof": "Proof", "formulas": "Formulas", "chapter": "Chapter",
           "contd": "(continued)", "detail": "In detail",
           "why_step": "Why and how, step by step", "eg": "Example",
           "try": "Your turn", "uses": "Where it is used",
           "detail_note": "This explanation and practice are added support for the textbook idea above; the textbook wording is on the previous slide.",
           "symbols": "Signs and symbols", "symbol": "Symbol", "meaning": "Meaning",
           "examiner": "Examiner trap & mark-protection alert",
           "examiner_how": "Where marks are lost in this chapter",
           "examiner_law": "Watch-outs recorded with the laws",
           "examiner_note": "This list was written while reading the chapter. It is not an official marking scheme, so no specific mark deduction is claimed.",
           "analysis": "Chapter question analysis", "q_type": "Question type",
           "q_count": "Count", "q_marks": "Marks spread",
           "q_board": "Verified board questions in this chapter",
           "q_noboard": "No verified board question has been added to this chapter yet — every item here is textbook-sourced or textbook-pattern practice, and none is described as a board question."},
}


LAW_LBL = {
    "bn": {"law": "সূত্র", "statement": "সূত্রটি যা বলে",
           "why": "কেন সত্য — ধাপে ধাপে যুক্তি", "condition": "প্রযোজ্য শর্ত",
           "example": "সংখ্যায় যাচাই", "pitfall": "সতর্কতা",
           "glance": "সূত্রগুলো এক নজরে",
           "formula": "সূত্র", "page": "পৃষ্ঠা",
           "support": "যুক্তিটি এই ডেকের জন্য লেখা; ফলটি পাঠ্যপুস্তকের যে পৃষ্ঠায় আছে তা পাশের ব্যাজে দেখানো হয়েছে।"},
    "en": {"law": "Law", "statement": "What the law says",
           "why": "Why it is true — step by step", "condition": "When it applies",
           "example": "Checked with numbers", "pitfall": "Watch out",
           "glance": "The laws of this chapter at a glance",
           "formula": "Formula", "page": "Page",
           "support": "The reasoning is written for this deck; the badge shows the textbook page that states the result."},
}


def L(obj, lang):
    if isinstance(obj, dict) and "bn" in obj and "en" in obj:
        return obj[lang]
    return obj


def paginate(text, limit=560):
    parts = re.split(r"(?<=[।;])\s+|(?<=\.)\s+(?=[A-Z(])", text)
    chunks, cur = [], ""
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if cur and len(cur) + len(p) + 1 > limit:
            chunks.append(cur)
            cur = p
        else:
            cur = (cur + " " + p).strip()
    if cur:
        chunks.append(cur)
    return chunks or [text]


def concept_topic_map(ch):
    """Assign each concept to a topic; explicit 'topic' wins, else page range."""
    out = {}
    for c in ch["concepts"]:
        if c.get("topic"):
            out[c["id"]] = c["topic"]
            continue
        assigned = None
        for t in ch["topics"]:
            lo, hi = min(t["pages"]), max(t["pages"])
            if lo <= c["page"] <= hi:
                assigned = t["id"]
                break
        out[c["id"]] = assigned or ch["topics"][0]["id"]
    return out


def detail_block(d, c, lang, t, slide_map, topic_name):
    """Plain-language walkthrough, worked micro-example and a task per concept."""
    ex = c.get("explain")
    if not ex:
        return
    L_ = lambda o: L(o, lang) if isinstance(o, dict) else o
    s = d.blank()
    slide_map.setdefault("details", {})[c["id"]] = d.n
    d.header(s, topic_name, L(c["title"], lang) + " · " + LBL[lang]["detail"], accent=T.NAVY)
    d.page_badge(s, c["page"])

    d.card(s, 0.6, 1.3, 7.55, 4.25, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
    tf = textbox(s, 0.85, 1.4, 7.05, 0.28)
    write(tf, LBL[lang]["why_step"], size=10, color=T.TEAL, bold=True, font=T.FONT_BN if lang == "bn" else T.FONT_EN, first=True, space_after=0)
    steps = ex[lang]
    rows, _ = d.step_rows(s, 0.85, 1.74, 7.05, steps, size=11.5, gap=0.10, max_h=3.68)
    for row in rows:
        d.click(s, row)

    f = T.FONT_BN if lang == "bn" else T.FONT_EN
    d.card(s, 8.35, 1.62, 4.4, 1.9, fill=T.TEAL_LIGHT, line=T.TEAL)
    tf = textbox(s, 8.55, 1.7, 4.0, 0.26)
    write(tf, LBL[lang]["eg"], size=9.5, color=T.TEAL, bold=True, font=f, first=True, space_after=0)
    tf = textbox(s, 8.55, 1.96, 4.0, 1.48)
    write(tf, L(c["example"], lang), size=10.5, color=T.DARK, font=f, first=True,
          line_spacing=1.1)

    d.card(s, 8.35, 3.65, 4.4, 1.9, fill=T.AMBER_LIGHT, line=T.AMBER)
    tf = textbox(s, 8.55, 3.73, 4.0, 0.26)
    write(tf, LBL[lang]["try"], size=9.5, color=T.AMBER, bold=True, font=f, first=True, space_after=0)
    tf = textbox(s, 8.55, 3.99, 4.0, 1.48)
    write(tf, L(c["check"], lang), size=10.5, color=T.DARK, font=f, first=True,
          line_spacing=1.1)

    tf = textbox(s, 0.6, 5.72, 12.15, 0.4)
    write(tf, LBL[lang]["detail_note"], size=9, color=T.GRAY, italic=True, font=f, first=True)
    d.footer(s)


def law_block(d, ch, lang, t, slide_map, topic_name):
    """One 'at a glance' summary plus one detailed slide per law.

    A law slide states the rule, gives the step-by-step reason it holds, the
    conditions under which it applies, a numeric check and the usual error.
    """
    laws = ch.get("laws") or []
    if not laws:
        return
    lb = LAW_LBL[lang]
    f = d.font

    groups = [laws[i:i + 6] for i in range(0, len(laws), 6)]
    for gi, group in enumerate(groups):
        s = d.blank()
        slide_map["sections"].setdefault("laws", []).append(d.n)
        head = lb["glance"] if gi == 0 else lb["glance"] + " " + t["contd"]
        d.header(s, f"CH{ch['chapter']:02d} · {t['chapter']} {ch['chapter']}", head, accent=T.GREEN)
        rows = [[("#" if lang == "en" else "ক্রম"), lb["law"], lb["formula"], lb["page"]]]
        for k, lw in enumerate(group, 1 + gi * 6):
            rows.append([str(k), L(lw["title"], lang), lw["expr"], str(lw["page"])])
        d.table(s, 0.55, 1.3, 12.2, rows, [0.65, 4.55, 5.95, 1.05], size=11, row_h=0.52)
        tf = textbox(s, 0.55, 1.3 + 0.52 * len(rows) + 0.18, 12.2, 0.5)
        write(tf, lb["support"], size=10, color=T.GRAY, italic=True, font=f, first=True)
        d.footer(s)

    for i, lw in enumerate(laws, 1):
        s = d.blank()
        slide_map["laws"][lw["id"]] = d.n
        kick = f"{lb['law']} {i}/{len(laws)} · {topic_name.get(lw.get('topic'), '')}"
        d.header(s, kick, L(lw["title"], lang), accent=T.GREEN)

        d.card(s, 0.6, 1.12, 10.55, 0.85, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
        tf = textbox(s, 0.82, 1.16, 10.1, 0.24)
        write(tf, lb["statement"].upper(), size=8.5, color=T.AMBER, bold=True, font=f,
              first=True, space_after=0)
        st = L(lw["statement"], lang)
        tf = textbox(s, 0.82, 1.40, 10.15, 0.5, anchor=MSO_ANCHOR.MIDDLE)
        write(tf, st, size=fit_size(st, 10.0, 0.48, base=13.5, minimum=10.5),
              color=T.NAVY, font=f, first=True, space_after=0, line_spacing=1.05)
        d.page_badge(s, lw["page"], x=11.4, y=1.12, w=1.35, h=0.32)

        d.formula_box(s, 0.6, 2.05, 12.15, 0.92, lw["expr"], label=None,
                      size=fit_size(lw["expr"], 11.6, 0.7, base=20, minimum=11.5))

        d.card(s, 0.6, 3.05, 7.5, 2.85, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
        tf = textbox(s, 0.82, 3.11, 7.1, 0.26)
        write(tf, lb["why"].upper(), size=9, color=T.TEAL, bold=True, font=f,
              first=True, space_after=0)
        steps = L(lw["why"], lang)
        size = 11.5 if sum(len(x) for x in steps) < 320 else 10.5
        rows, _ = d.step_rows(s, 0.82, 3.40, 7.1, steps, size=size, gap=0.09, max_h=2.42)
        for row in rows:
            d.click(s, row)

        for label, key, y, h in ((lb["condition"], "condition", 3.05, 1.32),
                                 (lb["example"], "example", 4.45, 1.45)):
            d.card(s, 8.3, y, 4.45, h, fill=T.LIGHT, line=T.LINE, bar=T.GREEN)
            tf = textbox(s, 8.5, y + 0.06, 4.1, 0.24)
            write(tf, label.upper(), size=8.5, color=T.GREEN, bold=True, font=f,
                  first=True, space_after=0)
            text = L(lw[key], lang)
            tf = textbox(s, 8.5, y + 0.30, 4.1, h - 0.38)
            write(tf, text, size=fit_size(text, 4.05, h - 0.4, base=11.5, minimum=9.5),
                  color=T.DARK, font=f, first=True, space_after=0, line_spacing=1.06)

        d.card(s, 0.6, 5.98, 12.15, 0.97, fill=T.RED_LIGHT, line=T.RED, bar=T.RED)
        tf = textbox(s, 0.82, 6.02, 11.7, 0.24)
        write(tf, lb["pitfall"].upper(), size=8.5, color=T.RED, bold=True, font=f,
              first=True, space_after=0)
        pit = L(lw["pitfall"], lang)
        tf = textbox(s, 0.82, 6.26, 11.7, 0.64)
        write(tf, pit, size=fit_size(pit, 11.65, 0.62, base=11.5, minimum=9.5),
              color=T.DARK, font=f, first=True, space_after=0, line_spacing=1.05)
        d.footer(s)


def build_chapter(ch, lang, prs, other_deck, total_chapters=17):
    t = LBL[lang]
    title = ch["title"][lang]
    d = Deck(prs, lang, ch["chapter"], title, other_deck, total_chapters)
    f = d.font
    slide_map = {"concepts": {}, "questions": {}, "sections": {}, "laws": {},
                 "details": {}}
    c2t = concept_topic_map(ch)
    topic_name = {tp["id"]: tp[lang] for tp in ch["topics"]}

    # ---------------------------------------------------------------- cover
    s = d.blank()
    rect(s, 0, 0, T.SLIDE_W, T.SLIDE_H, fill=T.NAVY)
    rect(s, 0, 0, 0.22, T.SLIDE_H, fill=T.TEAL)
    rect(s, 8.6, 0, 4.733, T.SLIDE_H, fill=T.NAVY_2)
    rect(s, 8.6, 0, 0.05, T.SLIDE_H, fill=T.TEAL)
    tf = textbox(s, 0.9, 1.05, 7.2, 0.4)
    write(tf, T.SUBJECT[lang], size=13, color=T.AMBER, bold=True, font=f, first=True)
    tf = textbox(s, 0.9, 1.55, 2.6, 1.5)
    write(tf, f"{ch['chapter']:02d}", size=76, color=T.TEAL, bold=True, font=f, first=True,
          space_after=0)
    tf = textbox(s, 0.9, 3.05, 7.4, 1.2)
    write(tf, title, size=fit_size(title, 7.2, 1.12, base=40, minimum=26),
          color=T.WHITE, bold=True, font=f, first=True, space_after=0)
    tf = textbox(s, 0.9, 4.25, 7.4, 0.4)
    write(tf, f"{t['chapter']} {ch['chapter']} · {T.DECK_LABEL[lang]}", size=15,
          color=T.LIGHT, font=f, first=True)
    tf = textbox(s, 0.9, 4.75, 7.4, 0.75)
    src = ("সূত্র: এনসিটিবি নবম–দশম শ্রেণির সাধারণ গণিত পাঠ্যপুস্তক (২০২৫ পুনর্মুদ্রণ, ২০২৬ শিক্ষাবর্ষ)"
           if lang == "bn" else
           "Source: NCTB Class 9–10 General Mathematics textbook (2025 reprint, 2026 academic year)")
    write(tf, src, size=11, color=T.GRAY if False else T.LIGHT, font=f, first=True)
    start = d.button(s, 0.9, 5.75, 2.6, 0.62, t["start"] + "  →", fill=T.TEAL, size=14)
    d.link_to(start, 1)
    # right panel: chapter facts
    tf = textbox(s, 9.0, 1.2, 3.9, 0.4)
    write(tf, ("অধ্যায়ের তথ্য" if lang == "bn" else "Chapter facts"), size=12,
          color=T.MUTED_ON_NAVY, bold=True, font=f, first=True)
    facts = [
        (("পাঠ্যপুস্তক পৃষ্ঠা" if lang == "bn" else "Textbook pages"),
         f"{ch['book_pages'][0]}–{ch['book_pages'][1]}"),
        (("বিষয়" if lang == "bn" else "Topics"), str(len(ch["topics"]))),
        (("মৌলিক ধারণা" if lang == "bn" else "Core concepts"), str(len(ch["concepts"]))),
        (("সূত্র" if lang == "bn" else "Formulas"), str(len(ch["formulas"]))),
        (("সূত্র ও যুক্তি" if lang == "bn" else "Laws & reasoning"),
         str(len(ch.get("laws") or []))),
        (("সমাধানসহ প্রশ্ন" if lang == "bn" else "Solved questions"), str(len(ch["questions"]))),
    ]
    y = 1.7
    for k, v in facts:
        tf = textbox(s, 9.0, y, 2.6, 0.3)
        write(tf, k, size=10.5, color=T.LIGHT, font=f, first=True, space_after=0)
        tf = textbox(s, 11.5, y, 1.2, 0.3)
        write(tf, v, size=12, color=T.AMBER, bold=True, font=f, align=PP_ALIGN.RIGHT,
              first=True, space_after=0)
        y += 0.42
    d.lang_badge(s, x=9.0, y=5.75, w=1.9, h=0.62)
    d.footer(s, nav=False)

    # ---------------------------------------------------------------- contents
    s = d.blank()
    d.header(s, t["contents"], title)
    rows = [[("#" if lang == "en" else "ক্রম"), ("Topic" if lang == "en" else "বিষয়"),
             ("Pages" if lang == "en" else "পৃষ্ঠা"),
             ("Concepts" if lang == "en" else "ধারণা")]]
    for i, tp in enumerate(ch["topics"], 1):
        ncon = sum(1 for c in ch["concepts"] if c2t[c["id"]] == tp["id"])
        pg = (f"{min(tp['pages'])}" if min(tp["pages"]) == max(tp["pages"])
              else f"{min(tp['pages'])}–{max(tp['pages'])}")
        rows.append([str(i), tp[lang], pg, str(ncon)])
    d.table(s, 0.55, 1.35, 9.6, rows, [0.8, 5.4, 1.5, 1.4], size=12.5, row_h=0.42)
    d.card(s, 10.4, 1.35, 2.45, 2.55, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
    tf = textbox(s, 10.55, 1.45, 2.2, 0.4)
    write(tf, t["outcomes"], size=11, color=T.AMBER, bold=True, font=f, first=True)
    tf = textbox(s, 10.55, 1.85, 2.2, 1.95)
    write(tf, (f"এই অধ্যায় শেষে শিক্ষার্থী {len(ch['outcomes'][lang])}টি শিখনফল অর্জন করবে। প্রতিটি বিষয়ে ধারণা → সূত্র → উদাহরণ → অনুশীলন ক্রমে সাজানো হয়েছে।"
               if lang == "bn" else
               f"By the end of this chapter the learner achieves {len(ch['outcomes'][lang])} outcomes. Each topic follows the order concept → formula → example → practice."),
          size=10.5, color=T.DARK, font=f, first=True)
    d.card(s, 10.4, 4.05, 2.45, 2.3, fill=T.LIGHT, line=T.LINE, bar=T.TEAL)
    tf = textbox(s, 10.55, 4.15, 2.2, 0.35)
    write(tf, ("ডেকের গঠন" if lang == "bn" else "Deck structure"), size=11, color=T.TEAL,
          bold=True, font=f, first=True)
    tf = textbox(s, 10.55, 4.5, 2.2, 1.75)
    for k, step in enumerate((["কভার ও সূচি", "শিখনফল", "বিষয়ভিত্তিক ধারণা", "সূত্র ও উপপাদ্য",
                               "উদাহরণ", "সাধারণ ভুল", "অনুশীলন ও সমাধান", "সারসংক্ষেপ"]
                              if lang == "bn" else
                              ["Cover & contents", "Outcomes", "Concepts by topic", "Formulas & theorems",
                               "Worked examples", "Common mistakes", "Practice & solutions", "Summary"])):
        write(tf, step, size=9, color=T.DARK, font=f, bullet=f"{k + 1}.", space_after=2,
              first=(k == 0))
    d.footer(s)

    # ---------------------------------------------------------------- outcomes
    s = d.blank()
    d.header(s, t["outcomes"], t["outcomes"])
    outs = ch["outcomes"][lang]
    half = math.ceil(len(outs) / 2)
    d.bullets(s, 0.6, 1.4, 6.0, 5.0, outs[:half], size=13.5, bullet="•", gap=9)
    d.bullets(s, 6.9, 1.4, 6.0, 5.0, outs[half:], size=13.5, bullet="•", gap=9)
    d.footer(s)

    # ---------------------------------------------------------------- prerequisites
    s = d.blank()
    d.header(s, t["prereq"], t["prereq"])
    pre = ch["prerequisites"][lang]
    y = 1.4
    for i, item in enumerate(pre):
        d.card(s, 0.6, y, 12.1, 0.95, fill=T.LIGHT, line=T.LINE, bar=T.TEAL)
        tf = textbox(s, 0.85, y + 0.12, 11.6, 0.75)
        write(tf, item, size=14, color=T.DARK, font=f, first=True)
        y += 1.12
    d.footer(s)

    # ---------------------------------------------------------------- signs and symbols
    syms = ch.get("symbols") or []
    if syms:
        s = d.blank()
        d.header(s, t["symbols"], t["symbols"])
        rows = [[t["symbol"], t["meaning"]]]
        for rec in syms[:7]:
            rows.append([rec["sym"], rec["mean"][lang]])
        n = len(rows) - 1
        d.table(s, 0.55, 1.35, 12.2, rows, [3.1, 9.1], size=14,
                row_h=min(0.75, 4.9 / max(n, 1)), align=[PP_ALIGN.CENTER, PP_ALIGN.LEFT])
        d.footer(s)

    # ---------------------------------------------------------------- topics & concepts
    for tp in ch["topics"]:
        s = d.blank()
        slide_map["sections"][tp["id"]] = d.n
        rect(s, 0, 0, T.SLIDE_W, T.SLIDE_H, fill=T.NAVY)
        rect(s, 0, 0, 0.22, T.SLIDE_H, fill=T.TEAL)
        idx = ch["topics"].index(tp) + 1
        tf = textbox(s, 0.9, 1.1, 3.0, 1.4)
        write(tf, f"{idx:02d}", size=64, color=T.TEAL, bold=True, font=f, first=True)
        tf = textbox(s, 0.9, 2.45, 10.5, 1.2)
        write(tf, tp[lang], size=32, color=T.WHITE, bold=True, font=f, first=True)
        tf = textbox(s, 0.9, 3.55, 10.5, 0.4)
        write(tf, f"{t['page']} {min(tp['pages'])}–{max(tp['pages'])} · {tp['id']}",
              size=12, color=T.AMBER, bold=True, font=f, first=True)
        cons = [c for c in ch["concepts"] if c2t[c["id"]] == tp["id"]]
        tf = textbox(s, 0.9, 4.15, 11.5, 0.32)
        write(tf, t["concept_map"], size=11, color=T.TEAL, bold=True, font=f, first=True)
        if len(cons) <= 7:
            cols = [cons]
        else:
            half = (len(cons) + 1) // 2
            cols = [cons[:half], cons[half:]]
        for ci, col in enumerate(cols):
            cx = 0.9 + ci * 5.9
            tf = textbox(s, cx, 4.5, 5.6, 2.45)
            for j, c in enumerate(col):
                write(tf, L(c["title"], lang), size=11.5, color=T.LIGHT, font=f,
                      bullet="•", space_after=3, first=(j == 0))
        d.lang_badge(s, x=11.55, y=0.35)
        d.footer(s)

        for c in cons:
            body = L(c["body"], lang)
            chunks = paginate(body, 620)
            for pi, chunk in enumerate(chunks):
                s = d.blank()
                slide_map["concepts"].setdefault(c["id"], []).append(d.n)
                kicker = topic_name.get(c2t[c["id"]], "")
                suffix = f"  ({pi + 1}/{len(chunks)})" if len(chunks) > 1 else ""
                d.header(s, kicker, L(c["title"], lang) + suffix)
                d.page_badge(s, c["page"])
                chip = rect(s, 0.6, 1.16, 1.45, 0.3, fill=T.TEAL_LIGHT, line=T.TEAL,
                            line_w=0.75, shape=1, radius=0.3)
                ctf = chip.text_frame
                ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
                write(ctf, KIND.get(c["kind"], KIND["note"])[lang], size=9, color=T.TEAL,
                      bold=True, font=f, align=PP_ALIGN.CENTER, first=True, space_after=0)
                if c.get("diagram") == "real_number_tree":
                    d.card(s, 0.6, 1.6, 12.15, 1.45, fill=T.LIGHT, line=T.LINE)
                    tf = textbox(s, 0.8, 1.7, 11.8, 1.3)
                    write(tf, chunk, size=13, color=T.DARK, font=f, first=True)
                    nodes = {}
                    for k, v in TREE_NODES.items():
                        nodes[TREE_EN.get(k, k) if lang == "en" else k] = v
                    edges = [((TREE_EN.get(a, a) if lang == "en" else a),
                              (TREE_EN.get(b, b) if lang == "en" else b))
                             for a, b in TREE_EDGES]
                    d.tree(s, 0.85, 3.35, 11.7, 2.75, nodes, edges, size=8.5, box_h=0.32)
                    tf = textbox(s, 0.85, 6.35, 11.7, 0.35)
                    write(tf, ("চিত্র: বাস্তব সংখ্যার শ্রেণিবিন্যাস (পাঠ্যপুস্তক, পৃষ্ঠা ৩)"
                               if lang == "bn" else
                               "Figure: classification of real numbers (textbook, page 3)"),
                          size=9.5, color=T.GRAY, italic=True, font=f, first=True)
                elif c.get("figure"):
                    size = 13.5 if len(chunk) < 420 else 12.5
                    d.card(s, 0.6, 1.6, 6.55, 4.95, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
                    tf = textbox(s, 0.85, 1.72, 6.1, 4.7, anchor=MSO_ANCHOR.MIDDLE)
                    write(tf, chunk, size=size, color=T.DARK, font=f, first=True,
                          line_spacing=1.16)
                    figures.draw(s, c["figure"], (7.3, 1.7, 4.55, 4.4),
                                 caption=L(c["figure"].get("caption", {}), lang), lang=lang)
                else:
                    size = 15 if len(chunk) < 260 else (14 if len(chunk) < 420 else 13)
                    d.card(s, 0.6, 1.6, 12.15, 4.95, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
                    tf = textbox(s, 0.9, 1.75, 11.6, 4.65, anchor=MSO_ANCHOR.MIDDLE)
                    write(tf, chunk, size=size, color=T.DARK, font=f, first=True,
                          line_spacing=1.18)
                d.footer(s)

            detail_block(d, c, lang, t, slide_map, topic_name.get(c2t[c["id"]], ""))

    # ---------------------------------------------------------------- formulas
    if ch["formulas"]:
        groups = [ch["formulas"][i:i + 4] for i in range(0, len(ch["formulas"]), 4)]
        for gi, group in enumerate(groups):
            s = d.blank()
            if gi == 0:
                slide_map["sections"]["formulas"] = d.n
            head = t["formulas"] if gi == 0 else t["formulas"] + " " + t["contd"]
            d.header(s, f"CH{ch['chapter']:02d} · {t['chapter']} {ch['chapter']}", head,
                     accent=T.AMBER)
            y = 1.3
            nf = len(group)
            gap = 0.16
            h = min(1.55, (5.6 - (nf - 1) * gap) / nf)
            for fm in group:
                d.card(s, 0.6, y, 12.15, h, fill=T.TEAL_LIGHT, line=T.TEAL, bar=T.TEAL)
                tf = textbox(s, 0.85, y + 0.07, 8.2, 0.26)
                write(tf, f"{fm['id']} · {L(fm['label'], lang)}", size=9.5, color=T.TEAL,
                      bold=True, font=f, first=True, space_after=0)
                expr_h = 0.4 if h < 1.4 else 0.5
                tf = textbox(s, 0.85, y + 0.3, 10.75, expr_h)
                esize = fit_size(fm["expr"], 10.7, expr_h, base=15, minimum=10)
                write(tf, fm["expr"], size=esize, color=T.NAVY, bold=True, font=f, first=True,
                      space_after=0, line_spacing=1.05)
                note_y = y + 0.3 + expr_h + 0.02
                tf = textbox(s, 0.85, note_y, 10.75, max(0.3, h - (note_y - y) - 0.05))
                write(tf, L(fm["note"], lang), size=10, color=T.GRAY, font=f, first=True,
                      space_after=0)
                d.page_badge(s, fm["page"], x=11.55, y=y + 0.07, w=1.0, h=0.26)
                slide_map.setdefault("formulas", {}).setdefault(fm["id"], []).append(d.n)
                y += h + gap
            d.footer(s)

    # ---------------------------------------------------------------- laws & logic
    law_block(d, ch, lang, t, slide_map, topic_name)

    # ---------------------------------------------------------------- theorems
    for th in ch.get("theorems", []):
        s = d.blank()
        slide_map["sections"].setdefault("theorems", []).append(d.n)
        slide_map.setdefault("theorems", {})[th["id"]] = d.n
        head = L(th.get("title") or th.get("number") or {"bn": "", "en": ""}, lang)
        kick = L(th["kicker"], lang) if th.get("kicker") else t["proof"]
        d.header(s, f"{kick} · {head}" if head else kick, head or kick, accent=T.AMBER)
        d.page_badge(s, th["page"])
        d.card(s, 0.6, 1.52, 12.15, 1.02, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
        tf = textbox(s, 0.85, 1.6, 11.6, 0.26)
        write(tf, t["statement"], size=10, color=T.AMBER, bold=True, font=f, first=True,
              space_after=0)
        tf = textbox(s, 0.85, 1.86, 11.6, 0.6)
        st = fit_size(L(th["statement"], lang), 11.5, 0.58, base=15, minimum=11)
        write(tf, L(th["statement"], lang), size=st, color=T.NAVY, bold=True, font=f,
              first=True, space_after=0, line_spacing=1.05)

        steps = th.get("proof") if isinstance(th.get("proof"), dict) else None
        body_text = None
        if steps is None:
            ref = next((c for c in ch["concepts"] if c["id"] == th.get("proof_ref")), None)
            body_text = L(ref["body"], lang) if ref else None

        lines = []
        if steps is not None:
            if th.get("given"):
                lines.append(f"{t['given']}: " + L(th["given"], lang))
            lines += list(steps.get(lang, []))
        elif body_text:
            lines.append(body_text)
        if th.get("corollaries"):
            lines += [c for c in L(th["corollaries"], lang)]

        has_fig = bool(th.get("figure"))
        card_w = 6.55 if has_fig else 12.15
        parts = d.card_group(s, 0.6, 2.68, card_w, 3.85, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
        marks = [None] if lines else []
        marks += ["•"] * (len(lines) - 1)
        rows, used = d.step_rows(s, 0.85, 2.80, card_w - 0.5, lines, size=12.5, gap=0.11,
                                 max_h=3.60, bullets=marks)
        for part in parts:
            part.height = Inches(used + 0.26)
        for row in rows:
            d.click(s, row)
        if has_fig:
            figures.draw(s, th["figure"], (7.45, 2.62, 4.6, 3.9),
                         caption=L(th["figure"].get("caption", {}), lang), lang=lang)
        d.footer(s)

    # ---------------------------------------------------------------- examples
    for ex in ch.get("examples", []):
        steps = ex["steps"][lang]
        groups = [steps] if len(steps) <= 6 else [steps[:len(steps) // 2 + 1],
                                                  steps[len(steps) // 2 + 1:]]
        for gi, grp in enumerate(groups):
            s = d.blank()
            slide_map["sections"].setdefault("examples", []).append(d.n)
            slide_map.setdefault("examples", {}).setdefault(ex["id"], []).append(d.n)
            d.header(s, ("উদাহরণ" if lang == "bn" else "Worked example")
                     + f" · {t['page']} {ex['page']}",
                     L(ex["source"], lang) + (f"  ({gi + 1}/{len(groups)})" if len(groups) > 1 else ""))
            y = 1.25
            d.card(s, 0.6, y, 12.15, 1.25, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
            tf = textbox(s, 0.85, y + 0.1, 11.55, 1.06)
            write(tf, L(ex["problem"], lang), size=13.5, color=T.NAVY, bold=True, font=f,
                  first=True)
            y = 2.62
            d.card(s, 0.6, y, 12.15, 3.2, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
            tf = textbox(s, 0.85, y + 0.10, 11.55, 0.26)
            write(tf, t["steps"] if gi == 0 else t["steps"] + " …", size=10.5, color=T.TEAL,
                  bold=True, font=f, first=True, space_after=0)
            base = 14 if len(" ".join(grp)) < 420 else 12.5
            rows, _ = d.step_rows(s, 0.85, y + 0.40, 11.55, grp, size=base, gap=0.09,
                                  max_h=3.2 - 0.48)
            for row in rows:
                d.click(s, row)
            if gi == len(groups) - 1:
                parts = d.card_group(s, 0.6, 5.95, 12.15, 0.72, fill=T.GREEN_LIGHT,
                                     line=T.GREEN, bar=T.GREEN)
                tf = textbox(s, 0.85, 6.03, 11.55, 0.58)
                p = write(tf, "", size=12.5, font=f, first=True, space_after=0)
                add_run(p, f"{t['answer']}: ", size=12.5, color=T.GREEN, bold=True, font=f)
                add_run(p, L(ex["answer"], lang), size=12.5, color=T.DARK, font=f)
                d.click(s, *parts, tf._parent)
            d.footer(s)

    # ---------------------------------------------------------------- mistakes
    s = d.blank()
    slide_map["sections"]["mistakes"] = d.n
    d.header(s, t["mistakes"], t["mistakes"], accent=T.RED)
    d.bullets(s, 0.6, 1.4, 12.1, 4.9, ch["mistakes"][lang], size=14, bullet="×", gap=10)
    d.footer(s)

    # ---------------------------------------------------------------- examiner alert
    pitfalls = [(lw["id"], L(lw["title"], lang), L(lw["pitfall"], lang))
                for lw in (ch.get("laws") or []) if lw.get("pitfall")][:4]
    s = d.blank()
    slide_map["sections"]["examiner"] = d.n
    d.header(s, t["examiner"], t["examiner"], accent=T.RED)
    d.card(s, 0.6, 1.3, 6.0, 4.55, fill=T.RED_LIGHT, line=T.RED, bar=T.RED)
    tf = textbox(s, 0.85, 1.42, 5.5, 0.3)
    write(tf, t["examiner_how"], size=11, color=T.RED, bold=True, font=f, first=True,
          space_after=0)
    d.bullets(s, 0.85, 1.8, 5.5, 3.9, ch["mistakes"][lang][:5], size=12.5, bullet="×", gap=9)
    d.card(s, 6.8, 1.3, 5.95, 4.55, fill=T.LIGHT, line=T.LINE, bar=T.AMBER)
    tf = textbox(s, 7.05, 1.42, 5.45, 0.3)
    write(tf, t["examiner_law"], size=11, color=T.AMBER, bold=True, font=f, first=True,
          space_after=0)
    tf = textbox(s, 7.05, 1.8, 5.45, 3.9)
    if pitfalls:
        for i, (lid, ltitle, pit) in enumerate(pitfalls):
            write(tf, f"{lid} · {ltitle}", size=10, color=T.AMBER, bold=True, font=f,
                  first=(i == 0), space_after=2)
            write(tf, pit, size=11.5, color=T.DARK, font=f, space_after=8)
    else:
        write(tf, t["examiner_note"], size=11.5, color=T.GRAY, font=f, first=True)
    tf = textbox(s, 0.6, 5.98, 12.15, 0.9)
    write(tf, t["examiner_note"], size=10, color=T.GRAY, italic=True, font=f, first=True)
    d.footer(s)

    # ---------------------------------------------------------------- concept check
    s = d.blank()
    slide_map["sections"]["concept_check"] = d.n
    d.header(s, t["check_q"], t["check_q"], accent=T.AMBER)
    tf = textbox(s, 0.6, 1.3, 12.1, 5.0)
    for i, q in enumerate(ch["concept_check"], 1):
        write(tf, L(q["q"], lang), size=15, color=T.DARK, font=f, first=(i == 1),
              space_after=14, bullet=f"{i}.")
    tf = textbox(s, 0.6, 6.35, 12.1, 0.4)
    write(tf, ("উত্তর পরের স্লাইডে — নিজে চেষ্টা করে মিলিয়ে নাও।" if lang == "bn"
               else "Answers are on the next slide — try first, then check."),
          size=10.5, color=T.GRAY, italic=True, font=f, first=True)
    d.footer(s)

    s = d.blank()
    d.header(s, t["answers"], t["answers"], accent=T.GREEN)
    rows = [[("প্রশ্ন" if lang == "bn" else "Question"), ("উত্তর" if lang == "bn" else "Answer")]]
    for q in ch["concept_check"]:
        rows.append([L(q["q"], lang), L(q["a"], lang)])
    d.table(s, 0.6, 1.4, 12.1, rows, [6.4, 5.7], size=11.5, row_h=0.62)
    d.footer(s)

    # ---------------------------------------------------------------- exercise
    s = d.blank()
    slide_map["sections"]["exercise"] = d.n
    d.header(s, t["exercise"], t["exercise"])
    d.card(s, 0.6, 1.4, 12.15, 2.1, fill=T.LIGHT, line=T.LINE, bar=T.TEAL)
    tf = textbox(s, 0.85, 1.55, 11.6, 1.8)
    write(tf, ch["exercises"][lang], size=13.5, color=T.DARK, font=f, first=True)
    tf = textbox(s, 0.6, 3.7, 12.1, 2.6)
    write(tf, ("কীভাবে অনুশীলন করবে" if lang == "bn" else "How to practise"), size=11,
          color=T.TEAL, bold=True, font=f, first=True)
    tips = (["প্রথমে পাঠ্যপুস্তকের কাজ ও উদাহরণ নিজে সমাধান করো।",
             "এরপর অনুশীলনীর সৃজনশীল প্রশ্ন ধাপে ধাপে লেখো।",
             "প্রতিটি ধাপে কোন ধারণা ব্যবহার করছ তা পাশে লেখো।",
             "উত্তর মিলিয়ে ভুলের ধরন চিহ্নিত করো, শুধু দাগ দিও না।"]
            if lang == "bn" else
            ["Solve the textbook activities and worked examples yourself first.",
             "Then write out the creative questions from the exercise step by step.",
             "Note beside each step which concept you are using.",
             "Mark the type of each mistake, not just right or wrong."])
    for i, tip in enumerate(tips, 1):
        write(tf, tip, size=12.5, color=T.DARK, font=f, space_after=5, bullet=f"{i}.")
    d.footer(s)

    # ---------------------------------------------------------------- questions
    for q in ch["questions"]:
        sol = q["solution"]
        src = q["source"]
        if src.get("type") == "board":
            badge = t["board_q"]
        elif src.get("verified"):
            badge = t["verified"]
        else:
            badge = t["pattern"]

        s = d.blank()
        slide_map["questions"].setdefault(q["id"], {})["question"] = d.n
        d.header(s, t["practice"], f"{q['id']}")
        y = 1.3
        chip = rect(s, 0.6, y, 1.5, 0.3, fill=T.AMBER_LIGHT, line=T.AMBER, line_w=0.75,
                    shape=1, radius=0.3)
        ctf = chip.text_frame
        ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(ctf, f"{t['marks']}: {q['marks']}", size=9, color=T.AMBER, bold=True, font=f,
              align=PP_ALIGN.CENTER, first=True, space_after=0)
        chip2 = rect(s, 2.2, y, 2.5, 0.3, fill=T.TEAL_LIGHT, line=T.TEAL, line_w=0.75,
                     shape=1, radius=0.3)
        ctf = chip2.text_frame
        ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(ctf, badge, size=9, color=T.TEAL, bold=True, font=f, align=PP_ALIGN.CENTER,
              first=True, space_after=0)
        tf = textbox(s, 4.85, y + 0.02, 6.4, 0.3)
        write(tf, L(src["ref"], lang), size=9.5, color=T.GRAY, font=f, first=True,
              space_after=0)
        d.card(s, 0.6, 1.78, 12.15, 2.6, fill=T.WHITE, line=T.LINE, bar=T.NAVY)
        tf = textbox(s, 0.85, 1.92, 11.6, 2.32, anchor=MSO_ANCHOR.MIDDLE)
        write(tf, L(q["text"], lang), size=18, color=T.NAVY, bold=True, font=f, first=True)
        tf = textbox(s, 0.6, 4.6, 8.0, 1.5)
        write(tf, ("সম্পর্কিত ধারণা" if lang == "bn" else "Concepts involved"), size=10.5,
              color=T.TEAL, bold=True, font=f, first=True)
        for cid in q["concept_ids"]:
            c = next((x for x in ch["concepts"] if x["id"] == cid), None)
            if c:
                write(tf, f"{cid} — {L(c['title'], lang)}", size=11.5, color=T.DARK, font=f,
                      bullet="•", space_after=3)
        tf = textbox(s, 8.9, 4.6, 3.85, 1.2)
        write(tf, ("আগে নিজে চেষ্টা করো — তারপর সমাধান দেখো।" if lang == "bn"
                   else "Try it yourself first — then open the solution."),
              size=10.5, color=T.GRAY, italic=True, font=f, first=True)
        qbtn = d.button(s, 8.9, 5.85, 3.85, 0.55,
                        ("সমাধান দেখুন →" if lang == "bn" else "Open the solution →"),
                        fill=T.TEAL, size=12)
        d.footer(s)

        # main solution — part 1 (given / required / concept / formula)
        s1 = d.blank()
        slide_map["questions"][q["id"]]["solution"] = d.n
        d.link_to(qbtn, d.n - 1)
        d.header(s1, f"{t['solution']} · {q['id']}", t["given"])
        y = 1.3
        for key, label, fill, bar in (("given", t["given"], T.LIGHT, T.NAVY),
                                      ("required", t["required"], T.LIGHT, T.TEAL)):
            d.card(s1, 0.6, y, 12.15, 0.95, fill=fill, line=T.LINE, bar=bar)
            tf = textbox(s1, 0.85, y + 0.08, 11.6, 0.3)
            write(tf, label, size=10, color=bar, bold=True, font=f, first=True, space_after=0)
            tf = textbox(s1, 0.85, y + 0.36, 11.6, 0.55)
            write(tf, L(sol[key], lang), size=12.5, color=T.DARK, font=f, first=True)
            y += 1.1
        d.card(s1, 0.6, y, 12.15, 0.95, fill=T.TEAL_LIGHT, line=T.TEAL, bar=T.TEAL)
        tf = textbox(s1, 0.85, y + 0.08, 11.6, 0.3)
        write(tf, t["concept"], size=10, color=T.TEAL, bold=True, font=f, first=True,
              space_after=0)
        tf = textbox(s1, 0.85, y + 0.34, 11.6, 0.58)
        write(tf, L(sol["concept"], lang), size=12, color=T.DARK, font=f, first=True)
        y += 1.1
        d.card(s1, 0.6, y, 12.15, 0.85, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
        tf = textbox(s1, 0.85, y + 0.08, 11.6, 0.3)
        write(tf, t["formula"], size=10, color=T.AMBER, bold=True, font=f, first=True,
              space_after=0)
        tf = textbox(s1, 0.85, y + 0.34, 11.6, 0.5)
        write(tf, L(sol["formula"], lang), size=12.5, color=T.NAVY, bold=True, font=f,
              first=True)
        d.footer(s1)

        # main solution — part 2 (steps / answer / check)
        s2 = d.blank()
        slide_map["questions"][q["id"]]["solution_steps"] = d.n
        d.header(s2, f"{t['solution']} · {q['id']}", t["steps"], accent=T.GREEN)
        steps = sol["steps"][lang]
        parts = d.card_group(s2, 0.6, 1.3, 12.15, 1.6, fill=T.WHITE, line=T.LINE, bar=T.TEAL)
        rows, h_steps = d.step_rows(s2, 0.85, 1.44, 11.6, steps, size=13.5, gap=0.10,
                                    max_h=3.45)
        for part in parts:
            part.height = Inches(h_steps + 0.28)
        for row in rows:
            d.click(s2, row)
        y_ans = 1.3 + h_steps + 0.28 + 0.14
        parts = d.card_group(s2, 0.6, y_ans, 12.15, 0.7, fill=T.GREEN_LIGHT, line=T.GREEN,
                             bar=T.GREEN)
        tf = textbox(s2, 0.85, y_ans + 0.08, 7.8 if q.get("alt") else 11.6, 0.55)
        p = write(tf, "", size=13, font=f, first=True, space_after=0)
        add_run(p, f"{t['answer']}: ", size=13, color=T.GREEN, bold=True, font=f)
        add_run(p, L(sol["answer"], lang), size=13, color=T.DARK, bold=True, font=f)
        d.click(s2, *parts, tf._parent)
        if sol.get("check"):
            y_chk = y_ans + 0.82
            parts = d.card_group(s2, 0.6, y_chk, 12.15, 0.75, fill=T.LIGHT, line=T.LINE,
                                 bar=T.NAVY)
            tf = textbox(s2, 0.85, y_chk + 0.08, 11.6, 0.6)
            p = write(tf, "", size=11.5, font=f, first=True, space_after=0)
            add_run(p, f"{t['check']}: ", size=11.5, color=T.NAVY, bold=True, font=f)
            add_run(p, L(sol["check"], lang), size=11.5, color=T.GRAY, font=f)
            d.click(s2, *parts, tf._parent)
        d.footer(s2)

        # alternative solutions on their own slides (real navigation, not decoration)
        if q.get("alt"):
            first_alt = None
            for ai, alt in enumerate(q["alt"], 1):
                sa = d.blank()
                slide_map["questions"][q["id"]].setdefault("alt", []).append(d.n)
                if first_alt is None:
                    first_alt = d.n - 1
                d.header(sa, f"{t['alt']} {ai}/{len(q['alt'])} · {q['id']}",
                         L(alt["title"], lang), accent=T.AMBER)
                steps_a = alt["steps"][lang]
                parts = d.card_group(sa, 0.6, 1.3, 12.15, 1.6, fill=T.WHITE, line=T.LINE,
                                     bar=T.AMBER)
                rows, h_a = d.step_rows(sa, 0.85, 1.44, 11.6, steps_a, size=13.5,
                                        gap=0.10, max_h=3.6)
                for part in parts:
                    part.height = Inches(h_a + 0.28)
                for row in rows:
                    d.click(sa, row)
                ya = 1.3 + h_a + 0.28 + 0.14
                parts = d.card_group(sa, 0.6, ya, 12.15, 0.65, fill=T.GREEN_LIGHT, line=T.GREEN,
                                     bar=T.GREEN)
                tf = textbox(sa, 0.85, ya + 0.08, 11.6, 0.5)
                p = write(tf, "", size=12.5, font=f, first=True, space_after=0)
                add_run(p, f"{t['answer']}: ", size=12.5, color=T.GREEN, bold=True, font=f)
                add_run(p, L(alt["answer"], lang), size=12.5, color=T.DARK, bold=True, font=f)
                d.click(sa, *parts, tf._parent)
                back = d.button(sa, 0.6, ya + 0.8, 3.4, 0.45, t["alt_hide"], fill=T.NAVY,
                                size=11)
                d.link_to(back, slide_map["questions"][q["id"]]["solution_steps"])
                d.footer(sa)
            show = d.button(s2, 8.75, y_ans + 0.05, 3.9, 0.52, t["alt_show"], fill=T.AMBER,
                            size=11)
            d.link_to(show, first_alt)

    # ---------------------------------------------------------------- question analysis
    qtypes = {
        "board": ({"bn": "বোর্ড প্রশ্ন (যাচাইকৃত)", "en": "Board question (verified)"}),
        "board_pattern": ({"bn": "বোর্ড-ধাঁচ অনুশীলন", "en": "Board-pattern practice"}),
        "model_question": ({"bn": "মডেল প্রশ্ন", "en": "Model question"}),
        "textbook_activity": ({"bn": "পাঠ্যপুস্তকের কাজ", "en": "Textbook activity"}),
        "textbook_example": ({"bn": "পাঠ্যপুস্তকের উদাহরণ", "en": "Textbook example"}),
        "textbook_example_variant": ({"bn": "উদাহরণের অনুসরণে", "en": "Example variant"}),
        "textbook_exercise": ({"bn": "অনুশীলনীর প্রশ্ন", "en": "Textbook exercise"}),
        "textbook_theorem": ({"bn": "উপপাদ্যভিত্তিক", "en": "Theorem-based"}),
        "textbook": ({"bn": "পাঠ্যপুস্তকভিত্তিক", "en": "Textbook-sourced"}),
        "supplementary": ({"bn": "সম্পূরক", "en": "Supplementary"}),
    }
    counts, marks_count = {}, {}
    board_items = []
    for q in ch["questions"]:
        stype = q["source"].get("type")
        counts[stype] = counts.get(stype, 0) + 1
        marks_count[str(q["marks"])] = marks_count.get(str(q["marks"]), 0) + 1
        if stype == "board":
            ssrc = q["source"]
            board_items.append(f"{q['id']} · {ssrc.get('board', '')} {ssrc.get('year', '')}"
                               f" · {q['marks']}")
    s = d.blank()
    slide_map["sections"]["analysis"] = d.n
    d.header(s, t["analysis"], t["analysis"], accent=T.NAVY)
    rows = [[t["q_type"], t["q_count"]]]
    for stype, cnt in sorted(counts.items(), key=lambda kv: -kv[1]):
        rows.append([L(qtypes.get(stype, {"bn": stype, "en": stype}), lang), str(cnt)])
    rows.append([("মোট" if lang == "bn" else "Total"), str(len(ch["questions"]))])
    d.table(s, 0.55, 1.3, 6.1, rows, [4.6, 1.5], size=11.5,
            row_h=min(0.5, 4.3 / max(len(rows), 1)))
    d.card(s, 6.95, 1.3, 5.85, 1.25, fill=T.TEAL_LIGHT, line=T.TEAL, bar=T.TEAL)
    tf = textbox(s, 7.15, 1.4, 5.45, 0.3)
    write(tf, t["q_marks"], size=11, color=T.TEAL, bold=True, font=f, first=True, space_after=0)
    marks_rows = " · ".join(f"{k} {t['marks'].lower() if lang == 'en' else 'নম্বর'}: {v}"
                            for k, v in sorted(marks_count.items(), key=lambda kv: kv[0]))
    tf = textbox(s, 7.15, 1.72, 5.45, 0.7)
    write(tf, marks_rows, size=12, color=T.DARK, font=f, first=True)
    d.card(s, 6.95, 2.75, 5.85, 3.85, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
    tf = textbox(s, 7.15, 2.87, 5.45, 0.3)
    write(tf, t["q_board"], size=11, color=T.AMBER, bold=True, font=f, first=True,
          space_after=0)
    tf = textbox(s, 7.15, 3.22, 5.45, 3.2)
    if board_items:
        for i, item in enumerate(board_items[:6]):
            write(tf, item, size=11, color=T.DARK, font=f, first=(i == 0), space_after=4,
                  bullet="•")
    else:
        write(tf, t["q_noboard"], size=11, color=T.DARK, font=f, first=True)
    d.footer(s)

    # ---------------------------------------------------------------- summary
    s = d.blank()
    slide_map["sections"]["summary"] = d.n
    d.header(s, t["summary"], t["summary"], accent=T.TEAL)
    items = ch["summary"][lang]
    half = math.ceil(len(items) / 2)
    d.bullets(s, 0.6, 1.4, 6.0, 4.9, items[:half], size=13.5, bullet="•", gap=10)
    d.bullets(s, 6.9, 1.4, 6.0, 4.9, items[half:], size=13.5, bullet="•", gap=10)
    d.footer(s)

    # ---------------------------------------------------------------- assessment
    s = d.blank()
    slide_map["sections"]["assessment"] = d.n
    d.header(s, t["assessment"], t["assessment"], accent=T.AMBER)
    tf = textbox(s, 0.6, 1.3, 12.1, 5.2)
    if lang == "bn":
        qs = ["১. বাস্তব সংখ্যার শ্রেণিবিন্যাস চিত্র এঁকে মূলদ ও অমূলদের অবস্থান দেখাও। (৩)",
              "২. 0.3̇6̇ কে সাধারণ ভগ্নাংশে প্রকাশ করো। (২)",
              "৩. প্রমাণ কর: √5 অমূলদ। (৪)",
              "৪. 2.1̇7̇ এর মান ভগ্নাংশে লেখো এবং যাচাই করো। (৩)",
              "৫. দুইটি ক্রমিক স্বাভাবিক সংখ্যার গুণফলের সাথে 1 যোগ করলে পূর্ণবর্গ হয় — সত্য/মিথ্যা যাচাই করো। (২)"]
    else:
        qs = ["1. Draw the classification tree of real numbers and mark where rational and irrational numbers sit. (3)",
              "2. Express 0.3̇6̇ as a common fraction. (2)",
              "3. Prove that √5 is irrational. (4)",
              "4. Write 2.1̇7̇ as a fraction and verify it. (3)",
              "5. The product of two consecutive natural numbers increased by 1 is a perfect square — test whether this is true. (2)"]
    for i, q in enumerate(qs):
        write(tf, q, size=14, color=T.DARK, font=f, first=(i == 0), space_after=14)
    d.footer(s)

    # ---------------------------------------------------------------- references
    s = d.blank()
    slide_map["sections"]["references"] = d.n
    d.header(s, t["refs"], t["refs"], accent=T.TEAL)
    d.card(s, 0.6, 1.3, 7.4, 2.6, fill=T.LIGHT, line=T.LINE, bar=T.TEAL)
    tf = textbox(s, 0.85, 1.42, 7.0, 2.4)
    write(tf, ("পাঠ্যপুস্তক" if lang == "bn" else "Textbook"), size=11, color=T.TEAL,
          bold=True, font=f, first=True)
    for line_txt in (
            (["এনসিটিবি, সাধারণ গণিত, নবম–দশম শ্রেণি (২০২৫ পুনর্মুদ্রণ)।",
              f"এই অধ্যায়ের পৃষ্ঠা: {ch['book_pages'][0]}–{ch['book_pages'][1]}।",
              "এই ডেকে ব্যবহৃত পৃষ্ঠা: " + ", ".join(str(p) for p in ch["pages_inspected"]) + "।",
              "প্রতিটি ধারণা-স্লাইডে পৃষ্ঠা নম্বর দেওয়া আছে।"]
             if lang == "bn" else
             ["NCTB, General Mathematics, Class 9–10 (2025 reprint).",
              f"Chapter pages: {ch['book_pages'][0]}–{ch['book_pages'][1]}.",
              "Pages used in this deck: " + ", ".join(str(p) for p in ch["pages_inspected"]) + ".",
              "Every concept slide carries its textbook page number."])):
        write(tf, line_txt, size=11, color=T.DARK, font=f, bullet="•", space_after=3)
    d.card(s, 7.95, 1.3, 4.8, 2.6, fill=T.AMBER_LIGHT, line=T.AMBER, bar=T.AMBER)
    tf = textbox(s, 8.2, 1.42, 4.4, 2.4)
    write(tf, ("প্রশ্নের ধরন" if lang == "bn" else "Question provenance"), size=11,
          color=T.AMBER, bold=True, font=f, first=True)
    for line_txt in (
            (["“যাচাইকৃত” = পাঠ্যপুস্তকের কাজ/উদাহরণ থেকে নেওয়া।",
              "“বোর্ড-ধাঁচ” = এসএসসি বোর্ডের প্রশ্নধরনে তৈরি অনুশীলন, মূল বোর্ড প্রশ্ন নয়।",
              "বোর্ড প্রশ্নের বছর/বোর্ড উল্লেখ করা হয়নি কারণ তা যাচাই করা যায়নি।"]
             if lang == "bn" else
             ["“verified” = taken from a textbook activity or worked example.",
              "“board pattern” = practice written in SSC board question style, not an actual past paper item.",
              "Board/year attribution is omitted because it could not be verified."])):
        write(tf, line_txt, size=10.5, color=T.DARK, font=f, bullet="•", space_after=3)
    tf = textbox(s, 0.6, 4.2, 12.1, 2.2)
    write(tf, ("অফিসিয়াল বই ডাউনলোড" if lang == "bn" else "Official book downloads"), size=11,
          color=T.TEAL, bold=True, font=f, first=True)
    links = ["NCTB Class 9–10 General Mathematics (Bangla) — https://drive.egovcloud.gov.bd/index.php/s/HwrCrAtDhb9K484/download",
             "NCTB Class 9–10 Mathematics (English) — https://drive.egovcloud.gov.bd/index.php/s/xRY6S1rHN20EoMR/download",
             "NCTB textbook catalogue — https://nctb.gov.bd/pages/static-pages/695b99afc4774958d7b70612"]
    for lk in links:
        write(tf, lk, size=10, color=T.GRAY, font=f, bullet="→", space_after=3)
    d.footer(s)

    return d, slide_map
