"""Build Bangla and English chapter decks from Data/chapters/*.json.

Idempotent: re-running rewrites the same canonical files and never creates
suffixed copies.
"""
import argparse
import csv
import glob
import json
import os
import sys

from pptx import Presentation
from pptx.util import Emu, Inches

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "Scripts"))

from generation.chapter_builder import build_chapter  # noqa: E402
from lib import theme as T  # noqa: E402

DECK_NAME = {
    "bn": "Chapter-{n:02d}-Bangla.pptx",
    "en": "Chapter-{n:02d}-English.pptx",
}
OTHER = {"bn": "../English/" + DECK_NAME["en"], "en": "../Bangla/" + DECK_NAME["bn"]}


def new_presentation():
    prs = Presentation()
    prs.slide_width = Emu(int(T.SLIDE_W * 914400))
    prs.slide_height = Emu(int(T.SLIDE_H * 914400))
    return prs


def chapter_files():
    return sorted(glob.glob(os.path.join(ROOT, "Data", "chapters", "ch*.json")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", default="", help="comma separated chapter numbers")
    ap.add_argument("--langs", default="bn,en")
    args = ap.parse_args()
    wanted = {int(x) for x in args.chapters.split(",") if x.strip()} if args.chapters else None
    langs = [x for x in args.langs.split(",") if x]

    rows = []
    built = []
    for path in chapter_files():
        with open(path, encoding="utf-8") as fh:
            ch = json.load(fh)
        n = ch["chapter"]
        if wanted and n not in wanted:
            continue
        for lang in langs:
            prs = new_presentation()
            other = OTHER[lang].format(n=n)
            deck, smap = build_chapter(ch, lang, prs, other, total_chapters=17)
            deck.finalize()
            out = os.path.join(ROOT, "PPTX", "Bangla" if lang == "bn" else "English",
                               DECK_NAME[lang].format(n=n))
            prs.save(out)
            built.append((n, lang, out, len(prs.slides.__iter__.__self__._sldIdLst)))
            for c in ch["concepts"]:
                for idx in smap["concepts"].get(c["id"], []):
                    rows.append([f"CH{n:02d}", f"CH{n:02d}-CON{c['id'][-3:]}",
                                 c["kind"], c["page"],
                                 os.path.basename(out), idx, lang, "OK"])
            for q in ch["questions"]:
                for idx in [smap["questions"][q["id"]].get("question")]:
                    if idx:
                        rows.append([f"CH{n:02d}", q["id"], q["source"]["type"], "",
                                     os.path.basename(out), idx, lang, "OK"])
            print(f"built ch{n:02d} {lang}: {len(prs.slides._sldIdLst)} slides -> {os.path.relpath(out, ROOT)}")

    os.makedirs(os.path.join(ROOT, "Data"), exist_ok=True)
    with open(os.path.join(ROOT, "Data", "traceability.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["chapter", "item_id", "type", "textbook_page", "pptx_file", "slide_number",
                    "language", "status"])
        w.writerows(rows)
    print(f"traceability rows: {len(rows)}")


if __name__ == "__main__":
    main()
