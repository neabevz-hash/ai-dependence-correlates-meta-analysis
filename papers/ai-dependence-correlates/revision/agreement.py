"""Read the filled packets of R2 and R3 and compute agreement with R1 (Psychiatry Research revision, D11).

  parse  revision/packets/<R2|R3>/*.md  ->  revision/returned/<rater>/{types,fulltext,tiab,extract,axis,missed}.csv
  agree  returned/R2 + returned/R3 + R1's decisions  ->  revision/agreement/summary.md, summary.json, items.csv

R1's decisions: instrument types — extraction/instruments.csv; full text — fulltext/decisions/ft_R1*.csv;
title/abstract — the final title/abstract decision (screening/decisions/tiab_final.csv for the original search, R1's
verify and re-screening files for the update search); extraction and AXIS — forms/effects.csv, forms/samples.csv.
Binary codes for kappa: full text eligible / not; title/abstract to full text (+ or ?) / excluded. `?` from a coder is
not a decision and stays out of the kappa (counted separately). The first records of each task in part 1 were the
pilot discussed with R1 (instruction rule 5) and are left out of agreement.

Run: .venv/Scripts/python.exe -I papers/ai-dependence-correlates/revision/agreement.py parse
     .venv/Scripts/python.exe -I papers/ai-dependence-correlates/revision/agreement.py agree
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parent.parent
sys.path.insert(0, str(ROOT / "harness"))
from llmaudit.agreement import bootstrap_ci, cohen_kappa, gwet_ac1, percent_agreement  # noqa: E402

RATERS = ("R2", "R3")
PILOT = {"types": 3, "fulltext": 3, "extract": 2, "tiab": 10}   # instruction rule 5: part-1 pilot, not counted
DASH = str.maketrans({"−": "-", "–": "-", "—": "-", "‒": "-"})


def one(t) -> str:
    return re.sub(r"\s+", " ", str(t or "")).strip()


def blocks(path: Path, idrx: str) -> list[tuple[int, str, str]]:
    out = []
    for b in re.split(r"\n---\n", path.read_text(encoding="utf-8")):
        m = re.search(rf"^### (\d+) · ({idrx})\s*$", b, re.M)
        if m:
            out.append((int(m.group(1)), m.group(2), b))
    return out


def code_of(text: str, kind: str) -> tuple[str, str]:
    t = one(text).translate(DASH)
    if kind == "type":
        m = re.match(r"^\**\s*(T[1-4]|\?)", t, re.I)
    else:
        m = re.match(r"^\**\s*([+?]|-\s*\d+)", t)
    if not m:
        return "", t
    c = m.group(1).upper().replace(" ", "")
    note = t[m.end():].lstrip(" —-:;,.")
    return c, note


def num(text: str) -> float | None:
    m = re.search(r"(?<![\w.])([-+]?\s*(?:\d+[.,]\d+|[.,]\d+|\d+))", one(text).translate(DASH))
    return float(m.group(1).replace(" ", "").replace(",", ".")) if m else None


def write_csv(path: Path, rows: list[dict], cols: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- parse
def parse_rater(rater: str) -> dict:
    d = HERE / "packets" / rater
    out = HERE / "returned" / rater
    ids = json.loads((HERE / "packet_ids.json").read_text(encoding="utf-8"))
    part_of = {(task, x): part for part in ("part1", "part2") for task, xs in ids[part].items() for x in xs}
    stats = {}

    rows = []
    for fname, part in (("1_types.md", "part1"), ("5_types_new.md", "part2")):
        for pos, fid, b in blocks(d / fname, r"\S+"):
            for m in re.finditer(r"^\*\*Тип — (сумма|подшкала «(.*)»):\*\*(.*)$", b, re.M):
                c, note = code_of(m.group(3), "type")
                rows.append({"family": fid, "part": "total" if m.group(1) == "сумма" else m.group(2), "code": c,
                             "note": note, "pos": pos, "packet": part, "pilot": part == "part1" and pos <= PILOT["types"]})
    write_csv(out / "types.csv", rows, ["family", "part", "code", "note", "pos", "packet", "pilot"])
    stats["types"] = Counter(bool(r["code"]) for r in rows)

    for task, pats, kind in (("fulltext", ("2_fulltext_*.md", "6_fulltext_new_*.md"), "ft"),
                             ("tiab", ("4_tiab_*.md",), "tiab")):
        rows = []
        for pat in pats:
            for f in sorted(d.glob(pat)):
                for pos, rid, b in blocks(f, r"R\d+"):
                    m = re.search(r"^\*\*Решение:\*\*(.*)$", b, re.M)
                    c, note = code_of(m.group(1) if m else "", kind)
                    part = part_of.get((task, rid), "part1")
                    rows.append({"rec_id": rid, "code": c, "note": note, "pos": pos, "packet": part, "file": f.name,
                                 "pilot": part == "part1" and pos <= PILOT[task]})
        write_csv(out / f"{task}.csv", rows, ["rec_id", "code", "note", "pos", "packet", "file", "pilot"])
        stats[task] = Counter(bool(r["code"]) for r in rows)

    ex, axis, missed = [], [], []
    for f in sorted(d.glob("3_extract_*.md")) + sorted(d.glob("7_extract_new_*.md")):
        for pos, sid, b in blocks(f, r"S\d+"):
            part = part_of.get(("extract", sid), "part1")
            pilot = part == "part1" and pos <= PILOT["extract"]
            for m in re.finditer(r"^- \*\*Пара (\d+):\*\* (.*?) → значение:(.*?); тип:(.*?); n:(.*?); где:(.*)$", b, re.M):
                fam = re.search(r"\[([^\]]+)\]", m.group(2))
                ex.append({"sample_id": sid, "pair": int(m.group(1)), "family": fam.group(1) if fam else "",
                           "label": one(m.group(2)), "value_raw": one(m.group(3)), "value": num(m.group(3)),
                           "absent": bool(re.match(r"^\s*(нет|no|-)\s*$", one(m.group(3)), re.I)),
                           "stat": one(m.group(4)), "n_raw": one(m.group(5)), "n": num(m.group(5)),
                           "where": one(m.group(6)), "packet": part, "pilot": pilot})
            m = re.search(r"^- \*\*Пропущено:\*\*(.*)$", b, re.M)
            if m and one(m.group(1)) and not re.match(r"^(нет|-|—)$", one(m.group(1)), re.I):
                missed.append({"sample_id": sid, "text": one(m.group(1)), "packet": part, "pilot": pilot})
            for m in re.finditer(r"^\*\*AXIS (\d):\*\*(.*)$", b, re.M):
                v = one(m.group(2)).lower()
                c = next((k for k, w in (("yes", "да"), ("no", "нет"), ("unclear", "неясно")) if v.startswith(w)), "")
                axis.append({"sample_id": sid, "item": int(m.group(1)), "code": c, "raw": one(m.group(2)),
                             "packet": part, "pilot": pilot})
    write_csv(out / "extract.csv", ex, ["sample_id", "pair", "family", "label", "value_raw", "value", "absent", "stat",
                                        "n_raw", "n", "where", "packet", "pilot"])
    write_csv(out / "axis.csv", axis, ["sample_id", "item", "code", "raw", "packet", "pilot"])
    write_csv(out / "missed.csv", missed, ["sample_id", "text", "packet", "pilot"])
    stats["extract"] = Counter(r["value"] is not None or r["absent"] for r in ex)
    stats["axis"] = Counter(bool(r["code"]) for r in axis)
    return {k: {"filled": v[True], "empty": v[False]} for k, v in stats.items()}


# ---------------------------------------------------------------- R1
def r1_types() -> dict:
    return {(r["family"], r["part"]): r["type"] for r in read_csv(PAPER / "extraction" / "instruments.csv")}


def r1_fulltext() -> dict:
    out = {}
    for f in sorted((PAPER / "fulltext" / "decisions").glob("ft_R1*.csv")):
        for r in read_csv(f):
            if r["decision"] in ("eligible", "not_eligible"):
                reason = re.sub(r"[^0-9]", "", r["code"]) if r["decision"] == "not_eligible" else ""
                out[r["rec_id"]] = {"bin": "in" if r["decision"] == "eligible" else "out", "reason": reason,
                                    "ai": (r.get("ai_code") or "").strip()}
    return out


def r1_tiab() -> dict:
    out = {}
    for r in read_csv(PAPER / "screening" / "decisions" / "tiab_final.csv"):
        out[r["rec_id"]] = {"bin": "in" if r["full_text"] == "True" else "out", "ai": r["ai_rule"],
                            "stage": r["decided_in"]}
    for name in ("verify_R1_2026-12-14-update.csv", "rescreen_R1_2026-12-14-update.csv"):
        stage = "update: " + name.split("_")[0]
        for r in read_csv(PAPER / "screening" / "decisions" / name):
            if r["decision"] in ("include", "unsure", "exclude"):
                b = "in" if r["decision"] != "exclude" else "out"
                if r["rec_id"] not in out or b == "in":
                    out[r["rec_id"]] = {"bin": b, "ai": (r.get("ai_code") or "").strip(), "stage": stage}
    return out


def r1_extract():
    pairs, vals = defaultdict(list), defaultdict(list)
    for e in read_csv(PAPER / "forms" / "effects.csv"):
        key = (one(e["exposure_family"]), one(e["exposure_part"]), one(e["correlate_construct"]),
               one(e["correlate_instrument"]), one(e["wave"]))
        if key not in pairs[e["sample_id"]]:
            pairs[e["sample_id"]].append(key)
        vals[(e["sample_id"], key)].append(e)
    rob = {s["sample_id"]: {i: s[f"rob_{i}"] for i in range(1, 7)} for s in read_csv(PAPER / "forms" / "samples.csv")}
    return pairs, vals, rob


# ---------------------------------------------------------------- statistics
def fleiss(rows: list[tuple]) -> float:
    rows = [r for r in rows if all(x not in (None, "") for x in r)]
    if not rows:
        return float("nan")
    n, m = len(rows), len(rows[0])
    cats = sorted({x for r in rows for x in r})
    p = {c: sum(r.count(c) for r in rows) / (n * m) for c in cats}
    pbar = sum((sum(r.count(c) ** 2 for c in cats) - m) / (m * (m - 1)) for r in rows) / n
    pe = sum(v * v for v in p.values())
    return 1.0 if pe == 1 else (pbar - pe) / (1 - pe)


def kstat(a: list, b: list) -> dict:
    keep = [(x, y) for x, y in zip(a, b) if x not in (None, "") and y not in (None, "")]
    a2, b2 = [x for x, _ in keep], [y for _, y in keep]
    lo, hi = bootstrap_ci(cohen_kappa, a2, b2, reps=2000)
    return {"n": len(keep), "agree": percent_agreement(a2, b2), "kappa": cohen_kappa(a2, b2), "lo": lo, "hi": hi,
            "ac1": gwet_ac1(a2, b2)}


def fmt(s: dict) -> str:
    if not s["n"]:
        return "—"
    k = s["kappa"]
    ci = f" [{s['lo']:.2f}; {s['hi']:.2f}]" if s["lo"] == s["lo"] else ""
    return f"{s['agree'] * 100:.0f}% · κ {k:.2f}{ci} · AC1 {s['ac1']:.2f} (n = {s['n']})"


def same_value(c: float | None, r1: list[dict]) -> bool:
    for e in r1:
        v = num(e["value"])
        if v is None:
            continue
        if c is not None and abs(abs(c) - abs(v)) < 0.0051 and (c == 0 or v == 0 or (c > 0) == (v > 0)):
            return True
    return False


def agree() -> None:
    out = HERE / "agreement"
    out.mkdir(exist_ok=True)
    co = {r: {t: read_csv(HERE / "returned" / r / f"{t}.csv") for t in ("types", "fulltext", "tiab", "extract", "axis", "missed")}
          for r in RATERS}
    res, items, md = {}, [], []
    keep = lambda r: r["pilot"] != "True"   # noqa: E731

    # ---- instrument types
    t1 = r1_types()
    c2 = {(r["family"], r["part"]): r for r in co["R2"]["types"] if keep(r) and r["code"]}
    c3 = {(r["family"], r["part"]): r for r in co["R3"]["types"] if keep(r) and r["code"]}
    keys = sorted(k for k in set(c2) & set(c3) if k in t1)
    v1, v2, v3 = [t1[k] for k in keys], [c2[k]["code"] or None for k in keys], [c3[k]["code"] or None for k in keys]
    res["types"] = {"R1-R2": kstat(v1, v2), "R1-R3": kstat(v1, v3), "R2-R3": kstat(v2, v3),
                    "fleiss": fleiss(list(zip(v1, v2, v3))), "units": len(keys),
                    "unsure": {"R2": v2.count("?"), "R3": v3.count("?")}}
    for k, a, b, c in zip(keys, v1, v2, v3):
        if not (a == b == c):
            items.append({"task": "types", "id": f"{k[0]} | {k[1]}", "R1": a, "R2": b, "R3": c,
                          "R2_note": c2[k]["note"], "R3_note": c3[k]["note"]})

    # ---- full text and title/abstract (binary)
    for task, r1 in (("fulltext", r1_fulltext()), ("tiab", r1_tiab())):
        b2 = {r["rec_id"]: r for r in co["R2"][task] if keep(r) and r["code"]}
        b3 = {r["rec_id"]: r for r in co["R3"][task] if keep(r) and r["code"]}
        ids = sorted(i for i in set(b2) & set(b3) if i in r1)
        tobin = lambda c: "in" if c in ("+",) or (task == "tiab" and c == "?") else ("out" if c.startswith("-") else None)  # noqa: E731
        v1 = [r1[i]["bin"] for i in ids]
        v2 = [tobin(b2[i]["code"]) for i in ids]
        v3 = [tobin(b3[i]["code"]) for i in ids]
        res[task] = {"R1-R2": kstat(v1, v2), "R1-R3": kstat(v1, v3), "R2-R3": kstat(v2, v3),
                     "fleiss": fleiss(list(zip(v1, v2, v3))), "units": len(ids),
                     "unsure": {"R2": sum(b2[i]["code"] == "?" for i in ids), "R3": sum(b3[i]["code"] == "?" for i in ids)},
                     "not_in_R1": sorted((set(b2) | set(b3)) - set(r1)),
                     "only_one_filled": len(set(b2) ^ set(b3)),
                     "by_packet": {}}
        for part in ("part1", "part2"):
            sel = [j for j, i in enumerate(ids) if b2[i]["packet"] == part]
            if sel:
                res[task]["by_packet"][part] = {
                    "R1-R2": kstat([v1[j] for j in sel], [v2[j] for j in sel]),
                    "R1-R3": kstat([v1[j] for j in sel], [v3[j] for j in sel])}
        if task == "fulltext":
            # reasons among records all three call not eligible
            rs = [(r1[i]["reason"], b2[i]["code"].lstrip("-"), b3[i]["code"].lstrip("-")) for i, a, b, c in
                  zip(ids, v1, v2, v3) if a == b == c == "out"]
            res[task]["reason"] = {"n": len(rs), "R1-R2": sum(x == y for x, y, _ in rs) / len(rs) if rs else None,
                                   "R1-R3": sum(x == z for x, _, z in rs) / len(rs) if rs else None,
                                   "fleiss": fleiss(rs)}
        # who sides with whom where R1 overrode the AI (independence check)
        aibin = (lambda c: "in" if c.lstrip("=") == "+" else ("out" if c.lstrip("=").startswith("-") else None)) \
            if task == "fulltext" else (lambda c: {"full_text": "in", "include": "in", "unsure": "in", "exclude": "out",
                                                  "+": "in", "?": "in"}.get(c.lstrip("="), "out" if c.lstrip("=").startswith("-") else None))
        over = [(v1[j], v2[j], v3[j], aibin(r1[i]["ai"])) for j, i in enumerate(ids)
                if aibin(r1[i]["ai"]) not in (None, v1[j])]
        res[task]["r1_overrode_ai"] = {"n": len(over), "R2_with_R1": sum(b == a for a, b, _, _ in over),
                                       "R3_with_R1": sum(c == a for a, _, c, _ in over)}
        for i, a, b, c in zip(ids, v1, v2, v3):
            if not (a == b == c):
                items.append({"task": task, "id": i, "R1": a + (f" -{r1[i]['reason']}" if r1[i].get("reason") else ""),
                              "R2": b2[i]["code"], "R3": b3[i]["code"], "R2_note": b2[i]["note"], "R3_note": b3[i]["note"]})

    # ---- extraction values and AXIS
    pairs, vals, rob = r1_extract()
    ev = {r: defaultdict(dict) for r in RATERS}
    for r in RATERS:
        for e in co[r]["extract"]:
            if keep(e):
                ev[r][e["sample_id"]][int(e["pair"])] = e
    filled = lambda r, s: any(e["value_raw"] for e in ev[r][s].values())  # noqa: E731
    sids = sorted(s for s in set(ev["R2"]) & set(ev["R3"]) if filled("R2", s) and filled("R3", s))
    cnt = {r: Counter() for r in RATERS}
    for sid in sids:
        for k, key in enumerate(pairs[sid], 1):
            r1v = vals[(sid, key)]
            row = {"task": "extract", "id": f"{sid} pair {k}: {key[0]} {key[1]} × {key[2]}",
                   "R1": " / ".join(sorted({one(e["value"]) for e in r1v})) + " (n " + " / ".join(sorted({one(e["n"]) for e in r1v})) + ")"}
            ok = True
            for r in RATERS:
                e = ev[r][sid].get(k)
                if e is None or e["family"] != key[0]:
                    cnt[r]["unmatched"] += 1
                    row[r] = "?"
                    ok = False
                    continue
                v = float(e["value"]) if e["value"] not in ("", "None") else None
                if e["absent"] == "True" or v is None:
                    cnt[r]["none"] += 1
                    ok = False
                elif same_value(v, r1v):
                    cnt[r]["same"] += 1
                    n = float(e["n"]) if e["n"] not in ("", "None") else None
                    r1n = {float(x["n"]) for x in r1v if re.match(r"^\d+(\.\d+)?$", one(x["n"]))}
                    cnt[r]["n_same" if n in r1n else ("n_missing" if n is None else "n_diff")] += 1
                else:
                    sign = any(abs(abs(v) - abs(num(x["value"]))) < 0.0051 for x in r1v if num(x["value"]) is not None)
                    cnt[r]["sign" if sign else "diff"] += 1
                    ok = False
                row[r] = e["value_raw"] + (f" ({e['stat']}, n {e['n_raw']}, {e['where']})" if e["value_raw"] else "")
            if not ok:
                row["R2_note"] = row["R3_note"] = ""
                items.append(row)
    res["extract"] = {"samples": len(sids), "pairs": sum(len(pairs[s]) for s in sids),
                      "R2": dict(cnt["R2"]), "R3": dict(cnt["R3"])}
    ax = {r: {(a["sample_id"], int(a["item"])): a["code"] for a in co[r]["axis"] if keep(a) and a["code"]} for r in RATERS}
    akeys = sorted(k for k in set(ax["R2"]) & set(ax["R3"]) if k[0] in rob)
    v1 = [rob[s][i] for s, i in akeys]
    v2 = [ax["R2"][k] or None for k in akeys]
    v3 = [ax["R3"][k] or None for k in akeys]
    res["axis"] = {"R1-R2": kstat(v1, v2), "R1-R3": kstat(v1, v3), "R2-R3": kstat(v2, v3),
                   "fleiss": fleiss(list(zip(v1, v2, v3))), "units": len(akeys), "by_item": {}}
    for item in range(1, 7):
        sel = [j for j, k in enumerate(akeys) if k[1] == item]
        res["axis"]["by_item"][item] = {"R1-R2": kstat([v1[j] for j in sel], [v2[j] for j in sel]),
                                        "R1-R3": kstat([v1[j] for j in sel], [v3[j] for j in sel]),
                                        "fleiss": fleiss([(v1[j], v2[j], v3[j]) for j in sel])}
    for k, a, b, c in zip(akeys, v1, v2, v3):
        if not (a == b == c):
            items.append({"task": f"axis {k[1]}", "id": k[0], "R1": a, "R2": b, "R3": c, "R2_note": "", "R3_note": ""})
    res["missed"] = {r: [m for m in co[r]["missed"] if keep(m)] for r in RATERS}

    write_csv(out / "items.csv", items, ["task", "id", "R1", "R2", "R3", "R2_note", "R3_note"])
    (out / "summary.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")

    md = ["# Согласие разметчиков R1–R2–R3", "",
          "Без пробных записей части 1. Каппа Коэна с 95% бутстреп-ДИ, AC1 Гвета; для трёх — каппа Флейсса. "
          "`?` разметчика — не решение, в каппу не входит.", "",
          "| Задача | Единиц | R1–R2 | R1–R3 | R2–R3 | Флейсс |", "| --- | --- | --- | --- | --- | --- |"]
    names = {"types": "Типы шкал (T1–T4)", "fulltext": "Полные тексты (подходит / нет)",
             "tiab": "Аннотации (на полный текст / нет)", "axis": "AXIS, 6 пунктов вместе"}
    for t in ("types", "fulltext", "tiab", "axis"):
        s = res[t]
        md.append(f"| {names[t]} | {s['units']} | {fmt(s['R1-R2'])} | {fmt(s['R1-R3'])} | {fmt(s['R2-R3'])} | {s['fleiss']:.2f} |")
    md += ["", "## Выписывание значений", "",
           f"Выборок {res['extract']['samples']}, пар «шкала × коррелят» {res['extract']['pairs']}.", "",
           "| | R2 | R3 |", "| --- | --- | --- |"]
    labels = [("same", "то же значение, что у R1 (±0,005)"), ("sign", "то же по модулю, другой знак"),
              ("diff", "другое значение"), ("none", "не нашёл («нет» или пусто)"), ("unmatched", "пара не распознана"),
              ("n_same", "из совпавших: n то же"), ("n_diff", "из совпавших: n другое"), ("n_missing", "из совпавших: n не указан")]
    for k, lab in labels:
        md.append(f"| {lab} | {res['extract']['R2'].get(k, 0)} | {res['extract']['R3'].get(k, 0)} |")
    md += ["", "## AXIS по пунктам", "", "| Пункт | R1–R2 | R1–R3 | Флейсс |", "| --- | --- | --- | --- |"]
    for i, s in res["axis"]["by_item"].items():
        md.append(f"| {i} | {fmt(s['R1-R2'])} | {fmt(s['R1-R3'])} | {s['fleiss']:.2f} |")
    md += ["", "## Прочее", ""]
    for t in ("types", "fulltext", "tiab"):
        md.append(f"- {names[t]}: `?` у R2 — {res[t]['unsure']['R2']}, у R3 — {res[t]['unsure']['R3']}.")
    fr = res["fulltext"]["reason"]
    if fr["n"]:
        md.append(f"- Причина исключения, где все трое «не подходит» ({fr['n']}): совпадает R1–R2 {fr['R1-R2'] * 100:.0f}%, "
                  f"R1–R3 {fr['R1-R3'] * 100:.0f}%, Флейсс {fr['fleiss']:.2f}.")
    for t in ("fulltext", "tiab"):
        o = res[t]["r1_overrode_ai"]
        md.append(f"- {names[t]}: где R1 не согласился с ИИ ({o['n']}), с R1 согласны R2 — {o['R2_with_R1']}, R3 — {o['R3_with_R1']}.")
    for t in ("fulltext", "tiab"):
        for part, s in res[t]["by_packet"].items():
            md.append(f"- {names[t]}, {part}: R1–R2 {fmt(s['R1-R2'])}; R1–R3 {fmt(s['R1-R3'])}.")
    md.append(f"- «Пропущено» (корреляции, которых нет в списке): R2 — {len(res['missed']['R2'])}, R3 — {len(res['missed']['R3'])}.")
    md.append(f"- Расхождений всего (хотя бы один из трёх не согласен): {len(items)} — `revision/agreement/items.csv`.")
    (out / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(md))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["parse", "agree"])
    a = ap.parse_args()
    if a.cmd == "parse":
        for r in RATERS:
            print(r, json.dumps(parse_rater(r), ensure_ascii=False))
    else:
        agree()


if __name__ == "__main__":
    main()
