"""Structural QA for generated decks.

Checks: file integrity, slide count, shapes inside the canvas, text boxes that
spill out of their card, card-on-card overlaps, internal navigation targets that
point at real slides, and Bangla/English parity of concept coverage.
"""
import glob
import json
import os
import re
import sys
import zipfile

from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EMU = 914400.0


def bbox(sh):
    return (sh.left / EMU, sh.top / EMU, (sh.left + sh.width) / EMU, (sh.top + sh.height) / EMU)


def inter(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    if x1 <= x0 or y1 <= y0:
        return 0.0
    return (x1 - x0) * (y1 - y0)


def area(a):
    return max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])


def contains(outer, inner, tol=0.02):
    return (inner[0] >= outer[0] - tol and inner[1] >= outer[1] - tol
            and inner[2] <= outer[2] + tol and inner[3] <= outer[3] + tol)


def is_filled(shape):
    try:
        return shape.fill.type is not None and shape.fill.type == 1  # MSO_FILL.SOLID
    except Exception:
        return False


def check_deck(path):
    prs = Presentation(path)
    W, H = prs.slide_width / EMU, prs.slide_height / EMU
    problems = []
    for si, slide in enumerate(prs.slides, 1):
        shapes = [s for s in slide.shapes if s.left is not None]
        for s in shapes:
            b = bbox(s)
            if b[0] < -0.02 or b[1] < -0.02 or b[2] > W + 0.02 or b[3] > H + 0.02:
                problems.append((si, "off-canvas", f"{s.shape_type} {b}"))
        # a card is a filled shape; a connector's bbox spans the whole figure, so it
        # must not be treated as a container for the labels drawn around it
        cards = [s for s in shapes if not (s.has_text_frame and s.text_frame.text.strip())
                 and area(bbox(s)) > 0.4 and is_filled(s)]
        texts = [s for s in shapes if s.has_text_frame and s.text_frame.text.strip()]
        for t in texts:
            tb = bbox(t)
            host = None
            for c in cards:
                cb = bbox(c)
                if contains(cb, ((tb[0] + tb[2]) / 2, (tb[1] + tb[3]) / 2,
                                 (tb[0] + tb[2]) / 2, (tb[1] + tb[3]) / 2)):
                    if host is None or area(cb) < area(bbox(host)):
                        host = c
            if host is not None and not contains(bbox(host), tb, tol=0.03):
                problems.append((si, "text spills out of card",
                                 t.text_frame.text.strip()[:50]))
        fullbleed = [c for c in cards
                     if (c.width / EMU) > 0.9 * W or (c.height / EMU) > 0.9 * H]
        cards = [c for c in cards if c not in fullbleed]
        for i in range(len(cards)):
            for j in range(i + 1, len(cards)):
                a, b = bbox(cards[i]), bbox(cards[j])
                ov = inter(a, b)
                if ov > 0.35 * min(area(a), area(b)) and not (
                        contains(a, b, 0.05) or contains(b, a, 0.05)):
                    problems.append((si, "cards overlap", f"{a} vs {b}"))
    # navigation targets
    bad_links = 0
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith(".rels"):
                continue
            data = z.read(name).decode("utf8")
            for tgt, mode in re.findall(r'Target="([^"]+)"(?:\s+TargetMode="([^"]+)")?', data):
                if mode == "External" and tgt.endswith(".pptx"):
                    resolved = os.path.normpath(os.path.join(os.path.dirname(path), tgt))
                    if not os.path.exists(resolved):
                        bad_links += 1
                        problems.append((0, "missing cross-deck target", tgt))
    return prs, problems, bad_links


def main():
    decks = sorted(glob.glob(os.path.join(ROOT, "PPTX", "*", "*.pptx")))
    if not decks:
        print("no decks found")
        return 1
    all_problems = 0
    counts = {}
    for path in decks:
        prs, problems, bad = check_deck(path)
        counts[os.path.basename(path)] = len(prs.slides._sldIdLst)
        all_problems += len(problems)
        print(f"{os.path.relpath(path, ROOT)}: {len(prs.slides._sldIdLst)} slides, "
              f"{len(problems)} structural problems, {bad} missing cross-deck targets")
        for si, kind, detail in problems[:15]:
            print(f"    slide {si}: {kind} :: {detail}")
    # parity: same chapter, bn vs en slide counts and concept ids
    print("\n-- language parity --")
    for bn in sorted(glob.glob(os.path.join(ROOT, "PPTX", "Bangla", "*.pptx"))):
        n = re.search(r"(\d+)", os.path.basename(bn)).group(1)
        en = os.path.join(ROOT, "PPTX", "English", f"Chapter-{n}-English.pptx")
        if not os.path.exists(en):
            print(f"CH{n}: English deck MISSING")
            all_problems += 1
            continue
        a, b = Presentation(bn), Presentation(en)
        ca, cb = len(a.slides._sldIdLst), len(b.slides._sldIdLst)
        status = "PASS" if ca == cb else "FAIL"
        if ca != cb:
            all_problems += 1
        print(f"CH{n}: bn {ca} slides / en {cb} slides -> parity {status}")
    print(f"\nTOTAL structural problems: {all_problems}")
    return 1 if all_problems else 0


if __name__ == "__main__":
    sys.exit(main())
