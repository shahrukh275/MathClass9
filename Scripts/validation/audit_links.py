"""Audit hyperlinks by reading the OOXML directly.

python-pptx exposes run-level hyperlinks only, but internal jumps live on
`a:hlinkClick` with action `ppaction://hlinksldjump`. This walks the raw parts,
so it reports what PowerPoint will actually see: internal slide jumps, external
targets, and whether every target resolves.
"""
import glob
import os
import posixpath
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
HLINK = re.compile(r"<a:hlinkClick\b[^>]*>")
ACTION = re.compile(r'action="ppaction://hlinksldjump"')


def audit(path):
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    internal = external = empty = 0
    broken = []
    for part in sorted(n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)):
        xml = z.read(part).decode("utf-8")
        rels_name = part.replace("slides/", "slides/_rels/") + ".rels"
        rels = {}
        if rels_name in names:
            for m in re.finditer(r'<Relationship\b[^>]*>', z.read(rels_name).decode("utf-8")):
                tag = m.group(0)
                rid = re.search(r'Id="([^"]+)"', tag).group(1)
                target = re.search(r'Target="([^"]+)"', tag).group(1)
                mode = re.search(r'TargetMode="([^"]+)"', tag)
                rels[rid] = (target, mode.group(1) if mode else "Internal")
        for tag in HLINK.findall(xml):
            rid = re.search(r'r:id="([^"]+)"', tag)
            if not rid:
                empty += 1
                continue
            target, mode = rels.get(rid.group(1), (None, "Internal"))
            if target is None:
                broken.append(f"{part}: unmapped r:id {rid.group(1)}")
                continue
            if ACTION.search(tag):
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(part), target))
                if resolved not in names:
                    broken.append(f"{part}: missing slide part {resolved}")
                internal += 1
            else:
                if mode == "External":
                    external += 1
                    if target.startswith("../"):
                        on_disk = os.path.normpath(os.path.join(os.path.dirname(path), target))
                        if not os.path.exists(on_disk):
                            broken.append(f"{part}: missing external target {target}")
    return internal, external, empty, broken


def main():
    tot_i = tot_e = tot_0 = 0
    problems = []
    for path in sorted(glob.glob(os.path.join(ROOT, "PPTX", "*", "*.pptx"))):
        i, e, z, broken = audit(path)
        tot_i += i
        tot_e += e
        tot_0 += z
        problems += broken
        print(f"{os.path.basename(path):30s} internal={i:4d} external={e:3d} broken={len(broken)}")
    print(f"TOTAL internal={tot_i} external={tot_e} hyperlinks without r:id={tot_0} "
          f"broken={len(problems)}")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
