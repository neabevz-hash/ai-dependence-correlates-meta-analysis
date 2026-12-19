"""Shared helpers of the extraction scripts: records of every search run, and the reports R1 judged eligible.

Records come from the main search run and from the citation search (search/runs/*-citations/,
if any); their IDs must not overlap. Template: papers/misophonia-prevalence/extraction/common.py. Eligible reports: fulltext/decisions/ft_R1.csv (main run) and, once R1 has
decided the citation-search reports, fulltext/decisions/ft_R1_chase.csv; for the Psychiatry Research revision also the
decision files of the reports retrieved again and of the update search (ft_R1_revision, _update, _update2, _reviewer3, _replies).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

PAPER = Path(__file__).resolve().parent.parent
DECISIONS = PAPER / "fulltext" / "decisions"


def load_records(run: str) -> dict[str, dict]:
    recs: dict[str, dict] = {}
    paths = [PAPER / "search" / "runs" / run / "records_unique.jsonl",
             *sorted((PAPER / "search" / "runs").glob("*-citations/records_unique.jsonl")),
             *sorted((PAPER / "search" / "runs").glob("*-update-new/records_unique.jsonl"))]   # update search, R7001... (D10)
    for p in paths:
        if not p.exists():
            continue
        for line in p.open(encoding="utf-8"):
            u = json.loads(line)
            recs.setdefault(u["rec_id"], u)
    return recs


def eligible_reports() -> list[str]:
    out = []
    # revision (D10, D12): reports retrieved again, update-search records, reviewer 3's works, author replies
    for name in ("ft_R1.csv", "ft_R1_chase.csv", "ft_R1_revision.csv", "ft_R1_update.csv", "ft_R1_update2.csv",
                 "ft_R1_reviewer3.csv", "ft_R1_replies.csv", "ft_R1_o1.csv", "ft_R1_o1b.csv", "ft_R1_chase_rev.csv"):
        p = DECISIONS / name
        if p.exists():
            out += [r["rec_id"] for r in csv.DictReader(p.open(encoding="utf-8-sig")) if r["decision"] == "eligible"]
    cons = PAPER / "revision" / "consensus" / "fulltext.csv"   # R1-R2-R3 consensus (D11)
    if cons.exists():
        final = {r["rec_id"]: r["consensus"] for r in csv.DictReader(cons.open(encoding="utf-8"))}
        out = [r for r in out if final.get(r, "in") == "in"] + [r for r, d in final.items() if d == "in" and r not in out]
    return out
