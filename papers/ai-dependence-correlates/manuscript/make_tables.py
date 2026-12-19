"""Manuscript tables from the verified tables and the analysis results, so that the text never retypes a number.

Revision (Psychiatry Research, reviewer 4, comments 13-14 and 18-20): the pooled estimates are shown as forest plots
(Fig. 2, Fig. 4) and their tables move to Supplement S9; Table 1 shows all included and the analysed samples side by
side, with k for samples and N for participants per region, and no longer the AXIS rows (Fig. 5).

Table 1  - characteristics of the included and the analysed samples (forms/, analysis/results/revision/analysed_samples.csv);
Table 2  - AI-dependence instrument families: type, samples, effects, development or validation study
           (analysis/results/revision/instrument_use.csv, extraction/instrument_families.py);
Table 3  - summary of findings with the GRADE rating (protocol section 17; thresholds in deviations.md D7 and the note);
Table S9.1 - pooled correlations: primary correlates and secondary correlates with k >= 3 samples (pooled.csv);
Table S9.2 - pooled correlations by type of AI-dependence scale for the primary correlates (by_type.csv), with the
           registered contrast (type_tests.csv) and the post hoc contrast including T4 (posthoc_type_tests.csv, D6).
Writes manuscript/tables.md and analysis/results/grade.csv.
Template: papers/misophonia-prevalence/manuscript/make_tables.py.

Run: .venv/Scripts/python.exe -I papers/ai-dependence-correlates/manuscript/make_tables.py
"""
from __future__ import annotations

import csv
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
RES = PAPER / "analysis" / "results"
PRIMARY = ["depression", "anxiety", "stress", "loneliness", "social_anxiety", "self_esteem", "procrastination"]
LABEL = {"depression": "Depression", "anxiety": "Anxiety", "stress": "Stress", "loneliness": "Loneliness",
         "social_anxiety": "Social anxiety", "self_esteem": "Self-esteem", "procrastination": "Procrastination",
         "self_efficacy": "Self-efficacy", "academic_stress": "Academic stress", "ai_anxiety": "AI anxiety",
         "self_control": "Self-control", "extraversion": "Extraversion", "conscientiousness": "Conscientiousness",
         "neuroticism": "Neuroticism", "openness": "Openness", "agreeableness": "Agreeableness",
         "social_support": "Social support", "distress": "Psychological distress", "escapism_motive": "Escapism motive",
         "wellbeing": "Well-being", "problematic_internet_use": "Problematic internet use",
         "sleep_quality": "Sleep quality", "attachment_anxiety": "Attachment anxiety", "fomo": "Fear of missing out",
         "impulsivity": "Impulsivity", "problematic_social_media_use": "Problematic social media use",
         "problematic_smartphone_use": "Problematic smartphone use", "attachment_avoidance": "Attachment avoidance",
         "boredom": "Boredom proneness", "mindfulness": "Mindfulness"}
DESIGN = {"cross-sectional": "Cross-sectional", "validation study": "Scale validation study",
          "panel": "Panel (first wave)", "other": "Other"}
PUB = {"journal": "Journal article", "preprint": "Preprint", "conference": "Conference paper", "thesis": "Thesis",
       "other": "Other"}
POP = {"university_students": "University students", "general_adults": "General adults", "employees": "Employees",
       "adolescents": "Adolescents (<18 years)", "mixed": "Mixed", "clinical": "Clinical"}
REGION = {"mainland_China": "Mainland China", "South Asia": "South Asia", "Southeast Asia": "Southeast Asia",
          "not reported": "Not reported", "South_Southeast_Asia": "South and Southeast Asia",
          "MENA_Turkiye": "Middle East, North Africa and Türkiye", "Americas": "Americas", "Europe": "Europe",
          "other_East_Asia": "Other East Asia", "other": "Other", "multi": "Several countries", "": "Not reported"}
AI = {"general_chatbot": "General chatbot (e.g., ChatGPT)", "ai_unspecified": "AI tools, unspecified",
      "ai_companion": "AI companion", "mixed": "Mixed", "task_assistant": "Task assistant"}
TYPE = {"T1": "T1 addiction-type", "T2": "T2 functional", "T3": "T3 emotional", "T4": "T4 mixed or unclear"}


def rd(path: Path) -> list[dict]:
    return list(csv.DictReader(path.open(encoding="utf-8")))


def f2(x: str) -> str:
    v = float(x)
    s = f"{v:.3f}" if 0 < abs(v) < 0.005 else f"{v:.2f}"   # an interval limit at −0.002 must not print as −0.00 (reviewer 4, item 15)
    return s.replace("-", "−")


NB = " "   # non-breaking space: an interval stays on one line in the Word tables


def ci(r: dict) -> str:
    return f"{f2(r['r'])}{NB}({f2(r['ci.lb'])},{NB}{f2(r['ci.ub'])})"


def pi(r: dict) -> str:
    return f"{f2(r['pi.lb'])},{NB}{f2(r['pi.ub'])}"


def p_cell(p: float) -> str:
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def p_txt(p: float) -> str:
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"


def lab(c: str) -> str:
    return LABEL.get(c, c)


def count_rows(title: str, counter: Counter, names: dict, n: int) -> list[str]:
    out = [f"| **{title}** | |"]
    for k, v in sorted(counter.items(), key=lambda kv: -kv[1]):
        out.append(f"| {names.get(k, k)} | {v} ({100 * v / n:.0f}) |")
    return out


def num(x: str) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


SOUTH = {"PAK", "IND", "LKA", "BGD", "NPL"}


def region3(x: dict) -> str:
    if x["region"] == "South_Southeast_Asia":
        return "South Asia" if x["country"][:3] in SOUTH else "Southeast Asia"
    return x["region"] if x["region"] not in ("", "NR") else "not reported"


def table1() -> list[str]:
    s = rd(PAPER / "forms" / "samples.csv")
    e = rd(PAPER / "forms" / "effects.csv")
    an_n = {r["sample_id"]: r["n_s"] for r in rd(RES / "revision" / "analysed_samples.csv")}
    # analysed samples: the N used in the models (the n of the correlations where the sample N is not reported, D5)
    s = [dict(x, n_analysed=an_n.get(x["sample_id"]) or x["n_analysed"]) for x in s]
    groups = {"all": s, "an": [x for x in s if x["sample_id"] in an_n]}

    def col(xs: list[dict]) -> dict:
        ns = [num(x["n_analysed"]) for x in xs if num(x["n_analysed"])]
        ages = [num(x["age_mean"]) for x in xs if num(x["age_mean"])]
        fem = [num(x["pct_female"]) for x in xs if num(x["pct_female"]) is not None]
        q = statistics.quantiles(ns, n=4, method="inclusive")   # R's default (type 7), as in descriptives.csv
        return {"k": len(xs), "studies": len({x["study_id"] for x in xs}), "N": int(sum(ns)), "nrep": len(ns),
                "med": f"{statistics.median(ns):.0f} ({q[0]:.0f}–{q[2]:.0f})", "range": f"{min(ns):.0f}–{max(ns):,.0f}",
                "age": f"{statistics.median(ages):.1f} ({min(ages):.1f}–{max(ages):.1f}; {len(ages)})",
                "fem": f"{statistics.median(fem):.0f} ({min(fem):.0f}–{max(fem):.0f}; {len(fem)})"}

    A, B = col(groups["all"]), col(groups["an"])
    L = [f"**Table 1.** Characteristics of the included samples and of the samples in the meta-analysis.", "",
         f"| Characteristic | Included samples (k = {A['k']}, {A['studies']} studies) | Analysed samples (k = {B['k']}, {B['studies']} studies) |",
         "| --- | --- | --- |",
         f"| Participants, total N | {A['N']:,} (N reported for {A['nrep']} samples) | {B['N']:,} (N reported for {B['nrep']} samples) |",
         f"| Sample size N, median (IQR) | {A['med']} | {B['med']} |",
         f"| Sample size N, range | {A['range']} | {B['range']} |",
         f"| Mean age, median of sample means (range; samples reporting) | {A['age']} | {B['age']} |",
         f"| Female, median % (range; samples reporting) | {A['fem']} | {B['fem']} |"]

    def rows(title: str, key, names: dict) -> list[str]:
        ca, cb = Counter(key(x) for x in groups["all"]), Counter(key(x) for x in groups["an"])
        out = [f"| **{title}**, k (%) | | |"]
        for k, v in sorted(ca.items(), key=lambda kv: -kv[1]):
            out.append(f"| {names.get(k, k)} | {v} ({100 * v / A['k']:.0f}) | {cb.get(k, 0)} ({100 * cb.get(k, 0) / B['k']:.0f}) |")
        return out

    def region_rows() -> list[str]:
        out = ["| **Region**, k (%); N | | |"]
        ca = Counter(region3(x) for x in groups["all"])
        for k, v in sorted(ca.items(), key=lambda kv: -kv[1]):
            cells = []
            for g, tot in (("all", A["k"]), ("an", B["k"])):
                xs = [x for x in groups[g] if region3(x) == k]
                cells.append(f"{len(xs)} ({100 * len(xs) / tot:.0f}); N = {int(sum(num(x['n_analysed']) or 0 for x in xs)):,}")
            out.append(f"| {REGION.get(k, k)} | {cells[0]} | {cells[1]} |")
        return out

    types = {}
    for sid in {x["sample_id"] for x in s}:
        types[sid] = sorted({x["exposure_type"] for x in e if x["sample_id"] == sid})
    L += rows("Population", lambda x: x["population"], POP)
    L += region_rows()
    L += rows("Year of publication", lambda x: x["year"], {})
    L += rows("Data collected (first year)", lambda x: "not reported" if x["data_years"][:2] in ("NR", "") else x["data_years"][:4],
              {"not reported": "Not reported"})
    L += rows("AI system", lambda x: x["ai_system"], AI)
    L += [f"| **Type of AI-dependence scale** (a sample may use several), k (%) | | |"]
    for t_ in ("T1", "T2", "T3", "T4"):
        ca = sum(t_ in types.get(x["sample_id"], []) for x in groups["all"])
        cb = sum(t_ in types.get(x["sample_id"], []) for x in groups["an"])
        L.append(f"| {TYPE[t_]} | {ca} ({100 * ca / A['k']:.0f}) | {cb} ({100 * cb / B['k']:.0f}) |")
    L += rows("Design", lambda x: x["design"], DESIGN)
    L += rows("Publication status", lambda x: x["pub_status"], PUB)
    no_eff = A["k"] - len({x["sample_id"] for x in e})
    L += ["", f"k: number of samples; N: number of participants (the N used in the models: where a report gives no sample N, "
              f"the n of its correlations). Analysed samples contribute at least one zero-order correlation to a pooled estimate. "
              f"Of the {A['k'] - B['k']} included samples not analysed, {no_eff} gave no usable zero-order correlation with an eligible "
              "correlate although the report had been judged eligible (correlations only in a figure without numbers, 2; in an "
              "unavailable supplementary table, 1; only multivariable coefficients, 1; correlates outside the dictionary, 2; a "
              f"subsample used only for factor analysis, 1), and {A['k'] - B['k'] - no_eff} gave correlations only at a later wave. "
              "Risk of bias: Fig. 5 and Supplement S8."]
    return L


def table_scales() -> list[str]:
    import importlib.util
    spec = importlib.util.spec_from_file_location("instrument_families", PAPER / "extraction" / "instrument_families.py")
    fam_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fam_mod)
    meta = {fid: (name, doi) for fid, name, doi, _ in fam_mod.FAMILIES}
    use = rd(RES / "revision" / "instrument_use.csv")
    named = [u for u in use if u["ad_hoc"] == "FALSE" and int(u["samples"]) >= 2]
    rest = [u for u in use if u not in named]
    L = ["**Table 2.** Instrument families used to measure AI dependence in the included samples.", "",
         "| Instrument family | Type (total score) | Samples, k | Effects extracted / in models | Development or validation study |",
         "| --- | --- | --- | --- | --- |"]
    for u in named:
        name, doi = meta.get(u["exposure_family"], (u["exposure_family"], ""))
        name = name.replace(" & ", " and ")
        if "adapted to AI" in name or "study-specific" in name:
            doi = ""   # the cited DOI is the original (non-AI) scale; the AI version was checked within the report
        L.append(f"| {name} | {u['type_total']} | {u['samples']} | {u['effects_extracted']} / {u['effects_in_models']} | "
                 f"{'https://doi.org/' + doi if doi else 'within the report'} |")
    for label, xs in (("Other published instruments, used in one sample each", [u for u in rest if u["ad_hoc"] == "FALSE"]),
                      ("Ad hoc or study-specific instruments", [u for u in rest if u["ad_hoc"] == "TRUE"])):
        if xs:
            types = Counter(u["type_total"] for u in xs)
            L.append(f"| {label} ({len(xs)} families) | " + ", ".join(f"{k} {v}" for k, v in sorted(types.items())) +
                     f" | {sum(int(u['samples']) for u in xs)} | {sum(int(u['effects_extracted']) for u in xs)} / "
                     f"{sum(int(u['effects_in_models']) for u in xs)} | — |")
    L += ["", "Type of the total score: T1 addiction-type, T2 functional, T3 emotional, T4 mixed or unclear; subscales are typed "
              "separately (Supplement S2). Samples may use several instruments. Effects in models: zero-order correlations that "
              "enter a pooled estimate."]
    return L


def table2() -> list[str]:
    pooled = [r for r in rd(RES / "pooled.csv") if r["r"] not in ("", "NA")]
    L = ["**Table S9.1.** Pooled correlations between AI dependence and its correlates (CHE model, Fisher's z, CR2 "
         "cluster-robust inference; correlates with at least three independent samples).", "",
         "| Correlate | Studies / samples / effects | Participants | r (95% CI) | 95% PI | p | I² samples / effects, % |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for grp in ("primary", "secondary"):
        L.append(f"| **{'Primary' if grp == 'primary' else 'Secondary'}** | | | | | | |")
        rows = [r for r in pooled if r["role"] == grp]
        rows.sort(key=lambda r: PRIMARY.index(r["analysis"]) if grp == "primary" else -float(r["r"]))
        for r in rows:
            flag = "†" if float(r["df"]) < 4 else ""
            L.append(f"| {lab(r['analysis'])}{flag} | {r['k_studies']}{NB}/{NB}{r['k_samples']}{NB}/{NB}{r['k_effects']} | "
                     f"{int(float(r['n_total'])):,} | {ci(r)} | {pi(r)} | {p_cell(float(r['p']))} | "
                     f"{float(r['I2_sample']):.0f} / {float(r['I2_effect']):.0f} |")
    not_pooled = [r for r in rd(RES / "pooled.csv") if r["r"] in ("", "NA")]
    L += ["", "PI, prediction interval. †, fewer than four degrees of freedom for the CR2 test: imprecise, interpret with "
              "caution (Tipton, 2015). Positive r: more AI dependence goes with more of the correlate (scores recoded "
              "where a scale measures the opposite pole). Not pooled (fewer than three samples): "
              + "; ".join(f"{lab(r['analysis'])} (k = {r['k_samples']})" for r in not_pooled) + "."]
    return L


def table3() -> list[str]:
    bt = rd(RES / "by_type.csv")
    tt = {r["correlate"]: r for r in rd(RES / "type_tests.csv")}
    ph = {r["correlate"]: r for r in rd(RES / "posthoc_type_tests.csv")}
    L = ["**Table S9.2.** Pooled correlations of the primary correlates by type of AI-dependence scale.", "",
         "| Correlate | T1 addiction-type | T2 functional | T3 emotional | T4 mixed or unclear | Post hoc test, p (D6) |",
         "| --- | --- | --- | --- | --- | --- |"]
    for c in PRIMARY:
        cells = []
        for t in ("T1", "T2", "T3", "T4"):
            r = next((x for x in bt if x["analysis"] == c and x["type"] == t), None)
            k = int(r["k_samples"]) if r else 0
            cells.append("—" if k == 0 else (f"k{NB}={NB}{k}" if r["r"] in ("", "NA") else f"{ci(r)}, k{NB}={NB}{k}"))
        p = ph.get(c)
        test = p_cell(float(p["p"])) if p else "n.e."
        L.append(f"| {lab(c)} | " + " | ".join(cells) + f" | {test} |")
    sec = [r for c, r in ph.items() if c not in PRIMARY]
    est = [c for c in PRIMARY if c in tt and tt[c]["p"] not in ("", "NA")]
    ne = [c for c in PRIMARY if c not in est]
    L += ["", "The registered contrast of T1, T2 and T3 (protocol §15b) was estimable for " +
              ", ".join(f"{lab(c).lower()} ({tt[c]['types']}; F({float(tt[c]['df_num']):.0f}, {float(tt[c]['df_denom']):.1f}) = "
                        f"{float(tt[c]['F']):.2f}, {p_txt(float(tt[c]['p']))})" for c in est) +
              " and not estimable for " + (", ".join(lab(c).lower() for c in ne[:-1]) + " and " + lab(ne[-1]).lower()
                                          if len(ne) > 1 else ", ".join(lab(c).lower() for c in ne)) +
              ", for which fewer than two of these types had three or more samples. The post hoc contrast (deviations.md D6) "
              "adds T4: CHE model, HTZ Wald test across all types with k ≥ 3, run when the correlate had k ≥ 10 samples "
              "(F statistics: Supplement S9); n.e., not estimable. Secondary correlates with k ≥ 10: " +
              "; ".join(f"{lab(r['correlate'])} ({r['r_by_type'].replace('-', '−')}; {p_txt(float(r['p']))})" for r in sec) + "."]
    return L


def grade() -> tuple[list[str], list[dict]]:
    """Start high; one level down per serious domain (deviations.md D7)."""
    gi = {r["correlate"]: r for r in rd(RES / "grade_inputs.csv")}
    pooled = {r["analysis"]: r for r in rd(RES / "pooled.csv")}
    bias = {r["correlate"]: r for r in rd(RES / "publication_bias.csv")}
    levels = ["High", "Moderate", "Low", "Very low"]
    L = ["**Table 3.** Summary of findings and certainty of evidence (GRADE) for the primary correlates.", "",
         "| Correlate | Samples (participants) | r (95% CI) | Certainty | Downgraded for |",
         "| --- | --- | --- | --- | --- |"]
    out = []
    for c in PRIMARY:
        g, p = gi[c], pooled[c]
        r, lo, hi = float(g["r"]), float(g["ci.lb"]), float(g["ci.ub"])
        alo, ahi = (lo, hi) if r >= 0 else (-hi, -lo)   # CI of |r| direction
        why, short = [], []
        w = float(g["weight_share_rob_no"])
        if w > 0.5:
            why.append(f"risk of bias ({100 * w:.0f}% of weight from samples rated no on item 1, 3 or 6)")
            short.append(f"risk of bias ({100 * w:.0f}%)")
        if float(g["pi.lb"]) < 0 < float(g["pi.ub"]):
            why.append(f"inconsistency (PI {pi(g)})")
            short.append("inconsistency")
        if (alo < 0.10 and ahi > 0.30) or alo < 0.01:
            why.append("imprecision (CI includes |r| < .10 and > .30)" if alo >= 0.01 else
                       f"imprecision (CI reaches zero: {f2(g['ci.lb'])}, {f2(g['ci.ub'])})")
            short.append("imprecision")
        if int(g["n_regions"]) < 3 or float(g["share_students"]) > 0.75:
            why.append(f"indirectness ({int(g['n_regions'])} regions; {100 * float(g['share_students']):.0f}% student samples)")
            short.append(f"indirectness ({100 * float(g['share_students']):.0f}% students)")
        b = bias.get(c, {})
        ps = [float(b[k]) for k in ("egger_p", "selection_lrt_p") if b.get(k) not in (None, "", "NA")]
        if ps and min(ps) < 0.10:
            why.append(f"publication bias (p = {min(ps):.2f})")
            short.append("publication bias")
        cert = levels[min(len(why), 3)]
        out.append({"correlate": c, "certainty": cert, "downgrades": len(why), "reasons": "; ".join(why)})
        L.append(f"| {lab(c)} | {p['k_samples']} ({int(float(p['n_total'])):,}) | {ci(p)} | {cert} | "
                 f"{'; '.join(short) or 'none'} |")
    L += ["", "Prediction intervals: Fig. 2 and Table S9.1. Start: high certainty, as for prognostic-factor associations from observational studies (Foroutan et al., "
              "2020); one level down for each serious domain. Risk of bias: more than half of the inverse-variance weight "
              "from samples rated no on item 1 (sampling), 3 (validated scale) or 6 (data quality); the share is given in brackets. Inconsistency: 95% PI "
              "crossing zero. Imprecision: 95% CI including both |r| < .10 and |r| > .30, or reaching zero (|limit| < .01; added "
              "in the revision, deviations.md D7). Indirectness: fewer than three "
              "regions or more than 75% student samples. Publication bias (k ≥ 10): Egger-type test or selection model "
              "p < .10. Thresholds set when rating (deviations.md D7)."]
    return L, out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    t4, g = grade()
    parts = [table1(), table_scales(), t4, table2(), table3()]
    text = "# Tables\n\nGenerated by `manuscript/make_tables.py` from `forms/` and `analysis/results/`; do not edit by hand.\n\n" \
           + "\n\n".join("\n".join(p) for p in parts) + "\n"
    (HERE / "tables.md").write_text(text, encoding="utf-8", newline="\n")
    with (RES / "grade.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(g[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(g)
    for r in g:
        print(f"{r['correlate']:16s} {r['certainty']:9s} {r['reasons']}")


if __name__ == "__main__":
    main()
