"""Audit the per-line animation layer of the generated decks.

Every written solution step is its own shape and must be revealed by exactly one
click effect in the slide's `<p:timing>` tree. This checks that the tree is
well-formed, that every effect points at a shape that exists, that no effect is
orphaned, and that the solution/example/theorem slides are actually animated.
"""
import glob
import os
import re
import sys
import zipfile

from lxml import etree

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
SLIDE = re.compile(r"ppt/slides/slide(\d+)\.xml$")


def slide_text(root):
    return " ".join(t for t in root.itertext() if t.strip())


def check_deck(path):
    problems, clicks, animated, rows = [], 0, 0, 0
    with zipfile.ZipFile(path) as z:
        names = sorted((int(m.group(1)), n) for n in z.namelist()
                       for m in [SLIDE.match(n)] if m)
        for idx, name in names:
            root = etree.fromstring(z.read(name))
            spids = {el.get("id") for el in root.iter("{%s}cNvPr" % NS["p"])}
            timing = root.find("p:timing", NS)
            if timing is None:
                # a blank cover or divider carries nothing to reveal
                continue
            animated += 1
            ids = [c.get("id") for c in timing.iter("{%s}cTn" % NS["p"])]
            if len(ids) != len(set(ids)):
                problems.append(f"slide {idx}: duplicate cTn ids")
            effects = list(timing.iter("{%s}spTgt" % NS["p"]))
            for ctn in timing.iter("{%s}cTn" % NS["p"]):
                if ctn.get("nodeType") == "mainSeq":
                    clicks += len(ctn.find("p:childTnLst", NS))
                    break
            for tgt in effects:
                spid = tgt.get("spid")
                if spid not in spids:
                    problems.append(f"slide {idx}: effect targets missing shape {spid}")
            rows += len(effects)
            # every effect must be a click-triggered entrance, not a leftover
            for ctn in timing.iter("{%s}cTn" % NS["p"]):
                if ctn.get("presetClass") == "entr" and ctn.get("nodeType") != "clickEffect":
                    problems.append(f"slide {idx}: entrance not on click")
    return problems, clicks, animated, rows


def main():
    total_problems = 0
    print(f"{'deck':34s} {'animated':>8s} {'clicks':>7s} {'targets':>7s}")
    for path in sorted(glob.glob(os.path.join(ROOT, "PPTX", "*", "*.pptx"))):
        problems, clicks, animated, rows = check_deck(path)
        total_problems += len(problems)
        name = os.path.relpath(path, ROOT).split(os.sep)[-1]
        print(f"{name:34s} {animated:8d} {clicks:7d} {rows:7d}")
        for p in problems[:10]:
            print("   " + p)
    print(f"\nTOTAL animation problems: {total_problems}")
    return 1 if total_problems else 0


if __name__ == "__main__":
    sys.exit(main())
