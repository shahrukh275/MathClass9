"""Export every deck's text as a machine-readable corpus plus lexical and
symbolic indexes.

The decks declare in their front matter that their lexical and symbolic
content is machine-readable; this script is what makes that true. It reads the
generated PPTX files (not the source JSON) so the corpus provably matches what
is actually shipped.
"""
import hashlib
import json
import os
import re
import sys
import unicodedata

from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "Data", "corpus")

BN_DIGITS = "০১২৩৪৫৬৭৮৯"
LATIN = str.maketrans(BN_DIGITS, "0123456789")
MATH_RE = re.compile(r"[=+\-−×÷·±√∛∑≤≥≠<>^²³⁴⁵⁶⁷⁸⁹ⁿᵐ∪∩⊆⊂∅∈∉⟹→′∫π°∠△]")


def norm(s):
    return unicodedata.normalize("NFC", s.translate(LATIN)).strip()


def slide_text(slide):
    parts = []
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            parts.append(sh.text_frame.text.strip())
        elif getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                cells = [c.text.strip() for c in row.cells if c.text.strip()]
                if cells:
                    parts.append(" | ".join(cells))
    return parts


def tokens(text):
    """Latin words, Bangla words and standalone numbers, lower-cased."""
    return [t for t in re.split(r"[^0-9A-Za-z\u0980-\u09FF]+", norm(text).lower()) if len(t) > 1]


def main():
    os.makedirs(OUT, exist_ok=True)
    records, lex, sym = [], {}, {}
    deck_manifest = []

    for lang in ("Bangla", "English"):
        folder = os.path.join(ROOT, "PPTX", lang)
        if not os.path.isdir(folder):
            continue
        for fn in sorted(os.listdir(folder)):
            if not fn.endswith(".pptx"):
                continue
            path = os.path.join(folder, fn)
            chapter = int(re.search(r"Chapter-(\d+)", fn).group(1))
            prs = Presentation(path)
            with open(path, "rb") as fh:
                digest = hashlib.sha256(fh.read()).hexdigest()
            slide_ids = []
            for idx, slide in enumerate(prs.slides, 1):
                parts = slide_text(slide)
                if not parts:
                    continue
                body = "\n".join(parts)
                sid = f"CH{chapter:02d}-{lang[:2].upper()}-S{idx:03d}"
                slide_ids.append(sid)
                heading = parts[0] if parts else ""
                rec = {
                    "slide_id": sid,
                    "chapter": chapter,
                    "language": "bn" if lang == "Bangla" else "en",
                    "deck": fn,
                    "slide": idx,
                    "heading": norm(heading),
                    "text": norm(body),
                    "math_tokens": sorted(set(MATH_RE.findall(body))),
                }
                records.append(rec)
                for tok in set(tokens(body)):
                    lex.setdefault(tok, []).append(sid)
                for ch in rec["math_tokens"]:
                    sym.setdefault(ch, []).append(sid)
            deck_manifest.append({
                "file": f"{lang}/{fn}", "chapter": chapter, "language": lang,
                "slides": len(prs.slides), "text_slides": len(slide_ids),
                "sha256": digest, "bytes": os.path.getsize(path),
            })

    with open(os.path.join(OUT, "corpus.jsonl"), "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def dump_index(name, table, keep):
        trimmed = {k: sorted(set(v)) for k, v in table.items() if len(v) >= keep}
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            json.dump(trimmed, fh, ensure_ascii=False, indent=0, sort_keys=True)
        return len(trimmed)

    nlex = dump_index("lexical_index.json", lex, 1)
    nsym = dump_index("symbolic_index.json", sym, 1)

    manifest = {
        "generated_from": "generated PPTX files (not source JSON)",
        "decks": deck_manifest,
        "slides_indexed": len(records),
        "lexical_terms": nlex,
        "symbols": nsym,
        "files": ["corpus.jsonl", "lexical_index.json", "symbolic_index.json"],
        "schema": {
            "corpus.jsonl": "one JSON object per text-bearing slide: slide_id, chapter, "
                            "language, deck, slide, heading, text, math_tokens",
            "lexical_index.json": "term -> [slide_id]; Bengali digits normalised to ASCII",
            "symbolic_index.json": "math symbol -> [slide_id]",
        },
    }
    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1)

    print(f"slides indexed: {len(records)}  terms: {nlex}  symbols: {nsym}")
    print(f"decks: {len(deck_manifest)}")


if __name__ == "__main__":
    sys.exit(main())
