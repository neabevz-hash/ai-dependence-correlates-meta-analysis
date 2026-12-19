"""Sections of the supplementary files added in the Psychiatry Research revision (2026-12-18); used by make_supplement.py.

s1_revision()   - update search (D10), title/abstract screening of both searches, rule O1, revision citation search
s5_revision()   - every full-text exclusion after the R1-R2-R3 consensus, and obtained vs unobtained reports (D12)
s9_revision()   - without the DAI, within-sample pairs, retrieval route (reviewers 1 and 3)
s10()           - second and third human coders: agreement, discussion, consensus changes; sign and quote checks
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
RES = PAPER / "analysis" / "results"
UPD = PAPER / "search" / "runs" / "2026-12-14-update"
CHASE2 = PAPER / "search" / "runs" / "2026-12-18-citations"


def fmt(n) -> str:
    return f"{int(n):,}"


EN = {" (rule П1)": "", " (rule П2)": " (self-efficacy counts only when general or academic)",
      "(for consistency with ПТ-10)": "(as for S148)"}


def cell(x) -> str:
    x = re.sub(r"\s+", " ", str(x or "")).replace("|", "/").strip()
    for a, b in EN.items():
        x = x.replace(a, b)
    return x


def f2(x) -> str:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return "–"
    if 0 < abs(v) < 0.005:
        out = f"{v:.3f}" if round(v, 3) else f"{v:.4f}"
    else:
        out = f"{v:.2f}"
    return out.replace("-", "−")


def p3(x) -> str:
    try:
        p = float(x)
        return "< 0.001" if p < 0.001 else f"{p:.3f}"
    except (TypeError, ValueError):
        return "–"


def rows(name: str) -> list[dict]:
    with (RES / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read(p: Path) -> list[dict]:
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------------------ S1
def s1_revision(sources: dict) -> list[str]:
    log = json.loads((UPD / "search_log.json").read_text(encoding="utf-8"))
    dd = json.loads((UPD / "dedup_report.json").read_text(encoding="utf-8"))
    nw = json.loads((UPD / "new_report.json").read_text(encoding="utf-8"))
    rc = json.loads((UPD / "recall_seed_set.json").read_text(encoding="utf-8"))
    ch = json.loads((CHASE2 / "chase_log.json").read_text(encoding="utf-8"))
    spec = importlib.util.spec_from_file_location("search_update", PAPER / "search" / "search_update.py")
    su = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(su)
    extra = {"pubmed_att": ("PubMed, attachment terms", "proximity pairs of AI terms with attachment and emotional-reliance words, with the measurement filter"),
             "europepmc_att": ("Europe PMC, attachment terms", "TITLE_ABS phrases, with the measurement filter"),
             "openalex_att": ("OpenAlex, attachment terms", "title_and_abstract.search, with the measurement filter"),
             "s2_att": ("Semantic Scholar, attachment terms", "bulk search, with the measurement filter"),
             "scopus": ("Scopus", "Scopus Search API, TITLE-ABS-KEY phrase groups (over-reliance, attachment and companion groups with the measurement filter); abstracts from OpenAlex by DOI"),
             "eric": ("ERIC", "ERIC API, the same phrase groups"),
             "citations": ("Instrument citations", "OpenAlex, works citing the development papers")}
    src = {**sources, **extra}
    started = (UPD / "started_utc.txt").read_text(encoding="utf-8").strip()
    L = ["", "## Update search (14 December 2026; deviations.md D10)", "",
         f"Started {started}. The queries of the first search, unchanged, plus Scopus, ERIC and phrases for attachment and "
         "emotional reliance (`search/search_update.py`; every query with its count in "
         "`search/runs/2026-12-14-update/search_log.json`).", "",
         "| Source | Interface and query form | Searched (UTC) | Records |", "| --- | --- | --- | --- |"]
    for key, v in log.items():
        if key.startswith("_"):
            continue
        name, iface = src.get(key, (key, ""))
        L.append(f"| {name} | {iface} | {v['searched_at_utc'][:16].replace('T', ' ')} | {fmt(v['records'])} |")
    L += ["", f"**Attachment and emotional-reliance phrases ({len(su.ATT_PHRASES)}):** for each of " + "; ".join(su.ATT_AI) +
          ": attachment to {a}; {a} attachment; emotional attachment to {a}; emotional reliance on {a}; emotional dependence "
          "on {a}; emotional dependency on {a}; {a} emotional dependence. Kept only with a measurement word in the title or abstract.", "",
          f"- Records retrieved: {fmt(dd['records_total'])}; unique: {fmt(dd['unique_records'])}; already screened in the first "
          f"search: {fmt(nw['already_seen_in_original_review'])}; removed as non-study records: {fmt(nw['new_removed_by_automation'])}; "
          f"new records screened: {fmt(nw['new_to_screen'])} (IDs R7001...).",
          f"- Recall on the seed set (Dagnino et al., 2026): {rc['in_screening_list']} of {rc['seed_studies']}.",
          "", "## Title and abstract screening, both searches (Methods 2.4)", "",
          "| Step | First search (16 October) | Update search (14 December) |", "| --- | --- | --- |",
          "| Records screened | 5,056 | 1,446 |",
          "| Blind calibration by R1 (random records) | 400 | — |",
          "| Kept by at least one AI pass, screened by R1 with labels shown | 822 | 289 |",
          "| Excluded by both passes, re-screened by R1 blind to the labels | 3,834 (252 to full text) | 1,157 (25 to full text) |",
          "| To full text | 1,078 | 268 |",
          "", "Rule O1 (deviations.md D11): the 16 records of both searches that R1 excluded and at least one additional "
          "coder would pass were also sought in full text.",
          "", "## Citation searching for the studies added in the revision (deviations.md D10)", "",
          f"Run on {ch['run_at_utc'][:16].replace('T', ' ')} UTC (`search/citation_chase.py --revision`); seeds: the reports "
          f"eligible after the consensus that were not seeds in October, and the seven reviews; {ch['seeds_found']} found in OpenAlex.",
          f"- Backward: {fmt(ch['backward']['works'])} cited works, {fmt(ch['backward']['already_in_main_set'])} already known. "
          f"Forward: {fmt(ch['forward']['links'])} citing links, {fmt(ch['forward']['already_in_main_set'])} already known.",
          f"- New records: {fmt(ch['new_unique_records'])}; with the topic filter: {ch['new_with_condition_term_in_title_or_abstract']} "
          "(sought in full text; IDs R9001...); included: 1 (R9026)."]
    return L


# ------------------------------------------------------------------------------------------------------------ S5
REASON = {"no_eligible_correlate": "no correlate from the dictionary", "E5_design": "design (review, qualitative, other)",
          "E1_no_dependence_measure": "no measure of AI dependence", "E4_no_zero_order": "no zero-order association",
          "E3_out_of_scope": "out of scope", "other": "other", "suspected_fabricated_data": "suspected fabricated data"}
DICT_RE = re.compile(r"depress|anxi|stress|lonel|self-esteem|self esteem|procrastinat|well-being|wellbeing|self-efficacy|"
                     r"self-control|fomo|fear of missing|impulsiv|mindful|sleep|neurotic", re.I)


def all_records(base: dict) -> dict:
    recs = dict(base)
    for run in ("2026-12-14-update-new", "2026-12-18-citations"):
        for line in (PAPER / "search" / "runs" / run / "records_unique.jsonl").open(encoding="utf-8"):
            u = json.loads(line)
            recs.setdefault(u["rec_id"], u)
    return recs


def s5_revision(base_records: dict) -> str:
    """Excluded reports as counted in PRISMA (fulltext/prisma_revision.py -> ft_final_revision.csv): a report of the same
    sample as another report carries that report's status and reason."""
    recs = all_records(base_records)
    fin = read(PAPER / "fulltext" / "ft_final_revision.csv")
    oct_chase = [{"rec_id": r["rec_id"], "route": "citation searching (October)", "status": "excluded", "reason": r["reason"]}
                 for r in read(PAPER / "fulltext" / "decisions" / "ft_R1_chase.csv") if r["decision"] == "not_eligible"]
    groups = {"Database searches": [r for r in fin if r["route"] == "databases"],
              "Citation searching and a report named by a reviewer": oct_chase + [r for r in fin if r["route"] != "databases"]}
    L = ["# Supplementary File S5. Reports excluded at full text", "",
         "Primary reason (PRISMA 2020), after the R1–R2–R3 consensus (Supplement S10). A report of the same sample as another "
         "report is counted with that report. Records marked O1 were excluded by R1 at title and abstract and sought because "
         "an additional coder would have passed them (deviations.md D11).", ""]
    for part, rr in groups.items():
        ex = sorted((r["reason"], r["rec_id"], r.get("rule_o1") == "True", r["route"]) for r in rr if r["status"] == "excluded")
        L += [f"## {part}", "", f"{len(ex)} reports.", "",
              "| Record | First author | Year | Title | DOI | Reason |", "| --- | --- | --- | --- | --- | --- |"]
        for reason, rid, o1, route in ex:
            u = recs.get(rid, {})
            tag = " (O1)" if o1 else (" (reviewer)" if route == "named by a reviewer" else "")
            L.append(f"| {rid}{tag} | {cell(u.get('first_author'))} | {u.get('year') or ''} | {cell(u.get('title'))} | "
                     f"{u.get('doi') or ''} | {REASON.get(reason, reason)} |")
        L.append("")
    L += obtained(recs, [r for r in fin if r["route"] == "databases"])
    return "\n".join(L) + "\n"


def obtained(recs: dict, db: list[dict]) -> list[str]:
    tf = {r["rec_id"]: r for r in read(PAPER / "screening" / "decisions" / "tiab_final.csv")}
    upd = {}
    for name in ("verify_R1_2026-12-14-update.csv", "rescreen_R1_2026-12-14-update.csv"):
        for r in read(PAPER / "screening" / "decisions" / name):
            if r["decision"] in ("include", "unsure", "exclude"):
                upd.setdefault(r["rec_id"], r["decision"])
                if r["decision"] == "include":
                    upd[r["rec_id"]] = "include"
    got = [r["rec_id"] for r in db if r["status"] in ("included", "excluded")]
    nogot = [r["rec_id"] for r in db if r["status"] == "not_retrieved"]
    label = lambda k: (tf[k]["final_decision"] if k in tf else upd.get(k, "")) == "include"  # noqa: E731
    rec = lambda k: recs.get(k, {})  # noqa: E731
    kinds = lambda k: str(rec(k).get("types") or "").lower()  # noqa: E731
    feats = [("R1's title/abstract decision \"include\" (the rest \"unsure\", or O1)", label),
             ("Abstract in the record", lambda k: bool((rec(k).get("abstract") or "").strip())),
             ("Dictionary correlate named in the title or abstract",
              lambda k: bool(DICT_RE.search(f"{rec(k).get('title', '')} {rec(k).get('abstract', '')}"))),
             ("Published in 2026", lambda k: str(rec(k).get("year")) == "2026"),
             ("DOI", lambda k: bool(rec(k).get("doi"))),
             ("Preprint or posted content", lambda k: "preprint" in kinds(k) or "posted-content" in kinds(k))]
    share = lambda ids, f: f"{100 * sum(bool(f(k)) for k in ids) / len(ids):.0f}%"  # noqa: E731
    L = ["## Reports obtained and not obtained (database searches; deviations.md D12)", "",
         f"Reports sought: {fmt(len(db))}; obtained and assessed {fmt(len(got))}; not obtained {fmt(len(nogot))} (as in the "
         "PRISMA diagram). Characteristics are taken from the bibliographic records.", "",
         f"| Characteristic | Obtained (n = {fmt(len(got))}) | Not obtained (n = {fmt(len(nogot))}) |", "| --- | --- | --- |"]
    for name, f in feats:
        L.append(f"| {name} | {share(got, f)} | {share(nogot, f)} |")
    L += ["", "Samples from reports obtained only in the second retrieval round gave pooled estimates similar to those of "
              "first-round reports (Supplement S9.8)."]
    return L


# ------------------------------------------------------------------------------------------------------------ S9
def s9_revision(label: dict) -> list[str]:
    lab = lambda c: label.get(c, c)  # noqa: E731
    L = ["", "## S9.6. Without the Dependence on AI scale (reviewer 3, item 8)", "",
         "| Correlate | DAI samples removed | r (95% CI), all scales | r (95% CI), without DAI |", "| --- | --- | --- | --- |"]
    dai = defaultdict(dict)
    for r in rows("revision/sens_without_dai.csv"):
        dai[r["correlate"]][r["analysis"]] = r
    est = lambda x: f"{f2(x['r'])} ({f2(x['ci.lb'])} to {f2(x['ci.ub'])})" if x and x.get("r") not in ("", "NA", None) else "–"  # noqa: E731
    for c, d in dai.items():
        a, b = d.get("all scales", {}), d.get("without DAI", {})
        L.append(f"| {lab(c)} | {b.get('dai_samples') or a.get('dai_samples', '')} | {est(a)} | {est(b)} |")
    L += ["", "## S9.7. The same correlate with scales of two or more types in one sample (reviewer 3, item 11)", "",
          "| Correlate | Sample | Type | Instrument families | Effects | Mean r |", "| --- | --- | --- | --- | --- | --- |"]
    for r in rows("revision/within_sample_types.csv"):
        L.append(f"| {lab(r['correlate_construct'])} | {r['sample_id']} | {r['exposure_type']} | {cell(r['families'])} | "
                 f"{r['n_effects']} | {f2(r['r_mean'])} |")
    L += ["", "## S9.8. Pooled estimates by how the reports were obtained (reviewers 1 and 3)", "",
          "| Correlate | Route | k | r (95% CI) | Test across routes, p |", "| --- | --- | --- | --- | --- |"]
    for r in rows("revision/retrieval_route.csv"):
        if r["route"].startswith("test"):
            L.append(f"| {lab(r['analysis'])} | {r['route']} | {r['k_samples']} | | {p3(r['test_p'])} |")
        elif r["r"] not in ("", "NA"):
            L.append(f"| {lab(r['analysis'])} | {r['route']} | {r['k_samples']} | {f2(r['r'])} ({f2(r['ci.lb'])} to "
                     f"{f2(r['ci.ub'])}) | |")
    L += ["", "First round: open-access reports of the first search (October). Second retrieval round: reports of the first "
              "search not obtained in October and obtained for the revision (second automated pass, manual download, author "
              "replies). Update search: records of 14 December 2026 and of citation searching for the revision."]
    return L


# ------------------------------------------------------------------------------------------------------------ S10
def agree_cell(x: dict) -> str:
    return (f"{100 * x['agree']:.0f}%; κ {x['kappa']:.2f} [{x['lo']:.2f}, {x['hi']:.2f}]; AC1 {x['ac1']:.2f} (n = {x['n']})")


def s10() -> str:
    a = json.loads((PAPER / "revision" / "agreement" / "summary.json").read_text(encoding="utf-8"))
    cons = {n: read(PAPER / "revision" / "consensus" / f"{n}.csv") for n in ("fulltext", "types", "data", "axis")}
    sign = read(PAPER / "revision" / "sign_check.csv")
    tasks = [("Title and abstract (full text or not)", "tiab"), ("Full-text eligibility", "fulltext"),
             ("Instrument types (T1–T4)", "types"), ("AXIS, six items pooled", "axis")]
    L = ["# Supplementary File S10. Second and third human coders", "",
         "Two clinical psychology master's students (R2, R3) repeated R1's human decisions blind to the AI labels and "
         "proposals, to R1's decisions and to each other, on the same files in the same seeded random order "
         "(deviations.md D11). Practice items at the top of each file were discussed with R1 and are excluded. A coder's "
         "\"unsure\" is not a decision and is left out of κ. Cohen's κ with 95% bootstrap CI and Gwet's AC1 per pair; "
         "Fleiss' κ for the three coders. Item-level data: `revision/agreement/items.csv`.", "",
         "## Agreement before discussion", "",
         "| Task | Units | R1–R2 | R1–R3 | R2–R3 | Fleiss' κ |", "| --- | --- | --- | --- | --- | --- |"]
    for name, k in tasks:
        x = a[k]
        L.append(f"| {name} | {x['units']} | {agree_cell(x['R1-R2'])} | {agree_cell(x['R1-R3'])} | {agree_cell(x['R2-R3'])} | "
                 f"{x['fleiss']:.2f} |")
    L += ["", "Coders' \"unsure\": title and abstract R2 {0}, R3 {1}; full text R2 {2}, R3 {3}; types R2 {4}, R3 {5}.".format(
        a["tiab"]["unsure"]["R2"], a["tiab"]["unsure"]["R3"], a["fulltext"]["unsure"]["R2"], a["fulltext"]["unsure"]["R3"],
        a["types"]["unsure"]["R2"], a["types"]["unsure"]["R3"]), "",
          f"Primary exclusion reason where all three coders excluded ({a['fulltext']['reason']['n']} reports): same reason "
          f"R1–R2 {100 * a['fulltext']['reason']['R1-R2']:.0f}%, R1–R3 {100 * a['fulltext']['reason']['R1-R3']:.0f}%, "
          f"Fleiss' κ {a['fulltext']['reason']['fleiss']:.2f}.", "",
          f"Where R1 had overruled the AI proposal (title and abstract {a['tiab']['r1_overrode_ai']['n']}, full text "
          f"{a['fulltext']['r1_overrode_ai']['n']}), R2 sided with R1 in {a['tiab']['r1_overrode_ai']['R2_with_R1']} and "
          f"{a['fulltext']['r1_overrode_ai']['R2_with_R1']}, R3 in {a['tiab']['r1_overrode_ai']['R3_with_R1']} and "
          f"{a['fulltext']['r1_overrode_ai']['R3_with_R1']}.", "",
          "### AXIS by item", "", "| Item | R1–R2 | R1–R3 | Fleiss' κ |", "| --- | --- | --- | --- |"]
    names = {"1": "1 sampling", "2": "2 response", "3": "3 validated dependence measure", "4": "4 reliability in the sample",
             "5": "5 validated correlate measures", "6": "6 data-quality checks"}
    for i, x in a["axis"]["by_item"].items():
        L.append(f"| {names.get(i, i)} | {agree_cell(x['R1-R2'])} | {agree_cell(x['R1-R3'])} | {x['fleiss']:.2f} |")
    L += ["", "The coders' instructions summarised the frozen definitions (`forms/rob.md`) more briefly; for items 3 and 6 "
              "this explains most disagreements, and the frozen definitions were kept."]
    e = a["extract"]
    L += ["", "### Extraction", "",
          f"{e['samples']} samples, {e['pairs']} instrument × correlate pairs.", "",
          "| | R2 | R3 |", "| --- | --- | --- |",
          f"| Same value as R1 (±0.005) | {e['R2']['same']} | {e['R3']['same']} |",
          f"| Same magnitude, other sign | {e['R2']['sign']} | {e['R3']['sign']} |",
          f"| Other value | {e['R2']['diff']} | {e['R3']['diff']} |",
          f"| Not found by the coder | {e['R2'].get('none', 0)} | {e['R3'].get('none', 0)} |",
          f"| Pair not identifiable in the coder's entry | {e['R2'].get('unmatched', 0)} | {e['R3'].get('unmatched', 0)} |",
          f"| Of the same values: same n | {e['R2']['n_same']} | {e['R3']['n_same']} |",
          f"| Of the same values: other n | {e['R2']['n_diff']} | {e['R3']['n_diff']} |",
          "", "Twelve differences arose because R1 had taken the correlations from supplementary files that the coders did not "
              "have; one revealed a sign error in R1's data (S068), corrected below."]
    types = "; ".join(f"{r['family']}{'' if r['part'] == 'total' else ' (' + r['part'] + ')'} {r['r1']} → {r['consensus']}"
                      for r in cons["types"])
    L += ["", "## Changes after discussion", "",
          f"- Full-text decisions changed: {sum(r['changed'] == 'yes' for r in cons['fulltext'])} of {len(cons['fulltext'])} "
          "discussed (" + "; ".join(f"{r['rec_id']}: {r['r1']} → {r['consensus']}, {cell(r['note'])}"
                                     for r in cons["fulltext"] if r["changed"] == "yes") + ").",
          f"- Instrument types changed: {len(cons['types'])} ({types}); the 12-item revision of CAIDS was typed apart "
          "(CAIDS12, T4).",
          f"- AXIS ratings changed: {sum(r['r1'] != r['consensus'] for r in cons['axis'])}.",
          "- Data: " + "; ".join(f"{r['action'].replace('_', ' ')} {r['target']} ({cell(r['note'])})" for r in cons["data"]) + ".",
          "- Title and abstract: the records R1 excluded and at least one coder would pass were sought in full text "
          "(16 records; rule O1, deviations.md D11).", "",
          "## Sign check (all included reports)", "",
          f"{len(sign)} correlations with a numeric value were compared with the report text (`revision/sign_check.py`); "
          f"{sum(r['flag'] == 'True' for r in sign)} were flagged. The coders had already found one sign error (S068, "
          "corrected). Of the flags, two were not errors (a dash on the diagonal of a matrix; a p value of .05); three "
          "subscale correlations of S230 could not be read because the table is cut off in the report, and they were removed."]
    return "\n".join(L) + "\n"
