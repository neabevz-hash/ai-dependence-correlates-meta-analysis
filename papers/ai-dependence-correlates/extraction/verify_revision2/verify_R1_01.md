# Проверка выписывания — файл 1 из 1

Черновик заполнил ИИ (Claude Opus 5.5) по полному тексту; у каждого значения указано место и цитата. Проверяете вы, один проход.

**Как проверять выборку:**
1. Откройте полный текст по ссылке у исследования.
2. **Ключевые числа** — сверить с таблицей корреляций статьи всегда: в таблице эффектов шкала ИИ и её часть, коррелят, r, n, тип статистики; под таблицей n_analysed, population, sampling, ai_system.
3. Остальные поля и пункты риска смещения: проверить, что значение есть в цитате и место указано верно.
4. Неверное — исправьте строкой в блоке «Правки» этой выборки (по одной правке на строку):
   - `n_analysed = 412`, `sampling = convenience` — поле выборки;
   - `E3.value = -.21`, `E3.correlate_construct = stress`, `E3.n = 398` — поле эффекта E3;
   - `E3 удалить` — убрать эффект (например, частная корреляция или коррелят не из словаря);
   - `+ эффект: exposure_family=DAI; exposure_part=total; correlate_construct=loneliness; correlate_instrument=UCLA-3; stat_type=pearson; value=.24; n=412; wave=1; location=Table 2` — добавить пропущенный эффект;
   - `rob_3 = no` — пункт риска смещения;
   - `выборка удалить: причина` — если это не отдельная выборка или её нельзя брать;
   - после `#` — комментарий для Claude.
5. Когда выборка проверена, напишите `да` после «Проверено:».

**Подсказки в файле:** «⚠ Проверка скриптом» — места, где скрипт нашёл повод присмотреться: r вне [−1; 1]; n эффекта не равно n выборки; коррелят со шкалой «наоборот» (знак перевернём в анализе); часть шкалы не из списка семейства; число не встретилось в независимом проходе ИИ по полному тексту (на этапе решений о включении) или наоборот — там было, а здесь нет. «Расхождения в тексте» — ошибки самих авторов, которые нашёл ИИ; в этом случае ИИ берёт числа из таблицы.

**Тип статистики:** pearson, spearman; latent — корреляция латентных переменных (таблица Форнелла — Ларкера, корреляции факторов); beta_single_predictor — β регрессии с одним предиктором; converted_or / converted_d — сравнение групп, переведём в r. Частные корреляции, β с несколькими предикторами, пути SEM и HTMT не выписываем.
**Конструкты коррелятов** (`forms/construct_dictionary.csv`): первичные — depression, anxiety, stress, loneliness, social_anxiety, self_esteem, procrastination; остальные вторичные. **Тип шкалы ИИ** в таблице — ваше решение по `instrument_types_R1.md`, для справки.
**population:** adolescents, university_students, employees, general_adults, clinical, mixed. **sampling:** probability, census, quota or online panel, convenience, snowball, NR. **ai_system:** general_chatbot, ai_companion, task_assistant, ai_unspecified, mixed.

---

## ST227 · Aishy 2026 · arXiv

Основной отчёт R9026: [текст](../../fulltext/text/R9026.txt) · [PDF](../../fulltext/pdf/R9026.pdf) — «When Do Students Turn to GenAI? Help-Seeking, Independent Effort, and Learning Practices in Computing Education» — [DOI](https://doi.org/10.48550/arxiv.2612.20604)
Не выписано ИИ: The follow-up semi-structured interview sample (N = 10, S1–S10) was not extracted. It was recruited by purposive and snowball sampling, analysed only qualitatively, and has no AI-dependence correlations.
Расхождения в тексте: The text (Section 3.4) says 17 Spearman correlations were run. Table 4 Panel A shows only 14 'selected' correlations, and Figure 8 shows all 17 pairs only graphically. Coefficients shown only in Figure 8 were not extracted. Section 4.2 reports that persistence (B4) had no significant link with dependency (C7f) (q = 0.119) but gives no rho; B4 is not an eligible correlate in any case. In the text, the B5b–C7f correlation is ρ = +0.359, q = 0.004; this matches Table 4 (q = 0.0041). Other C7f correlations in Table 4 (with C5f copying and C4 weekly usage) do not involve dictionary constructs and were not extracted. The Panel B Mann–Whitney comparison of C7f by help-seeking strategy (GenAI-first vs non-AI-first) is not a correlate comparison and was not extracted.
Заметка ИИ: There is one eligible effect: a single-item measure of GenAI dependence (C7f) correlated with a single GenAI-attributed procrastination item (B5b), Spearman rho = +0.359, n = 80. Both measures are ad hoc and have no reliability evidence. Age and gender were not collected or reported.

### ST227-1 · Undergraduate CSE/SE students, 11 universities, Bangladesh, online survey (N = 80)
Отчёты: R9026 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | other: single ad hoc item C7f 'Feel dependent on GenAI for assignments' · total (?) | **procrastination** · Ad hoc single item B5b 'More likely to postpone starting as… | spearman | **+0.359** | **80** | 1 | Table 4, Panel A, p. 17 | «B5b vs. C7f / Postpone ↔Dependency (+) / ρ = +0.359 / 0.0011 / 0.0041» |

- E1: заметка: Both variables are single 5-point Likert items. The correlate item asks whether GenAI made the student more likely to postpone assignments, so it is an AI-attributed perceived change rather than trait procrastination. Raw p = 0.0011, BH-FDR q = 0.0041. Computed after item-mean imputation of <3% mis…

**⚠ Проверка скриптом (обратите внимание):**
- E1: шкала ИИ не из списка семейств: напишите, какая это шкала

**Ключевые поля выборки:**
- **n_analysed: 80** — Table 4, p. 17 — «Exploratory Spearman rank correlations and Mann–Whitney U group comparisons with Benjamini–Hochberg FDR q-values across 23 tests (n = 80; n = 79 for B4 correlations)»
- **population: university_students** — Section 3.1, p. 7 — «Respondents were enrolled in BSc in CSE (92.5%, n = 74) or BSc in Software Engineering (7.5%, n = 6)»
- **sampling: convenience** — Section 3.1, p. 7 — «Survey participants were recruited through non-probabilistic convenience sampling entirely online via Google Forms»
- **ai_system: general_chatbot** — Section 4.1, p. 9; Table 3 item C7f, p. 10 — «ChatGPT was nearly ubiquitous (96.3%, n = 77), followed by Google Gemini (71.3%, n = 57), GitHub or Microsoft Copilot (40.0%, n = 32), Claude (28.7%, n = 23), Perplexity (27.5%, n = 22), and Cursor (15.0%, n = 12)»

**Остальные поля:**
- country: BGD — Section 3.1, p. 7 — «yielded an analytic sample of N = 80 students spanning 11 public and private universities in Bangladesh»
- data_years: 2025-2026 (survey and interviews together, December 2025 to April 2026; survey-only dates not given) — Section 3, p. 6 — «Across both phases, data collection spanned five months from December 2025 to April 2026»
- design: cross-sectional — Section 6, p. 23 — «this study relies on self-reported survey and interview data collected at one point in time»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: NR — Section 6, p. 23 — «The survey also lacks gender and socioeconomic data for subgroup comparisons.»
- mode: online — Section 3.1, p. 7 — «recruited through non-probabilistic convenience sampling entirely online via Google Forms»
- attention_checks: yes — Section 3.4, p. 8; Section 4.2, p. 14 — «These Mann–Whitney results remained robust in sensitivity checks excluding one suspected duplicate and two straight-lining cases (N = 77»
- pub_status: preprint — Page 1 — «arXiv:2612.20604v1 [cs.HC] 13 Dec 2026»
- language: English — Section 3.2, p. 7 — «The author-developed English questionnaire was informed by computing-education and cognitive-offloading literature»
- funding_coi: NR (no funding or conflict-of-interest statement; IRB approval reported) — Section 3.5, p. 9 — «The study received formal Institutional Review Board (IRB) approval prior to data collection.»
- notes: Found by citation searching for the revision (2026-12-18). R1's full-text note: a single item (C7f, 'Feel dependent on GenAI for assignments') meets I1 as in R4825/S120; procrastination item B5b; Spearman rho in Table 4 Panel A. The AI-dependence exposure is the single 5-point Likert item C7f. The procrastination correlate B5b is an ad hoc single item that attributes postponement to GenAI ('More likely to postpone starting assignments' because of GenAI). Missing items (<3%) were imputed with rounded item means. Two blank entries were excluded (82 -> 80). One suspected duplicate and two straig…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability convenience sample recruited online through mailing lists and student groups. — Section 3.1, p. 7 — «Survey participants were recruited through non-probabilistic convenience sampling entirely online via Google Forms, distributed across departmental mailing lis…»
2. отклик: **unclear** — Only raw submissions (82) are reported. There is no denominator of invited students, so no response rate can be calculated. — Section 3.1, p. 7 — «Excluding two completely blank entries from 82 raw submissions yielded an analytic sample of N = 80 students»
3. валидная шкала зависимости от ИИ: **no** — AI dependence is one author-developed item (C7f). The questionnaire was only pilot-tested for clarity, with no psychometric validation. — Section 3.2, p. 7; Table 3, p. 10 — «The author-developed English questionnaire ... pilot-tested with five undergraduate students prior to deployment to refine item clarity. ... C7f Feel dependent…»
4. надёжность шкалы ИИ в выборке: **unclear** — Single-item measure, so no alpha or omega can be or was reported. — Table 3, p. 10 — «C7f Feel dependent on GenAI for as-signments 23.8% (19) 31.3% (25) 45.0% (36) 3.31 ± 1.13»
5. валидные шкалы коррелятов: **no** — Procrastination is measured with one ad hoc, author-developed item (B5b) that attributes postponement to GenAI. — Table 3, p. 10 — «B5b More likely to postpone starting assignments 37.5% (30) 22.5% (18) 40.0% (32) 3.00 ± 1.21»
6. качество данных: **yes** — Blank entries were excluded, and a suspected duplicate and straight-lining cases were identified. However, the flagged cases stayed in the analytic N = 80 used for the correlations; they were excluded only in the Mann–W… — Section 3.4, p. 8; Section 4.2, p. 14 — «sensitivity checks excluding one suspected duplicate and two straight-lining cases (N = 77: B6a p = 0.0043, B6b p = 0.0112, C5f p = 0.0119)»

Правки:
- E1.exposure_family = ADHOC_R9026_1 # single 5-pt Likert item C7f ("Feel dependent on GenAI for assignments", Table 3 p. 10), 100% printed verbatim, academic assignment/task reliance without addiction or emotional items -> T2 (per ADHOC_R2759_1 precedent; requires ADHOC_R9026_1,total,T2 in instruments.csv)
- rob_6 = unclear # only 2 completely blank entries excluded in analytic N = 80 (82 -> 80, Section 3.1 p. 7; <3% item missingness imputed, Section 3.4 p. 8); 1 suspected duplicate and 2 straight-lining cases stayed in N = 80 used for Table 4 Panel A correlations and were excluded only in Mann-Whitney sensitivity checks (N = 77, Section 4.2 p. 14); no attention checks reported
- attention_checks = NR # no attention checks or main-sample careless-response exclusion reported; duplicate/straight-lining check used only in N = 77 Mann-Whitney sensitivity analysis (Section 4.2 p. 14)

Проверено: да

