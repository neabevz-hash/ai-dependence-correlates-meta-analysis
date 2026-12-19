# Проверка выписывания — файл 8 из 11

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

## ST194 · Liu 2026 · Frontiers in psychology

Основной отчёт R7567: [текст](../../fulltext/text/R7567.txt) · [PDF](../../fulltext/pdf/R7567.pdf) — «Beyond affective coping and use frequency: academic rumination, generative AI dependency, and two dimensions of perceived cognitive debt.» — [DOI](https://doi.org/10.3389/fpsyg.2026.1990042)
Расхождения в тексте: The text (p. 12) matches Table 3: DEP–PCD-R r = .568, DEP–PCD-I r = 0.442, PCD-I–PCD-R r = 0.676. The DEP correlations with academic rumination (r = 0.281, Table 3), PCD-I (0.442; Spearman 0.387) and PCD-R (0.568; Spearman 0.561) were not extracted because these constructs have no key in the construct dictionary. Polychoric HTMT for ACM–DEP (0.593) and SEM paths (e.g., ACM→DEP β = 0.555) were not extracted, as the rules require. Latent factor correlations between ACM and DEP are not reported. Table 3 says "All correlations were significant at p < 0.001", and the text says "All 10 Pearson correlations among the focal variables were positive (p < 0.001)". Supplementary Appendices A–B (Tables A1–A2, B1–B8) were not available.
Заметка ИИ: The AI-dependence measure is a study-specific 12-item DEP module in three domains (preoccupation/impaired control/tolerance, 6 items; withdrawal, 3; conflict/negative consequences, 3). The job's instrument list assigns it to the GAIDS family, but its subscale structure differs from GAIDS, so only the total score was extracted. Domain-level correlations are not reported. Whether ACM counts as escapism_motive needs reviewer confirmation.

### ST194-1 · Tianjin university students, current GenAI users, China (n = 611)
Отчёты: R7567 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **escapism_motive** · Affective coping motive (ACM) for GenAI use, 4 study-contex… | pearson | **0.513** | **611** | 1 | Page 13, Table 3 | «3. GenAI dependency / 2.052 / 0.968 / ... / 0.964 / 0.973a / 0.281 / 0.513 / —» |

- E1: α ИИ 0.964, α коррелята 0.936; заметка: DEP score = mean of three domain means (study-specific 12-item module mapped to GAIDS family per job list). Mapping ACM (stress relief, emotional support, advice/comfort, emotional stabilization as reasons for GenAI use) to escapism_motive (coping motives) is a judgment for reviewer check. No Spear…

**Ключевые поля выборки:**
- **n_analysed: 611** — Page 13, Table 3 — «TABLE 3 Descriptive statistics, reliability, and Pearson correlations among focal variables (N = 611).»
- **population: university_students** — Page 6, section 3.1 — «It included 560 first-year, 10 second-year, 12 third-year, and 8 fourth-year undergraduate students, together with 21 postgraduate students.»
- **sampling: convenience** — Page 5, section 3.1 — «Participants were recruited by convenience through university-wide general-education classes and completed the questionnaire through Wenjuanxing (Questionnaire Star).»
- **ai_system: general_chatbot** — Page 12, section 4.1 — «Multiple tool selections were permitted; Doubao (89.7%), DeepSeek (63.5%), and Tongyi Qianwen (20.6%) were the three most frequently selected tools.»

**Остальные поля:**
- country: CHN — Page 5, section 3.1 — «undergraduate and postgraduate students recruited through university settings in Tianjin, China»
- data_years: 2026 — Page 5, section 3.1 — «We conducted a cross-sectional online questionnaire survey between April 1 and May 29, 2026.»
- design: cross-sectional — Page 5, section 3.1 — «We conducted a cross-sectional online questionnaire survey between April 1 and May 29, 2026.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 6, section 3.1 — «Age was not collected.»
- age_sd: NR — Page 6, section 3.1 — «Age was not collected.»
- age_min: NR — Page 20, section 5.3 — «Age was not collected and no age screening question was administered; university enrollment alone cannot establish adult status.»
- age_max: NR — Page 6, section 3.1 — «Age was not collected.»
- pct_female: 70.5 — Page 6, section 3.1; Table 1 — «The final sample comprised 431 women (70.5%) and 180 men (29.5%).»
- mode: online — Page 5, section 3.1 — «We conducted a cross-sectional online questionnaire survey ... completed the questionnaire through Wenjuanxing (Questionnaire Star).»
- attention_checks: yes — Page 6, section 3.1 — «Thirteen were excluded because they jointly showed rapid completion (<88.33 s, one third of the sample median of 265 s) and invariant responses across all eigh…»
- pub_status: journal — Page 1 — «TYPE Original Research PUBLISHED 12 November 2026 DOI 10.3389/fpsyg.2026.1990042»
- language: English — Page 1 — «Beyond affective coping and use frequency: academic rumination, generative AI dependency, and two dimensions of perceived cognitive debt»
- funding_coi: Funded by Tianjin Mental Health Education Research Project (2025YBGX25), Tianjin Agricultural University Youth S&T Talent Fund (2025QNSK08), Tianjin Natural Science Foundation (23JCYBJC00870), Chinese People's Armed Police Force talent fund (2024WJHQ01); no conflicts of interest declared. — Pages 20-21, Funding; Conflict of interest — «This work was supported by the Tianjin Mental Health Education Research Project (Grant No. 2025YBGX25 ... The author(s) declared that this work was conducted i…»
- notes: Age was not collected; possible inclusion of under-18s is acknowledged by the authors. 91.7% were first-year students. The 12-item DEP module is study-specific; the descriptive DEP score is the mean of three domain means.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through general-education classes via Wenjuanxing. — Page 5, section 3.1 — «Participants were recruited by convenience through university-wide general-education classes and completed the questionnaire through Wenjuanxing (Questionnaire…»
2. отклик: **unclear** — Only number of submitted questionnaires reported (632); number invited and response rate not reported. 96.7% retention refers to submissions, not response rate. — Pages 5-6, section 3.1 — «A total of 632 questionnaires were submitted. ... 611 questionnaires (96.7% of submissions) were retained.»
3. валидная шкала зависимости от ИИ: **no** — DEP is a study-specific 12-item module, not the published GAIDS; only within-sample CFA reported, with inadequate robust fit, and authors explicitly state it is not validated. — Page 8, section 3.2.3 — «assessed with a study-specific 12-item module representing content domains discussed in problematic AI and GenAI-use research (Goh et al., 2025; Zhang et al., …»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.964 for the 12 DEP items in this sample. — Page 8, section 3.2.3; Table 3 — «second-order composite reliability was 0.973, second-order AVE was 0.922, and Cronbach's α for the 12 items was 0.964.»
5. валидные шкалы коррелятов: **no** — The extracted correlate (affective coping motive) was measured with four study-contextualized items, not a published instrument. — Page 8, section 3.2.2 — «Affective coping motive (ACM) was measured with four study-contextualized items informed by research on motives for AI use (survey items 37–40; Hou et al., 202…»
6. качество данных: **yes** — Stated rule excluding rapid completers with invariant responding. — Page 6, section 3.1; Table 1 note — «A record met the response-quality exclusion criterion only when rapid completion and invariant responding within all eight item blocks were both present.»

Правки:
- # verified DEP 12-item module represents GAIDS domains (cognitive preoccupation/control/tolerance, withdrawal, conflict); keep GAIDS T1 per instruments.csv

Проверено: да

---

## ST195 · Liu 2026 · Scientific Reports

Основной отчёт R7572: [текст](../../fulltext/text/R7572.txt) · [PDF](../../fulltext/pdf/R7572.pdf) — «Generative AI interaction styles and mental health among college students: a latent profile analysis» — [DOI](https://doi.org/10.1038/s41598-026-68063-y)
Расхождения в тексте: The full correlation matrix appears only as a coloured heatmap (Fig. 1A, 'Red and blue denote positive and negative correlations'). The text does not give numbers for the correlations of emotional attachment with anxiety (BAI), sleep quality (PSQI), smartphone addiction (MPAI), the Big Five traits or emotion regulation, so they were not extracted. A reviewer may check whether Fig. 1A prints cell values. Use-intensity correlations (rs = 0.12–0.18) are reported only as a range and are not for the listed instrument. Profile-level ANOVAs, multinomial ORs and regression betas were not extracted. No disagreements were found between the text and the tables.
Заметка ИИ: There is one eligible sample. The exposure is emotional attachment to GenAI, an ad hoc five-item measure (alpha = .86). Only two zero-order correlations are reported as numbers (depression r = .31; loneliness r = .34). All other correlations are shown only in the heatmap.

### ST195-1 · College students, six universities in western China, n = 7,029
Отчёты: R7572 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7572_1 · total (T4) | **depression** · BDI-II (Chinese version) | pearson | **.31** | **7029** | 1 | p. 5, Results, Correlations among study variables | «emotional attachment was most strongly associated with mental health, showing moderate positive correlations with depressive symptoms (r =.31) and loneliness (r =.34)» |
| E2 | ADHOC_R7572_1 · total (T4) | **loneliness** · UCLA Loneliness Scale-3 (UCLA-3) | pearson | **.34** | **7029** | 1 | p. 5, Results, Correlations among study variables | «emotional attachment was most strongly associated with mental health, showing moderate positive correlations with depressive symptoms (r =.31) and loneliness (r =.34)» |

- E1: α ИИ 0.86, α коррелята 0.92; заметка: Value is from the text; the full matrix is shown only as a heatmap in Fig. 1A. FDR-adjusted p < .001. The n assumes the full analytic sample (missingness < 5%).
- E2: α ИИ 0.86, α коррелята 0.78; заметка: Value is from the text; the full matrix is shown only as a heatmap in Fig. 1A. FDR-adjusted p < .001.

**Ключевые поля выборки:**
- **n_analysed: 7029** — p. 4, Results, Sample characteristics — «The final analytic sample consisted of 7,029 Chinese college students.»
- **population: university_students** — p. 13, Methods, Participants — «participants had to be full-time undergraduate or graduate students who had used a conversational GenAI tool»
- **sampling: convenience** — p. 14, Procedure — «We recruited participants through online and offline advertisements.»
- **ai_system: general_chatbot** — p. 13, Methods, Participants — «had used a conversational GenAI tool (e.g., ChatGPT, Claude, ERNIE Bot, Tongyi Qianwen, or Kimi) at least once within the preceding three months»

**Остальные поля:**
- country: CHN — p. 13, Methods, Participants — «Participants were recruited from six universities in western China»
- data_years: 2025-2026 — p. 14, Procedure — «Data were collected between October 2025 and January 2026.»
- design: cross-sectional — p. 13, Discussion (limitations) — «First, the cross-sectional design and concurrent measurement preclude causal and temporal inference.»
- clinical_group: NA — NA — «NA»
- age_mean: 20.62 — p. 3, Table 1 — «Age (years) 20.62 (1.87) 17–28»
- age_sd: 1.87 — p. 3, Table 1 — «Age (years) 20.62 (1.87) 17–28»
- age_min: 17 — p. 3, Table 1 — «Age (years) 20.62 (1.87) 17–28»
- age_max: 28 — p. 3, Table 1 — «Age (years) 20.62 (1.87) 17–28»
- pct_female: 62.34 — p. 3, Table 1 — «Female 4,382 (62.34)»
- mode: online — p. 13-14, Methods, Participants and Procedure — «All participants provided electronic informed consent... Surveys were administered in university computer labs during group sessions, with participants seated …»
- attention_checks: yes — p. 13, Methods, Participants — «After eligibility screening and data-quality checks, cases that did not meet the inclusion criteria, had abnormal response times, or showed invariant response …»
- pub_status: journal — p. 1 — «Scientific Reports | (2026) 16:30916»
- language: English — Full text — «Generative AI interaction styles and mental health among college students: a latent profile analysis»
- funding_coi: Funded by the 2026 Annual Provincial Talent Program of Gansu Province and the Chinese Society of Arts and Crafts research project; authors declare no competing interests. — p. 18, Funding; Competing interests — «This work was supported by the 2026 Annual Provincial Talent Program of Gansu Province (Grant No. 2026QNGR074)... The authors declare no competing interests.»
- notes: Mode: the survey was computer-administered in supervised university computer labs (electronic consent), coded as online; please verify. The AI-dependence exposure is 'emotional attachment to GenAI', a five-item ad hoc adapted measure. Other GenAI indicators (use intensity, interaction quality, trust, psychological closeness) are not in the job's instrument list and were not extracted. Exclusion criteria removed students in current psychotherapy or on psychiatric medication. The study's main analysis is LPA; the only zero-order correlations given as numbers appear in the text on p. 5.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through advertisements at six universities. — p. 14, Procedure — «We recruited participants through online and offline advertisements.»
2. отклик: **unclear** — The 95.74% is the share of volunteers who were retained after eligibility and data-quality screening. It is not a response rate among invited students, and the invited population is not reported. — p. 13, Methods, Participants — «A total of 7,342 students initially expressed willingness to participate... The final analytic sample comprised 7,029 participants, representing 95.74% of thos…»
3. валидная шкала зависимости от ИИ: **yes** — Ad hoc five-item adapted measure. This report gives a CFA (two-factor model with psychological closeness), composite reliability, AVE and HTMT, though the details are only in Supplementary Tables S1-S2. There is no inde… — p. 14, Measures; p. 5 — «a confirmatory factor analysis supported their intended two-factor structure and construct validity (see Supplementary Methods and Supplementary Tables S1–S2),…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.86 in this sample. — p. 14, Measures — «Emotional attachment was assessed with five items based on the parasocial-interaction literature and adapted to human–AI interaction23,42 on a 7-point scale (α…»
5. валидные шкалы коррелятов: **yes** — The extracted correlates (BDI-II Chinese version, UCLA-3) are published instruments. — p. 14, Measures — «Depressive symptoms were assessed with the Chinese version of the BDI-II44,45... Subjective loneliness was measured with the three-item UCLA Loneliness Scale (…»
6. качество данных: **yes** — Cases with abnormal response times or invariant response patterns were excluded. — p. 13, Methods, Participants — «cases that did not meet the inclusion criteria, had abnormal response times, or showed invariant response patterns were excluded.»

Правки:
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=anxiety; correlate_instrument=Beck Anxiety Inventory (BAI), Chinese version; correlate_alpha=0.93; direction_note=as named; stat_type=pearson; value=0.27; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Anxiety symptoms BAI) = 0.27***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 7, col 5)
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=sleep_quality; correlate_instrument=Pittsburgh Sleep Quality Index (PSQI), Chinese version; correlate_alpha=0.83; direction_note=reversed (higher PSQI = poorer sleep quality); stat_type=pearson; value=0.22; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Sleep quality PSQI) = 0.22***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 9, col 5). Table 1 notes higher PSQI = poorer sleep quality
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=problematic_smartphone_use; correlate_instrument=Mobile Phone Addiction Index (MPAI), Chinese 17-item; correlate_alpha=0.90; direction_note=as named; stat_type=pearson; value=0.38; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Smartphone addiction MPAI) = 0.38***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 12, col 5)
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=extraversion; correlate_instrument=Big Five Inventory-Short (BFI-S) Extraversion (3 items); correlate_alpha=NR (0.74-0.82 range); direction_note=as named; stat_type=pearson; value=-0.08; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Extraversion) = -0.08***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 13, col 5)
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=agreeableness; correlate_instrument=Big Five Inventory-Short (BFI-S) Agreeableness (3 items); correlate_alpha=NR (0.74-0.82 range); direction_note=as named; stat_type=pearson; value=-0.05; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Agreeableness) = -0.05***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 14, col 5)
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=conscientiousness; correlate_instrument=Big Five Inventory-Short (BFI-S) Conscientiousness (3 items); correlate_alpha=NR (0.74-0.82 range); direction_note=as named; stat_type=pearson; value=-0.16; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Conscientiousness) = -0.16***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 15, col 5)
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=neuroticism; correlate_instrument=Big Five Inventory-Short (BFI-S) Neuroticism (3 items); correlate_alpha=NR (0.74-0.82 range); direction_note=as named; stat_type=pearson; value=0.33; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Neuroticism) = 0.33***; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 16, col 5)
- + эффект: exposure_family=ADHOC_R7572_1; exposure_part=total; exposure_alpha=0.86; correlate_construct=openness; correlate_instrument=Big Five Inventory-Short (BFI-S) Openness (3 items); correlate_alpha=NR (0.74-0.82 range); direction_note=as named; stat_type=pearson; value=0.04; ci_or_se=NA; n=7029; wave=1; location=Page 5, Fig. 1A; quote=Fig. 1A cell (Emotional attachment x Openness) = 0.04**; note=Value read directly from printed number in PDF Fig. 1A heatmap (row 17, col 5)

Проверено: да

---

## ST196 · Liu 2026 · Frontiers in psychiatry

Основной отчёт R7574: [текст](../../fulltext/text/R7574.txt) — «Perceived artificial intelligence dependence and anxiety symptoms among university students: a three-wave study of experiential avoidance and digital literacy.» — [DOI](https://doi.org/10.3389/fpsyt.2026.1934192)
Лонгитюд (для описания): This is a three-wave time-lagged design, not a cross-lagged panel. Each construct was measured at only one wave: AID and digital literacy at T1, experiential avoidance (AAQ-II) at T2, and anxiety (GAD-7) at T3. There are therefore no cross-lagged paths. PLS-SEM time-ordered paths (Table 6): AID T1 → ANX T3 β = −.030 (p = .147, 95% CI [−.072, .009]); AID T1 → EA T2 β = −.114 (p < .001); EA T2 → ANX T3 β = .677 (p < .001); DL T1 → EA T2 β = −.100 (p < .001); DL T1 → ANX T3 β = −.011 (ns). Indirect AID → EA → ANX β = −.077 (p < .001, 95% CI [−.113, −.047]). None of the digital-literacy moderation terms was significant. Baseline anxiety was not measured. The authors report a covariate-adjusted sensitivity model (Supplementary Table S1, not provided) and say the paths were unchanged.
Расхождения в тексте: The text and Table 3 agree: the text says AID was negatively correlated with EA and ANX and positively with DL. Table 5 (HTMT) gives AID–ANX .116; HTMT ratios are not extracted. The paper calls the survey "online" and the Discussion says "purposive online sampling", but the questionnaire was completed on site during face-to-face class sessions via Wenjuanxing. The ethics approval number (JKEUPM-2023-1426) is from a Malaysian university; no local Chinese ethics approval is recorded. Supplementary Table S1 was not available.
Заметка ИИ: There is one effect only: AID (T1) with GAD-7 anxiety (T3), a cross-occasion correlation. No funding or conflict-of-interest statement appears in the supplied text.

### ST196-1 · Two universities (urban and suburban), China, three-wave, N=1,451
Отчёты: R7574 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **anxiety** · GAD-7 (Chinese version), item mean | pearson | **-.105** | **1451** | lagged: T1-T3 | Table 3 | «4. ANX / 1.75 / 0.63 / .937 / -.105*** / .680*** / -.080** / –» |

- E1: α ИИ .845, α коррелята .937; заметка: AID was measured at T1 (Jan 2026) and GAD-7 at T3 (Jun 2026); there is no same-occasion correlation. The table does not name the correlation type; it is presumably Pearson on composite scores.

**⚠ Проверка скриптом (обратите внимание):**
- E1: корреляция между разными замерами (lagged): идёт в анализ, только если нет корреляции одного замера

**Ключевые поля выборки:**
- **n_analysed: 1451** — Table 3 note — «N = 1,451.»
- **population: university_students** — Data source, sampling, and participants — «Purposive recruitment covered first-to fourth-year students in liberal-arts and science-related programs who had prior AI-use experience.»
- **sampling: convenience** — Data source, sampling, and participants — «Purposive recruitment covered first-to fourth-year students in liberal-arts and science-related programs who had prior AI-use experience.»
- **ai_system: ai_unspecified** — Abstract; Artificial intelligence dependence — «University students increasingly use artificial intelligence tools for learning, decision-making, and academic work... The scale was designed to assess students' subjective dependence on artificial intelligence in learning, decision-making, and academic activ…»

**Остальные поля:**
- country: CHN — Data source, sampling, and participants — «Data were collected in Chinese through Wenjuanxing at two universities in China: one urban institution and one suburban institution.»
- data_years: 2026 — Abstract — «perceived AI dependence, digital literacy, and baseline demographic variables were measured in January 2026, experiential avoidance was measured in March 2026,…»
- design: panel — Study design and conceptual framework — «This study adopted a three-wave time-lagged design to examine the association between perceived artificial intelligence dependence and subsequent anxiety sympt…»
- clinical_group: NA — NA — «NA»
- age_mean: 19.51 — Table 1 — «Age, years | M = 19.51, SD = 1.19, range = 18-24»
- age_sd: 1.19 — Table 1 — «Age, years | M = 19.51, SD = 1.19, range = 18-24»
- age_min: 18 — Table 1 — «Age, years | M = 19.51, SD = 1.19, range = 18-24»
- age_max: 24 — Table 1 — «Age, years | M = 19.51, SD = 1.19, range = 18-24»
- pct_female: 69.9 (1,014/1,451; computed) — Table 1 — «Gender | 437 male; 1,014 female»
- mode: online — Data source, sampling, and participants — «At each wave, the online questionnaire was administered during a scheduled face-to-face class session, and students completed the survey on site using Wenjuanx…»
- attention_checks: yes — Data source, sampling, and participants — «Response-time screening used a plausible completion pace of approximately 2–8 seconds per item; no additional records were excluded solely because of device ty…»
- pub_status: journal — Header — «Year: 2026; venue: Frontiers in psychiatry»
- language: English — Full text — «Perceived artificial intelligence dependence and anxiety symptoms among university students: a three-wave study of experiential avoidance and digital literacy»
- funding_coi: NR — NA — «NR»
- notes: Three-wave time-lagged design: AID and DL at T1 (Jan 2026), AAQ-II at T2 (Mar 2026), GAD-7 at T3 (Jun 2026). Only the AID-anxiety correlation fits the dictionary; it is a cross-occasion (T1-T3) correlation, and no same-occasion correlation exists. Experiential avoidance (AAQ-II) and digital literacy correlates are not in the construct dictionary and were not extracted. The AID scale is a Chinese translation made for this study. Incentive: course credit.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive recruitment of students with AI experience at two universities via Wenjuanxing; not a probability sample — Data source, sampling, and participants — «Because recruitment was purposive and restricted to students with AI-use experience, the sample is not statistically representative»
2. отклик: **unclear** — Retention was high (1,451/1,455), but the initial participation rate cannot be calculated — Data source, sampling, and participants — «The number reported as 'invited at T1' refers to students who entered and completed the baseline survey... therefore, a population-level participation rate can…»
3. валидная шкала зависимости от ИИ: **yes** — Published scale by Morales-García et al. (2024), validated in university students; loadings, CR and AVE are reported in this sample (Chinese version translated for this study) — Artificial intelligence dependence; Table 4 — «AI dependence was measured at T1 using the Chinese version of the five-item Dependence on Artificial Intelligence Scale developed and validated among universit…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .845 in this sample — Table 3; Table 4 — «1. AID | 2.63 | 0.71 | .845 | –»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (anxiety) was measured with the established Chinese GAD-7 — Anxiety symptoms — «Anxiety symptoms were measured at T3 using the Chinese version of the seven-item Generalized Anxiety Disorder scale (GAD-7)»
6. качество данных: **yes** — Stated response-time screening rule and duplicate-record screening — Data source, sampling, and participants — «Response-time screening used a plausible completion pace of approximately 2–8 seconds per item»

Правки:
- 

Проверено: да

---

## ST197 · Lone 2026 · Psychology research and behavior management

Основной отчёт R7578: [текст](../../fulltext/text/R7578.txt) — «Academic Stress, Self-Efficacy, and Generative AI Dependency: A Cross-Sectional Study at a Saudi University.» — [DOI](https://doi.org/10.2147/prbm.s656511)
Расхождения в тексте: Mediation CIs differ between sources: Table 4 gives H6 [0.043, 0.156] and H7 [0.080, 0.189], while the text gives [0.047, 0.160] and [0.079, 0.188]. The interaction CI is [0.024, 0.180] in Table 4 and (0.024, 0.179) in the text. Table 6 reports maximum inner VIF as 1.015 for PE and 1.193 for GenAI dependency, whereas the text reports a range of 1.015 to 1.193. None of these affects the extracted latent correlations. Figures 2 and 3 show path or interaction plots, not extractable correlations.
Заметка ИИ: There is one sample. The only zero-order associations are the latent correlations in the Fornell-Larcker table. No observed Pearson matrix was reported. Path betas, indirect effects and HTMT ratios were not extracted. Performance expectancy is outside the construct dictionary.

### ST197-1 · Saudi public university (Eastern Province) undergraduates, SAU, n=305
Отчёты: R7578 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ACOSTA5 · total (T4) | **self_efficacy** · Academic Self-Efficacy (7 items adapted from Acosta-Enrique… | latent | **−0.194** | **305** | 1 | Table 3 | «Academic Self-Efficacy / −0.194 / 0.771 / 0.181 / 0.220» |
| E2 | ACOSTA5 · total (T4) | **academic_stress** · Academic Stress (5 items adapted from Acosta-Enriquez et al… | latent | **0.445** | **305** | 1 | Table 3 | «Academic Stress / 0.445 / −0.120 / 0.763 / 0.318» |

- E1: α ИИ 0.820, α коррелята 0.885; заметка: PLS-SEM latent-variable correlation (below diagonal), not an observed Pearson r. The HTMT above the diagonal (0.236) was not extracted.
- E2: α ИИ 0.820, α коррелята 0.823; заметка: PLS-SEM latent-variable correlation (below diagonal), not an observed Pearson r. The HTMT (0.519) was not extracted.

**Ключевые поля выборки:**
- **n_analysed: 305** — Participants and Sampling Procedure — «The final sample comprised 305 participants, representing 89.7% of the 340 students who confirmed prior GenAI use.»
- **population: university_students** — Participants and Sampling Procedure — «The final sample comprised 305 undergraduate students»
- **sampling: convenience** — Participants and Sampling Procedure — «recruited via convenience sampling. Recruitment took place electronically, through university Email lists and student social networks.»
- **ai_system: general_chatbot** — Participants and Sampling Procedure; Data Collection Tools — «participation was intended for students with prior experience using generative artificial intelligence (GenAI)»

**Остальные поля:**
- country: SAU — Participants and Sampling Procedure — «Participants were undergraduate students at a public university in the Eastern Province of Saudi Arabia, recruited via convenience sampling.»
- data_years: 2026 — Study Design — «Data for this cross-sectional study were gathered online between March and May of 2026.»
- design: cross-sectional — Study Design — «Data for this cross-sectional study were gathered online between March and May of 2026.»
- clinical_group: NA — NA — «NA»
- age_mean: 21.17 — Participants and Sampling Procedure — «with a mean age of 21.17 years (SD = 1.66; range = 19–27)»
- age_sd: 1.66 — Participants and Sampling Procedure — «with a mean age of 21.17 years (SD = 1.66; range = 19–27)»
- age_min: 19 — Participants and Sampling Procedure — «(SD = 1.66; range = 19–27)»
- age_max: 27 — Participants and Sampling Procedure — «(SD = 1.66; range = 19–27)»
- pct_female: 44.6 — Participants and Sampling Procedure — «169 (55.4%) were male and 136 (44.6%) were female»
- mode: online — Data Collection Tools — «The final questionnaire was administered through Google Forms.»
- attention_checks: NR — Participants and Sampling Procedure — «The final dataset was screened for completeness and duplicate entries, and no incomplete responses or duplicate entries were identified.»
- pub_status: journal — Header — «Psychology research and behavior management; DOI: 10.2147/prbm.s656511»
- language: English — Full text — «Academic Stress, Self-Efficacy, and Generative AI Dependency: A Cross-Sectional Study at a Saudi University»
- funding_coi: Funded by Deanship of Scientific Research and Vice Presidency for Graduate Studies and Scientific Research, King Faisal University (Grant KFU266133); authors declare no competing interests. — Funding Statement; Disclosure — «supported by the Deanship of Scientific Research and the Vice Presidency for Graduate Studies and Scientific Research, King Faisal University, Saudi Arabia (Gr…»
- notes: AI system described only as generative AI (GenAI); coded general_chatbot as unspecified generative AI. Dependency scale: 5 items adapted from Acosta-Enriquez et al. and translated into Arabic. Only latent (Fornell-Larcker) correlations are reported; no observed Pearson correlation matrix. Performance expectancy is out of scope and not extracted. Only completeness and duplicate screening was reported; there was no attention check or careless-responding screen.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited online through email lists and social networks — Participants and Sampling Procedure — «recruited via convenience sampling. Recruitment took place electronically, through university Email lists and student social networks.»
2. отклик: **yes** — 89.7% of students who confirmed GenAI use took part. The denominator is only those who responded to the invitation, so the reviewer should check this. — Participants and Sampling Procedure — «The final sample comprised 305 participants, representing 89.7% of the 340 students who confirmed prior GenAI use.»
3. валидная шкала зависимости от ИИ: **yes** — Items adapted from the published instrument of Acosta-Enriquez et al. The measurement model is evaluated in this report (loadings, AVE, CR, discriminant validity). — Data Collection Tools; Tables 1-3 — «The measurement items were adapted from the instrument reported by Acosta-Enriquez et al,28 which drew on previously validated measures»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.820 for GenAI dependency — Table 1 — «GenAI Dependency | 0.820 | 0.854 | 0.873 | 0.582»
5. валидные шкалы коррелятов: **yes** — Academic self-efficacy and academic stress items were adapted from the published Acosta-Enriquez et al. instrument, which drew on validated measures. The original scales are not named, so the reviewer should verify. — Data Collection Tools — «The measurement items were adapted from the instrument reported by Acosta-Enriquez et al,28 which drew on previously validated measures, including those report…»
6. качество данных: **unclear** — Only completeness and duplicate screening was reported. There were no attention checks or careless-responding screening. — Participants and Sampling Procedure — «The final dataset was screened for completeness and duplicate entries, and no incomplete responses or duplicate entries were identified.»

Правки:
- rob_2 = unclear # 89.7% = 305/340 link openers who confirmed prior GenAI use via email/social media; invited denominator unknown (consistent with ST196-1/ST199-2)

Проверено: да

---

## ST198 · Long 2026 · International Journal of Mental Health Promotion

Основной отчёт R7579: [текст](../../fulltext/text/R7579.txt) · [PDF](../../fulltext/pdf/R7579.pdf) — «AI Academic Dependency and Academic Burnout among Doctoral Students: A Cross-Sectional Study of Academic Self-Efficacy, Impostor Feelings, and Fear of Negative…» — [DOI](https://doi.org/10.32604/ijmhp.2026.089822)
Расхождения в тексте: Text and tables agree. Text gives Fornell-Larcker square roots of AVE as 0.798–0.813, matching the Table 3 diagonal. Text gives HTMT as 0.345–0.461, matching Table 4; HTMT is not extracted. The AD–FN latent correlation (0.332) is different from the structural path (β = 0.183) because the path is adjusted for AS and IP. The AD–AS correlation (0.315) equals the single-predictor path β. Fig. 1 and Fig. 2 show only model diagrams and path coefficients; no heatmap correlations. One oddity: the paper's dates say received 25 July 2026, while data were collected May 2026. These dates are consistent with each other.
Заметка ИИ: Only latent (Fornell-Larcker) correlations are available; no observed Pearson matrix is reported. The AI dependency score is an adapted 6-item GAIDS subset used as one total score, so no GAIDS subscales are reported.

### ST198-1 · Doctoral students, China (online, Wenjuanxing), n=284
Отчёты: R7579 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **self_efficacy** · Academic self-efficacy (8 items adapted from New General Se… | latent | **0.315** | **284** | 1 | Table 3 (Fornell-Larcker criterion), p. 14 | «AD 0.812 / AS 0.315*** 0.808» |
| E2 | GAIDS · total (T1) | **social_anxiety** · Fear of negative evaluation (8 academically adapted straigh… | latent | **0.332** | **284** | 1 | Table 3 (Fornell-Larcker criterion), p. 14 | «FN / 0.332*** / 0.331*** / 0.414*** / 0.798» |

- E1: α ИИ 0.897, α коррелята 0.924; заметка: Inter-construct correlation from the PLS-SEM Fornell-Larcker table. Matches the single-predictor path AD→AS β = 0.315. Positive sign: higher AI dependency goes with higher self-efficacy.
- E2: α ИИ 0.897, α коррелята 0.919; заметка: Inter-construct correlation from the PLS-SEM Fornell-Larcker table. Do not confuse with the multivariable path AD→FN β = 0.183, which is not extracted. Fear of negative evaluation is coded under social_anxiety (BFNE).

**⚠ Проверка скриптом (обратите внимание):**
- E2: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей

**Ключевые поля выборки:**
- **n_analysed: 284** — Page 9, 3.1; Table 1 — «Sixteen responses were excluded because of duplicate IP addresses or highly uniform response patterns, leaving 284 participants in the final analytical sample.»
- **population: university_students** — Page 9, 3.1 — «Current enrollment in a doctoral programme was the principal eligibility criterion.»
- **sampling: convenience** — Page 9, 3.1 — «employed convenience and snowball sampling to recruit currently enrolled doctoral students in China»
- **ai_system: general_chatbot** — Page 10, 3.2; Table 1 — «Frequency of Generative AI Use ... “Without generative AI, I would find some academic tasks difficult to complete”»

**Остальные поля:**
- country: CHN — Page 9, 3.1 — «employed convenience and snowball sampling to recruit currently enrolled doctoral students in China»
- data_years: 2026 — Page 9, 3.1 — «Data were collected in May 2026 using Wenjuanxing (https://www.wjx.cn/)»
- design: cross-sectional — Page 9, 3.1 — «This study adopted a cross-sectional online questionnaire design»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 1 — «Age, years ≤25 47 16.55 26–30 100 35.21 31–35 88 30.99»
- age_sd: NR — Table 1 — «Age, years ≤25 47 16.55»
- age_min: NR — Table 1 — «≤25 47 16.55»
- age_max: NR — Table 1 — «≥41 19 6.69»
- pct_female: 53.17 — Table 1 — «Female 151 53.17»
- mode: online — Page 9, 3.1 — «cross-sectional online questionnaire design ... using Wenjuanxing»
- attention_checks: yes — Page 9, 3.1 — «Responses were screened using predefined quality-control criteria. Sixteen responses were excluded because of duplicate IP addresses or highly uniform response…»
- pub_status: journal — Page 1 — «Int J Ment Health Promot. 2026»
- language: English — Page 1 — «AI Academic Dependency and Academic Burnout among Doctoral Students: A Cross-Sectional Study»
- funding_coi: Program for Scientific Research Start-up Funds of Guangdong Ocean University; authors declare no conflicts of interest — Page 20, Funding Statement; Conflicts of Interest — «This research was supported by the Program for Scientific Research Start-up Funds of Guangdong Ocean University (No. 360302052302; 360302052403). ... The autho…»
- notes: AI dependence measured with a 6-item context-adapted subset of the GAIDS (Goh et al., 2025), scored as a single total; items chosen for conceptual relevance, not by original factor loadings. Questionnaire given in Chinese. Analysis was PLS-SEM; the only zero-order correlations are inter-construct correlations in the Fornell-Larcker table (Table 3), coded as latent. Correlates not extracted because they fit no dictionary key: impostor phenomenon (CIPS subset) and academic burnout (Reduced Burnout Scale). Age reported only in categories. 7.75% reported 'almost never' using generative AI and wer…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience and snowball sampling through personal academic networks, online platform (Wenjuanxing) — Page 9, 3.1 — «employed convenience and snowball sampling ... Participants were initially recruited through the researchers’ personal academic networks»
2. отклик: **unclear** — Response rate could not be calculated and is not reported — Page 9, 3.1 — «the total number of individuals who received or viewed the survey invitation could not be determined, and a conventional response rate could therefore not be c…»
3. валидная шкала зависимости от ИИ: **yes** — Items are taken from the published, validated GAIDS (Goh et al., 2025). Caveat: only a 6-item adapted subset was used. This report gives measurement-model evidence (loadings .794–.822, AVE .660, CR .921), but the subset… — Page 10, 3.2; Table 2 — «AI academic dependency was assessed using a six-item context-adapted measure derived from the Generative Artificial Intelligence Dependency Scale developed by …»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.897 in this sample — Page 11, 3.2; Table 2 — «The adapted six-item measure demonstrated good internal consistency in the present sample (Cronbach’s α = 0.897).»
5. валидные шкалы коррелятов: **yes** — Both extracted correlates come from published instruments: NGSE (Chen et al.) for self-efficacy and the BFNE straightforwardly worded items for fear of negative evaluation. Both were adapted to the academic context. — Page 11, 3.2 — «Academic self-efficacy was measured using eight items adapted from the New General Self-Efficacy Scale developed by Chen et al. [42]. ... Fear of negative eval…»
6. качество данных: **yes** — Predefined quality-control screening (duplicate IP addresses, uniform response patterns); 16 cases excluded — Page 9, 3.1 — «Responses were screened using predefined quality-control criteria. Sixteen responses were excluded because of duplicate IP addresses or highly uniform response…»

Правки:
- 

Проверено: да

---

## ST199 · Marengo 2026 · European Journal of Investigation in Health Psychology and Education

Основной отчёт R7606: [текст](../../fulltext/text/R7606.txt) · [PDF](../../fulltext/pdf/R7606.pdf) — «From Doomscrolling to Doomchatting: Development and Initial Validation of a Measure of Repetitive AI Chatbot Engagement with Personally Distressing Topics in P…» — [DOI](https://doi.org/10.3390/ejihpe16120188)
Не выписано ИИ: Italian DC-9 data: collection is still ongoing and not reported ("Italian data collection is ongoing and is not included in the present study", p. 5). The sensitivity subsamples (respondents with ≥10 min/day of AI use; respondents scoring above the DC-9 floor) are subsets of the two extracted samples, not separate samples.
Расхождения в тексте: The correlations in the abstract and text match Table 4 (e.g., AICDS rho = 0.628/0.605; distress 0.219/0.254). Rows not extracted: - DC-9 x AICDS (rho 0.628/0.605; latent r 0.754/0.784; HTMT 0.760/0.779): both are exposure families, and AICDS is not a dictionary construct. - DC-9 x doomscrolling, intolerance of uncertainty, Dark Future Scale, ERQ-S reappraisal/suppression and AI-use intensity: no dictionary key. The main text gives no zero-order correlations between AICDS and any correlate, so no AICD effects could be extracted. Pearson robustness correlations are in Supplementary Table S2, which is not available; the reviewer should check it for both DC-9 and possible AICDS correlations. Figure 3 plots the same Spearman values as Table 4. Ukraine: age/sex complete cases n = 322; the n for the criterion correlations is taken as 325 from Figure 3 and Table 3.
Заметка ИИ: Two independent samples (Poland and Ukraine) from one validation study of the Doomchatting Scale (DC-9). Only the DC-9 total has zero-order correlations with dictionary constructs in the main text (Table 4, Spearman). AICDS was measured (alpha .885/.893), but its correlations with the correlates are not reported in the main text. Reliabilities are raw Cronbach's alpha.

### ST199-1 · Polish adults, online social-media convenience sample, POL, n=585
Отчёты: R7606 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7606_1 · total (T1) | **depression** · PHQ-2 (depression items of PHQ-4) | spearman | **0.193** | **585** | 1 | Page 11, Table 4 | «Depression (PHQ-2) / 0.193 *** / 0.287 ***» |
| E2 | ADHOC_R7606_1 · total (T1) | **distress** · PHQ-4 total | spearman | **0.219** | **585** | 1 | Page 11, Table 4 | «Psychological distress (PHQ-4) / 0.219 *** / 0.254 ***» |
| E3 | ADHOC_R7606_1 · total (T1) | **loneliness** · UCLA-3 Loneliness Scale short form | spearman | **0.212** | **585** | 1 | Page 11, Table 4 | «Loneliness (UCLA-3) / 0.212 *** / 0.205 ***» |
| E4 | ADHOC_R7606_1 · total (T1) | **anxiety** · GAD-2 (anxiety items of PHQ-4) | spearman | **0.200** | **585** | 1 | Page 11, Table 4 | «Anxiety (GAD-2) / 0.200 *** / 0.192 ***» |
| E5 | ADHOC_R7606_1 · total (T1) | **problematic_social_media_use** · Bergen Social Media Addiction Scale (BSMAS) | spearman | **0.370** | **585** | 1 | Page 11, Table 4 | «Problematic social-media use (BSMAS) / 0.370 *** / 0.463 ***» |
| E6 | ADHOC_R7606_1 · total (T1) | **fomo** · Fear of Missing Out Scale (Przybylski et al., 2013) | spearman | **0.374** | **585** | 1 | Page 11, Table 4 | «FoMO / 0.374 *** / 0.388 ***» |
| E7 | ADHOC_R7606_1 · total (T1) | **wellbeing** · Satisfaction With Life Scale (SWLS) | spearman | **−0.175** | **585** | 1 | Page 11, Table 4 | «Life satisfaction (SWLS) / −0.175 *** / −0.263 ***» |

- E1: α ИИ 0.954, α коррелята 0.757; заметка: Poland column. Pearson robustness correlations in Supplementary Table S2 (not available).
- E2: α ИИ 0.954, α коррелята 0.831; заметка: Poland column.
- E3: α ИИ 0.954, α коррелята 0.837; заметка: Poland column.
- E4: α ИИ 0.954, α коррелята 0.801; заметка: Poland column.
- E5: α ИИ 0.954, α коррелята 0.827; заметка: Poland column.
- E6: α ИИ 0.954, α коррелята 0.868; заметка: Poland column.
- E7: α ИИ 0.954, α коррелята 0.884; заметка: Poland column.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.26, 0.25, 0.29, 0.39, 0.46 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 585** — Page 10, Table 3; Page 12, Figure 3 — «Spearman criterion-validity profile of the Doomchatting scale (DC-9) in Poland (N = 585)»
- **population: general_adults** — Page 4, 2.1.1 — «aged 18 to 79 years (M = 27.66, SD = 10.37), 51.5% women»
- **sampling: convenience** — Page 4, 2.1.1; Page 14 — «Invitations were circulated through private and public groups on Instagram, Facebook and WhatsApp.»
- **ai_system: general_chatbot** — Page 6, 2.3; Page 15 — «time spent interacting with AI chatbots on a typical day ... The items also refer to chatbots generically»

**Остальные поля:**
- country: POL — Page 4, 2.1.1 — «The Polish sample comprised 585 adults surveyed online between 4 and 21 March 2026»
- data_years: 2026 — Page 4, 2.1.1 — «surveyed online between 4 and 21 March 2026»
- design: validation study — Page 1, Title — «Development and Initial Validation of a Measure of Repetitive AI Chatbot Engagement»
- clinical_group: NA — NA — «NA»
- age_mean: 27.66 — Page 4, 2.1.1 — «aged 18 to 79 years (M = 27.66, SD = 10.37)»
- age_sd: 10.37 — Page 4, 2.1.1 — «aged 18 to 79 years (M = 27.66, SD = 10.37)»
- age_min: 18 — Page 4, 2.1.1 — «aged 18 to 79 years»
- age_max: 79 — Page 4, 2.1.1 — «aged 18 to 79 years»
- pct_female: 51.5 — Page 4, 2.1.1 — «51.5% women»
- mode: online — Page 4, 2.1.1 — «585 adults surveyed online»
- attention_checks: NR — Pages 4, 8 — «DC-9, DS-15, AICDS and BSMAS item responses were complete in both datasets.»
- pub_status: journal — Page 1 — «Eur. J. Investig. Health Psychol. Educ. 2026, 16, 188»
- language: English — Full text — «From Doomscrolling to Doomchatting: Development and Initial Validation of a Measure»
- funding_coi: No external funding; authors declare no conflicts of interest — Page 15 — «Funding: This research received no external funding. ... Conflicts of Interest: The authors declare no conflicts of interest.»
- notes: Participants also took part in the Polish DS-15 adaptation (Rogowska et al., 2026). This report is a secondary analysis of the same survey. Eligibility required social-media use, not chatbot use; 54.5% of respondents scored at the DC-9 floor.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited via social-media groups — Page 4, 2.1.1; Page 14 — «Both samples were non-probability convenience samples»
2. отклик: **unclear** — Response rate not reported for the Polish sample — Page 4, 2.1.1 — «Invitations were circulated through private and public groups on Instagram, Facebook and WhatsApp.»
3. валидная шкала зависимости от ИИ: **yes** — Exposure DC-9 is newly developed and validated in this report (EFA, EGA, CFA, invariance) — Page 10, Table 3 — «Doomchatting Scale (DC-9) Exploratory Structural, Reliability, and Distributional Characteristics.»
4. надёжность шкалы ИИ в выборке: **yes** — DC-9 raw alpha .954 in Poland — Page 10, 3.3 — «Internal consistency was high (raw alpha = 0.954/0.966; ordinal alpha = 0.978/0.980; omega = 0.979/0.980 for Poland/Ukraine)»
5. валидные шкалы коррелятов: **yes** — All extracted correlates measured with published instruments (PHQ-4/PHQ-2/GAD-2, UCLA-3, BSMAS, FoMO Scale, SWLS) — Page 6, 2.3 — «Problematic social-media use was measured with the six-item Bergen Social Media Addiction Scale (BSMAS; Andreassen et al., 2016)»
6. качество данных: **unclear** — No attention checks or careless-responding screening reported — Page 8 — «DC-9, DS-15, AICDS and BSMAS item responses were complete in both datasets.»

Правки:
- 

Проверено: да

### ST199-2 · Ukrainian adults, university networks (Lviv, Kryvyi Rih), UKR, n=325
Отчёты: R7606 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7606_1 · total (T1) | **depression** · PHQ-2 (depression items of PHQ-4) | spearman | **0.287** | **325** | 1 | Page 11, Table 4 | «Depression (PHQ-2) / 0.193 *** / 0.287 ***» |
| E2 | ADHOC_R7606_1 · total (T1) | **distress** · PHQ-4 total | spearman | **0.254** | **325** | 1 | Page 11, Table 4 | «Psychological distress (PHQ-4) / 0.219 *** / 0.254 ***» |
| E3 | ADHOC_R7606_1 · total (T1) | **loneliness** · UCLA-3 Loneliness Scale short form (Ukrainian ULS version) | spearman | **0.205** | **325** | 1 | Page 11, Table 4 | «Loneliness (UCLA-3) / 0.212 *** / 0.205 ***» |
| E4 | ADHOC_R7606_1 · total (T1) | **anxiety** · GAD-2 (anxiety items of PHQ-4) | spearman | **0.192** | **325** | 1 | Page 11, Table 4 | «Anxiety (GAD-2) / 0.200 *** / 0.192 ***» |
| E5 | ADHOC_R7606_1 · total (T1) | **problematic_social_media_use** · Bergen Social Media Addiction Scale (BSMAS), translated for… | spearman | **0.463** | **325** | 1 | Page 11, Table 4 | «Problematic social-media use (BSMAS) / 0.370 *** / 0.463 ***» |
| E6 | ADHOC_R7606_1 · total (T1) | **fomo** · Fear of Missing Out Scale (Przybylski et al., 2013), transl… | spearman | **0.388** | **325** | 1 | Page 11, Table 4 | «FoMO / 0.374 *** / 0.388 ***» |
| E7 | ADHOC_R7606_1 · total (T1) | **wellbeing** · Satisfaction With Life Scale (SWLS) | spearman | **−0.263** | **325** | 1 | Page 11, Table 4 | «Life satisfaction (SWLS) / −0.175 *** / −0.263 ***» |

- E1: α ИИ 0.966, α коррелята 0.748; заметка: Ukraine column. n taken from Figure 3 (N = 325). Pairwise n is not reported.
- E2: α ИИ 0.966, α коррелята 0.862; заметка: Ukraine column.
- E3: α ИИ 0.966, α коррелята 0.725; заметка: Ukraine column.
- E4: α ИИ 0.966, α коррелята 0.822; заметка: Ukraine column.
- E5: α ИИ 0.966, α коррелята 0.856; заметка: Ukraine column. The Ukrainian BSMAS was translated for this study and has no prior validation.
- E6: α ИИ 0.966, α коррелята 0.883; заметка: Ukraine column. The Ukrainian FoMO scale was translated for this study and has no prior validation.
- E7: α ИИ 0.966, α коррелята 0.897; заметка: Ukraine column.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.17, 0.21, 0.22, 0.37 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 325** — Page 10, Table 3; Page 12, Figure 3 — «Spearman criterion-validity profile of the Doomchatting scale (DC-9) in Poland (N = 585) and Ukraine (N = 325)»
- **population: general_adults** — Page 4, 2.1.2 — «Data were gathered in June 2026 through the networks of three universities ... Eligibility required an age of at least 18 years and current social-media use»
- **sampling: convenience** — Page 4, 2.1.2; Page 14 — «Both samples were non-probability convenience samples differing in demographic composition, recruitment settings and collection dates»
- **ai_system: general_chatbot** — Page 6, 2.3; Page 15 — «time spent interacting with AI chatbots on a typical day ... The items also refer to chatbots generically»

**Остальные поля:**
- country: UKR — Page 4, 2.1.2 — «The Ukrainian sample comprised 325 adults.»
- data_years: 2026 — Page 4, 2.1.2 — «Data were gathered in June 2026 through the networks of three universities»
- design: validation study — Page 1, Title — «Development and Initial Validation of a Measure of Repetitive AI Chatbot Engagement»
- clinical_group: NA — NA — «NA»
- age_mean: 23.30 — Page 4, 2.1.2 — «Age was available for 323 participants (M = 23.30, SD = 9.44; range 18–60 years)»
- age_sd: 9.44 — Page 4, 2.1.2 — «(M = 23.30, SD = 9.44; range 18–60 years)»
- age_min: 18 — Page 4, 2.1.2 — «range 18–60 years»
- age_max: 60 — Page 4, 2.1.2 — «range 18–60 years»
- pct_female: 70.4 — Page 4, 2.1.2 — «gender for 324, of whom 228 (70.4%) were women»
- mode: online — Page 4, 2.1.2 — «consent was recorded electronically on a preceding screen. Of 334 people who opened the questionnaire»
- attention_checks: NR — Page 4, 2.1.2 — «Of 334 people who opened the questionnaire, 8 declined, and 1 left the consent item blank, leaving 325 respondents.»
- pub_status: journal — Page 1 — «Eur. J. Investig. Health Psychol. Educ. 2026, 16, 188»
- language: English — Full text — «From Doomscrolling to Doomchatting: Development and Initial Validation of a Measure»
- funding_coi: No external funding; authors declare no conflicts of interest — Page 15 — «Funding: This research received no external funding. ... Conflicts of Interest: The authors declare no conflicts of interest.»
- notes: Recruited through the networks of three universities, so the sample is probably largely students (mean age 23.3), but the report describes it as adults with an age range of 18–60; coded general_adults. Data were collected in a wartime context. 40.9% of respondents scored at the DC-9 floor.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through university networks — Page 14 — «Both samples were non-probability convenience samples»
2. отклик: **unclear** — Number invited not reported; only 325 of 334 who opened the questionnaire consented (97%), which is not a response rate among those invited — Page 4, 2.1.2 — «Of 334 people who opened the questionnaire, 8 declined, and 1 left the consent item blank, leaving 325 respondents.»
3. валидная шкала зависимости от ИИ: **yes** — Exposure DC-9 is newly developed and validated in this report (EFA, EGA, CFA, invariance) — Page 10, Table 3 — «Doomchatting Scale (DC-9) Exploratory Structural, Reliability, and Distributional Characteristics.»
4. надёжность шкалы ИИ в выборке: **yes** — DC-9 raw alpha .966 in Ukraine — Page 10, 3.3 — «Internal consistency was high (raw alpha = 0.954/0.966; ordinal alpha = 0.978/0.980; omega = 0.979/0.980 for Poland/Ukraine)»
5. валидные шкалы коррелятов: **yes** — All extracted correlates measured with published instruments; however, the Ukrainian BSMAS and FoMO were translated for this study with no prior Ukrainian validation — Page 6, 2.3 — «No validated Ukrainian versions of the BSMAS, the FoMO scale, the DFS-5 or the ERQ-S were available at the time of data collection; these instruments were tran…»
6. качество данных: **unclear** — No attention checks or careless-responding screening reported; exclusions were for consent only — Page 4, 2.1.2 — «Of 334 people who opened the questionnaire, 8 declined, and 1 left the consent item blank, leaving 325 respondents.»

Правки:
- 

Проверено: да

---

## ST200 · Miqdadi 2026 · BMC Medical Education

Основной отчёт R7625: [текст](../../fulltext/text/R7625.txt) · [PDF](../../fulltext/pdf/R7625.pdf) — «Beyond academic utility: artificial intelligence attachment and dependency in relation to psychological distress among nursing students in Jordan: a cross-sect…» — [DOI](https://doi.org/10.1186/s12909-026-11045-5)
Не выписано ИИ: There are no other samples. The pilot sample (n=31) used to test the Arabic AIAS was not included in the main study and reports no correlations, so it was not extracted.
Расхождения в тексте: Text and Table 1 disagree in minor ways. Living with family is 91.3% in the text but 454 (91.4%) in Table 1. Always using AI for academic purposes is 35.0% in the text but 174 (35.1%) in Table 1. Correlations appear only in the text: AIAS–LLM-D12 r = .790, AIAS–PHQ-4 r = .337, LLM-D12–PHQ-4 r = .309. The '62% shared variance' in the Discussion matches .790². Table 2 gives df (2, 471) for continuous predictors, while Table 3 and the text give F(1, 472); this is not relevant to the extraction. The B coefficients in the Abstract and Table 4 are adjusted multivariable estimates and were not extracted. There are no figures with coefficients.
Заметка ИИ: One sample with two eligible effects (LLM-D12 total and AIAS total, each with PHQ-4 total distress). No subscale-level correlations are reported. The only supplement mentioned is the STROBE checklist (supplementary file 1).

### ST200-1 · Nursing students, five universities, Jordan, n=497
Отчёты: R7625 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | LLMD12 · total (T4) | **distress** · PHQ-4 total (psychological distress) | pearson | **.309** | **497** | 1 | Page 6, Correlation among study outcomes | «AI dependency also showed a moderate positive correlation with psychological distress (r = .309, p < .001)» |
| E2 | AIAS · total (T3) | **distress** · PHQ-4 total (psychological distress) | pearson | **.337** | **497** | 1 | Page 6, Correlation among study outcomes | «AI attachment was moderately correlated with psychological distress (r = .337, p < .001)» |

- E1: α ИИ 0.928, α коррелята 0.839; заметка: Value reported in the text only; there is no correlation table.
- E2: α ИИ 0.934, α коррелята 0.839; заметка: Value reported in the text only. The AIAS total includes the Normative Regard items (15 items, three dimensions); subscale correlations are not reported.

**Ключевые поля выборки:**
- **n_analysed: 497** — Page 6, Descriptive statistics — «Twenty-four responses were excluded due to ineligibility, leaving a final sample of 497 participants for analysis.»
- **population: university_students** — Page 3, Study setting and population — «The students were eligible if they were: [1] being an undergraduate nursing student»
- **sampling: convenience** — Page 3, Sampling and sample size — «Participants were recruited through convenience sampling.»
- **ai_system: ai_unspecified** — Page 3-4, eligibility and Instruments — «reporting the usage of AI-based applications at least once in the past 6 months ... please indicate how frequently you use AI tools for each of the following purposes»

**Остальные поля:**
- country: JOR — Page 3, Study setting and population — «nursing students recruited as proportionally as possible from five governmental and private universities in Jordan»
- data_years: 2026 — Page 3, Study design — «The study was conducted between February and July 2026.»
- design: cross-sectional — Page 3, Study design — «The current study used an analytic cross-sectional design»
- clinical_group: NA — NA — «NA»
- age_mean: 21 — Page 6; Table 1 — «the mean age of the participants was 21 (SD = 3.372) years»
- age_sd: 3.372 — Page 6; Table 1 — «the mean age of the participants was 21 (SD = 3.372) years»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 63.6 — Table 1, page 7 — «Female 316 (63.6)»
- mode: online — Page 5, Data collection — «Data were collected using an online questionnaire administered through Google Forms in Arabic.»
- attention_checks: NR — Page 5, Data collection; Data analysis — «The electronic form allowed for one response per participant to prevent duplicated responses, with all items set as mandatory. ... Data quality was checked for…»
- pub_status: journal — Page 1 — «RESEARCH | Article in Press ... BMC Medical Education»
- language: English — Full text — «Beyond academic utility: artificial intelligence attachment and dependency in relation to psychological distress among nursing students in Jordan»
- funding_coi: No specific funding; authors declare no competing interests — Page 14, Funding; Competing interests — «This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors. ... The authors declare no competing int…»
- notes: Zero-order correlations appear only in the Results text (no correlation matrix, and no supplement with correlations was provided). AIAS (Kasturiratna & Hartanto): per R1, extract total, Emotional Closeness and Social Substitution only, not Normative Regard. Only the AIAS total correlation is reported, and that total includes the Normative Regard items. AIAS subscale, LLM-D12 subscale and PHQ-4 depression/anxiety subscale correlations are not reported. The authors translated the AIAS into Arabic (CVI, pilot n=31, alpha .84); the Arabic LLM-D12 is a published validation. The AI system is unspec…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Online convenience sampling through WhatsApp groups and university channels — Page 3, Sampling; Page 5, Data collection — «Participants were recruited through convenience sampling.»
2. отклик: **yes** — Reported response rate of 80% (521/653 invited). The denominator is the number of eligible students reached through the channels. — Page 6, Descriptive statistics — «Of the 653 students invited to participate–representing the total number of eligible students reached across the designated university channels–521 responded (…»
3. валидная шкала зависимости от ИИ: **yes** — LLM-D12 has a published development study and a published Arabic validation. The AIAS has a published development and validation study (Arabic version translated with CVI and a pilot). — Page 4, Instruments — «a validated Arabic version was utilized, which was previously developed and psychometrically tested, exhibiting high reliability in the original study (Cronbac…»
4. надёжность шкалы ИИ в выборке: **yes** — In this sample, alpha is .928 for the LLM-D12 total (subscales .917/.870) and .934 for the AIAS — Page 4, Instruments — «the LLM-D12 scale demonstrated excellent internal consistency in the current study, with a Cronbach’s alpha of 0.928 (0.917 for the instrumental subscale and 0…»
5. валидные шкалы коррелятов: **yes** — The only correlate is the PHQ-4, a published instrument validated in Arabic — Page 4, Instruments — «Patient Health Questionnaire-4 (PHQ-4) was used as a screening measure of psychological distress [20]. ... has been translated and validated in Arabic-speaking…»
6. качество данных: **unclear** — Duplicate prevention plus a general check for completeness, outliers and 'consistency'. There are no attention checks and no explicit rule for careless or invalid responses. — Page 5, Data analysis — «Data quality was checked for completeness, missing values, outliers and consistency before analysis. No missing or incomplete responses were identified.»

Правки:
- 

Проверено: да

---

## ST201 · Plariza 2026 · International Journal of Research on Multidisciplinary Studies

Основной отчёт R7745: [текст](../../fulltext/text/R7745.txt) · [PDF](../../fulltext/pdf/R7745.pdf) — «AI Literacy in Writing and English Writing Self-Efficacy as Predictors of Generative AI Dependency Among Senior High School Students» — [DOI](https://doi.org/10.67903/ijroms0647)
Расхождения в тексте: Abstract, text and Table 2 agree on r = −.219 for writing self-efficacy and r = .129 for AI literacy. The research-question headings in the Results do not match the numbered RQs on p. 2 (e.g., Table 4 sits under 'Research Question 4' but answers RQs 6–7). Table 3 regression betas (.310, −.370) are larger in magnitude than the zero-order correlations, which suggests suppression; only the zero-order r was extracted. The publication dates (received October 2026, published December 2026) and the volume dates should be checked. Data collection years are not reported.
Заметка ИИ: One eligible effect: GAIDS total × English Writing Self-Efficacy total. AI literacy in writing is outside the construct dictionary and was not extracted. Dimension-level results appear only as multivariable regression betas (Table 4) and were not extracted.

### ST201-1 · Barayong National High School SHS students, Philippines, n=319
Отчёты: R7745 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **self_efficacy** · English Writing Self-Efficacy measure (20 items; total) | pearson | **−.219** | **319** | 1 | p. 6, Table 2 | «2. English Writing Self-Efficacy / −.219 / [−.321, −.111] / < .001» |

- E1: α ИИ .887, α коррелята .961; заметка: Domain-specific (writing) academic self-efficacy coded as self_efficacy. Reported 95% CI [−.321, −.111]. The paper reports no subscale-level correlations.

**Ключевые поля выборки:**
- **n_analysed: 319** — p. 4, Research Participants; Table 4 df — «The participants were 319 Senior High School students of Barayong National High School»
- **population: adolescents** — p. 4, Research Participants; p. 5 — «319 Senior High School students ... consisting of 159 Grade 11 students and 160 Grade 12 students ... because the participants were Senior High School students and included minors»
- **sampling: NR** — p. 5, Data Gathering Procedure — «eligible students were identified based on prior experience using GenAI for English writing and were selected within the grade-level strata»
- **ai_system: general_chatbot** — p. 4, Research Participants — «have prior experience using generative AI for English writing tasks»

**Остальные поля:**
- country: PHL — p. 4, Research Locale — «Barayong National High School-Senior High School in Magsaysay, Davao del Sur, Philippines»
- data_years: NR — NA — «NR»
- design: cross-sectional — p. 4, Research Design — «The study employed a quantitative, cross-sectional correlational-predictive design.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NA — «NR»
- age_sd: NR — NA — «NR»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: NR — NA — «NR»
- mode: NR — p. 5, Data Gathering Procedure — «the questionnaire was administered only to students who satisfied the eligibility and consent/assent requirements»
- attention_checks: NR — NA — «NR»
- pub_status: journal — p. 1, header — «International Journal of Research on Multidisciplinary Studies ... Volume 1, Issue 11, pp. 12-21, December 2026»
- language: English — full text — «AI Literacy in Writing and English Writing Self-Efficacy as Predictors of Generative AI Dependency Among Senior High School Students»
- funding_coi: NR (no funding or conflict-of-interest statement) — NA — «NR»
- notes: Grade 11 and 12 students from one school; the text says the sample 'included minors', so some participants may be 18 or older. No age data are reported, so the population code 'adolescents' needs checking. GenAI is described generically as 'generative AI' with no named platform ('It did not evaluate a particular GenAI platform'). I coded ai_system as general_chatbot because the AI is unspecified generative AI used for writing; task_assistant is an alternative. The GenAI dependency measure was 'contextualized for Senior High School English-writing use'. Only total-score correlations are report…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Single school; eligible students were 'selected within the grade-level strata', but the selection method (random or not) is not described. — p. 5, Data Gathering Procedure — «eligible students were identified based on prior experience using GenAI for English writing and were selected within the grade-level strata»
2. отклик: **unclear** — No response rate and no information on non-responders. — NA — «NR»
3. валидная шкала зависимости от ИИ: **yes** — 11-item measure with the GAIDS dimensions, citing Goh et al. (2025) scale development and validation; contextualized for writing and reviewed by experts. — p. 2; p. 4, Research Instrument; References — «The 11-item Generative AI Dependency measure assessed Cognitive Preoccupation (persistent influence and urges)»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .887 reported for this sample. — p. 5, Research Instrument — «Withdrawal (restlessness, distraction, disconnection, or irritability when AI is unavailable); internal consistency was good (α = .887).»
5. валидные шкалы коррелятов: **yes** — Writing self-efficacy measure is described as an 'established measure' (20 items; Linguistic, Self-Regulatory, Performance). Its source is not cited in the text; Teng et al. (2018), the likely source, appears only in th… — p. 4, Research Instrument; p. 10, References — «The questionnaire combined three established measures that were contextualized for Senior High School English-writing use and reviewed by subject-content exper…»
6. качество данных: **unclear** — No attention checks, careless-responding screening or rule for invalid responses are reported. — NA — «NR»

Правки:
- 

Проверено: да

---

## ST202 · Qu 2026 · Behavioral Sciences

Основной отчёт R7768: [текст](../../fulltext/text/R7768.txt) · [PDF](../../fulltext/pdf/R7768.pdf) — «Learning and Avoidance Motivation in Academic AI Dependency: The Roles of Academic Self-Efficacy and Responsibility Attribution in the I-PACE Framework» — [DOI](https://doi.org/10.3390/bs16122269)
Расхождения в тексте: 1. Item count: the job instrument list gives ZHANG5 as a 5-item scale. The report says the S. Zhang et al. (2024) scale "consists of six items" (p. 8), and Table 3 lists AAD1–AAD6. The reviewer should check that the family assignment is correct. 2. Correlations: the values in the text (pp. 8–9) match Table 2. 3. Not extracted, by rule: HTMT ratios (Table 4), PLS-SEM paths (Table 5, Figure 2), and indirect and conditional effects (Tables 6–8). Figure 3 shows simple slopes as a plot only. No Fornell–Larcker latent correlation matrix is reported. 4. Minor issue in a table not used for extraction: in Table 7, ALM → ASE → AAD has p = 0.051, but its CI (0.002~0.057) excludes zero, and the text calls it significant.
Заметка ИИ: There is one sample and one eligible effect: academic AI dependency with academic self-efficacy, r = −0.325, n = 815. The other study variables (learning motivation, avoidance learning motivation, academic AI use, responsibility attribution) match no key in the construct dictionary and were not extracted.

### ST202-1 · Chinese university students (Tianjin Normal University and Shaoxing University), Credamo online survey, n = 815
Отчёты: R7768 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ZHANG5 · total (T4) | **self_efficacy** · Short General Academic Self-Efficacy scale (GASE; Nielsen e… | pearson | **−0.325** | **815** | 1 | Page 9, Table 2 (row 5. AAD, column 4) | «5. AAD / −0.373 ** / 0.494 ** / 0.538 ** / −0.325 ** / -» |

- E1: α ИИ 0.824, α коррелята 0.783; заметка: Same value is given in the text on page 8 (r = −0.325, p < 0.01). The report describes the AI-dependency scale as six items, while the job instrument list says five items.

**Ключевые поля выборки:**
- **n_analysed: 815** — Page 6, 3.1-3.2 — «A total of 815 valid responses from Tianjin Normal University and Shaoxing University were retained for analysis. The final dataset contained no missing values»
- **population: university_students** — Page 6, 3.1 Study Procedures — «Eligible participants were undergraduate or postgraduate students that were currently enrolled at a university and had prior experience using AI.»
- **sampling: convenience** — Page 6, 3.1 Study Procedures — «the authors conducted an online survey and collected data through convenience sampling via Credamo in October 2025»
- **ai_system: ai_unspecified** — Page 6, 3.1; Page 7, 3.3.3; Page 8, 3.3.5 — «had prior experience using AI ... use AI tools to complete various academic tasks ... 'I have tried to cut down on the use of ChatGPT without success'»

**Остальные поля:**
- country: CHN — Page 6, 3.1 Study Procedures — «A total of 815 valid responses from Tianjin Normal University and Shaoxing University were retained for analysis.»
- data_years: 2025 — Page 6, 3.1 Study Procedures — «collected data through convenience sampling via Credamo in October 2025»
- design: cross-sectional — Page 18, 5.8 Limitations — «First, we used a cross-sectional design, so causal relationships among the variables cannot be determined»
- clinical_group: NA — NA — «NA»
- age_mean: 20.94 — Page 6, 3.2 Participants — «The mean age of the 815 participants was 20.94 years, with age ranging from 18 to 33 years.»
- age_sd: NR — Page 6, 3.2 Participants — «The mean age of the 815 participants was 20.94 years»
- age_min: 18 — Page 6, 3.2 Participants — «with age ranging from 18 to 33 years»
- age_max: 33 — Page 6, 3.2 Participants — «with age ranging from 18 to 33 years»
- pct_female: 68.0 — Page 6, 3.2 Participants; Page 7, Table 1 — «The gender distribution was 261 males (32%) and 554 females (68%).»
- mode: online — Page 6, 3.1 Study Procedures — «the authors conducted an online survey and collected data through convenience sampling via Credamo»
- attention_checks: yes — Page 6, 3.1 Study Procedures — «Participants who failed the attention checks or submitted otherwise invalid responses were excluded. Invalid responses included those completed in an unusually…»
- pub_status: journal — Page 1 — «Behav. Sci. 2026, 16, 2269»
- language: English — Page 1 — «Learning and Avoidance Motivation in Academic AI Dependency: The Roles of Academic Self-Efficacy and Responsibility Attribution in the I-PACE Framework»
- funding_coi: Funded by the National Social Science Fund of China [21CSH050]; authors declare no conflicts of interest. — Page 19, Funding; Conflicts of Interest — «This work was funded by the National Social Science Fund of China [21CSH050]. ... The authors have no conflicts of interest to declare.»
- notes: AI system coded ai_unspecified: participants were required to have experience 'using AI' and the use scale asks about 'AI tools'. The example dependency items name ChatGPT, so a reviewer may prefer general_chatbot. The 815 respondents came from two universities but were recruited and analysed together as one sample. 87.3% is the share of collected responses that were valid, not a response rate. The only extractable correlate is academic self-efficacy. Learning motivation, avoidance learning motivation, academic AI use and responsibility attribution do not match any key in the construct dictio…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sampling through the Credamo online platform. — Page 6, 3.1 Study Procedures — «collected data through convenience sampling via Credamo in October 2025»
2. отклик: **unclear** — No response rate is reported. The 87.3% figure is the share of collected responses that were valid (data screening), not participation among those invited. — Page 6, 3.1 Study Procedures — «the retained responses accounted for 87.3% of all responses collected»
3. валидная шкала зависимости от ИИ: **yes** — The scale is adopted from a published source, S. Zhang et al. (2024). This report also gives measurement-model evidence for it (loadings, CR = 0.873, AVE = 0.537). — Page 8, 3.3.5; Page 10, Table 3 — «The measurements for academic AI dependency in the research were adopted from S. Zhang et al. (2024). The scale consists of six items»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.824 in this sample. — Page 8, 3.3.5 — «The scale showed acceptable internal consistency (Cronbach’s α = 0.824).»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (academic self-efficacy) was measured with the published short General Academic Self-Efficacy scale (Nielsen et al., 2018). — Page 7, 3.3.4 — «Academic self-efficacy was measured using four items from the short General Academic Self-Efficacy scale developed by Nielsen et al. (2018).»
6. качество данных: **yes** — Attention checks were used, plus exclusion of responses with unusual completion times or patterned responding. — Page 6, 3.1 Study Procedures — «Participants who failed the attention checks or submitted otherwise invalid responses were excluded.»

Правки:
- 

Проверено: да

---

## ST203 · Rahmi 2026 · Beta Jurnal Tadris Matematika

Основной отчёт R7781: [текст](../../fulltext/text/R7781.txt) · [PDF](../../fulltext/pdf/R7781.pdf) — «Examining the effect of academic AI-anxiety on mathematics students’ dependence on generative AI tools» — [DOI](https://doi.org/10.20414/betajtm.v19i2.807)
Расхождения в тексте: 1) Both scales have only 6 items (Table 2: P1-P6 for X, P7-P12 for Y), but the Methods describe four dimensions for each scale. No subscale scores or subscale correlations are reported. 2) The dimensions of academic AI-anxiety differ between sections: the Theoretical review gives evaluation, future competence and ethical-social anxiety, while the Methods give cognitive, affective, technological efficacy and institutional/regulatory. The AI-dependence indicators in the Theoretical review (loss of control, withdrawal, decline in independent learning) also differ from the Methods dimensions. 3) The text says a Reflect and Square Root transformation was applied because the data were not normal (Tables 4-5), but the regression constants (Y = 7.905 + 0.523X) reproduce the raw-score means in Table 1. So the reported r/R = 0.501 seems to come from untransformed data. 4) The Discussion reports p…
Заметка ИИ: There is one eligible effect: AI dependence (total) with academic AI-anxiety, r = 0.501, n = 65. Both measures are study-specific and have alpha below .70. Age, sex and data-collection year are not reported.

### ST203-1 · Mathematics Education (Tadris Matematika) students, UIN K.H. Abdurrahman Wahid Pekalongan, Indonesia, n=65
Отчёты: R7781 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7781_1 · total (T4) | **ai_anxiety** · Academic AI-Anxiety (X), 6 items (P1-P6) adapted from a tec… | pearson | **0.501** | **65** | 1 | Discussion, p. 10 (also Table 7, p. 9: R = 0.501) | «The correlation coefficient indicated a moderate, positive relationship between the two variables (𝑟= 0.501, 𝑝< 0.05)» |

- E1: α ИИ 0.665, α коррелята 0.603; заметка: Table 7 gives R = 0.501 from the simple bivariate regression, and the text reports r = 0.501. This matches t(63) = 4.595 and b = 0.523, so it appears to be a raw-score Pearson r, although a transformation is mentioned for the normality check.

**Ключевые поля выборки:**
- **n_analysed: 65** — Methods, p. 6; Table 1, p. 7 — «80 responses were initially received; after data cleaning and screening ... 65 valid responses were retained for analysis in SPSS.»
- **population: university_students** — Methods, p. 5 — «The unit of analysis was active Mathematics Education (Tadris Matematika) students, and the sample comprised 65 students.»
- **sampling: convenience** — Methods, p. 6 — «Respondents were selected through purposive sampling; a total of 65 Mathematics Education students ... The questionnaire link was distributed directly to active Mathematics Education students through class WhatsApp groups»
- **ai_system: general_chatbot** — Methods, p. 5 — «the widespread use of generative AI (e.g., ChatGPT, Gemini, Claude) facilitates academic tasks»

**Остальные поля:**
- country: IDN — Page 1, affiliation; Page 11, Conclusion — «has received little specific attention in the context of higher education in Indonesia»
- data_years: NR — Methods, p. 6 — «NR»
- design: cross-sectional — Methods, p. 5 — «This study employed a quantitative design with a bivariate associative-causal approach.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: NR — NR — «NR»
- mode: online — Methods, p. 6 — «a survey using a closed-ended questionnaire distributed digitally via Google Forms»
- attention_checks: yes — Methods, p. 6 — «after data cleaning and screening for completeness and the inclusion criteria (active engagement and experience with generative AI tools), 65 valid responses w…»
- pub_status: journal — Page 1, header — «Beta: Jurnal Tadris Matematika, 19(2) 2026: 89-102»
- language: English (abstract also in Indonesian) — Page 1 — «Abstract The rapid development of generative artificial intelligence (GenAI) in higher education has made academic tasks easier to complete»
- funding_coi: NR (no funding or conflict-of-interest statement; acknowledgment only) — Acknowledgment, p. 12 — «The authors express their gratitude to all those who supported this research.»
- notes: The screening was for completeness and eligibility only; no attention-check items were used. Both scales have 6 items and are study-specific (adapted or adopted from unnamed sources).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive sampling with recruitment through class WhatsApp groups in one study programme. — Methods, p. 6 — «Respondents were selected through purposive sampling ... distributed directly to active Mathematics Education students through class WhatsApp groups»
2. отклик: **unclear** — 80 responses were received but the number invited is not reported, so the response rate cannot be computed. — Methods, p. 6 — «80 responses were initially received; after data cleaning and screening ... 65 valid responses were retained»
3. валидная шкала зависимости от ИИ: **unclear** — The items were said to be 'adopted from a validated digital media dependence instrument', but that instrument is not named or cited. The only psychometric evidence is item-total correlations and alpha in this sample. — Methods, p. 6; Table 2, p. 8 — «items for dependence on generative AI (Y) were adopted from a validated digital media dependence instrument»
4. надёжность шкалы ИИ в выборке: **no** — Cronbach's alpha = 0.665 (< .70). — Table 3, p. 8 — «Generative AI Tools (Y) Dependencies 0.665 Reliable»
5. валидные шкалы коррелятов: **no** — Academic AI-anxiety was measured with 6 items adapted from an unnamed technology anxiety scale (study-specific). — Methods, p. 6 — «Items for academic AI-anxiety (X) were adapted from a relevant technology anxiety scale»
6. качество данных: **yes** — The report states a screening rule (completeness and inclusion criteria), with 15 of 80 responses removed. This was not an attention or careless-responding check, so the reviewer should confirm the rating. — Methods, p. 6 — «after data cleaning and screening for completeness and the inclusion criteria ... 65 valid responses were retained»

Правки:
- rob_6 = unclear # p.6 states completeness and eligibility screening only; no attention checks or careless-response rules
- attention_checks = NR # no attention checks or invalid-response rules reported

Проверено: да

