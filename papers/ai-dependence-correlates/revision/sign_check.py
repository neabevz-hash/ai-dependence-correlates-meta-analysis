"""Check the sign of every extracted correlation against the report text (audit B2, 2026-12-18).

For each effect with a numeric value, the value is searched in the text of its report(s) with and without a minus sign
(hyphen, U+2212, en dash, or the control character some PDFs give for the minus). An effect is flagged when the text
shows the value only with the opposite sign. Writes revision/sign_check.csv and prints the flagged effects.
Run: .venv/Scripts/python.exe -I papers/ai-dependence-correlates/revision/sign_check.py
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
MINUS = r"(?:-|−|–|\x01|\u2010|\u2011|\u2012)"


def text_of(rid: str) -> str:
    for p in (PAPER / "fulltext" / "transcriptions" / f"{rid}.txt", PAPER / "fulltext" / "text" / f"{rid}.txt"):
        if p.exists():
            return p.read_text(encoding="utf-8", errors="replace")
    return ""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    samples = {r["sample_id"]: r for r in csv.DictReader((PAPER / "forms" / "samples.csv").open(encoding="utf-8-sig"))}
    out, flagged = [], []
    for e in csv.DictReader((PAPER / "forms" / "effects.csv").open(encoding="utf-8-sig")):
        v = e["value"].strip().replace("−", "-").replace(",", ".")
        m = re.fullmatch(r"(-?)\s*(0?\.\d+)", v)
        if not m or e["stat_type"] not in ("pearson", "spearman", "latent"):
            continue
        neg, body = m.group(1) == "-", m.group(2).lstrip("0")          # ".25"
        digits = re.escape(body[1:])
        pat_num = rf"(?<![\d.])0?\.{digits}(?!\d)"
        text = " ".join(text_of(r.strip()) for r in samples[e["sample_id"]]["report_ids"].replace(",", ";").split(";"))
        if not text:
            continue
        with_minus = len(re.findall(rf"{MINUS}\s?{pat_num}", text))
        total = len(re.findall(pat_num, text))
        without = total - with_minus
        status = ("only negative in text" if with_minus and not without else
                  "only positive in text" if without and not with_minus else
                  "both" if total else "not found")
        bad = (not neg and status == "only negative in text") or (neg and status == "only positive in text")
        row = {"effect_id": e["effect_id"], "sample_id": e["sample_id"], "value": e["value"], "status": status, "flag": bad}
        out.append(row)
        if bad:
            flagged.append(row)
    with (HERE / "sign_check.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    from collections import Counter
    print("checked", len(out), Counter(r["status"] for r in out), "flagged", len(flagged))
    for r in flagged:
        print(r)


if __name__ == "__main__":
    main()
