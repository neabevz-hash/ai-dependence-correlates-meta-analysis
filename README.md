# Psychological correlates of dependence on generative and conversational AI: data and code

This repository contains the records, decisions, extracted data and analysis code for

> Rekhert, M. (2026). *Psychological correlates of dependence on generative and conversational AI: A systematic review and meta-analysis* [Manuscript submitted for publication; revised version, December 2026]. Preprint: https://doi.org/10.5281/zenodo.23449099

- Protocol (Zenodo, 16 October 2026, deposited before the final search): https://doi.org/10.5281/zenodo.23420672
- Archived release (Zenodo): https://doi.org/10.5281/zenodo.23448773
- Author: Martin Rekhert, Higher School of Psychology, Turan University, Almaty, Kazakhstan (ORCID [0009-0001-2402-2031](https://orcid.org/0009-0001-2402-2031))

## The review in brief

- **Question.** How strongly is dependence on generative and conversational AI associated with depression, anxiety, stress, loneliness, social anxiety, self-esteem and procrastination (and 23 secondary correlates), and does the association differ by type of dependence scale (T1 addiction-type, T2 functional, T3 emotional, T4 mixed)?
- **Search.** 16 October 2026: PubMed, Europe PMC, OpenAlex (also non-English phrases), Semantic Scholar, Crossref, DataCite, OpenAIRE, CORE and works citing seven instrument papers (OpenAlex), no language limits; 11,379 records, 5,056 screened. Update search on 14 December 2026 (peer review): the same queries plus Scopus, ERIC and attachment and emotional-reliance phrases; 1,446 new records screened (deviation D10). Citation searching on 17 October and 18 December 2026.
- **Selection.** The author (R1) decided every record and every full text. Two AI passes (Claude Opus 5.5 and Claude Sonnet 5.5 through Claude Code, fixed prompts, no tools) labelled titles and abstracts; a blind calibration sample of 400 records triggered the pre-specified safeguard, and R1 then screened all double exclusions blind. The AI drafted full-text proposals, scale types and extraction forms; R1 verified every value. Two further human coders (R2, R3) independently repeated every human decision stage, in full or on a random part, blind to the AI and to R1; disagreements were resolved by discussion (deviation D11; `revision/`).
- **Included.** 232 reports, 221 studies, 229 independent samples (220 in the meta-analysis, 160,779 participants), 771 zero-order associations.
- **Analysis.** Correlated and hierarchical effects (CHE) models on Fisher's z with CR2 cluster-robust inference (`metafor`, `clubSandwich`), small-study tests (`weightr`), GRADE.
- **Main results.** Pooled r: depression 0.30, anxiety 0.31, stress 0.36, loneliness 0.29, social anxiety 0.32, procrastination 0.29, self-esteem −0.12; every 95% prediction interval crossed zero. The registered contrast of scale types T1–T3 was estimable for depression, anxiety, loneliness and procrastination and detected no difference.

## Repository layout

All study files are under `papers/ai-dependence-correlates/`.

| Path | Contents |
| --- | --- |
| `protocol.md` | Protocol v1.0 (frozen 16 October 2026, git tag `ai-dependence-prereg-v1.0` in the working repository; deposited on Zenodo) |
| `deviations.md` | Every change and clarification after registration, dated (D1–D12; Supplementary File S3) |
| `search/` | Search, de-duplication, recall and citation-searching scripts; `runs/2026-10-16/`: search log with every query, raw exports (zip), unique records, screening list (CSV, RIS), recall on the seed set; `runs/2026-10-16-check/`: the check run; `runs/2026-10-17-citations/`: citation searching; `runs/2026-12-14-update/`: the update search (raw exports without the Scopus API responses, which may not be redistributed; Scopus records are kept as merged bibliographic records), `runs/2026-12-14-update-new/`: its new records; `runs/2026-12-18-citations/`: citation searching for the revision |
| `screening/` | AI screening prompt and runner, both AI passes with the prompt hash and SHA-256 of the label files, blind calibration, safeguard re-screening, verification worksheets and final decisions (`decisions/tiab_final.csv`) |
| `fulltext/` | Retrieval scripts and log (open access only), full-text prompt and AI proposals, R1's worksheets and decisions (`decisions/ft_R1*.csv`), the final status of every report as counted in PRISMA (`ft_final_revision.csv`), PRISMA counts (`prisma_counts_revision.json`) |
| `extraction/` | Study map (reports → studies), instrument families and the reviewer's type decisions (`instruments.csv`), extraction prompt and runner, AI drafts (`draft/`), the reviewer's verification worksheets (`verify/`) and verified values (`decisions/`), quote and correction audits, `finalize.py`; the studies added in the revision: `draft/extract_revision*`, `verify_revision*/`, `decisions_revision*/`, `forms_revision*/`, and `merge_revision.py`, which appends them to the first-round tables (`../forms_2026-10-18/`) |
| `forms/` | Extraction codebook, construct dictionary, risk-of-bias rules, and the analysis tables `samples.csv` and `effects.csv` |
| `revision/` | The second and third coders' returned files (`returned/R2`, `returned/R3`), agreement statistics (`agreement/`), the record of the three-way discussion (`discussion/`, in Russian) and its decisions (`consensus/*.csv`, applied by the scripts above), the sign check of every correlation (`sign_check.py`) and the numbers quoted in the manuscript (`numbers.py`) |
| `analysis/` | `analysis.R` (registered analyses), `revision_analyses.R` (runs `analysis.R`, then the analyses added in peer review → `results/revision/`), `prisma_revision.R`, `figures.R`, `figures_revision.R`; `results/` and `figures/` as reported |
| `manuscript/` | Scripts for Tables 1–3 and S9.1–S9.2 (`make_tables.py` → `tables.md`) and Supplementary Files S1–S10 (`make_supplement.py`, `supplement_revision.py` → `supplement/`) |
| `harness/` | `llmaudit`: the Claude Code runner used for the AI drafts, agreement statistics (κ, AC1) |

Reviewer worksheets (`*.md` under `screening/`, `fulltext/decisions/`, `extraction/verify*/`, `extraction/decisions*/`) have instructions in Russian, the reviewer's working language; records, AI drafts and decisions are in English, and every decision is also in a CSV file.

Not included: full texts and PDFs of the reports and of the scale development papers (copyright), API keys.

## Reproducing the analysis

The analysis runs from the released files and needs no API access. Tested with Python 3.12 and R 4.6.1 (metafor, clubSandwich, weightr, dplyr, readr, tidyr, ggplot2, jsonlite).

```bash
# first-round tables + studies added in the revision + consensus -> forms/samples.csv, forms/effects.csv
python papers/ai-dependence-correlates/extraction/merge_revision.py
# meta-analysis -> analysis/results/ (and results/revision/)
Rscript papers/ai-dependence-correlates/analysis/revision_analyses.R
# PRISMA counts and the status of every report, then the figures
python papers/ai-dependence-correlates/fulltext/prisma_revision.py
Rscript papers/ai-dependence-correlates/analysis/prisma_revision.R
Rscript papers/ai-dependence-correlates/analysis/figures.R
Rscript papers/ai-dependence-correlates/analysis/figures_revision.R
# Tables and Supplementary Files S1-S10
python papers/ai-dependence-correlates/manuscript/make_tables.py
python papers/ai-dependence-correlates/manuscript/make_supplement.py
```

Run the commands from the repository root. The release was checked by running them in a clean copy: the analysis tables, all result files, the PRISMA counts, the tables and Supplementary Files S1–S10 came out identical (line endings aside).

Re-running the search, retrieval or the AI drafts needs network access and keys (`.env.example`): `OPENALEX_API_KEY` and `CORE_API_KEY` for the search, and `CLAUDE_CODE_OAUTH_TOKEN` (output of `claude setup-token`) for the Claude Code runs. Python packages for those steps: `httpx`, `lxml`, `pyyaml`, `jsonschema` (`pip install -e harness`).

## Licenses and citation

Code (`*.py`, `*.R`, `harness/`): MIT (`LICENSE`). Data and documents: CC BY 4.0 (`LICENSE-DATA.md`); bibliographic records, abstracts and quotations from the included reports remain with their copyright holders. Please cite the article and this repository (`CITATION.cff`).
