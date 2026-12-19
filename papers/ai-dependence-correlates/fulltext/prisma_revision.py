"""PRISMA 2020 counts for the revised review (Psychiatry Research revision; D10, D11, D12).

One flow over both database searches (2026-10-16 and the update search of 2026-12-14) and one for other methods
(citation searching of the first round, D2, and the report a reviewer named). Uses R1's full-text decisions in
fulltext/decisions/ft_R1*.csv with the R1-R2-R3 consensus of revision/consensus/fulltext.csv on top; the two records
that went to full text under rule O1 (ft_R1_o1.csv) are counted as sought. Reports R1 linked to an included sample
(code -6, same sample) are reports of included studies, not exclusions. Studies and samples come from forms/.

Writes fulltext/prisma_counts_revision.json (same keys as prisma_counts.json plus the update-search fields).
Run: .venv/Scripts/python.exe -I papers/ai-dependence-correlates/fulltext/prisma_revision.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
FABRICATED = "suspected_fabricated_data"


def read(p: Path) -> list[dict]:
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    old = json.loads((HERE / "prisma_counts.json").read_text(encoding="utf-8"))
    upd = json.loads((PAPER / "search" / "runs" / "2026-12-14-update" / "dedup_report.json").read_text(encoding="utf-8"))
    new = json.loads((PAPER / "search" / "runs" / "2026-12-14-update" / "new_report.json").read_text(encoding="utf-8"))

    # title/abstract
    tf = read(PAPER / "screening" / "decisions" / "tiab_final.csv")
    orig_pass = {r["rec_id"] for r in tf if r["full_text"] == "True"}
    upd_dec: dict[str, str] = {}
    for name in ("verify_R1_2026-12-14-update.csv", "rescreen_R1_2026-12-14-update.csv"):
        for r in read(PAPER / "screening" / "decisions" / name):
            if r["decision"] in ("include", "unsure", "exclude"):
                b = "in" if r["decision"] != "exclude" else "out"
                upd_dec[r["rec_id"]] = "in" if upd_dec.get(r["rec_id"]) == "in" else b
    upd_pass = {k for k, v in upd_dec.items() if v == "in"}
    # rule O1: every record R1 excluded that at least one additional coder would pass goes to full text (16)
    o1 = {r["rec_id"] for r in read(HERE / "decisions" / "ft_R1_o1.csv")} | set(json.loads((PAPER / "revision" / "o1_records.json").read_text()))
    chase_rev = [json.loads(l)["rec_id"] for l in (PAPER / "search" / "runs" / "2026-12-18-citations" / "records_unique.jsonl").open(encoding="utf-8")]
    log = {r["rec_id"]: r["status"] for r in read(HERE / "retrieval_log.csv")}
    screened = len(tf) + len(upd_dec)
    sought = orig_pass | upd_pass | o1

    # full text: R1, then the consensus
    dec: dict[str, tuple[str, str]] = {}
    for f in sorted((HERE / "decisions").glob("ft_R1*.csv")):
        if f.name == "ft_R1_chase.csv":
            continue
        for r in read(f):
            dec[r["rec_id"]] = (r["decision"], r["reason"], r.get("note", ""))
    cons = {r["rec_id"]: r for r in read(PAPER / "revision" / "consensus" / "fulltext.csv")}
    for rid, c in cons.items():
        dec[rid] = ("eligible", "", "") if c["consensus"] == "in" else ("not_eligible", c["reason"], c["note"])
    reviewer = {rid for rid in dec if rid not in sought and rid not in chase_rev}   # named by a reviewer, excluded at title/abstract
    db = {rid: d for rid, d in dec.items() if rid in sought}
    assessed = {rid for rid, (d, *_) in db.items() if d in ("eligible", "not_eligible")}
    incomplete = {r["rec_id"] for r in read(HERE / "incomplete_texts.csv")}   # file did not contain the report
    awaiting = {rid for rid in sought - assessed - incomplete if log.get(rid) == "retrieved"}   # R1's decision pending
    samples = read(PAPER / "forms" / "samples.csv")
    effects = read(PAPER / "forms" / "effects.csv")
    report_ids = {x.strip() for s in samples for x in s["report_ids"].replace(",", ";").split(";") if x.strip()}

    def final(rid: str, seen=()) -> tuple[str, str]:
        """(included | excluded, reason); a same-sample report (-6) follows the report it duplicates."""
        d, reason, note = dec[rid]
        if rid in report_ids:
            return "included", ""
        if reason == "E6_duplicate":
            m = re.search(r"R\d{4}", note)
            if m and m.group(0) in dec and m.group(0) not in seen:
                return final(m.group(0), seen + (rid,))
        if d == "eligible":
            raise SystemExit(f"{rid}: eligible but in no included sample")
        if reason == "other_fabricated_data" or (reason.startswith("other") and re.search(r"П1", note or "")):
            return "excluded", FABRICATED
        return "excluded", "other" if reason.startswith("other") else reason

    reasons, linked = Counter(), 0
    for rid in sorted(assessed):
        status, reason = final(rid)
        if status == "included":
            linked += rid not in report_ids
        else:
            reasons[reason] += 1
    eligible = sum(1 for rid in assessed if final(rid)[0] == "included")
    out = {
        "searches": {"original": "2026-10-16", "update": "2026-12-14"},
        "records_identified": old["records_identified"] + upd["records_total"],
        "records_identified_original": old["records_identified"],
        "records_identified_update": upd["records_total"],
        "records_per_source_original": old["records_per_source"],
        "records_per_source_update": upd["records_per_source"],
        "duplicates_removed": old["duplicates_removed"] + upd["duplicates_removed"],
        "already_screened_in_original_search": new["already_seen_in_original_review"],
        "removed_by_automation": old["removed_by_automation"] + new["new_removed_by_automation"],
        "records_screened_title_abstract": screened,
        "records_screened_original": len(tf),
        "records_screened_update": len(upd_dec),
        "records_excluded_title_abstract": screened - len(sought),
        "reports_sought_for_retrieval": len(sought),
        "reports_sought_detail": {"original_search": len(orig_pass), "update_search": len(upd_pass),
                                  "passed_by_a_second_coder_rule_O1": len(o1)},
        "reports_not_retrieved": len(sought - assessed - awaiting),
        "reports_awaiting_decision": len(awaiting),
        "reports_assessed_for_eligibility": len(assessed),
        "reports_excluded_full_text": dict(sorted(reasons.items(), key=lambda kv: (-kv[1], kv[0]))),   # ties by name
        "reports_of_included_studies": eligible,   # database column; the total adds other methods (below)
        "reports_linked_same_sample_not_extracted": linked,
        "studies_included": len({s["study_id"] for s in samples}),
        "samples_included": len(samples),
        "samples_with_effects": len({e["sample_id"] for e in effects}),
        "samples_in_meta_analysis": len(read(PAPER / "analysis" / "results" / "revision" / "analysed_samples.csv")),
        "effects": len(effects),
        "other_methods_citation_searching": old["other_methods_citation_searching"],
        "other_methods_citation_searching_revision": {
            "date": "2026-12-18", "reports_sought": len(chase_rev),
            "reports_not_retrieved": sum(log.get(r) != "retrieved" for r in chase_rev),
            "reports_assessed": sum(dec.get(r, ("",))[0] in ("eligible", "not_eligible") for r in chase_rev),
            "reports_awaiting_decision": sum(log.get(r) == "retrieved" and dec.get(r, ("",))[0] not in ("eligible", "not_eligible") for r in chase_rev),
            "reports_excluded": dict(Counter(FABRICATED if re.search(r"П1", dec[r][2] or "") and dec[r][1].startswith("other")
                                             else dec[r][1] for r in chase_rev if dec.get(r, ("",))[0] == "not_eligible")),
            "reports_included": sum(dec.get(r, ("",))[0] == "eligible" for r in chase_rev)},
        "other_methods_reviewer_suggested": {
            "reports": sorted(reviewer),
            "reports_assessed": len(reviewer),
            "reports_excluded": dict(Counter(dec[r][1] for r in sorted(reviewer) if dec[r][0] == "not_eligible")),
            "reports_included": sum(1 for r in reviewer if dec[r][0] == "eligible")},
    }
    assert sum(reasons.values()) + eligible == len(assessed)
    out["reports_of_included_studies_total"] = (eligible + out["other_methods_citation_searching_revision"]["reports_included"]
                                                + out["other_methods_reviewer_suggested"]["reports_included"]
                                                + out["other_methods_citation_searching"]["reports_included"])
    assert out["reports_sought_for_retrieval"] == (out["reports_assessed_for_eligibility"] + out["reports_not_retrieved"]
                                                   + out["reports_awaiting_decision"])
    assert (out["records_identified"] - out["duplicates_removed"] - out["already_screened_in_original_search"]
            - out["removed_by_automation"]) == screened, "identification does not add up to the screened records"
    # one row per report sought (databases) or assessed (other methods): the source of Supplement S5
    rows = []
    for rid in sorted(sought):
        if rid in assessed:
            status, reason = final(rid)
        else:
            status, reason = ("awaiting", "") if rid in awaiting else ("not_retrieved", "")
        rows.append({"rec_id": rid, "route": "databases", "rule_o1": rid in o1, "status": status, "reason": reason})
    for rid in chase_rev:
        d = dec.get(rid, ("",))
        if d[0] in ("eligible", "not_eligible"):
            status, reason = final(rid)
        else:
            status, reason = "not_retrieved" if log.get(rid) != "retrieved" else "awaiting", ""
        rows.append({"rec_id": rid, "route": "citation searching (revision)", "rule_o1": False, "status": status, "reason": reason})
    for rid in sorted(reviewer):
        status, reason = final(rid)
        rows.append({"rec_id": rid, "route": "named by a reviewer", "rule_o1": False, "status": status, "reason": reason})
    with (HERE / "ft_final_revision.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (HERE / "prisma_counts_revision.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if not isinstance(v, dict)}, ensure_ascii=False, indent=1))
    print("excluded:", out["reports_excluded_full_text"], "reviewer:", out["other_methods_reviewer_suggested"])


if __name__ == "__main__":
    main()
