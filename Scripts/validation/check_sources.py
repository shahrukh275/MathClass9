"""Re-check every URL in Resources/Source-Register.csv and rewrite its status.

Run after touching the register: `python Scripts/validation/check_sources.py`.
A URL is VERIFIED only when the file itself downloads with a non-trivial body;
an HTML landing page whose content was not read stays PARTIALLY VERIFIED.
"""
import csv
import os
import subprocess
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REGISTER = os.path.join(ROOT, "Resources", "Source-Register.csv")
MIN_PDF_BYTES = 20000


def probe(url):
    # A range request proves the file really downloads without pulling 100 MB.
    try:
        out = subprocess.run(
            ["curl", "-sSL", "-o", "/dev/null", "--max-time", "45", "-r", "0-1048575",
             "-w", "%{http_code}|%{content_type}|%{size_download}", url],
            capture_output=True, text=True, timeout=60)
        code, ctype, size = (out.stdout.strip().split("|") + ["", "", ""])[:3]
        return code, ctype, int(size or 0), out.stderr.strip()[:80]
    except Exception as exc:  # noqa: BLE001 - report, never crash the audit
        return "000", "", 0, str(exc)[:80]


def classify(kind, code, ctype, size):
    if code not in ("200", "206"):
        return "UNREACHABLE"
    if kind == "pdf":
        return "VERIFIED" if ("pdf" in ctype and size > MIN_PDF_BYTES) else "PARTIALLY VERIFIED"
    if kind == "drive":
        return "PARTIALLY VERIFIED"
    return "PARTIALLY VERIFIED"


def main():
    with open(REGISTER, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    fields = list(rows[0].keys())
    today = date.today().isoformat()
    for row in rows:
        code, ctype, size, err = probe(row["url"])
        row["http_status"] = code
        row["content_type"] = ctype
        row["bytes"] = str(size)
        row["status"] = classify(row["kind"], code, ctype, size)
        row["checked_on"] = today
        row["evidence"] = err or f"HTTP {code} {ctype} {size} bytes"
        print(f"{row['id']:>2} {row['status']:<20} {row['url'][:72]}")
    with open(REGISTER, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
