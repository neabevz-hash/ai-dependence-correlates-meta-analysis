# Проверка выписывания — файл 3 из 11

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

## ST144 · Kırcaburun 2026 · Chronobiology international

Основной отчёт R1346: [текст](../../fulltext/text/R1346.txt) · [PDF](../../fulltext/pdf/R1346.pdf) — «Chronotype and bedtime procrastination: The role of problematic generative artificial intelligence use and gender.» — [DOI](https://doi.org/10.1080/07420528.2026.2692532)
Расхождения в тексте: The PGAIU–BP correlation in the text (r = .16 total; .32 women) matches Table 2. The SEM paths in Figure 1 and the text (e.g., PGAIU→BP β = .18 total, .02 men, .33 women) are not extracted because they are multivariable estimates. Small labelling inconsistencies: Table 3 says "PGAIU" but its note says "PGAIUS". Table 4 prints CFI/GFI for men as "91" and "85", missing the decimal point. The Methods call the scale the 6-item PGAIUS from Hu et al. (2023); in the instrument list this is the PUCAI (adapted Bergen). The ethics statement mentions "written informed consent", but the procedure describes online consent by confirmation.
Заметка ИИ: There is one cross-sectional Prolific sample with one eligible effect: problematic GAI use with bedtime procrastination (procrastination). Chronotype has no key in the construct dictionary and is not extracted.

### ST144-1 · Prolific adult GAI users, English-speaking (mainly GBR/CAN/USA), n=410
Отчёты: R1346 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PUCAI · total (T1) | **procrastination** · Bedtime Procrastination Scale (BPS; Kroese et al. 2014) | pearson | **.16** | **410** | 1 | Page 5, Table 2; Page 7 text | «2. Problematic Gen-AI use ... .16** (−.01, .32***)» |

- E1: α ИИ .83 (ω = .82), α коррелята .90 (ω = .91); заметка: Total-sample value is outside the brackets. Bracketed values are men (−.01, n=199) and women (.32, n=211). The text agrees: "BP was positively correlated with PGAIU in the total sample (r = .16, p < 0.01)".

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.01, 0.32 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 410** — Page 4; Table 4 — «A total of 410 respondents completed the questionnaire (51.5% women; Mage = 41.27, SDage = 13.09, age range = 19–79)»
- **population: general_adults** — Page 4, Participants and Procedure — «the study was intended for adults whose first language was English and who had previously used generative artificial intelligence (GAI) tools»
- **sampling: quota or online panel** — Page 4, Participants and Procedure — «Data were collected via an online survey administered through Prolific, a well-established crowdsourcing platform»
- **ai_system: general_chatbot** — Page 4, Participants and Procedure — «who had previously used generative artificial intelligence (GAI) tools (e.g. ChatGPT, Gemini, Grok)»

**Остальные поля:**
- country: MULTI: GBR, CAN, USA, ZAF, other (3.4%) — Page 5, Table 1 — «Country United Kingdom 248 60.5 Canada 67 16.3 United States 58 14.1 South Africa 23 5.6 Other 14 3.4»
- data_years: 2025 — Page 4, Participants and Procedure — «Data collection began on 18 December 2025, and the target sample size was reached within several hours»
- design: cross-sectional — Page 10, Limitations — «the cross-sectional nature of the study precludes conclusions regarding temporal or causal relationships»
- clinical_group: NA — NA — «NA»
- age_mean: 41.27 — Page 4, Participants and Procedure — «Mage = 41.27, SDage = 13.09, age range = 19–79»
- age_sd: 13.09 — Page 4, Participants and Procedure — «SDage = 13.09»
- age_min: 19 — Page 4, Participants and Procedure — «age range = 19–79»
- age_max: 79 — Page 4, Participants and Procedure — «age range = 19–79»
- pct_female: 51.5 — Page 5, Table 1 — «Gender Women 211 51.5 Men 199 48.5»
- mode: online — Page 4, Participants and Procedure — «Data were collected via an online survey administered through Prolific»
- attention_checks: NR — Page 4, Participants and Procedure — «The median completion time for the survey was 6 minutes and 27 seconds. A total of 410 respondents completed the questionnaire»
- pub_status: journal — Page 1 — «Chronobiology International, 43:11, 1850-1861, DOI: 10.1080/07420528.2026.2692532»
- language: English — Page 1-13 — «Chronotype and bedtime procrastination: The role of problematic generative artificial intelligence use and gender»
- funding_coi: No funding; no conflict of interest reported — Page 11, Disclosure Statement; Funding — «No potential conflict of interest was reported by the author(s). ... The author(s) reported there is no funding associated with the work featured in this artic…»
- notes: Single sample; men (n=199) and women (n=211) are analysed as subgroups of the same recruited sample, so only total-sample effects are extracted as rows. Subgroup correlations PGAIU–BP: men r = −.01, women r = .32 (Table 2). Chronotype (rCSM morningness), age and gender are not dictionary constructs, so they are not extracted. 91.7% called themselves regular AI users.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Crowdsourcing panel (Prolific) — Page 4, Participants and Procedure — «Data were collected via an online survey administered through Prolific»
2. отклик: **unclear** — Response rate not reported; the report only says the target sample was reached within hours — Page 4, Participants and Procedure — «the target sample size was reached within several hours through the online survey platform»
3. валидная шкала зависимости от ИИ: **yes** — Published instrument (Hu et al. 2023), with CFA in this sample — Page 5, Measures — «The 6-item PGAIUS (Hu et al. 2023) was used to assess problematic GAI use (PGAIU)... CFA, AVE, CR, α, and ω values suggested that the scale had robust psychome…»
4. надёжность шкалы ИИ в выборке: **yes** — Total sample α = .83, ω = .82 — Page 5, Table 2 — «2. Problematic Gen-AI use .82 (.83, .82) .88 (.89, .88) .56 (.57, .55) .83 (.84, .82)»
5. валидные шкалы коррелятов: **yes** — Bedtime procrastination measured with the published BPS (Kroese et al. 2014) — Page 5, Measures — «The 9-item BPS (Kroese et al. 2014) was used to assess bedtime procrastination.»
6. качество данных: **unclear** — No attention checks or invalid-response screening reported — Page 4, Participants and Procedure — «A total of 410 respondents completed the questionnaire»

Правки:
- 

Проверено: да

---

## ST145 · Li 2026 · BMC Medical Education

Основной отчёт R1414: [текст](../../fulltext/text/R1414.txt) · [PDF](../../fulltext/pdf/R1414.pdf) — «Association between self-efficacy and AI dependence among medical postgraduates: a multicenter cross-sectional study with exploratory prediction» — [DOI](https://doi.org/10.1186/s12909-026-10539-6)
Не выписано ИИ: Pilot test of the translated scale in 20 medical postgraduates: not extracted because it was only a clarity check and no correlations are reported. The training set (n=1,082) and test set (n=464) are subsets of the main sample used for prediction, not separate samples.
Расхождения в тексте: The methods state that a Spearman correlation between self-efficacy and AI-dependence scores was computed. Its coefficient is not reported in the text or tables and appears only as a significance annotation in the Fig. 2 heatmap. Text and Table 2 agree on Model 1 (-9.365, 95% CI -10.189 to -8.541). Self-efficacy mean is 16.17 (SD 4.55) in Table 1 and the text, and 16.2 (4.55) in Table 3 (rounding only). Per-1-point and per-1-SD estimates are said to be in Supplementary Table S5, which was not provided.
Заметка ИИ: Single sample with one effect. The only correlate (academic self-efficacy) uses a non-validated, study-specific measure, and one item ("complete tasks without AI assistance") overlaps semantically with AI-dependence items d1, d3 and e4. After both overlapping sets were removed, the Model 3 estimate changed by only 2.1%. ai_system was coded ai_unspecified because the specific tools were not named.

### ST145-1 · Medical postgraduates, six universities, China, n=1546
Отчёты: R1414 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R1414_1 · total (T1) | **self_efficacy** · Study-specific five-item academic self-efficacy measure | beta_single_predictor | **-9.365** | **1546** | 1 | Table 2 (Page 9), Model 1 | «Model 1 / Unadjusted / -9.365 / -10.189 to -8.541 / < 0.001 / 1,546» |

- E1: α ИИ 0.930, α коррелята NR; для пересчёта: 95% CI -10.189 to -8.541 (HC3); заметка: UNSTANDARDISED unadjusted OLS slope per 5-point increase in self-efficacy (not a standardized beta). Conversion to r requires per-point b (-9.365/5) × SD_SE (4.55) / SD_AID (16.86) (Table 1). Spearman rho was computed (Fig. 2) but not printed. Self-efficacy alpha not reported.

**⚠ Проверка скриптом (обратите внимание):**
- E1: |r| > 1
- E1: не корреляция, а пересчёт: проверьте, что β с одним предиктором или что группы сравнения верны
- в независимом проходе были ещё числа: -9.37, 0.17, 0.44, 17.70 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 1546** — Page 3, Recruitment; Table 2 — «The final analysis included 1,546 questionnaires»
- **population: university_students** — Page 3, Recruitment and data collection — «Eligible participants were currently enrolled master's or doctoral students»
- **sampling: convenience** — Page 3, Methods: Study design and participants; Recruitment — «The six universities were participating sites rather than a nationally probability-sampled frame. Within each university, one academic school or college was randomly selected as the recruitment cluster»
- **ai_system: ai_unspecified** — Page 1 Abstract; Page 4 AI-dependence measure — «Generative artificial intelligence (AI) is increasingly used in postgraduate medical education and research... AI dependence was measured using a direct Chinese translation of the 22-item Artificial Intelligence Addiction Scale for Researchers»

**Остальные поля:**
- country: CHN — Page 2, Methods: Study design and participants — «conducted from January to March 2026 at six universities in China»
- data_years: 2026 — Page 2, Methods: Study design and participants — «This multicenter cross-sectional online survey was conducted from January to March 2026»
- design: cross-sectional — Page 2, Methods — «This multicenter cross-sectional online survey was conducted from January to March 2026»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 1 — «Age group, years ≤ 23 344 (22.3%) 24–26 517 (33.4%) 27–29 411 (26.6%) ≥ 30 274 (17.7%)»
- age_sd: NR — Table 1 — «Age group, years ≤ 23 344 (22.3%)»
- age_min: NR — Table 1 — «Age group, years ≤ 23 344 (22.3%)»
- age_max: NR — Table 1 — «≥ 30 274 (17.7%)»
- pct_female: 60.7 — Table 1; Page 8, Results — «Women comprised 938 participants (60.7%)»
- mode: online — Page 3, Study design and participants — «a designated institutional coordinator distributed the Wenjuanxing (www.wjx.cn) survey link»
- attention_checks: yes — Page 3, Recruitment and data collection — «Questionnaires were screened using predefined criteria for completeness, duplicate submission, logical consistency, and availability of key variables.»
- pub_status: journal — Page 1 — «RESEARCH | Article in Press BMC Medical Education»
- language: English — Full text — «Association between self-efficacy and AI dependence among medical postgraduates: a multicenter cross-sectional study with exploratory prediction»
- funding_coi: NSFC (82072969, 8237101684), Beijing Xisike Clinical Oncology Research Foundation, National Key R&D Program of China; no competing interests declared — Page 17, Funding; Competing interests — «This study was supported by the National Natural Science Foundation of China (Grant Nos. 82072969 and 8237101684)... The authors declare no competing interests.»
- notes: Only one eligible correlate: study-specific 5-item academic self-efficacy measure (not validated). The AI-dependence scale is a direct Chinese translation of El-Sayed et al.'s scale (no formal forward-backward translation or cross-cultural validation). Age reported in groups only. The Spearman correlation between self-efficacy and AI dependence is not printed (it appears only as a significance annotation in Fig. 2). The zero-order association is available only as an unstandardised unadjusted OLS coefficient (Model 1). Dimension alphas are given as a range (0.816–0.875), but no subscale correl…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Participating sites were not probability-sampled; voluntary participation via a Wenjuanxing link (random cluster selection within universities only) — Page 3, Study design and participants — «The six universities were participating sites rather than a nationally probability-sampled frame... distributed the Wenjuanxing (www.wjx.cn) survey link»
2. отклик: **unclear** — Response rate could not be calculated; the 96.6% figure is a valid-questionnaire rate, not a response rate — Page 3, Recruitment and data collection — «Because the number of eligible students who received or viewed the link could not be reliably determined, a conventional invitation-based response rate could n…»
3. валидная шкала зависимости от ИИ: **yes** — Published development/validation study (El-Sayed et al. 2025). Note: Chinese translation not independently validated. — Page 4, AI-dependence measure — «Artificial Intelligence Addiction Scale for Researchers developed and validated by El-Sayed et al.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.930 for total scale in this sample — Page 4, AI-dependence measure — «In the current sample, Cronbach's α was 0.930 for the overall scale and 0.816–0.875 across the five dimensions.»
5. валидные шкалы коррелятов: **no** — Self-efficacy measured with a study-specific, non-validated five-item measure — Page 4, Self-efficacy measure — «This measure was developed for the present study and was not a previously standardized or independently validated Bandura scale.»
6. качество данных: **yes** — Predefined screening for completeness, duplicates and logical consistency; 54 questionnaires excluded — Page 3, Recruitment and data collection — «Of 1,600 questionnaires collected, 24 incomplete questionnaires, 19 logically inconsistent or duplicate questionnaires, and 11 questionnaires missing key varia…»

Правки:
- E1.value = -0.505 # Table 2 B=-9.365 is unstandardized OLS slope per 5-pt SE increase; exact standardized r = (-9.365/5)*(4.55/16.86) = -0.5055 using Table 1 SDs
- E1.note = Standardized beta (-0.5055) computed from 5-pt OLS slope (-9.365) and Table 1 SDs (4.55/16.86), ad hoc SE overlap on item g2 (2.1% model attenuation)
- + эффект: exposure_family=ADHOC_R1414_1; exposure_part=total; exposure_alpha=0.930; correlate_construct=academic_stress; correlate_instrument=Study-adapted 5-item academic stress questionnaire (companion preprint R7541); correlate_alpha=0.859; direction_note=as named; stat_type=converted_d; value=1.3716; ci_or_se=781, 765; n=1546; wave=1; location=R7541 p.12 Results; quote=AI-dependent (n=781) 18.50+-4.03 vs non-dependent (n=765) 13.10+-3.84, P<0.001; note=Linked duplicate preprint R7541 on identical N=1546 sample (60.7% female, 781 vs 765 split, ethics 2026SQ532)

Проверено: да

---

## ST146 · Li 2026 · Acta psychologica

Основной отчёт R1427: [текст](../../fulltext/text/R1427.txt) · [PDF](../../fulltext/pdf/R1427.pdf) — «How self-efficacy influences Chinese university students' GenAI dependency: A study of the mediating roles of social anxiety and rumination and the moderating …» — [DOI](https://doi.org/10.1016/j.actpsy.2026.106762)
Расхождения в тексте: 1) Text vs Table 9 (p. 8–10): the text gives self-efficacy–GenAI dependency r = 0.287 and social anxiety–GenAI dependency r = −0.291. Table 9 row 9 gives 0.291 (self-efficacy column) and 0.287 (social anxiety column), both positive. The text values look swapped, and the sign for social anxiety disagrees; table values were extracted. The text also gives social anxiety–self-efficacy r = −0.205, but Table 9 shows +0.205. 2) Table 4 (Fornell-Larcker, labelled 'Pearson correlation') and Table 9 (Pearson) disagree for most pairs. For GenAI dependency: self-efficacy 0.092 vs 0.291; social anxiety 0.291 vs 0.287. Mindfulness (0.053) and rumination (0.133) match. Other pairs also disagree in sign, e.g., self-efficacy–rumination 0.723 (Table 4) vs −0.219 (Table 9), and self-efficacy–mindfulness 0.667 vs −0.205. 3) The text says 'H1 is thus supported' right after a positive self-efficacy correlati…
Заметка ИИ: The report has one sample: 758 Chinese university students. Correlate measures extracted: self-efficacy (GSE), social anxiety (SIAS) and mindfulness (MAAS). Rumination (RRS) is not in the dictionary and was not extracted. The report's correlations disagree between the text, Table 4 and Table 9, so the reviewer should check carefully.

### ST146-1 · Chinese university students, online survey (Wenjuanxing), CHN, n=758
Отчёты: R1427 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | YE_CHATGPT · total (T2) | **self_efficacy** · Generalized Self-Efficacy Scale (GSE) | pearson | **0.291** | **758** | 1 | Page 10, Table 9 | «9. GenAI dependency / 3.828 ± 0.748 / 0.010 / 0.099** / 0.108** / 0.062 / 0.291** / 0.287** / 0.133** / 0.053 / 1» |
| E2 | YE_CHATGPT · total (T2) | **social_anxiety** · Social Interaction Anxiety Scale (SIAS) | pearson | **0.287** | **758** | 1 | Page 10, Table 9 | «9. GenAI dependency / 3.828 ± 0.748 / 0.010 / 0.099** / 0.108** / 0.062 / 0.291** / 0.287** / 0.133** / 0.053 / 1» |
| E3 | YE_CHATGPT · total (T2) | **mindfulness** · Mindful Attention Awareness Scale (MAAS), Chinese version | pearson | **0.053** | **758** | 1 | Page 10, Table 9 | «9. GenAI dependency / ... / 0.291** / 0.287** / 0.133** / 0.053 / 1» |
| E4 | YE_CHATGPT · total (T2) | **self_efficacy** · Generalized Self-Efficacy Scale (GSE) | latent | **0.092** | **758** | 1 | Page 8, Table 4 | «GenAI dependency / 0.092 / 0.291 / 0.133 / 0.053 / 0.681» |
| E5 | YE_CHATGPT · total (T2) | **social_anxiety** · Social Interaction Anxiety Scale (SIAS) | latent | **0.291** | **758** | 1 | Page 8, Table 4 | «GenAI dependency / 0.092 / 0.291 / 0.133 / 0.053 / 0.681» |
| E6 | YE_CHATGPT · total (T2) | **mindfulness** · Mindful Attention Awareness Scale (MAAS), Chinese version | latent | **0.053** | **758** | 1 | Page 8, Table 4 | «GenAI dependency / 0.092 / 0.291 / 0.133 / 0.053 / 0.681» |

- E1: α ИИ 0.837, α коррелята 0.886; заметка: Column 5 = Self-efficacy. Text (p. 8) instead reports r = 0.287 for self-efficacy–GenAI dependency, so text and table disagree. Table value used per rules. Self-efficacy scores normalized to 0-1.
- E2: α ИИ 0.837, α коррелята 0.948; заметка: Column 6 = Social anxiety. Text (p. 9) reports r = −0.291 for social anxiety–GenAI dependency, so sign and value disagree with the table. Table value used per rules.
- E3: α ИИ 0.837, α коррелята 0.961; заметка: Column 8 = Mindfulness. MAAS higher scores = greater mindfulness.
- E4: α ИИ 0.837, α коррелята 0.886; заметка: Fornell-Larcker discriminant validity table, though labelled 'Pearson correlation and AVE square root'. Coded latent per the rule for Fornell-Larcker tables. Value differs strongly from Table 9 (0.291). The reviewer should verify the stat type.
- E5: α ИИ 0.837, α коррелята 0.948; заметка: Fornell-Larcker table labelled 'Pearson correlation'. Coded latent. Table 9 gives 0.287. The reviewer should verify the stat type.
- E6: α ИИ 0.837, α коррелята 0.961; заметка: Fornell-Larcker table labelled 'Pearson correlation'. Coded latent. Value is identical to Table 9 (0.053), so it may in fact be an observed correlation.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.29 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 758** — Page 4, 3.1; Page 7, Table 1 — «a final sample of 758 valid responses was retained for subsequent analyses.»
- **population: university_students** — Page 7, 4.1 Descriptive statistics — «A total of 758 Chinese university students participated in the survey.»
- **sampling: convenience** — Page 4, 3.1 Participants — «The links were distributed to students by their university instructors, as well as by student WeChat groups, DingTalk groups, QQ groups, and groups on other Chinese social media platforms.»
- **ai_system: general_chatbot** — Page 1, Abstract; Page 6, 3.2.5 — «an increasing number of university students are relying on generative artificial intelligence (GenAI) ... The ChatGPT dependency scale was specifically developed to quantify instrumental dependency on GenAI»

**Остальные поля:**
- country: CHN — Page 4, 3.1 Participants — «Data were collected using an online questionnaire administered via Wenjuanxing (www.sojump.com), a widely used online survey platform in China.»
- data_years: 2025 — Page 4, 3.1 Participants — «Data were collected between June 4 and June 24, 2025, yielding a total of 942 responses.»
- design: cross-sectional — Page 15, 7. Limitations — «the current study uses a cross-sectional design with self-reports»
- clinical_group: NA — NA — «NA»
- age_mean: 21.09 — Page 10, Table 9 — «2. Age | 21.09 ± 1.559»
- age_sd: 1.559 — Page 10, Table 9 — «2. Age | 21.09 ± 1.559»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 49.87 — Page 7, Table 1 — «Female | 378 | 49.87»
- mode: online — Page 4, 3.1 Participants — «Data were collected using an online questionnaire administered via Wenjuanxing»
- attention_checks: yes — Page 4, 3.1 Participants — «three attention-check items (e.g., “Please select ‘Agree’”) were embedded in the questionnaire. ... After exclusion of cases failing any of the three attention…»
- pub_status: journal — Page 1 — «Acta Psychologica 266 (2026) 106762»
- language: English — Page 1 — «How self-efficacy influences Chinese university students' GenAI dependency»
- funding_coi: Funded by National College Students Innovation and Entrepreneurship Training Program (202510346071); authors declare no competing interests. — Page 15, Funding; Declaration of competing interest — «This study was supported by National College Students Innovation and Entrepreneurship Training Program (Project No. 202510346071). ... The authors declare that…»
- notes: Participants received 2 yuan incentive. Rumination (RRS) was measured but is not in the construct dictionary, so it is not extracted. Self-efficacy scores in Table 9 normalized to 0-1. Table 4 (Fornell-Larcker table, labelled 'Pearson correlation and AVE square root') and Table 9 (Pearson correlation) give clearly different values for the same pairs; both are extracted (Table 4 coded latent). Text and Table 9 also disagree (see consistency_notes). The reviewer should check which values are valid.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited online via Wenjuanxing links shared by instructors and social media groups. — Page 4, 3.1 Participants — «disseminated through QR codes and web links. The links were distributed to students by their university instructors, as well as by student WeChat groups»
2. отклик: **unclear** — Response rate not reported; only 942 responses received and 758 retained after attention checks. Number invited unknown. — Page 4, 3.1 Participants — «yielding a total of 942 responses. After exclusion of cases failing any of the three attention checks, a final sample of 758 valid responses was retained»
3. валидная шкала зависимости от ИИ: **yes** — Uses the ChatGPT dependency scale (Ye et al., 2024), a published instrument with reported psychometric evidence. — Page 6, 3.2.5 GenAI dependency — «The ChatGPT dependency scale was specifically developed to quantify instrumental dependency on GenAI within academic settings (Ye et al., 2024).»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.837 in this sample. — Page 7, Table 2 — «GenAI dependency (GAID) | 6 | 0.837»
5. валидные шкалы коррелятов: **yes** — Extracted correlates measured with published instruments: GSE, SIAS and MAAS (Chinese version). — Pages 4-6, 3.2.1-3.2.3 — «the Social Interaction Anxiety Scale (Mattick & Clarke, 1998) ... Generalized Self-Efficacy (GSE) scale ... The Mindful Attention Awareness Scale (MAAS) (Brown…»
6. качество данных: **yes** — Three attention-check items; failing cases excluded. — Page 4, 3.1 Participants — «After exclusion of cases failing any of the three attention checks, a final sample of 758 valid responses was retained»

Правки:
- E4 удалить # duplicate latent correlate from defective Table 4 (diagonals mismatch Table 2 sqrt(AVE)); Table 9 Pearson E1 retained
- E5 удалить # duplicate latent correlate from defective Table 4; Table 9 Pearson E2 retained
- E6 удалить # duplicate latent correlate from defective Table 4; Table 9 Pearson E3 retained

Проверено: да

---

## ST147 · Maizel 2026 · Education Sciences

Основной отчёт R1557: [текст](../../fulltext/text/R1557.txt) · [PDF](../../fulltext/pdf/R1557.pdf) — «Understanding Student Dependency on AI: The Role of AI Literacy, Academic Self-Efficacy, and Resource Management Strategies» — [DOI](https://doi.org/10.3390/educsci16071123)
Расхождения в тексте: (1) Academic self-efficacy–AI dependency: Table 1 gives −0.24 and the text gives r = −0.244 (rounding; the table value is used). Effort regulation: table −0.29, text −0.290. The text says r = 0.19 is p < 0.001, but the table shows only ** (p < .01). (2) Regression: Table 2 gives β = 0.404 for using/understanding AI; Discussion says β = 0.406. Academic self-efficacy: Table 2 gives −0.20, text gives −0.197. Emotional regulation: table p = 0.43, text p = 0.435. (3) Section 2.3 names the MAILS subscales 'using and applying', 'knowing and understanding', 'detecting' and 'ethics and emotional regulation'. Table 1 and the Results use 'Using/Understanding', 'Detection', 'AI Self-Efficacy' and 'Emotional Regulation'. (4) Limitations say AI literacy was analysed as a single aggregate score, but the main regression uses the four subscales. (5) Methods say all clusters n ≥ 89; Results and Table 3 g…
Заметка ИИ: One eligible effect: AI dependence (Morales-García DAI) with MSLQ academic self-efficacy. Correlates that fit no dictionary key were not extracted: AI literacy subscales, AI self-efficacy, time management and help seeking. MSLQ effort regulation (r = −0.29) is a possible self_control mapping and is flagged for the reviewer.

### ST147-1 · Israeli higher education students, Panel4All online panel, n=478
Отчёты: R1557 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · MSLQ Self-Efficacy for Learning and Performance subscale (A… | pearson | **−0.24** | **478** | 1 | Page 10, Table 1 (row 6, column 1) | «6. Academic Self-Efficacy / −0.24 ** / 0.12 ** / 0.19 ** / 0.38 ** / 0.19 **» |

- E1: α ИИ 0.85, α коррелята 0.94; заметка: Text (Section 3.1) reports r = −0.244 for the same pair; the table value (two decimals) is extracted.

**Ключевые поля выборки:**
- **n_analysed: 478** — Page 10, Table 1 — «Table 1. Means, standard deviations, and bivariate correlations among study variables (N = 478).»
- **population: university_students** — Page 8, Section 2.1 — «228 (47.7%) were enrolled in academic colleges and 250 (52.3%) in universities.»
- **sampling: quota or online panel** — Page 9, Section 2.2 — «Panel4All, a commercial Israeli online survey platform that maintains a registered pool of approximately 100,000 active adult panelists. Recruitment was conducted by Panel4All by sending email invitations to panel members»
- **ai_system: ai_unspecified** — Page 9, Section 2.3 (1) — «The scale measures students' overreliance on AI and the extent to which AI tools have become integrated into their academic routines»

**Остальные поля:**
- country: ISR — Page 8, Section 2.1 — «Participants were 478 students enrolled in higher education institutions in Israel.»
- data_years: 2025 — Page 9, Section 2.2 — «Data were gathered between August and September 2025 through an online questionnaire administered via Panel4All»
- design: cross-sectional — Abstract, Page 1 — «completed a cross-sectional online survey assessing AI dependency, AI literacy (four subscales), academic self-efficacy, and resource management strategies»
- clinical_group: NA — NA — «NA»
- age_mean: 25.8 — Page 8, Section 2.1 — «with a mean age of 25.8 years (SD = 4.3)»
- age_sd: 4.3 — Page 8, Section 2.1 — «with a mean age of 25.8 years (SD = 4.3)»
- age_min: NR — Page 8, Section 2.1 — «Inclusion criteria were: (a) being 18 years of age or older»
- age_max: NR — NA — «NR»
- pct_female: 76 — Page 8, Section 2.1 — «One hundred and sixteen participants were male (24%) and 362 female (76%)»
- mode: online — Page 9, Section 2.2 — «through an online questionnaire administered via Panel4All»
- attention_checks: yes — Page 10, Section 2.4 — «Participants who failed attention checks were excluded prior to analysis.»
- pub_status: journal — Page 1 — «Educ. Sci. 2026, 16, 1123»
- language: English (questionnaires administered in Hebrew) — Page 10, Section 2.3 (4) — «The questionnaires were administered in Hebrew following a forward-backward translation and cross-cultural adaptation procedure»
- funding_coi: Grant from Western Galilee College; authors declare no conflict of interest — Page 18-19, Funding; Conflicts of Interest — «Funding: The study was supported by a grant from the Western Galilee College. ... Conflicts of Interest: The authors declare no conflict of interest.»
- notes: Single sample; 492 participants, 14 excluded for missing AI dependency data (listwise), N=478 analysed. Participants received panel credit points. Only academic self-efficacy maps to the construct dictionary. Not extracted: AI literacy subscales, AI self-efficacy (AI-specific, out of scope), AI emotional regulation, time/study management, help seeking. MSLQ effort regulation (r = −0.29 with AI dependency) was NOT extracted as self_control, because it is a resource-management learning strategy rather than trait self-control/self-regulation; the reviewer should decide whether it maps to self_co…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Commercial online panel (Panel4All) recruitment; not a probability sample. — Page 9, Section 2.2 — «administered via Panel4All, a commercial Israeli online survey platform»
2. отклик: **unclear** — Number of invitations and response rate not reported. — Page 9, Section 2.2 — «Recruitment was conducted by Panel4All by sending email invitations to panel members who matched the study's eligibility profile»
3. валидная шкала зависимости от ИИ: **yes** — Published development and validation study of the AI dependence scale (Morales-García et al., 2024). — Page 9, Section 2.3 (1) — «AI dependency was assessed with the 5-item scale developed and validated by Morales-García et al. (2024).»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha = 0.85 in this sample. — Page 9, Section 2.3 (1) — «Internal consistency in the present sample was α = 0.85.»
5. валидные шкалы коррелятов: **yes** — Academic self-efficacy measured with the published MSLQ Self-Efficacy for Learning and Performance subscale. — Page 9, Section 2.3 (3) — «Academic self-efficacy was measured with the 8-item Self-Efficacy for Learning and Performance subscale of the Motivated Strategies for Learning Questionnaire …»
6. качество данных: **yes** — Attention checks used; participants who failed them were excluded. — Page 10, Section 2.4 — «Participants who failed attention checks were excluded prior to analysis.»

Правки:
- # verified clean; MSLQ Effort Regulation (r=-0.290, alpha=.72) stays excluded as academic task persistence/motivational commitment rather than general self_control/self-regulation

Проверено: да

---

## ST148 · Ou 2026 · Psicologia Reflexão e Crítica

Основной отчёт R1862: [текст](../../fulltext/text/R1862.txt) — «Measuring university students’ AI dependency in the school learning contexts: a non-addictive perspective» — [DOI](https://doi.org/10.1186/s41155-026-00414-0)
Не выписано ИИ: Study 1 (17 interviewees): qualitative only, so it has no quantitative AI-dependence data. Study 2 EFA group (n=442) and CFA group (n=1804, which includes a 124-person retest subsample): used only for scale development. The only correlations reported are among the USAIDS factors and subscales, and no correlates from the dictionary were measured. Study 3 Group B (n=210): it measured only critical thinking, which is not in the construct dictionary. Not extracted from Group A: learning burnout (LBUS), because burnout is not a dictionary construct and is explicitly excluded under depression.
Лонгитюд (для описания): NA. The study is cross-sectional. The only repeat measure is a 4-week retest of the USAIDS (n=124) to check its reliability.
Расхождения в тексте: There is no correlation table; all Study 3 coefficients are given only in the Results text, to two decimals. The abstract says AI dependency had weak negative correlations with critical thinking, but the Results say only ETAI was significant (r = -0.16) and do not report the other critical-thinking coefficients. In the mental health discussion, the correlations with depression and anxiety are summarised as 'r ≈ − 0.20', but the reported values are positive (0.09 to 0.21). The Results do not give an n for each coefficient, so n is assumed to be the full group n (A=155, C=202). USAIDS alpha/omega were reported only for the Study 2 CFA sample, not for the Study 3 groups. Figure 1 shows latent inter-factor correlations of the USAIDS; they are not extracted because they are not correlates.
Заметка ИИ: Two samples were extracted from Study 3: Group A (academic self-efficacy, 4 effects) and Group C (depression and anxiety, 8 effects). The AI system is coded ai_unspecified because the instructions told participants that 'AI' could mean any AI tool, generative or not. No funding or conflict-of-interest statement was in the supplied text.

### ST148-1 · Study 3 Group A, Chinese university students, academic self-efficacy set (CHN, n=155)
Отчёты: R1862 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R1862_1 · total (T2) | **self_efficacy** · College Student Academic Self-Efficacy Scale (Liang, 2000) … | pearson | **-0.19** | **155** | 1 | Study 3, Results | «ETAI (r = -0.22, p = 0.005), KGDAI (r = -0.17, p = 0.031), and the full scale (r = -0.19, p = 0.019) of the USAIDS were significantly and negatively correlated with academic self-efficacy» |
| E2 | ADHOC_R1862_1 · Excessive trust in AI (ETAI) (T2) | **self_efficacy** · College Student Academic Self-Efficacy Scale (Liang, 2000) … | pearson | **-0.22** | **155** | 1 | Study 3, Results | «The results showed that the subscale ETAI (r = -0.22, p = 0.005)» |
| E3 | ADHOC_R1862_1 · Knowledge-retrieval dependence on AI (KRDAI) (T2) | **self_efficacy** · College Student Academic Self-Efficacy Scale (Liang, 2000) … | pearson | **-0.11** | **155** | 1 | Study 3, Results | «the correlation between the subscale KRDAI and academic self-efficacy did not reach statistical significance (r = -0.11, p = 0.159)» |
| E4 | ADHOC_R1862_1 · Knowledge-generation dependence on AI (KGDAI) (T2) | **self_efficacy** · College Student Academic Self-Efficacy Scale (Liang, 2000) … | pearson | **-0.17** | **155** | 1 | Study 3, Results | «KGDAI (r = -0.17, p = 0.031)» |

- E1: α ИИ NR, α коррелята 0.86; заметка: From the text only, two decimals; n assumed to be the Group A n.
- E2: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group A n.
- E3: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group A n.
- E4: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group A n.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.09, 0.13, 0.16, 0.17, 0.19, 0.20, 0.21 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 155** — Study 3, Participants — «Group A contained a total of 155 participants»
- **population: university_students** — Study 3, Participants — «Group A contained a total of 155 participants (Mage = 19.34, SD = 1.79), including 52 junior college students, 76 undergraduate students, and 27 graduate students»
- **sampling: convenience** — Study 3, Procedure — «contacted and introduced the survey to the class teachers or head teachers of some university student classes. After obtaining the teachers’ permissions, these students then sent the URL link of the online questionnaires to the social media groups»
- **ai_system: ai_unspecified** — Study 2, Development of the initial version of the AI dependency scale — «participants were reminded that the term “AI” in the statements can refer to any kind of AI tool, including both genAI and non-generative AI»

**Остальные поля:**
- country: CHN — Limitations and future directions — «the sample in this study was limited to students from China»
- data_years: NR — NA — «NR»
- design: validation study — Study 3: Relations to external constructs — «Study 3 was designed to investigate the associations between AI dependency and the four relevant external domains»
- clinical_group: NA — NA — «NA»
- age_mean: 19.34 — Study 3, Participants — «Group A contained a total of 155 participants (Mage = 19.34, SD = 1.79)»
- age_sd: 1.79 — Study 3, Participants — «(Mage = 19.34, SD = 1.79)»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: 63.9 (computed: 99/155) — Study 3, Participants — «with 56 males and 99 females»
- mode: online — Study 3, Procedure — «All groups of participants were asked to complete the online questionnaires voluntarily and anonymously using smartphones or computers.»
- attention_checks: NR — Study 3, Procedure — «NR»
- pub_status: journal — Header — «Venue: Psicologia Reflexão e Crítica; DOI: 10.1186/s41155-026-00414-0»
- language: English — Full text — «Measuring university students’ AI dependency in the school learning contexts: a non-addictive perspective»
- funding_coi: NR — NA — «NR»
- notes: Study 3 Groups A, B and C were recruited separately and each answered a different set of measures. Group A also completed the Learning Burnout of Undergraduates Scale; burnout is not in the construct dictionary, so it was not extracted. Correlations are reported in the text only (no table). USAIDS reliability was not reported for Group A. Study 2 CFA sample (n=1804) alphas: total .88, ETAI .79, KRDAI .72, KGDAI .79.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience recruitment through class teachers, with online links posted to class social media groups. — Study 3, Procedure — «these students then sent the URL link of the online questionnaires to the social media groups of the student classes»
2. отклик: **unclear** — No response rate reported for Study 3. — Study 3, Procedure — «NR»
3. валидная шкала зависимости от ИИ: **yes** — The USAIDS was developed and validated in Study 2 of this report (EFA, CFA, measurement invariance, reliability). — Study 2, CFA results — «This tri-factor structure of the USAIDS was confirmed in a subsequent confirmatory factor analysis of a sample of 1,804 university students.»
4. надёжность шкалы ИИ в выборке: **unclear** — Alpha and omega were reported only for the Study 2 sample (n=1804), not for Group A. — Study 2, Item quality and reliability — «0.88 for the full scale and 0.79 for ETAI, 0.72 for KRDAI, and 0.79 for KGDAI»
5. валидные шкалы коррелятов: **yes** — Academic self-efficacy was measured with the published College Student Academic Self-Efficacy Scale (Liang, 2000). — Study 3, Instrument — «The College Student Academic Self-Efficacy Scale contains two subscales (academic ability self-efficacy and academic behavior self-efficacy), with 22 items (Li…»
6. качество данных: **unclear** — No attention checks or rules for invalid responses are reported for Study 3. Study 2 excluded students who never or seldom used AI, but no such rule is stated for Study 3. — Study 3, Procedure — «NR»

Правки:
- 

Проверено: да

### ST148-2 · Study 3 Group C, Chinese university students, anxiety/depression set (CHN, n=202)
Отчёты: R1862 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R1862_1 · total (T2) | **depression** · Zung Self-Rated Depression Scale (SDS), Chinese version | pearson | **0.21** | **202** | 1 | Study 3, Results | «all of the subscales and the full scale of USAIDS were significantly and positively correlated with depression at a low level (ETAI: r = 0.19; KRDAI: r = 0.17; KGDAI: r = 0.20; the full scale: r = 0.…» |
| E2 | ADHOC_R1862_1 · Excessive trust in AI (ETAI) (T2) | **depression** · Zung Self-Rated Depression Scale (SDS), Chinese version | pearson | **0.19** | **202** | 1 | Study 3, Results | «positively correlated with depression at a low level (ETAI: r = 0.19; KRDAI: r = 0.17; KGDAI: r = 0.20; the full scale: r = 0.21)» |
| E3 | ADHOC_R1862_1 · Knowledge-retrieval dependence on AI (KRDAI) (T2) | **depression** · Zung Self-Rated Depression Scale (SDS), Chinese version | pearson | **0.17** | **202** | 1 | Study 3, Results | «positively correlated with depression at a low level (ETAI: r = 0.19; KRDAI: r = 0.17; KGDAI: r = 0.20; the full scale: r = 0.21)» |
| E4 | ADHOC_R1862_1 · Knowledge-generation dependence on AI (KGDAI) (T2) | **depression** · Zung Self-Rated Depression Scale (SDS), Chinese version | pearson | **0.20** | **202** | 1 | Study 3, Results | «positively correlated with depression at a low level (ETAI: r = 0.19; KRDAI: r = 0.17; KGDAI: r = 0.20; the full scale: r = 0.21)» |
| E5 | ADHOC_R1862_1 · total (T2) | **anxiety** · Zung Self-Rated Anxiety Scale (SAS), Chinese version | pearson | **0.16** | **202** | 1 | Study 3, Results | «only the full scale (r = 0.16, p = 0.022) and subscale ETAI (r = 0.21, p = 0.003) positively correlated with anxiety» |
| E6 | ADHOC_R1862_1 · Excessive trust in AI (ETAI) (T2) | **anxiety** · Zung Self-Rated Anxiety Scale (SAS), Chinese version | pearson | **0.21** | **202** | 1 | Study 3, Results | «subscale ETAI (r = 0.21, p = 0.003) positively correlated with anxiety» |
| E7 | ADHOC_R1862_1 · Knowledge-retrieval dependence on AI (KRDAI) (T2) | **anxiety** · Zung Self-Rated Anxiety Scale (SAS), Chinese version | pearson | **0.09** | **202** | 1 | Study 3, Results | «both of subscales KRDAI (r = 0.09, p = 0.210) and KGDAI (r = 0.13, p = 0.062) did not significantly correlate with anxiety» |
| E8 | ADHOC_R1862_1 · Knowledge-generation dependence on AI (KGDAI) (T2) | **anxiety** · Zung Self-Rated Anxiety Scale (SAS), Chinese version | pearson | **0.13** | **202** | 1 | Study 3, Results | «both of subscales KRDAI (r = 0.09, p = 0.210) and KGDAI (r = 0.13, p = 0.062) did not significantly correlate with anxiety» |

- E1: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E2: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E3: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E4: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E5: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E6: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E7: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.
- E8: α ИИ NR, α коррелята 0.86; заметка: From the text only; n assumed to be the Group C n.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.22, -0.19, -0.17, -0.11 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 202** — Study 3, Participants — «group C contained 202 participants»
- **population: university_students** — Study 3, Participants — «group C contained 202 participants (Mage = 20.13, SD = 0.52), including 69 junior college students, 104 undergraduate students, and 29 graduate students»
- **sampling: convenience** — Study 3, Procedure — «contacted and introduced the survey to the class teachers or head teachers of some university student classes. After obtaining the teachers’ permissions, these students then sent the URL link of the online questionnaires to the social media groups»
- **ai_system: ai_unspecified** — Study 2, Development of the initial version of the AI dependency scale — «participants were reminded that the term “AI” in the statements can refer to any kind of AI tool, including both genAI and non-generative AI»

**Остальные поля:**
- country: CHN — Limitations and future directions — «the sample in this study was limited to students from China»
- data_years: NR — NA — «NR»
- design: validation study — Study 3: Relations to external constructs — «Study 3 was designed to investigate the associations between AI dependency and the four relevant external domains»
- clinical_group: NA — NA — «NA»
- age_mean: 20.13 — Study 3, Participants — «group C contained 202 participants (Mage = 20.13, SD = 0.52)»
- age_sd: 0.52 — Study 3, Participants — «(Mage = 20.13, SD = 0.52)»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: 61.9 (computed: 125/202) — Study 3, Participants — «with 77 males and 125 females»
- mode: online — Study 3, Procedure — «All groups of participants were asked to complete the online questionnaires voluntarily and anonymously using smartphones or computers.»
- attention_checks: NR — Study 3, Procedure — «NR»
- pub_status: journal — Header — «Venue: Psicologia Reflexão e Crítica; DOI: 10.1186/s41155-026-00414-0»
- language: English — Full text — «Measuring university students’ AI dependency in the school learning contexts: a non-addictive perspective»
- funding_coi: NR — NA — «NR»
- notes: Separately recruited Study 3 group that answered the USAIDS, SAS and SDS. Correlations are reported in the text only (no table), and individual p-values for depression are not given. USAIDS reliability was not reported for Group C. Study 2 CFA sample alphas: total .88, ETAI .79, KRDAI .72, KGDAI .79. The age SD of 0.52 is unusually small compared with the other groups; please check it.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience recruitment through class teachers, with online links posted to class social media groups. — Study 3, Procedure — «these students then sent the URL link of the online questionnaires to the social media groups of the student classes»
2. отклик: **unclear** — No response rate reported for Study 3. — Study 3, Procedure — «NR»
3. валидная шкала зависимости от ИИ: **yes** — The USAIDS was developed and validated in Study 2 of this report (EFA, CFA, measurement invariance, reliability). — Study 2, CFA results — «This tri-factor structure of the USAIDS was confirmed in a subsequent confirmatory factor analysis of a sample of 1,804 university students.»
4. надёжность шкалы ИИ в выборке: **unclear** — Alpha and omega were reported only for the Study 2 sample (n=1804), not for Group C. — Study 2, Item quality and reliability — «0.88 for the full scale and 0.79 for ETAI, 0.72 for KRDAI, and 0.79 for KGDAI»
5. валидные шкалы коррелятов: **yes** — Anxiety and depression were measured with the published Chinese versions of the Zung SAS and SDS. — Study 3, Instrument — «The Chinese version of the Zung’s Self-Rated Anxiety Scale (SAS) consists of 20 items describing a series of anxiety symptoms (Wu, 1999).»
6. качество данных: **unclear** — No attention checks or rules for invalid responses are reported for Study 3. — Study 3, Procedure — «NR»

Правки:
- 

Проверено: да

---

## ST149 · Plensamai 2026 · Interdisciplinary Research Review

Основной отчёт R1938: [текст](../../fulltext/text/R1938.txt) · [PDF](../../fulltext/pdf/R1938.pdf) — «AI-Supported Learning, AI Dependency, and Academic Stress as Predictors of Student Burnout»
Расхождения в тексте: 1) Section 4.1 (p. 6) says participants aged 18-21 made up 74.7% of the sample. Table 1 has no 18-21 group: it shows 18-20 = 53.8%, 21-23 = 42.5% and 24-26 = 3.7%. 2) The job maps this measure to ZHANG5 (5 items), but the report uses 12 items citing Wu et al. [7] and Zhang et al. [22]. 3) The PAS was adapted to 16 items, and the report does not say how. 4) The correlations in the text (p. 8) match Table 4. 5) Pilot n is given only as a range (30-50).
Заметка ИИ: I extracted one effect: AI dependency with academic stress. Correlations with academic burnout (not in the construct dictionary) and with AI-supported learning (not a correlate) were not extracted. Multiple regression betas were not extracted.

### ST149-1 · Ubon Ratchathani University undergraduates, Thailand, n=372
Отчёты: R1938 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ZHANG5 · total (T4) | **academic_stress** · Perception of Academic Stress Scale (16 adapted items) | pearson | **0.36** | **372** | 1 | Page 8, Table 4 | «Academic stress / 3.47 / 0.65 / -0.05 / 0.36*** / 1» |

- E1: α ИИ .91, α коррелята .86; заметка: The text gives the same value: AI dependency was also positively correlated with academic stress (r = .36, p < .001). Omega for AI dependency is .92 and for academic stress .87.

**Ключевые поля выборки:**
- **n_analysed: 372** — Page 5, 3.2; Page 7, Table 3 — «A total of 372 complete and usable questionnaires were included in the final analysis.»
- **population: university_students** — Page 5, 3.2 — «The target population consisted of undergraduate students enrolled at Ubon Ratchathani University.»
- **sampling: convenience** — Page 5, 3.2 Population and Sample — «Where student enrollment data by academic field were available, proportionate stratified sampling was used ... When complete enrollment information was unavailable, quota-assisted convenience sampling was applied»
- **ai_system: general_chatbot** — Page 5, 3.2 — «had used at least one generative artificial intelligence tool, such as ChatGPT, Gemini, Microsoft Copilot, or Claude, for academic purposes during the current semester»

**Остальные поля:**
- country: THA — Page 1, Abstract — «undergraduate students at Ubon Ratchathani University»
- data_years: 2025-2026 — Page 5, 3.2 Population and Sample — «Data were collected from June 2025 to March 2026.»
- design: cross-sectional — Page 5, 3.1 Research Design — «This study employs a quantitative, cross-sectional survey design»
- clinical_group: NA — NA — «NA»
- age_mean: 20.45 — Page 6, 4.1 — «with a mean age of 20.45 years (SD = 1.64)»
- age_sd: 1.64 — Page 6, 4.1 — «with a mean age of 20.45 years (SD = 1.64)»
- age_min: 18 — Page 6, 4.1 — «The participants ranged in age from 18 to 26 years»
- age_max: 26 — Page 6, 4.1 — «The participants ranged in age from 18 to 26 years»
- pct_female: 56.5 — Page 7, Table 3 — «Female 210 56.5»
- mode: NR — Page 5, 3.3 — «Data were collected using a self-administered questionnaire»
- attention_checks: yes — Page 6, 3.5 Data Analysis — «Preliminary data screening examined missing values, careless responses, outliers, and variable distributions.»
- pub_status: journal — Page 1, header — «Volume 21, Number 4, Pages 44 -56»
- language: English — Page 1 — «AI-Supported Learning, AI Dependency, and Academic Stress as Predictors of Student Burnout»
- funding_coi: NR — NA — «NR»
- notes: Single-institution sample. Sampling was mixed: proportionate stratified sampling where enrollment data were available, otherwise quota-assisted convenience sampling. It is not reported how many participants came from each method, so it is coded convenience. The AI-dependency measure has 12 items covering cognitive, functional and emotional dependence and loss of control. It cites Wu et al. [7] and Zhang et al. [22] but is not named. The job maps it to ZHANG5, which is a 5-item scale. The only other correlate is academic burnout (MBI-SS), which is not in the dictionary and was not extracted.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Stratified sampling was used only in part. Quota-assisted convenience sampling was used when enrollment data were unavailable. — Page 5, 3.2 — «When complete enrollment information was unavailable, quota-assisted convenience sampling was applied to maintain an approximately balanced disciplinary distri…»
2. отклик: **unclear** — The report gives no response rate and no number invited. It reports only the final usable n. — Page 5, 3.2 — «A total of 372 complete and usable questionnaires were included in the final analysis.»
3. валидная шкала зависимости от ИИ: **unclear** — The instrument is not named; the report describes only 12 items and cites [7,22]. Ref [7] is a scale development and validation study, but it is unclear whether these items come from it. The item count does not match th… — Page 5, 3.3 — «AI dependency was assessed using 12 items covering cognitive, functional, and emotional dependence and loss of control [7,22].»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha .91 and omega .92 in this sample. — Page 6, 4.1; Page 7, Table 2 — «AI dependency had an alpha of .91 and an omega of .92.»
5. валидные шкалы коррелятов: **yes** — Academic stress was measured with 16 items adapted from the published Perception of Academic Stress Scale (Bedewy & Gabriel, 2015). The adaptation is not further described. — Page 5, 3.3 — «Academic stress was measured using 16 adapted items from the Perception of Academic Stress Scale [28,36].»
6. качество данных: **yes** — The report states that data were screened for careless responses. — Page 6, 3.5 — «Preliminary data screening examined missing values, careless responses, outliers, and variable distributions.»

Правки:
- # verified clean (borderline rob_6=yes: p.6 explicitly mentions screening careless responses though rule/count unstated; rob_3=unclear for unnamed 12 items mapped to ZHANG5)

Проверено: да

---

## ST150 · Qinjie 2026 · Computers and Education Artificial Intelligence

Основной отчёт R1996: [текст](../../fulltext/text/R1996.txt) · [PDF](../../fulltext/pdf/R1996.pdf) — «How high-school pressure and autonomy support are linked to dual AI learning pathways: A cross-contextual SEM analysis» — [DOI](https://doi.org/10.1016/j.caeai.2026.100621)
Расхождения в тексте: 1. The text (p.6) says mean scores "ranged from about 4.05 to 4.800", but in Table 1 the lowest mean is HSP at 4.005. 2. Table 8 prints the CM→COP difference as "þ.247", an encoding error for "+.247". 3. Appendix Table A1 claims Fornell-Larcker discriminant validity but does not report the latent inter-factor correlations, so no latent rows could be extracted. 4. Standardized SEM paths (e.g., COP→WB −0.370 China-HS, −0.222 non-China-HS, −0.421 China-Uni, −0.251 Thailand-Uni; full-sample paths shown only in Fig. 2) are not extracted because they are not zero-order correlations. 5. Subgroup sizes add up correctly (305+203 = 193+315 = 508). No conflict between the text and Table 2 for COP–WB.
Заметка ИИ: I extracted one sample (pooled N=508) with one eligible effect: COP total with subjective well-being, r = −0.425. All other correlates in Table 2 are motivational, contextual or AI-use constructs that fall outside the construct dictionary. High-School Pressure (r = 0.341 with COP) is flagged in the notes for the reviewer to decide whether it counts as academic_stress. Age and gender were not collected.

### ST150-1 · Undergraduates at universities in China (Jiangsu) and Thailand, pooled, n = 508
Отчёты: R1996 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R1996_1 · total (T2) | **wellbeing** · Subjective Well-being (WB), 4 ad hoc items (energy, study-l… | pearson | **−0.425** | **508** | 1 | Table 2 (Page 6), row COP, column WB | «COP 0.341 0.005 −0.463 0.674 −0.251 −0.371 1.000 −0.263 −0.488 −0.425 −0.420» |

- E1: α ИИ 0.922, α коррелята 0.951; заметка: Well-being measure is ad hoc (items developed for this study) and includes stress-management and sleep items. Matrix has three decimals.

**Ключевые поля выборки:**
- **n_analysed: 508** — Page 5, 2.2.8; Table 2 (full sample) — «Participants who failed at least one of these attention checks were excluded from the analytical sample (33 respondents), resulting in a final sample of 508 students»
- **population: university_students** — Page 3, 2.1 — «The sample comprised 508 undergraduate students»
- **sampling: convenience** — Page 5, 2.2.8 — «We used a convenience and volunteer sampling strategy, with targeted recruitment in both countries»
- **ai_system: general_chatbot** — Appendix A, Block 2 (Page 14) — «This semester, how often do you use generative AI for learning per week?»

**Остальные поля:**
- country: MULTI: CHN, THA — Page 5, 2.2.8 Sampling and recruitment — «Data were collected via a cross-sectional online survey administered to undergraduate students in China and Thailand.»
- data_years: 2025 — Page 3, 2.1 Participants and procedure — «The sample comprised 508 undergraduate students who participated between March and May 2025.»
- design: cross-sectional — Page 5, 2.2.8 — «This study used a cross-sectional survey with retrospective reports of high-school experiences»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 4, 2.1 — «we did not collect sensitive demographics such as age and gender.»
- age_sd: NR — Page 4, 2.1 — «we did not collect sensitive demographics such as age and gender.»
- age_min: NR — Page 4, 2.1 — «we did not collect sensitive demographics such as age and gender.»
- age_max: NR — Page 4, 2.1 — «we did not collect sensitive demographics such as age and gender.»
- pct_female: NR — Page 4, 2.1 — «we did not collect sensitive demographics such as age and gender.»
- mode: online — Page 4, 2.1 — «Participants completed an anonymous online questionnaire about their high school and current university experiences»
- attention_checks: yes — Page 5, 2.2.8 — «the final block of the questionnaire (Block 9: Quality Control and Debrief) contained two attention-check items.»
- pub_status: journal — Page 1, header — «Computers and Education: Artificial Intelligence 10 (2026) 100621»
- language: English — Page 1; Appendix A/B — «RESPONSE LANG What is the language you used to answer this survey? Options: English; Chinese.»
- funding_coi: No specific funding; authors declare no competing interests — Page 14, Funding; Declaration of competing interest — «This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors. ... The authors declare that they …»
- notes: Pooled sample recruited in China (Rednote post + five Jiangsu universities) and Thailand (four universities); subgroups (China-HS 305 / non-China-HS 203; China-Uni 193 / Thailand-Uni 315) have only SEM paths, no subgroup correlation matrices, so only the full-sample Table 2 is extracted. COP (Compulsive AI-Use Pathway, 4 items newly developed) = ad hoc AI-dependence measure. Other Table 2 variables (high-school pressure, high-school/university autonomy support, controlled/autonomous motivation, planned trigger readiness, adaptive AI use, perceived academic performance, AI-supported learning q…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience/volunteer sampling via social media post and instructor-shared links — Page 5, 2.2.8 — «We used a convenience and volunteer sampling strategy»
2. отклик: **unclear** — Response rate not reported; only the 33 attention-check exclusions are reported — Page 5, 2.2.8 — «Participants who failed at least one of these attention checks were excluded from the analytical sample (33 respondents)»
3. валидная шкала зависимости от ИИ: **yes** — COP items were newly developed for this study, but this report gives a CFA (loadings 0.890-0.911, CR .945, AVE .811) and scalar measurement invariance. Authors note discriminant validity against established measures is … — Appendix Table A1 (Page 17); Page 13, 4.6 — «COP 4 0.890-0.911 0.945 0.811; ... compulsive AI use were newly developed for the GenAI context; although their reliability and convergent validity were satisf…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha for COP in this sample = 0.922 — Table 1 (Page 4) — «COP 4.698 1.825 0.922»
5. валидные шкалы коррелятов: **no** — The only extracted correlate, subjective well-being, uses four items developed for this study — Page 5, 2.2.6 — «Subjective well-being this semester was assessed with four items developed for this study»
6. качество данных: **yes** — Two attention-check items; failures excluded — Page 5, 2.2.8 — «Participants who failed at least one of these attention checks were excluded from the analytical sample (33 respondents)»

Правки:
- 

Проверено: да

---

## ST151 · Rehman 2026 · Journal of Global Social Transformation

Основной отчёт R2073: [текст](../../fulltext/text/R2073.txt) · [PDF](../../fulltext/pdf/R2073.pdf) — «AI Dependency and Student Well-Being: The Moderating Role of Personality Traits in Social, Psychological, and Educational Outcomes» — [DOI](https://doi.org/10.71317/jgst.2.6.2026.355)
Расхождения в тексте: 1. The text rounds the Table 1 values: -.22 for SCS, .33 for ESSA and .07 for RSES. These match the table (-.219, .325, .070). The abstract gives r = -.219 and .325, which also match. 2. The abstract says there was a "less significant relation to self-esteem". In fact r = .070, p > .05, so the relation was non-significant. 3. The single-predictor betas in Table 2 (-0.22, 0.07, 0.33) duplicate the Pearson rs, so they were not extracted as separate rows. 4. The GAIDS is described as 10 items. The cited original (Goh et al., 2025) has 11 items. 5. The Discussion (p.18) says neuroticism "was related to educational stress and self-esteem in the correlation matrix". Table 1 gives Neuro–RSES = .215, a positive value, which is an unexpected sign. 6. The Discussion says the AI dependency relationship "was significantly moderated by the factor of self-esteem, openness...". This wording is confuse…
Заметка ИИ: There is one sample. Seven zero-order correlations of the GAIDS total were extracted: with self-esteem, educational/academic stress, and the five BFI traits. The correlation with social connectedness was not extracted because it fits no dictionary key. No reliabilities are reported for this sample.

### ST151-1 · University students, public and private universities, Pakistan, N=350
Отчёты: R2073 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **self_esteem** · Rosenberg Self-Esteem Scale (RSES) | pearson | **.070** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |
| E2 | GAIDS · total (T1) | **academic_stress** · Educational Stress Scale for Adolescents (ESSA) | pearson | **.325** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |
| E3 | GAIDS · total (T1) | **extraversion** · Big Five Inventory (BFI-44) Extraversion | pearson | **.088** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |
| E4 | GAIDS · total (T1) | **agreeableness** · Big Five Inventory (BFI-44) Agreeableness | pearson | **-.104** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |
| E5 | GAIDS · total (T1) | **conscientiousness** · Big Five Inventory (BFI-44) Conscientiousness | pearson | **.044** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |
| E6 | GAIDS · total (T1) | **neuroticism** · Big Five Inventory (BFI-44) Neuroticism | pearson | **-.005** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |
| E7 | GAIDS · total (T1) | **openness** · Big Five Inventory (BFI-44) Openness | pearson | **.065** | **350** | 1 | Page 10, Table 1 | «1.GENAI 2.65 .71 - -.219** .070 .325** .088 -.104 .044 -.005 .065» |

- E1: заметка: Column 3 = RSES. Text gives r = .07
- E2: заметка: Column 4 = ESSA. Text gives r = .33
- E3: заметка: Column 5 = Extr
- E4: заметка: Column 6 = Agree
- E5: заметка: Column 7 = Concient
- E6: заметка: Column 8 = Neuro
- E7: заметка: Column 9 = Open

**Ключевые поля выборки:**
- **n_analysed: 350** — Page 10, Table 1 — «Table 1: Correlational analysis of variables (N=350)»
- **population: university_students** — Page 8, Methodology — «The target population consisted of university students enrolled in public and private universities across Pakistan.»
- **sampling: convenience** — Page 8, Methodology — «Using a convenience sampling technique, a total of 350 participants (both male and female, aged 18–26 years) were selected for the quantitative phase.»
- **ai_system: mixed** — Page 8, Methodology; Page 17, Discussion — «Inclusion criteria required students to be regular users of AI tools such as ChatGPT, Grammarly, or other generative AI applications for academic or personal purposes.»

**Остальные поля:**
- country: PAK — Page 8, Methodology — «The target population consisted of university students enrolled in public and private universities across Pakistan.»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 20, Limitations of the Study — «Causal relationships cannot be confirmed in the study, because the study design was cross sectional.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NA — «NR»
- age_sd: NR — NA — «NR»
- age_min: 18 — Page 8, Methodology — «a total of 350 participants (both male and female, aged 18–26 years)»
- age_max: 26 — Page 8, Methodology — «a total of 350 participants (both male and female, aged 18–26 years)»
- pct_female: NR — Page 8, Methodology — «a total of 350 participants (both male and female, aged 18–26 years)»
- mode: mixed — Page 10, Procedure — «Participants completed the questionnaire either in person or through an online form, which took approximately 15–20 minutes to complete»
- attention_checks: NR — NA — «NR»
- pub_status: journal — Page 1, header — «Journal of Global Social Transformation (JGST) | 2(6), 232-254, 2026»
- language: English — Full text — «AI Dependency and Student Well-Being: The Moderating Role of Personality Traits in Social, Psychological, and Educational Outcomes»
- funding_coi: NR (no funding or conflict-of-interest statement) — NA — «NR»
- notes: The GAIDS (Goh et al., 2025) is described as a 10-item scale, but the original has 11 items. Only the total score is reported. The report says Cronbach's alpha was computed but gives no alpha values. The AI system is coded mixed because the inclusion criteria name ChatGPT, Grammarly and other generative AI. The Discussion (p.17) says most participants used ChatGPT as their main tool. Social connectedness (SCS; Lee & Robbins, 1995) correlates with GENAI at r = -.219, but it was not extracted because it fits no dictionary key (it measures belongingness, not loneliness or perceived social suppor…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample — Page 10, Procedure — «data were collected from 350 students enrolled in different universities using a convenience sampling technique.»
2. отклик: **unclear** — Response rate not reported — NA — «NR»
3. валидная шкала зависимости от ИИ: **yes** — The study uses the published GAIDS (Goh, Hartanto & Majeed, 2025), which has a validation study. However, the report describes it as 10 items, while the original has 11. — Page 8, Instruments; Page 22, Ref 17 — «Generative AI Dependency Scale (GAD-Scale; Goh, 2025) ... The 10-item scale uses a 5-point Likert response format»
4. надёжность шкалы ИИ в выборке: **unclear** — The report says alpha was computed but gives no values — Page 10, Data Analysis — «Reliability analysis was conducted using Cronbach’s alpha to assess the internal consistency of each scale.»
5. валидные шкалы коррелятов: **yes** — All extracted correlates were measured with published instruments: BFI-44, RSES and ESSA — Page 9, Instruments — «Big Five Inventory (BFI-44; John & Srivastava, 1999) ... Rosenberg Self-Esteem Scale (RSES; Rosenberg, 1965) ... Educational Stress Scale for Adolescents (ESSA…»
6. качество данных: **unclear** — No attention checks or rules for invalid responses are reported — Page 10, Procedure — «the collected responses were later coded and prepared for statistical analysis.»

Правки:
- 

Проверено: да

---

## ST152 · Sattar 2026 · BMC Medical Education

Основной отчёт R2209: [текст](../../fulltext/text/R2209.txt) · [PDF](../../fulltext/pdf/R2209.pdf) — «Association of self-efficacy, stress, performance expectation, and procrastination with AI dependency among medical students at a public sector university in P…» — [DOI](https://doi.org/10.1186/s12909-026-10535-w)
Расхождения в тексте: (1) Page 9: the text says performance expectation had the highest CR (0.898), "followed by academic stress (0.904), self-efficacy (0.932)". In Table 3, self-efficacy has the highest CR, so the ordering in the text is wrong; the table values are used. (2) Self-efficacy alpha is 0.807 in Table 3; the 0.91 in Methods is from the developers' study. (3) All latent correlations in Table 4 are positive, but the academic stress path is β = -0.007. Stress has r = 0.061 with AI dependency, and the correlations among predictors are small, so this is plausible, but the reviewer should check. (4) Prior AI use: 93.2% + 2.3% = 95.5%, so about 4.5% are not accounted for. (5) Table 1, Quillbot: 222 (71.91%) is not 222/310 (= 71.61%), and its percentages add up to 100.3%. (6) The significance thresholds in Methods are garbled ("f² ≥ 0.02 (t ≥ 1.96); p < 0.05 (t ≥ 2.58)"). The procrastination path has t =…
Заметка ИИ: There is one sample of 310 MBBS students. The only zero-order associations are latent correlations from the Fornell-Larcker table (Table 4); no Pearson correlation matrix is reported. Two effects were extracted: academic stress and procrastination. Self-efficacy was not extracted because it was measured with the GSE-6AI, which appears to be AI-specific; please confirm.

### ST152-1 · MBBS students, Jinnah Sindh Medical University, Karachi, PAK, n=310
Отчёты: R2209 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **academic_stress** · Academic Stress Scale (You, 2018), 6 items (item 5 removed) | latent | **0.061** | **310** | 1 | Page 9, Table 4 | «AI Dependency / 0.437 / 0.061 / 0.199 / 0.226 / 0.753» |
| E2 | DAI · total (T4) | **procrastination** · Academic Situational Procrastination Scale, 12 items (items… | latent | **0.437** | **310** | 1 | Page 9, Table 4 | «AI Dependency / 0.437 / 0.061 / 0.199 / 0.226 / 0.753» |

- E1: α ИИ 0.808, α коррелята 0.858; заметка: Fornell-Larcker latent correlation (PLS-SEM). All off-diagonal values in Table 4 are positive whereas the structural path for academic stress is β = -0.007; sign of correlations possibly not reliable — check.
- E2: α ИИ 0.808, α коррелята 0.843; заметка: Fornell-Larcker latent correlation (PLS-SEM).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.20 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 310** — Page 6, Sample size calculation — «Of the 350 students approached, 310 met the eligibility criteria ... completed the questionnaire in full, and were included in the final analysis.»
- **population: university_students** — Page 5, Methods — «Eligible participants were currently enrolled MBBS students»
- **sampling: convenience** — Page 5, Methods — «Data were collected using non-probability convenience sampling.»
- **ai_system: mixed** — Page 7, Results; Page 8, Table 1 — «ChatGPT was the most used AI tool (94.19%), followed by other tools (Table 1). ... Meta AI 193 (62.26) ... Gemini 118 (38.06) ... Quillbot 88 (28.39)»

**Остальные поля:**
- country: PAK — Page 5, Methods — «at a public sector medical university in Karachi, Pakistan»
- data_years: 2025 — Page 5, Methods — «Data were collected between February 2025 and May 2025.»
- design: cross-sectional — Page 5, Methods — «This was a cross-sectional quantitative study conducted among MBBS students enrolled across all five academic years»
- clinical_group: NA — NA — «NA»
- age_mean: 21.2 — Page 7, Results — «The mean age of participants was 21.2 ± 1.6 years»
- age_sd: 1.6 — Page 7, Results — «The mean age of participants was 21.2 ± 1.6 years»
- age_min: NR — Page 7, Results — «with most students aged between 21 and 23 years»
- age_max: NR — Page 7, Results — «with most students aged between 21 and 23 years»
- pct_female: 55.2 — Page 7, Results — «females comprised a slight majority of the sample (n = 171, 55.2%)»
- mode: paper — Page 5, Methods — «administered a paper-based, self-completed questionnaire»
- attention_checks: NR — Page 6, Sample size calculation; Page 12, Limitations — «The remaining 40 students were excluded because they were absent during data collection, declined to participate, or submitted an incomplete questionnaire.»
- pub_status: journal — Page 1, header — «RESEARCH | Article in Press BMC Medical Education»
- language: English — Page 1 — «Association of self-efficacy, stress, performance expectation, and procrastination with AI dependency among medical students»
- funding_coi: No funding; authors declare no competing interests — Page 12, Declarations — «Funding There was no funding for this study. ... Competing interests The authors declare no competing interests.»
- notes: Only zero-order associations available are latent inter-construct correlations from the Fornell-Larcker table (Table 4, PLS-SEM, SmartPLS). Self-efficacy was measured with the 'General Self-Efficacy Scale for use with artificial intelligence' (GSE-6AI); not extracted because it appears AI-specific self-efficacy (excluded from self_efficacy key) — reviewer should verify (latent r with AI Dependency = 0.199). Performance expectation (UTAUT) is out of scope (latent r = 0.226). 7 students with no prior AI use retained in the sample. Items removed for loading <.40: ASPS items 1 and 4, Academic Str…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability convenience sample from one university — Page 5, Methods — «Data were collected using non-probability convenience sampling.»
2. отклик: **yes** — 310 of 350 approached included (88.6%) — Page 6 — «Of the 350 students approached, 310 met the eligibility criteria ... completed the questionnaire in full, and were included in the final analysis.»
3. валидная шкала зависимости от ИИ: **yes** — AI Dependency Scale cites published development/validation study (Morales-García et al., 2024) — Page 7, AI dependency scale; Ref 6 — «It was operationalized using the AI Dependency Scale, which consisted of 5 items ... The reliability of this tool was established as 0.87 [6].»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.808 in this sample — Page 9, Table 3 — «AI Dependency 0.808 0.813 0.566»
5. валидные шкалы коррелятов: **yes** — Extracted correlates (Academic Stress Scale, Academic Situational Procrastination Scale) are published instruments — Page 6, Study instruments — «It was measured using the Academic Stress Scale ... [49]. ... It was measured using the Academic Situational Procrastination Scale ... [50].»
6. качество данных: **unclear** — Only incomplete questionnaires excluded; no attention checks or careless-responding screening reported — Page 12, Limitations — «the specific steps for missing-data handling besides just requiring complete responses were not evaluated in this study since all questionnaires with missing d…»

Правки:
- 

Проверено: да

---

## ST153 · Segura 2026 · Revista Tribunal

Основной отчёт R2240: [текст](../../fulltext/text/R2240.txt) · [PDF](../../fulltext/pdf/R2240.pdf) — «La dependencia de la inteligencia artificial como predictor de la autoeficacia académica en estudiantes de ingeniería de una universidad pública peruana» — [DOI](https://doi.org/10.59659/revistatribunal.v6i16.462)
Не выписано ИИ: Pilot sample of 40 students: used only to estimate reliability; no association between AI dependence and a correlate is reported for it.
Расхождения в тексте: Text and tables agree on β = −0.457, R = 0.457, R² = 0.209 and F(1,132) = 34.834. The omega values for DAI (.937) and ACAES (.837) are reported in the context of a 40-student pilot. For DAI the text also says the value supports precision "en la muestra analizada" [in the analysed sample], so it is unclear which sample the reliability comes from. Figure 1 (P-P plot of residuals) contains no extractable coefficients.
Заметка ИИ: There is one sample with one effect: DAI total × academic self-efficacy, reported as a single-predictor standardized beta. AI system was coded ai_unspecified ("generative AI tools" in academic contexts); general_chatbot could be argued instead.

### ST153-1 · Engineering students, UNJFSC Huacho, Peru, n=134
Отчёты: R2240 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · Escala de Autoeficacia Académica (ACAES), total | beta_single_predictor | **−0.457** | **134** | 1 | Page 7, Table 5 | «Dependencia de la IA −1.816 0.308 −0.457 −5.902 < .001 [−2.424; −1.207]» |

- E1: α ИИ ω = 0.937 (possibly from pilot n=40), α коррелята ω = 0.837 (pilot n=40); заметка: Simple linear regression with DAI as the only predictor; standardized β equals zero-order r. Table 3 gives R = 0.457 (unsigned). ACAES dimension scores were not related to DAI.

**⚠ Проверка скриптом (обратите внимание):**
- E1: не корреляция, а пересчёт: проверьте, что β с одним предиктором или что группы сравнения верны

**Ключевые поля выборки:**
- **n_analysed: 134** — Page 7, Table 4 — «Regresión 1 34.834 < .001 Residuo 132 ... Total 133»
- **population: university_students** — Page 4, Método — «Facultad de Ingeniería Agraria, Industrias Alimentarias y Ambiental, así como en la Facultad de Ingeniería Química y Metalúrgica»
- **sampling: convenience** — Page 4, Método — «134 estudiantes seleccionados mediante un muestreo no probabilístico por conveniencia [134 students selected by non-probability convenience sampling]»
- **ai_system: ai_unspecified** — Page 4, Método — «necesidad percibida de herramientas de inteligencia artificial generativa en contextos académicos [perceived need for generative AI tools in academic contexts]»

**Остальные поля:**
- country: PER — Page 4, Método — «estudiantes matriculados en el periodo académico 2025, en la Universidad Nacional José Faustino Sánchez Carrión (UNJFSC) [students enrolled in the 2025 academi…»
- data_years: 2025 — Page 4, Método — «La población del estudio estuvo conformada por los estudiantes matriculados en el periodo académico 2025 [The population consisted of students enrolled in the …»
- design: cross-sectional — Page 4, Método — «se ajustó a la estrategia asociativa y a un diseño predictivo transversal (DPT) [associative strategy and cross-sectional predictive design]»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 47.0 — Page 6, Table 1 — «Sexo Hombre 71 53 Mujer 63 47»
- mode: NR — Page 5, Procesamiento de los datos — «Los cuestionarios se aplicaron de manera colectiva en formato presencial y las respuestas fueron exportadas a una base de datos en Excel [Questionnaires were a…»
- attention_checks: NR — Page 5, Procesamiento de los datos — «se verificó la integridad de los registros, se codificaron las variables [record integrity was verified, variables were coded]»
- pub_status: journal — Page 1, header — «Tribunal. Revista en Ciencias de la Educación y Ciencias Jurídicas / Volumen 6 / N° 16 / julio - septiembre 2026»
- language: Spanish — Full text — «La dependencia de la inteligencia artificial como predictor de la autoeficacia académica en estudiantes de ingeniería de una universidad pública peruana»
- funding_coi: No funding; authors declare no conflict of interest — Page 11, Acerca de; Page 1 — «Financiamiento: Los autores declaran que no recibieron financiamiento para esta investigación. ... Conflicto de interés: Los autores declaran no tener conflict…»
- notes: Questionnaires were given in person, as a group; the report does not say whether on paper or on a device, so mode = NR. Age not reported. 32.1% of students also work. DAI described as measuring dependence on generative AI tools in academic contexts; no specific product named.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability convenience sample — Page 4, Método — «muestreo no probabilístico por conveniencia [non-probability convenience sampling]»
2. отклик: **unclear** — Response rate not reported — Page 4, Método — «considerando criterios de accesibilidad y disposición voluntaria para participar [accessibility and voluntary willingness to participate]»
3. валидная шкала зависимости от ИИ: **yes** — DAI scale has a published development/validation study (Morales-García et al., 2024) — Page 4, Método; Page 13, References — «Escala de Dependencia a la Inteligencia Artificial (DAI)... (Morales-García et al., 2024)»
4. надёжность шкалы ИИ в выборке: **unclear** — Omega = .937 is reported right after a 40-student pilot; unclear whether it was computed in the analysed sample (n=134) or in the pilot — Page 4, Método — «se llevó a cabo una prueba piloto dirigida a 40 estudiantes. Para el presente estudio, la confiabilidad del cuestionario se calculó mediante el coeficiente ome…»
5. валидные шкалы коррелятов: **yes** — Academic self-efficacy measured with ACAES, a published validated instrument — Page 5, Método — «Escala de Autoeficacia Académica (ACAES), desarrollada y validada por Galleguillos-Herrera y Olmedo-Moreno (2019)»
6. качество данных: **unclear** — Only general data cleaning/integrity check described; no attention checks or invalid-response rule — Page 5, Procesamiento de los datos — «respuestas fueron exportadas a una base de datos en Excel para su depuración. En este proceso, se verificó la integridad de los registros»

Правки:
- 

Проверено: да

