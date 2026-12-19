# Supplementary File S3. Changes and clarifications after registration

All changes after registration, dated and justified.

## D1. Registration venue and order (2026-10-16)

- **Planned (§2):** registration on OSF Registries before the final search.
- **Done:** OSF Registries was down for a scheduled cloud migration from 16 October 2026, 13:00 UTC, to 19 October 2026, 13:00 UTC (status.cos.io: "all services of the OSF platform will be inaccessible via both the website and API"). The frozen protocol and the registration package were deposited on Zenodo instead, before the final search: https://doi.org/10.5281/zenodo.23420672 (created 2026-10-16, 14:50:54 UTC). The two files on Zenodo match the package built from tag `ai-dependence-prereg-v1.0` byte for byte (md5 checked on 2026-10-16).
- **Then:** the final search starts after the Zenodo deposit. The OSF registration with the same files follows when OSF is back and links to the Zenodo record; its "Current review stage" field states what had been done by then.
- **Effect on the review:** none on the methods. The protocol was time-stamped before any search result of the final run or any screening was seen.

## D2. Citation searching: topic filter before full-text assessment (2026-10-17)

- **Planned (§9, §11b):** backward and forward citation searching of the included studies and of the reviews in §6, through OpenAlex; the protocol does not say how the new records are screened.
- **Done:** `search/citation_chase.py`, run `search/runs/2026-10-17-citations/`. Seeds: the 124 included reports and seven reviews (Dagnino et al., Fneich et al., Yan, An et al., He et al., Singh & Sharma, Romero-Martínez et al.); all 131 were found in OpenAlex.
  - Results: 3,003 cited works and 1,379 citing links; 3,523 works were not in the main record set.
  - Only the 33 whose title or abstract has the exposure concept (an AI term within 60 characters of a dependence term, as in the screening of the review) went on: records R6001–R6033, straight to full-text assessment with the frozen full-text prompt v1.0. R1 decides every report (`fulltext/decisions/ft_R1_11.md`). The other 3,490 are not screened further.
- **Why:** reference lists of the included studies are dominated by works on education, HCI, technology acceptance and mental health in general. A study that measures AI dependence names it in its title or abstract, which the filter requires. The same approach was used in the misophonia review (its deviations.md, 2026-10-15).
- **Effect on the review:** a study that measured AI dependence without naming it in its title or abstract and that the database search also missed would be lost; the risk is limited because the database search captured 35 of 37 benchmark studies.

## D3. A full text retrieved after the full-text decisions (2026-10-17)

- **Planned (§11b):** open-access full texts retrieved before the full-text decisions.
- **Done:** R0250 (MDPI; Unpaywall marked it open, the publisher site blocked the script) was found as HTML in PMC when the retrieval pass ran again for the citation-search records. It is assessed like the others: AI proposal with prompt v1.0, R1 decides (`fulltext/decisions/ft_R1_12.md`).
- **Why:** a retrieval route that became available later.
- **Effect:** no change of method; the PRISMA counts are updated.

## D4. Rules added in the extraction pilot (2026-10-17)

- **Planned (§11c, codebook):** the extraction form is piloted on five studies; any rule added in the pilot is recorded here.
- **Pilot:** jobs R0204, R4336 (with R2687), R4677 (with R3792), R1489 and R2290; prompt draft, Claude Opus 5.5, `extraction/draft/pilot_2026-10-17.jsonl`. Five rules were added before the prompt was frozen (tag `ai-dependence-extraction-prompt-v1.0`):
  1. **Subscale names** are copied exactly from the instrument list of the job, so that each effect links to its type in `instruments.csv`.
  2. **AI system:** the quote names the AI system or tools the participants used.
  3. **Observed and latent correlation of one pair** (R2290 reports both, Table 8 and a Fornell–Larcker table): both are extracted. In the analysis each pair enters once per sample: the observed correlation; the latent one only when no observed correlation is reported. This keeps one row of the same data per pair; §15c sensitivity analysis 3 (excluding latent correlations) is unchanged.
  4. **Time-lagged designs** (R1489 measures AI dependence at T1, self-esteem at T2 and distress at T3, each once): the cross-occasion correlation is the only zero-order association of the pair. It is extracted with wave "lagged: T1-T3" only when no same-occasion correlation of the pair exists, enters the main analysis, and is dropped in an added sensitivity analysis (excluding time-lagged correlations).
  5. **Coefficients shown only in figures** (R4677: a heatmap without printed values) are not extracted; the draft names them.
- **Effect on the review:** rules 3 and 4 settle cases the protocol did not cover; rule 4 adds one sensitivity analysis.

## D5. n when the correlation table gives none (2026-10-18)

- **Planned (§13, codebook):** the n of each correlation is extracted.
- **Found:** two verified samples report no n for the correlation table: S063 (R2518; the table comes from the EFA sample, n = 307, or the CFA sample, n = 361) and S077 (R2823, three-wave panel; 551 at baseline, 533, 521 and 503 complete cases, missing data imputed).
- **Done:** the smallest n the report names is used (307 and 503): a larger sampling variance, so less weight. `analysis/results/n_fallback.csv` lists both.
- **Effect:** 12 effects that would otherwise be lost enter the analysis; the choice is conservative.

## D6. Post hoc type contrast including T4 (2026-10-18)

- **Planned (§15b):** type of dependence measure as the primary moderator, contrast T1 vs T2 vs T3 for each primary correlate with k ≥ 10 samples; T4 reported apart.
- **Found:** for every primary correlate fewer than two of T1–T3 have three or more samples: T2 and T3 scales are rarely paired with the primary correlates (anxiety T3 = 2; loneliness T3 = 2; social anxiety T2 = 2; all others 0–1). Most samples use mixed scales (T4: DAI, AICD), and T1 is the only pure type with k ≥ 3. The registered contrast is not estimable; `analysis/results/type_tests.csv` records it, `by_type.csv` gives the pooled r per type where k ≥ 3.
- **Added post hoc:** the same CHE contrast with T4 as a fourth level, for every correlate (primary or secondary) with k ≥ 10 samples and for types with k ≥ 3 (`analysis/results/posthoc_type_tests.csv`). Reported as post hoc and exploratory.
- **Effect:** the question of the protocol (do the three types differ?) is answered only as "not estimable with current evidence"; the evidence map shows the gap.
- **Revision (2026-12-18):** with the update search and the second retrieval round, the registered T1–T3 contrast became estimable for depression, anxiety, loneliness and procrastination (`analysis/results/type_tests.csv`) and detected no difference; it remains not estimable for stress, social anxiety and self-esteem. The post hoc contrast with T4 is kept and reported as post hoc.

## D7. GRADE: starting level and thresholds (2026-10-18)

- **Planned (§17):** GRADE for each primary correlate, adapted for correlational evidence as in the misophonia review; the domains and their criteria in words (risk of bias: share of weight from samples rated "no" on items 1, 3 or 6; inconsistency: prediction interval crossing zero or spanning small and large associations; imprecision: CI including both r < .10 and r > .30; indirectness: few regions, mostly students; publication bias).
- **Set when rating, after the pooled results were known:**
  - Start: high certainty, as for prognostic-factor associations from observational studies (Foroutan et al., 2020, https://doi.org/10.1016/j.jclinepi.2019.12.023) and as in the misophonia review; one level down for each serious domain.
  - Risk of bias: more than half of the inverse-variance weight from samples rated "no" on item 1, 3 or 6.
  - Inconsistency: 95% prediction interval crossing zero.
  - Imprecision: 95% CI including both |r| < .10 and |r| > .30 (for a negative correlation, the CI of −r).
  - Indirectness: fewer than three regions, or more than 75% of samples of university students.
  - Publication bias: with k ≥ 10, Egger-type test (CHE, CR2) p < .10 or a selection-model likelihood-ratio test p < .10.
- Rules and inputs: `analysis/results/grade_inputs.csv`, `manuscript/make_tables.py` (Table 3 since the revision).
- **Revision (2026-12-18, post hoc):** imprecision also when a CI limit reaches zero (|limit| < .01), so that an association the text calls inconclusive is rated accordingly; this downgrades self-esteem (CI −0.23 to −0.002) to very low.
- **Effect:** certainty ratings follow fixed rules; the thresholds were set after the pooled results were known (stated as such).

## D8. Benchmark against Huang (2022) not done (2026-10-18)

- **Planned (§15b):** pooled r for depression, anxiety, stress and loneliness set beside the problematic social media use estimates of Huang (2022), https://doi.org/10.1177/0020764020978434, descriptively.
- **Not done:** the article is closed (Unpaywall and OpenAlex: no open copy, 2026-10-17/18) and the abstract gives no coefficients. Under the first round's rule of open-access sources only (before D12), the numbers could not be taken from the source; second-hand values are not used. The comparison was not added in the revision, because the review's own estimates do not depend on it.
- **Effect:** none on the pooled results; the comparison is dropped from the Discussion.

## D9. OSF-hosted records retrieved after the OSF outage (2026-10-18)

- **Planned (§11b):** open-access full texts of every report sent to full-text screening.
- **What happened:** OSF was down for a cloud migration from 16 October 2026 (D1); the 46 records hosted on OSF (DOIs 10.17605/osf.io and 10.31234/osf.io) could not be retrieved on 17 October and were counted as not retrieved. OSF came back early (status page: migration completed; checked 18 October 2026, 06:49 UTC), before the manuscript was submitted.
- **Done on 18 October 2026:**
  - `fulltext/fetch_oa.py --only` (the 46 records): 7 PDFs. Two PsyArXiv preprints and one OSF project file were Word manuscripts, downloaded from their OSF download links and converted like R1's manual files.
  - 28 records were OSF registrations (preregistration forms) without a report; their full text is the registration form, taken from the OSF API (`fulltext/fetch_osf_registrations.py`).
  - 8 records were OSF projects with data or analysis files only and no report: not retrieved.
  - AI proposals with the frozen full-text prompt v1.0 (`fulltext/llm/ft_osf_2026-10-18.jsonl`); R1 decides every report (`fulltext/decisions/ft_R1_13.md`). Eligible reports go through the frozen extraction prompt v1.0 and R1's verification like all others; the analysis, tables, supplement and manuscript are then updated.
- **Effect on the review:** the PRISMA counts change; any newly eligible study enters all analyses.

## D10. Update search for the revision (2026-12-14)

- **Planned (§9, §10):** one search before screening, with the registered sources and terms.
- **Why:** Psychiatry Research, Major Revision (PSY-D-26-04963, 2026-12-14). Reviewer 3 asked to update the search before resubmission and to broaden it (items 6 and 13); the AI Attachment Scale paper (Kasturiratna and Hartanto, 2026, https://doi.org/10.1016/j.chbr.2025.100912) is not in the 16 October records: attachment words were not among the dependence terms.
- **Done:** the original search (`search/search.py`, unchanged queries) rerun into `search/runs/2026-12-14-update/`, plus `search/search_update.py`: Scopus (Scopus Search API, title-abstract-keywords; abstracts taken from OpenAlex by DOI), ERIC (education), and attachment and emotional-reliance phrases (`ATT_PHRASES`, with the measurement filter used for over-reliance) in PubMed, Europe PMC, OpenAlex and Semantic Scholar. `search/dedup.py` (new sources added to `SOURCE_ORDER`), then `search/update_new.py` keeps the records not seen in the 16 October run or among the 33 citation-chase records (IDs R7001...).
- **Screening of the new records:** the same two frozen AI passes and the same rules for R1 as in the original screening.
- **Citation searching for the added studies (2026-12-18, audit B9):** `search/citation_chase.py --revision` on the reports eligible after the consensus that were not seeds in October, plus the seven reviews again; 3,665 new records, 29 with the D2 topic filter (`search/runs/2026-12-18-citations/`, IDs R9001... via `chase_records.py --first-id 9001`), sought in full text (`fulltext/decisions/ft_R1_28.md`). Result: 15 obtained; one study included (R9026, ST227: a single-item dependence measure, typed T2, with GenAI-attributed procrastination; extraction verified by R1, `extraction/verify_revision2/`); R9014 excluded for suspected fabricated data; 14 not obtained.
- **AI Attachment Scale:** the normative-regard subscale (politeness toward AI) is not extracted as a dependence measure (R1, 2026-12-16; `extraction/make_study_map.py`, AIAS_NOTE).
- **Effect:** more studies; every count, analysis, table and figure is updated. PsycINFO and Web of Science were not searched (Discussion 4.4).

## D11. Two additional human coders, R2 and R3 (2026-12-14)

- **Planned (§11b, §11c):** R1 makes every human decision, with AI drafts; no second human reviewer.
- **Why:** all four reviewers objected that one human (R1) made every decision.
- **Done:** two clinical psychology master's students (R2, R3) repeat R1's human decisions blind to AI labels, AI proposals, R1's decisions and each other's work, with packets from `revision/coders.py` (same seeded random order for both): instrument-family types (total and subscales), full-text eligibility, effect-size values, n and location, six AXIS items, and title/abstract screening. Both work from the top of each file; the minimum, fixed before they start, is every instrument family, 20% of the full texts and samples and 10% of the title/abstract records, so the coded part is a random sample. The first items of each file are practice items, discussed with R1 and excluded from agreement statistics. No AI tools for decisions (machine translation allowed). Agreement: Cohen's κ for each pair and Fleiss' κ for the three raters; disagreements resolved by discussion, with the third rater deciding a tie; final decisions and their changes are reported.
- **Packets (2026-12-15):** the first packet already holds the 1,446 new title/abstract records of the update search (D10) and the 122 full texts retrieved for the revision (D12): 6,502 records, 631 full texts, 127 samples, 69 instrument families. A second packet follows with the full texts of update records that pass screening and with the samples and instrument families of newly included studies.
- **Part 2 (2026-12-17):** added to the same packets, part-1 files unchanged (md5): 43 instrument families added since part 1, 144 reports R1 assessed in full text since part 1 (update search, reviewer 3's works, author replies) and the 106 samples added in the revision (S128–S233), each in its own seeded random order; IDs of both parts in `revision/packet_ids.json`. Two ad hoc scales that R1 defined while verifying extraction (ADHOC_R0598_1, ADHOC_R1165_1, no instrument mention of their own) are outside the type task; their pairs are in the extraction task.
- **Returned (2026-12-17):** R2 and R3 worked separately (confirmed by R1); both met the minimum. Agreement before discussion is in `revision/agreement/summary.md`; disagreements that can change a decision go to a discussion of all three (`revision/discussion/discussion_01.md`); where R1 agrees with one coder, the majority stands (tie rule above).
- **Discussion (2026-12-18):** R1, R2 and R3 resolved 46 items and rules in `revision/discussion/discussion_01.md`; the decisions are encoded in `revision/consensus/` (fulltext.csv, types.csv, types_extra.csv, data.csv, axis.csv) and applied by `extraction/common.py`, `extraction/instrument_types_md.py` and `extraction/merge_revision.py`. Changes to R1's decisions: six full-text decisions (R1278: suspected fabricated data, like R7104, R7856 and R8265 that R1 had already excluded; R2603: baseline correlation not identifiable in a 14-week intervention; R2872 and R4323: creative and work self-efficacy are outside the frozen construct dictionary, which defines self-efficacy as general or academic; R2325 and R2935 for the same reason: self-efficacy counts only when general or academic); 28 instrument types changed and the 12-item CAIDS revision typed apart (CAIDS12, T4); one effect sign corrected (S068, minus lost in text extraction; no other case in a scan of all included reports); samples S061, S066, S086, S112, S169 and effect E0048 removed; four AXIS ratings changed. Suspected fabricated data is reported as its own exclusion reason (5 reports of 4 studies: R1278, R7104 with its duplicate R7105, R7856, R8265). The AXIS memo given to R2 and R3 shortened the frozen definitions in `forms/rob.md` (item 3: a validation in the same paper counts; item 6: not reported = unclear), which explains most disagreements on items 3 and 6; the frozen definitions were kept. Two records R1 had excluded at title/abstract and both coders would pass go to full text (rule: one rater passing is enough), `fulltext/decisions/ft_R1_25.md`. **2026-12-18 (audit A7):** the same rule applied to all 16 records R1 excluded and at least one coder would pass: the other 14 are sought in full text too (`revision/o1_records.json`, `fulltext/decisions/ft_R1_26.md`, `ft_R1_27.md`). Result: 9 obtained, all ineligible (R2207 and R4085 for suspected fabricated data), 5 not obtained (R1 did not download them by hand).
- **Sign check (2026-12-18, audit B2):** `revision/sign_check.py` compared every correlation's sign with the report text; besides S068, only S230 (R8226) was flagged with a real problem: its correlation table is cut off on the left in the PDF, so the signs of three subscale correlations (E0750–E0752) cannot be read; they were removed (Claude's proposal, R1 did not object).
- **Effect:** inter-rater agreement replaces the single-reviewer limitation; decisions changed by consensus enter all analyses.

## D12. More routes to full texts and missing correlations (2026-12-14)

- **Planned (§11b):** open-access full texts only; authors were not contacted (R1's decision, 2026-10-17).
- **Why changed:** reviewers 1, 3 and 4 asked for further retrieval routes for the 591 reports not retrieved in the first round; of the 588 without a usable copy, R1 had labelled 185 "include" at title/abstract.
- **Done:**
  1. a second automated open-access pass on 14 December 2026 (`fulltext/fetch_oa.py`, same sources; log `fulltext/fetch_run_2026-12-14.log`, the October log kept as `fulltext/retrieval_log_2026-10-18.csv`): 60 more reports (24 labelled "include");
  2. R1 downloads by hand, in a browser, the open-access reports that publisher sites refuse to scripts (`fulltext/MANUAL_PDFS.md`; imported with `fetch_oa.py --import-manual`);
  3. R1 e-mails the corresponding authors of the remaining reports labelled "include" (full text) and of the reports excluded only for missing zero-order correlations (E4), and uses ResearchGate requests (`revision/author_requests.py` → `revision/author_requests.md`). Replies received before the analysis is rerun enter the review; the cut-off date is reported. R1's decision of 2026-12-15: requests go to a shortlist of 30 authors (20 full texts, 10 zero-order correlations), chosen by a rule fixed before any reply (`revision/author_requests_top.py`: primary correlate named in the title or abstract, both AI passes "include", recency; conference abstract books skipped; one e-mail per corresponding author); reports labelled "unsure" are not pursued by hand or by e-mail. R1 sent the 18 e-mails with a known address on 2026-12-15 (22:26-22:32 Almaty time; 9 full-text requests, 9 requests for zero-order correlations); the other 12 shortlisted reports had no public address and ResearchGate limited R1 to a few requests (one, R2297, went out). Replies received by 2026-12-25 were to enter the review; the revision was submitted on 2026-12-19, so the cut-off became that date: three authors sent full texts (R0497, R1180, R1346; R1180 and R1346 included), and none of the nine requests for zero-order correlations was answered.
  4. one report retrieved by hand had no text layer (R3703, a scanned Korean article): Claude transcribed the pages it
     needed (abstract, Study 3 methods and results, Tables 12-14) from the page images into `fulltext/transcriptions/R3703.txt`,
     which then went through the same frozen full-text prompt and R1's decision;
  5. retrieved and not-retrieved reports are compared on the characteristics known from the records (title/abstract label, abstract present, correlate named, year, language, DOI, journal article).
- **Effect:** more reports assessed and, probably, more studies; new reports go through the same frozen full-text and extraction prompts and R1's decisions, with R2 and R3 on their share (D11).
