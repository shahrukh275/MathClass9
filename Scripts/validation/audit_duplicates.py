"""Report duplicate or non-canonical deck files before committing."""
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CANON = re.compile(r"^Chapter-\d{2}-(Bangla|English)\.pptx$")


def main():
    seen = {}
    problems = []
    for folder in ("PPTX/Bangla", "PPTX/English"):
        d = os.path.join(ROOT, folder)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".pptx"):
                continue
            if not CANON.match(fn):
                problems.append(f"non-canonical name: {folder}/{fn}")
            with open(os.path.join(d, fn), "rb") as fh:
                h = hashlib.sha256(fh.read()).hexdigest()
            if h in seen:
                problems.append(f"identical content: {folder}/{fn} == {seen[h]}")
            else:
                seen[h] = f"{folder}/{fn}"
    print(f"decks checked: {len(seen)}  duplicates: {len([p for p in problems if 'identical' in p])}"
          f"  naming problems: {len([p for p in problems if 'non-canonical' in p])}")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
