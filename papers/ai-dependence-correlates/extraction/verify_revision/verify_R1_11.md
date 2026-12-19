# Проверка выписывания — файл 11 из 11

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

## ST224 · Habiba 2025 · Journal of Academic Research for Humanities

Основной отчёт R8226: [текст](../../fulltext/text/R8226.txt) · [PDF](../../fulltext/pdf/R8226.pdf) — «Academic Self-Efficacy, Academic Stress, and AI Dependency: A Predictive Model for Undergraduate Thesis Students» — [DOI](https://doi.org/10.67244/jar.bwo-researches.v5i4.a580)
Расхождения в тексте: (1) Table 3 is badly garbled. Most cells have lost their decimal points or digits ('03', '2**', '23*', '3**', '5**', '0**'), and no signs are printed. The text says academic stress correlates significantly NEGATIVELY with AI dependency. Yet all three PAS subscales correlate positively with DAI (.14, .18, 18), and the total is the sum of these subscales, so the negative total is implausible. In the regression, all three subscale Bs are negative. (2) The abstract says AI use was measured with 'a modified version of the Technology Acceptance Model TAM Questionnaire (AITU-5) by Oluwanife-Falebita (2024)', while Methods says the DAI by Morales-García et al. (2024) was used. The reference list cites a Morales-García et al. (2024) AIAS-4 attitude paper, not a DAI paper. (3) Methods reports DAI α and ω = .87, but Table 2 gives α = .68 for this sample. The .87 is probably the value from the sour…
Заметка ИИ: One cross-sectional sample (N = 120). Only the DAI total is used. The eligible correlates are academic self-efficacy (self_efficacy) and academic stress (total and three subscales). The correlation with age is not extracted. Because the correlation matrix is garbled, the reviewer should confirm all coefficients with the authors or treat them with caution.

### ST224-1 · Undergraduate thesis students, Gujranwala, Pakistan (n=120)
Отчёты: R8226 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · General Academic Self-Efficacy Scale (GASE-5) | pearson | **2** | **120** | 1 | Page 6, Table 3 | «AI Dependency / 05 / 2** / 23* / .14 / .18 / 18 / -» |
| E2 | DAI · total (T4) | **self_efficacy** · General Academic Self-Efficacy Scale (GASE-5) | beta_single_predictor | **.31** | **120** | 1 | Pages 6-7, Table 4, Step 1 | «Step 1 ... Academic self-efficacy .25 .07 .31 .000 .12, .39; R² .10**» |
| E3 | DAI · total (T4) | **academic_stress** · Perception of Academic Stress Scale (PAS-18) total | pearson | **23** | **120** | 1 | Page 6, Table 3 | «AI Dependency / 05 / 2** / 23* / .14 / .18 / 18 / -» |
| E4 | DAI · total (T4) | **academic_stress** · PAS-18 Academic Expectations subscale | pearson | **.14** | **120** | 1 | Page 6, Table 3 | «AI Dependency / 05 / 2** / 23* / .14 / .18 / 18 / -» |
| E5 | DAI · total (T4) | **academic_stress** · PAS-18 Workload and Examination subscale | pearson | **.18** | **120** | 1 | Page 6, Table 3 | «AI Dependency / 05 / 2** / 23* / .14 / .18 / 18 / -» |
| E6 | DAI · total (T4) | **academic_stress** · PAS-18 Academic Self-Perception subscale | pearson | **18** | **120** | 1 | Page 6, Table 3 | «AI Dependency / 05 / 2** / 23* / .14 / .18 / 18 / -» |

- E1: α ИИ .68, α коррелята .70; заметка: The printed cell is garbled ('2**', so the decimal and a digit are missing). The text says the correlation is significant and positive. The step-1 regression (single predictor) gives β = .31 and R² = .10, which suggests r ≈ .31–.32. Verify the value before use.
- E2: α ИИ .68, α коррелята .70; для пересчёта: B 95% CI .12, .39; заметка: Standardised β with self-efficacy as the only predictor in step 1. In the source the β cell is split across the page break ('.3' then '1'). Use this as a substitute if the garbled Pearson value cannot be resolved.
- E3: α ИИ .68, α коррелята .71; заметка: Printed as '23*' with no decimal and no sign. The text says it is a significant NEGATIVE association, which suggests -.23. This conflicts with the positive correlations of all three subscales with DAI. Verify the value.
- E4: α ИИ .68, α коррелята .69; заметка: Subscale of the academic stress total. The text says it is non-significant.
- E5: α ИИ .68, α коррелята .68; заметка: Subscale of the academic stress total. The text says it is non-significant.
- E6: **направление: as named (the report does not say how this subscale is scored; it is described as measuring students' confidence)**; α ИИ .68, α коррелята .69; заметка: Printed as '18' with no decimal point (probably .18). The text says it is non-significant. Check the scoring direction against Bedewy & Gabriel (2015).

**⚠ Проверка скриптом (обратите внимание):**
- E1, E3, E6: |r| > 1
- E2: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей
- E2: не корреляция, а пересчёт: проверьте, что β с одним предиктором или что группы сравнения верны
- в независимом проходе были ещё числа: 0.30, 2.00, 18.00, 23.00 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 120** — Page 6, Table 3 — «Intercorrelations for Study Variables (N = 120)»
- **population: university_students** — Page 4, Sample and Sampling Strategy — «The research acquired a sample of 120 undergraduate theses students, including boys (n = 49) and girls (n = 71)»
- **sampling: convenience** — Page 1, Abstract; Page 4 — «Purposive convenience sampling was used to select 120 individuals, ages 21-24 (22.08 (.98)).»
- **ai_system: ai_unspecified** — Page 1, Abstract — «The increasing use of artificial intelligence (AI) tools in higher education has raised concerns about students' growing dependency on AI, particularly during academically demanding tasks such as undergraduate thesis writing.»

**Остальные поля:**
- country: PAK — Page 4, Sample and Sampling Strategy — «Punjab University Gujranwala Campus and Gift University Gujranwala) in Gujranwala, Pakistan.»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 4, Research Design — «The quantitative investigation used a cross-sectional correlational research method»
- clinical_group: NA — NA — «NA»
- age_mean: 22.08 — Page 5, Table 1 — «Age 22.08 .98»
- age_sd: 0.98 — Page 5, Table 1 — «Age 22.08 .98»
- age_min: 21 — Page 1, Abstract — «120 individuals, ages 21-24 (22.08 (.98))»
- age_max: 24 — Page 1, Abstract — «120 individuals, ages 21-24 (22.08 (.98))»
- pct_female: 59.2 — Page 5, Table 1 — «Girls 71 59.2»
- mode: NR — Page 5, Procedure — «The time to complete questionnaires was 10-15 minutes approximately.»
- attention_checks: NR — NA — «NR»
- pub_status: journal — Page 1, header — «Journal of Academic Research for Humanities JARH, 5(4) Oct-Dec 2025»
- language: English — Full text — «ACADEMIC SELF-EFFICACY, ACADEMIC STRESS, AND AI DEPENDENCY: A PREDICTIVE MODEL FOR UNDERGRADUATE THESIS STUDENTS»
- funding_coi: NR (no funding or conflict-of-interest statement) — NA — «NR»
- notes: The sample came from 4 institutions (2 government colleges, the Punjab University Gujranwala campus and Gift University), all analysed together. Married students and students in online programmes or part-time work were excluded. The Table 3 correlation matrix is badly garbled; see consistency_notes.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive/convenience sampling from four colleges/universities. — Page 1, Abstract; Page 4 — «Purposive convenience sampling was used to select 120 individuals»
2. отклик: **unclear** — No response rate reported. — NA — «NR»
3. валидная шкала зависимости от ИИ: **yes** — DAI attributed to the published Morales-García et al. (2024) scale. Caveat: the reference list cites an AIAS-4 paper by these authors, and the abstract names a different instrument (modified TAM AITU-5). — Page 5, Dependence on AI — «The dependence on AI (DAI) by Morales-Garcia et al. (2024) is used»
4. надёжность шкалы ИИ в выборке: **no** — Table 2 reports alpha = .68 in this sample. The .87 in Methods appears to be the value from the source study. — Page 6, Table 2 and text — «The Cronbach's alpha for AI Dependency is .68, which is very close to the satisfactory reliability range of .70.»
5. валидные шкалы коррелятов: **yes** — GASE (Nielsen et al., 2018) and PAS (Bedewy & Gabriel, 2015) are published instruments. — Page 5, Instruments — «The General Academic Self-Efficacy scale (GASE: Nielsen et al., 2018)... BeDewy and Gabriel (2015) used an 18-item scale»
6. качество данных: **unclear** — No screening for careless or invalid responses is reported. — NA — «NR»

Правки:
- E1.value = .32 # recovered from unclipped R8226.pdf Table 3 vector span (p.6)
- E1.quote = AI Dependency / -.05 / .32** / -.23* / -.14 / -.18 / -.18 / -
- E2 удалить # Step-1 single-predictor beta no longer needed once observed Pearson r=.32 is recovered from unclipped R8226.pdf Table 3 (p.6)
- E3.value = -.23 # recovered from unclipped R8226.pdf Table 3 vector span (p.6)
- E3.quote = AI Dependency / -.05 / .32** / -.23* / -.14 / -.18 / -.18 / -
- E4.value = -.14 # minus sign verified in unclipped R8226.pdf Table 3 vector span (p.6)
- E4.quote = AI Dependency / -.05 / .32** / -.23* / -.14 / -.18 / -.18 / -
- E5.value = -.18 # recovered from unclipped R8226.pdf Table 3 vector span (p.6)
- E5.quote = AI Dependency / -.05 / .32** / -.23* / -.14 / -.18 / -.18 / -
- E6.value = -.18 # minus sign verified in unclipped R8226.pdf Table 3 vector span (p.6); PAS scoring direction aligned (+0.76 with total PAS, not reversed)
- E6.quote = AI Dependency / -.05 / .32** / -.23* / -.14 / -.18 / -.18 / -

Проверено: да

---

## ST225 · Kasturiratna 2025 · Computers in Human Behavior Reports

Основной отчёт R8240: [текст](../../fulltext/text/R8240.txt) · [PDF](../../fulltext/pdf/R8240.pdf) — «Attachment to artificial intelligence: Development of the AI Attachment Scale, construct validation, and the psychological mechanisms of Human–AI attachment» — [DOI](https://doi.org/10.1016/j.chbr.2025.100912)
Не выписано ИИ: Study 1 (6 undergraduate content-validity judges): item sorting only, no correlates. Study 2 (pilot n=62; Singapore 30 via convenience, US 32 via Prolific): item descriptives only, no correlates. Study 3 (Singapore university n=339; US Prolific n=302): EFA and invariance only, no correlates with any dictionary construct.
Лонгитюд (для описания): NA. The only repeated measure is Study 4's one-week test-retest (n=234 at T2). Only the AI Attachment Scale was given at T2 (total r = .89; ICC = .89), so there are no cross-lagged or cross-occasion correlate associations.
Расхождения в тексте: Study 4: the text gives latent correlations with the Big Five only as absolute values in the Fornell–Larcker comparison (|r| = .05, .06, .04, .04, .05; "rs≤.|08|"). Fig. 3 shows standardised covariances only in a figure. Following D4, I extracted the observed Supplement 7 correlations instead. Study 5: latent correlations between the total factor and the correlates are given in the text (life satisfaction .14, positive affect .34, social anxiety .15, attachment anxiety .25). Loneliness, self-esteem and attachment avoidance appear only in Fig. 4 (figure, not extracted). The observed Supplement 10 values were extracted instead. Text vs Table 4 mismatches in pairs I did not extract: romantic AI companion with NR, text p<.001 vs table .002; need for closure with EC, text p=.022 vs table .021. The Abstract and Conclusion say people higher in loneliness are more likely to turn to AI, but the …
Заметка ИИ: I extracted two samples: Study 4 (Singapore students, n=255) and Study 5 (US Prolific adults, n=301). Normative Regard was not extracted, as the job instructs. The supplement values come from Supplements 7 and 10 (ResearchBox #4639) supplied with the job text. Percent female is in Supplements 6 and 9, which were not provided.

### ST225-1 · Study 4: Singapore university subject pool, n=255
Отчёты: R8240 (main); Supplement 7 (ResearchBox #4639)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIAS · total (T3) | **agreeableness** · BFI-2-S Agreeableness | pearson | **-.01** | **255** | 1 | Supplement 7, row 4, col 1 | «4. Agreeableness -.01 .03 -.01 —» |
| E2 | AIAS · total (T3) | **conscientiousness** · BFI-2-S Conscientiousness | pearson | **.03** | **255** | 1 | Supplement 7, row 5, col 1 | «5. Conscientiousness .03 .12 .11 .20 —» |
| E3 | AIAS · total (T3) | **extraversion** · BFI-2-S Extraversion | pearson | **-.03** | **255** | 1 | Supplement 7, row 6, col 1 | «6. Extraversion -.03 .02 .11 -.00 .25 —» |
| E4 | AIAS · total (T3) | **neuroticism** · BFI-2-S Neuroticism | pearson | **.07** | **255** | 1 | Supplement 7, row 7, col 1 | «7. Neuroticism .07 -.01 -.11 -.00 -.31 -.37 —» |
| E5 | AIAS · total (T3) | **openness** · BFI-2-S Openness to Experience | pearson | **-.03** | **255** | 1 | Supplement 7, row 8, col 1 | «8. Openness to Experience -.03 -.08 -.10 .03 .12 .21 -.12 —» |

- E1: α ИИ .91-.93 (range across T1/T2), α коррелята .74; заметка: Observed zero-order correlation from Supplement 7 (ResearchBox #4639). Latent |r| = .05 in text (Fornell–Larcker) not extracted per D4.
- E2: α ИИ .91-.93 (range across T1/T2), α коррелята .75; заметка: Observed zero-order correlation from Supplement 7. Latent |r| = .06 in text not extracted per D4.
- E3: α ИИ .91-.93 (range across T1/T2), α коррелята .79; заметка: Observed zero-order correlation from Supplement 7. Latent |r| = .04 in text not extracted per D4.
- E4: α ИИ .91-.93 (range across T1/T2), α коррелята .81; заметка: Observed zero-order correlation from Supplement 7. Latent |r| = .04 in text not extracted per D4.
- E5: α ИИ .91-.93 (range across T1/T2), α коррелята .75; заметка: Observed zero-order correlation from Supplement 7. Latent |r| = .05 in text not extracted per D4.

**⚠ Проверка скриптом (обратите внимание):**
- E1, E3, E5: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей
- в независимом проходе были ещё числа: -0.20, -0.09, -0.06, -0.05, -0.02, 0.01, 0.04, 0.05, 0.06, 0.09, 0.12, 0.14 … — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 255** — Supplement 7, Note; p.7, 6.1.1 — «Note. N=255.»
- **population: university_students** — p.7, 6.1.1 — «recruited from a local university in Singapore through the university subject pool system»
- **sampling: convenience** — p.7, 6.1.1 — «Participants were recruited from a local university in Singapore through the university subject pool system.»
- **ai_system: general_chatbot** — p.7, 6.1.1 — «To ensure sufficient familiarity with AI, only individuals who reported using generative AI at least once a week were eligible to participate.»

**Остальные поля:**
- country: SGP — p.7, 6.1.1 — «Participants were recruited from a local university in Singapore through the university subject pool system.»
- data_years: NR — NR — «NR»
- design: validation study — p.7, Study 4 — «Study 4 aimed to confirm the three-factor structure of the AI Attachment Scale using confirmatory factor analysis (CFA). This stage also evaluated the construc…»
- clinical_group: NA — NA — «NA»
- age_mean: 21.47 — p.7, 6.1.1 — «A total of 255 participants took part (Mage = 21.47, SDage = 2.03, rangeage = [18–31]»
- age_sd: 2.03 — p.7, 6.1.1 — «SDage = 2.03»
- age_min: 18 — p.7, 6.1.1 — «rangeage = [18–31]»
- age_max: 31 — p.7, 6.1.1 — «rangeage = [18–31]»
- pct_female: NR — p.7, 6.1.1 — «refer to Supplement 6 for participant demographics»
- mode: NR — p.7, 6.1.1 — «Informed consent was obtained electronically prior to participation.»
- attention_checks: NR — NR — «NR»
- pub_status: journal — p.1 — «Computers in Human Behavior Reports 21 (2026) 100912»
- language: English — p.1 — «Attachment to artificial intelligence: Development of the AI Attachment Scale, construct validation»
- funding_coi: Ministry of Education Academic Research Fund Tier 1 [25-SOSS-SMU-006] and Lee Kong Chian Fund for Research Excellence; authors declare no competing interests — p.16, Funding; Declaration of competing interest — «This research was supported by the Ministry of Education Academic Research Fund Tier 1 [25-SOSS-SMU-006] and Lee Kong Chian Fund for Research Excellence.»
- notes: AI Attachment Scale (Kasturiratna & Hartanto): extract total, Emotional Closeness and Social Substitution; Normative Regard not extracted (attitude, not reliance; R1 decision 2026-12-16). Observed zero-order correlations preferred over latent ones (D4). Study 4 reports correlates only for the total score (Supplement 7); no subscale correlations. Only Big Five traits are dictionary constructs; AI anthropomorphism, AI interaction positivity, pet and parasocial attachment not extracted. Two sessions one week apart; only AIAS measured at T2. Mode not stated explicitly (consent obtained electronic…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample from a university subject pool — p.7, 6.1.1 — «Participants were recruited from a local university in Singapore through the university subject pool system.»
2. отклик: **unclear** — No response rate reported; 91.76% is retention to session 2, not a response rate — p.7, 6.1.1 — «A total of 255 participants took part ... of whom 234 completed the second session (91.76% completion rate).»
3. валидная шкала зависимости от ИИ: **yes** — Scale developed and validated in this report (EFA, CFA, invariance, test-retest) — p.10, 6.2.1 — «The confirmatory factor analysis model evaluating the three-factor structure of the AI Attachment Scale identified in Study 3 indicated good fit to the data»
4. надёжность шкалы ИИ в выборке: **yes** — Total alpha .91-.93 across timepoints in this sample — p.7-9, 6.1.2 — «as well as the overall scale (α = [.91-.93]), showed good internal consistency at both timepoints.»
5. валидные шкалы коррелятов: **yes** — Big Five measured with published BFI-2-S — p.9, 6.1.2 — «Big Five personality traits of participants was measured using the Big Five Inventory-2-Short Scale developed by Soto and John (2017).»
6. качество данных: **unclear** — No attention checks or invalid-response screening reported — NR — «NR»

Правки:
- 

Проверено: да

### ST225-2 · Study 5: US Prolific adults, n=301
Отчёты: R8240 (main); Supplement 10 (ResearchBox #4639)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIAS · total (T3) | **loneliness** · UCLA-8 Loneliness Scale | pearson | **.05** | **301** | 1 | Supplement 10, row 10, col 1 | «10. Loneliness .05 -.00 .04 -.25 .16 -.64 .70» |
| E2 | AIAS · total (T3) | **wellbeing** · Satisfaction with Life Scale | pearson | **.15** | **301** | 1 | Supplement 10, row 11, col 1 | «11. Life Satisfaction .15 .10 .08 .21 .11» |
| E3 | AIAS · total (T3) | **wellbeing** · PANAS Positive Affect | pearson | **.33** | **301** | 1 | Supplement 10, row 12, col 1 | «12. Positive Affect .33 .28 .25 .26 .30» |
| E4 | AIAS · total (T3) | **social_anxiety** · Social Interaction Anxiety Scale – Short Form (SIAS-6) | pearson | **.12** | **301** | 1 | Supplement 10, row 14, col 1 | «14. Social Anxiety .12 .03 .10 -.12 .21» |
| E5 | AIAS · total (T3) | **self_esteem** · Rosenberg Self-Esteem Scale | pearson | **.04** | **301** | 1 | Supplement 10, row 15, col 1 | «15. Self-Esteem .04 .02 .02 .20 -.04» |
| E6 | AIAS · total (T3) | **attachment_avoidance** · ECR-Short Form Avoidant attachment | pearson | **-.05** | **301** | 1 | Supplement 10, row 17, col 1 | «17. Attachment Avoidance -.05 -.07 -.04 -.22 .06» |
| E7 | AIAS · total (T3) | **attachment_anxiety** · ECR-Short Form Anxious attachment | pearson | **.21** | **301** | 1 | Supplement 10, row 18, col 1 | «18. Attachment Anxiety .21 .08 .16 -.10 .31» |
| E8 | AIAS · Emotional Closeness (EC) (T3) | **loneliness** · UCLA-8 Loneliness Scale | latent | **.01** | **301** | 1 | Table 4, p.14 | «Loneliness .01 .833 .16 .010 −.09 .168» |
| E9 | AIAS · Emotional Closeness (EC) (T3) | **wellbeing** · Satisfaction with Life Scale | latent | **.14** | **301** | 1 | Table 4, p.14 | «Life Satisfaction .14 .020 .09 .139 .18 .004» |
| E10 | AIAS · Emotional Closeness (EC) (T3) | **wellbeing** · PANAS Positive Affect | latent | **.37** | **301** | 1 | Table 4, p.14 | «Positive Affect .37 <.001 .23 <.001 .36 <.001» |
| E11 | AIAS · Emotional Closeness (EC) (T3) | **social_anxiety** · Social Interaction Anxiety Scale – Short Form (SIAS-6) | latent | **.12** | **301** | 1 | Table 4, p.14 | «Social Anxiety .12 .060 .21 .001 −.02 .690» |
| E12 | AIAS · Emotional Closeness (EC) (T3) | **self_esteem** · Rosenberg Self-Esteem Scale | latent | **.07** | **301** | 1 | Table 4, p.14 | «Self-Esteem .07 .273 −.05 .423 .14 .028» |
| E13 | AIAS · Emotional Closeness (EC) (T3) | **attachment_avoidance** · ECR-Short Form Avoidant attachment | latent | **−.06** | **301** | 1 | Table 4, p.14 | «Attachment Avoidance −.06 .290 .09 .143 −.20 .002» |
| E14 | AIAS · Emotional Closeness (EC) (T3) | **attachment_anxiety** · ECR-Short Form Anxious attachment | latent | **.24** | **301** | 1 | Table 4, p.14 | «Attachment Anxiety .24 <.001 .26 <.001 .03 .622» |
| E15 | AIAS · Social Substitution (SS) (T3) | **loneliness** · UCLA-8 Loneliness Scale | latent | **.16** | **301** | 1 | Table 4, p.14 | «Loneliness .01 .833 .16 .010 −.09 .168» |
| E16 | AIAS · Social Substitution (SS) (T3) | **wellbeing** · Satisfaction with Life Scale | latent | **.09** | **301** | 1 | Table 4, p.14 | «Life Satisfaction .14 .020 .09 .139 .18 .004» |
| E17 | AIAS · Social Substitution (SS) (T3) | **wellbeing** · PANAS Positive Affect | latent | **.23** | **301** | 1 | Table 4, p.14 | «Positive Affect .37 <.001 .23 <.001 .36 <.001» |
| E18 | AIAS · Social Substitution (SS) (T3) | **social_anxiety** · Social Interaction Anxiety Scale – Short Form (SIAS-6) | latent | **.21** | **301** | 1 | Table 4, p.14 | «Social Anxiety .12 .060 .21 .001 −.02 .690» |
| E19 | AIAS · Social Substitution (SS) (T3) | **self_esteem** · Rosenberg Self-Esteem Scale | latent | **−.05** | **301** | 1 | Table 4, p.14 | «Self-Esteem .07 .273 −.05 .423 .14 .028» |
| E20 | AIAS · Social Substitution (SS) (T3) | **attachment_avoidance** · ECR-Short Form Avoidant attachment | latent | **.09** | **301** | 1 | Table 4, p.14 | «Attachment Avoidance −.06 .290 .09 .143 −.20 .002» |
| E21 | AIAS · Social Substitution (SS) (T3) | **attachment_anxiety** · ECR-Short Form Anxious attachment | latent | **.26** | **301** | 1 | Table 4, p.14 | «Attachment Anxiety .24 <.001 .26 <.001 .03 .622» |

- E1: α ИИ .95, α коррелята .89; заметка: Observed zero-order correlation from Supplement 10 (ResearchBox #4639).
- E2: α ИИ .95, α коррелята .92; заметка: Observed; latent total-factor r = .14 in text not extracted per D4.
- E3: α ИИ .95, α коррелята .93; заметка: Observed; latent total-factor r = .34 in text not extracted per D4. Second wellbeing measure in this sample.
- E4: α ИИ .95, α коррелята .89; заметка: Observed; latent total-factor r = .15 in text not extracted per D4.
- E5: α ИИ .95, α коррелята .92; заметка: Observed. Response anchors printed reversed (1 = Strongly agree) but report states higher = higher self-esteem.
- E6: α ИИ .95, α коррелята .86; заметка: Observed zero-order correlation.
- E7: α ИИ .95, α коррелята .81; заметка: Observed; latent total-factor r = .25 in text not extracted per D4.
- E8: α ИИ .89, α коррелята .89; заметка: Standardised covariance between first-order latent factor and correlate (separate CFA per subdimension); no observed subscale correlations reported.
- E9: α ИИ .89, α коррелята .92; заметка: Latent standardised covariance (Table 4).
- E10: α ИИ .89, α коррелята .93; заметка: Latent standardised covariance (Table 4).
- E11: α ИИ .89, α коррелята .89; заметка: Latent standardised covariance (Table 4).
- E12: α ИИ .89, α коррелята .92; заметка: Latent standardised covariance (Table 4).
- E13: α ИИ .89, α коррелята .86; заметка: Latent standardised covariance (Table 4).
- E14: α ИИ .89, α коррелята .81; заметка: Latent standardised covariance (Table 4).
- E15: α ИИ .94, α коррелята .89; заметка: Latent standardised covariance (Table 4); no observed subscale correlations reported.
- E16: α ИИ .94, α коррелята .92; заметка: Latent standardised covariance (Table 4).
- E17: α ИИ .94, α коррелята .93; заметка: Latent standardised covariance (Table 4).
- E18: α ИИ .94, α коррелята .89; заметка: Latent standardised covariance (Table 4).
- E19: α ИИ .94, α коррелята .92; заметка: Latent standardised covariance (Table 4).
- E20: α ИИ .94, α коррелята .86; заметка: Latent standardised covariance (Table 4).
- E21: α ИИ .94, α коррелята .81; заметка: Latent standardised covariance (Table 4).

**⚠ Проверка скриптом (обратите внимание):**
- E3, E10, E17: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей
- в независимом проходе были ещё числа: -0.20, -0.09, -0.02, 0.03, 0.06, 0.18, 0.25, 0.34 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 301** — Supplement 10, Note; Table 4 Note — «Note. N=301.»
- **population: general_adults** — p.11, 7.1.1 — «301 participants (Mage = 44.20, SDage = 12.76, rangeage = [19–77]»
- **sampling: quota or online panel** — p.11, 7.1.1 — «301 participants (Mage = 44.20, SDage = 12.76, rangeage = [19–77]; ...) were recruited via Prolific for Study 5.»
- **ai_system: general_chatbot** — p.11, 7.1.1 — «To ensure participants had sufficient familiarity with AI, only individuals who reported using generative AI at least once a week were eligible to take part.»

**Остальные поля:**
- country: USA — p.12, 7.1.3 — «the sample of the current study (from the U.S.) was compared to the sample of Study 4 (from Singapore).»
- data_years: NR — NR — «NR»
- design: validation study — p.11, Study 5 — «Study 5 was conducted to examine whether the AI Attachment Scale demonstrated measurement invariance across participants in Singapore and the United States. In…»
- clinical_group: NA — NA — «NA»
- age_mean: 44.20 — p.11, 7.1.1 — «301 participants (Mage = 44.20, SDage = 12.76, rangeage = [19–77]»
- age_sd: 12.76 — p.11, 7.1.1 — «SDage = 12.76»
- age_min: 19 — p.11, 7.1.1 — «rangeage = [19–77]»
- age_max: 77 — p.11, 7.1.1 — «rangeage = [19–77]»
- pct_female: NR — p.11, 7.1.1 — «refer to Supplement 9 for participant demographics»
- mode: online — p.11, 7.1.1 — «All questionnaires were administered online via Qualtrics.»
- attention_checks: NR — NR — «NR»
- pub_status: journal — p.1 — «Computers in Human Behavior Reports 21 (2026) 100912»
- language: English — p.1 — «Attachment to artificial intelligence: Development of the AI Attachment Scale, construct validation»
- funding_coi: Ministry of Education Academic Research Fund Tier 1 [25-SOSS-SMU-006] and Lee Kong Chian Fund for Research Excellence; authors declare no competing interests — p.16, Funding; Declaration of competing interest — «This research was supported by the Ministry of Education Academic Research Fund Tier 1 [25-SOSS-SMU-006] and Lee Kong Chian Fund for Research Excellence.»
- notes: AI Attachment Scale (Kasturiratna & Hartanto): extract total, Emotional Closeness and Social Substitution; Normative Regard not extracted (attitude, not reliance; R1 decision 2026-12-16). Total-score correlations are observed zero-order (Supplement 10); latent total-factor correlations (text/Fig. 4) not extracted per D4. Subscale correlations are available only as latent standardised covariances (Table 4, separate CFA per subdimension), so they are extracted as latent. Not extracted (no dictionary key): PANAS negative affect, social connectedness (SCS-R), need satisfaction, need for closure, …

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Crowdsourcing panel (Prolific) — p.11, 7.1.1 — «were recruited via Prolific for Study 5.»
2. отклик: **unclear** — Response rate not reported — NR — «NR»
3. валидная шкала зависимости от ИИ: **yes** — Scale developed and validated in this report (EFA, CFA, invariance, test-retest) — p.10, 6.2.1 — «The confirmatory factor analysis model evaluating the three-factor structure of the AI Attachment Scale identified in Study 3 indicated good fit to the data»
4. надёжность шкалы ИИ в выборке: **yes** — Alphas in this sample: total .95, EC .89, SS .94 — p.12, 7.1.2 — «(emotional closeness: α = .89; social substitution: α = .94; normative regard: α = .87), as well as the overall scale (α = .95), showed good internal consisten…»
5. валидные шкалы коррелятов: **yes** — All extracted correlates use published instruments (UCLA-8, SWLS, PANAS, SIAS-6, RSES, ECR-S) — p.12, 7.1.2 — «Loneliness was measured using the UCLA-8 Loneliness Scale (Hays & DiMatteo, 1987).»
6. качество данных: **unclear** — No attention checks or invalid-response screening reported — NR — «NR»

Правки:
- 

Проверено: да

---

## ST226 · Review 2025 · Policy Journal of Social Science Review

Основной отчёт R8303: [текст](../../fulltext/text/R8303.txt) · [PDF](../../fulltext/pdf/R8303.pdf) — «Generative AI Over-Reliance, Academic Self-Efficacy and Self-Regulated Learning among Pakistani University Students» — [DOI](https://doi.org/10.5281/zenodo.24528242)
Расхождения в тексте: The DOIs do not match each other: page 1 gives 10.5281/zenodo.17084116, pages 2 onward give 10.5281/zenodo.24528243, and the job metadata gives 10.5281/zenodo.24528242. Page numbering also jumps from 391 on page 1 to 488 on page 2. The report is labelled Vol. 3 No. 2 (2025) but cites works from 2026 (Zafar et al., 2026; Zaidi et al., 2026). The Appendix A note says 'Check the item wording and order against the published version (van Zyl et al., 2022) before data collection', which looks like leftover template text; the reviewer should check that the data are authentic. In Table 12 the t for academic self-efficacy is -2.16, but the text gives 2.16 (sign only). The latent correlation between DAI and self-regulated learning (Table 7, -.380) equals the reported total effect (-0.380), which is consistent. The HTMT values (Table 8: .412, .414) were not extracted, following the rules. Figures …
Заметка ИИ: One sample and one effect were extracted: the latent correlation between DAI and academic self-efficacy, -.367. Self-regulated learning (SRL-O planning and metacognition) was not extracted because it does not clearly match a dictionary key; the reviewer should decide whether it belongs under self_control. Attention checks were coded NR and rob_6 unclear, because the only stated rule is the removal of incomplete questionnaires.

### ST226-1 · Undergraduate students, public and private universities, Lahore, Pakistan (n = 380)
Отчёты: R8303 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · General Academic Self-Efficacy Scale (GASE) | latent | **-.367** | **380** | 1 | Table 7, p. 18 | «1. Generative AI over-reliance .852 / 2. Academic self-efficacy -.367 .818» |

- E1: α ИИ .905, α коррелята .876; заметка: Fornell-Larcker latent correlation from PLS-SEM measurement model. No observed Pearson correlation matrix reported. Identical to the single-predictor structural path β = -0.367 (Table 9, H1).

**Ключевые поля выборки:**
- **n_analysed: 380** — Table 4, p. 16; Section 3.3, p. 14 — «450 questionnaires were distributed, of which 380 complete responses were retained (response rate 84.4%).»
- **population: university_students** — Abstract, p. 2 — «A quantitative cross-sectional survey was conducted with 380 undergraduate students from public and private universities in Lahore»
- **sampling: probability** — Section 3.3, p. 14 — «Stratified random sampling was used, with university type (public and private) and gender as strata, and students were randomly selected from class lists across disciplines.»
- **ai_system: general_chatbot** — Appendix A, Section 1, p. 28 — «This section asks how much you depend on generative AI tools such as ChatGPT, Gemini or Copilot in your studies.»

**Остальные поля:**
- country: PAK — Section 3.3, p. 14 — «The population comprised undergraduate students enrolled in public and private universities in Lahore, Pakistan.»
- data_years: NR — Section 3.5, p. 15 — «Data were collected over six weeks.»
- design: cross-sectional — Section 3.2, p. 13 — «A quantitative, cross-sectional survey design was used. Data were collected at one point in time through a structured questionnaire.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 4, p. 16 — «NR»
- age_sd: NR — Table 4, p. 16 — «NR»
- age_min: NR — Table 4, p. 16 — «NR»
- age_max: NR — Table 4, p. 16 — «NR»
- pct_female: 54.5 — Table 4, p. 16 — «Female 207 54.5»
- mode: paper — Section 3.5, p. 15; Appendix A, p. 27 — «the researcher visited classes in person. The purpose of the study was explained, informed consent was obtained, and students completed the questionnaire in ab…»
- attention_checks: NR — Section 3.5, p. 15 — «Incomplete questionnaires were removed before analysis.»
- pub_status: journal — Page 1 — «Policy Journal of Social Science Review ISSN (Online): 3006-4635»
- language: English — Full text — «Generative AI Over-Reliance, Academic Self-Efficacy and Self-Regulated Learning among Pakistani University Students»
- funding_coi: NR (no funding or conflict-of-interest statement) — Full text — «NR»
- notes: Paper-and-pencil survey (tick boxes) administered in class. DAI response format adapted from original anchors to a 5-point agreement scale; Urdu and English versions offered. Self-regulated learning (SRL-O planning/time management + metacognition subscales, combined 10-item score) correlates with DAI (latent r = -.380, Table 7) but was NOT extracted because academic self-regulated learning strategies do not clearly match the dictionary key self_control (trait self-control/self-regulation); reviewer may wish to reconsider. Age not reported. Only removal of incomplete questionnaires reported (n…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **yes** — Stratified random sampling from class lists reported; however, how universities were chosen is not described. — Section 3.3, p. 14 — «Stratified random sampling was used, with university type (public and private) and gender as strata, and students were randomly selected from class lists acros…»
2. отклик: **yes** — Response rate 84.4% (380/450). — Section 3.3, p. 14 — «450 questionnaires were distributed, of which 380 complete responses were retained (response rate 84.4%).»
3. валидная шкала зависимости от ИИ: **yes** — DAI scale has a published development/validation study (Morales-García et al., 2024); response format adapted. — Table 3, p. 14 — «Dependence on Artificial Intelligence (DAI) Scale (Morales-García et al., 2024) 5 α = .87, ω = .87»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .905 in this sample. — Table 6, p. 17 — «Generative AI over-reliance AIO1 .855 .905 .930 .726»
5. валидные шкалы коррелятов: **yes** — The extracted correlate (academic self-efficacy) was measured with the published GASE. — Table 3, p. 14 — «General Academic Self-Efficacy Scale (GASE; Nielsen et al., 2018), validated by van Zyl et al. (2022)»
6. качество данных: **unclear** — Only removal of incomplete questionnaires is reported; no attention checks or careless-responding screening described. — Section 3.5, p. 15 — «Incomplete questionnaires were removed before analysis.»

Правки:
- + эффект: exposure_family=DAI; exposure_part=total; exposure_alpha=.905; correlate_construct=self_control; correlate_instrument=Self-Regulation for Learning Online questionnaire (SRL-O, Planning/time management + Metacognition, 10 items); correlate_alpha=.931; direction_note=as named; stat_type=latent; value=-.380; ci_or_se=NR; n=380; wave=1; location=Table 7, p. 18; quote=1. Generative AI over-reliance .852 / 2. Academic self-efficacy -.367 .818 / 3. Self-regulated learning -.380 .463 .786; note=Mapped to self_control consistent with S044, ST177-1, ST182-1, ST223-1. Integrity flag: mismatching Zenodo DOIs p.1 vs p.2, 2026 citations in 2025 issue, and leftover Appendix A template note p.29 (Table 5-10 math internally consistent)

Проверено: да

