# Проверка выписывания — файл 5 из 11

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

## ST164 · Yang 2026 · International Journal of Adolescence and Youth

Основной отчёт R2759: [текст](../../fulltext/text/R2759.txt) · [PDF](../../fulltext/pdf/R2759.pdf) — «Associations between frequent and excessive generative AI chatbot use and common mental health problems in college students: examining academic and social mech…» — [DOI](https://doi.org/10.1080/02673843.2026.2703815)
Расхождения в тексте: (1) In the Discussion (p. 9), both frequent and excessive use are said to be associated with academic stress. In Table 3, frequent use correlates with academic stress at r = 0.081, which is not significant. In the SEM the frequent-use path is β = 0.081, p = 0.050. (2) The Discussion (p. 10) says excessive use was 'not directly associated with depression or anxiety'. This refers to SEM direct paths. The zero-order correlations in Table 3 are significant (addiction–depression 0.176, addiction–anxiety 0.168, dependency–depression 0.123, dependency–anxiety 0.112). (3) In the Results text the correlations match Table 3. (4) Table 1 gives Science as 107 (19.1%); the text says 19.2%. (5) In Table 2, the β and SE columns are identical for Years 3–6 (e.g., Year 3 β 0.849, SE 0.849), which looks like a typesetting error; Table 2 was not extracted. (6) The ethics reference is Ref.#009-24, but data…
Заметка ИИ: Exposure: two single items (addiction, dependency) from the Abbas et al. (2024) usage scale. No zero-order correlation is reported for a combined excessive-use 'total', so no 'total' row was extracted. The 6-item frequency-of-use score (Table 3 row 1; correlations with loneliness 0.159, depression 0.125, anxiety 0.114, academic stress 0.081, self-efficacy 0.049) is outside the instrument family and was not extracted. The reviewer may want to confirm this decision.

### ST164-1 · University students, Hong Kong and Beijing (CHN), n=560
Отчёты: R2759 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R2759_1 · Single item: addiction ("I am addicted to generat… (T1) | **self_efficacy** · Academic Self-efficacy Scale (Imperial College London; adap… | pearson | **0.020** | **560** | 1 | Table 3, Page 9 | «4 Academic self-efficacy / 0.049 / 0.020 / −0.023 / –» |
| E2 | ADHOC_R2759_1 · Single item: addiction ("I am addicted to generat… (T1) | **academic_stress** · PSS-10 adapted for academic stress | pearson | **0.154** | **560** | 1 | Table 3, Page 9 | «5 Academic stress / 0.081 / 0.154*** / 0.119** / −0.382***» |
| E3 | ADHOC_R2759_1 · Single item: addiction ("I am addicted to generat… (T1) | **loneliness** · 3-item UCLA Loneliness Scale | pearson | **0.214** | **560** | 1 | Table 3, Page 9 | «6 Loneliness / 0.159*** / 0.214*** / 0.238*** / −0.308***» |
| E4 | ADHOC_R2759_1 · Single item: addiction ("I am addicted to generat… (T1) | **depression** · PHQ-9 | pearson | **0.176** | **560** | 1 | Table 3, Page 9 | «7 Depressive symptoms / 0.125** / 0.176*** / 0.123** / 0.016» |
| E5 | ADHOC_R2759_1 · Single item: addiction ("I am addicted to generat… (T1) | **anxiety** · GAD-7 | pearson | **0.168** | **560** | 1 | Table 3, Page 9 | «8 Anxiety symptoms / 0.114** / 0.168*** / 0.112** / −0.012» |
| E6 | ADHOC_R2759_1 · Single item: dependency ("I rely on generative AI… (T2) | **self_efficacy** · Academic Self-efficacy Scale (Imperial College London; adap… | pearson | **−0.023** | **560** | 1 | Table 3, Page 9 | «4 Academic self-efficacy / 0.049 / 0.020 / −0.023 / –» |
| E7 | ADHOC_R2759_1 · Single item: dependency ("I rely on generative AI… (T2) | **academic_stress** · PSS-10 adapted for academic stress | pearson | **0.119** | **560** | 1 | Table 3, Page 9 | «5 Academic stress / 0.081 / 0.154*** / 0.119** / −0.382***» |
| E8 | ADHOC_R2759_1 · Single item: dependency ("I rely on generative AI… (T2) | **loneliness** · 3-item UCLA Loneliness Scale | pearson | **0.238** | **560** | 1 | Table 3, Page 9 | «6 Loneliness / 0.159*** / 0.214*** / 0.238*** / −0.308***» |
| E9 | ADHOC_R2759_1 · Single item: dependency ("I rely on generative AI… (T2) | **depression** · PHQ-9 | pearson | **0.123** | **560** | 1 | Table 3, Page 9 | «7 Depressive symptoms / 0.125** / 0.176*** / 0.123** / 0.016» |
| E10 | ADHOC_R2759_1 · Single item: dependency ("I rely on generative AI… (T2) | **anxiety** · GAD-7 | pearson | **0.112** | **560** | 1 | Table 3, Page 9 | «8 Anxiety symptoms / 0.114** / 0.168*** / 0.112** / −0.012» |

- E1: α ИИ NR, α коррелята 0.877; заметка: Single item; the scale alpha 0.933 covers all 8 items.
- E2: α ИИ NR, α коррелята 0.786
- E3: α ИИ NR, α коррелята 0.867
- E4: α ИИ NR, α коррелята 0.946
- E5: α ИИ NR, α коррелята 0.959
- E6: α ИИ NR, α коррелята 0.877; заметка: Single item; the scale alpha 0.933 covers all 8 items.
- E7: α ИИ NR, α коррелята 0.786
- E8: α ИИ NR, α коррелята 0.867
- E9: α ИИ NR, α коррелята 0.946
- E10: α ИИ NR, α коррелята 0.959

**Ключевые поля выборки:**
- **n_analysed: 560** — Page 6, Sample characteristics; Table 1 — «The valid participants in the online survey were 560, with a mean age of 21.30 (3.27) years»
- **population: university_students** — Page 4-5, Participants and data collection — «Participants must be full-time undergraduate students who were 18 years of age or older»
- **sampling: convenience** — Page 4, Study design; Page 5, Participants — «Participants were recruited through mass mailings or social media. The survey link was distributed with an open invitation, and recipients were encouraged to forward the link to eligible peers (snowball sampling).»
- **ai_system: general_chatbot** — Page 6, Sample characteristics; Table 1 — «Most participants (n = 254, 45.4%) used ChatGPT, while some used Claude (13.9%), Kimi (7.5%), Doubao (7.3%), and PopAi (4.6%).»

**Остальные поля:**
- country: MULTI: HKG, CHN — Page 6, Results, Sample characteristics; Table 1 — «There were 419 (74.8%) participants from Hong Kong, and 25.2% were from mainland China.»
- data_years: 2023 — Page 5, Participants and data collection — «The formal collection was conducted from June to August 2023.»
- design: cross-sectional — Page 4, Study design and setting — «The cross-sectional survey with a convenience sampling was conducted in the universities of two regions: Hong Kong and Beijing, China.»
- clinical_group: NA — NA — «NA»
- age_mean: 21.30 — Page 6, Sample characteristics; Table 1 — «with a mean age of 21.30 (3.27) years»
- age_sd: 3.27 — Page 6, Sample characteristics; Table 1 — «with a mean age of 21.30 (3.27) years»
- age_min: NR (inclusion criterion: 18 years or older) — Page 4-5, Participants and data collection — «full-time undergraduate students who were 18 years of age or older»
- age_max: NR — NR — «NR»
- pct_female: 65.5 — Page 6, Sample characteristics; Table 1 — «including 186 (33.2%) males and 367 (65.5%) females»
- mode: online — Page 4, Study design and setting — «Data was obtained from an anonymous self-administered structured questionnaire on the widely-used online platforms (Qualtrics and Wenjuanxing).»
- attention_checks: NR — Page 5, Participants and data collection — «A total of 772 individuals initiated the survey, of whom 560 completed the survey (completion rate: 72.5%).»
- pub_status: journal — Page 1 — «International Journal of Adolescence and Youth, 31:1, 2703815, DOI: 10.1080/02673843.2026.2703815»
- language: English — Full text — «Associations between frequent and excessive generative AI chatbot use and common mental health problems in college students»
- funding_coi: No specific funding; no conflicts of interest reported — Page 12, Disclosure statement; Funding — «No potential conflict of interest was reported by the author(s). ... This research did not receive any specific grant from funding agencies in the public, comm…»
- notes: Exposure = two single items (addiction, dependency) taken from the 8-item generative AI chatbot usage scale (Abbas et al., 2024). The 6-item 'frequent generative AI chatbot use' score (Table 3 row 1) measures frequency of academic use, is not in the job's instrument family, and was not extracted. No zero-order correlation is reported for a combined 2-item excessive-use total; it was only modelled as a latent factor in SEM (paths not extracted). Alpha 0.933 is reported for the whole 8-item scale, not for the single items. HK and Beijing subsamples were analysed together, so they are one sample.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience/snowball sampling via mass mailings and social media on Qualtrics/Wenjuanxing. — Page 4-5, Methods — «Participants were recruited through mass mailings or social media. The survey link was distributed with an open invitation, and recipients were encouraged to f…»
2. отклик: **unclear** — The authors state the response rate cannot be calculated. Only a completion rate among those who started the survey (72.5%) is given, and non-responders were not compared. — Page 5, Participants and data collection — «the exact size of the distribution list and the response rate cannot be reliably calculated ... A total of 772 individuals initiated the survey, of whom 560 co…»
3. валидная шкала зависимости от ИИ: **no** — Dependence is measured with two single items (addiction, dependency). The authors say this is a preliminary proxy and not a validated construct. — Page 6, Data analysis; Page 12, Limitations — «Given the limited number of indicators, this construct should be interpreted as a preliminary proxy for excessive use rather than a fully validated latent cons…»
4. надёжность шкалы ИИ в выборке: **unclear** — The extracted scores are single items, so no reliability is reported for them. Alpha 0.933 is for the full 8-item usage scale, which mostly covers frequency of use. — Page 5, Measures — «All items were rated using a Likert 6-point scale, ranging from 1 (never) to 6 (always). ... The scale had good reliability in the current sample (ɑ = 0.933).»
5. валидные шкалы коррелятов: **yes** — PHQ-9, GAD-7 and UCLA-3 are published instruments. Academic self-efficacy uses a published scale (Imperial College, adapted from Harvard-Panorama). Academic stress uses the PSS-10 adapted to the academic context (Liu et… — Page 5-6, Measures — «The 10-item Perceived Stress Scale was adapted to assess perceived academic stress in college students (Liu et al., 2020).»
6. качество данных: **unclear** — No attention checks or careless-responding screening are reported. Only completers were analysed, and the eligibility screening question is not a data-quality check. — Page 5, Participants and data collection — «Students who answered 'no' were redirected to the end of the survey and were not included in the analytic sample.»

Правки:
- 

Проверено: да

---

## ST165 · Zhang 2026 · Acta Psychologica

Основной отчёт R2872: [текст](../../fulltext/text/R2872.txt) · [PDF](../../fulltext/pdf/R2872.pdf) — «Cognitive gains and addictive losses: The double-edged sword of Generative AI on employee creative thinking» — [DOI](https://doi.org/10.1016/j.actpsy.2026.107324)
Расхождения в тексте: Text (4.2) matches Table 2 for GAI addiction–creative self-efficacy (r = −0.152). Other inconsistencies: (1) Section 3.3 says correlation analysis was done "controlling for respondents' gender, age, education level, and job position", but Table 2 shows correlations that include these demographics, so the matrix looks zero-order; this is ambiguous. (2) Creative self-efficacy is described as a "6-point Likert scale, with a measurement range from 1 ... to 7". (3) Table 2 gives GAI Use–Industry as −0.124*** with p = 0.085, so the stars do not match the p-value. (4) Text gives 45% male/55% female; Table 1 gives 44.8/55.2. (5) Indirect-effect values differ between the text (H3 β = 0.205) and Table 4 (0.213 in the withdrawal model). The Appendix uses the label "Innovative self-efficacy" for creative self-efficacy. No coefficients appear only in figures.
Заметка ИИ: Only one eligible effect: the total GAI addiction score × creative self-efficacy. Withdrawal and tolerance subscales appear only in regressions (unstandardized betas from multivariable models), so they were not extracted. GAI use satisfaction and creative thinking fit no key in the construct dictionary.

### ST165-1 · Knowledge workers, China, Wenjuanxing online survey (n=194)
Отчёты: R2872 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R2872_1 · total (T1) | **self_efficacy** · Creative self-efficacy (Carmeli & Schaubroeck, 2007; adapte… | pearson | **−0.152** | **194** | 1 | Page 9, Table 2 (row 8, column 7); Page 8, 4.2 | «8.GAI Addiction / 0.145* / −0.100 / −0.029 / 0.138 / 0.073 / 0.050 / −0.152* ... (0.034)» |

- E1: α ИИ NR, α коррелята 0.824; заметка: CREATIVE self-efficacy (domain-specific); confirm it fits self_efficacy. Exposure is the combined 'GAI Addiction' score; total alpha NR (subscales .749/.747); no subscale correlations. Methods say correlations 'controlling for' demographics, but the matrix includes them, so treated as zero-order.

**Ключевые поля выборки:**
- **n_analysed: 194** — Page 9, Table 2 note — «Note: N = 194; *p < 0.05, **p < 0.01, ***p < 0.001.»
- **population: employees** — Page 7, 3.1 — «Respondents in technical, functional, and operational positions were retained.»
- **sampling: convenience** — Page 6-7, 3.1 Sample selection — «This study utilized the Wenjuanxing (wjx.com) survey platform ... employing purposive sampling to select knowledge workers as research subjects.»
- **ai_system: general_chatbot** — Page 7, 3.2.1 and Page 8, 3.2.3 — «"I use AI assistance to complete most of my work." ... "I would become very distressed if I were forbidden from using AI."»

**Остальные поля:**
- country: CHN — Page 1, Abstract — «A cross-sectional questionnaire survey was conducted among 194 knowledge workers in China.»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 8, 3.3 Data analysis — «This study employed a cross-sectional survey design and collected self-reported questionnaire data from knowledge workers.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 7, Table 1 — «Age 18–25 years 19 9.8 26–30 years 50 25.8 31–40 years 103 53.1»
- age_sd: NR — NA — «NR»
- age_min: NR — Page 7, Table 1 — «Age 18–25 years 19 9.8»
- age_max: NR — Page 7, Table 1 — «51–60 years 6 3.1»
- pct_female: 55.2 — Page 7, Table 1 — «Female 107 55.2»
- mode: online — Page 6-7, 3.1 — «This study utilized the Wenjuanxing (wjx.com) survey platform»
- attention_checks: yes — Page 7, 3.1 — «questionnaires with excessively short or long completion times were eliminated. Finally, those with overly patterned responses were removed, leaving 194 valid …»
- pub_status: journal — Page 1 — «Acta Psychologica 268 (2026) 107324»
- language: English — Full text — «Cognitive gains and addictive losses: The double-edged sword of Generative AI on employee creative thinking»
- funding_coi: National Natural Science Foundation of China (72504005, 72172002); Philosophy and Social Sciences Planned Project of Anhui Province; authors declare no conflicts of interest — Page 13, Funding sources; Declaration of competing interest — «This work was supported by the National Natural Science Foundation of China [grant numbers 72504005, 72172002] ... The authors declared no potential conflicts …»
- notes: Questionnaire distributed in two phases (phase 1: GAI use and GAI use satisfaction; phase 2: creative self-efficacy, GAI addiction, creative thinking); time lag not reported; authors describe design as cross-sectional. 230 collected, 194 valid. Age only in categories (78.9% aged 26–40). AI system described only as Generative AI (GAI) / 'AI'; coded general_chatbot as unspecified generative AI—reviewer may prefer ai_unspecified. Other variables (GAI use, GAI use satisfaction, creative thinking) are not dictionary constructs and were not extracted.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive online recruitment via the Wenjuanxing platform — Page 6-7, 3.1 — «This study utilized the Wenjuanxing (wjx.com) survey platform ... employing purposive sampling to select knowledge workers»
2. отклик: **unclear** — Number invited not reported; 84.35% is the share of collected questionnaires kept after screening, not a response rate — Page 7, 3.1 — «Ultimately, 230 questionnaires were collected. ... leaving 194 valid questionnaires, for an effective rate of 84.35%.»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from a published scale (Kim et al., 2014, smartphone addiction proneness scale), keeping only the withdrawal and tolerance dimensions; CFA/CR reported in this sample. Caveat: the authors note it was not validate… — Page 8, 3.2.3; Page 13, Limitations — «Adapted and translated based on the smartphone addiction scale compiled by Kim, Lee, et al. ... this study retained only the two dimensions of withdrawal and t…»
4. надёжность шкалы ИИ в выборке: **yes** — Subscale alphas .749 and .747 (≥ .70); alpha for the total score not reported — Page 8, 3.2.3 — «The Cronbach's α coefficient for the withdrawal and tolerance dimensions were 0.749 and 0.747.»
5. валидные шкалы коррелятов: **yes** — Creative self-efficacy measured with a published scale (Carmeli & Schaubroeck 2007, based on the NGSE) — Page 8, 3.2.2 — «Adopted and translated from the scale adapted for creativity by Carmeli and Schaubroeck ... based on the New General Self-Efficacy Scale (NGSE)»
6. качество данных: **yes** — Screening on completion time and patterned responses — Page 7, 3.1 — «questionnaires with excessively short or long completion times were eliminated. Finally, those with overly patterned responses were removed»

Правки:
- # verified rob_4=yes per Sec 4.1 p.8 alpha range 0.747-0.903 across all variables (>=.70, consistent with S063 precedent) + subscales .749/.747; Creative SE -> self_efficacy matches S053/S095

Проверено: да

---

## ST166 · Acosta-Enriquez 2025 · Computers and Education Artificial Intelligence

Основной отчёт R3060: [текст](../../fulltext/text/R3060.txt) · [PDF](../../fulltext/pdf/R3060.pdf) — «The mediating role of academic stress, critical thinking and performance expectations in the influence of academic self-efficacy on AI dependence: Case study i…» — [DOI](https://doi.org/10.1016/j.caeai.2025.100381)
Расхождения в тексте: Table 1 is labelled n=676, but the groups do not add up to 676: gender 365+310=675, university type 334+341=675, age categories 673. The report says EFA used half the sample (338) and CFA 'the remaining sample'. So it is unclear whether the Table 3 construct correlations use n=676 or about 338. The AS–AID correlation is positive (0.711) and the AS–AST correlation is positive (0.541), but the literature review frames both relationships as negative. Table 3 has a single HTMT column whose pairings are unclear; it was not extracted. Table 5: H4 and H5 have 95% percentile intervals that include zero but p=0.000; the H2 interval excludes zero (p=.003) but it is labelled 'Rejected'. The text gives an SRMR threshold of <0.85 and calls d_ULS/d_G 'statistically significant (p > 0.05)'. The subgroup invariance test reports ΔCFI and a χ2 alongside PLS-SEM. No coefficients appear only in figures (Fi…
Заметка ИИ: There is one sample. Only latent (Fornell-Larcker) correlations are available; no observed correlation matrix is reported. Path coefficients and HTMT ratios were not extracted.

### ST166-1 · University students, six universities, northern Peru (n=676)
Отчёты: R3060 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ZHANG5 · total (T4) | **self_efficacy** · ASAIDAS Academic self-efficacy (AS), 7 items | latent | **0.711** | **676** | 1 | Page 6, Table 3 (Fornell-Larcker matrix) | «AS 0.968 0.969 0.974 – 0.711 0.917 ... 0.745» |
| E2 | ZHANG5 · total (T4) | **academic_stress** · ASAIDAS Academic stress (AST), 5 items retained (AST1 remov… | latent | **0.480** | **676** | 1 | Page 6, Table 3 (Fornell-Larcker matrix) | «AST 0.868 0.877 0.904 0.293 0.480 0.541 0.809 ... 0.581» |

- E1: α ИИ 0.935, α коррелята 0.968; заметка: PLS-SEM construct correlation (Fornell-Larcker table). The sign is positive, although the literature review frames the relationship as negative. n may be about 338 if computed on the CFA half-sample; the report is unclear. HTMT 0.745 not extracted.
- E2: α ИИ 0.935, α коррелята 0.868; заметка: PLS-SEM construct correlation (Fornell-Larcker table). n may be about 338 if computed on the CFA half-sample; the report is unclear. HTMT not extracted.

**Ключевые поля выборки:**
- **n_analysed: 676** — Page 4, Table 1 — «Description of the sample's sociodemographic characteristics (n = 676).»
- **population: university_students** — Page 4, 2.4 Participants — «Six hundred and seventy-six university students from six public and private universities»
- **sampling: convenience** — Page 4, 2.4 Participants — «The sample was selected via nonprobabilistic convenience sampling, stratified by academic year and field of study»
- **ai_system: ai_unspecified** — Page 4, 2.4 Participants — «On the basis of the self-reported frequency of AI tool usage for academic tasks, 42.3% (286 participants) reported using AI tools daily»

**Остальные поля:**
- country: PER — Page 4, 2.4 Participants — «Six hundred and seventy-six university students from six public and private universities situated in northern Peru participated»
- data_years: 2024 — Page 6, 2.6 Statistical procedure — «Data collection was conducted over six months, from May to October 2024»
- design: cross-sectional — Page 1, Abstract — «analyzed via structural equation modeling (PLS-SEM) in a cross-sectional study that included 676 students»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 4, Table 1 — «Age fi % [18–20] 155 23.03 [21–23] 209 31.05»
- age_sd: NR — Page 4, Table 1 — «Age fi % [18–20] 155 23.03»
- age_min: 18 (lowest age category 18–20) — Page 4, Table 1 — «[18–20] 155 23.03»
- age_max: NR (highest category open: 33 or more) — Page 4, Table 1 — «[33 or more] 47 6.98»
- pct_female: 54.07 — Page 4, Table 1 — «Female 365 54.07 Male 310 45.93»
- mode: online — Page 5, 2.5 Instruments — «The ASAIDAS was implemented through Google Forms»
- attention_checks: NR — Page 6, 2.6 Statistical procedure — «Microsoft Excel was used for data cleansing and preprocessing, including the removal of missing values and incomplete surveys.»
- pub_status: journal — Page 1 — «Computers and Education: Artificial Intelligence 8 (2025) 100381»
- language: English — Page 1 — «The mediating role of academic stress, critical thinking and performance expectations in the influence of academic self-efficacy on AI dependence»
- funding_coi: Funding: not applicable; authors declare no competing interests — Page 9, Funding; Declaration of competing interest — «Funding Not applicable. ... The authors declare that they have no known competing financial interests or personal relationships»
- notes: The AI-dependence (AID) items are 5 items attributed to Zhang et al. (2024), used within the ASAIDAS. Only PLS-SEM construct correlations (Fornell-Larcker, Table 3) are reported; there is no observed correlation matrix. EFA used half the sample (338) and CFA the rest, so the n for Table 3 is uncertain. Participants received course credit.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Nonprobabilistic convenience sample recruited via institutional email and WhatsApp groups — Page 4, 2.4 Participants — «The sample was selected via nonprobabilistic convenience sampling»
2. отклик: **unclear** — No response rate reported — Page 6, 2.6 — «The instrument was distributed via two primary channels, institutional email and academic WhatsApp groups»
3. валидная шкала зависимости от ИИ: **yes** — AID 5 items attributed to Zhang et al. (2024); CFA loadings, AVE, reliability and discriminant validity reported in this report — Page 5, Table 2 — «AID1 0.884 0.018 0.000 0.795 AI dependency (AID) Zhang et al. (2024)»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .935 for AID in this sample — Page 6, Table 3 — «AID 0.935 0.936 0.951 0.589 0.892»
5. валидные шкалы коррелятов: **unclear** — Academic self-efficacy and academic stress are subscales of the newly assembled ASAIDAS; items are attributed to Zhang et al. (2024) and validated (CFA) in this report, but no published standalone instrument is named — Page 5, 2.5 Instruments; Table 2 — «The instrument was developed by adapting validated scales from prior research on attitudes toward AI in educational contexts»
6. качество данных: **unclear** — Only removal of missing values and incomplete surveys is reported; no attention checks or careless-responding screening — Page 6, 2.6 — «including the removal of missing values and incomplete surveys»

Правки:
- 

Проверено: да

---

## ST167 · Athar 2025 · Computers in Human Behavior Reports

Основной отчёт R3175: [текст](../../fulltext/text/R3175.txt) · [PDF](../../fulltext/pdf/R3175.pdf) — «The constructive, overreliant, and irresponsible use of artificial intelligence tools in academia: Personality correlates and implications for academic integri…» — [DOI](https://doi.org/10.1016/j.chbr.2025.100679)
Расхождения в тексте: The correlations in the text (p.6) match Table 3: Antagonism–Irresponsible .33; Disinhibition–Overreliant .41 and –Irresponsible .39; YPI-S CU–Irresponsible .41; II–Irresponsible .31; RSES .16 / −.20 / −.16. In the Discussion, Anankastia is called "negatively associated" with Irresponsible use. That rests only on the regression (β = −.20); the zero-order r is −.03. In Table 4, some p-values do not fit the t-values: - RSES→Overreliant: t = −2.70, p = .001 (would be about .008). - Disinhibition→Overreliant: t = 3.10, p < .001 (would be about .002). The text names JASP "version .19.2.0", but the reference list gives version 0.19.3. Table 2 reports both ω and α. Both are recorded in the alpha fields. No coefficients are shown only in figures. Fig. 2 shows CFA loadings, not correlations with correlates.
Заметка ИИ: Correlates in Table 3 that I did NOT extract, because they do not clearly fit a dictionary key (the reviewer should decide): - PID5BF+M domains. Negative Affectivity (possible key: neuroticism) has r = −.01 / .23 / .24 with Constructive / Overreliant / Irresponsible. The other domains are Detachment, Antagonism, Disinhibition, Anankastia and Psychoticism. The paper calls them "maladaptive variants" of the FFM traits. - YPI-S Grandiose-Manipulative, Callous-Unemotional and Impulsive-Irresponsible. These are psychopathy facets; II could be argued as impulsivity. Mapping RAAS Close and Depend to…

### ST167-1 · Iranian university students using AI tools for academic tasks, online convenience sample (n = 171)
Отчёты: R3175 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R3175_1 · Overreliant (items 5-11) (T2) | **self_esteem** · Rosenberg Self-Esteem Scale (RSES) | pearson | **−.20** | **171** | 1 | Page 7, Table 3 (row 16, column 2) | «16 Rosenberg Self-Esteem Scale / .16* / −.20** / −.16* / −.48**» |
| E2 | ADHOC_R3175_1 · Constructive (items 1-4) (T2) | **self_esteem** · Rosenberg Self-Esteem Scale (RSES) | pearson | **.16** | **171** | 1 | Page 7, Table 3 (row 16, column 1) | «16 Rosenberg Self-Esteem Scale / .16* / −.20** / −.16* / −.48**» |
| E3 | ADHOC_R3175_1 · Irresponsible (items 12-17; item 13 reversed) (T2) | **self_esteem** · Rosenberg Self-Esteem Scale (RSES) | pearson | **−.16** | **171** | 1 | Page 7, Table 3 (row 16, column 3) | «16 Rosenberg Self-Esteem Scale / .16* / −.20** / −.16* / −.48**» |
| E4 | ADHOC_R3175_1 · Overreliant (items 5-11) (T2) | **attachment_anxiety** · Revised Adult Attachment Scale (RAAS/AAS) Anxiety | pearson | **.22** | **171** | 1 | Page 7, Table 3 (row 15, column 2) | «15 AAS Anxiety / −.06 / .22** / .28** / .56**» |
| E5 | ADHOC_R3175_1 · Constructive (items 1-4) (T2) | **attachment_anxiety** · Revised Adult Attachment Scale (RAAS/AAS) Anxiety | pearson | **−.06** | **171** | 1 | Page 7, Table 3 (row 15, column 1) | «15 AAS Anxiety / −.06 / .22** / .28** / .56**» |
| E6 | ADHOC_R3175_1 · Irresponsible (items 12-17; item 13 reversed) (T2) | **attachment_anxiety** · Revised Adult Attachment Scale (RAAS/AAS) Anxiety | pearson | **.28** | **171** | 1 | Page 7, Table 3 (row 15, column 3) | «15 AAS Anxiety / −.06 / .22** / .28** / .56**» |
| E7 | ADHOC_R3175_1 · Overreliant (items 5-11) (T2) | **attachment_avoidance** · Revised Adult Attachment Scale (RAAS/AAS) Close | pearson | **−.04** | **171** | 1 | Page 7, Table 3 (row 13, column 2) | «13 AAS Close / .02 / −.04 / −.03 / −.26**» |
| E8 | ADHOC_R3175_1 · Constructive (items 1-4) (T2) | **attachment_avoidance** · Revised Adult Attachment Scale (RAAS/AAS) Close | pearson | **.02** | **171** | 1 | Page 7, Table 3 (row 13, column 1) | «13 AAS Close / .02 / −.04 / −.03 / −.26**» |
| E9 | ADHOC_R3175_1 · Irresponsible (items 12-17; item 13 reversed) (T2) | **attachment_avoidance** · Revised Adult Attachment Scale (RAAS/AAS) Close | pearson | **−.03** | **171** | 1 | Page 7, Table 3 (row 13, column 3) | «13 AAS Close / .02 / −.04 / −.03 / −.26**» |
| E10 | ADHOC_R3175_1 · Overreliant (items 5-11) (T2) | **attachment_avoidance** · Revised Adult Attachment Scale (RAAS/AAS) Depend | pearson | **−.06** | **171** | 1 | Page 7, Table 3 (row 14, column 2) | «14 AAS Depend / −.09 / −.06 / −.02 / −.37**» |
| E11 | ADHOC_R3175_1 · Constructive (items 1-4) (T2) | **attachment_avoidance** · Revised Adult Attachment Scale (RAAS/AAS) Depend | pearson | **−.09** | **171** | 1 | Page 7, Table 3 (row 14, column 1) | «14 AAS Depend / −.09 / −.06 / −.02 / −.37**» |
| E12 | ADHOC_R3175_1 · Irresponsible (items 12-17; item 13 reversed) (T2) | **attachment_avoidance** · Revised Adult Attachment Scale (RAAS/AAS) Depend | pearson | **−.02** | **171** | 1 | Page 7, Table 3 (row 14, column 3) | «14 AAS Depend / −.09 / −.06 / −.02 / −.37**» |

- E1: α ИИ α = .87; ω = .87, α коррелята α = .88; ω = .88; заметка: Matches text p.6: r = −.20
- E2: α ИИ α = .64; ω = .68, α коррелята α = .88; ω = .88; заметка: Constructive is adaptive use, not dependence. Extracted because it is a listed subscale.
- E3: α ИИ α = .61; ω = .58, α коррелята α = .88; ω = .88
- E4: α ИИ α = .87; ω = .87, α коррелята α = .83; ω = .84; заметка: RAAS (Collins, 1996) rather than ECR
- E5: α ИИ α = .64; ω = .68, α коррелята α = .83; ω = .84
- E6: α ИИ α = .61; ω = .58, α коррелята α = .83; ω = .84
- E7: **направление: reversed (Closeness = comfort with intimacy; higher = less avoidance)**; α ИИ α = .87; ω = .87, α коррелята α = .60; ω = .55; заметка: Mapping RAAS Close to attachment_avoidance (reversed) is a reviewer judgement. Close and Depend are not combined into an avoidance score in this report.
- E8: **направление: reversed (Closeness = comfort with intimacy; higher = less avoidance)**; α ИИ α = .64; ω = .68, α коррелята α = .60; ω = .55; заметка: Mapping to attachment_avoidance (reversed) is a reviewer judgement.
- E9: **направление: reversed (Closeness = comfort with intimacy; higher = less avoidance)**; α ИИ α = .61; ω = .58, α коррелята α = .60; ω = .55; заметка: Mapping to attachment_avoidance (reversed) is a reviewer judgement.
- E10: **направление: reversed (Dependence = comfort relying on others; higher = less avoidance)**; α ИИ α = .87; ω = .87, α коррелята α = .62; ω = .60; заметка: Mapping RAAS Depend to attachment_avoidance (reversed) is a reviewer judgement.
- E11: **направление: reversed (Dependence = comfort relying on others; higher = less avoidance)**; α ИИ α = .64; ω = .68, α коррелята α = .62; ω = .60; заметка: Mapping to attachment_avoidance (reversed) is a reviewer judgement.
- E12: **направление: reversed (Dependence = comfort relying on others; higher = less avoidance)**; α ИИ α = .61; ω = .58, α коррелята α = .62; ω = .60; заметка: Mapping to attachment_avoidance (reversed) is a reviewer judgement.

**⚠ Проверка скриптом (обратите внимание):**
- E2, E8, E9, E11, E12: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей
- E7, E8, E9, E10, E11, E12: шкала коррелята «наоборот» (знак перевернём в анализе): проверьте направление
- в независимом проходе были ещё числа: 0.05, 0.20, 0.23, 0.24, 0.27, 0.29, 0.39, 0.41 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 171** — Page 7, Table 3 — «Table 3 Correlations between study variables (n = 171).»
- **population: university_students** — Page 4, 2.1 Participants and procedure — «A total of 171 university students (M = 29.19, SD = 7.70; 64.33 % female)»
- **sampling: convenience** — Page 4, 2.1 Participants and procedure — «Participants were recruited online using a convenience sampling method»
- **ai_system: ai_unspecified** — Page 4, 2.1 Participants and procedure; Page 5, Table 1 — «have experience using AI tools for academic tasks, such as preparing manuscripts for journal submission, completing class pro­jects, or working on thesis research.»

**Остальные поля:**
- country: IRN — Page 4, 2.1 Participants and procedure — «The invitation link for the study was distributed to university students in Iran via social media platforms»
- data_years: 2023-2024 — Page 4, 2.1 Participants and procedure — «Participants were recruited online using a convenience sampling method between October 2023 and August 2024.»
- design: cross-sectional — Page 4, 2.1 Participants and procedure — «ranging in age from 18 to 52 years participated in this cross- sectional study»
- clinical_group: NA — NA — «NA»
- age_mean: 29.19 — Page 4, 2.1 Participants and procedure — «A total of 171 university students (M = 29.19, SD = 7.70; 64.33 % female)»
- age_sd: 7.70 — Page 4, 2.1 Participants and procedure — «A total of 171 university students (M = 29.19, SD = 7.70; 64.33 % female)»
- age_min: 18 — Page 4, 2.1 Participants and procedure — «ranging in age from 18 to 52 years»
- age_max: 52 — Page 4, 2.1 Participants and procedure — «ranging in age from 18 to 52 years»
- pct_female: 64.33 — Page 4, 2.1 Participants and procedure — «64.33 % female»
- mode: online — Page 4, 2.1 Participants and procedure — «Participants were recruited online ... Informed consent was obtained electroni­cally»
- attention_checks: NR — Page 4, 2.1 Participants and procedure — «The survey was structured in a way that required par­ticipants to answer all questions before submitting their responses, thereby ensuring that no data was mis…»
- pub_status: journal — Page 1, header — «Computers in Human Behavior Reports 18 (2025) 100679»
- language: English — Full text — «The constructive, overreliant, and irresponsible use of artificial intelligence tools in academia»
- funding_coi: No specific grant; author declares no competing interests. — Page 10, Funding/support; Declaration of competing interest — «This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.»
- notes: The AAUI was developed for this study and is validated only in this sample (CFA). Items 1 and 13 load below .30. The AI tools are not named; the item wording refers to AI-based writing and research tools.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Online convenience sample recruited through Instagram and Telegram university groups. — Page 4, 2.1 — «Participants were recruited online using a convenience sampling method between October 2023 and August 2024.»
2. отклик: **unclear** — No response rate is reported, and non-responders are not described. — Page 4, 2.1 — «The invitation link for the study was distributed to university students in Iran via social media platforms»
3. валидная шкала зависимости от ИИ: **yes** — The AAUI was developed for this study, and this report gives its validation: CFA fit indices, item loadings and reliability. No external validation exists. — Page 4, 2.2.1; Page 5, Table 1 — «The results indi­cated an acceptable fit, with a Comparative Fit Index (CFI) of .952, a Tucker-Lewis Index (TLI) of .944, and a Root Mean Square Error of Appro…»
4. надёжность шкалы ИИ в выборке: **yes** — The dependence subscale (Overreliant) has α = .87 and ω = .87. The other subscales fall below .70: Constructive α = .64 (ω = .68) and Irresponsible α = .61 (ω = .58). — Page 7, Table 2 — «AAUI Overreliant 16.95 (6.86) .33 −.81 .87 .87 .50»
5. валидные шкалы коррелятов: **yes** — Both extracted correlates use published instruments: the RSES (Persian version, Shapurian et al., 1987) and the RAAS (Collins, 1996; Persian version, Heshmati et al., 2022). — Page 5, 2.2.4-2.2.5 — «The Persian version of the RAAS demon­strated adequate psychometric properties ... The Persian version of the RSES demonstrated adequate internal consistency»
6. качество данных: **unclear** — No attention checks or careless-responding screening are reported. Forced responses only prevent missing data. — Page 4, 2.1 — «The survey was structured in a way that required par­ticipants to answer all questions before submitting their responses, thereby ensuring that no data was mis…»

Правки:
- E2 удалить # AAUI Constructive (items 1-4) measures adaptive non-dependent AI use (r=-.23 with Overreliant/Irresponsible, Table 1/3); wrong exposure construct/polarity
- E5 удалить # AAUI Constructive = adaptive non-dependent use
- E8 удалить # AAUI Constructive = adaptive non-dependent use
- E11 удалить # AAUI Constructive = adaptive non-dependent use
- rob_4 = no # no AAUI total score; retained Irresponsible subscale (E3/E6/E9/E12) has alpha=.61, omega=.58 (<.70) in Table 2 p.7

Проверено: да

---

## ST168 · Bibi 2025 · Insights-Journal of Life and Social Sciences

Основной отчёт R3240: [текст](../../fulltext/text/R3240.txt) · [PDF](../../fulltext/pdf/R3240.pdf) — «THE IMPACT OF ACADEMIC ARTIFICIAL INTELLIGENCE DEPENDENCY ON ACADEMIC INTEGRITY AND SELF - EFFICACY IN RESEARCH STUDENTS» — [DOI](https://doi.org/10.71000/0tysse93)
Расхождения в тексте: Gender percentages: Methods gives 78 males (25.8%) and 224 females (74.2%), but the Results text and Table 1 give 25.5% and 73.8% for the same counts (224/302 = 74.2%). Self-efficacy means: Table 2 gives an overall M = 40.67, but Table 5 gives 45.74 for males and 46.05 for females, so these cannot both be correct. ASE details: Methods describes 8 items with alpha 0.81, Table 2 gives alpha .87, and the reference list cites a 9-item ASE validation. AI-dependency alpha: the abstract gives .89–.91, while Table 2 subscale alphas range from .826 to .929. Reference numbers do not match the in-text citations (e.g., the AI Dependency Questionnaire is cited as ref 14, which is Huang et al. 2022, not an instrument paper). Regression: the text reports R² = .42 for a single predictor with β = .14, which does not fit (β² ≈ .02). The figures (gender distribution, AI dependency by gender) show no corre…
Заметка ИИ: One effect extracted: total AI dependency with academic self-efficacy (r = .35). The correlations with academic integrity (MIAMI) were not extracted because academic integrity is not in the construct dictionary.

### ST168-1 · Research students, multiple universities, Pakistan, n=302
Отчёты: R3240 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R3240_1 · total (T2) | **self_efficacy** · Academic Self-Efficacy (ASE) Scale | pearson | **.35** | **302** | 1 | Page 5, Table 3 | «2. Self-Efficacy / - / - / .35** ... 3. Student AI Dependency» |

- E1: α ИИ NR, α коррелята .87; заметка: No total-score alpha for this sample; only subscale alphas (.826/.88/.929) are given, and the abstract's .89–.91 does not say which score it refers to. The text also reports r = .35, p < .01.

**Ключевые поля выборки:**
- **n_analysed: 302** — Page 5, Table 3 — «Table 3: Correlation Matrix for all the Variables Used in the Study (N = 302)»
- **population: university_students** — Page 2, Methods — «actively enrolled research students pursuing Bachelor's (7th–8th semesters), Master's (MS/MPhil), or PhD degrees»
- **sampling: convenience** — Page 2, Methods — «Participants were selected through purposive sampling to ensure that only individuals meeting specific inclusion criteria were recruited. Data were collected online using a structured Google Form»
- **ai_system: ai_unspecified** — Page 3, Methods — «assessed the degree of reliance on AI in reading, writing, and numeracy-related academic tasks»

**Остальные поля:**
- country: PAK — Page 1, affiliations; Page 6, Discussion — «Department of Psychology, University of Mianwali, Mianwali, Pakistan ... AI dependency's psychological and ethical implications within a South Asian academic c…»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 2, Methods — «The present study employed a quantitative, cross-sectional research design»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NA — «NR»
- age_sd: NR — NA — «NR»
- age_min: 18 — Page 3, Methods — «302 participants aged 18–50 years»
- age_max: 50 — Page 3, Methods — «302 participants aged 18–50 years»
- pct_female: 73.8 (Table 1); Methods gives 74.2 (224/302 = 74.2) — Page 4, Table 1; Page 3, Methods — «Female 224 73.8 ... including 78 males (25.8%) and 224 females (74.2%)»
- mode: online — Page 2, Methods — «Data were collected online using a structured Google Form distributed among research students from various universities.»
- attention_checks: NR — NA — «NR»
- pub_status: journal — Page 1 — «INSIGHTS-JOURNAL OF LIFE AND SOCIAL SCIENCES ... Original Article»
- language: English — Full text — «THE IMPACT OF ACADEMIC ARTIFICIAL INTELLIGENCE DEPENDENCY ON ACADEMIC INTEGRITY AND SELF - EFFICACY IN RESEARCH STUDENTS»
- funding_coi: No grant or financial support; no conflict of interest declared — Page 1 — «Conflict of Interest: None Grant Support & Financial Support: None»
- notes: Table 3 correlates only the AI-dependency total score; no subscale correlations are given. Academic integrity (MIAMI) is not a dictionary construct and was not extracted. Total AI dependency: M = 91.24, SD = 16.4 (abstract). People with severe mental health conditions were excluded.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive (non-probability) sampling, recruited online through a Google Form — Page 2, Methods — «Participants were selected through purposive sampling ... Data were collected online using a structured Google Form»
2. отклик: **unclear** — Response rate not reported — NA — «NR»
3. валидная шкала зависимости от ИИ: **unclear** — The Students' AI Dependency Questionnaire is named and called validated, but the cited reference (14, Huang et al. 2022) does not appear to be a development or validation study. The job classifies it as study-specific. … — Page 3, Methods — «The Students' AI Dependency Questionnaire (14) assessed the degree of reliance on AI in reading, writing, and numeracy-related academic tasks. This 33-item sca…»
4. надёжность шкалы ИИ в выборке: **yes** — Subscale alphas in this sample are .826, .88 and .929. No total-score alpha is given explicitly for this sample (the abstract gives a range of .89–.91). — Page 4, Table 2 — «RAI 10 28.12 4.8 .826 WAI 11 31.47 5.5 .88 NAI 12 31.39 7.47 .929»
5. валидные шкалы коррелятов: **yes** — Self-efficacy was measured with the published Academic Self-Efficacy Scale. The reference list cites the 9-item ASE validation preprint, but the text says 8 items. — Page 3, Methods — «The Academic Self-Efficacy (ASE) Scale (16), consisting of 8 items with a Cronbach's alpha of 0.81»
6. качество данных: **unclear** — No attention checks or rules for invalid responses are reported — NA — «NR»

Правки:
- rob_4 = unclear # total-score alpha not reported for this sample (Table 2 p.4 gives subscales .826, .88, .929 only; .89-.91 in abstract cites ref [14])

Проверено: да

---

## ST169 · Chen 2025 · SSRN Electronic Journal

Основной отчёт R3301: [текст](../../fulltext/text/R3301.txt) · [PDF](../../fulltext/pdf/R3301.pdf) — «Does Young Adults ’ Social Anxiety Trigger Problematic Use of Conversational Ai, or Vice Versa?Evidence from a Diary Study» — [DOI](https://doi.org/10.2139/ssrn.5148323)
Лонгитюд (для описания): This is a 7-day daily diary study (n=192; 1,344 data points) analysed with DSEM, a multilevel cross-lagged model run separately for the median-split groups. Problematic CAI users (high-score, n=96): SA at T1→PUCAI at T2 γ12 = 0.087 (SD 0.043, 95% CI 0.005, 0.171; significant). PUCAI at T1→SA at T2 γ21 = 0.100 (SD 0.075, 95% CI -0.047, 0.246; not significant). Autoregressive paths were SA γ11 = 0.131 (significant) and PUCAI γ22 = 0.117 (not significant). Non-problematic users (low-score, n=96): SA→PUCAI γ12 = -0.038 (SD 0.054, 95% CI -0.150, 0.062; not significant). PUCAI→SA γ21 = 0.084 (SD 0.077, 95% CI -0.063, 0.238; not significant). Autoregressive paths were SA γ11 = 0.140 (significant) and PUCAI γ22 = 0.116 (significant). All lags are one day (previous day → next day).
Расхождения в тексте: Table 1 does not add up. The ICCs (SA 0.81, PUCAI 0.74) do not match the listed variances. SA within 0.54 / between 0.83 gives an ICC of about 0.61. PUCAI within 0.29 / between 2.26 gives about 0.89. The text says 19% of SA variance and 26% of PUCAI variance is within-subject, which matches the ICC column but not the variance columns. The text's within-subject r = 0.07 matches the table. The SA mean in Table 2 for problematic users (-0.203, SD 3.219) is implausible for a scale whose overall mean is 3.79. Figure 1 is a model diagram only; no coefficients are shown in figures.
Заметка ИИ: One sample was extracted. The between-person r (0.70) and the within-person r (0.07) are given as separate rows. The reviewer should decide which one is eligible and whether the between-person value should be coded as latent (a multilevel between-level correlation) rather than pearson. The data collection year is not reported. The PUCAI scale is a daily-adapted version of the 6-item Hu et al. (2023) measure.

### ST169-1 · Young adults at two universities (Xi'an and Haikou), China, 7-day diary, n=192
Отчёты: R3301 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PUCAI · total (T1) | **social_anxiety** · Short Social Anxiety Scale (adapted from Kashdan & Steger, … | pearson | **0.70** | **192** | 1 | Table 1, Page 9 | «SA / 3.79 / 0.54 / 0.83 / 0.81 / 1 / 0.70*** ... Between-person correlations are listed in the upper half of the table» |
| E2 | PUCAI · total (T1) | **social_anxiety** · Short Social Anxiety Scale (adapted from Kashdan & Steger, … | pearson | **0.07** | **192 persons; 1,344 daily observations** | 1 | Table 1, Page 9; text Page 8 | «PUCAI / 3.84 / 0.29 / 2.26 / 0.74 / 0.07** / 1 ... within-person correlations are listed in the lower half of the table» |

- E1: α ИИ omega = 0.90 (between-subjects), α коррелята omega = 0.98 (between-subject); заметка: Between-person correlation of daily scores aggregated over 7 diary days, from a two-level decomposition (it may be a model-estimated latent between-level correlation; check stat_type). It is pooled across the problematic and non-problematic groups.
- E2: α ИИ omega = 0.68 (within-subjects), α коррелята omega = 0.81 (within-subject); заметка: Within-person (same-day) correlation across the 7 diary days, not comparable to a cross-sectional between-person r. Included for the reviewer to decide whether it is eligible.

**Ключевые поля выборки:**
- **n_analysed: 192 (1,344 daily data points)** — Page 5, 2.1 — «data from 192 valid participants (105 females) were retained ... A total of 1,344 data points were collected.»
- **population: university_students** — Page 5, 2.1 — «recruited from two universities in Xi'an and Haikou, China ... ranged from 18 to 28 years»
- **sampling: convenience** — Page 5, 2.1 — «A total of 225 participants were recruited from two universities in Xi'an and Haikou, China, all of whom had regular experience with CAI.»
- **ai_system: general_chatbot** — Page 3 Abstract; Page 5, 2.1 — «problematic use of conversational artificial intelligence (PUCAI) ... all of whom had regular experience with CAI»

**Остальные поля:**
- country: CHN — Page 5, 2.1 — «A total of 225 participants were recruited from two universities in Xi'an and Haikou, China»
- data_years: NR — Page 5, 2.1 — «After conducting a seven-day daily diary survey, data from 192 valid participants (105 females) were retained.»
- design: panel — Page 5, 2.1 — «During the seven-day diary survey, we sent daily questionnaire links at 8:00 PM, asking participants to assess their SA and PUCAI levels for the day»
- clinical_group: NA — NA — «NA»
- age_mean: 20.97 — Page 5, 2.1 — «The participants had an average age of 20.97 years (SD = 1.62)»
- age_sd: 1.62 — Page 5, 2.1 — «average age of 20.97 years (SD = 1.62)»
- age_min: 18 — Page 5, 2.1 — «ranged from 18 to 28 years»
- age_max: 28 — Page 5, 2.1 — «ranged from 18 to 28 years»
- pct_female: 54.7 (105/192) — Page 5, 2.1 — «data from 192 valid participants (105 females) were retained»
- mode: online — Page 5, 2.1 — «The study utilized an online platform for distributing and collecting questionnaires.»
- attention_checks: NR — Page 5, 2.1 — «data from 192 valid participants (105 females) were retained»
- pub_status: preprint — Page 1 — «This preprint research paper has not been peer reviewed. Electronic copy available at: https://ssrn.com/abstract=5148323»
- language: English — Full text — «Does Young Adults' Social Anxiety Trigger Problematic Use of Conversational AI, or Vice Versa? Evidence from a Diary Study»
- funding_coi: Funded by 2025 Shaanxi Province Philosophy and Social Science Research Special Project (Grant No. 2025QN0472); authors declare no conflicts of interest. — Page 1 Funding; Page 2 Declaration of Interest — «financial support from the 2025 Shaanxi Province Philosophy and Social Science Research Special Project (Grant No. 2025QN0472) ... The authors declare that the…»
- notes: This is a 7-day diary panel. Participants were median-split into problematic (n=96) and non-problematic (n=96) CAI users for the DSEM analysis; the Table 1 correlations are pooled across all 192 participants. 33 of the 225 recruited were not retained as 'valid', and the reason is not given. The AI system is described only as 'conversational AI (CAI)', with no products named.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience recruitment of students from two universities; no probability sampling. — Page 5, 2.1 — «A total of 225 participants were recruited from two universities in Xi'an and Haikou, China, all of whom had regular experience with CAI.»
2. отклик: **yes** — 192 of 225 recruited participants were retained (85.3%). No response rate relative to the invited population is reported. — Page 5, 2.1 — «A total of 225 participants were recruited ... data from 192 valid participants (105 females) were retained.»
3. валидная шкала зависимости от ИИ: **yes** — Six items adapted from the BSMAS, with validity established in a prior published study (Hu, Mao & Kim, 2023). The items were reworded for daily use. — Page 6, 2.2.2 — «six items adapted from the Bergen Social Media Addiction Scale ... The scale's validity was established in a prior study of Chinese adults [5].»
4. надёжность шкалы ИИ в выборке: **yes** — Between-subject omega was .90 (≥ .70). Within-subject omega was .68 (< .70), which matters for within-person estimates. — Page 6, 2.2.2 — «In our study, the omega coefficients were 0.68 (within-subjects) and 0.90 (between-subjects).»
5. валидные шкалы коррелятов: **yes** — Social anxiety was measured with a published short scale (Kashdan & Steger, 2006) based on BFNE items. It was adapted for daily use. — Page 6, 2.2.1 — «The current investigation used the short Social Anxiety Scale, adapted from Kashdan and Steger [25], consisting of seven items»
6. качество данных: **unclear** — Only 'valid participants' are mentioned. No attention checks or rule for invalid responses are described. — Page 5, 2.1 — «After conducting a seven-day daily diary survey, data from 192 valid participants (105 females) were retained.»

Правки:
- n_analysed = 192 # between-person sample size (7 daily diary observations per person = 1,344 total observations)
- E1.stat_type = latent # Mplus 8.3 two-level DSEM Level-2 between-person estimate (Sec 2.3 p.6, Table 1 p.9)
- E2 удалить # within-person daily diary correlation (1,344 observations) is an incompatible unit/estimand AND within-subject omega=0.68 < .70 (Sec 2.2.2 p.6)

Проверено: да

---

## ST170 · Elshaer 2025 · Algorithms

Основной отчёт R3404: [текст](../../fulltext/text/R3404.txt) · [PDF](../../fulltext/pdf/R3404.pdf) — «The Impacts of Large Language Model Addiction on University Students’ Mental Health: Gender as a Moderator» — [DOI](https://doi.org/10.3390/a18120789)
Расхождения в тексте: Table 3 (Fornell–Larcker) is misaligned in the source. Rows print 1, 2, 2, 3, 5 and 6 values; a full lower triangle needs 1 to 6 (21 cells, but only 19 are printed). The Social Comfort row has no diagonal. The Stress row reads '0.604 0.719 0.883'. The TM&P row reads '0.771 0.653 0.610 0.897 0.967'. 0.883 equals √AVE of Social Comfort (√0.780) and 0.897 equals √AVE of Stress (√0.805), so the diagonal values seem to have shifted down one row. For that reason I did NOT extract SC–Stress (0.883?) or TM&P–Stress (0.897?); the reviewer should check them against the PDF. Taken at face value, 0.897 would also break the Fornell–Larcker criterion the authors say is met. The HTMT matrix (Table 2) is also garbled (the column headers lack Social Comfort) and was not extracted, because HTMT ratios are not eligible. Its values (e.g., TM&P–Anxiety 0.501) are lower than the Fornell–Larcker correlations,…
Заметка ИИ: I extracted 7 latent correlations from Table 3 (Fornell–Larcker). I left out 2 exposure–stress pairs because the table's columns are misaligned. Data years are not reported; ethics approval was dated 25 April 2025. Sampling method is not described.

### ST170-1 · University students, five Saudi universities, SAU, n=750
Отчёты: R3404 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R3404_1 · Withdrawal and health problems (W&HP, 4 items) (T1) | **anxiety** · DASS-21 Anxiety | latent | **0.639** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «W&HP 0.639 0.589 0.746 0.675 0.407 0.913» |
| E2 | ADHOC_R3404_1 · Withdrawal and health problems (W&HP, 4 items) (T1) | **depression** · DASS-21 Depression | latent | **0.589** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «W&HP 0.639 0.589 0.746 0.675 0.407 0.913» |
| E3 | ADHOC_R3404_1 · Withdrawal and health problems (W&HP, 4 items) (T1) | **stress** · DASS-21 Stress | latent | **0.675** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «W&HP 0.639 0.589 0.746 0.675 0.407 0.913» |
| E4 | ADHOC_R3404_1 · Time management and performance (TM&P, 3 items) (T1) | **anxiety** · DASS-21 Anxiety | latent | **0.771** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «TM&P 0.771 0.653 0.610 0.897 0.967» |
| E5 | ADHOC_R3404_1 · Time management and performance (TM&P, 3 items) (T1) | **depression** · DASS-21 Depression | latent | **0.653** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «TM&P 0.771 0.653 0.610 0.897 0.967» |
| E6 | ADHOC_R3404_1 · Social comfort (SC, 3 items) (T3) | **anxiety** · DASS-21 Anxiety | latent | **0.724** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «Social Comfort 0.724 0.734» |
| E7 | ADHOC_R3404_1 · Social comfort (SC, 3 items) (T3) | **depression** · DASS-21 Depression | latent | **0.734** | **750** | 1 | p.7, Table 3 (Fornell–Larcker) | «Social Comfort 0.724 0.734» |

- E1: α ИИ 0.933, α коррелята 0.967; заметка: PLS-SEM latent correlation from the Fornell–Larcker table. The W&HP row is complete (6 values), so column alignment is clear.
- E2: α ИИ 0.933, α коррелята 0.971; заметка: PLS-SEM latent correlation; the W&HP row is complete.
- E3: α ИИ 0.933, α коррелята 0.960; заметка: PLS-SEM latent correlation (4th column = Stress). This positive correlation contrasts with the negative structural path (β = −0.057).
- E4: α ИИ 0.965, α коррелята 0.967; заметка: PLS-SEM latent correlation; first column of the TM&P row. The table layout is garbled (see consistency_notes).
- E5: α ИИ 0.965, α коррелята 0.971; заметка: PLS-SEM latent correlation; second column of the TM&P row. The table layout is garbled (see consistency_notes).
- E6: α ИИ 0.858, α коррелята 0.967; заметка: PLS-SEM latent correlation; the Social Comfort row is printed without a diagonal value.
- E7: α ИИ 0.858, α коррелята 0.971; заметка: PLS-SEM latent correlation; the Social Comfort row is printed without a diagonal value.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.90 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 750** — p.5, Methods — «A total of 920 questionnaires were distributed, and 750 were retained for further analysis.»
- **population: university_students** — p.1, Abstract — «Data was collected from 750 university students from multiple fields of study (i.e., business, medical, education, and social sciences)»
- **sampling: NR** — p.5, Methods — «A total of 920 questionnaires were distributed, and 750 were retained for further analysis.»
- **ai_system: general_chatbot** — p.1, Introduction; p.5 Methods — «The emergence of large language models (LLMs), particularly ChatGPT (GPT-4) OpenAI ... and Gemini 1.5, Google LLC»

**Остальные поля:**
- country: SAU — p.5, Methods — «The data were collected from several SA universities that represent the country's five main regions: Northern Border University (north); Jazan University (sout…»
- data_years: NR — p.14, Institutional Review Board Statement — «KFU-254495, date of approval: 25 April 2025»
- design: cross-sectional — p.5, Methods — «This study used a cross-sectional method, with a self-structured survey developed to assess the proposed hypotheses.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — p.6, Methods — «The age level was mostly within the normal age range of 18–25 years for university students.»
- age_sd: NR — p.6, Methods — «The age level was mostly within the normal age range of 18–25 years for university students.»
- age_min: NR — p.6, Methods — «The age level was mostly within the normal age range of 18–25 years for university students.»
- age_max: NR — p.6, Methods — «The age level was mostly within the normal age range of 18–25 years for university students.»
- pct_female: 52 — p.6, Methods — «Both male (48%) and female (52%) students were represented in the study sample»
- mode: NR — p.1 Abstract; p.5 Methods — «using a self-administered questionnaire»
- attention_checks: yes — p.5, Methods — «Exclusion criteria were applied to answers that were incomplete or responses with a high number of missing answers.»
- pub_status: journal — p.1 — «Algorithms 2025, 18, 789. https://doi.org/10.3390/a18120789»
- language: English — whole text — «The Impacts of Large Language Model Addiction on University Students' Mental Health: Gender as a Moderator»
- funding_coi: Funded by Deanship of Scientific Research, King Faisal University (Project No. KFU254495); authors declare no conflict of interest. — p.14, Funding; Conflicts of Interest — «This work was funded by the Deanship of Scientific Research, Vice Presidency for Graduate Studies and Scientific Research, King Faisal University, Saudi Arabia…»
- notes: Age is only given as 'mostly within 18–25'. Data years are not reported; ethics approval was dated 25 April 2025. Students who were not regular LLM users were excluded. Only subscale scores are analysed; there is no MEUS total score. The only zero-order associations are latent correlations from the PLS-SEM Fornell–Larcker table, which is misaligned in the source (see consistency_notes). 'Attention checks = yes' rests only on the exclusion of incomplete responses.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Questionnaires were distributed at five universities, but the report does not say how participants were selected (no random selection described). — p.5, Methods — «A total of 920 questionnaires were distributed, and 750 were retained for further analysis.»
2. отклик: **yes** — 750 of 920 distributed questionnaires were retained (81.5%). This is after exclusions, so the true response rate is at least 81.5%. — p.5, Methods — «A total of 920 questionnaires were distributed, and 750 were retained for further analysis.»
3. валидная шкала зависимости от ИИ: **yes** — The scale is a published one (Microblog Excessive Use Scale, Hou et al. 2014) adapted to LLMs. This report gives measurement-model evidence for it (loadings, CR, AVE, discriminant validity). The adapted wording was not … — p.5 Methods; p.6-7 Table 1 — «LLM addiction was operationalized using Huo et al.'s [34] Microblog Excessive Use Scale (MEUS). The scale has 10 variables and three dimensions.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha for the subscales in this sample: W&HP .933, TM&P .965, SC .858. No total score is reported. — p.7, Table 1 — «Social comfort 0.858 0.860 0.780 ... Time management and performance 0.965 0.965 0.935 ... Withdrawal and health problems 0.933 0.935 0.833»
5. валидные шкалы коррелятов: **yes** — All correlates (stress, depression, anxiety) were measured with the DASS-21, a published instrument. — p.5, Methods — «mental health disorder was operationalized by three dimensions (stress, depression, and anxiety) based on the work of Lovibond and Lovibond's short-version DAS…»
6. качество данных: **yes** — There is a stated exclusion rule for incomplete responses and for non-regular LLM users. There were no attention checks or careless-responding indices, so this is a weak basis for 'yes'. — p.5, Methods — «Exclusion criteria were applied to answers that were incomplete or responses with a high number of missing answers. Additionally, students who declared that th…»

Правки:
- rob_6 = unclear # p.5 describes only incomplete/missing-response and non-regular LLM eligibility exclusions (consistent with S086)
- attention_checks = NR # no attention checks or careless-responding screen reported; Table 3 PDF row shift verified and E1..E7 exact

Проверено: да

---

## ST171 · Frenkenberg 2025 · Systems

Основной отчёт R3454: [текст](../../fulltext/text/R3454.txt) · [PDF](../../fulltext/pdf/R3454.pdf) — «It’s Scary to Use It, It’s Scary to Refuse It: The Psychological Dimensions of AI Adoption—Anxiety, Motives, and Dependency» — [DOI](https://doi.org/10.3390/systems13020082)
Расхождения в тексте: 1) In the H6 text, AI usage and AI Use Motives have r = 0.27. Table 2 gives 0.38 for this pair, and Table 3 for H6 also gives 0.38; 0.27 is the Table 2 value for AI usage and AI dependency. 2) For the ADS and AI anxiety pair (H7), the text gives p = 0.701 and Table 3 gives 0.710. 3) Table 2 states N = 242, but the quadratic regressions report F(2,229), which implies about n = 232. Participants unfamiliar with AI were routed out of the survey, so the n behind the correlations may be smaller than 242. 4) Figures 2 and 3 show only quadratic plots involving AI usage; no AI-dependency coefficients are shown in figures.
Заметка ИИ: I extracted one sample (Prolific, N = 242) with two effects from Table 2 for the ADS total score: AI anxiety (−0.02) and anticipatory anxiety, coded as anxiety (0.01). The decision to code anticipatory anxiety as anxiety needs the reviewer's check.

### ST171-1 · Prolific adults, multi-country (mostly English-speaking), n=242
Отчёты: R3454 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **ai_anxiety** · AI Anxiety Scale (AIA; Wang & Wang) | pearson | **−0.02** | **242** | 1 | Page 12, Table 2 (row AI Anxiety, column 5) | «AI Anxiety / --- / 0.45 *** / 0.51 *** / −0.02 / −0.40 ***» |
| E2 | DAI · total (T4) | **anxiety** · Anticipatory Anxiety Inventory (AAI; Vural & Ferreira) | pearson | **0.01** | **242** | 1 | Page 12, Table 2 (row Anticipatory Anxiety, colum… | «Anticipatory Anxiety / --- / 0.36 *** / 0.01 / −0.18 **» |

- E1: α ИИ 0.75, α коррелята 0.94; заметка: Text gives r = −0.02, p = 0.701; Table 3 gives Sig 0.710.
- E2: α ИИ 0.75, α коррелята 0.95; заметка: The AAI measures general anticipatory anxiety about anxiety-provoking events (not AI-specific), so it was mapped to anxiety. The reviewer should confirm this fits 'generalised or trait anxiety'.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.17 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 242** — Page 12, Table 2 — «Table 2. Pearson correlation matrix for study variables (N = 242).»
- **population: general_adults** — Page 10, 2.1 Participants — «While the general population was targeted, additional efforts were made to include participants employed in organizational contexts»
- **sampling: quota or online panel** — Page 10, 2.1 Participants — «Participants were recruited through the Prolific platform.»
- **ai_system: ai_unspecified** — Page 11, 2.2; Page 3 — «The ADS [90] measured reliance on AI tools in daily life. Sample items included "I feel unprotected without AI tools"»

**Остальные поля:**
- country: MULTI: NR (countries not listed; most in English-speaking regions) — Page 10, 2.1 Participants — «Participants were geographically diverse, representing multiple countries, with most residing in English-speaking regions.»
- data_years: 2024 — Page 10, 2.1 Participants — «Data collection took place in October 2024.»
- design: cross-sectional — Page 10, 2.2 Design and Procedure — «The study utilized a cross-sectional survey design»
- clinical_group: NA — NA — «NA»
- age_mean: 34.08 — Page 10, 2.1 Participants — «aged 18 to 73 years old (M = 34.08, SD = 11.36)»
- age_sd: 11.36 — Page 10, 2.1 Participants — «aged 18 to 73 years old (M = 34.08, SD = 11.36)»
- age_min: 18 — Page 10, 2.1 Participants — «aged 18 to 73 years old (M = 34.08, SD = 11.36)»
- age_max: 73 — Page 10, 2.1 Participants — «aged 18 to 73 years old (M = 34.08, SD = 11.36)»
- pct_female: 48 — Page 10, 2.1 Participants — «48% female and 52% male»
- mode: online — Page 10, 2.2 Design and Procedure — «Data were collected through an online survey administered via the Qualtrics platform.»
- attention_checks: NR — Page 10, 2.1 Participants — «only individuals with a prior approval rating of 95% or higher on the platform were invited to participate»
- pub_status: journal — Page 1 — «Systems 2025, 13, 82. https://doi.org/10.3390/systems13020082»
- language: English — Page 1 — «It's Scary to Use It, It's Scary to Refuse It: The Psychological Dimensions of AI Adoption—Anxiety, Motives, and Dependency»
- funding_coi: No external funding; authors declare no conflicts of interest — Page 20, Funding; Conflicts of Interest — «This research received no external funding. ... The authors declare no conflicts of interest.»
- notes: Study introduction names conversational agents (e.g., ChatGPT), decision-support systems and productivity tools, but the ADS items refer to 'AI tools' in general, so ai_system is coded ai_unspecified (mixed is also defensible). The only quality screen was a Prolific approval rating of at least 95%; no attention checks are reported. Participants unfamiliar with AI were sent to the end of the survey, so how many were screened out is unclear.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Online crowdsourcing panel (Prolific) — Page 10, 2.1 — «Participants were recruited through the Prolific platform.»
2. отклик: **unclear** — Response rate not reported — Page 10, 2.1 — «A total of 242 participants completed the study.»
3. валидная шкала зависимости от ИИ: **yes** — ADS = Morales-García et al. (2024) development and validation study — Page 11, 2.2; Page 23, ref 90 — «Development and validation of a scale for dependence on artificial intelligence in university students. Front. Educ. 2024»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.75 in this sample — Page 11, 2.2 — «Responses were recorded on a 5-point Likert scale (1 = Completely False to 5 = Completely True), with a Cronbach's alpha of 0.75.»
5. валидные шкалы коррелятов: **yes** — Extracted correlates use published scales: AIA (Wang & Wang, 2019) and AAI (Vural & Ferreira, 2021) — Page 11, 2.2 — «The first part of the questionnaire was the AI Anxiety Scale (AIA) [47]... the Anticipatory Anxiety Inventory (AAI) [88]»
6. качество данных: **unclear** — No attention checks or careless-responding screening reported; only a Prolific approval-rating prescreen — Page 10, 2.1 — «To ensure data integrity, only individuals with a prior approval rating of 95% or higher on the platform were invited to participate»

Правки:
- # verified AAI retained under anxiety alongside S041 Dark Future Scale future/anticipatory anxiety precedent

Проверено: да

---

## ST172 · Kim 2025 · Journal of the Korea Academia-Industrial cooperation Society

Основной отчёт R3703: [текст](../../fulltext/text/R3703.txt) · [PDF](../../fulltext/pdf/R3703.pdf) — «An Integrative Exploration of Perceptions of AI-generated Content, AI Overreliance, and AI Dependence» — [DOI](https://doi.org/10.5762/kais.2025.26.10.172)
Не выписано ИИ: Study 1 (an experiment comparing evaluations of human- vs AI-generated content) and Study 2 (a maze-task overreliance experiment, N = 65) are excluded because they did not use an AI-dependence scale.
Расхождения в тексте: The correlations in the text (FOMO r = .40, depression r = .39, procrastination r = .25) match Table 14. The DAI alpha (.80) is the same in Tables 13 and 14. No disagreements were found.
Заметка ИИ: Only Study 3 is eligible. The full text was given as a condensed translation without page markers. Country is inferred as KOR from the authors' affiliation and the journal; the report does not state it.

### ST172-1 · Study 3: employees, Korea (inferred), N = 200
Отчёты: R3703 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **fomo** · Work-related FOMO scale (used by Kim [32]) | pearson | **.40** | **200** | 1 | Table 14 | «Row 1: (.80) / .40*** / .39*** / .25*** / .58***» |
| E2 | DAI · total (T4) | **depression** · Depression scale (used by Lee [33]) | pearson | **.39** | **200** | 1 | Table 14 | «Row 1: (.80) / .40*** / .39*** / .25*** / .58***» |
| E3 | DAI · total (T4) | **procrastination** · Procrastination scale (Fernie et al. [34], adapted) | pearson | **.25** | **200** | 1 | Table 14 | «Row 1: (.80) / .40*** / .39*** / .25*** / .58***» |

- E1: α ИИ .80, α коррелята .92; заметка: FOMO is work-related ('I worry that I will miss important work-related information').
- E2: α ИИ .80, α коррелята .94; заметка: The instrument is not named beyond the citation; example item 'During the past week I felt quite depressed'.
- E3: α ИИ .80, α коррелята .89

**Ключевые поля выборки:**
- **n_analysed: 200** — Table 14 — «Table 14. Descriptive Statistics and Correlations of Emotional, Behavioral, and Situational Variables (N = 200»
- **population: employees** — Section 2.3.1 — «Participants: employees, N = 200 (Table 12).»
- **sampling: NR** — Section 2.3.1 — «Participants: employees, N = 200 (Table 12).»
- **ai_system: ai_unspecified** — Section 2.3.3 — «"In the past week, how often did you use AI tools?" and "In the past week, how many hours in total did you use AI tools?"»

**Остальные поля:**
- country: KOR (inferred; the participants' country is not stated explicitly) — Header; Section 2.3.3 — «Department of Psychology, Daegu Catholic University ... the scale developed by Morales et al. [20], translated and adapted»
- data_years: NR — Header — «Received June 2, 2025; accepted October 10, 2025.»
- design: cross-sectional — Section 2.3.4 — «In Study 3, conducted with 200 employees, among the cognitive factors in Table 13 AI dependence correlated positively»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 12 — «Age 20-29 n = 38 (19%), 30-39 n = 54 (27%), 40-49 n = 56 (28%), 50 and over n = 52 (26%)»
- age_sd: NR — Table 12 — «Age 20-29 n = 38 (19%), 30-39 n = 54 (27%)»
- age_min: NR (youngest category 20-29) — Table 12 — «Age 20-29 n = 38 (19%)»
- age_max: NR (oldest category 50 and over) — Table 12 — «50 and over n = 52 (26%)»
- pct_female: 50 — Table 12 — «Gender male n = 100 (50%), female n = 100 (50%)»
- mode: NR — Section 2.3 — «Participants: employees, N = 200 (Table 12).»
- attention_checks: NR — Section 2.3 — «Participants: employees, N = 200 (Table 12).»
- pub_status: journal — Header — «Journal of the Korea Academia-Industrial cooperation Society, Vol. 26, No. 10, pp. 172-184, 2025.»
- language: Korean (English abstract); the text supplied was a translation — Section 2.3 heading — «2.3 Study 3: Who is more prone to AI dependence? (translated)»
- funding_coi: NR — NA — «NR»
- notes: The supplied text is a translated or condensed version, and no page markers were given, so locations refer to sections and tables. Correlates such as trust in AI, AI expectations, perceived efficiency of AI, critical thinking, need for cognition, AI use frequency/time, extent of AI use in work tasks and subjective norms are not in the construct dictionary and were not extracted. FOMO is work-related FOMO.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — The recruitment and sampling method for the employee sample is not described. — Section 2.3.1 — «Participants: employees, N = 200 (Table 12).»
2. отклик: **unclear** — No response rate is reported. — Section 2.3.1 — «Participants: employees, N = 200 (Table 12).»
3. валидная шкала зависимости от ИИ: **yes** — The study used the published Dependence on AI scale (Morales et al.), translated and adapted. — Section 2.3.3 — «AI dependence: the scale developed by Morales et al. [20], translated and adapted»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .80 in this sample. — Table 13; Table 14 — «Row 1: (.80) | .40*** | .39*** | .25***»
5. валидные шкалы коррелятов: **yes** — Each correlate is measured with a scale from a cited published source (Kim [32], Lee [33], Fernie et al. [34]). The reviewer should check whether the work-related FOMO and depression scales are validated instruments. — Section 2.3.3 — «Work-related FOMO: scale used by Kim [32] ... Depression: scale used by Lee [33] ... Procrastination: scale developed by Fernie et al. [34], adapted»
6. качество данных: **unclear** — No attention checks or screening for invalid responses are reported. — Section 2.3 — «Participants: employees, N = 200 (Table 12).»

Правки:
- 

Проверено: да

---

## ST173 · Wei 2025 · SAGE Open

Основной отчёт R4322: [текст](../../fulltext/text/R4322.txt) · [PDF](../../fulltext/pdf/R4322.pdf) — «The Dual Impact of AI Adoption on College Students’ Academic Performance in Music Education: Evidence from China» — [DOI](https://doi.org/10.1177/21582440251407506)
Не выписано ИИ: Pretest sample of 50 music majors from excluded art colleges: used only to check the questionnaire's psychometric properties, with no correlations reported. Two colleges with fewer than 5 valid responses were excluded by the authors (641 responses → 624).
Расхождения в тексте: The text says the inter-construct correlations range from 0.27 to 0.47. Table 3 includes AP-AID = -.36, so this range holds only for absolute values. Table 3 is a Fornell-Larcker table, but its note states that the lower triangle is Pearson correlations, so it was coded as pearson. Minus signs are rendered as '2' in the extracted tables and text (e.g., '20.29' = -0.29 in Table 4; 'b = 2.16' = -.16). The text labels the outcome in the indirect paths as 'EIB' (e.g., 'AIA → ASE → EIB'), whereas Table 5 uses AP. The text reports square roots of AVE as 0.72-0.74, which matches Table 3. The AID scale has 5 items, but its content differs from the original Morales-Garcia DAI: it was adapted to music, and item 5 expresses worry about over-reliance.
Заметка ИИ: I extracted one eligible effect: AI dependency with academic self-efficacy, r = .43, n = 624. The other correlates are not dictionary constructs: AI adoption, organizational AI readiness, and academic performance (ranks supplied by the schools). The reviewer should check two codings. First, ai_system was coded ai_unspecified: the tools are for music learning, but the items say 'AI tools', so task_assistant is also arguable. Second, rob_1 was rated yes even though the report says little about how institutions were selected and used a 10-response quota per college.

### ST173-1 · Music majors at 66 Chinese art colleges/conservatories, CHN, n=624
Отчёты: R4322 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · Academic self-efficacy (ASE; adapted from GASE, Nielsen et … | pearson | **.43** | **624** | 1 | Page 9, Table 3 | «ASE 0.55 .39 0.74 / AID 0.52 .41 .43 0.72» |

- E1: α ИИ .82, α коррелята .88; заметка: From a Fornell-Larcker discriminant validity table; the table note says the lower triangle holds Pearson correlation coefficients. Two decimals, no significance marks.

**Ключевые поля выборки:**
- **n_analysed: 624** — Page 7, Sample and Data Collection Procedures — «After careful review, 624 valid responses from 66 colleges were finally retained.»
- **population: university_students** — Page 7, Sample and Data Collection Procedures — «Among the 624 students, 258 were male (41.3%), and 366 were female (58.7%); 139 were freshmen (22.3%)»
- **sampling: probability** — Page 7, Sample and Data Collection Procedures — «a rigorous multistage sampling procedure was implemented... adopt a systematic random sampling method for participant recruitment. Random lists of eligible music majors were generated from official rosters»
- **ai_system: ai_unspecified** — Page 2, Theoretical Review; Page 8, Table 1 (AID items) — «students' use of tools such as composition software (AIVA) or accompaniment systems (SmartMusic) for real-time feedback ... When composing or arranging music, I feel inadequately prepared if I cannot use AI tools»

**Остальные поля:**
- country: CHN — Page 7, Sample and Data Collection Procedures — «From this frame, 68 art colleges and conservatories were selected to ensure proportional representation across China's seven geographical regions»
- data_years: 2024 — Page 6, Sample and Data Collection Procedures — «The data collection period spanned 5 months from February 1 to June 30, 2024.»
- design: cross-sectional — Page 12, Limitations and Future Directions — «First, the cross-sectional design presents challenges in examining dynamic processes of variables.»
- clinical_group: NA — NA — «NA»
- age_mean: 20.3 — Page 7, Sample and Data Collection Procedures — «with an average age of 20.3 years and a standard deviation of 1.6»
- age_sd: 1.6 — Page 7, Sample and Data Collection Procedures — «with an average age of 20.3 years and a standard deviation of 1.6»
- age_min: 16 — Page 7, Sample and Data Collection Procedures — «the students' ages ranged from 16 to 25 years old»
- age_max: 25 — Page 7, Sample and Data Collection Procedures — «the students' ages ranged from 16 to 25 years old»
- pct_female: 58.7 — Page 7, Sample and Data Collection Procedures — «258 were male (41.3%), and 366 were female (58.7%)»
- mode: online — Page 6, Sample and Data Collection Procedures — «Data were collected via an online questionnaire platform with a two-section structure.»
- attention_checks: yes — Page 7, Sample and Data Collection Procedures — «time-based filtering excluding responses under 4 min or over 10 min, attention validation via two embedded check items, and logical consistency verification th…»
- pub_status: journal — Page 1, header — «Original Research SAGE Open October-December 2025: 1-18»
- language: English — Full text — «The Dual Impact of AI Adoption on College Students' Academic Performance in Music Education: Evidence from China»
- funding_coi: No funding; no conflicts of interest declared — Page 13, Funding; Declaration of Conflicting Interests — «The authors received no financial support for the research, authorship, and/or publication of this article. ... The authors declared no potential conflicts of …»
- notes: Music majors; AI tools are music-learning tools (composition, accompaniment, practice systems), and the AID items refer to 'AI tools'/'AI' in music learning, so coded ai_unspecified (task_assistant would also be defensible). The AID scale is adapted from Morales-Garcia et al. (2024) and J. Liu (2025) to music contexts, and its item content differs from the original DAI (e.g., item 3 is about keeping up with the latest AI apps; item 5 is about worry over over-reliance). Some participants were aged 16-17. Academic performance (school-provided rank), AI adoption and organizational AI readiness a…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **yes** — The report describes multistage sampling from the Ministry of Education list, with systematic random sampling from official rosters. However, how the institutions were selected is vague ('selected to ensure proportional… — Page 7, Sample and Data Collection Procedures — «academic affairs offices collaborated to adopt a systematic random sampling method for participant recruitment. Random lists of eligible music majors were gene…»
2. отклик: **yes** — Response rate of 94.3% reported. — Page 7, Sample and Data Collection Procedures — «achieving an initial response rate of 94.3% (641 responses)»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from the published, validated Morales-Garcia et al. (2024) scale. CFA in this report gives loadings of .67-.79, CR = 0.85 and AVE = 0.52. Items were substantially reworded for music. — Page 8, Table 1; Page 9, Table 2 — «AID ... Morales-Garcia et al. (2024), J. Liu (2025) .82»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .82 in this sample. — Page 8, Table 1 — «AID ... Morales-Garcia et al. (2024), J. Liu (2025) .82»
5. валидные шкалы коррелятов: **yes** — Academic self-efficacy is adapted from the published General Academic Self-Efficacy scale (Nielsen et al., 2018) and J. Liu (2025), with items reworded for music. Alpha = .88. — Page 8, Table 1 — «ASE ... Nielsen et al. (2018), J. Liu (2025) .88»
6. качество данных: **yes** — Attention checks, time-based filtering, IP duplication checks and consistency checks were used. — Page 7, Sample and Data Collection Procedures — «automated CAPTCHA and IP duplication checks, time-based filtering excluding responses under 4 min or over 10 min, attention validation via two embedded check i…»

Правки:
- rob_1 = unclear # stage-1 selection of 68 colleges unspecified plus 10-response/college quota cap (consistent with ST002..ST102 precedents)

Проверено: да

