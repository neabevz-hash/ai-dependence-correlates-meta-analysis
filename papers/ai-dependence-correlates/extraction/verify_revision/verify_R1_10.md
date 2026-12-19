# Проверка выписывания — файл 10 из 11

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

## ST214 · Wang 2026 · Acta psychologica

Основной отчёт R8003: [текст](../../fulltext/text/R8003.txt) · [PDF](../../fulltext/pdf/R8003.pdf) — «Autonomy satisfaction and bedtime procrastination among generation Z university students: The serial mediating roles of general self-efficacy and AI dependence.» — [DOI](https://doi.org/10.1016/j.actpsy.2026.108044)
Расхождения в тексте: The Pearson correlations in the text (p.5) match Table 2: AID–GESE −0.462 and AID–BP 0.470. Table 3 gives latent (CFA) correlations that differ slightly from the observed ones: −0.482 and 0.504. Both types are extracted. Table 5 gives SEM path betas, which are not extracted. Instrument attribution: the Methods credit the 5-item AI Dependence Scale to Huang et al. (2024), a cross-lagged study of adolescents. The job instrument list maps it to the DAI family (Morales-García et al., 2024), and the Introduction defines AI dependence by citing Wu et al. (2025). The reviewer should check which scale's items were used. Sampling: the report calls it cluster sampling, but classes were included only if their instructor agreed, so it is coded convenience. No figure-only coefficients.
Заметка ИИ: One sample. Four effect rows: AI dependence with general self-efficacy and with bedtime procrastination, each as an observed Pearson and a latent correlation. Age is not reported.

### ST214-1 · Chinese undergraduates, 4 universities in Shandong, Anhui and Jiangsu, CHN, n=717
Отчёты: R8003 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · General Self-Efficacy Scale (GSES), Chinese version | pearson | **-0.462** | **717** | 1 | Page 6, Table 2 | «3. AID / 3.10 / 0.89 / −0.317 / 0.336 / −0.555* / −0.462* / –» |
| E2 | DAI · total (T4) | **procrastination** · Bedtime Procrastination Scale (BPS), Chinese version (Ma et… | pearson | **0.470** | **717** | 1 | Page 6, Table 2 | «4. BP / 3.03 / 1.08 / −0.056 / −1.083 / −0.412* / −0.387* / 0.470* / –» |
| E3 | DAI · total (T4) | **self_efficacy** · General Self-Efficacy Scale (GSES), Chinese version | latent | **-0.482** | **717** | 1 | Page 6, Table 3 (Fornell–Larcker) | «3. AID / − 0.584 / − 0.482 / 0.856» |
| E4 | DAI · total (T4) | **procrastination** · Bedtime Procrastination Scale (BPS), Chinese version (Ma et… | latent | **0.504** | **717** | 1 | Page 6, Table 3 (Fornell–Larcker) | «4. BP / − 0.445 / − 0.412 / 0.504 / 0.738» |

- E1: α ИИ 0.94, α коррелята 0.93; заметка: Matches text p.5: r = −0.462, p < .001.
- E2: α ИИ 0.94, α коррелята 0.92; заметка: Bedtime procrastination. Matches text p.5: r = 0.470, p < .001.
- E3: α ИИ 0.94, α коррелята 0.93; заметка: Latent construct correlation from the CFA model.
- E4: α ИИ 0.94, α коррелята 0.92; заметка: Latent construct correlation from the CFA model. Bedtime procrastination.

**Ключевые поля выборки:**
- **n_analysed: 717** — Page 4, 2.1 Participants — «This resulted in a final analytic sample of 717 participants, yielding an effective response rate of 95.6%.»
- **population: university_students** — Page 4, 2.1 Participants — «All participants were undergraduate students ranging from their freshman to senior years.»
- **sampling: convenience** — Page 4, 2.1 Participants — «Course instructors at the participating universities were invited to assist with data collection, and classes taught by instructors who agreed to participate were selected as sampling clusters.»
- **ai_system: ai_unspecified** — Page 5, 2.2.2 AI dependence — «“I have tried to reduce the amount of time I spend on AI but failed” and “I feel anxious and upset when I cannot use artificial intelligence”»

**Остальные поля:**
- country: CHN — Page 4, 2.1 Participants — «Participants were recruited from four universities across three provinces in China (Shandong, Anhui, and Jiangsu).»
- data_years: 2025 — Page 4, 2.1 Participants — «Data were collected between May 5 and June 20, 2025, using a cluster sampling method»
- design: cross-sectional — Page 1, Abstract — «A cross-sectional survey was conducted among 717 Chinese university students using cluster sampling.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 42.8 — Page 4, 2.1 Participants — «The gender distribution comprised 410 males (57.2%) and 307 females (42.8%).»
- mode: online — Page 4, 2.1 Participants — «No missing data were identified because the online questionnaire platform required responses to all items before submission.»
- attention_checks: yes — Page 4, 2.1 Participants — «33 questionnaires were excluded because they exhibited straight-lining response patterns or had completion times of less than 3 min, indicating insufficient re…»
- pub_status: journal — Page 1, header — «Acta Psychologica 271 (2026) 108044»
- language: English — Full text — «Autonomy satisfaction and bedtime procrastination among generation Z university students»
- funding_coi: Shandong Provincial Social Science Planning Research Project (Youth Project, No. 26DJYJ13); no competing interests declared — Page 9, Funding declaration; Declaration of competing inter… — «This research was supported by the Shandong Provincial Social Science Planning Research Project (Youth Project, No. 26DJYJ13). ... No competing interests in th…»
- notes: Questionnaire was given in class (15 min before lectures) on an online platform. Participants got 1 RMB. The report gives no age data. Autonomy satisfaction (BPNSS autonomy subscale) is also measured, but it fits no dictionary construct, so it is not extracted. The report credits the AI dependence scale to Huang et al. (2024); the job list maps it to the DAI family. Table 3 latent correlations come from the CFA measurement model.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Called cluster sampling, but classes were chosen by whether instructors agreed to take part. This is non-probability (convenience) selection. — Page 4, 2.1 Participants — «classes taught by instructors who agreed to participate were selected as sampling clusters»
2. отклик: **yes** — 750 questionnaires were distributed and 717 were valid, an effective response rate of 95.6% (≥60%). — Page 4, 2.1 Participants — «A total of 750 questionnaires were distributed... yielding an effective response rate of 95.6%.»
3. валидная шкала зависимости от ИИ: **yes** — Uses a published 5-item AI Dependence Scale (job list: DAI). This report also gives CFA evidence for it in this sample: loadings .829-.911, CR and AVE above thresholds. — Page 5, 2.2.2; Page 6, 3.3 — «AI dependence was assessed using a five-item AI Dependence Scale developed by Huang et al. (2024)... factor loadings ranged from ... 0.829 to 0.911 for AI depe…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha in this sample is 0.94. — Page 5, 2.2.2 — «In this study, Cronbach's α for the scale was 0.94.»
5. валидные шкалы коррелятов: **yes** — Both extracted correlates use published instruments: GSES (Schwarzer & Jerusalem; Chinese validation) and BPS (Kroese et al.; Chinese version by Ma et al.). — Page 5, 2.2.2-2.2.3 — «General Self-Efficacy Scale (GSES) developed by Schwarzer and Jerusalem (1995)... Bedtime Procrastination Scale (BPS) originally developed by Kroese et al. (20…»
6. качество данных: **yes** — Responses with straight-lining or completion times under 3 min were excluded. — Page 4, 2.1 Participants — «33 questionnaires were excluded because they exhibited straight-lining response patterns or had completion times of less than 3 min»

Правки:
- E1.exposure_family = HUANG5 # p.5 Sec 2.2.2 explicitly uses Huang et al. (2024) 5-item AI Dependence Scale (HUANG5, total, T1 in instruments.csv), not DAI
- E2.exposure_family = HUANG5 # Huang et al. (2024) 5-item AI Dependence Scale
- E3.exposure_family = HUANG5 # Huang et al. (2024) 5-item AI Dependence Scale
- E4.exposure_family = HUANG5 # Huang et al. (2024) 5-item AI Dependence Scale

Проверено: да

---

## ST215 · Wei 2026 · Frontiers in psychology

Основной отчёт R8018: [текст](../../fulltext/text/R8018.txt) — «Psychological mechanisms of perceived technological dependence on generative artificial intelligence tools: perceived knowledge, trust, anxiety, and self-effic…» — [DOI](https://doi.org/10.3389/fpsyg.2026.1928967)
Расхождения в тексте: The text and tables agree. The text reports the UI–PTD latent correlation as 0.644 and the HTMT as 0.743, which match Tables 5 and 6. The PTD–ARA latent correlation (−0.405) is given only in Table 5. No figure-only coefficients.
Заметка ИИ: One sample and one eligible effect: perceived technological dependence (PTD) with AIGC-related anxiety (latent r = −0.405). AIGC-specific self-efficacy (latent r with PTD = 0.321) was not extracted because AI self-efficacy is excluded by the construct dictionary. The reviewer may want to confirm this decision.

### ST215-1 · Chinese undergraduate design students with AIGC experience, CHN, n=526
Отчёты: R8018 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R8018_1 · total (T2) | **ai_anxiety** · AIGC-related anxiety (F1–F4, study-specific items adapted f… | latent | **−0.405** | **526** | 1 | Table 5 (Fornell-Larcker criterion) | «ARA / −0.576 / −0.392 / −0.362 / −0.405 / 0.892 (columns UI / TR / PR / PTD / ARA)» |

- E1: α ИИ 0.877, α коррелята 0.914; заметка: Latent-variable (PLS construct score) correlation from the Fornell-Larcker table. No observed Pearson correlation is reported. HTMT (0.453) was not extracted.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.32 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 526** — Materials and methods, Participants and data collection; Table 1 — «Of the 537 submitted questionnaires, 11 were excluded because the respondents reported no such experience, leaving 526 for analysis.»
- **population: university_students** — Materials and methods, Participants and data collection — «to recruit undergraduate students in design-related disciplines in China»
- **sampling: convenience** — Theoretical implications — «These findings are grounded in a convenience sample of Chinese design students with prior AIGC experience»
- **ai_system: ai_unspecified** — AIGC-supported design creation; Limitations — «the term encompasses generative AI applications used in design creation, including text-based, image-generating, and multimodal tools ... The survey did not identify the AIGC platforms respondents used»

**Остальные поля:**
- country: CHN — Materials and methods, Participants and data collection — «to recruit undergraduate students in design-related disciplines in China»
- data_years: 2025 — Materials and methods, Participants and data collection — «Between June and August 2025, the questionnaire link was shared in course-related and student group chats»
- design: cross-sectional — Abstract — «This study analyzed cross-sectional survey responses from 526 undergraduate students in design-related disciplines»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 48.7 — Table 1 — «The sample included 270 male students (51.3%) and 256 female students (48.7%).»
- mode: online — Materials and methods, Participants and data collection — «the questionnaire link was shared in course-related and student group chats»
- attention_checks: NR — Materials and methods, Participants and data collection — «Of the 537 submitted questionnaires, 11 were excluded because the respondents reported no such experience, leaving 526 for analysis.»
- pub_status: journal — Header — «Year: 2026; venue: Frontiers in psychology; DOI: 10.3389/fpsyg.2026.1928967»
- language: English — Full text — «Psychological mechanisms of perceived technological dependence on generative artificial intelligence tools»
- funding_coi: No funding received; authors declare no conflict of interest — Funding Statement; Conflict of interest — «The author(s) declared that financial support was not received for this work ... conducted in the absence of any commercial or financial relationships that cou…»
- notes: AI-dependence measure: Perceived Technological Dependence (PTD), 4 study-specific items (J1–J4), 5-point Likert, alpha = 0.877. Only eligible correlate is AIGC-related anxiety (coded ai_anxiety). Self-efficacy here is AIGC-specific self-efficacy (confidence in using AIGC for design tasks) and was not extracted (AI self-efficacy excluded by dictionary). Trust, usage intention, perceived usefulness/ease of use/reliability/intelligence and perceived AIGC knowledge are not dictionary constructs. Exclusion of 11 respondents was for eligibility (no AIGC experience), not careless responding. Age not…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through course and student group chats. — Participants and data collection; Theoretical implications — «the questionnaire link was shared in course-related and student group chats ... a convenience sample of Chinese design students»
2. отклик: **unclear** — Only the number of submitted questionnaires (537) is reported; there is no denominator, response rate or comparison of non-responders. — Participants and data collection — «Of the 537 submitted questionnaires, 11 were excluded»
3. валидная шкала зависимости от ИИ: **yes** — Study-specific 4-item PTD scale with no published validation, but this report gives a psychometric evaluation: loadings, CR, AVE, Fornell-Larcker, HTMT and cross-loadings. Reviewer should confirm that this counts as a v… — Table 4; Discriminant validity — «Perceived technological dependence | J1–J4 | 0.898, 0.795, 0.849, 0.877 | 0.877 | 0.916 | 0.732»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.877 in this sample. — Table 4 — «Perceived technological dependence | J1–J4 | 0.898, 0.795, 0.849, 0.877 | 0.877 | 0.916 | 0.732»
5. валидные шкалы коррелятов: **no** — AIGC-related anxiety was measured with 4 items the authors worded themselves. They cite only a theoretical or measurement basis, not a named published instrument. — Table 2 and note — «AIGC-related anxiety | Tension or concern when using AIGC tools. | Venkatesh (2000), Wilson et al. (2023) | F1–F4 ... The cited works provide the theoretical o…»
6. качество данных: **unclear** — No attention checks or careless-responding screening are reported. The only exclusion was on eligibility (no AIGC experience). — Participants and data collection — «11 were excluded because the respondents reported no such experience»

Правки:
- 

Проверено: да

---

## ST216 · Yamada 2026 · Zenodo (CERN European Organization for Nuclear Research)

Основной отчёт R8049: [текст](../../fulltext/text/R8049.txt) · [PDF](../../fulltext/pdf/R8049.pdf) — «Aligning to a Moving Target: When AI Gazes into the Human, the Human Also Adjusts into AI» — [DOI](https://doi.org/10.5281/zenodo.24142247)
Расхождения в тексте: The report gives no pooled zero-order correlation between emotional dependence (item 11) and loneliness (item 36b). It gives correlations only within the three social-support tertiles, under two codings of non-users. Users-only tertile ns (2,653 + 2,873 + 3,271 = 8,797) match the analytic n. Sensitivity ns (3,964 + 3,819 + 4,156 = 11,939) match the total N. The phrase 'treated ... as missing (n = 8,797)' (p. 11) is ambiguous, but the tertile sums show 8,797 is the analysed n of users, not the number of missing cases. The tertile cut-offs are the same under both codings, but group sizes differ because non-users were added. Not extracted: the regression interaction coefficients (0.091; 0.0788), the average marginal effects and the Cramér's V values for items 9a–9d, because they are multivariable or not dependence × correlate pairs. Scale construction is said to follow Shibata & Yamada (20…
Заметка ИИ: Exposure: the job's instrument list assigns the item 11 composite (emotional dependence on one's own AI) to the IAT_ADAPTED family, total score. The report gives no subscale scores and no reliability. Only subgroup (tertile) correlations are available, so the reviewer should decide how to use them (e.g., pool the tertiles). No figures with coefficients are present.

### ST216-1 · LSWS2026 Japanese national web survey of adults, JPN, N = 11,939 (AI users n = 8,797)
Отчёты: R8049 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | IAT_ADAPTED · total (T4) | **loneliness** · LSWS2026 item 36b (loneliness) | pearson | **0.069** | **2653** | 1 | Page 13, Section 6, Initial analysis results | «the correlation between emotional dependence on AI (item 11) and loneliness (item 36b) within each tertile was r = 0.069 in the low-support tertile (n = 2,653)» |
| E2 | IAT_ADAPTED · total (T4) | **loneliness** · LSWS2026 item 36b (loneliness) | pearson | **0.179** | **2873** | 1 | Page 13, Section 6, Initial analysis results | «r = 0.179 in the middle tertile (n = 2,873)» |
| E3 | IAT_ADAPTED · total (T4) | **loneliness** · LSWS2026 item 36b (loneliness) | pearson | **0.264** | **3271** | 1 | Page 13, Section 6, Initial analysis results | «r = 0.264 in the high-support tertile (n = 3,271) (all p < 0.001)» |

- E1: заметка: Subgroup correlation: low social-support tertile (item 17, 12–50 points), AI users only. No pooled correlation is reported. The r type is not stated (assumed Pearson). Sensitivity-coding value: r = 0.0854 (n = 3,964).
- E2: заметка: Subgroup correlation: middle social-support tertile (51–65 points), AI users only. The r type is not stated (assumed Pearson). Sensitivity-coding value: r = 0.1842 (n = 3,819).
- E3: заметка: Subgroup correlation: high social-support tertile (66–84 points), AI users only. The r type is not stated (assumed Pearson). Sensitivity-coding value: r = 0.2458 (n = 4,156).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.09, 0.25 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 8,797 (AI users; non-users treated as missing); sensitivity analysis n = 11,939 with non-users coded as no dependence** — Page 13, Section 6; Page 11, Section 5 — «The initial analysis of item 11 treated the response “I have never used AI” as missing (n = 8,797). In the sensitivity analysis ... non-users were coded as having no emotional dependence, yielding n = 11,939.»
- **population: general_adults** — Page 10, Section 5 — «The respondents are 11,939 Japanese adults»
- **sampling: quota or online panel** — Page 10, Section 5 — «The data are the Lifelong Sciences Web Survey 2026 (LSWS2026; questionnaire cover title: National Survey on Life Course), a national survey that Shibata conducted through a survey company»
- **ai_system: ai_unspecified** — Page 10-11, Section 5 — «the frequency of text chat and voice conversation in the past year (items 10a and 10b; all respondents), and emotional dependence on one’s own AI (items 11a to 11e; a five-point scale with the added option “I have never used AI”)»

**Остальные поля:**
- country: JPN — Page 10, Section 5 — «The respondents are 11,939 Japanese adults, and the questionnaire consists of 63 items.»
- data_years: 2026 — Page 10, Section 5 — «a national survey that Shibata conducted through a survey company from January to March 2026»
- design: cross-sectional — Page 10, Part 2 — «What cross-sectional data can show here is association; change in preferences over time, decline in judgment capacity, and the endogenization of the alignment …»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: NR — NR — «NR»
- mode: online — Page 10, Section 5 — «Lifelong Sciences Web Survey 2026 (LSWS2026»
- attention_checks: NR — NR — «NR»
- pub_status: preprint — Title page / venue metadata — «venue: Zenodo (CERN European Organization for Nuclear Research); DOI: 10.5281/zenodo.24142247»
- language: English — Full text — «Aligning to a Moving Target: When AI Gazes into the Human, the Human Also Adjusts into AI»
- funding_coi: MEXT KAKENHI JP20H05805 and JSPS KAKENHI JP25K05483; authors declare no competing interests — Page 18 Funding; Page 19 Disclosure statement — «supported by MEXT KAKENHI Grant Number JP20H05805 and JSPS KAKENHI Grant Number JP25K05483. ... The authors report there are no competing interests to declare.»
- notes: No pooled (whole-sample) zero-order correlation between AI dependence and loneliness is reported; only within social-support tertiles. Extracted rows are the users-only tertile correlations (initial analysis, n = 8,797 total). Sensitivity analysis (non-users coded as no dependence, n = 11,939) gives r = 0.0854 (low support, n = 3,964), 0.1842 (middle, n = 3,819), 0.2458 (high, n = 4,156); these are the same respondents plus non-users and should not be pooled with the users-only rows. They are not extracted as separate rows. No zero-order correlations with social support (item 17), self-esteem…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Web survey run through a survey company (commercial online panel implied). No probability sampling is described and no weighting was applied. — Page 10-11, Section 5 — «a national survey that Shibata conducted through a survey company from January to March 2026 ... No weighting is applied.»
2. отклик: **unclear** — No response rate or comparison of non-responders is reported. — NR — «NR»
3. валидная шкала зависимости от ИИ: **no** — Item 11 (11a–11e) is a study-specific composite of questionnaire items, described only by example wordings. No published validation is cited and no psychometric evidence is reported. — Page 8-9, Section 4; Page 11, Section 5 — «Self-reports such as “I honestly believe that if I lost access to my AI, I would not be able to bear it” and “Honestly, I always need my AI to be available”»
4. надёжность шкалы ИИ в выборке: **unclear** — No alpha or omega is reported for the item 11 composite. — NR — «NR»
5. валидные шкалы коррелятов: **unclear** — Loneliness is questionnaire item 36b. No instrument is named, and it appears to be a single item. — Page 11, Section 5 — «social support (item 17), loneliness (item 36b)»
6. качество данных: **unclear** — No attention checks, careless-responding screening or rules for invalid responses are reported. — NR — «NR»

Правки:
- 

Проверено: да

---

## ST217 · Yang 2026 · Advances in Educational Technology and Psychology

Основной отчёт R8061: [текст](../../fulltext/text/R8061.txt) · [PDF](../../fulltext/pdf/R8061.pdf) — «Generative AI Dependence on Master's Students' Study Engagement: Serial Mediation by Academic Burnout and Procrastination» — [DOI](https://doi.org/10.23977/aetp.2026.100409)
Лонгитюд (для описания): This is a four-wave time-lagged design in which each construct was measured only once (GAIDS total at T1, academic boredom at T2, academic procrastination at T3, learning engagement at T4), October 2025 to April 2026. Baseline levels were not controlled and the report gives no cross-lagged paths. In the serial mediation (PROCESS Model 6), the standardized paths were: T1 dependency → T2 boredom β=0.783; T1 dependency → T3 procrastination β=0.334; T2 boredom → T3 procrastination β=0.358; T3 procrastination → T4 engagement β=−0.860; T2 boredom → T4 engagement β=0.319; direct T1 dependency → T4 engagement β=−0.118; total effect β=−0.397. The serial indirect effect was B=−0.357, 95% CI [−0.462, −0.257].
Расхождения в тексте: 1) The title says 'Academic Burnout', but the keywords, abstract and methods measure 'Academic Boredom' (AEQ-S). Burnout was not measured. 2) The abstract reports 'B=−0.397' for dependency → engagement, but in Table 2 −0.397 is β; B is −0.586. 3) The ethics approval number/date (2026-06-02) falls after the data collection period (Oct 2025–Apr 2026). 4) The Figure 2 note reads '**:p<0.001;***:p<0.001', which looks like a typo. The Figure 2 standardized path coefficients are paths and were not extracted. 5) Table 1 r values match the Table 2 single-predictor β values (0.783, −0.397), which is consistent. 6) Correlations are reported for the GAIDS total only; no subscale correlations are given.
Заметка ИИ: There is one sample and two effects (GAIDS total with academic boredom and with academic procrastination). Both are cross-occasion correlations because the time-lagged design measures each construct at a different wave. Please check whether AEQ-S academic boredom is eligible for the 'boredom' key.

### ST217-1 · Master's students, Shaanxi & Gansu universities, China, n=646 (four-wave time-lagged survey)
Отчёты: R8061 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **boredom** · AEQ-S learning-related boredom subscale (academic boredom) | pearson | **0.783** | **646** | lagged: T1-T2 | Page 4, Table 1 | «2. Academic boredom / 0.911 / 0.911 / 3.002 / 0.872 / 0.783***» |
| E2 | GAIDS · total (T1) | **procrastination** · Chinese Aitken Procrastination Inventory-Short Form (academ… | pearson | **0.615** | **646** | lagged: T1-T3 | Page 4, Table 1 | «3. Academic procrastination 0.934 / 0.934 / 3.002 / 1.004 / 0.615*** / 0.620***» |

- E1: α ИИ 0.915, α коррелята 0.911; заметка: GenAI dependency measured at T1, academic boredom at T2; no same-occasion correlation exists. Academic (learning-related) boredom rather than general boredom proneness; reviewer to confirm eligibility.
- E2: α ИИ 0.915, α коррелята 0.934; заметка: GenAI dependency measured at T1, academic procrastination at T3; no same-occasion correlation exists.

**⚠ Проверка скриптом (обратите внимание):**
- E1, E2: корреляция между разными замерами (lagged): идёт в анализ, только если нет корреляции одного замера

**Ключевые поля выборки:**
- **n_analysed: 646** — Page 4, Table 1 note — «Note: N=646. *** p<0.001.»
- **population: university_students** — Page 3, 2.1 — «The sample included 364 first-year, 262 second-year, and 20 third-year master's students.»
- **sampling: convenience** — Page 2, 2.1; Page 3 — «Participants were master's students from several universities in Shaanxi and Gansu Provinces, China... Questionnaires were administered online via Wenjuanxing»
- **ai_system: general_chatbot** — Page 3, 2.2.1 — «Participants responded with reference to the GenAI tool they had used most frequently for learning during the previous month.»

**Остальные поля:**
- country: CHN — Page 2, 2.1 — «Participants were master's students from several universities in Shaanxi and Gansu Provinces, China.»
- data_years: 2025-2026 — Page 2, 2.1 — «Data collection took place from October 2025 to April 2026.»
- design: other — Page 2, 2.1; Page 4, 2.3 — «X, M1, M2, and Y represented T1 GenAI dependency, T2 academic boredom, T3 academic procrastination, and T4 learning engagement, respectively.»
- clinical_group: NA — NA — «NA»
- age_mean: 22.34 — Page 3, 2.1 — «Participants ranged in age from 18 to 29 years (M=22.34, SD=2.23)»
- age_sd: 2.23 — Page 3, 2.1 — «Participants ranged in age from 18 to 29 years (M=22.34, SD=2.23)»
- age_min: 18 — Page 3, 2.1 — «Participants ranged in age from 18 to 29 years»
- age_max: 29 — Page 3, 2.1 — «Participants ranged in age from 18 to 29 years»
- pct_female: 53.87 — Page 3, 2.1 — «including 298 men (46.13%) and 348 women (53.87%)»
- mode: online — Page 3, 2.1 — «Questionnaires were administered online via Wenjuanxing, and electronic informed consent was obtained before participation.»
- attention_checks: yes — Page 2-3, 2.1 — «Questionnaires with obvious straight-line response patterns, internally inconsistent responses, or implausible completion times were excluded.»
- pub_status: journal — Page 1, header — «Advances in Educational Technology and Psychology (2026) Clausius Scientific Press, Canada DOI: 10.23977/aetp.2026.100409»
- language: English — Full text — «Generative AI Dependence on Master's Students' Study Engagement: Serial Mediation by Academic Burnout and Procrastination»
- funding_coi: NR — Full text — «No funding or conflict-of-interest statement in the report.»
- notes: Four-wave time-lagged design: each construct measured only once (GenAI dependency T1, academic boredom T2, academic procrastination T3, learning engagement T4); hence all extracted correlations are cross-occasion. GAIDS total computed as the average of the three dimension means. AI system: unspecified GenAI tool most used for learning, coded general_chatbot. Learning engagement (UWES-S-9) not in construct dictionary, not extracted. 699 recruited, 646 retained (92.42%). Academic boredom is domain-specific habitual learning-related boredom (AEQ-S), not task-state boredom; reviewer should confir…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample of master's students from several universities recruited via online platform Wenjuanxing; no probability sampling. — Page 2-3, 2.1 — «Participants were master's students from several universities in Shaanxi and Gansu Provinces, China... Questionnaires were administered online via Wenjuanxing»
2. отклик: **unclear** — Only retention among recruited participants (92.42%) reported; the response rate to the initial invitation is not reported. — Page 2, 2.1 — «A total of 699 participants were initially recruited. After data cleaning, complete matched data from all four waves were retained for 646 participants, yieldi…»
3. валидная шкала зависимости от ИИ: **yes** — Published GAIDS (Goh et al., 2025) with scale development and validation. — Page 3, 2.2.1; Ref [3] — «GenAI dependency was measured with the Generative AI Dependency Scale developed by Goh et al.[3].»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.915 and omega 0.916 for the total score in this sample. — Page 3, 2.2.1; Page 4, Table 1 — «1. GenAI dependency | 0.915 | 0.916 | 2.899 | 0.864»
5. валидные шкалы коррелятов: **yes** — Academic boredom (AEQ-S learning-related boredom subscale) and academic procrastination (Chinese Aitken Procrastination Inventory-Short Form) are published instruments. — Page 3, 2.2.2-2.2.3 — «assessed using the learning-related boredom subscale of the Achievement Emotions Questionnaire-Short[14]... measured using the Chinese Aitken Procrastination I…»
6. качество данных: **yes** — Stated exclusion rules for straight-lining, inconsistent responses and implausible completion times. — Page 2-3, 2.1 — «Questionnaires with obvious straight-line response patterns, internally inconsistent responses, or implausible completion times were excluded.»

Правки:
- 

Проверено: да

---

## ST218 · Yin 2026 · Journal of Intelligence

Основной отчёт R8070: [текст](../../fulltext/text/R8070.txt) — «Cognitive Regulation in Generative AI Use: A Network Study of Anxiety and Dependence Among Foreign Language Majors.» — [DOI](https://doi.org/10.3390/jintelligence14110280)
Не выписано ИИ: Written-interview sample (n = 21, recruited by consent to paid interviews; qualitative only, no AI-dependence correlations). Subgroup networks (first-year n = 108, fourth-year n = 147; lower/upper-year groups n = 112/166; covariate-analysis subset n = 278) are subsets of the main sample and are not separate samples.
Лонгитюд (для описания): NA. The study is cross-sectional. The two collection periods (July for first-years; August–September for other years) are separate cohorts, not panel waves.
Расхождения в тексте: Only the zero-order correlation between social-comparison anxiety and dependence (0.434) is given in the text. Other zero-order correlations with dependence (e.g., AI unease, replacement unease, self-regulatory competence) and the subscale-specific alphas may be in Table 1 or Supplementary Tables S4–S6, which were not provided; the reviewer should check them. Partial and regularized network edges (e.g., 0.177; dependence–immediate-reward preference 0.208; dependence–substitution belief 0.264) were not extracted. In the first-year cohort (n = 108), the zero-order correlation between social comparison and dependence was 0.258. Figures 1–5 show network edges only graphically; nothing was extracted from them.
Заметка ИИ: One sample and one eligible zero-order effect. The country is not explicitly stated (the questionnaire was in Chinese). The construct coding of social-comparison anxiety (ai_anxiety vs fomo) needs the reviewer's judgement.

### ST218-1 · Foreign language majors, generative AI survey (country NR; Chinese-language questionnaire), n = 283
Отчёты: R8070 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R8070_1 · total (T4) | **ai_anxiety** · Social-comparison anxiety node (mean of fomo1, fomo2, fomo3… | spearman | **0.434** | **283** | 1 | Section 3.2 | «It corresponds to a zero-order correlation of 0.434 [0.323, 0.540] and an unregularized partial correlation of 0.226 [0.096, 0.347].» |

- E1: заметка: Bootstrap 95% CI [0.323, 0.540]. Assumed Spearman because the analyses use Spearman correlations, but the value is not labelled. Alphas: text gives only the range 0.785–0.955. The construct could instead be fomo (AI-related peer-comparison/FoMO items); the paper treats it as AI-related anxiety.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.26 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 283** — Section 2.1 — «The resulting analytic sample comprised 283 respondents with complete data on the analyzed variables.»
- **population: university_students** — Section 2.1 — «The sample included 108 first-year students, four second-year students, 19 third-year students, 147 fourth-year students, four postgraduate students, and one respondent classified as other.»
- **sampling: NR** — Section 2.1 — «The survey yielded 335 submissions.»
- **ai_system: general_chatbot** — Section 2.1; Abstract — «excluded three respondents who reported never using generative AI»

**Остальные поля:**
- country: NR — Section 2.2 — «the Chinese originals are available from the first author on request»
- data_years: 2026 — Section 2.1 — «Survey responses were recorded between 10 July and 6 September 2026.»
- design: cross-sectional — Section 4.6 — «The cross-sectional design precludes inference about temporal ordering, reciprocal influence, or causal effects.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 82.7 — Section 2.1 — «There were 234 women (82.7%) and 49 men (17.3%).»
- mode: online — Section 2.1 — «Duplicate screening identified successive submissions from the same IP address with more than 75% identical responses»
- attention_checks: yes — Section 2.1 — «33 who selected an identical response across all 51 Likert items, 15 with the defined acquiescent response pattern, and one probable duplicate submission»
- pub_status: journal — Header (Journal of Intelligence) — «Journal of Intelligence; DOI: 10.3390/jintelligence14110280»
- language: English — Full text — «Cognitive Regulation in Generative AI Use: A Network Study of Anxiety and Dependence Among Foreign Language Majors»
- funding_coi: NR — NR — «NR»
- notes: Country not stated; questionnaire in Chinese, so China is likely but not reported. Recruitment of survey participants not described. Study year confounded with collection period (first-years surveyed July; others Aug/Sep). Dependence node = mean of dep1–dep6 (dep3–dep6 adapted from Jiang & Wang 2026 dependency scale; dep1–dep2 newly written). Only one zero-order correlation with dependence is reported in the main text; the other zero-order values are in supplementary tables, which were not provided. A subgroup zero-order value (first-year cohort, n = 108: 0.258) is described in consistency_no…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Recruitment and sampling procedure for the survey are not described. It appears to be an online survey of foreign language majors, but the method is not stated. — Section 2.1 — «The survey yielded 335 submissions.»
2. отклик: **unclear** — Number invited / response rate not reported; only submissions and exclusions are given. — Section 2.1 — «The survey yielded 335 submissions.»
3. валидная шкала зависимости от ИИ: **yes** — Four of six dependence items come from a published validated dependency scale (Jiang & Wang 2026), and the report gives its own CFA, composite reliability and AVE. Two items were newly written, so the reviewer should co… — Section 2.2; Section 3.1 — «four of the six dependence items (dep3–dep6) to its dependency scale... The 13-factor measurement model yielded robust CFI = 0.911, robust RMSEA = 0.065, and S…»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha for all 13 multi-item nodes (including dependence) ranged 0.785–0.955, so dependence alpha ≥ .785, though the exact value is in Table 1 (not in text provided). — Section 3.1 — «Cronbach’s α ranged from 0.785 to 0.955 across the 13 multi-item nodes.»
5. валидные шкалы коррелятов: **yes** — The social-comparison anxiety items were adapted from the published, validated AI anxiety/fear-of-missing-out scale of Jiang & Wang (2026). They were reworded, and the composite was formed from four items. — Section 2.2 — «The six items forming AI unease and social-comparison anxiety correspond to its AI anxiety/fear-of-missing-out scale»
6. качество данных: **yes** — Straightlining, acquiescence and duplicate screening rules stated and applied. — Section 2.1 — «Sequential screening excluded three respondents who reported never using generative AI, 33 who selected an identical response across all 51 Likert items, 15 wi…»

Правки:
- # verified rob_4=yes per Sec 3.1 alpha range 0.785-0.955 across all 13 multi-item nodes (matches S063 precedent); E1 social-comparison anxiety node combines 3 FoMO items and 1 AI-competence anxiety item

Проверено: да

---

## ST219 · YIN 2026 · Research Square

Основной отчёт R8073: [текст](../../fulltext/text/R8073.txt) · [PDF](../../fulltext/pdf/R8073.pdf) — «Research on the Current Situation and Influencing Factors of Self-Efficacy in Under graduate Nursing Students’ Graduation Thesis Writing : A Cross-sectional St…» — [DOI](https://doi.org/10.21203/rs.3.rs-11526669/v1)
Расхождения в тексте: Table 4 prints the correlation between digital intelligence literacy and Gen AI dependence as 0.171 without a significance marker and in a different format (leading zero) from the other cells. With n=283, r=.171 would be significant at p<.01, so the format or the value may be wrong. This pair is not extracted. In the text, the questionnaire authors are 'Zhan Yu and Yan Jiaqi' (2.4.4), but reference 22 gives 'Yu Zhanyu, Yan Jiaqi'. The text says 90.5% used Gen AI, which matches 256/283. In Table 3, some t/P pairs look inconsistent (item 6: t=0.094, P=0.367; item 8: t=0.027, P=0.836), but this does not affect the extracted effect. The text also says Gen AI dependence entered the regression because it was significant in the correlation analysis. That regression beta (.107) is a multivariable coefficient and is not extracted.
Заметка ИИ: I extracted one sample and one effect: the Gen AI dependence total score correlated with thesis-writing self-efficacy, r=.155, n=283. Mentor support (r=.185 with Gen AI dependence) was not extracted as social_support because it measures support from the supervisor only. The reviewer should decide whether it belongs under social_support, and whether thesis-writing self-efficacy counts as academic self-efficacy.

### ST219-1 · Undergraduate nursing students, one medical college, China (n=283)
Отчёты: R8073 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R8073_1 · total (T4) | **self_efficacy** · Self-efficacy Scale for Graduation Thesis Writing (Zimmerma… | pearson | **.155** | **283** | 1 | Page 15, Table 4 | «Gen AI dependence / .155** / 0.171 / 1» |

- E1: α ИИ 0.904, α коррелята 0.961; заметка: Correlate is task-specific academic (thesis-writing) self-efficacy; reviewer should confirm it fits the self_efficacy key (general or academic self-efficacy).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.18 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 283** — Page 15, Table 4 — «Digital Intelligence Literacy, dependence on Generative Artificial Intelligence, and Supervisor support (n=283)»
- **population: university_students** — Page 5, 2.3 Participants — «Full-time fourth-year undergraduate students;②The graduation thesis has been completed.»
- **sampling: convenience** — Page 4, 2.3 Participants — «By using the convenience sampling method, 283 nursing students from a medical college in China were selected»
- **ai_system: general_chatbot** — Page 3, Introduction; Page 6, 2.4.4 — «Generative Artificial Intelligence (Gen AI) represented by ChatGPT and DeepSeek»

**Остальные поля:**
- country: CHN — Page 4, 2.3 Participants — «283 nursing students from a medical college in China were selected for a questionnaire survey»
- data_years: 2026 — Page 4, 2.2 Study design — «This cross-sectional survey was conducted from June 2026 to July 2026.»
- design: cross-sectional — Page 4, 2.2 Study design — «This cross-sectional survey was conducted from June 2026 to July 2026.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 7, 3.1 — «Age: 66 cases were ≤ 21 years old, 135 cases were 22 years old, and 82 cases were ≥ 23 years old.»
- age_sd: NR — Page 7, 3.1 — «Age: 66 cases were ≤ 21 years old, 135 cases were 22 years old, and 82 cases were ≥ 23 years old.»
- age_min: NR — Page 7, 3.1 — «Age: 66 cases were ≤ 21 years old»
- age_max: NR — Page 7, 3.1 — «82 cases were ≥ 23 years old»
- pct_female: 79.9 — Page 7, 3.1 — «Among the 283 undergraduate nursing students, 57 were male and 226 were female.»
- mode: online — Page 6, 2.5 — «distributed electronic questionnaires to the students who met the inclusion and exclusion criteria through Wenjuanxing»
- attention_checks: yes — Page 6, 2.5 — «Invalid questionnaires with a response time of less than 3 minutes, obvious regular responses or obvious logical errors were excluded.»
- pub_status: preprint — Page 1 — «Research Square; DOI: https://doi.org/10.21203/rs.3.rs-11526669/v1»
- language: English — Full text — «Research on the Current Situation and Influencing Factors of Self-Efficacy in Under graduate Nursing Students' Graduation Thesis Writing»
- funding_coi: No specific funding; authors declare no competing interests — Page 22, Declarations (4)-(5) — «The authors declare that they have no competing interests. ... This research did not receive any specific grant from funding agencies in the public, commercial…»
- notes: Percent female computed 226/283. Age only reported in categories. 27 of 283 participants (9.5%) reported not using Gen AI during thesis writing but are included in the n=283 correlation table. Only the total Gen AI dependence score is correlated (Table 4); subscale means are given in Table 1 but no subscale correlations. Mentor support (Overall et al. Mentor Support Scale; alpha .970 in this sample) correlated .185 with Gen AI dependence; not extracted because supervisor support from one source was judged not to match 'perceived social support' (MSPSS/SSRS) — reviewer may reconsider for socia…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample from a single medical college, recruited online via Wenjuanxing. — Page 4, 2.3; Page 6, 2.5 — «By using the convenience sampling method, 283 nursing students from a medical college in China were selected»
2. отклик: **unclear** — Number of questionnaires distributed/returned and response rate not reported. — Page 6, 2.5 — «Invalid questionnaires with a response time of less than 3 minutes, obvious regular responses or obvious logical errors were excluded.»
3. валидная шкала зависимости от ИИ: **yes** — Questionnaire from a published development and validation study (Yu & Yan, Journal of Distance Education, 2026). — Page 6, 2.4.4; Page 24, Ref 22 — «Development and Network Analysis Validation of the Generative Artificial Intelligence Dependency Questionnaire for Students»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .904 in this sample. — Page 6, 2.4.4 — «In this study, the Cronbach's α coefficient of the questionnaire was measured to be 0.904.»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (thesis-writing self-efficacy) was measured with the published Chinese revision of the Zimmerman & Bandura scale (Ning et al., 2023). — Page 5, 2.4.2 — «This study adopted the revised Chinese version by Ning Shengwei et al[5] to measure the self-efficacy of undergraduate students' graduation thesis writing, wit…»
6. качество данных: **yes** — Stated rule for invalid responses (completion time <3 min, patterned responding, logical errors) and duplicate prevention. — Page 6, 2.5 — «Invalid questionnaires with a response time of less than 3 minutes, obvious regular responses or obvious logical errors were excluded.»

Правки:
- + эффект: exposure_family=ADHOC_R8073_1; exposure_part=total; exposure_alpha=0.904; correlate_construct=social_support; correlate_instrument=Mentor Support Scale (Overall et al., Chinese adaptation by Zhu Lili, 15 items); correlate_alpha=0.970; direction_note=as named; stat_type=pearson; value=0.185; ci_or_se=NA; n=283; wave=1; location=Page 15, Table 4; quote=Gen AI dependence / Mentor support .185**; note=Mapped to social_support consistent with S022/S030 Teacher Support precedents and ST138-1/ST180-1 (includes n=27 non-users in Table 4)

Проверено: да

---

## ST220 · Zhang 2026 · Journal of Psychology in Africa

Основной отчёт R8093: [текст](../../fulltext/text/R8093.txt) · [PDF](../../fulltext/pdf/R8093.pdf) — «Generative AI use and academic buoyancy among university students: A cross-sectional study of indirect associations through academic self-efficacy and AI depen…» — [DOI](https://doi.org/10.32604/jpa.2026.084538)
Не выписано ИИ: A pilot sample of 100 university students was used only to check that the translated items were clear. No data from it are reported, so it was not extracted.
Расхождения в тексте: The text (p.5) and Table 2 agree on the AD–ASE correlation (rs = 0.218). AD was also correlated with GenAI use frequency (0.375) and academic buoyancy (0.241). These pairs were not extracted because neither construct is in the dictionary. The HTMT between AD and ASE (0.522) and the SEM paths (Figure 2, Table 3) were not extracted. No latent factor-correlation matrix is reported. The participants section gives "n = 253; females, 49.2%", which matches 253/514. The limitations say an age range was inferred, but no age range appears in the text.
Заметка ИИ: There is one sample. Only one eligible effect exists: AI dependence with academic self-efficacy. Academic buoyancy and GenAI use frequency are outside the construct dictionary. Data collection years are not reported.

### ST220-1 · Chinese university students (undergraduate and postgraduate), online Wenjuanxing survey, CHN, n=514
Отчёты: R8093 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · Academic self-efficacy (five-item adaptation of the General… | spearman | **0.218** | **514** | 1 | Page 6, Table 2 | «3. AD / 3.50 / 0.838 / 0.725 / 0.375 [0.289, 0.453] / 0.218 [0.124, 0.309] / —» |

- E1: α ИИ 0.725, α коррелята 0.807; для пересчёта: 95% CI [0.124, 0.309]; заметка: Row AD, column 2 (ASE). The text gives the same value: rs = 0.218, p < 0.001.

**Ключевые поля выборки:**
- **n_analysed: 514** — Page 6, Table 2 — «Descriptive statistics and Spearman correlations among variables (N = 514)»
- **population: university_students** — Page 3, Participants and setting — «57 freshmen (11.1%), 74 sophomores (14.4%), 111 juniors (21.6%), 126 seniors (24.5%), 104 master's students (20.2%), and 42 doctoral students (8.2%)»
- **sampling: convenience** — Page 8, Limitations — «the use of convenience sampling and the exclusive focus on Chinese university students may limit the generalizability»
- **ai_system: general_chatbot** — Page 3, Measures, GenAI use — «"How often do you use generative AI tools?" ... Examples provided included DeepSeek, ChatGPT, Kimi, Doubao, and ERNIE Bot.»

**Остальные поля:**
- country: CHN — Page 1, Abstract — «A cross-sectional online survey was conducted among 514 Chinese university students»
- data_years: NR — Page 5, Procedure — «Ethical approval for the study was obtained from the Ethics Review Committee of Zhejiang Normal University (Approval No. ZSRT2026078).»
- design: cross-sectional — Page 1, Abstract — «A cross-sectional online survey was conducted among 514 Chinese university students»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 8, Limitations — «Age was also not directly recorded»
- age_sd: NR — Page 8, Limitations — «Age was also not directly recorded»
- age_min: NR — Page 8, Limitations — «Age was also not directly recorded, meaning that the reported age range was inferred from the typical Chinese educational pathway rather than directly observed.»
- age_max: NR — Page 8, Limitations — «Age was also not directly recorded»
- pct_female: 49.2 — Page 1, Abstract; Page 3, Participants — «514 Chinese university students (50.8% male; 49.2% female)»
- mode: online — Page 5, Procedure — «Data were collected through an online questionnaire hosted on Wenjuanxing.»
- attention_checks: NR — Page 5, Procedure; Data analysis — «Wenjuanxing which automatically recorded IP address and submission metadata ... No missing data were present.»
- pub_status: journal — Page 1, header — «Journal of Psychology in Africa, 2026 http://doi.org/10.32604/jpa.2026.084538»
- language: English — Full text — «Generative AI use and academic buoyancy among university students: A cross-sectional study»
- funding_coi: No specific funding; author declares no conflicts of interest — Page 8, Funding Statement; Conflicts of Interest — «The author received no specific funding for this study. ... The author declares no conflicts of interest.»
- notes: The participants came from several institutions (invariance was tested by institution type), but the institutions are not described. The AI dependence scale was adapted: four of the five original items, with a 5-point agreement format. Age was not recorded.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited online through Wenjuanxing — Page 8, Limitations; Page 5, Procedure — «the use of convenience sampling»
2. отклик: **unclear** — No response rate reported — Page 3, Participants and setting — «Participants were 514 Chinese students»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from the published Dependence on AI Scale (Morales-García et al., 2024); single-factor CFA and invariance tests reported in this sample (4 items, changed response format) — Page 4, AI dependence — «four-item adaptation of the five-item Dependence on Artificial Intelligence Scale (Morales-García et al., 2024)... good single-factor model fit»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.725 — Page 4, AI dependence; Table 2 — «acceptable but modest internal consistency (Cronbach's α = 0.725)»
5. валидные шкалы коррелятов: **yes** — Academic self-efficacy measured with a five-item scale adapted from the published General Academic Self-Efficacy Scale — Page 3, Academic self-efficacy — «five-item scale adapted from the General Academic Self-Efficacy Scale (van Zyl et al., 2022)»
6. качество данных: **unclear** — No attention checks or rule for invalid responses reported; Wenjuanxing only recorded IP addresses and submission metadata automatically — Page 5, Procedure — «Wenjuanxing which automatically recorded IP address and submission metadata»

Правки:
- 

Проверено: да

---

## ST221 · Zheng 2026 · Research Square

Основной отчёт R8106: [текст](../../fulltext/text/R8106.txt) · [PDF](../../fulltext/pdf/R8106.pdf) — «Generative AI dependence, perceived AI threat, career adaptability, and post-graduation anxiety among Chinese university students: a cross-sectional survey» — [DOI](https://doi.org/10.21203/rs.3.rs-11358818/v1)
Не выписано ИИ: Two pilot samples (each n = 100) are not extracted: no correlations are reported for them, and pilot participants were excluded from the main survey. Within the main sample, these correlates of AI dependence were not extracted because they fit no dictionary key: post-graduation anxiety (r = .40; latent .45), a self-developed career/future anxiety scale that is not generalised or trait anxiety; career adaptability (CAAS, r = −.29); critical use (r = −.45); AI use frequency (r = .12); and the field-related single items (e.g., r = .33 with the AI task-share item). The reviewer may want to reconsider post-graduation anxiety (anxiety or academic_stress).
Расхождения в тексте: The text (p. 20) and Table 3 agree: dependence–threat r = .33, dependence–anxiety r = .40. The latent correlations (.39 and .45) are reported only in the text, not in a table. Table 2 gives α = .70 for AI dependence, matching the Measures section (α = .70, ω = .71). Figure 3 (standardized path estimates) holds model coefficients, not zero-order correlations, so it was not extracted. The dates are internally inconsistent: data were collected in October 2026, but the posted date is November 14th, 2026. This is plausible, but the reviewer should check it.
Заметка ИИ: One sample, two effect rows: AI dependence × perceived AI threat, given as both a Pearson and a latent correlation. Mapping perceived AI threat to ai_anxiety, and leaving post-graduation anxiety out, are judgement calls that the reviewer should check.

### ST221-1 · Chinese university students, Credamo online pool, CHN, n=965 (964 for AI dependence)
Отчёты: R8106 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **ai_anxiety** · Perceived AI threat (6 self-developed items) | pearson | **.33** | **964** | 1 | Page 21, Table 3 | «4. Perceived AI threat / 3.35 / 0.80 / .05 / .33*** / −.14***» |
| E2 | DAI · total (T4) | **ai_anxiety** · Perceived AI threat (6 self-developed items) | latent | **.39** | **964** | 1 | Page 19, Measurement model (seven-factor CFA) | «Dependence correlated .39 with threat and .45 with anxiety at the latent level (HTMT = .43 and .50).» |

- E1: α ИИ .70, α коррелята .86; заметка: Mapping to ai_anxiety is a judgement call. The scale measures the appraisal that AI will replace jobs or make skills obsolete and was informed by the job-replacement facet of the AIAS; the reviewer should confirm. The text also reports r = .33.
- E2: α ИИ .70, α коррелята .86; заметка: Latent correlation from the seven-factor CFA (MLR). Same construct-mapping caveat as the Pearson row. The HTMT ratio (.43) was not extracted.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.40, 0.45 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 965 (964 for correlations involving AI dependence)** — Page 21, Table 3 note — «Note. N = 965 (964 for correlations involving AI dependence and critical use).»
- **population: university_students** — Page 11, Participants and procedure — «Eligible participants were students currently enrolled in higher vocational (sub-degree), undergraduate, or postgraduate programs.»
- **sampling: quota or online panel** — Page 11, Participants and procedure — «Data were collected in October 2026 through the participant pool of Credamo, a Chinese online survey platform.»
- **ai_system: general_chatbot** — Page 13, Measures — «how often during the previous 30 days participants had used generative AI for learning or practical tasks»

**Остальные поля:**
- country: CHN — Page 12, Participants and procedure — «Of these, 963 attended institutions in 30 provincial-level regions of mainland China, and two studied in Hong Kong, Macao, Taiwan, or abroad.»
- data_years: 2026 — Page 11, Participants and procedure — «Data were collected in October 2026 through the participant pool of Credamo, a Chinese online survey platform.»
- design: cross-sectional — Page 2, Abstract — «In a cross-sectional survey of 965 Chinese university students»
- clinical_group: NA — NA — «NA»
- age_mean: 21.52 — Page 12, Participants and procedure — «age 18–31 years, M = 21.52, SD = 2.07»
- age_sd: 2.07 — Page 12, Participants and procedure — «age 18–31 years, M = 21.52, SD = 2.07»
- age_min: 18 — Page 12, Participants and procedure — «age 18–31 years, M = 21.52, SD = 2.07»
- age_max: 31 — Page 12, Participants and procedure — «age 18–31 years, M = 21.52, SD = 2.07»
- pct_female: 75.5 — Page 12, Participants and procedure — «The final sample comprised 965 students (729 women, 75.5%»
- mode: online — Page 11, Participants and procedure — «through the participant pool of Credamo, a Chinese online survey platform»
- attention_checks: yes — Page 12, Participants and procedure — «Two instructed-response items were embedded ... failure on an attention check (threat block, n = 18; adaptability block, n = 16), completion time below one thi…»
- pub_status: preprint — Page 1 — «Article ... Posted Date: November 14th, 2026 DOI: https://doi.org/10.21203/rs.3.rs-11358818/v1»
- language: English — Page 1-48 — «Generative AI dependence, perceived AI threat, career adaptability, and post-graduation anxiety among Chinese university students: a cross-sectional survey»
- funding_coi: Funded by the Special Task Project of Humanities and Social Sciences Research, Ministry of Education of the PRC (Grant No. 24JDSZ3189); the funder had no role; the author declares no competing interests. — Page 38, Declarations — «This work was supported by the Special Task Project of Humanities and Social Sciences Research of the Ministry of Education ... (Grant No. 24JDSZ3189). ... The…»
- notes: AI dependence is the mean of 3 self-developed items (D1–D3) on task-level dependent use of generative AI. It is mapped to the DAI family per the job list, although the report says the items were only 'informed by' Morales-García et al. (2024), not taken from the DAI. 34 of 1,000 responses were excluded under predefined careless-responding rules, plus 1 secondary-vocational student. One participant who had not used AI in the past 30 days has no dependence score, so n = 964. The main outcome, post-graduation anxiety (a self-developed career/future anxiety scale), and career adaptability (CAAS) …

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Recruited through the Credamo online participant pool (crowdsourcing panel). — Page 11, Participants and procedure — «Data were collected in October 2026 through the participant pool of Credamo, a Chinese online survey platform.»
2. отклик: **unclear** — No response rate is reported. A target of 1,000 responses was collected from the panel, with no information on how many were invited. — Page 12, Participants and procedure — «34 of the 1,000 responses (3.4%) were excluded»
3. валидная шкала зависимости от ИИ: **yes** — A self-developed 3-item scale, but this report gives psychometric validation: CFA, split-half EFA/CFA, CR, AVE and measurement invariance. AVE (.46) is slightly below .50. — Page 19-20, Measurement model; Table 2 — «AI dependence | 3 | .70 | .55–.79 | .72 | .46»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .70 and omega = .71 in this sample. — Page 12-13, Measures — «“Without AI’s help, I would find it hard to complete my learning or practical tasks” (α = .70, ω = .71)»
5. валидные шкалы коррелятов: **no** — The only extracted correlate (perceived AI threat) is a self-developed 6-item scale, not a published instrument, although this report gives CFA/AVE/HTMT evidence for it. — Page 14, Perceived AI threat — «Six self-developed items, informed by the content of STARA awareness (Brougham & Haar, 2018) and job replacement anxiety (Y.-Y. Wang & Wang, 2022)»
6. качество данных: **yes** — Two instructed-response items, plus speed and straight-lining criteria, applied as predefined exclusions. — Page 12, Participants and procedure — «Two instructed-response items were embedded ... I applied predefined exclusion criteria: failure on an attention check»

Правки:
- # note: 3 self-developed task-dependence items D1-D3 mapped to DAI per instruments.csv; E2 latent auto-flagged by observed_pair_exists in finalize.py

Проверено: да

---

## ST222 · Zhu 2026 · Scientific Reports

Основной отчёт R8114: [текст](../../fulltext/text/R8114.txt) · [PDF](../../fulltext/pdf/R8114.pdf) — «Longitudinal association between AI dependence and pre-service teachers’ critical thinking disposition: the role of AI self-efficacy and perceived stress» — [DOI](https://doi.org/10.1038/s41598-026-78895-3)
Лонгитюд (для описания): Three waves at six-month intervals (T1 Feb 2025 to T3 Feb 2026). AI dependence and perceived stress were analysed at T1 only, AI self-efficacy at T2 and critical thinking disposition at T3. No cross-lagged panel model was estimated. Latent SEM (MLR, N = 422; controls: gender, T1 AISE, T1 CTD) gave: T1 AID→T3 CTD β = −0.330; T1 AID→T2 AISE β = −0.362; T1 PS→T2 AISE β = −0.203; T2 AISE→T3 CTD β = 0.319. Interactions: T1 AID × T1 PS→T2 AISE β = −0.134 (p < .01); T2 AISE × T1 PS→T3 CTD β = −0.041 (ns). No lagged paths between AI dependence and any dictionary construct were reported, because perceived stress was used only as a T1 moderator.
Расхождения в тексте: (1) Table 2 does not state its n. The abstract says 461 were tracked, while the SEM uses N = 422. Table 2 AID and PS means/SDs equal the Table 1 retention-group values, so n = 422 is assumed. (2) Table 3 labels the indirect-effect interval '95% Bootstrap CI', but the text says Monte Carlo CIs (20,000 draws) were used because XWITH is not compatible with bootstrap. (3) Consent: p.8 says written consent was obtained, while p.18 says verbal informed consent was obtained. (4) Reliabilities are reported for different waves (AID and PS at T1, AISE at T2, CTD at T3). It is unclear whether AID and PS were also measured at T2 and T3. (5) T1 AISE mean in Table 1 (3.651) vs T2 AISE mean in Table 2 (3.995). These are different waves, so no conflict, just noted. (6) The text and Table 2 agree on r = 0.426 (AID–PS). (7) Fig. 2 (simple slopes) shows values only graphically; nothing was extracted from …
Заметка ИИ: One eligible effect: AI dependence (DAI) with perceived stress at T1. The other Table 2 correlates (AI self-efficacy, critical thinking disposition) are outside the construct dictionary. Age was not reported.

### ST222-1 · Pre-service teachers, Jiangxi Province, China, three-wave panel (T1 n=461; analysed n=422)
Отчёты: R8114 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **stress** · Perceived Stress Scale (PSS-14, Cohen et al., 1983), total | pearson | **0.426** | **422** | 1 | Page 10, Table 2 | «3. PS(T1) / 1.563 / 0.990 / 0.426** / −0.362** / 1» |

- E1: α ИИ 0.880, α коррелята 0.949; заметка: AID(T1) with PS(T1), both measured at T1. Table 2 n not stated; inferred as 422 from the retention group (Table 1 means/SDs match) and SEM N. Text on p.9 reports the same value (r = 0.426).

**Ключевые поля выборки:**
- **n_analysed: 422 (retained sample; Table 2 n not stated explicitly, but Table 2 means/SDs match the retention group in Table 1 and SEM N = 422); 461 at T1** — Page 8, Table 1; Page 10, Testing the structural model — «Retention group (n = 422) ... Given the sample size (N = 422) and model complexity»
- **population: university_students** — Page 8, Participants and procedure — «147 were from male students (31.9%) and 314 from female students (68.1%); third-year pre-service teachers.»
- **sampling: convenience** — Page 7, Participants and procedure — «This study employed cluster convenience sampling to select pre-service teachers from multiple institutions in Jiangxi Province»
- **ai_system: ai_unspecified** — Page 2, Introduction; Page 16, Appendix — «excessive reliance on AI tools (such as ChatGPT and intelligent tutoring systems) to provide answers, solutions or decision-making support when completing learning or teaching tasks»

**Остальные поля:**
- country: CHN — Page 7, Participants and procedure — «select pre-service teachers from multiple institutions in Jiangxi Province»
- data_years: 2025-2026 — Page 7, Participants and procedure — «Data collection spanned one year, from February 2025 to February 2026.»
- design: panel — Page 7-8, Participants and procedure — «The study comprised three follow-up measurements (T1, T2, and T3), each conducted at six-month intervals.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 68.7 (retention group, n=422); 68.1 at T1 (n=461) — Page 8, Table 1; Participants and procedure — «Gender (Male/Female) 132(31.3%)/290 (68.7%) ... 314 from female students (68.1%)»
- mode: online — Page 8, Participants and procedure — «Pre-service teachers completed the questionnaire independently via the online survey platform (WJX).»
- attention_checks: NR — Page 8, Participants and procedure — «At the baseline measurement (T1, February 2025), a total of 461 valid questionnaires were collected.»
- pub_status: journal — Page 1, header — «ARTICLE | Article in Press ... Scientific Reports»
- language: English — Full text — «Longitudinal association between AI dependence and pre-service teachers' critical thinking disposition»
- funding_coi: Science and Technology Research Project of the Jiangxi Provincial Department of Education (GJJ2204409) and project 2025GKJYF0001; authors declare no competing interests. — Page 18, Funding; Competing interests — «The Science and Technology Research Project of the Jiangxi Provincial Department of Education ... (GJJ2204409) ... (2025GKJYF0001). ... The authors declare no …»
- notes: Only Table 2 correlation eligible: T1 AI dependence with T1 perceived stress (PSS-14). AI self-efficacy (T2) and critical thinking disposition (T3) are not dictionary constructs. Perceived stress appears to have been measured only at T1 in the analyses. Age not reported (third-year students). 'Valid questionnaires' implies screening but no rule is stated. Participants received 2–5 RMB per wave.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Cluster convenience sampling of pre-service teachers. — Page 7, Participants and procedure — «This study employed cluster convenience sampling»
2. отклик: **yes** — Initial participation rate not reported, but retention was 422/461 (91.5%) and dropouts were compared with retained participants on gender and T1 variables (no significant differences). Reviewer may prefer 'unclear' giv… — Page 8, Attrition analysis; Table 1 — «this study compared differences in demographic variables and baseline levels at T1 between the loss-to-follow-up group and the retention group.»
3. валидная шкала зависимости от ИИ: **yes** — Dependence on AI scale by Morales-García et al. (2024), a published development and validation study. — Page 8, Measures; Ref 18 — «This study used the general version of the AI dependence scale to assess AI dependence among pre-service teachers18.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.880 at T1. — Page 8, AI dependence scale — «In the present study, the Cronbach's α for this scale at T1 was 0.880.»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (perceived stress) was measured with the published 14-item Perceived Stress Scale (Cohen et al., 1983). — Page 9, Perceived stress scale — «This study used the standard version of the perceived stress scale to assess stress perception among pre-service teachers29. The scale consists of 14 items»
6. качество данных: **unclear** — Only 'valid questionnaires' is mentioned. No attention checks or rule for invalid responses are described. — Page 8, Participants and procedure — «a total of 461 valid questionnaires were collected.»

Правки:
- 

Проверено: да

---

## ST223 · 高 2026 · Frontiers in Psychology

Основной отчёт R8166: [текст](../../fulltext/text/R8166.txt) — «Too good to resist? Affective engagement and a competence–regulation gap predict self-reported over-reliance on generative AI among vocational foreign-language…» — [DOI](https://doi.org/10.3389/fpsyg.2026.1941348)
Не выписано ИИ: Pretest sample (n = 68; the first 68 questionnaires from the same administration): used only for scale purification. It reports no zero-order correlation between over-reliance and an eligible correlate (only perceived AI literacy r = −0.17 and the gap r = 0.13, neither in the dictionary). The pooled sample (N = 317) is a combination of the two subsamples and reports only the gap (r = 0.15). 20 non-users and 71 careless responders were excluded by the authors. Interview strand (n = 5): qualitative.
Расхождения в тексте: Text and Table 1 agree for all extracted values (FOMO 0.52, AI anxiety 0.25, SRL −0.03). Not extracted because they fit no dictionary construct: anthropomorphic attachment (r = 0.44; attachment to AI), critical evaluation (r = 0.01), perceived AI literacy (r = 0.08), the competence–regulation gap (r = 0.15) and the acquiescence index (r = 0.58). Table 1 reports composite reliability only, no alpha. The latent correlation is reported only for SRL–perceived AI literacy (0.80), with no latent correlations involving over-reliance. The Figure 2 profile plot was not extracted. The text gives HTMT values (not extracted).
Заметка ИИ: I extracted one sample and four effects. Points for the reviewer: (1) FOMO and AI anxiety items reference GenAI. (2) Self-regulated learning is mapped to self_control. (3) The single-item self-efficacy effect comes from the text, not the table. (4) All reliabilities are CR, not alpha.

### ST223-1 · Chinese higher vocational college foreign-language majors, Guangdong, CHN, main sample n = 249
Отчёты: R8166 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R8166_1 · total (T4) | **fomo** · Fear of missing out (4 items, adapted from Przybylski et al… | pearson | **0.52** | **249** | 1 | Table 1 | «2. Fear of missing out / 4.18 / 1.39 / 0.89 / 0.68 / 0.52** / –» |
| E2 | ADHOC_R8166_1 · total (T4) | **ai_anxiety** · AI anxiety (2 items, adapted from existing technology- and … | pearson | **0.25** | **249** | 1 | Table 1 | «4. AI anxiety / 4.69 / 1.40 / 0.80 / 0.66 / 0.25** / 0.61** / 0.21** / –» |
| E3 | ADHOC_R8166_1 · total (T4) | **self_control** · Self-regulated learning (3 items, adapted from Pintrich 200… | pearson | **−0.03** | **249** | 1 | Table 1 | «5. Self-regulated learning / 5.32 / 1.06 / 0.87 / 0.69 / −0.03 / 0.19** / 0.15* / 0.28** / –» |
| E4 | ADHOC_R8166_1 · total (T4) | **self_efficacy** · Single item: "even without AI's help, I am confident I can … | pearson | **−0.01** | **249** | 1 | Results, Robustness of the variable-centered find… | «“even without AI’s help, I am confident I can complete learning tasks independently”—and that belief was uncorrelated with over-reliance (r = −0.01)» |

- E1: α ИИ CR = 0.91, α коррелята CR = 0.89; заметка: Reliability is composite reliability, not alpha. The FOMO items are GenAI-specific rather than general trait FOMO; the reviewer should confirm eligibility.
- E2: α ИИ CR = 0.91, α коррелята CR = 0.80; заметка: Reliability is composite reliability. The source instruments are not named.
- E3: α ИИ CR = 0.91, α коррелята CR = 0.87; заметка: This is academic self-regulated learning, mapped to self_control (self-regulation); the reviewer should confirm the mapping. The text gives p = 0.59.
- E4: α ИИ CR = 0.91, α коррелята NR; заметка: Single ad hoc item (an AI-referenced capability belief), reported in the text only. The n is assumed to be the main sample. The reviewer should check eligibility as academic self-efficacy.

**⚠ Проверка скриптом (обратите внимание):**
- E3, E4: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей

**Ключевые поля выборки:**
- **n_analysed: 249** — Table 1 note — «n = 249 (main sample).»
- **population: university_students** — Methods, Participants, recruitment, and participant flow — «Participants were foreign-language majors at a Chinese higher vocational college»
- **sampling: convenience** — Methods, Participants, recruitment, and participant flow — «The questionnaire was distributed through class messaging groups rather than to a closed roster, so the number of students who saw the invitation is not recoverable»
- **ai_system: general_chatbot** — Introduction; Methods, Participants; Table 4 — «Generative artificial intelligence (GenAI) tools such as ChatGPT ... 20 respondents (4.9%) reported never having used a GenAI tool ... "First generate with Doubao, then have DeepSeek or Qwen look for errors"»

**Остальные поля:**
- country: CHN — Methods, Participants, recruitment, and participant flow — «Participants were foreign-language majors at a Chinese higher vocational college in Guangdong province»
- data_years: 2026 — Methods, Participants, recruitment, and participant flow — «surveyed online in a single administration on 29 June 2026»
- design: cross-sectional — Methods, Participants; Limitations — «The design is cross-sectional and correlational»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: NR — Results, Prevalence and patterns — «They did not differ in sex (p = 0.96)»
- mode: online — Methods, Participants, recruitment, and participant flow — «surveyed online in a single administration on 29 June 2026»
- attention_checks: yes — Methods, Participants, recruitment, and participant flow — «A pre-specified careless-responding screen then excluded 71 users (18.3% of 388): 68 whose within-person standard deviation across the battery fell below 0.30,…»
- pub_status: journal — Header — «venue: Frontiers in Psychology; DOI: 10.3389/fpsyg.2026.1941348»
- language: English — Full text — «Too good to resist? Affective engagement and a competence–regulation gap predict self-reported over-reliance on generative AI»
- funding_coi: Funded by vocational-college research programs (Grant Nos. WYJZW-2026-048, WYJZW-2024-041), Guangdong Open University project 2024JYJG031, Beijing Union University JK202304; authors declare no conflict of interest. — Funding Statement; Conflict of interest — «This work was supported by the 2026 Special Research Program for Vocational Colleges ... conducted in the absence of any commercial or financial relationships …»
- notes: Exposure is a 4-item study-specific scale (self-reported over-reliance on GenAI) written for this study. The authors report composite reliability (CR) but not alpha. Reliabilities below are CR values from Table 1. Of 408 returned questionnaires, 20 were non-users and 71 were removed by the careless-responding screen. The first 68 completers formed a pretest sample used for scale purification; all hypotheses were tested in the remaining main sample (n = 249). The two subsamples differed in completion time, year of study and response style. The authors found substantial acquiescence (index r = …

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through class messaging groups at one college — Methods, Participants, recruitment, and participant flow — «The questionnaire was distributed through class messaging groups rather than to a closed roster»
2. отклик: **unclear** — Response rate could not be computed, and non-responders were not compared — Methods, Participants, recruitment, and participant flow — «a response rate cannot be computed; we state this rather than estimate it.»
3. валидная шкала зависимости от ИИ: **yes** — Ad hoc items written for this study, but the report includes a psychometric validation: EFA in the pretest sample and CFA in the main sample (CFI = 0.963), with CR = 0.91, AVE = 0.72 and HTMT discriminant validity. The … — Methods, Scale purification; Results, Measurement model and… — «the adjusted seven-factor model ... confirmed the pretest structure and fit the data well: robust CFI = 0.963, TLI = 0.953, RMSEA = 0.055, SRMR = 0.044. Compos…»
4. надёжность шкалы ИИ в выборке: **yes** — Composite reliability (an omega-type coefficient) of 0.91 for over-reliance in this sample; alpha not reported — Table 1 — «1. Over-reliance | 4.30 | 1.31 | 0.91 | 0.72 | –»
5. валидные шкалы коррелятов: **no** — FOMO was adapted from Przybylski and reworded to reference GenAI. AI anxiety was adapted from unnamed measures (2 items). Self-regulated learning was adapted from unspecified instruments. Independent-capability confiden… — Methods, Measures; Results, Robustness — «AI anxiety was adapted from existing technology- and AI-anxiety measures. Self-regulated learning was adapted from established self-regulated-learning instrume…»
6. качество данных: **yes** — A pre-specified careless-responding screen was applied (within-person SD, straightlining and midpoint responding) — Methods, Participants, recruitment, and participant flow — «A pre-specified careless-responding screen then excluded 71 users (18.3% of 388)»

Правки:
- E4 удалить # single ad hoc AI-referenced capability item ("even without AI's help...") from Section 3.4 robustness/acquiescence check; outside self_efficacy and no reliability
- # verified rob_4=yes via CR=0.91 (S069/S095 precedents); E3 SRL (CR=0.87) retained under self_control consistent with S044, ST177-1, ST182-1, ST226-1

Проверено: да

