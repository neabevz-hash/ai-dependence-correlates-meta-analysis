"""Append the studies added in the Psychiatry Research revision to the analysis tables (D10, D12).

finalize.py numbers samples and effects from S001 and E0001 in job order, so a rerun over all jobs would renumber the
first-round samples (cited by ID in deviations.md and the results). Instead the new studies are finalized on their own
into extraction/forms_revision/ and appended here with the next free IDs; the first-round rows stay as they are.

  forms_2026-10-18/   the first-round tables (copied once, unchanged)
  forms/              first-round rows + revision rows (S128..., E0387...)

Run: .venv/Scripts/python.exe -I papers/ai-dependence-correlates/extraction/merge_revision.py
"""
from __future__ import annotations

import csv
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
FIRST = PAPER / "forms_2026-10-18"
NEW = HERE / "forms_revision"
OUT = PAPER / "forms"


def read(p: Path) -> tuple[list[str], list[dict]]:
    with p.open(encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames), list(r)


def write(p: Path, cols: list[str], rows: list[dict]) -> None:
    with p.open("w", encoding="utf-8", newline="") as f:   # the first-round tables have no BOM
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def apply_consensus(samples: list[dict], effects: list[dict]) -> tuple[list[dict], list[dict], int]:
    """R1-R2-R3 consensus after the discussion of disagreements (D11): revision/consensus/data.csv, then each effect's
    exposure type from instruments.csv (which carries the consensus types)."""
    path = PAPER / "revision" / "consensus" / "data.csv"
    n = 0
    if path.exists():
        s_by, e_by = {r["sample_id"]: r for r in samples}, {r["effect_id"]: r for r in effects}
        drop_s, drop_e = set(), set()
        for c in read(path)[1]:
            if c["action"] == "drop_sample":
                assert c["target"] in s_by, c
                drop_s.add(c["target"])
            elif c["action"] == "drop_effect":
                assert c["target"] in e_by, c
                drop_e.add(c["target"])
            elif c["action"] == "set":
                row = s_by.get(c["target"]) or e_by[c["target"]]
                if row[c["field"]] != c["old"]:
                    raise SystemExit(f"consensus change does not match the data: {c} (now {row[c['field']]!r})")
                row[c["field"]] = c["new"]
            n += 1
        samples = [r for r in samples if r["sample_id"] not in drop_s]
        effects = [r for r in effects if r["sample_id"] not in drop_s and r["effect_id"] not in drop_e]
    fixes = HERE / "metadata_fixes.csv"   # display metadata (author names), not data (audit C1, 2026-12-18)
    if fixes.exists():
        s_by = {r["sample_id"]: r for r in samples}
        for c in read(fixes)[1]:
            row = s_by[c["sample_id"]]
            if row[c["field"]] != c["old"]:
                raise SystemExit(f"metadata fix does not match: {c} (now {row[c['field']]!r})")
            row[c["field"]] = c["new"]
    types = {(r["family"], r["part"]): r["type"] for r in read(HERE / "instruments.csv")[1]}
    for e in effects:
        t = types.get((e["exposure_family"], e["exposure_part"]))
        if not t:
            raise SystemExit(f"no type for {e['effect_id']}: {e['exposure_family']} / {e['exposure_part']}")
        e["exposure_type"] = t
    return samples, effects, n


def main():
    if not FIRST.exists():
        FIRST.mkdir()
        for name in ("samples.csv", "effects.csv"):
            shutil.copy2(OUT / name, FIRST / name)
    s_cols, s_old = read(FIRST / "samples.csv")
    e_cols, e_old = read(FIRST / "effects.csv")
    _, s_new = read(NEW / "samples.csv")
    _, e_new = read(NEW / "effects.csv")
    # later batches of the revision (forms_revision2, ...): their sample and effect IDs restart at S001 / E0001
    for extra in sorted(HERE.glob("forms_revision[0-9]*")):
        s_x, e_x = read(extra / "samples.csv")[1], read(extra / "effects.csv")[1]
        off_s, off_e = len(s_new), len(e_new)
        ren = {r["sample_id"]: f"S{off_s + i + 1:03d}" for i, r in enumerate(s_x)}
        for r in s_x:
            r["sample_id"] = ren[r["sample_id"]]
        for i, r in enumerate(e_x):
            r["effect_id"], r["sample_id"] = f"E{off_e + i + 1:04d}", ren[r["sample_id"]]
        s_new, e_new = s_new + s_x, e_new + e_x
    s_next = max(int(r["sample_id"][1:]) for r in s_old) + 1
    e_next = max(int(r["effect_id"][1:]) for r in e_old) + 1
    sid = {r["sample_id"]: f"S{s_next + i:03d}" for i, r in enumerate(s_new)}
    for r in s_new:
        r["sample_id"] = sid[r["sample_id"]]
    for i, r in enumerate(e_new):
        r["effect_id"] = f"E{e_next + i:04d}"
        r["sample_id"] = sid[r["sample_id"]]
    old_studies = {r["study_id"] for r in s_old}
    clash = old_studies & {r["study_id"] for r in s_new}
    if clash:
        raise SystemExit(f"revision samples reuse first-round study IDs: {sorted(clash)}")
    samples, effects = s_old + s_new, e_old + e_new
    samples, effects, n_changes = apply_consensus(samples, effects)
    write(OUT / "samples.csv", s_cols, samples)
    write(OUT / "effects.csv", e_cols, effects)
    print(f"consensus changes applied: {n_changes}; after: samples {len(samples)}, effects {len(effects)}")
    print(f"samples {len(s_old)} + {len(s_new)} = {len(s_old) + len(s_new)}; effects {len(e_old)} + {len(e_new)} = "
          f"{len(e_old) + len(e_new)}; new IDs {s_new[0]['sample_id']}-{s_new[-1]['sample_id']}, "
          f"{e_new[0]['effect_id']}-{e_new[-1]['effect_id']}")


if __name__ == "__main__":
    main()
