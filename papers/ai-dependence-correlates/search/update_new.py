"""Records of the update search that were not in the original run (deviation D10, 2026-12-14).

After search.py, search_update.py and dedup.py have run on search/runs/<date>/, this script compares the update's
unique records with every record the review has already seen: the 16 October run (records_unique.jsonl, including
records removed by automation) and the 33 citation-chase records that went to
full-text assessment on 17 October (records_unique.jsonl; the other 3,490 chased works were never screened). A record is old when it
shares a DOI (dedup.doi_key), a PMID or a normalised title of at least 15 characters with any old record.

Output in the update folder:
  screening_all.csv  dedup.py's list of the whole update run (renamed);
  records_new.jsonl  new records with IDs R7001... (title order as in dedup.py);
  screening.csv      the new records to screen (read by screening/llm_screen.py --run <date>);
  new_report.json    counts for PRISMA: unique, already seen, removed by automation, new, new per source.

Run: .venv/Scripts/python.exe papers/ai-dependence-correlates/search/update_new.py --date 2026-12-14-update
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("dedup_v1", HERE / "dedup.py")
dd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dd)

OLD = [HERE / "runs" / "2026-10-16" / "records_unique.jsonl", HERE / "runs" / "2026-10-17-citations" / "records_unique.jsonl"]
FIRST_ID = 7001
COLS = ["rec_id", "title", "abstract", "year", "first_author", "venue", "doi", "pmid", "link", "language", "types",
        "sources", "n_sources", "only_via_citations", "only_via_pointer_sources", "component_only",
        "cites_instruments", "possible_duplicate_of", "decision", "reason", "note"]


def keys(r: dict) -> tuple[set[str], str, str]:
    dois = {dd.doi_key(d) for d in (r.get("all_dois") or r.get("doi") or "").split(";") if d.strip()}
    if r.get("doi"):
        dois.add(dd.doi_key(r["doi"]))
    t = dd.norm_title(r.get("title") or "").replace(" ", "")
    return dois, str(r.get("pmid") or ""), t if len(t) >= 15 else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    a = ap.parse_args()
    run = HERE / "runs" / a.date
    old_dois, old_pmids, old_titles = set(), set(), set()
    for p in OLD:
        for line in p.open(encoding="utf-8"):
            dois, pmid, t = keys(json.loads(line))
            old_dois |= dois
            if pmid:
                old_pmids.add(pmid)
            if t:
                old_titles.add(t)

    unique = [json.loads(line) for line in (run / "records_unique.jsonl").open(encoding="utf-8")]
    new, seen, removed = [], 0, 0
    for u in unique:
        dois, pmid, t = keys(u)
        if dois & old_dois or (pmid and pmid in old_pmids) or (t and t in old_titles):
            seen += 1
            continue
        if u.get("auto_removed"):
            removed += 1
            continue
        new.append(u)
    for k, u in enumerate(new, FIRST_ID):
        u["update_id_in_run"] = u["rec_id"]
        u["rec_id"] = f"R{k}"
        u["possible_duplicate_of"] = ""   # flags of dedup.py point to IDs of the whole run

    if (run / "screening.csv").exists() and not (run / "screening_all.csv").exists():
        (run / "screening.csv").rename(run / "screening_all.csv")
    with (run / "records_new.jsonl").open("w", encoding="utf-8") as f:
        for u in new:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    with (run / "screening.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        for u in new:
            w.writerow({**u, "decision": "", "reason": "", "note": ""})
    per_source = Counter(s for u in new for s in u["sources"].split(";"))
    report = {"unique_in_update_run": len(unique), "already_seen_in_original_review": seen,
              "new_removed_by_automation": removed, "new_to_screen": len(new),
              "new_records_per_source": dict(per_source.most_common()),
              "new_only_from_added_sources": sum(1 for u in new if all(
                  s in {"scopus", "eric", "pubmed_att", "europepmc_att", "openalex_att", "s2_att"} for s in u["sources"].split(";")))}
    (run / "new_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
