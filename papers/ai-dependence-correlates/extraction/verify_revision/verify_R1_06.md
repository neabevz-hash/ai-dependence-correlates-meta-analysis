# Проверка выписывания — файл 6 из 11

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

## ST174 · Zhang 2025 · Acta psychologica

Основной отчёт R4410: [текст](../../fulltext/text/R4410.txt) · [PDF](../../fulltext/pdf/R4410.pdf) — «How design ability anxiety leads to design students' dependence on artificial intelligence? Internship and professional identity, feedback and evaluation mecha…» — [DOI](https://doi.org/10.1016/j.actpsy.2025.105423)
Расхождения в тексте: (1) Text says the data analysis covered "a total of 534 responses", but elsewhere says all analyses used the 432 AIGD users; Table 3 demographics (gender, age) are given for all 534. (2) Response format: RA is described as a 5-point scale, but the same section says all key constructs used a 7-point scale. (3) Item purification does not add up. The text says only RA1 was removed from the 6-item RA scale, yet Table 1 says 3 items were retained. IPI (5 items, 1 removed, 3 retained), FEM (5, 2 removed, 2 retained), IM (5, 3 removed, 3 retained) and LA (5 items, 4 retained, none listed as removed) are also inconsistent. (4) The text says "five-factor measurement model" and "six constructs" and refers to "Table [Y]". (5) Table 2 Fornell-Larcker correlations equal Table 4 Pearson correlations exactly. (6) All correlations among DAA, IPI, FEM, IM and RA are positive (0.85–0.90), but hypotheses …
Заметка ИИ: Correlates not extracted because they fit no dictionary key: Internship and Professional Identity (IPI; r with RA = 0.863), Feedback and Evaluation Mechanisms (FEM; 0.877), Innovative Mindset (IM; 0.865) and Learning Adaptability (LA; −0.348). The authors frame LA as task-specific self-efficacy for mastering new digital tools, which is close to the excluded technology/AI self-efficacy. Its items come from adaptability scales (Rafique et al.; Almahamid et al.), so it was not coded as self_efficacy. The reviewer may reconsider. Very high correlations (~0.86–0.90) among constructs suggest common…

### ST174-1 · Design students, School of Art, University S (Sichuan), China, n=432 AIGD users
Отчёты: R4410 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PUCAI · total (T1) | **academic_stress** · Design Ability Anxiety (adapted AEQ-S anxiety) | pearson | **0.856** | **432** | 1 | Page 8, Table 4 | «RA / −0.589 / −0.517 / 0.865** / 0.877** / 0.863** / 0.856** / 1 (columns Skewness, Kurtosis, IM, FEM, IPI, DAA, RA)» |
| E2 | PUCAI · total (T1) | **academic_stress** · Design Ability Anxiety (adapted AEQ-S anxiety) | latent | **0.856** | **432** | 1 | Page 7, Table 2 (Fornell-Larcker) | «RA / 0.856 / 0.863 / 0.877 / 0.865 / 0.945 (columns DAA, IPI, FEM, IM, RA)» |

- E1: α ИИ NR (CR = 0.962), α коррелята NR (CR = 0.943); заметка: Design ability anxiety is academic/achievement anxiety (AEQ-S), so it is coded academic_stress per the dictionary (test/academic anxiety). RA has 3 items retained after purification. The value is identical to the Table 2 latent correlation.
- E2: α ИИ NR (CR = 0.962), α коррелята NR (CR = 0.943); заметка: From the Fornell-Larcker table. The values are identical to the Table 4 observed correlations, so it is unclear whether these are truly latent correlations.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.35 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 432** — Page 6, 3.1 Participants — «This screening procedure resulted in a final valid sample of 432 participants, which was used for all subsequent statistical analyses reported in this paper.»
- **population: university_students** — Page 6, 3.1 Participants — «The participants were all undergraduate and graduate students at the University S School of Art.»
- **sampling: convenience** — Page 6, 3.1 Participants — «We used the Enjoining questionnaire collection platform like Google Questionnaire for data collection ... The survey was conducted on a voluntary basis»
- **ai_system: task_assistant** — Page 6, 3.1 Participants — «asked a screening question to confirm that they had used at least one AI design product (e.g. Midjourney, stable diffusion, etc.)»

**Остальные поля:**
- country: CHN — Page 1, affiliations; Page 1, Introduction — «Sichuan University of Science & Engineering, Zigong, China ... nowadays the behavior of intervening AI in design work is widespread in China»
- data_years: 2024 — Page 6, 3.1 Participants — «We conducted an online survey in April 2024 ... this questionnaire collection took two months to complete on June 13, 2024»
- design: cross-sectional — Page 11, 7.2 Limitations — «First, its cross-sectional design means we cannot infer causality»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 7, Table 3 — «Your Age 18–20 54 10.11 21–23 267 50 24–26 126 23.6 Above 26 87 16.29»
- age_sd: NR — NA — «NR»
- age_min: 18 — Page 6, 3.1 Participants — «The age ranged from 18 to over 26 years old.»
- age_max: NR — Page 6, 3.1 Participants — «The age ranged from 18 to over 26 years old.»
- pct_female: NR (54.49 among all 534 respondents incl. 102 excluded non-users) — Page 7, Table 3 — «Gender Male 243 45.51 Female 291 54.49 ... TOTAL: 534 100»
- mode: online — Page 6, 3.1 Participants — «We conducted an online survey in April 2024»
- attention_checks: NR — Page 6, 3.1 Participants — «We excluded 102 participants who reported having zero prior experience with using any AIGD tools»
- pub_status: journal — Page 1, header — «Acta Psychologica 259 (2025) 105423»
- language: English — Page 1 — «How design ability anxiety leads to design students' dependence on artificial intelligence?»
- funding_coi: Funding NR; authors declare no competing interests — Page 11, Declaration of competing interest — «The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in …»
- notes: AI system = image-generating design tools (Midjourney, Stable Diffusion), coded task_assistant. The reviewer may prefer ai_unspecified. The exposure (Rely on AIGD, RA) is the Hu et al. (2023) PUCAI scale with 'conversational AI' replaced by 'AI design', reduced to 3 items after CFA purification. Reliability is given only as composite reliability; no alpha. pct_female and age bands come from all 534 respondents, not the analysed 432.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Voluntary online survey of students at one art school; convenience sample. — Page 6, 3.1 Participants — «The survey was conducted on a voluntary basis»
2. отклик: **unclear** — No response rate reported. Of 534 responses, the 102 non-users were excluded for eligibility, which is not nonresponse. — Page 7, Table 3 — «Have you ever used Image-Generating Artificial Intelligence? YES 432 80.9 NO 102 19.1»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from the published Hu et al. (2023) Problematic Use of CAI scale. CFA with CR and AVE is reported for this sample, though the scale was purified to 3 items. — Page 6, 4.1 — «The six-item measure of students' reliance on AI design was adapted from the questionnaire on the “Problematic Use of CAI” dimension in Hu et al.'s (2023) study»
4. надёжность шкалы ИИ в выборке: **yes** — No Cronbach's alpha for this sample, but composite reliability (an omega-type index) is CR = 0.962 for RA. The reviewer should confirm whether CR is accepted as omega. — Page 7, Table 1 — «RA 3 0.962 0.893»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (Design Ability Anxiety) was adapted from the published AEQ-S anxiety scale. — Page 6, 4.2 — «Design Ability Anxiety was adapted from the short version of the (AEQ-S) Achievement Emotions Questionnaire (Bieleke et al., 2021) for measuring academic anxie…»
6. качество данных: **unclear** — The only screening reported is the exclusion of AIGD non-users; no attention checks or careless-responding rule are reported. — Page 6, 3.1 Participants — «We excluded 102 participants who reported having zero prior experience with using any AIGD tools, as their data would be invalid»

Правки:
- E2 удалить # duplicate Table 2 latent value (0.856) identical to Table 4 Pearson E1; rob_4=yes retained per CR=0.962 (S069/S095 precedents)

Проверено: да

---

## ST175 · Chen 2024 · Journal of Business Research

Основной отчёт R4536: [текст](../../fulltext/text/R4536.txt) · [PDF](../../fulltext/pdf/R4536.pdf) — «Will users fall in love with ChatGPT? a perspective from the triangular theory of love» — [DOI](https://doi.org/10.1016/j.jbusres.2024.114982)
Расхождения в тексте: 1) Table A4 is titled 'The comparison between AVE values and the squared correlation', but the diagonal equals sqrt(AVE) (AA .98 ≈ sqrt .95; AAP .85 ≈ sqrt .72; ED .91 ≈ sqrt .82). So it looks like a standard Fornell-Larcker table of latent correlations, not squared correlations. 2) Table A4 correlations are uniformly high (.44–.67), which conflicts with the much lower cross-loadings in Table A2 (e.g., ED items with AAP .11–.18). 3) The signs of anxious attachment disagree: Table A2 shows AAP items loading negatively on their own construct (printed as '¡0.67' etc., i.e., −0.67) and negatively on ED (−0.26 to −0.03), while ED items cross-load positively on AAP (0.13–0.18) and Table A3 reports positive AAP loadings (0.65–0.92). 4) Table A2 item loadings (e.g., ED 0.78–0.85) differ from Table A3 factor loadings (ED 0.89–0.93). 5) The text says AVE ranges 0.72–0.96, which is consistent with…
Заметка ИИ: One effect was extracted: emotional dependence on ChatGPT × anxious attachment, a latent correlation of 0.56 from the Fornell-Larcker-style Table A4. Its interpretation (correlation vs squared correlation) and its sign need checking by the reviewer. No Pearson correlation matrix is reported. Path coefficients and moderation betas were not extracted.

### ST175-1 · ChatGPT users with emotional-interaction experience, Wenjuanxing online panel, n=466
Отчёты: R4536 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R4536_1 · total (T1) | **attachment_anxiety** · Anxious attachment personality (6 items adapted from Lee, 2… | latent | **0.56** | **466** | 1 | Page 11, Table A4 | «ED / 0.59 / 0.56 / 0.50 / 0.91 (columns AA / AAP / COM / ED)» |

- E1: α ИИ 0.97, α коррелята 0.92; заметка: Table titled 'AVE vs squared correlation'. The diagonal equals sqrt(AVE), so off-diagonals are probably Fornell-Larcker latent correlations; if squared, r ≈ .75. Sign uncertain: in Table A2, AAP items load negatively on AAP and on ED. Verify.

**Ключевые поля выборки:**
- **n_analysed: 466** — Page 7, Section 3.1; Table 1 — «Consequently, we obtained 466 valid questionnaires.»
- **population: general_adults** — Page 7, Table 1 — «Age 18–25 91 19.5 % 26–30 144 30.9 % 31–40 153 32.8 % 41–50 36 7.7 % 51–60 42 9.0 %»
- **sampling: quota or online panel** — Page 7, Section 3.1 — «we asked the survey platform to screen users based on our requirements. We asked the platform to filter respondents who possessed prior experience in emotional engagement with ChatGPT.»
- **ai_system: general_chatbot** — Page 7, Section 3.1 — «We mandated that respondents have used ChatGPT and have had emotional interaction experiences with it.»

**Остальные поля:**
- country: NR (probably CHN: recruited via the Chinese platform Wenjuanxing; country not stated) — Page 7, Section 3.1 — «Survey data was collected through Wenjuanxing (https://www.wjx.com), a data collection platform akin to Amazon Mechanical Turk.»
- data_years: NR — Page 7, Section 3.1; Page 1 — «After 7 days, we collected a total of 567 questionnaires.»
- design: cross-sectional — Page 7, Section 3.1 — «To test the model, we designed a questionnaire.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 7, Table 1 — «Age 18–25 91 19.5 %»
- age_sd: NR — Page 7, Table 1 — «Age 18–25 91 19.5 %»
- age_min: 18 (lowest age category) — Page 7, Table 1 — «Age 18–25 91 19.5 %»
- age_max: 60 (highest age category) — Page 7, Table 1 — «51–60 42 9.0 %»
- pct_female: 47.4 — Page 7, Table 1 — «Female 221 47.4 %»
- mode: online — Page 7, Section 3.1 — «Survey data was collected through Wenjuanxing (https://www.wjx.com)»
- attention_checks: yes — Page 7, Section 3.1 — «excluding invalid questionnaires, including those with identical answers to all questions, those who failed to notice the attention traps, or showed response t…»
- pub_status: journal — Page 1 — «Journal of Business Research 186 (2025) 114982»
- language: English — Page 1 — «Will users fall in love with ChatGPT? a perspective from the triangular theory of love»
- funding_coi: Funded by National Natural Science Foundation of China (72371112); Y. Gong supported by AIM institute and BIC center; authors declare no competing interests. — Page 12, Acknowledgement; Declaration of Competing Interest — «The research was supported by grant from the National Natural Science Foundation of China（NSFC）[number 72371112].»
- notes: Single online sample of ChatGPT users screened for emotional interaction with ChatGPT. 567 collected, 466 valid. The emotional dependence scale (9 items) is adapted from Charlton (2002), Wang et al. (2015), Arntz (2005); items are addiction-like. Only eligible correlate: anxious attachment personality (6 items adapted from Lee 2013; Mende & Bolton 2011). Other constructs (intimacy, passion, commitment, ChatGPT features) are not in the construct dictionary. Analysis by PLS-SEM (SmartPLS).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Online crowdsourcing platform (Wenjuanxing) with platform screening; non-probability. — Page 7, Section 3.1 — «Survey data was collected through Wenjuanxing (https://www.wjx.com), a data collection platform akin to Amazon Mechanical Turk.»
2. отклик: **unclear** — No response rate reported (567 collected, 466 valid). An early-vs-late respondent comparison (Armstrong & Overton) was done, which is only a proxy for comparing non-responders. — Page 7, Section 3.1 — «we test the non-response bias by comparing the responses of early and late respondents (Armstrong & Overton, 1977).»
3. валидная шкала зависимости от ИИ: **yes** — Items adapted from published scales and psychometric evidence reported in this report (loadings, alpha, CR, AVE, discriminant validity). However, it is a study-specific adaptation with no separate validation study. — Page 7, Section 3.2; Table A1; Table A3 — «All the items for measurement were derived from pre-existing scales, validated for reliability and validity, and adjusted them to fit the context of this inves…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha for emotional dependence = 0.97 in this sample. — Page 11, Table A3 — «Emotional dependence ED1 0.91 0.97 0.98 0.82»
5. валидные шкалы коррелятов: **yes** — Anxious attachment measured with items adapted from published scales (Lee, 2013; Mende & Bolton, 2011); alpha 0.92. — Page 9, Table A1 — «Anxious attachment personality ... (Lee, 2013; Mende & Bolton, 2011)»
6. качество данных: **yes** — Attention traps, straight-lining and speeding screening reported. — Page 7, Section 3.1 — «those who failed to notice the attention traps, or showed response times shorter than necessary.»

Правки:
- # verified Table A4 0.56 is genuine SmartPLS Fornell-Larcker latent r (0.50 for COM->ED matches beta=0.50, not r2=.25); note negative SPSS Table A2 cross-loadings pre-PLS orientation

Проверено: да

---

## ST176 · Duong 2024 · Acta psychologica

Основной отчёт R4558: [текст](../../fulltext/text/R4558.txt) · [PDF](../../fulltext/pdf/R4558.pdf) — «Compulsive ChatGPT usage, anxiety, burnout, and sleep disturbance: A serial mediation model based on stimulus-organism-response perspective.» — [DOI](https://doi.org/10.1016/j.actpsy.2024.104622)
Расхождения в тексте: 1. In section 4.2, the one-factor-constrained CFA is reported with CFI = 0.983 and TLI = 0.502. Table 2 gives CFI = 0.502 and TLI = 0.435 for the 1-factor model. The text value looks like an error. 2. Table 1 notes define only '**: p < 0.01', but some cells carry a single '*' that is never defined. 3. The text calls SEM paths 'correlated' (e.g., 'burnout was significantly correlated with anxiety (β = 0.312)'). These are structural paths, not zero-order correlations, and were not extracted. 4. The measurement model and the structural model both report df = 126. 5. Exposure item CCU4 mentions 'technology' instead of ChatGPT. 6. Section 3.2.1 describes five CCU items, with CCU5 dropped for a low item-total correlation (0.213).
Заметка ИИ: One sample, two effects: CCU with anxiety (0.516) and CCU with sleep disturbance (0.482, reversed for sleep_quality). Please check whether the Table 1 off-diagonal coefficients are observed (Pearson) or latent correlations.

### ST176-1 · Vietnamese ChatGPT users, online survey, n=2602
Отчёты: R4558 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R4558_1 · total (T1) | **anxiety** · Anxiety, 5 items from the short STAI (Zsido et al., 2020) | pearson | **0.516** | **2602** | 1 | Page 6, Table 1 | «8. AN / 4.989 / 1.239 / 0.873 / ... / 0.438** / 0.516** / (0.755)» |
| E2 | ADHOC_R4558_1 · total (T1) | **sleep_quality** · PROMIS 6-item Sleep Disturbance scale (Full et al., 2019) | pearson | **0.482** | **2602** | 1 | Page 6, Table 1 | «7. CCU / 5.224 / 1.303 / 0.880 / 0.882 / 0.653 / ... / 0.482** / (0.808)» |

- E1: α ИИ 0.880, α коррелята 0.873; заметка: Table 1 has sqrt(AVE) on the diagonal, so the coefficient might be a latent correlation; it is coded as Pearson because the same matrix includes demographics. Reviewer to verify.
- E2: **направление: reversed (higher = more sleep disturbance = poorer sleep quality)**; α ИИ 0.880, α коррелята 0.924; заметка: Sleep disturbance is scored as problems, so the sign must be reversed for sleep quality. Same caveat as above about observed vs latent correlation (sqrt AVE on diagonal).

**⚠ Проверка скриптом (обратите внимание):**
- E2: шкала коррелята «наоборот» (знак перевернём в анализе): проверьте направление

**Ключевые поля выборки:**
- **n_analysed: 2602** — Page 6, Table 1 notes — «Notes: N = 2602.»
- **population: general_adults** — Page 5, 3.1 Participants — «nearly half (48.8 %) were office staff, followed by students at 15.1 %, freelancers at 10.4 %, and teachers/lecturers at 6.1 %.»
- **sampling: convenience** — Page 5, 3.1 Participants — «we employed a purposive sampling technique alongside a cross-sectional survey. The current research specifically targeted individuals who had utilized ChatGPT»
- **ai_system: general_chatbot** — Page 5, 3.1 Participants — «identified through a screening question: “Do you currently use ChatGPT regularly?”»

**Остальные поля:**
- country: VNM — Page 5, 3.1 Participants — «The dataset was collected from individuals in Vietnam using a well- structured online survey administered through Google Forms.»
- data_years: 2023 — Page 5, 3.1 Participants — «The survey was administered between 15 September and 20 October 2023»
- design: cross-sectional — Page 1, Abstract — «Using a cross-sectional survey design, we collected data from 2602 ChatGPT users in Vietnam via purposive sampling»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 5, 3.1 Participants — «A major portion of respondents (44.9 %) were between the ages of 18 and 28, followed by those aged 29 to 38 (36.4 %)»
- age_sd: NR — Page 6, Table 1 — «2. Age 1.804 0.909 (age coded in categories; no age SD in years)»
- age_min: NR (lowest reported age band 18–28) — Page 5, 3.1 Participants — «A major portion of respondents (44.9 %) were between the ages of 18 and 28»
- age_max: NR (highest band 'over 59 years old') — Page 5, 3.1 Participants — «49 to 58 (3.8 %), and over 59 years old (1.4 %)»
- pct_female: 54.7 — Page 5, 3.1 Participants — «Out of the total sample, 45.3 % were males (1179 respondents), while females accounted for 54.7 % (1423 respondents).»
- mode: online — Page 5, 3.1 Participants — «using a well- structured online survey administered through Google Forms»
- attention_checks: NR — Page 5, 3.1 Participants — «A total of 2602 valid responses were included in the data analysis.»
- pub_status: journal — Page 1 — «Acta Psychologica 251 (2024) 104622»
- language: English — Page 1 — «Compulsive ChatGPT usage, anxiety, burnout, and sleep disturbance: A serial mediation model based on stimulus-organism-response perspective»
- funding_coi: No funding statement (CRediT lists 'Funding acquisition' for first author, funder not named); authors declare no competing interests. — Page 10, Declaration of competing interest — «The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in …»
- notes: Exposure: Compulsive ChatGPT usage (CCU), 5 items adapted from Hsiao et al. (2017) and Clements & Boyle (2018), 7-point scale; CCU5 dropped, so 4 items. Item CCU4 refers to 'technology' rather than ChatGPT. Burnout (Toker & Biron, 3 items) correlates with CCU at 0.234 but is not extracted because burnout is not in the construct dictionary (depression excludes burnout). Demographic correlations not extracted. Table 1 combines observed descriptives with sqrt(AVE) on the diagonal (Fornell-Larcker style), so the off-diagonal coefficients could be either observed or latent correlations; coded as P…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive (non-probability) online sample of ChatGPT users recruited via Google Forms. — Page 5, 3.1 Participants — «we employed a purposive sampling technique alongside a cross-sectional survey»
2. отклик: **unclear** — No response rate or number invited reported; only number of valid responses. — Page 5, 3.1 Participants — «A total of 2602 valid responses were included in the data analysis.»
3. валидная шкала зависимости от ИИ: **yes** — Ad hoc adaptation of compulsive-use items to ChatGPT, but a CFA measurement model is reported in this report (loadings .733–.881, CR .882, AVE .653, 4-factor model fit). Reviewer should check whether in-report CFA is en… — Page 6, 4.1 Measurement model; Table 1; Appendix A — «the CR and AVE of constructs in the unconstrained 4-factor model were higher than the cut-off values of 0.7 and 0.5, respectively»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.880 in this sample. — Page 5, 3.2.1 — «Cronbach's alpha for “compulsive ChatGPT usage” was 0.880.»
5. валидные шкалы коррелятов: **yes** — Anxiety uses items from the short STAI (Zsido et al., 2020), and sleep disturbance uses the PROMIS 6-item Sleep Disturbance scale (both published; adapted to a 7-point format). — Page 5-6, 3.2.2 and 3.2.4 — «The five-item scale measured for “anxiety” was adopted from the study of Zsido et al. (2020)... known as the PROMIS-6- item Sleep Disturbance scale»
6. качество данных: **unclear** — Refers to 'valid responses' but gives no attention checks or rule for invalid responses; the screening question checks eligibility, not data quality. — Page 5, 3.1 Participants — «Only those providing an affirming response were permitted to be processed to the main section of the survey. A total of 2602 valid responses were included»

Правки:
- 

Проверено: да

---

## ST177 · Ali 2026 · Journal of Social Sciences Development

Основной отчёт R7054: [текст](../../fulltext/text/R7054.txt) · [PDF](../../fulltext/pdf/R7054.pdf) — «PERCEIVED OVERRELIANCE ON ARTIFICIAL INTELLIGENCE AND ACADEMIC PROCRASTINATION AMONG UNIVERSITY STUDENTS: THE MEDIATING ROLE OF SELF-REGULATION» — [DOI](https://doi.org/10.59075/jssd.v5i10.514)
Расхождения в тексте: (1) Sampling: Methods say purposive sampling (p.5), but the Discussion (p.12) says "by randomly sampling 300 students". Coded as convenience. (2) Conclusion (p.15) describes a "positive relationship between perceived overreliance on AI and self-regulation", which contradicts Table 3 (r = −.20). It also says self-regulation "partially mediated" the relationship, whereas the Results call it inconsistent mediation/suppression. (3) p.11 text calls c′ (B = −0.120) the "total effect", which mislabels the direct effect. (4) The abstract and text report p < .001 for r = −.20; the Table 3 note marks significance at .01. (5) The DAI–OSLQ subscale correlations (−.13 to −.19) and the Spearman correlations of AI use frequency/hours with DAI (ρ = .41, .44) appear in text only. The subscale values are ranges, and use frequency/hours are not dictionary constructs, so none were extracted. (6) The articl…
Заметка ИИ: There is one cross-sectional sample with two eligible zero-order correlations of the DAI total: with academic procrastination and with OSLQ self-regulation. Please verify the self_control mapping for the OSLQ.

### ST177-1 · University students from eight universities, Pakistan, n=300
Отчёты: R7054 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **procrastination** · Academic Procrastination Scale – Short Form (APS-SF) | pearson | **−.04** | **300** | 1 | Page 10, Table 3 | «1. Overreliance on AI / — / −.20** / −.04» |
| E2 | DAI · total (T4) | **self_control** · Online Self-Regulated Learning Questionnaire (OSLQ) total (… | pearson | **−.20** | **300** | 1 | Page 10, Table 3 | «1. Overreliance on AI / — / −.20** / −.04» |

- E1: α ИИ .79, α коррелята .81; заметка: Text also gives r = −.04, p = .495.
- E2: α ИИ .79, α коррелята .90; заметка: Reviewer check: the OSLQ measures self-regulated learning strategies. It is mapped to self_control because the dictionary lists 'self-regulation' under self_control. Subscale correlations are reported only as a range (−.13 to −.19), so they are not extracted.

**⚠ Проверка скриптом (обратите внимание):**
- E2: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей

**Ключевые поля выборки:**
- **n_analysed: 300** — Page 10, Table 3 — «Table 3: Pearson Correlations among Perceived Overreliance on AI, Self-Regulation and Academic Procrastination (N = 300)»
- **population: university_students** — Page 5, Participants and Sampling — «Students were included in the study if they: had been enrolled in a recognized university, were 18 years or older»
- **sampling: convenience** — Page 5, Participants and Sampling — «the participants were selected using purposive sampling process and comprised 300 university students from eight universities in Pakistan»
- **ai_system: general_chatbot** — Page 5, Participants and Sampling; Page 8, Table 1 — «used generative AI tools (such as ChatGPT, Gemini, Copilot) in the past three months for academic work ... ChatGPT 185 61.7 Gemini 72 24.0 Microsoft Copilot 25 8.3 Other (Grammarly AI, Perplexity, Claude) 18 6.0»

**Остальные поля:**
- country: PAK — Page 5, Participants and Sampling — «comprised 300 university students from eight universities in Pakistan»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 5, Research Design — «The type of research design employed was quantitative cross sectional research.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 14, Limitations — «whereas age was provided in categories»
- age_sd: NR — Page 14, Limitations — «whereas age was provided in categories»
- age_min: 18 — Page 5, Participants and Sampling; Page 7, Table 1 — «were 18 years or older ... Age (years) 18–20 95 31.7»
- age_max: NR — Page 7, Table 1 — «27 and above 29 9.7»
- pct_female: 52.3 — Page 7, Table 1 — «Female 157 52.3»
- mode: NR — Page 6, Procedure and Ethics — «Data collection was carried out in the university departments and student groups. The demographic sheet, the DAI, and the OSLQ and the APS-SF were administered…»
- attention_checks: NR — Page 6, Data Analysis — «Data from all 300 participants was examined for missing data and extreme responses and no missing data or extreme responses were found.»
- pub_status: journal — Page 1 — «2026 Journal of Social Sciences Development ... Volume/Issue 5(10), 2026, 338-355»
- language: English — Full text — «PERCEIVED OVERRELIANCE ON ARTIFICIAL INTELLIGENCE AND ACADEMIC PROCRASTINATION AMONG UNIVERSITY STUDENTS»
- funding_coi: NR — NA — «NR»
- notes: Only AI users (past 3 months, academic use) were included. Age is reported in categories only. The administration mode (paper or online) is not stated. 6.7% of participants reported a diagnosed psychological disorder.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive (non-probability) sampling from eight universities; only AI users included. — Page 5, Participants and Sampling — «the participants were selected using purposive sampling process»
2. отклик: **unclear** — No response rate or number approached reported. — Page 6, Data Analysis — «Data from all 300 participants was examined for missing data and extreme responses»
3. валидная шкала зависимости от ИИ: **yes** — DAI has a published development and validation study (Morales-García et al., 2024). — Page 5, Measures; Page 16, References — «measured using a 5-item unidimensional DAI (Morales-García et al., 2024) ... Development and validation of a scale for dependence on artificial intelligence in…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .79 in the current sample. — Page 5, Measures; Page 9, Table 2 — «Cronbach's alpha for the current sample was .79»
5. валидные шкалы коррелятов: **yes** — APS-SF (Yockey, 2016) and OSLQ (Barnard et al., 2009) are published instruments. — Pages 5-6, Measures — «the 24 item OSLQ (Barnard et al., 2009) ... Academic Procrastination Scale (APS) developed by McCloskey (2011) and adapted for use in this study by Yockey (201…»
6. качество данных: **unclear** — Only screening for missing data and 'extreme responses' (likely outliers) is reported. No attention checks or careless-responding rule is described. — Page 6, Data Analysis — «examined for missing data and extreme responses and no missing data or extreme responses were found»

Правки:
- 

Проверено: да

---

## ST178 · Bae 2026 · THE KOREAN JOURNAL OF CULTURE AND SOCIAL ISSUES

Основной отчёт R7113: [текст](../../fulltext/text/R7113.txt) · [PDF](../../fulltext/pdf/R7113.pdf) — «한국판 대형언어모델(LLM) 의존 척도 타당화 연구» — [DOI](https://doi.org/10.20406/kjcs.2026.11.32.4.411)
Не выписано ИИ: There is no separate sample to exclude. Study 1 / Group 1 (n=658) is a random split half of the same recruited sample (N=1,323) and was used only for item analysis and EFA, so it reports no correlations with eligible correlates. It is covered by the single sample record.
Расхождения в тексте: (1) The Study 2 measures section (p. 9) describes the scale as 12 items (6+6) with alpha .84 for relational dependency. Table 2 and p. 11 give the final 11-item version: relational alpha .90, CR .91, AVE .66. Table 3 does not state whether 11- or 12-item scores were used; it was assumed to be the final 11-item scale. (2) The observed correlation between subscales is r = .65 with 12 items and .69 with 11 items; the latent correlation is .78 in the text (p. 11). (3) The nomological-network SEM path coefficients for depression (instrumental β = .21; relational β = .19; Figure 2, p. 13–14) are multivariable paths and were not extracted. (4) The abstract (p. 24) says the scale was associated with 'AI use frequency, usage time, and AI literacy'. This matches Table 3. The text on p. 13 says information-seeking and work-efficiency motives were not significantly related to relational dependency …
Заметка ИИ: I extracted one sample: the randomly split N=1,323 online-panel sample, with effects from Group 2 (n=665, Table 3). The eligible correlates are BSI-18 depression and anxiety and the LSIS composite, coded as loneliness and flagged for the reviewer. LLM use motives, AI literacy and AI use time/frequency are not dictionary constructs and were not extracted.

### ST178-1 · Korean young adults aged 19-30, online panel, N=1,323 (correlations reported for random split-half Group 2, n=665)
Отчёты: R7113 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | LLMD12 · Instrumental Dependency (ID1–ID6) (T2) | **depression** · Korean BSI-18 Depression subscale (6 items) | pearson | **.30** | **665** | 1 | Page 12, Table 3 | «우울 / .30*** / .32***» |
| E2 | LLMD12 · Relationship Dependency (RD1–RD6) (T3) | **depression** · Korean BSI-18 Depression subscale (6 items) | pearson | **.32** | **665** | 1 | Page 12, Table 3 | «우울 / .30*** / .32***» |
| E3 | LLMD12 · Instrumental Dependency (ID1–ID6) (T2) | **anxiety** · Korean BSI-18 Anxiety subscale (6 items) | pearson | **.38** | **665** | 1 | Page 12, Table 3 | «불안 / .38*** / .39***» |
| E4 | LLMD12 · Relationship Dependency (RD1–RD6) (T3) | **anxiety** · Korean BSI-18 Anxiety subscale (6 items) | pearson | **.39** | **665** | 1 | Page 12, Table 3 | «불안 / .38*** / .39***» |
| E5 | LLMD12 · Instrumental Dependency (ID1–ID6) (T2) | **loneliness** · Loneliness and Social Isolation Scale (LSIS; 6 items, total… | pearson | **.25** | **665** | 1 | Page 12, Table 3 | «외로움과 사회적 고립 / .25*** / .28***» |
| E6 | LLMD12 · Relationship Dependency (RD1–RD6) (T3) | **loneliness** · Loneliness and Social Isolation Scale (LSIS; 6 items, total… | pearson | **.28** | **665** | 1 | Page 12, Table 3 | «외로움과 사회적 고립 / .25*** / .28***» |

- E1: α ИИ .85, α коррелята .90; заметка: Study 2 split half. Table 3 presumably uses the final 11-item scale (instrumental subscale unchanged, 6 items).
- E2: α ИИ .90, α коррелята .90; заметка: The relational subscale in the final Korean version has 5 items (reverse item 11 dropped); alpha .90 for 5 items, .84 for 6 items. The report does not state explicitly which version Table 3 used.
- E3: α ИИ .85, α коррелята .92; заметка: Study 2 split half.
- E4: α ИИ .90, α коррелята .92; заметка: Relational subscale: final version has 5 items (item 11 dropped).
- E5: **направление: as named (higher = more loneliness/social isolation)**; α ИИ .85, α коррелята .76; заметка: REVIEWER CHECK: the LSIS total combines social support, social network (network-size items) and loneliness subdomains, so it is not a pure loneliness measure. The dictionary excludes social isolation measured as network size.
- E6: **направление: as named (higher = more loneliness/social isolation)**; α ИИ .90, α коррелята .76; заметка: REVIEWER CHECK: the LSIS composite includes social support and network-size items as well as loneliness. Relational subscale final version has 5 items.

**Ключевые поля выборки:**
- **n_analysed: 665** — Page 12, Table 3 — «표 3. 한국판 LLM 의존 척도와 관련 변인 간 상관관계 (n=665)»
- **population: mixed** — Page 6 (Study 1); Page 9 (Study 2) — «참여자의 88.4%는 대학에 재학 중이거나 졸업한 상태였으며, 47.8%는 직장인으로 [88.4% were enrolled in or graduated from university; 47.8% were employees]»
- **sampling: quota or online panel** — Page 6, 연구 대상 (Study 1) — «온라인 패널 데이터 수집 전문업체를 통해 모집된 만 19세에서 30세 사이의 성인(대학생, 대학원생, 직장인) [adults aged 19-30 (undergraduates, graduate students, employees) recruited via an online panel data collection company]»
- **ai_system: general_chatbot** — Page 7, 측정도구 — «귀하가 가장 자주 사용하는 대규모 언어모델(LLM)(예: ChatGPT, DeepSeek, Gemini, Copilot 등)을 기준으로 응답해 주시기 바랍니다 [answer based on the LLM you use most often (e.g., ChatGPT, DeepSeek, Gemini, Copilot)]»

**Остальные поля:**
- country: KOR — Page 24, English abstract — «A total of 1,323 Korean adults aged 19–30 with LLM experience participated.»
- data_years: NR — NA — «NR»
- design: validation study — Page 1, abstract — «표본을 무작위로 분할하여 각각 탐색적 요인분석과 확인적 요인분석 및 타당도 검증을 하였다 [the sample was randomly split for EFA and for CFA and validity testing]»
- clinical_group: NA — NA — «NA»
- age_mean: 25.57 — Page 9, 연구 대상 (Study 2) — «참여자의 평균 연령은 25.57세(SD = 3.25)였으며 [mean age 25.57 years (SD = 3.25)]»
- age_sd: 3.25 — Page 9, 연구 대상 (Study 2) — «참여자의 평균 연령은 25.57세(SD = 3.25)였으며»
- age_min: 19 (eligibility criterion) — Page 9, 연구 대상 (Study 2) — «연구 1과 동일한 기준으로 모집된 만 19세에서 30세 사이의 성인이었다 [adults aged 19 to 30 recruited by the same criteria as Study 1]»
- age_max: 30 (eligibility criterion) — Page 9, 연구 대상 (Study 2) — «연구 1과 동일한 기준으로 모집된 만 19세에서 30세 사이의 성인이었다»
- pct_female: 48.9 — Page 9, 연구 대상 (Study 2) — «여성은 325명(48.9%)이었다 [325 were women (48.9%)]»
- mode: online — Page 6, 연구 대상 — «온라인 패널 데이터 수집 전문업체를 통해 모집된 [recruited through an online panel data collection company]»
- attention_checks: NR — NA — «NR»
- pub_status: journal — Page 1, header — «한국심리학회지: 문화및사회문제 Korean Journal of Culture and Social Issues 2026, Vol. 32, No. 4, 411∼434.»
- language: Korean (English abstract on p. 24) — Page 1; Page 24 — «한국판 대형언어모델(LLM) 의존 척도 타당화 연구»
- funding_coi: Funded by the National Research Foundation of Korea, with funding from the Ministry of Science and ICT (NRF-RS-2024-00340675); conflicts of interest not reported — Page 1, footnote — «이 논문은 정부(과학기술정보통신부)의 재원으로 한국연구재단의 지원을 받아 수행된 연구임 (NRF-RS-2024-00340675).»
- notes: One sample recruited together (N=1,323) and randomly split in SPSS. Group 1 (n=658; mean age 25.42, SD 3.32; 51.5% female) was used only for item analysis and EFA. Group 2 (n=665) was used for the CFA and for all correlations. The sample-level fields describe Group 2. Population was coded 'mixed' because the sample combines students and employees (in Group 1, 50.5% were university students and 47.4% employees); the reviewer may prefer 'general_adults'. People who reported never using an LLM were excluded at data collection; this is an eligibility rule, not a data-quality screen. Data collecti…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience recruitment through a commercial online panel company — Page 6, 연구 대상 — «온라인 패널 데이터 수집 전문업체를 통해 모집된 만 19세에서 30세 사이의 성인»
2. отклик: **unclear** — No response rate and no comparison of non-responders reported — NA — «NR»
3. валидная шкала зависимости от ИИ: **yes** — Adaptation of the published LLM-D12 (Yankouskaya et al., 2025a), with EFA, CFA, CR/AVE and discriminant validity reported in this report — Page 11, 확인적 요인분석; Table 2 — «11번 문항을 제외한 2요인 11문항 모형을 최종 모형으로 채택하였다»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha in Study 2 sample: instrumental .85, relational .90 (final 11-item version; .84 with 12 items) — Page 11, Table 2 — «도구적 의존 | 1 | - | 0.85 | 0.85 | 0.49; 관계적 의존 | .69*** | 1 | 0.90 | 0.91 | 0.66»
5. валидные шкалы коррелятов: **yes** — Depression and anxiety: Korean BSI-18 (published validation, Park et al., 2012). Loneliness: the published LSIS (Hwang et al., 2021). — Page 10, 측정 도구 — «박기쁨 등(2012)이 타당화한 한국판 BSI-18 중 우울...과 불안...하위척도; 황수진 등(2021)이 개발한 Loneliness and Social Isolation Scale(LSIS)»
6. качество данных: **unclear** — No attention checks, careless-responding screening or invalid-response rule reported — NA — «NR»

Правки:
- E5 удалить # LSIS (6 items) mixes social support (2 items) and objective network size (2 items: monthly contacts, p.10) with loneliness (2 items), violating loneliness exclusion rule
- E6 удалить # same LSIS violation of loneliness network-size exclusion

Проверено: да

---

## ST179 · Belkhammes 2026 · STED JOURNAL

Основной отчёт R7141: [текст](../../fulltext/text/R7141.txt) · [PDF](../../fulltext/pdf/R7141.pdf) — «THE IMPACT OF PROBLEMATIC USE OF GENERATIVE ARTIFICIAL INTELLIGENCE ON MENTAL HEALTH AMONG ALGERIAN UNIVERSITY STUDENTS: THE MEDIATING ROLE OF ACADEMIC STRESS» — [DOI](https://doi.org/10.63395/stedjournal0802023b33)
Расхождения в тексте: 1) The running header and citation line on every page give a different paper's title ("Effect of Cationization on the Functional Properties of Starch"). This looks like a publisher template error; the article title and DOI are correct. 2) Two different tables are numbered "Table 13" (the correlation on p.23 and the mediation table on p.25). 3) The text says "The results presented in Table 6" when it describes the mental health item descriptives, which are in Table 8. 4) Table 1 shows that 48 participants (10.7%) said they do not use AI applications, yet all 450 were scored on problematic generative AI use and analysed. 5) Seventeen participants (3.8%) were younger than 18, although the sample is described as university students. 6) The text values agree with the tables: r = 0.517 and r = -0.432. No coefficients are shown only in figures.
Заметка ИИ: There are two effects. Academic stress is coded as academic_stress. The 21-item "Mental Health" scale measures positive well-being, so it is coded as wellbeing. All three measures were written by the authors; they were checked by experts and with EFA within this report. The report says it used random sampling but gives no sampling frame, so rob_1 is rated unclear. Check this, and check whether the missing-data exclusion rule really counts as data-quality screening (rob_6).

### ST179-1 · Algerian university students, online survey, n=450
Отчёты: R7141 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7141_1 · total (T4) | **academic_stress** · Academic Stress dimension (author-developed, 12 items, 1-5 … | pearson | **0.517** | **450** | 1 | Table 9 (Page 22) | «Academic Stress and Problematic Generative AI Use 0.517 0.000 450» |
| E2 | ADHOC_R7141_1 · total (T4) | **wellbeing** · Mental Health dimension (author-developed, 21 items, 0-3; p… | pearson | **-0.432** | **450** | 1 | Table 13 (Page 23) | «Problematic Generative AI Use Pearson Correlation = -0.432 Sig. (2-tailed) = 0.000 N = 450» |

- E1: α ИИ 0.915, α коррелята 0.915; заметка: Same value appears in abstract and as standardized beta in simple regression (Table 12).
- E2: α ИИ 0.915, α коррелята 0.782; заметка: Mental health operationalised as positive psychological well-being (higher = better); EFA showed multifactorial structure (not unidimensional).

**Ключевые поля выборки:**
- **n_analysed: 450** — Page 23, Table 13 (Pearson correlation) — «Pearson Correlation = -0.432 Sig. (2-tailed) = 0.000 N = 450»
- **population: university_students** — Page 12; Table 1 (Page 13) — «undergraduate and postgraduate students enrolled in Algerian universities»
- **sampling: probability** — Page 12, Population, Sampling, and Data Collection — «A total of 450 students were selected using a random sampling technique, with eligible students being randomly invited to participate in the study.»
- **ai_system: general_chatbot** — Table 1 (Page 13) — «Most Frequently Used AI Tool ChatGPT 325 72.2 Gemini 58 12.9 Copilot 35 7.8 Claude 8 1.8 Other 24 5.3»

**Остальные поля:**
- country: DZA — Page 12, Population, Sampling, and Data Collection — «The target population of the study consisted of undergraduate and postgraduate students enrolled in Algerian universities.»
- data_years: 2026 — Page 12, Population, Sampling, and Data Collection — «Data were collected during the academic year 2025/2026, between March and May 2026»
- design: cross-sectional — Page 12, Research Design; Page 26 — «The present study employed a descriptive correlational research design»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 1 (Page 13) — «Less than 18 years 17 3.8; 18–20 years 130 28.9; 21–23 years 171 38.0»
- age_sd: NR — Table 1 (Page 13) — «Less than 18 years 17 3.8; 18–20 years 130 28.9»
- age_min: NR — Table 1 (Page 13) — «Less than 18 years 17 3.8»
- age_max: NR — Table 1 (Page 13) — «More than 26 years 47 10.4»
- pct_female: 56.7 — Table 1 (Page 13) — «Female 255 56.7»
- mode: online — Page 12 — «using a structured questionnaire administered electronically through an online survey platform»
- attention_checks: yes — Page 12 — «Questionnaires containing substantial missing responses or insufficient information for calculating the main study variables were excluded from the final datas…»
- pub_status: journal — Page 1, header — «STED Journal 8(2). November 2026. ... ORIGINAL SCIENTIFIC PAPER»
- language: English — Full text — «THE IMPACT OF PROBLEMATIC USE OF GENERATIVE ARTIFICIAL INTELLIGENCE ON MENTAL HEALTH AMONG ALGERIAN UNIVERSITY STUDENTS»
- funding_coi: Funding NR; authors declare no conflicts of interest — Page 28, Declaration of Interest — «The authors affirm that there are no conflicts of interest to declare in relation to the research presented in this paper.»
- notes: Age reported only in categories (no mean/SD/range). 10.7% reported not using AI applications but all 450 were analysed. The 'attention_checks' code rests only on a missing-data exclusion rule. 'Random sampling' is claimed without a sampling frame.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Report claims random sampling/random invitation, but no sampling frame, institutions or selection procedure described; data collected via online survey platform. — Page 12 — «A total of 450 students were selected using a random sampling technique, with eligible students being randomly invited to participate in the study.»
2. отклик: **unclear** — Number invited and response rate not reported. — Page 12 — «The recruitment and screening procedures resulted in 450 valid questionnaires being retained for statistical analysis.»
3. валидная шкала зависимости от ИИ: **yes** — Study-specific 16-item scale, but validation reported in this report (expert content review, EFA with single factor, alpha). — Pages 15-16, Table 3 — «KMO = 0.963; Bartlett's χ²(120) = 2691.975, p < 0.001; Eigenvalue = 7.050; Variance explained = 44.06%.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .915 in this sample. — Table 5 (Page 17) — «Problematic Generative AI Use 16 0.915 0.957»
5. валидные шкалы коррелятов: **no** — Academic stress (12 items) and mental health (21 items) are author-developed questionnaire dimensions, not published instruments. — Page 14, Research Instrument — «The questionnaire was developed based on relevant theoretical literature and previous empirical studies addressing problematic technology use, academic stress,…»
6. качество данных: **yes** — Stated exclusion rule for incomplete/invalid questionnaires (missing-data rule only; no attention checks or careless-responding screening described). — Page 12 — «Questionnaires containing substantial missing responses or insufficient information for calculating the main study variables were excluded from the final datas…»

Правки:
- rob_6 = unclear # p.12 describes only exclusion of substantial missing responses (consistent with S003/S074)
- attention_checks = NR # no attention checks or careless-response screening reported; sampling=probability + rob_1=unclear matches ST002..ST102

Проверено: да

---

## ST180 · Cao 2026 · Frontiers in psychology

Основной отчёт R7164: [текст](../../fulltext/text/R7164.txt) — «Academic writing self-efficacy and AI dependency among university students: academic anxiety as a mediator and teacher emotional support as a moderator.» — [DOI](https://doi.org/10.3389/fpsyg.2026.2021768)
Не выписано ИИ: The pilot test with 102 university students was used only to revise the wording of the translated SAWSES. It reports no AI-dependence correlations, so it is not extracted.
Расхождения в тексте: The text says all correlations in Table 2 were significant at p < .01, which matches the stars in the table. Table 2 gives Pearson correlations only for the subscales of AWSE and TES, not their total scores. Correlations for the AWSE and TES totals are available only as latent correlations in Table 3. No text–table disagreements were found. Figure 3 (simple slopes) is not extracted.
Заметка ИИ: Construct mappings need the reviewer's judgement. (1) Academic anxiety, measured with the AEQ learning-related anxiety subscale in the writing context, is coded as academic_stress following the exclusion rule under 'anxiety'. (2) Academic writing self-efficacy is coded as self_efficacy (domain-specific academic self-efficacy). (3) Teacher emotional support is coded as social_support, but it is perceived support from one source (teachers). Age is not reported. No funding or COI statement appears in the supplied text.

### ST180-1 · Chinese university students, four regions, Wenjuanxing survey (n = 1,012)
Отчёты: R7164 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7164_1 · total (T4) | **self_efficacy** · SAWSES Writing Essentials (academic writing self-efficacy) | pearson | **−0.38** | **1012** | 1 | Table 2 | «9 / 3.62 / 0.81 / −0.38** / −0.38** / −0.36** / 0.46** (1, Writing essentials)» |
| E2 | ADHOC_R7164_1 · total (T4) | **self_efficacy** · SAWSES Relational-Reflective (academic writing self-efficac… | pearson | **−0.38** | **1012** | 1 | Table 2 | «9 / 3.62 / 0.81 / −0.38** / −0.38** / −0.36** (2, Relational-reflective)» |
| E3 | ADHOC_R7164_1 · total (T4) | **self_efficacy** · SAWSES Creative Identity (academic writing self-efficacy) | pearson | **−0.36** | **1012** | 1 | Table 2 | «9 / 3.62 / 0.81 / −0.38** / −0.38** / −0.36** (3, Creative identity)» |
| E4 | ADHOC_R7164_1 · total (T4) | **self_efficacy** · SAWSES total (second-order latent AWSE factor) | latent | **−0.505** | **1012** | 1 | Table 3 | «AID / 0.870 / 0.528 / −0.505 / 0.516 / −0.314 / 0.727» |
| E5 | ADHOC_R7164_1 · total (T4) | **academic_stress** · AEQ learning-related anxiety subscale (academic anxiety, wr… | pearson | **0.46** | **1012** | 1 | Table 2 | «9 / 3.62 / 0.81 / −0.38** / −0.38** / −0.36** / 0.46** / −0.23** (4, Academic anxiety)» |
| E6 | ADHOC_R7164_1 · total (T4) | **academic_stress** · AEQ learning-related anxiety subscale (latent AA factor) | latent | **0.516** | **1012** | 1 | Table 3 | «AID / 0.870 / 0.528 / −0.505 / 0.516 / −0.314 / 0.727» |
| E7 | ADHOC_R7164_1 · total (T4) | **social_support** · Teacher Emotional Support scale (Gao et al., 2017) Care | pearson | **−0.23** | **1012** | 1 | Table 2 | «9 / ... / 0.46** / −0.23** / −0.25** / −0.24** / −0.23** / – (5, Care)» |
| E8 | ADHOC_R7164_1 · total (T4) | **social_support** · Teacher Emotional Support scale Understanding | pearson | **−0.25** | **1012** | 1 | Table 2 | «9 / ... / 0.46** / −0.23** / −0.25** / −0.24** / −0.23** (6, Understanding)» |
| E9 | ADHOC_R7164_1 · total (T4) | **social_support** · Teacher Emotional Support scale Respect | pearson | **−0.24** | **1012** | 1 | Table 2 | «9 / ... / 0.46** / −0.23** / −0.25** / −0.24** / −0.23** (7, Respect)» |
| E10 | ADHOC_R7164_1 · total (T4) | **social_support** · Teacher Emotional Support scale Encouragement | pearson | **−0.23** | **1012** | 1 | Table 2 | «9 / ... / −0.23** / −0.25** / −0.24** / −0.23** / – (8, Encouragement)» |
| E11 | ADHOC_R7164_1 · total (T4) | **social_support** · Teacher Emotional Support total (second-order latent TES fa… | latent | **−0.314** | **1012** | 1 | Table 3 | «AID / 0.870 / 0.528 / −0.505 / 0.516 / −0.314 / 0.727» |

- E1: α ИИ 0.868, α коррелята 0.830; заметка: Writing-specific academic self-efficacy. The matrix gives two decimals.
- E2: α ИИ 0.868, α коррелята 0.897; заметка: Writing-specific academic self-efficacy subscale
- E3: α ИИ 0.868, α коррелята 0.853; заметка: Writing-specific academic self-efficacy subscale
- E4: α ИИ 0.868, α коррелята 0.928; заметка: Inter-construct correlation from the CFA measurement model (Fornell-Larcker table). AWSE is a second-order factor.
- E5: α ИИ 0.868, α коррелята 0.929; заметка: Academic anxiety is coded as academic_stress, as the dictionary directs for academic/test anxiety
- E6: α ИИ 0.868, α коррелята 0.929; заметка: Latent inter-construct correlation from the CFA measurement model
- E7: α ИИ 0.868, α коррелята 0.862; заметка: Perceived emotional support from teachers (a source-specific measure). The reviewer should confirm that it fits social_support.
- E8: α ИИ 0.868, α коррелята 0.855; заметка: Source-specific teacher support; confirm the construct mapping
- E9: α ИИ 0.868, α коррелята 0.863; заметка: Source-specific teacher support; confirm the construct mapping
- E10: α ИИ 0.868, α коррелята 0.848; заметка: Source-specific teacher support; confirm the construct mapping
- E11: α ИИ 0.868, α коррелята 0.937; заметка: Latent inter-construct correlation. Source-specific teacher support; confirm the construct mapping.

**Ключевые поля выборки:**
- **n_analysed: 1012** — Table 2 — «Descriptive statistics and correlations (N, 1,012).»
- **population: university_students** — Table 1 — «Undergraduate | 800 | 79.1 ... Master's student | 212 | 20.9»
- **sampling: convenience** — Methodology, Sample and procedure — «purposive convenience sampling with quota control across Eastern, Central, Western, and Northeastern China»
- **ai_system: general_chatbot** — Methodology, AI dependency — «the instructions broadened the referent from ChatGPT to generative AI tools, including Doubao, DeepSeek, and similar tools»

**Остальные поля:**
- country: CHN — Methodology, Sample and procedure — «This study surveyed Chinese university students using purposive convenience sampling with quota control across Eastern, Central, Western, and Northeastern China»
- data_years: 2026 — Methodology, Sample and procedure — «Data were collected over four weeks from February to March 2026.»
- design: cross-sectional — Abstract — «Using cross-sectional survey data from 1,012 university students across four regions of China»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 54.4 — Table 1 — «Female | 551 | 54.4»
- mode: online — Methodology, Sample and procedure — «Faculty members at participating universities distributed the questionnaire through Wenjuanxing»
- attention_checks: yes — Methodology, Sample and procedure — «Responses completed in less than 3 min or with the same response option selected for all scale items were excluded.»
- pub_status: journal — Header — «Venue: Frontiers in psychology; DOI: 10.3389/fpsyg.2026.2021768»
- language: English — Full text — «Academic writing self-efficacy and AI dependency among university students»
- funding_coi: NR (no funding or conflict-of-interest statement in the supplied text) — NR — «NR»
- notes: Eligibility required use of AI for academic writing in the previous six months. The 84.8% figure is valid responses among submitted questionnaires (1,012/1,194), not a response rate. Writing-specific measures: AWSE (SAWSES) and academic anxiety (AEQ learning-related anxiety, writing context). Table 2 gives Pearson correlations for subscales only; latent total correlations are in Table 3.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive convenience sample with regional quotas, recruited online through Wenjuanxing — Methodology, Sample and procedure — «using purposive convenience sampling with quota control ... distributed the questionnaire through Wenjuanxing»
2. отклик: **unclear** — Only the proportion of valid questionnaires among those submitted is given (84.8%). The number invited, and so the response rate, is not reported. — Methodology, Sample and procedure — «Of 1,194 submitted questionnaires, 1,012 valid responses were retained (84.8%).»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from Zhong et al. (2024) scale, which was validated with Chinese university students. The referent was broadened to generative AI. This report gives CFA loadings, CR and AVE for the sample. — Methodology, AI dependency; Table 3 — «The original scale assessed ChatGPT dependency and was validated with Chinese university students... CFA of the overall measurement model in the main sample yi…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.868 in this sample — Methodology, AI dependency — «In the present sample, Cronbach's α was 0.868.»
5. валидные шкалы коррелятов: **yes** — All correlates were measured with published instruments: SAWSES (Mitchell et al., 2021; translated, CFA in this sample), the AEQ learning-related anxiety subscale (Chinese version by Zhao & Cai) and the TES scale (Gao e… — Methodology, Measures — «16-item Situated Academic Writing Self-Efficacy Scale (SAWSES; Mitchell et al., 2021)... 11-item learning-related anxiety subscale of the Achievement Emotions …»
6. качество данных: **yes** — States rules for invalid responses: completion time under 3 min, or the same option for all items — Methodology, Sample and procedure — «Responses completed in less than 3 min or with the same response option selected for all scale items were excluded.»

Правки:
- E6 удалить # duplicate latent estimate for same AEQ learning-related anxiety subscale already entered as Pearson E5=0.46 (differing instrument strings broke finalize.py deduplication)

Проверено: да

---

## ST181 · Chen 2026 · Frontiers in public health

Основной отчёт R7188: [текст](../../fulltext/text/R7188.txt) — «Companionship-oriented conversational AI use and loneliness among community-dwelling older adults: the moderating role of human social connectedness.» — [DOI](https://doi.org/10.3389/fpubh.2026.2017963)
Расхождения в тексте: Text and tables agree: alpha values in Table 1 match the text. Only one zero-order coefficient for dependence could be extracted. The Spearman correlation between dependence and human connectedness (LSNS-6, rho = −0.298, n = 168, alpha 0.883 in the full sample) was not extracted, because the LSNS-6 measures social network size and contacts rather than perceived social support (the dictionary excludes network size from loneliness, and social_support lists MSPSS/SSRS). The reviewer should decide whether to code it as social_support. The dependence–loneliness regression coefficient (0.752) is a multivariable estimate and was not extracted. No Pearson correlation matrix was reported.
Заметка ИИ: This is a single sample. The dependence index applies only to the 168 AI companionship users, so the effect n and the descriptive values (age, % female) are given for users, with the full-sample values noted alongside. Response rate: 85.4% valid yield out of 500 distributed questionnaires; the authors say this is not a population response rate. No funding or COI statement appears in the supplied text.

### ST181-1 · Community-dwelling older adults, Guangzhou, CHN (n=427; AI companionship users n=168)
Отчёты: R7188 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7188_1 · total (T3) | **loneliness** · UCLA-3 (three-item UCLA Loneliness Scale) | spearman | **0.396** | **168** | 1 | Results, Scale properties and correlations | «Among users, dependence was positively correlated with loneliness (ρ = 0.396) and negatively correlated with connectedness (ρ = −0.298).» |

- E1: α ИИ 0.852, α коррелята 0.696; заметка: Computed among AI companionship users only. The UCLA-3 alpha (0.696) is for the full sample of 427; the alpha among users was not reported.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.30 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 168 (AI companionship users; dependence correlations); full analytic sample 427** — Results, Scale properties and correlations — «0.852 for the four dependence items among 168 users ... Among users, dependence was positively correlated with loneliness (ρ = 0.396)»
- **population: general_adults** — Methods, Study setting — «community-dwelling adults aged 60 years or older»
- **sampling: convenience** — Methods, Study setting — «The centers and communities were purposively selected ... This was a nonprobability sample; neither centers nor residents were selected from a citywide random sampling frame.»
- **ai_system: general_chatbot** — Methods, AI companionship use; Results — «Doubao was selected by 141 users (83.9%), DeepSeek by 57 (33.9%), Kimi by 25 (14.9%), and other applications by 23 (13.7%).»

**Остальные поля:**
- country: CHN — Methods, Study setting — «We conducted a cross-sectional questionnaire survey of community-dwelling adults aged 60 years or older in Guangzhou between March and May 2026.»
- data_years: 2026 — Methods, Study setting — «in Guangzhou between March and May 2026»
- design: cross-sectional — Methods, Study setting — «We conducted a cross-sectional questionnaire survey of community-dwelling adults aged 60 years or older»
- clinical_group: NA — NA — «NA»
- age_mean: 70.45 (users, n=168); full sample 70.86 — Table 2 — «Age, years | 70.86 (6.25) | 71.14 (5.81) | 70.45 (6.88)»
- age_sd: 6.88 (users, n=168); full sample 6.25 — Table 2 — «Age, years | 70.86 (6.25) | 71.14 (5.81) | 70.45 (6.88)»
- age_min: 60 (full sample of 427; users' minimum NR) — Results, Participant characteristics — «Respondents were aged 60–89 years, with a mean age of 70.86 years (SD 6.25).»
- age_max: 89 (full sample of 427; users' maximum NR) — Results, Participant characteristics — «Respondents were aged 60–89 years»
- pct_female: 51.2 (users, n=168); full sample 50.1 — Table 2 — «Female | 214 (50.1) | 128 (49.4) | 86 (51.2)»
- mode: paper — Methods, Study setting — «research assistants administered the paper questionnaire in face-to-face sessions»
- attention_checks: yes — Methods, Study setting — «12 were excluded because inconsistencies in responses regarding eligibility or AI use could not be resolved»
- pub_status: journal — Job header — «venue: Frontiers in public health; DOI: 10.3389/fpubh.2026.2017963»
- language: English — Full text — «Companionship-oriented conversational AI use and loneliness among community-dwelling older adults»
- funding_coi: NR (no funding or conflict-of-interest statement in the supplied text) — NA — «NA»
- notes: General chatbots (Doubao, DeepSeek, Kimi) used for companionship purposes. The dependence index was measured only among the 168 users (nonusers were structural skips). Questionnaires were administered face to face, with assistants reading items aloud when needed (no proxies). 26.2% of users received help operating the app. The attention_checks code 'yes' rests on a consistency-based exclusion rule, not on attention-check items.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposively selected community health service centres; nonprobability sample. — Methods, Study setting — «This was a nonprobability sample; neither centers nor residents were selected from a citywide random sampling frame.»
2. отклик: **yes** — 462/500 questionnaires returned; valid yield 85.4% (>=60%). The authors note this is not a response rate among all eligible residents. — Methods, Study setting — «The valid-questionnaire yield was 85.4% (427/500).»
3. валидная шкала зависимости от ИИ: **no** — Four study-specific items with no published or in-report validation (no factor analysis, content validation or criterion validation); only alpha and theory-consistent correlations. — Limitations — «Emotional dependence was assessed using four study-specific items ... but without a dedicated content-validation study, factor-analytic assessment, test–retest…»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha 0.852 among 168 users. — Table 1; Results, Scale properties — «0.852 for the four dependence items among 168 users»
5. валидные шкалы коррелятов: **yes** — Extracted correlate (loneliness) measured with the published three-item UCLA scale (ref 46). — Methods, Loneliness and human social connectedness — «Loneliness was measured with the three-item UCLA scale developed for large surveys (46).»
6. качество данных: **yes** — Stated rule excluding questionnaires with unresolved inconsistencies about eligibility or AI use; no attention-check items. — Methods, Study setting — «12 were excluded because inconsistencies in responses regarding eligibility or AI use could not be resolved»

Правки:
- 

Проверено: да

---

## ST182 · Dai 2026 · Frontiers in psychology

Основной отчёт R7224: [текст](../../fulltext/text/R7224.txt) — «To cheat or not to cheat? Examining undergraduate students' use of generative AI and academic dishonesty.» — [DOI](https://doi.org/10.3389/fpsyg.2026.1954618)
Не выписано ИИ: Qualitative interview subsample (n = 7; six from the survey sites and one from a separate interview program): no correlational data. The full sample of 1,160 (including 115 invariant responders) and the stricter-screen subsamples are sensitivity analyses of the same sample, not separate samples. The 40 non-users were routed out before the scales.
Расхождения в тексте: 1. FOMO → dependence path: the text in Section 4.3 gives β = 0.18, while Tables 5 and 6 give β = 0.17. 2. The text describes agency as "positively, not negatively, correlated with dependence" (Discussion), but Table 4 gives r = 0.04 and latent r = 0.01, which the Results call "essentially unrelated." 3. Dependence–dishonesty: Table 4 gives r = 0.61, the text gives 0.607, and latent r = 0.694. 4. Jiang and Wang (2026) is described once as a "Chinese higher-education sample" and elsewhere as a "pre-service-teacher sample." 5. Figures 2, 3 and 4 plot path coefficients and profile means; these were not extracted.
Заметка ИИ: One eligible sample with two eligible zero-order correlates of AI dependence (FOMO and impulsivity), both taken from Table 4. No age data are reported. Data-collection year is not stated (ethics approval number suggests 2026, but this was not used).

### ST182-1 · Undergraduates at several Chinese universities, online survey, CHN, n=1,045
Отчёты: R7224 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7224_1 · total (T4) | **fomo** · Fear of missing out (3 items, GenAI-adapted, from Przybylsk… | pearson | **0.39** | **1045** | 1 | Table 4 | «4 / 4. AI dependence / 4.43 / 1.29 / 0.39 / 0.41 / 0.32 / —» |
| E2 | ADHOC_R7224_1 · total (T4) | **impulsivity** · Impulsivity (2 items, GenAI-specific; Jiang & Wang 2026) | pearson | **0.41** | **1045** | 1 | Table 4 | «4 / 4. AI dependence / 4.43 / 1.29 / 0.39 / 0.41 / 0.32 / —» |

- E1: α ИИ 0.89, α коррелята 0.89; заметка: Composite-score correlation; two decimals only. FOMO scale is GenAI-specific (fear of missing out on AI tools).
- E2: α ИИ 0.89, α коррелята 0.78; заметка: Composite-score correlation; two decimals only. The 2-item scale covers preference for immediate answers and impatience with delayed reward only. Reliability: α = 0.78, Spearman–Brown = 0.78.

**Ключевые поля выборки:**
- **n_analysed: 1045** — Table 4 note — «N = 1,045. Constructs are numbered as in the second column»
- **population: university_students** — Methods, Participants and procedure — «Participants were undergraduate students from several Chinese universities»
- **sampling: convenience** — Methods, Participants and procedure — «Participants were undergraduate students from several Chinese universities, recruited through convenience sampling across faculties to secure disciplinary breadth. An online questionnaire was distributed via social-media platforms»
- **ai_system: general_chatbot** — Methods, Participants and procedure — «although the screening item named DeepSeek, Doubao, Kimi, Ernie Bot, and ChatGPT as examples, the identity of the system a student used was not recorded»

**Остальные поля:**
- country: CHN — Methods, Participants and procedure — «Respondents were geographically distributed across 24 provincial-level regions plus one respondent recorded outside China, and across 63 cities, predominantly …»
- data_years: NR — Methods, Participants and procedure — «NR»
- design: cross-sectional — Abstract — «We analyzed a cross-sectional survey of undergraduates across disciplines at several Chinese universities (N = 1,045 after removing 115 respondents who gave th…»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Methods, Participants and procedure — «NR»
- age_sd: NR — Methods, Participants and procedure — «NR»
- age_min: NR — Methods, Participants and procedure — «NR»
- age_max: NR — Methods, Participants and procedure — «NR»
- pct_female: 50.8 — Methods, Participants and procedure — «was near-balanced by gender (49.2% men, 50.8% women)»
- mode: online — Methods, Participants and procedure — «An online questionnaire was distributed via social-media platforms»
- attention_checks: yes — Methods, Participants and procedure — «115 respondents (9.9%) gave the identical answer to all 41 items of the 12 substantive scales... we removed these cases»
- pub_status: journal — Header — «Year: 2026; venue: Frontiers in psychology; DOI: 10.3389/fpsyg.2026.1954618»
- language: English — Full text — «To cheat or not to cheat? Examining undergraduate students' use of generative AI and academic dishonesty»
- funding_coi: Funded by Qingdao University of Science and Technology (Project No. 2026ZWZX13); funder had no role; authors declare no conflict of interest. — Funding Statement; Conflict of interest — «This research was funded by Qingdao University of Science and Technology (Project No. 2026ZWZX13). The funder had no role in the study design»
- notes: Mixed-methods study; only the survey sample is extracted. Analysed sample excludes 115 straight-liners from 1,160 (full sample reported as sensitivity analysis, not a separate sample). The dependence measure is 5 items (reduced from 7) adapted from Jiang and Wang (2026). FOMO and impulsivity are GenAI-specific adapted scales (3 and 2 items). Not extracted because they fit no dictionary key: trust in AI, cognitive offloading, academic dishonesty, AI literacy, critical evaluation, perceived usefulness and human–AI agency. Teacher support (support for AI use, written for this study) was treated …

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through social-media links (mostly WeChat). — Methods, Participants and procedure — «recruited through convenience sampling across faculties to secure disciplinary breadth. An online questionnaire was distributed via social-media platforms»
2. отклик: **unclear** — Open link; no response rate could be computed and none is reported. — Methods, Participants and procedure — «Because the link was open and no sampling frame was defined, we could not compute a response rate, and none is reported»
3. валидная шкала зависимости от ИИ: **yes** — Dependence scale follows Jiang and Wang (2026), which reports full psychometric evidence. This report also gives a CFA (loadings ≥ 0.72 after removing 2 items, AVE 0.61). — Methods, Measures — «The GenAI-specific scales for dependence, impulsivity, trust, AI anxiety, fear of missing out, and cognitive offloading follow Jiang and Wang (2026), where the…»
4. надёжность шкалы ИИ в выборке: **yes** — α = 0.89 and ω = 0.89 for AI dependence in this sample. — Table 1 — «AI dependence | 5 | 4.43 | 1.29 | 0.89 | 0.89 | 0.92 | 0.89 | 0.61»
5. валидные шкалы коррелятов: **yes** — FOMO was adapted from Przybylski/Elhai. Impulsivity (GenAI-specific, 2 items) follows Jiang and Wang (2026), which reports psychometric evidence. Both are short adapted versions, so the reviewer may judge this as border… — Methods, Measures — «fear of missing out from the trait-FOMO literature (Elhai et al., 2016; Przybylski et al., 2013)... The GenAI-specific scales for dependence, impulsivity... fo…»
6. качество данных: **yes** — Stated rule for invalid responses: removed straight-liners identified by within-person SD, longest identical run and timing. There was no instructed attention check. — Methods, Participants and procedure — «The questionnaire contained no instructed-response attention check, so the screen described above rests on response-pattern and timing indicators alone.»

Правки:
- + эффект: exposure_family=ADHOC_R7224_1; exposure_part=total; exposure_alpha=0.89; correlate_construct=self_control; correlate_instrument=Self-regulated learning (3 items adapted from OSLQ, Barnard et al., 2009, GenAI-reworded); correlate_alpha=0.82; direction_note=as named; stat_type=pearson; value=-0.08; ci_or_se=NA; n=1045; wave=1; location=Table 4 (row 9, col 4); quote=9. Self-regulated learning / 5.48 / 1.03 / 0.06 / -0.09 / 0.14 / -0.08; note=Mapped to self_control consistent with S044 MSLQ Metacognitive Self-Regulation, ST177-1 OSLQ, ST223-1 SRL, ST226-1 SRL-O (GenAI-reworded, sensitivity check recommended). Teacher support for AI use kept excluded as normative-climate/facilitating conditions

Проверено: да

---

## ST183 · Dilsiz 2026 · Istanbul Kent University Institutional Repository

Основной отчёт R7243: [текст](../../fulltext/text/R7243.txt) · [PDF](../../fulltext/pdf/R7243.pdf) — «Examining the relationship between problematic ChatGPT use and social anxiety, loneliness, and emotion regulation difficulties in adults»
Расхождения в тексте: The PCUS form is described as the 9-item, one-dimension Turkish version (Maral et al., 2025), not the 11-item, four-factor original in the job list. Only a total score is used. The text and Tablo 13 agree on all extracted correlations (.09, .15, .08). Sex and marital-status counts disagree between tables: - Tablo 2 gives 67 male + 1 other. - Tablo 4 gives male N = 68. - Tablo 2 gives 164 single + 7 divorced/separated. - Tablo 6 gives single N = 171. The LSAS method section describes 0-3 scoring, but the appendix shows 1-4 options. Scores are reported as item means. Tablo 11: - The first group is labelled '0–60 dk (n=250)', but Tablo 3 says '0–30 dk'. - The F values are garbled ('Mar.15', 'Mar.95'); the text gives 3.15 and 3.95. Other text-table issues: - The text under Tablo 9 refers to 'Tablo 12'. - The Tablo 14 footer reads 'F(1−99)=1,86, p>0.01', but the text gives F(4,296) = 1.86, p…
Заметка ИИ: Draft extraction from a Turkish master's thesis: one sample and three PCUS-total correlations (LSAS fear, LSAS avoidance, UCLA loneliness). Quotes are in Turkish with English translations in brackets.

### ST183-1 · Turkish adult ChatGPT users, online convenience sample, Turkey, n=301
Отчёты: R7243 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PCUS · total (T1) | **social_anxiety** · Liebowitz Social Anxiety Scale (Turkish), fear/anxiety tota… | pearson | **.09** | **301** | 1 | Page 54, Tablo 13 (row 9, column 7); text p. 55 | «9. Problemli ChatGPT kullanımı / .01 / .02 / .05 / .07 / .09 / .06 / .09 / .15* / — [row 9 Problematic ChatGPT use; col 7 = Social anxiety]» |
| E2 | PCUS · total (T1) | **social_anxiety** · Liebowitz Social Anxiety Scale (Turkish), avoidance total (… | pearson | **.15** | **301** | 1 | Page 54, Tablo 13 (row 9, column 8); text p. 55 | «9. Problemli ChatGPT kullanımı / ... / .06 / .09 / .15* / — [col 8 = Social avoidance]» |
| E3 | PCUS · total (T1) | **loneliness** · UCLA Loneliness Scale (Turkish, Demir 1989), 20 items | pearson | **.08** | **301** | 1 | Page 54, Tablo 13 (row 10, column 9); text p. 55 | «10. UCLA yalnızlık / .33** / .26** / .34** / .38** / .36** / .40** / .32** / .38** / .08 / —» |

- E1: α ИИ .875, α коррелята .930; заметка: Matrix gives two decimals. LSAS fear (anxiety) ratings over 24 items; scored as item means. Text confirms r = .09, p > .05.
- E2: α ИИ .875, α коррелята .943; заметка: Second LSAS score from the same instrument (avoidance ratings). The reviewer should decide how to combine it with the fear-score row. Text confirms r = .15, p < .05.
- E3: α ИИ .875, α коррелята .878; заметка: Text confirms r = .08, p > .05.

**Ключевые поля выборки:**
- **n_analysed: 301** — Page 43, 2.5 — «analizler 301 katılımcıdan elde edilen geçerli veriler üzerinden gerçekleştirilmiştir [analyses were conducted on valid data from 301 participants]»
- **population: general_adults** — Page 38, 2.2 — «Araştırmaya dâhil edilme ölçütleri; 18-65 yaş aralığında olmak, daha önce ChatGPT kullanmış olmak [Inclusion criteria: aged 18-65, having used ChatGPT before]»
- **sampling: convenience** — Page 38, 2.2 — «araştırma formu sosyal medya ve WhatsApp platformları üzerinden paylaşılmıştır. Bu doğrultuda araştırmada kolayda örnekleme yöntemi kullanılmıştır. [The form was shared via social media and WhatsApp; convenience sampling was used.]»
- **ai_system: general_chatbot** — Page 38, 2.2; Page 39, 2.4.1 — «daha önce ChatGPT kullanmış olmak [having used ChatGPT before]; Problemli ChatGPT Kullanımı Ölçeği»

**Остальные поля:**
- country: TUR — Page 38, 2.2 — «Bu araştırmanın evrenini, Türkiye’de yaşayan, 18-65 yaş aralığında yer alan ve ChatGPT kullanan yetişkin bireyler oluşturmaktadır. [The population is adults ag…»
- data_years: NR (collected after ethics approval of 06.02.2026; thesis defended 09.06.2026, so probably 2026) — Page 45, 2.6; Page 3 — «İstanbul Kent Üniversitesi Sosyal ve Beşeri Bilimler Araştırma Etik Kurulunun 06.02.2026 tarihli ve 2026/02 sayılı etik kurul onayı doğrultusunda yürütülmüştür…»
- design: cross-sectional — Page 38, 2.1 — «araştırmanın kesitsel bir desenle yürütülmesi nedeniyle [because the study was conducted with a cross-sectional design]»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 46, Tablo 2 — «Age was collected (EK-2: 'Yaşınız') but no age statistics are reported in Tablo 2»
- age_sd: NR — Page 46, Tablo 2 — «No age statistics reported»
- age_min: NR (inclusion criterion: 18) — Page 38, 2.2 — «18-65 yaş aralığında olmak [being aged 18-65]»
- age_max: NR (inclusion criterion: 65) — Page 38, 2.2 — «18-65 yaş aralığında olmak [being aged 18-65]»
- pct_female: 77.4 — Page 46, Tablo 2 — «Kadın 233 (77,4) Erkek 67 (22,3) Diğer 1 (0,3) [Female 233 (77.4), Male 67 (22.3), Other 1 (0.3)]»
- mode: online — Page 10, Özet; Page 39, 2.3 — «Veriler Google Form aracılığıyla çevrim içi ortamda toplanmış [Data were collected online via Google Forms]»
- attention_checks: NR — Page 43, 2.5 — «Analizlere başlanmadan önce veri seti incelenmiş, eksik ve hatalı veri olup olmadığı kontrol edilmiştir. [Before analysis, the data set was checked for missing…»
- pub_status: thesis — Page 1, title page — «YÜKSEK LİSANS TEZİ [Master's thesis]»
- language: Turkish — Whole text — «YETİŞKİN BİREYLERDE PROBLEMLİ CHATGPT KULLANIMI İLE SOSYAL KAYGI, YALNIZLIK VE DUYGU DÜZENLEME GÜÇLÜĞÜ ARASINDAKİ İLİŞKİNİN İNCELENMESİ»
- funding_coi: NR (master's thesis; no funding or conflict-of-interest statement) — Pages 3-5 — «No funding or COI statement in the declaration (BEYAN) or preface (ÖN SÖZ)»
- notes: Istanbul Kent University clinical psychology master's thesis. PCUS was the Turkish form by Maral et al. (2025): 9 items, one dimension, 4-point scale. All scale scores are reported as item means. The AI-dependence measure is labelled family PCUS (job list), total score only. The LSAS was scored as separate fear ('Sosyal Kaygı') and avoidance ('Sosyal Kaçınma') totals; no combined LSAS total was correlated. DERS-16 (emotion regulation difficulties) total and subscale correlations were reported (r = .01-.09) but not extracted because no construct dictionary key fits. The most common daily ChatG…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited online through social media and WhatsApp. — Page 38, 2.2 — «Bu doğrultuda araştırmada kolayda örnekleme yöntemi kullanılmıştır. [Convenience sampling was used.]»
2. отклик: **unclear** — No response rate or count of people who opened or started the form is reported. — Page 38, 2.2; Page 43, 2.5 — «analizler 301 katılımcıdan elde edilen geçerli veriler üzerinden gerçekleştirilmiştir»
3. валидная шкала зависимости от ИИ: **yes** — Turkish PCUS form with a published psychometric study (Maral et al., 2025). — Page 39, 2.4.1 — «Problemli ChatGPT Kullanımı Ölçeği’nin Türkçe formuna ilişkin psikometrik inceleme Maral, Naycı, Bilmez, Erdemir ve Satıcı (2025) tarafından gerçekleştirilmişt…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .875 in this sample. — Page 54, Tablo 12 — «Problemli ChatGPT Kullanımı 9 .875»
5. валидные шкалы коррелятов: **yes** — The extracted correlates use published, validated Turkish instruments: LSAS (Soykan et al., 2003) and UCLA Loneliness Scale (Demir, 1989). — Page 40-41, 2.4.2-2.4.3 — «Ölçeğin Türk kültürüne uyarlanması, geçerlilik ve güvenirlik çalışmalarının yapılması ise Demir (1989) tarafından gerçekleştirilmiştir.»
6. качество данных: **unclear** — Only a general check for missing or erroneous data is mentioned. There were no attention checks and no stated rule for careless or invalid responses. — Page 43, 2.5 — «eksik ve hatalı veri olup olmadığı kontrol edilmiştir [checked whether there were missing and erroneous data]»

Правки:
- 

Проверено: да

