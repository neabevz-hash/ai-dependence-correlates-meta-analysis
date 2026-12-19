# Проверка выписывания — файл 1 из 11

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

## ST124 · Ahmed 2026 · Education Innovations Systems and Future Learning

Основной отчёт R0087: [текст](../../fulltext/text/R0087.txt) · [PDF](../../fulltext/pdf/R0087.pdf) — «Crisis-induced hybrid learning, cognitive offloading, and generative AI reliance among Pakistani CS undergraduates» — [DOI](https://doi.org/10.1108/eisfl-06-2026-0098)
Расхождения в тексте: The correlations come from the annotated heatmap in Figure 5, which prints numbers. The text and Table 6 values agree with it: Off-Dep 0.656 (0.66), Intr-Dep 0.188 (0.19), Burn-Dep 0.327 (0.33), Proc-Burn 0.547 (0.55), Proc-FoMO 0.543 (0.54). Minus signs appear to be lost in the PDF text. The intrinsic-motivation beta (0.20, 0.13) is described as negative but printed without a sign. Other discrepancies: - AI learning anxiety Block 2 beta: 0.18 (Table 7) vs 0.183 (discussion). - Gerlich offloading–critical thinking correlation: r = 0.68 (introduction) vs 0.75 (discussion). - Figure 6: the caption says N = 299, but the figure title says N = 358, and its "attend more" share is 13.1% vs 12.0% in the text. - Regression N = 296 vs sample N = 299.
Заметка ИИ: Single cross-sectional sample. Three eligible correlates with AI dependency were extracted: procrastination, FoMO and AI learning anxiety. All coefficients come from the heatmap in Figure 5, which prints values to two decimals.

### ST124-1 · Pakistani CS undergraduates, 4 HEIs, spring 2026 crisis-hybrid survey (N=299)
Отчёты: R0087 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R0087_1 · total (T2) | **procrastination** · Academic Procrastination (5 items adapted from Melgaard et … | pearson | **0.56** | **296-299** | 1 | Page 13, Figure 5 (Dep row) | «Dep row: 0.40 0.38 0.40 0.48 0.40 0.19 0.52 0.40 0.56 0.66 1.00 (columns PU PEOU SI BI Anx_L Intr Extr FoMO Proc Off Dep)» |
| E2 | ADHOC_R0087_1 · total (T2) | **fomo** · FoMO (5 items adapted from Przybylski et al., 2013, to the … | pearson | **0.40** | **296-299** | 1 | Page 13, Figure 5 (Dep row) | «Dep row: 0.40 0.38 0.40 0.48 0.40 0.19 0.52 0.40 0.56 0.66 1.00 (FoMO column = 0.40)» |
| E3 | ADHOC_R0087_1 · total (T2) | **ai_anxiety** · AI Learning Anxiety (5 items adapted from Wang & Wang 2022 … | pearson | **0.40** | **296-299** | 1 | Page 13, Figure 5 (Dep row) | «Dep row: 0.40 0.38 0.40 0.48 0.40 0.19 0.52 0.40 0.56 0.66 1.00 (Anx_L column = 0.40)» |

- E1: α ИИ 0.617, α коррелята 0.881; заметка: Value printed in the annotated heatmap (two decimals). Exact N is not given (range 296-299). The items refer to delaying because of GenAI.
- E2: α ИИ 0.617, α коррелята 0.856; заметка: Value printed in the annotated heatmap (two decimals). Exact N is not given. FoMO here is AI-specific (fear of missing out on AI that peers use).
- E3: α ИИ 0.617, α коррелята 0.779; заметка: Value printed in the annotated heatmap (two decimals). Exact N is not given. Only the learning-anxiety subscale appears in the matrix.

**Ключевые поля выборки:**
- **n_analysed: 299 (correlation matrix N = 296-299)** — Page 13, Figure 5 caption — «Pearson correlation matrix for twelve theoretical constructs (lower triangle). Blue 5 negative, red 5 positive. N 5 296–299»
- **population: university_students** — Page 6, 4.2 Participants — «Participants were CS undergraduates enrolled in at least one subject during spring 2026.»
- **sampling: convenience** — Page 6, 4.2 Participants — «Sampling combined convenience and snowball recruitment through WhatsApp study groups and Google Classroom channels at four institutions»
- **ai_system: general_chatbot** — Page 7, Table 3 — «Primary AI Tool Claude (Anthropic) 123 (41.1%) ChatGPT (OpenAI) 115 (38.5%) Gemini (Google) 44 (14.7%) GitHub Copilot/Blackbox AI/Cursor 5 (1.7%) DeepSeek/Qwen/other 9 (3.0%)»

**Остальные поля:**
- country: PAK — Page 6, 4.2 Participants — «at four institutions: two public-sector and two private-sector, across Punjab, Sindh, and the Islamabad Capital Territory»
- data_years: 2026 — Page 6, 4.1 Research design — «Data collection ran from late April to early May 2026»
- design: cross-sectional — Page 5, 4.1 Research design — «The study uses a cross-sectional survey administered during the spring 2026 semester.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 6, 4.2 Participants — «predominantly aged 18–21»
- age_sd: NR — NA — «NR»
- age_min: NR — Page 6, 4.2 Participants — «predominantly aged 18–21»
- age_max: NR — Page 6, 4.2 Participants — «predominantly aged 18–21»
- pct_female: 42.1 — Page 7, Table 3 — «Female 126 (42.1%)»
- mode: online — Page 6, 4.3 Survey instrument — «The instrument was a 47-item Google Form.»
- attention_checks: yes — Page 6, 4.2 and Table 2 — «A thirteen-criterion quality screen (Table 2) excluded a further 59 records (16.5%), leaving N 5 299.»
- pub_status: journal — Page 1 — «Education Innovations: Systems and Future Learning Vol. 1 No. 1, 2026 pp. 568-589»
- language: English — Page 1 — «Crisis-induced hybrid learning, cognitive offloading, and generative AI reliance among Pakistani CS undergraduates»
- funding_coi: No external funding; authors declare no competing interests — Page 1 — «Funding: This research received no external funding. Conflict of interest: The authors declare no competing interests.»
- notes: Mostly general chatbots (Claude, ChatGPT, Gemini); a small share (1.7%) named coding assistants as their primary tool, so ai_system could also be coded mixed. The AI Dependency scale is 5 adapted items (Q24, DEP4 reverse-coded), alpha = 0.617. The FoMO and procrastination items were worded to refer to AI. Correlations come only from the annotated heatmap in Figure 5 (two decimals, N 296–299; exact N per pair is not given). Digital burnout, intrinsic/extrinsic motivation, cognitive offloading and the UTAUT constructs do not fit the dictionary and were not extracted. Sociotechnical and job-disp…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience and snowball recruitment via WhatsApp and Google Classroom — Page 6, 4.2 Participants — «Sampling combined convenience and snowball recruitment through WhatsApp study groups and Google Classroom channels»
2. отклик: **unclear** — The response rate could not be calculated because links were forwarded — Page 6, 4.2 Participants — «An exact response rate cannot be calculated because survey links were forwarded beyond the originating group»
3. валидная шкала зависимости от ИИ: **no** — Ad hoc items adapted from an RCT (Barcaui 2025), with no content-validity index and no CFA — Page 6 4.3; Page 19 limitation (8) — «The instrument was adapted, not fully validated (no content-validity index, no CFA).»
4. надёжность шкалы ИИ в выборке: **no** — Alpha 0.617 < .70 — Page 10, Table 5 — «AI Dependency 5 2.96 0.74 0.617 b»
5. валидные шкалы коррелятов: **no** — Academic procrastination uses items adapted from Melgaard et al. (2022), an empirical study, not a validated scale. All items were reworded to refer to GenAI, with no validation. — Page 7, Table 4 — «Academic Procrastination Melgaard et al. (2022) 5 "I delay assignments because GenAI can complete them quickly"»
6. качество данных: **yes** — A thirteen-criterion data-quality screen (straight-lining, contradictions, low variance) — Page 6, Table 2 — «Straight-line response Hard SD 5 0 across all 106 Likert items 3 ... Any flag triggered 59 Clean (no flags) 299»

Правки:
- E1.n = 296 # Table 7/power analysis N=296, Table 6 pairwise N=296-299 (avoid string range in numeric parser)
- E2.n = 296
- E3.n = 296
- # note: E1 uses GenAI-reworded procrastination items (reflected in rob_5=no); E2 uses AI-context FoMO (consistent with S082 precedent)

Проверено: да

---

## ST125 · Alvarado-Piña 2026 · Estudios sobre Educación

Основной отчёт R0171: [текст](../../fulltext/text/R0171.txt) · [PDF](../../fulltext/pdf/R0171.pdf) — «Relación entre la autoeficacia académica y la dependencia hacia la Inteligencia Artificial en estudiantes de carreras de formación docente» — [DOI](https://doi.org/10.15581/004.51.008)
Расхождения в тексте: 1) Spearman's rho is labelled 'r' in the abstract and the results ('r = -0,19' / 'r = -,19') but 'ρ = −0,19' in the Participants section. 2) Table 1 gives the sex-difference effect size for self-efficacy as ,15, while the text gives a rank-biserial r = ,16. 3) The abstract and conclusion say there were significant differences by sex, semester and programme, but the DIA scores did not differ by sex (p = ,256) or programme (p = ,229); only self-efficacy differed on all three. 4) Table 1 column 'ME' shows medians (equal 13,0 for DIA in both sexes) and 'DE' shows SDs. 5) Figures 1-8 (distributions, boxplots, MCA) show no correlation coefficients. 6) The number of cases excluded under the invalid-response rule is not reported; the n's in Table 1 add up to 1101.
Заметка ИИ: There is one eligible effect: the DIA total with academic self-efficacy (EAPESA). Age and the data-collection year are not reported.

### ST125-1 · Teacher-education students, Universidad Técnica de Machala, Ecuador (n = 1101)
Отчёты: R0171 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · EAPESA (Escala de Autoeficacia Percibida Específica de Situ… | spearman | **-,19** | **1101** | 1 | Page 7, Resultados; Page 1, Resumen | «El análisis de Spearman mostró una correlación negativa y estadísticamente significativa entre la autoeficacia académica y la dependencia hacia la IA (r = -,19, p < ,001)» |

- E1: α ИИ omega = .80, α коррелята omega = .91; заметка: Printed with a decimal comma (-,19 = -0.19). Spearman rho reported in the text only; there is no correlation matrix. Two decimals only.

**Ключевые поля выборки:**
- **n_analysed: 1101** — Page 5, Participantes; Page 8, Tabla 1 — «de los cuales participaron 1.101 estudiantes, que representa una cobertura aproximada del 89,6 % [1,101 students took part, about 89.6% coverage]»
- **population: university_students** — Page 5, Participantes — «La población estuvo conformada por 1.229 estudiantes de las carreras de formación docente [the population was 1,229 students in teacher-education programmes]»
- **sampling: convenience** — Page 5, Participantes — «se empleó un muestreo no probabilístico por conveniencia [non-probability convenience sampling was used]»
- **ai_system: ai_unspecified** — Page 5, Participantes — «se consultó a los participantes si utilizaban herramientas de IA para la realización de tareas académicas autónomas [participants were asked whether they used AI tools for independent academic tasks]»

**Остальные поля:**
- country: ECU — Page 5, Participantes — «estudiantes de las carreras de formación docente de la Universidad Técnica de Machala [teacher-education students of the Technical University of Machala, Ecuad…»
- data_years: NR — Page 7, Consideraciones éticas; Page 18 — «Memorando 2025-0353-M ... Fecha de recepción del original: 22 de octubre de 2025 [ethics memo from 2025; manuscript received 22 Oct 2025; the data-collection y…»
- design: cross-sectional — Page 4, Diseño — «se empleó un diseño no experimental y de corte transversal [a non-experimental, cross-sectional design was used]»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 71.1 — Page 5, Participantes — «(71,1 % mujeres y 28,9 % hombres) [71.1% women and 28.9% men]»
- mode: online — Page 6, Procedimiento — «La recolección de datos se llevó a cabo mediante un formulario electrónico de Google Forms [data were collected with an electronic Google Forms questionnaire]»
- attention_checks: yes — Page 5, Participantes — «Se excluyeron aquellos casos sin consentimiento informado, así como registros incompletos o respuestas inconsistentes que comprometieran la validez de los dato…»
- pub_status: journal — Page 1 — «Estudios sobre Educación, 51, 171-193. https://doi.org/10.15581/004.51.008»
- language: Spanish — Page 1 — «Relación entre la autoeficacia académica y la dependencia hacia la Inteligencia Artificial en estudiantes de carreras de formación docente»
- funding_coi: No funding. Conflicts of interest not reported. — Page 1 — «Financiación. La presente investigación no contó con financiamiento alguno. [Funding: this research received no funding.]»
- notes: The questionnaire was completed in class under the researchers' supervision. Participants had to use AI tools for independent academic work, checked with a filter question. Age is not reported. The DIA has not been formally validated in Ecuador; the authors list this as a limitation.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability convenience sample from one university, even though it covered 89.6% of the population — Page 5, Participantes — «se empleó un muestreo no probabilístico por conveniencia»
2. отклик: **yes** — 1,101 of 1,229 students in the target population took part (89.6% coverage) — Page 5, Participantes — «participaron 1.101 estudiantes, que representa una cobertura aproximada del 89,6 % de la población total»
3. валидная шкала зависимости от ИИ: **yes** — The DIA has a published development and validation study (Morales-García et al., 2024). It has not been formally validated in Ecuador. — Page 6, Instrumentos — «La Escala de Dependencia hacia la Inteligencia Artificial (DIA), desarrollada por Morales-García et al. (2024)... Es un instrumento unifactorial»
4. надёжность шкалы ИИ в выборке: **yes** — Omega = .80 in this sample — Page 6, Instrumentos — «Para este estudio su consistencia interna fue de ω = ,80.»
5. валидные шкалы коррелятов: **yes** — EAPESA (Palenzuela, 1983) is a published instrument, validated in Ecuadorian university students — Page 5, Instrumentos — «ha sido validada en población universitaria ecuatoriana por Regatto-Bonifaz et al. (2023)»
6. качество данных: **yes** — A rule is stated for excluding incomplete or inconsistent responses (how many were excluded is not reported) — Page 5, Participantes — «Se excluyeron ... registros incompletos o respuestas inconsistentes que comprometieran la validez de los datos»

Правки:
- rob_6 = unclear # p.5 cites exclusion of incomplete or inconsistent forms without criteria, counts, or attention checks (consistent with S003/S012)
- attention_checks = NR # no attention checks or explicit careless-response criteria reported

Проверено: да

---

## ST126 · Arshad 2026 · Journal of Global Social Transformation

Основной отчёт R0232: [текст](../../fulltext/text/R0232.txt) · [PDF](../../fulltext/pdf/R0232.pdf) — «Dependency on Generative AI as predictor of Self-Efficacy in Writing and Defending Academic Texts Among University Students» — [DOI](https://doi.org/10.71317/jgst.2.8(s).2026.474)
Расхождения в тексте: The text's correlations (p. 4) match Table 1. Table 3 gives GAID Total means of 31.1 for females and 32.10 for males, but Table 1's overall mean is 32.3. An overall mean cannot be higher than both group means, so one of these figures is wrong. In Table 3, Cohen's d = .16 for GAID Total does not fit t = -1.80 when the other rows give d ≈ .12 for similar t. The Discussion (pp. 5-6) describes cognitive preoccupation as 'forming a positive correlation' with self-efficacy, but Table 1 shows only non-significant r = .03/.02/.05. The subscale is labelled 'Compulsion' in the tables and 'cognitive preoccupation' in the Discussion. In Table 2, the only predictor is GAIDS total (Beta = -.08), the same as the zero-order r, so it was not extracted separately. Table 5's post hoc notation is internally inconsistent.
Заметка ИИ: I coded SEWDAT (writing and defending academic texts) as academic self_efficacy. The reviewer should confirm that this domain-specific academic self-efficacy is eligible. The report gives no reliability coefficients, age statistics, gender split, data-collection years or funding statement.

### ST126-1 · University students, public and private universities, Pakistan (N = 1104)
Отчёты: R0232 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **self_efficacy** · SEWDAT total (Total S.E) | pearson | **-.08** | **1104** | 1 | Page 3, Table 1 | «GAID Total / 32.3 / 8.63 / -.08** / -.09** / -.04 / ---» |
| E2 | GAIDS · total (T1) | **self_efficacy** · SEWDAT Writing self-efficacy (Writing S.E) | pearson | **-.09** | **1104** | 1 | Page 3, Table 1 | «GAID Total / 32.3 / 8.63 / -.08** / -.09** / -.04 / ---» |
| E3 | GAIDS · total (T1) | **self_efficacy** · SEWDAT Oral (defending) self-efficacy (Oral S.E) | pearson | **-.04** | **1104** | 1 | Page 3, Table 1 | «GAID Total / 32.3 / 8.63 / -.08** / -.09** / -.04 / ---» |
| E4 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **self_efficacy** · SEWDAT total (Total S.E) | pearson | **.03** | **1104** | 1 | Page 3, Table 1 | «GAID: Compulsion / 9.0 / 2.81 / .03 / .02 / .05 / .80***» |
| E5 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **self_efficacy** · SEWDAT Writing self-efficacy (Writing S.E) | pearson | **.02** | **1104** | 1 | Page 3, Table 1 | «GAID: Compulsion / 9.0 / 2.81 / .03 / .02 / .05 / .80***» |
| E6 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **self_efficacy** · SEWDAT Oral (defending) self-efficacy (Oral S.E) | pearson | **.05** | **1104** | 1 | Page 3, Table 1 | «GAID: Compulsion / 9.0 / 2.81 / .03 / .02 / .05 / .80***» |
| E7 | GAIDS · Negative consequences (4 items) (T1) | **self_efficacy** · SEWDAT total (Total S.E) | pearson | **-.04** | **1104** | 1 | Page 3, Table 1 | «GAID: Negative consequences / 12.3 / 3.56 / -.04 / -.04 / -.03 / .85*** / .57***» |
| E8 | GAIDS · Negative consequences (4 items) (T1) | **self_efficacy** · SEWDAT Writing self-efficacy (Writing S.E) | pearson | **-.04** | **1104** | 1 | Page 3, Table 1 | «GAID: Negative consequences / 12.3 / 3.56 / -.04 / -.04 / -.03 / .85*** / .57***» |
| E9 | GAIDS · Negative consequences (4 items) (T1) | **self_efficacy** · SEWDAT Oral (defending) self-efficacy (Oral S.E) | pearson | **-.03** | **1104** | 1 | Page 3, Table 1 | «GAID: Negative consequences / 12.3 / 3.56 / -.04 / -.04 / -.03 / .85*** / .57***» |
| E10 | GAIDS · Withdrawal (4 items) (T1) | **self_efficacy** · SEWDAT total (Total S.E) | pearson | **-.16** | **1104** | 1 | Page 3, Table 1 | «GAID: Withdrawal / 11.0 / 3.93 / -.16*** / -.17*** / -.10** / .86***» |
| E11 | GAIDS · Withdrawal (4 items) (T1) | **self_efficacy** · SEWDAT Writing self-efficacy (Writing S.E) | pearson | **-.17** | **1104** | 1 | Page 3, Table 1 | «GAID: Withdrawal / 11.0 / 3.93 / -.16*** / -.17*** / -.10** / .86***» |
| E12 | GAIDS · Withdrawal (4 items) (T1) | **self_efficacy** · SEWDAT Oral (defending) self-efficacy (Oral S.E) | pearson | **-.10** | **1104** | 1 | Page 3, Table 1 | «GAID: Withdrawal / 11.0 / 3.93 / -.16*** / -.17*** / -.10** / .86***» |

- E1: заметка: Matrix gives two decimals only
- E2: заметка: Subscale of SEWDAT; overlaps the total
- E3: заметка: Subscale of SEWDAT; overlaps the total
- E4: заметка: The report labels this subscale 'Compulsion'; the Discussion calls it cognitive preoccupation
- E5: заметка: The report labels this subscale 'Compulsion'
- E6: заметка: The report labels this subscale 'Compulsion'

**Ключевые поля выборки:**
- **n_analysed: 1104** — Page 3, Results and Table 1 — «For analysis, a total of N = 1104 valid responses were retained.»
- **population: university_students** — Page 2, Method — «The participants in this study were university students from various public and private sector universities in Pakistan.»
- **sampling: convenience** — Page 3, Procedure and Ethical Consideration — «The participants were approached electronically through social media and google forms were shared in many groups among various universities. Moreover, the data were also collected physically through hardcopies of the measures.»
- **ai_system: general_chatbot** — Page 3, Measures, GAIDS — «This scale was used to measure how people depend on Generative AI tools.»

**Остальные поля:**
- country: PAK — Page 2, Method, Study Design and Participants — «The participants in this study were university students from various public and private sector universities in Pakistan.»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 2, Method, Study Design and Participants — «This cross-sectional correlational research explored the relationship of Generative Artificial Intelligence and self-efficacy»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 3, Measures (age collected but not reported) — «it included, gender, age, semester, program, degree, public or private sector university.»
- age_sd: NR — NA — «NR»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: NR — Page 4, Table 3 (gender groups compared but group sizes not… — «Table 3: Independent Samples t- test Comparing Gender Differences Across all Variables»
- mode: mixed — Page 3, Procedure and Ethical Consideration — «google forms were shared in many groups among various universities. Moreover, the data were also collected physically through hardcopies of the measures.»
- attention_checks: NR — Page 3, Results — «The data set was screened for missing values, multivariate outliers, and assumptions of normality before preceding hypothesis testing.»
- pub_status: journal — Page 1, header — «Journal of Global Social Transformation (JGST) | 2(8)(s), 284-292, 2026»
- language: English — Full text — «Dependency on Generative AI as predictor of Self-Efficacy in Writing and Defending Academic Texts Among University Students»
- funding_coi: NR (no funding or conflict-of-interest statement) — NA — «NR»
- notes: Correlate is self-efficacy for writing and defending academic texts (SEWDAT, Collado et al., 2023), coded as academic self_efficacy; total, writing and oral scores all extracted (total overlaps its subscales; reviewer to choose). The GAIDS subscale the report calls 'Compulsion' is mapped to Cognitive preoccupation (the Discussion calls it 'cognitive preoccupation (salience and compulsive use)'). No reliability coefficients reported for any scale. Age and gender distribution not reported.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited via social media groups and paper copies — Page 3, Procedure and Ethical Consideration — «The participants were approached electronically through social media and google forms were shared in many groups among various universities.»
2. отклик: **unclear** — No response rate reported — Page 3, Procedure — «There were total 1104 participants took part in the study.»
3. валидная шкала зависимости от ИИ: **yes** — GAIDS has a published development/validation study (Goh et al., 2025) — Page 3, Measures; Page 8, Ref. 12 — «The Generative AI Dependency Scale was developed by Goh and his team in 2025.»
4. надёжность шкалы ИИ в выборке: **unclear** — No alpha or omega reported for GAIDS in this sample — Page 3, Measures — «It has 11 questions with rating from 1 to 5. The scale has three parts»
5. валидные шкалы коррелятов: **yes** — SEWDAT is a published, validated instrument (Collado et al., 2023) — Page 3, Measures; Page 7, Ref. 8 — «Self-Efficacy for Writing and Defending Academic Texts Scale (SEWDAT): This scale was developed by Collado and his colleagues in 2023.»
6. качество данных: **unclear** — Screening was only for missing values and multivariate outliers; no attention checks or careless-responding rule. 1104 participants and 1104 retained, so apparently no exclusions — Page 3, Results — «The data set was screened for missing values, multivariate outliers, and assumptions of normality before preceding hypothesis testing. For analysis, a total of…»

Правки:
- 

Проверено: да

---

## ST127 · Bongso 2026 · Experientia Jurnal Psikologi Indonesia

Основной отчёт R0384: [текст](../../fulltext/text/R0384.txt) · [PDF](../../fulltext/pdf/R0384.pdf) — «Ketergantungan pada Articial Intelligence, Tingkat Loneliness, dan Dampaknya terhadap Psychological Well-Being Generasi Muda» — [DOI](https://doi.org/10.33508/exp.v14i1.8539)
Расхождения в тексте: 1) The text and Table 2 disagree. Text (p.10): AI Dependency with Loneliness r=0.100, p=0.305, and with PWB r=-0.038, p=0.690. Table 2: 0.091 (p=0.344) and -0.100 (p=0.298). Table values were extracted. 2) Table 2 looks internally faulty. The 'TOTAL Wellbeing' row gives 0.856 and 0.776 with Dimensions 4 and 5, the same values as the DAI total row with Dimensions 1 and 4. Dimension 5 with Loneliness (0.541) equals the DAI total with Dimension 3. Two rows are both numbered '7.'. The table p=0.344 for DAI-Loneliness equals the Shapiro-Wilk p reported for AI Dependency (p.8). 3) The ANOVA F is 16.079 in Table 4 and on p.12, but 16.979 in the text on p.11. 4) PWB response format is described as 'Likert 1-4 (1 = Sangat Tidak Setuju hingga 6 = Sangat Setuju)', which is inconsistent. 5) An additional alpha of 0,793 (p.8) is reported without saying which scale it belongs to. 6) The DAI is descri…
Заметка ИИ: Single cross-sectional sample. Two effects were extracted (DAI total with UCLA-LS3 loneliness and with Ryff PWB well-being), both from Table 2, which is error-prone; the reviewer should check them against the text values.

### ST127-1 · Indonesian emerging adults (18-29) using AI chat apps, online survey, n=110
Отчёты: R0384 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **loneliness** · UCLA Loneliness Scale Version 3 (UCLA-LS3), Indonesian adap… | pearson | **0.091** | **110** | 1 | Page 10, Tabel 2 | «7. TOTAL Dependency / Pearson’s r / 0.856*** / 0.810*** / 0.541*** / 0.776*** / 0.473*** / 0.091 / -0.100 / -» |
| E2 | DAI · total (T4) | **wellbeing** · Ryff Psychological Well-Being Scale, 18-item short form (In… | pearson | **-0.100** | **110** | 1 | Page 10, Tabel 2 | «7. TOTAL Dependency / Pearson’s r / ... / 0.091 / -0.100 / - ; p-value ... 0.344 / 0.298» |

- E1: α ИИ 0.842, α коррелята 0.915; заметка: Value from Table 2; the text reports r=0.100, p=0.305 for the same pair (see consistency_notes).
- E2: α ИИ 0.842, α коррелята 0.795; заметка: Value from Table 2; the text reports r=-0.038, p=0.690 for the same pair (see consistency_notes).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.19, -0.13, -0.04, -0.01, 0.04, 0.05, 0.10, 0.11, 0.20, 0.54, 0.78, 0.86 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 110** — Page 8 — «dua partisipan teridentifikasi sebagai outlier dan tidak disertakan dalam analisis lanjutan. Total partisipan akhir yang digunakan dalam penelitian berjumlah 110 orang. [two outliers excluded; final total 110]»
- **population: general_adults** — Page 5-6, Desain Penelitian — «Kriteria pemilihan subyek dalam penelitian ini adalah dewasa muda yang berusia 18–29 tahun [selection criterion: young adults aged 18–29]»
- **sampling: convenience** — Page 5, Desain Penelitian — «teknik sampel yang akan digunakan adalah purposive sampling [the sampling technique used is purposive sampling]»
- **ai_system: general_chatbot** — Page 5-6, Partisipan; Desain Penelitian — «menggunakan aplikasi kecerdasan buatan berupa chat AI [use AI apps in the form of chat AI]; telah menggunakan aplikasi AI seperti ChatGPT setidaknya dua kali [have used AI apps such as ChatGPT at least twice]»

**Остальные поля:**
- country: IDN — Page 1, Abstrak; Page 6, Metode — «generasi muda di Indonesia yang menggunakan AI dalam aktivitas sehari-hari [young people in Indonesia who use AI in daily activities]; fasih berbahasa Indonesi…»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 1, Abstract — «A quantitative method was employed using an online survey administered to 110 participants aged 18–29»
- clinical_group: NA — NA — «NA»
- age_mean: 21.31 — Page 8 — «rata-rata usia sebesar 21.31 tahun (SD = 3.14) [mean age 21.31 years (SD = 3.14)]»
- age_sd: 3.14 — Page 8 — «rata-rata usia sebesar 21.31 tahun (SD = 3.14)»
- age_min: 18 — Page 8 — «berjumlah 110 orang dengan rentang usia 18–29 tahun [110 people aged 18–29]»
- age_max: 29 — Page 8 — «berjumlah 110 orang dengan rentang usia 18–29 tahun [110 people aged 18–29]»
- pct_female: 60 — Page 8 — «partisipan perempuan berjumlah 66 orang (60%), sedangkan partisipan laki-laki berjumlah 44 orang (40%) [66 female (60%), 44 male (40%)]»
- mode: online — Page 1, Abstrak — «metode survei secara daring dengan 110 partisipan [online survey method with 110 participants]»
- attention_checks: yes — Page 6, Prosedur Penelitian — «data yang terkumpul akan diperiksa kelengkapan dan kelayakannya. Respons yang tidak lengkap atau tidak memenuhi kriteria inklusi akan dikeluarkan. [collected d…»
- pub_status: journal — Page 1, header — «Jurnal ExperientiaVolume 14, Nomor (1) Juni 2026»
- language: Indonesian (Bahasa Indonesia), with an English abstract — Page 1 — «Ketergantungan pada Artificial Intelligence, Tingkat Loneliness, dan Dampaknya terhadap Psychological Well-Being Generasi Muda»
- funding_coi: NR (no funding or conflict-of-interest statement in the text) — NA — «NR»
- notes: Borderline: attention_checks coded yes only because of a stated rule to exclude incomplete/ineligible responses (plus boxplot outlier removal). No attention items or careless-responding screening are reported. The DAI is described as a 16-item, 4-point Indonesian adaptation (Yuliani et al., 2025) with five aspects. That does not match the 5-item Morales-García original, and some items were dropped after item analysis. Table 2 reports correlations for five DAI dimensions; these are not extracted because the job's instrument list gives a total score only.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive (non-probability) sampling via an online survey. — Page 5, Desain Penelitian — «teknik sampel yang akan digunakan adalah purposive sampling»
2. отклик: **unclear** — No response rate is reported. — NA — «NR»
3. валидная шкала зависимости от ИИ: **yes** — Published instrument (Morales-García et al., 2024, development and validation), adapted to Indonesian by Yuliani et al. (2025). Caveat: the 16-item version differs from the 5-item original, and items were eliminated in … — Page 6, Instrumen Penelitian — «Dependance on Artificial Intelligence Scale (DAI). Skala ini dikembangkan oleh Garcia (2024) dan diadaptasi oleh Yuliani et.al., (2025).»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.842 in this sample. — Page 6 — «Pada penelitian ini, hasil uji reliabilitas menunjukkan nilai Cronbach’s Alpha sebesar 0.842.»
5. валидные шкалы коррелятов: **yes** — Published instruments: UCLA Loneliness Scale Version 3 (Indonesian adaptation) and Ryff PWB 18-item short form (Indonesian adaptation). — Page 7, Instrumen Penelitian — «UCLA Loneliness Scale Version 3 (UCLA-LS3) yang dikembangkan oleh Russel (1996) ... Ryff’s Psychological Well-Being Scale–Short Form. Skala ini terdiri dari 18…»
6. качество данных: **yes** — Stated rule to exclude incomplete or ineligible responses, plus outlier exclusion. Borderline: no attention checks. — Page 6, Prosedur Penelitian; Page 8 — «Respons yang tidak lengkap atau tidak memenuhi kriteria inklusi akan dikeluarkan.»

Правки:
- rob_6 = unclear # only incomplete/ineligible forms and 2 boxplot outliers excluded (p.6, p.8); no attention checks or careless-response screen
- attention_checks = NR # no attention checks or explicit invalid-response rules reported
- # note: Table 2 values (.091, -.100) verified against OLS identities from Table 1 SDs and Table 3 (R=.481, R2=.231, VIF=1.008); 16-item adaptation currently mapped to DAI

Проверено: да

---

## ST128 · Brailovskaia 2026 · Computers in Human Behavior

Основной отчёт R0397: [текст](../../fulltext/text/R0397.txt) · [PDF](../../fulltext/pdf/R0397.pdf) — «Comparing AI chatbot users and non-users in Germany: Reasons for use, addictive AI chatbot use, mental health, and loneliness» — [DOI](https://doi.org/10.1016/j.chb.2026.109199)
Не выписано ИИ: AI chatbot non-users (n = 3,583) from the same panel survey were left out. They never used AI chatbots and did not complete the addictive AI chatbot use measure, so they appear only in the MANCOVA comparing users with non-users (Table 3).
Расхождения в тексте: The text and Table 5 agree: addictive use correlates positively with depression, anxiety and stress, and non-significantly with life satisfaction (text p = .308; Table 5 -.017). The text (p. 8) says "The correlation of AI chatbot use with life satisfaction"; this means addictive AI chatbot use. Fig. 2 gives only unstandardized mediation paths (not extracted). Table 2 also correlates addictive use with use frequency for private and work purposes and with 14 other use reasons. These do not fit any dictionary construct and are not extracted, apart from 'Escape from negative emotions' (escapism_motive). The article dates (received 2026, volume 187 (2027)) do not matter here; data were collected in Sep–Nov 2025.
Заметка ИИ: One eligible sample with six effects. Reviewer check points: (1) rob_3 is rated 'no' because the adapted BSMAS has not been validated for AI, though the parent BSMAS has a published validation. (2) The escapism_motive row uses a single study-specific item, which drives rob_5 = 'no'. (3) All mental health correlates are single-item measures, so no sample alphas are available.

### ST128-1 · German Mental Health Panel, AI chatbot users, DEU, n=3,729
Отчёты: R0397 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | BERGEN_ADAPTED · total (T1) | **depression** · DAS-B depression bubble (single item) | pearson | **.176** | **3729** | 1 | Page 8, Table 5 | «(1) Depression Symptoms / .560** / .535** / −.442** / .489** / .176**» |
| E2 | BERGEN_ADAPTED · total (T1) | **anxiety** · DAS-B anxiety bubble (single item) | pearson | **.206** | **3729** | 1 | Page 8, Table 5 | «(2) Anxiety Symptoms / .475** / −.418** / .495** / .206**» |
| E3 | BERGEN_ADAPTED · total (T1) | **stress** · DAS-B stress bubble (single item) | pearson | **.082** | **3729** | 1 | Page 8, Table 5 | «(3) Stress Symptoms / −.338** / .378** / .082**» |
| E4 | BERGEN_ADAPTED · total (T1) | **wellbeing** · Life Satisfaction Bubble (LS-B; based on SWLS) | pearson | **-.017** | **3729** | 1 | Page 8, Table 5 | «(4) Life Satisfaction / −.407** / −.017» |
| E5 | BERGEN_ADAPTED · total (T1) | **loneliness** · Single loneliness item (EQLS), recoded | pearson | **.198** | **3729** | 1 | Page 8, Table 5 | «(5) Loneliness / .198**» |
| E6 | BERGEN_ADAPTED · total (T1) | **escapism_motive** · Frequency of AI chatbot use for the reason 'Escape from neg… | pearson | **.702** | **3729** | 1 | Page 5, Table 2 | «Escape from negative emotions / 1.62 (1.35) / 1–7 / .264** / .164** / .702**» |

- E1: α ИИ .92, α коррелята NR; заметка: Column (6) = Addictive AI Chatbot Use
- E2: α ИИ .92, α коррелята NR; заметка: Column (6) = Addictive AI Chatbot Use
- E3: α ИИ .92, α коррелята NR; заметка: Column (6) = Addictive AI Chatbot Use
- E4: α ИИ .92, α коррелята NR; заметка: Non-significant (p = .308 per text)
- E5: **направление: as named (recoded so that higher = more loneliness)**; α ИИ .92, α коррелята NR; заметка: Single-item measure
- E6: α ИИ .92, α коррелята NR; заметка: Last column = Addictive AI Chatbot use. Possible overlap with BSMAS Item 3. The text (p. 6) gives r = .660 when Item 3 is removed from the score; that is not the total score, so it is not extracted as a row.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.66 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 3729** — Page 8, Table 5 notes — «Notes. N = 3,729; **p < .001.»
- **population: general_adults** — Page 4, 2.1 — «growing number of participants from the German residential population aged 18 years and above»
- **sampling: quota or online panel** — Page 4, 2.1 — «Although the panel had not yet achieved representativeness of the German population at that time... we invited all panel members to participate in the present survey»
- **ai_system: general_chatbot** — Page 4, 2.1 — «AI chatbot use has been defined as using AI chatbots (e.g., ChatGPT, Claude, Gemini) in everyday life for private purposes and/or work purposes»

**Остальные поля:**
- country: DEU — Page 3, 2.1 — «Data of the present study were collected by an online survey from September to November 2025 via the German Mental Health Panel.»
- data_years: 2025 — Page 3, 2.1 — «collected by an online survey from September to November 2025 via the German Mental Health Panel»
- design: cross-sectional — Page 8, 4.1 — «Due to the cross-sectional study design, we cannot conclude whether this difference is caused by AI chatbot use»
- clinical_group: NA — NA — «NA»
- age_mean: 42.23 — Page 4, Table 1 — «Age (years) M (SD; Min–Max) 42.23 (13.33; 18–90)»
- age_sd: 13.33 — Page 4, Table 1 — «42.23 (13.33; 18–90)»
- age_min: 18 — Page 4, Table 1 — «42.23 (13.33; 18–90)»
- age_max: 90 — Page 4, Table 1 — «42.23 (13.33; 18–90)»
- pct_female: 57.9 — Page 4, Table 1 — «Women 2,159 (57.9)»
- mode: online — Page 3, 2.1 — «collected by an online survey»
- attention_checks: yes — Page 4, 2.1 — «Five of them were included in the present study. Participants who provided a wrong answer to at least three of the five attention-check items were automaticall…»
- pub_status: journal — Page 1 — «Computers in Human Behavior 187 (2027) 109199»
- language: English — Full text — «Comparing AI chatbot users and non-users in Germany: Reasons for use, addictive AI chatbot use, mental health, and loneliness»
- funding_coi: Funded by Federal Ministry of Research, Technology and Space (BMFTR; grant 01 EE2502H), Ruhr-Universität Bochum, and FBZ within DZPG; competing interests: none — Page 12, Funding; Declaration of competing interest — «funded by the Federal Ministry of Research, Technology and Space (BMFTR; grant 01 EE2502H), the Ruhr-Universit¨at Bochum (RUB), and the Mental Health Research …»
- notes: Only the AI chatbot user group (n=3,729) completed the addictive AI chatbot use measure (BSMAS adapted, 'social media' replaced by 'AI chatbot'). Depression, anxiety, stress (DAS-B) and life satisfaction (LS-B) are single visual 'bubble' items; loneliness is one EQLS item, recoded so that higher = lonelier. The escapism correlate is one study-specific use-reason item ('Escape from negative emotions', rated 1 = never to 7 = always). It may overlap with BSMAS Item 3 (mood modification); without Item 3, r = .660.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Volunteer online panel that is not representative; all members were invited (not a probability sample) — Page 11, 4.4 — «the German Mental Health Panel had not achieved representativeness for the German population, and our sample is limited to people who voluntarily participate i…»
2. отклик: **no** — Response rate 33.2%; non-responders not compared — Page 4, 2.1 — «The response rate after cleaning and removing incomplete data sets was 33.2%.»
3. валидная шкала зависимости от ИИ: **no** — BSMAS adapted by swapping in 'AI chatbot'. The parent BSMAS is validated, but the AI adaptation has no psychometric validation, and the authors say its validity cannot be ensured. Reviewer may prefer 'yes' based on the … — Page 11, 4.4 — «we adapted the BSMAS by replacing the term “social media” by the term “AI chatbot” in the present study... we cannot ensure the validity of this adaptation.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .92 in this sample — Page 5, 2.2.2 — «The current scale reliability was α = .92.»
5. валидные шкалы коррелятов: **no** — DAS-B and LS-B have published validations, and the loneliness item comes from the EQLS. The escapism correlate, however, is one item from a reasons list the study's own experts developed, with no psychometric evidence. — Page 5, 2.2.2 — «This list has been previously developed in a four-step process... The final list included 15 reasons that were established through a consensus among all four e…»
6. качество данных: **yes** — Minimum response time rule and five attention-check items with an exclusion rule — Page 4, 2.1 — «minimal response time that has been set on 3 min... Participants who provided a wrong answer to at least three of the five attention-check items were automatic…»

Правки:
- 

Проверено: да

---

## ST129 · Carter 2026 · Computers in Human Behavior Artificial Humans

Основной отчёт R0441: [текст](../../fulltext/text/R0441.txt) · [PDF](../../fulltext/pdf/R0441.pdf) — «Understanding problematic AI companion use through escapism and resilience» — [DOI](https://doi.org/10.1016/j.chbah.2026.100308)
Расхождения в тексте: Weekly hours mean: text gives 3.76 (p.3, 3.2.4), Table 2 gives 3.75. The Methods say the 12 s-IAT items are a single higher-order construct, but PLSpredict reports Q2predict for "both problematic-use dimensions (Control = .115; Craving = .156)" (p.4), so the dimensions may have been modelled separately. No subscale correlations are reported. Resilience (BRS) correlates −.055 with problematic use in Table 2 but has a path β = −.182 in the PLS model. Resilience is not a construct in the dictionary, so it was not extracted. Fig. 2 (interaction plot) and Fig. 3 (PLS-SEM results) contain no zero-order coefficients to extract.
Заметка ИИ: One effect was extracted: problematic AI-character use (adapted s-IAT, total) with escapism motive (adapted MOGQ Escapism), r = .318. Table 2 is a Fornell-Larcker table from SmartPLS: the diagonal is √AVE, .734 = √.539. Its off-diagonal values are therefore treated as latent-variable correlations; the reviewer should confirm this. Age, gender, relationship status, weekly hours and resilience fall outside the construct dictionary.

### ST129-1 · AI-companion community users (Reddit/Discord), international, n=308
Отчёты: R0441 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | IAT_ADAPTED · total (T4) | **escapism_motive** · Adapted MOGQ Escapism subscale (escape motive for chatting … | latent | **.318** | **308** | 1 | Page 5, Table 2 | «5 Problematic Use / 2.26 / .86 / .050 / .059 / −.155 / −.096 / .734 ... 6 Escapism / 2.06 / .97 / .063 / −.021 / −.031 / .026 / .318**» |

- E1: α ИИ .922, α коррелята .799; заметка: Table 2 is a Fornell-Larcker table (√AVE on the diagonal) from PLS-SEM, so the value is coded as a latent correlation. No separate observed Pearson r is reported.

**Ключевые поля выборки:**
- **n_analysed: 308** — Page 3, 3.1 — «Missing data were handled through listwise deletion, resulting in 308 complete responses.»
- **population: general_adults** — Page 3, 3.1 — «Eligible individuals were at least 18 years old and had interacted with an AI companion chatbot within the past 30 days.»
- **sampling: convenience** — Page 3, 3.1 — «Participants were recruited through English-speaking AI companion communities on Reddit and Discord.»
- **ai_system: ai_companion** — Page 3, 3.1 — «Recruitment focused on active channels dedicated to Replika, CharacterAI, JanitorAI, HammerAI, and SecretsAI.»

**Остальные поля:**
- country: NR — Page 3, 3.1 Sample and procedure — «Although recruitment was international, most respondents were English-speaking users across global time zones.»
- data_years: NR — Page 3, 3.1 — «Participants were recruited through English-speaking AI companion communities on Reddit and Discord.»
- design: cross-sectional — Page 6, 5. Limitations — «First, the cross-sectional design and small effect sizes provide early rather than definitive evidence.»
- clinical_group: NA — NA — «NA»
- age_mean: 25.64 — Page 3, 3.1 — «Ages ranged from 19 to 60, with an average of 25.64 (SD = 6.29).»
- age_sd: 6.29 — Page 3, 3.1 — «with an average of 25.64 (SD = 6.29)»
- age_min: 19 — Page 3, 3.1 — «Ages ranged from 19 to 60»
- age_max: 60 — Page 3, 3.1 — «Ages ranged from 19 to 60»
- pct_female: 24 — Page 3, 3.1 — «The final sample included 225 males (73%), 73 females (24%), and 10 nonbinary or other participants (3%).»
- mode: online — Page 3, 3.1 — «participants completed a Qualtrics survey»
- attention_checks: NR — Page 3, 3.1 — «Missing data were handled through listwise deletion, resulting in 308 complete responses.»
- pub_status: journal — Page 1, header — «Computers in Human Behavior: Artificial Humans 8 (2026) 100308»
- language: English — Page 1 — «Understanding problematic AI companion use through escapism and resilience»
- funding_coi: No external funding; no competing interests declared — Page 7, Funding statement; Declaration of competing interest — «This research received no external funding.»
- notes: Participants were highly engaged users from platform-specific communities; 73% were male. There were no incentives. Analysis used PLS-SEM in SmartPLS. Gender was coded male = 1. The number of responses before listwise deletion is not reported, so a response rate cannot be computed.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited online through Reddit and Discord communities. — Page 3, 3.1 — «Participants were recruited through English-speaking AI companion communities on Reddit and Discord.»
2. отклик: **unclear** — Neither a response rate nor the number of people who started the survey is reported. — Page 3, 3.1 — «Missing data were handled through listwise deletion, resulting in 308 complete responses.»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from the s-IAT, which has a published validation (Pawlikowski et al., 2013). This report also gives loadings, CR, AVE and Fornell-Larcker discriminant validity for the adapted scale. — Page 3, 3.2.1; Page 4, 3.3.1 — «The s-IAT is a validated short form of Young's (1998) Internet Addiction Test ... Items were adapted by replacing general internet-use language with AI-charact…»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha = .922 in this sample. — Page 3, 3.2.1 — «The adapted scale demonstrated strong internal reliability (α = .922).»
5. валидные шкалы коррелятов: **yes** — The extracted correlate (escapism) uses the published MOGQ Escapism subscale, with the referent minimally changed to AI companions. — Page 3, 3.2.2 — «Escapism was assessed using the adapted Escapism subscale of the Motives for Online Gaming Questionnaire (MOGQ) (Demetrovics et al., 2011).»
6. качество данных: **unclear** — Only listwise deletion of missing data is reported; there are no attention checks and no careless-responding screening. — Page 3, 3.1 — «Missing data were handled through listwise deletion, resulting in 308 complete responses.»

Правки:
- 

Проверено: да

---

## ST130 · Chai 2026 · BMC Psychology

Основной отчёт R0455: [текст](../../fulltext/text/R0455.txt) · [PDF](../../fulltext/pdf/R0455.pdf) — «The double-edged sword of generative AI dependence: scale development and its curvilinear impact on employee innovation» — [DOI](https://doi.org/10.1186/s40359-026-05530-1)
Не выписано ИИ: Study 1 (n=24 interviews): qualitative, no quantitative measures. Study 2 Round 1 (n=233, Credamo, CITC), Round 2 (n=271, EFA) and Round 3 (n=269, CFA): scale-development samples with the GenAID items only; no correlations with eligible correlate measures reported.
Лонгитюд (для описания): Study 3 used a three-wave time-lagged design four weeks apart (T1: GenAI dependence and mindfulness; T2: thriving at work; T3: innovation performance). Each construct was measured only once, so there are no cross-lagged paths. The main analyses are quadratic regressions: GenAID² on thriving B = -0.34 and on innovation B = -0.45, with mindfulness moderating the curve (X²×W B = 0.11). The only eligible correlate (mindfulness) was measured at the same occasion as GenAI dependence (T1).
Расхождения в тексте: The text (p.16) says GenAID, thriving, innovation and mindfulness are all significantly correlated, which matches Table S12 (GenAID–mindfulness 0.26**). The supplement text has notes that belong to other supplementary tables. The Table S3 note says every category appeared in "at least five of the nine represented sectors", but the main text (p.8) says "at least four of the represented sectors". Study 2 EFA was run on 32 items, but Bartlett's test is reported as χ²(190), which matches 20 items (32 items would give df = 496). Supplementary Tables S9 (HTMT/reliability), S10 and S11 (six-factor model, which would include latent correlations between GenAID dimensions and mindfulness) were not in the provided text. The reviewer should check them for latent or dimension-level correlations with mindfulness. Figures 2–4 show model-implied curves only; no correlations were extracted from figures.
Заметка ИИ: One eligible sample (Study 3, n = 342) with one effect: GenAID total × MAAS-5 mindfulness, r = 0.26. The Table S12 value comes from supplement text retrieved separately and should be checked against the original ESM file.

### ST130-1 · Study 3: employees of seven enterprises in Guangdong, China (three-wave time-lagged), n=342
Отчёты: R0455 (main; includes supplementary Table S12)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R0455_1 · total (T2) | **mindfulness** · MAAS-5 (Mindful Attention Awareness Scale, 5-item short for… | pearson | **0.26** | **342** | 1 | R0455 Supplement, Table S12 (row 8, column 6) | «8.Mindfulness / 3.46 / 0.63 / 0.01 / -0.03 / 0.05 / 0.07 / 0.03 / 0.26** / 0.32** / (0.92)» |

- E1: α ИИ 0.87, α коррелята 0.92; заметка: Both measures from T1. Value from supplementary Table S12 (retrieved supplement text; verify against the ESM file). Correlation type not stated; assumed Pearson. Matrix gives two decimals.

**Ключевые поля выборки:**
- **n_analysed: 342** — R0455 Supplement, Table S12 note; p.14 — «Notes: N=342. GenAID = GenAI dependence; TW = Thriving at work; IP = Innovation performance.»
- **population: employees** — p.14, Participants and procedure — «Most participants were non-managerial employees (61.40%), followed by junior managers (27.49%)»
- **sampling: convenience** — p.14, Participants and procedure — «Using the Credamo online platform, participants were recruited internally through a general announcement distributed by the human resources department ... This procedure yielded a purposive sample»
- **ai_system: general_chatbot** — p.14, Participants and procedure — «an initial screening question assessed whether participants used GenAI in their daily job ... 78.9% reported using GenAI tools daily»

**Остальные поля:**
- country: CHN — p.14, Participants and procedure — «This study collaborated with seven enterprises spanning three sectors in Guangdong Province, China»
- data_years: NR — p.14; p.23 — «Received: 6 June 2026 / Accepted: 1 September 2026»
- design: panel — p.14, Participants and procedure — «a three-wave time-lagged design was implemented, with each wave spaced four weeks apart. Because each construct was measured once»
- clinical_group: NA — NA — «NA»
- age_mean: 29.33 — p.14, Participants and procedure — «The final sample had a mean age of 29.33 years (SD = 6.72)»
- age_sd: 6.72 — p.14, Participants and procedure — «The final sample had a mean age of 29.33 years (SD = 6.72)»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 56.14 — p.14, Participants and procedure — «included 192 females (56.14%)»
- mode: online — p.14, Participants and procedure — «Using the Credamo online platform ... provided online informed consent»
- attention_checks: yes — p.14, Participants and procedure — «After removing 14 invalid cases exhibiting patterned responding or failing attention check items, the final sample comprised 342 valid responses.»
- pub_status: journal — p.1, header — «BMC Psychology ... (2026) 14:1748»
- language: English — p.1-25 — «The double-edged sword of generative AI dependence: scale development and its curvilinear impact on employee innovation»
- funding_coi: Funded by Zhongkai University of Agriculture and Engineering (grant KA23YY318A3); authors declare no competing interests — p.22 Funding; p.23 Competing interests — «This research was funded by Zhongkai University of Agriculture and Engineering, grant number KA23YY318A3. ... The authors declare no competing interests.»
- notes: GenAI dependence and mindfulness both measured at T1; thriving at work at T2; innovation performance at T3. Only GenAID total x mindfulness maps to a dictionary key. Not extracted: thriving at work (Porath et al., vitality + learning; r = 0.38, T1-T2 lagged) because it is a work-specific thriving state with no clear dictionary key (reviewer may consider 'wellbeing'); innovation performance (no key). Subscale-level correlations with mindfulness are not reported in available text (Table S9/S10 not provided). Design coded 'panel' although it is a time-lagged design with each construct measured o…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive/convenience sample of employees recruited via HR announcements in seven enterprises using the Credamo platform. — p.14, Participants and procedure — «Using the Credamo online platform, participants were recruited internally through a general announcement ... This procedure yielded a purposive sample»
2. отклик: **unclear** — Initial participation rate among invited employees not reported; retention T1 to T3 was 85.07% and drop-outs were compared with retained participants (no significant differences). — p.14, Participants and procedure — «The 342 of 402 employees retained across all three waves represent a retention rate of 85.07%. ... none of the comparisons was significant (all ps > 0.26»
3. валидная шкала зависимости от ИИ: **yes** — GenAID Scale developed and validated in this report (Study 2: CITC, EFA, CFA, CVI, omega, HTMT). — p.15, Measures; p.9-11, Study 2 — «This variable was measured using the 20-item scale developed in Study 2.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.87 for the total scale in the Study 3 sample. — p.15, Measures — «The Cronbach's alpha of the overall scale was 0.87.»
5. валидные шкалы коррелятов: **yes** — Mindfulness measured with published MAAS-5 short form (Van Dam et al.; Brown & Ryan). — p.15, Measures — «five-item short form of the Mindful Attention Awareness Scale (MAAS-5), derived through item response theory analysis of the original 15-item MAAS»
6. качество данных: **yes** — Attention check items and patterned-responding screening applied. — p.14, Participants and procedure — «After removing 14 invalid cases exhibiting patterned responding or failing attention check items»

Правки:
- 

Проверено: да

---

## ST131 · Deng 2026 · Acta psychologica

Основной отчёт R0585: [текст](../../fulltext/text/R0585.txt) · [PDF](../../fulltext/pdf/R0585.pdf) — «Validation of the generative artificial intelligence dependency scale among Chinese college students.» — [DOI](https://doi.org/10.1016/j.actpsy.2026.107760)
Не выписано ИИ: Pretest sample (n = 40) used only to check item comprehension; it reports no correlations (p. 3, 2.1). The 4-week retest subsample (290 valid) belongs to the main sample and reports only test-retest ICCs. Samples 1 and 2 are random halves of the same recruitment and were combined (n = 986) for the extracted correlations.
Лонгитюд (для описания): NA. The study is cross-sectional. The only repeated measure is a 4-week retest of GAIDS (n = 290), reported as ICCs: total 0.851; subscales 0.628, 0.778 and 0.788. No cross-lagged or between-occasion correlations with correlates are reported.
Расхождения в тексте: 1) The abstract says the GAIDS total correlates positively with AI addiction and all five Big Five traits at 'r = 0.17–0.75'. Table 4 gives a total-score range of 0.141 (Extraversion) to 0.746 (AI Addiction), so the lower bound disagrees; table values were used. 2) Section 3.4 lists significant correlations with Openness, Agreeableness, Neuroticism and Conscientiousness but leaves out Extraversion, while the abstract includes it. In Table 4, Extraversion correlates significantly with the total (0.141**) but not with Cognitive Distress (0.046). 3) Table 4 has unusual inter-trait values (Conscientiousness–Extraversion 0.798; Neuroticism positively correlated with Agreeableness 0.502, Conscientiousness 0.355 and Extraversion 0.344), and all traits correlate positively with AI dependence, which differs from the original scale study. Possible scoring or labelling problems (e.g., reverse-keye…
Заметка ИИ: One sample with 25 effect rows: 5 exposures (GAIDS total, 3 GAIDS subscales, and GAA coded as DAI) × 5 Big Five traits. The only per-scale CBF-PI-15 reliability is a range (0.764–0.889), so correlate_alpha is NR.

### ST131-1 · Four universities, Heilongjiang Province, CHN, college students (n = 986)
Отчёты: R0585 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GAIDS · total (T1) | **openness** · CBF-PI-15 Openness | pearson | **0.211** | **986** | 1 | Page 6, Table 4 | «Openness / 0.211** / 0.105** / 0.195** / 0.241** / 0.234**» |
| E2 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **openness** · CBF-PI-15 Openness | pearson | **0.105** | **986** | 1 | Page 6, Table 4 | «Openness / 0.211** / 0.105** / 0.195** / 0.241** / 0.234**» |
| E3 | GAIDS · Negative consequences (4 items) (T1) | **openness** · CBF-PI-15 Openness | pearson | **0.195** | **986** | 1 | Page 6, Table 4 | «Openness / 0.211** / 0.105** / 0.195** / 0.241** / 0.234**» |
| E4 | GAIDS · Withdrawal (4 items) (T1) | **openness** · CBF-PI-15 Openness | pearson | **0.241** | **986** | 1 | Page 6, Table 4 | «Openness / 0.211** / 0.105** / 0.195** / 0.241** / 0.234**» |
| E5 | DAI · total (T4) | **openness** · CBF-PI-15 Openness | pearson | **0.234** | **986** | 1 | Page 6, Table 4 | «Openness / 0.211** / 0.105** / 0.195** / 0.241** / 0.234**» |
| E6 | GAIDS · total (T1) | **neuroticism** · CBF-PI-15 Neuroticism | pearson | **0.331** | **986** | 1 | Page 6, Table 4 | «Neuroticism / 0.331** / 0.219** / 0.314** / 0.331** / 0.344** / 0.504**» |
| E7 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **neuroticism** · CBF-PI-15 Neuroticism | pearson | **0.219** | **986** | 1 | Page 6, Table 4 | «Neuroticism / 0.331** / 0.219** / 0.314** / 0.331** / 0.344** / 0.504**» |
| E8 | GAIDS · Negative consequences (4 items) (T1) | **neuroticism** · CBF-PI-15 Neuroticism | pearson | **0.314** | **986** | 1 | Page 6, Table 4 | «Neuroticism / 0.331** / 0.219** / 0.314** / 0.331** / 0.344** / 0.504**» |
| E9 | GAIDS · Withdrawal (4 items) (T1) | **neuroticism** · CBF-PI-15 Neuroticism | pearson | **0.331** | **986** | 1 | Page 6, Table 4 | «Neuroticism / 0.331** / 0.219** / 0.314** / 0.331** / 0.344** / 0.504**» |
| E10 | DAI · total (T4) | **neuroticism** · CBF-PI-15 Neuroticism | pearson | **0.344** | **986** | 1 | Page 6, Table 4 | «Neuroticism / 0.331** / 0.219** / 0.314** / 0.331** / 0.344** / 0.504**» |
| E11 | GAIDS · total (T1) | **agreeableness** · CBF-PI-15 Agreeableness | pearson | **0.511** | **986** | 1 | Page 6, Table 4 | «Agreeableness / 0.511** / 0.422** / 0.491** / 0.445** / 0.442** / 0.466** / 0.502**» |
| E12 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **agreeableness** · CBF-PI-15 Agreeableness | pearson | **0.422** | **986** | 1 | Page 6, Table 4 | «Agreeableness / 0.511** / 0.422** / 0.491** / 0.445** / 0.442** / 0.466** / 0.502**» |
| E13 | GAIDS · Negative consequences (4 items) (T1) | **agreeableness** · CBF-PI-15 Agreeableness | pearson | **0.491** | **986** | 1 | Page 6, Table 4 | «Agreeableness / 0.511** / 0.422** / 0.491** / 0.445** / 0.442** / 0.466** / 0.502**» |
| E14 | GAIDS · Withdrawal (4 items) (T1) | **agreeableness** · CBF-PI-15 Agreeableness | pearson | **0.445** | **986** | 1 | Page 6, Table 4 | «Agreeableness / 0.511** / 0.422** / 0.491** / 0.445** / 0.442** / 0.466** / 0.502**» |
| E15 | DAI · total (T4) | **agreeableness** · CBF-PI-15 Agreeableness | pearson | **0.442** | **986** | 1 | Page 6, Table 4 | «Agreeableness / 0.511** / 0.422** / 0.491** / 0.445** / 0.442** / 0.466** / 0.502**» |
| E16 | GAIDS · total (T1) | **conscientiousness** · CBF-PI-15 Conscientiousness | pearson | **0.186** | **986** | 1 | Page 6, Table 4 | «Conscientiousness / 0.186** / 0.073* / 0.190** / 0.212** / 0.194** / 0.347**» |
| E17 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **conscientiousness** · CBF-PI-15 Conscientiousness | pearson | **0.073** | **986** | 1 | Page 6, Table 4 | «Conscientiousness / 0.186** / 0.073* / 0.190** / 0.212** / 0.194** / 0.347**» |
| E18 | GAIDS · Negative consequences (4 items) (T1) | **conscientiousness** · CBF-PI-15 Conscientiousness | pearson | **0.190** | **986** | 1 | Page 6, Table 4 | «Conscientiousness / 0.186** / 0.073* / 0.190** / 0.212** / 0.194** / 0.347**» |
| E19 | GAIDS · Withdrawal (4 items) (T1) | **conscientiousness** · CBF-PI-15 Conscientiousness | pearson | **0.212** | **986** | 1 | Page 6, Table 4 | «Conscientiousness / 0.186** / 0.073* / 0.190** / 0.212** / 0.194** / 0.347**» |
| E20 | DAI · total (T4) | **conscientiousness** · CBF-PI-15 Conscientiousness | pearson | **0.194** | **986** | 1 | Page 6, Table 4 | «Conscientiousness / 0.186** / 0.073* / 0.190** / 0.212** / 0.194** / 0.347**» |
| E21 | GAIDS · total (T1) | **extraversion** · CBF-PI-15 Extraversion | pearson | **0.141** | **986** | 1 | Page 6, Table 4 | «Extraversion / 0.141** / 0.046 / 0.144** / 0.168** / 0.167** / 0.333**» |
| E22 | GAIDS · Cognitive preoccupation (3 items; one report call… (T2) | **extraversion** · CBF-PI-15 Extraversion | pearson | **0.046** | **986** | 1 | Page 6, Table 4 | «Extraversion / 0.141** / 0.046 / 0.144** / 0.168** / 0.167** / 0.333**» |
| E23 | GAIDS · Negative consequences (4 items) (T1) | **extraversion** · CBF-PI-15 Extraversion | pearson | **0.144** | **986** | 1 | Page 6, Table 4 | «Extraversion / 0.141** / 0.046 / 0.144** / 0.168** / 0.167** / 0.333**» |
| E24 | GAIDS · Withdrawal (4 items) (T1) | **extraversion** · CBF-PI-15 Extraversion | pearson | **0.168** | **986** | 1 | Page 6, Table 4 | «Extraversion / 0.141** / 0.046 / 0.144** / 0.168** / 0.167** / 0.333**» |
| E25 | DAI · total (T4) | **extraversion** · CBF-PI-15 Extraversion | pearson | **0.167** | **986** | 1 | Page 6, Table 4 | «Extraversion / 0.141** / 0.046 / 0.144** / 0.168** / 0.167** / 0.333**» |

- E1: α ИИ 0.932, α коррелята NR; заметка: CBF-PI-15 alphas reported only as a range (0.764-0.889) across dimensions and total
- E2: α ИИ 0.804, α коррелята NR; заметка: Report labels this subscale 'Cognitive Distress'
- E3: α ИИ 0.844, α коррелята NR
- E4: α ИИ 0.948, α коррелята NR; заметка: Report labels this subscale 'Avoidance Tendencies'
- E5: α ИИ 0.837, α коррелята NR; заметка: Exposure is the 'AI Addiction' (GAA) column, mapped to DAI per the job list; the report attributes the GAA to Cao et al. (2020), 3 items
- E6: α ИИ 0.932, α коррелята NR
- E7: α ИИ 0.804, α коррелята NR
- E8: α ИИ 0.844, α коррелята NR
- E9: α ИИ 0.948, α коррелята NR; заметка: Avoidance Tendencies column
- E10: α ИИ 0.837, α коррелята NR; заметка: AI Addiction (GAA) column, mapped to DAI
- E11: α ИИ 0.932, α коррелята NR
- E12: α ИИ 0.804, α коррелята NR
- E13: α ИИ 0.844, α коррелята NR
- E14: α ИИ 0.948, α коррелята NR; заметка: Avoidance Tendencies column
- E15: α ИИ 0.837, α коррелята NR; заметка: AI Addiction (GAA) column, mapped to DAI
- E16: α ИИ 0.932, α коррелята NR
- E17: α ИИ 0.804, α коррелята NR
- E18: α ИИ 0.844, α коррелята NR
- E19: α ИИ 0.948, α коррелята NR; заметка: Avoidance Tendencies column
- E20: α ИИ 0.837, α коррелята NR; заметка: AI Addiction (GAA) column, mapped to DAI
- E21: α ИИ 0.932, α коррелята NR
- E22: α ИИ 0.804, α коррелята NR; заметка: Non-significant
- E23: α ИИ 0.844, α коррелята NR
- E24: α ИИ 0.948, α коррелята NR; заметка: Avoidance Tendencies column
- E25: α ИИ 0.837, α коррелята NR; заметка: AI Addiction (GAA) column, mapped to DAI

**Ключевые поля выборки:**
- **n_analysed: 986** — Page 6, Table 4 — «Correlation coefficients between the Generative AI Dependency Scale and various constructs (n = 986).»
- **population: university_students** — Page 3, 2.2 Participants — «512 freshmen (51.9%), 289 sophomores (29.3%), 92 juniors (9.3%), and 93 seniors (9.4%)»
- **sampling: convenience** — Page 3, 2.2 Participants — «This study employed convenience sampling to collect questionnaire data from four universities in Heilongjiang Province»
- **ai_system: general_chatbot** — Page 3-4, 2.3.1 — «The Generative Artificial Intelligence Dependence Scale (GAIDS) ... Higher ratings indicate a greater reliance on generative AI.»

**Остальные поля:**
- country: CHN — Page 3, 2.2 Participants — «collect questionnaire data from four universities in Heilongjiang Province between November and December 2025»
- data_years: 2025 — Page 3, 2.2 Participants — «between November and December 2025»
- design: validation study — Page 2, Introduction; Page 3, 2.2 — «this study aims to revise the recently developed Generative Artificial Intelligence Dependence Scale (GAIDS) into a Chinese version and test its reliability an…»
- clinical_group: NA — NA — «NA»
- age_mean: 19.05 — Page 3, 2.2 Participants — «The participants' ages varied from 17 to 25, with an average age of 19.05 ± 1.18 years.»
- age_sd: 1.18 — Page 3, 2.2 Participants — «with an average age of 19.05 ± 1.18 years»
- age_min: 17 — Page 3, 2.2 Participants — «The participants' ages varied from 17 to 25»
- age_max: 25 — Page 3, 2.2 Participants — «The participants' ages varied from 17 to 25»
- pct_female: 62.5 — Page 3, 2.2 Participants — «370 males (37.5%) and 616 females (62.5%)»
- mode: online — Page 3, 2.2 Participants — «Counselors from each college distributed the questionnaire link via WeChat groups.»
- attention_checks: yes — Page 3, 2.2 Participants — «Following the exclusion invalid responses with severe data gaps or incorrect responses to lie - detection items, 986 valid data points were obtained»
- pub_status: journal — Page 1 — «Acta Psychologica 270 (2026) 107760»
- language: English — Full text — «Validation of the generative artificial intelligence dependency scale among Chinese college students»
- funding_coi: Heilongjiang Province Philosophy and Social Science Research Planning Project (Grant No. 24EDC002); authors declare no competing interests — Page 7, Funding; Declaration of competing interest — «This research was supported by Research Department of Philosophy and Social Science Research Planning Project of Heilongjiang Province in China ... (Grant No. …»
- notes: Samples 1 (n = 491, EFA) and 2 (n = 495, CFA) are random splits of one recruitment and are treated as a single sample; Table 4 correlations use the combined n = 986. The report's subscale names map onto the job list as follows: 'Cognitive Distress' = Cognitive preoccupation; 'Negative Consequences' = Negative consequences; 'Avoidance Tendencies' (restlessness, unsettled, disconnected, frustrated items) = Withdrawal. The 'GAA' scale is coded as DAI per the job's instrument list. However, the report describes it as Cao et al. (2020), 3 items, 7-point, validated by Zhou & Zhang (2024), not as th…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited from four universities via WeChat links — Page 3, 2.2; Page 7, 4.2 — «This study employed convenience sampling to collect question­naire data from four universities in Heilongjiang Province»
2. отклик: **yes** — Reported response rate 75.6% (986 valid of 1305 sent), which is >= 60%. Note: the figure counts valid responses after exclusions. — Page 3, 2.2 — «A total of 1305 surveys were sent out. ... 986 valid data points were obtained (response rate: 75.6%).»
3. валидная шкала зависимости от ИИ: **yes** — GAIDS has a published development study (Goh et al., 2025), and this report validates the Chinese version (EFA, CFA, invariance) — Page 3, 2.3.1; Page 4, 3.3 — «The Generative Artificial Intelligence Dependence Scale (GAIDS) was translated from the English version developed by Adalia Goh et al. (2025).»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.932 for the total score (subscales 0.804-0.948); GAA alpha 0.837 — Page 5, 3.5.1; Table 5 — «The Cronbach's α coefficient of the total scale was 0.932, while the internal consistency coefficients for the three dimensions ... were 0.804, 0.844, and 0.948»
5. валидные шкалы коррелятов: **yes** — Big Five traits measured with the published CBF-PI-15 (Zhang et al., 2019) — Page 4, 2.3.3 — «The 15 - item Chinese Big Five Personality Inventory Brief Version (CBF - PI - 15) ... Developed by Zhang Xintong, Wang Mengcheng et al.»
6. качество данных: **yes** — Responses with severe data gaps or failed lie-detection items were excluded — Page 3, 2.2 — «Following the exclusion invalid responses with severe data gaps or incorrect responses to lie - detection items»

Правки:
- E5.exposure_family = ADHOC_R3484_2 # GAA is 3-item Cao/Zhou & Zhang (2024) scale (alpha=.837), not DAI (instruments.csv T1)
- E10.exposure_family = ADHOC_R3484_2 # GAA (3 items, Cao/Zhou & Zhang 2024), not DAI
- E15.exposure_family = ADHOC_R3484_2 # GAA (3 items, Cao/Zhou & Zhang 2024), not DAI
- E20.exposure_family = ADHOC_R3484_2 # GAA (3 items, Cao/Zhou & Zhang 2024), not DAI
- E25.exposure_family = ADHOC_R3484_2 # GAA (3 items, Cao/Zhou & Zhang 2024), not DAI
- # flag: all 5 CBF-PI-15 traits intercorrelate positively in Table 4 (e.g. Agreeableness-Neuroticism r=.502, Agreeableness-GAA r=.511); check Big Five reverse-keying in sensitivity

Проверено: да

---

## ST132 · Dezfouli 2026 · Journal of Adolescent and Youth Psychological Studies (JAYPS)

Основной отчёт R0598: [текст](../../fulltext/text/R0598.txt) · [PDF](../../fulltext/pdf/R0598.pdf) — «Explaining FOMO Symptoms Based on Maladaptive Perfectionism and Emotional Loneliness with Emphasis on the Mediating Role of Artificial Intelligence Dependency …»
Расхождения в тексте: (1) Section 2.3 says SPSS version 26, but the Results say SPSS version 27. (2) The AI-dependency scale is attributed to Huang et al. (2024) and described as 12 items with four 3-item subscales (range 12-60, M = 35.44). The job's instrument list maps it to the 5-item DAI (Morales-García et al., 2024), so the item count and structure do not match. The cited Iranian 'translation and standardization' (Shomali Ahmadabadi & Barkhordari Ahmadabadi, 2024) is listed in the references as an attitude-toward-AI questionnaire. (3) The variable is called 'Emotional loneliness', but the SELSA-S is described as including a social loneliness subscale, and the reported alpha (.89) and mean (62.69) suggest the full 15-item total. (4) Univariate and multivariate outliers were 'removed from the dataset' before path analysis, but the resulting n is not reported. It is unclear whether Table 1 is based on 250 …
Заметка ИИ: One sample, two effects: AI dependency total with loneliness (SELSA-S) and with FoMO. The reviewer should check whether the instrument maps to DAI, given the 12-item vs 5-item mismatch.

### ST132-1 · Female high school students (grades 10-12), Dezful, Iran, n=250
Отчёты: R0598 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **loneliness** · SELSA-S (Social and Emotional Loneliness Scale for Adults-S… | pearson | **0.678** | **250** | 1 | Page 7, Table 1 | «3. Artificial intelligence dependency / 35.44 / 7.352 / 0.646** / 0.678** / 1» |
| E2 | DAI · total (T4) | **fomo** · Fear of Missing Out Scale (Przybylski et al., 2013), 10 ite… | pearson | **0.627** | **250** | 1 | Page 7, Table 1 | «4. FoMO symptoms / 34.06 / 5.428 / 0.590** / 0.598** / 0.627** / 1» |

- E1: α ИИ 0.90, α коррелята 0.89; заметка: Labelled emotional loneliness, but the alpha reported is for the full SELSA-S and the mean (62.69; total range 15-105) suggests the 15-item total, which includes social loneliness. Outliers were removed before path analysis; n for the correlation table is not stated, so 250 is assumed.
- E2: α ИИ 0.90, α коррелята 0.85; заметка: Outliers were removed before path analysis; n for the correlation table is not stated, so 250 is assumed.

**Ключевые поля выборки:**
- **n_analysed: 250** — Page 6, 2.3 — «out of 270 distributed questionnaires, 250 complete and analyzable questionnaires were returned»
- **population: adolescents** — Page 5, 2.1 — «students had to be enrolled in the second cycle of secondary education, namely grades 10, 11, or 12»
- **sampling: convenience** — Page 5, 2.1 — «random sampling and access to the entire population were not possible. Therefore, convenience sampling was used in the present study.»
- **ai_system: ai_unspecified** — Page 6, 2.2; Page 12 — «assesses the extent of reliance on artificial intelligence to answer academic questions... receive emotional support... everyday choices»

**Остальные поля:**
- country: IRN — Page 5, 2.1 — «all female students enrolled in the second cycle of secondary schools in Dezful during the 2025–2026 academic year»
- data_years: 2025-2026 — Page 5, 2.1 — «enrolled in the second cycle of secondary schools in Dezful during the 2025–2026 academic year»
- design: cross-sectional — Page 11, Limitations — «the correlational and cross-sectional nature of the research design prevents causal inferences»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 100 — Page 5, 2.1 — «to examine the variables in a homogeneous group and control for gender effects, all participants had to be female»
- mode: paper — Page 6, 2.3 — «the research questionnaires were administered collectively to eligible students at the scheduled time in one 45-minute session... out of 270 distributed questi…»
- attention_checks: yes — Page 5, 2.1 — «if the response pattern indicated carelessness or lack of cooperation, such as selecting the same response option for all items, that questionnaire was exclude…»
- pub_status: journal — Page 1 — «Journal of Adolescent and Youth Psychological Studies Volume 7, Issue 10, pp 1-13»
- language: English — Full text — «Explaining FOMO Symptoms Based on Maladaptive Perfectionism and Emotional Loneliness»
- funding_coi: Personal funding, no institutional funding; authors declare no conflict of interest — Page 12, Funding; Declaration of Interest — «carried out independently with personal funding and without the financial support of any governmental or private institution... The authors of this article dec…»
- notes: Mode coded paper by inference (questionnaires distributed and returned in a group session in school); not stated explicitly. AI-dependence instrument is described as Huang et al. (2024), 12 items, four 3-item subscales (cognitive, emotional, communicative, decision-making needs), range 12-60. This does not match the 5-item DAI (Morales-García et al., 2024) in the job's instrument list; assigned DAI per job mapping, but reviewer should check. Only total score correlations reported. Maladaptive perfectionism (MPS) not in the construct dictionary and not extracted. Age not reported (grades 10-12…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample of female students from schools in one city — Page 5, 2.1 — «Therefore, convenience sampling was used in the present study.»
2. отклик: **yes** — 250 of 270 questionnaires returned complete (92.6%) — Page 6, 2.3 — «out of 270 distributed questionnaires, 250 complete and analyzable questionnaires were returned»
3. валидная шкала зависимости от ИИ: **unclear** — Instrument is attributed to Huang et al. (2024), a cross-lagged panel study rather than a validation study, and is described as 12 items/4 subscales, which does not match the 5-item DAI. The cited Iranian 'standardizati… — Page 6, 2.2; Page 13 references — «This questionnaire was developed and validated by Huang et al. (2024)... This instrument consists of 12 items and four 3-item subscales.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .90 in this sample — Page 6, 2.2 — «In the present study, the reliability of this questionnaire was calculated as 0.90.»
5. валидные шкалы коррелятов: **yes** — The FoMO Scale (Przybylski et al., 2013) and SELSA-S (DiTommaso et al., 2004) are both published instruments — Page 5-6, 2.2 — «Fear of Missing Out Scale (FoMO): This questionnaire was developed by Przybylski... Social and Emotional Loneliness Scale for Adults–Short Form (SELSA-S)»
6. качество данных: **yes** — Stated rule to exclude incomplete (>10% missing) and straightlining responses — Page 5, 2.1 — «if more than 10% of the items were left unanswered, they were excluded... selecting the same response option for all items, that questionnaire was excluded»

Правки:
- E1.exposure_family = ADHOC_R0598_1 # 12-item 4-subscale scale misattributed to Huang (2024), not 5-item DAI (requires ADHOC_R0598_1,total,T4 in instruments.csv)
- E2.exposure_family = ADHOC_R0598_1 # same misattributed 12-item scale, not DAI
- rob_3 = no # misattributed source instrument (Huang 2024 is 5 items; cited translation ref is attitude scale) with no sample CFA/EFA reported

Проверено: да

---

## ST133 · Dursun 2026 · SAGE Open

Основной отчёт R0653: [текст](../../fulltext/text/R0653.txt) · [PDF](../../fulltext/pdf/R0653.pdf) — «Afraid of AI, Addicted to AI: Unraveling the Fear–Dependency Paradox» — [DOI](https://doi.org/10.1177/21582440261490661)
Расхождения в тексте: The sample size differs between analyses. Table 1 has N=421 (335 male, 86 female). The t-tests use 230 males and 68 females (n=298 users). The MGA uses 177 males and 68 females (245). Table 9 has n=275 for the pair, with N=295 for AI addiction and 278 for Fear of AI. The ANOVA dfs imply about 296. The age groups in Table 1 add up to 521, not 421 (35-44 is listed as n=203 but 25.5%, which is about 107). The abstract calls the sample "working adults", but Methods say it includes users and non-users of AI, and 29.2% do not use AI tools. The SEM is said to explain 10.4% of variance, which equals r² of the total correlation. The text calls the factor "Sociotechnical Awareness" as protective (β=-0.225), but the factor is labelled Sociotechnical Blindness and its items measure concern. The Job Replacement factor in Table 2 includes a dependence item ("I fear I will become dependent on them"), …
Заметка ИИ: The main extractable effect is the total AI anxiety × DAI Pearson r = .322 (n=275). The gender-specific single-predictor betas for the Job Replacement subscale are included but flagged for the reviewer's decision.

### ST133-1 · Turkish adults/professionals, online survey, Turkey (N=421; correlation n=275)
Отчёты: R0653 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **ai_anxiety** · Artificial Intelligence Anxiety Scale (Wang & Wang, 2019; T… | pearson | **.322** | **275** | 1 | Page 14, Table 9 | «Fear of AI / Pearson Correlation / 1 / .322** / ... N / 278 / 275» |
| E2 | DAI · total (T4) | **ai_anxiety** · AI Anxiety Scale – Job Replacement (job displacement fear) … | beta_single_predictor | **0.360** | **177** | 1 | Page 8, Multi-Group Analysis | «For male respondents (n = 177), job displacement fear significantly predicted AI dependency (β = 0.360, p < .001, R2 = 0.130)» |
| E3 | DAI · total (T4) | **ai_anxiety** · AI Anxiety Scale – Job Replacement (job displacement fear) … | beta_single_predictor | **0.329** | **68** | 1 | Page 8, Multi-Group Analysis | «For female respondents (n = 68), the relationship was equally significant (β = 0.329, p = .006, R2 = 0.108)» |

- E1: α ИИ .949, α коррелята .827; заметка: Text also gives r = 0.322 (Page 14).
- E2: α ИИ .949, α коррелята NR; заметка: Male subgroup only (MGA). R2 = beta^2, so this appears to be a single-predictor model. The full-sample zero-order r for this subscale is not reported. The reviewer should decide whether to use the subgroup estimates alongside the total-scale r.
- E3: α ИИ .949, α коррелята NR; заметка: Female subgroup only (MGA). R2 = beta^2, consistent with a single predictor. Same caveat as the male row.

**⚠ Проверка скриптом (обратите внимание):**
- E2, E3: не корреляция, а пересчёт: проверьте, что β с одним предиктором или что группы сравнения верны

**Ключевые поля выборки:**
- **n_analysed: 275 (pairwise n for the AI anxiety–AI dependency correlation; total sample 421)** — Page 14, Table 9 — «Fear of AI | Pearson Correlation | 1 | .322** ... N | 278 | 275»
- **population: employees** — Page 1, Abstract; Page 6, Participants — «among 421 working adults in Turkey ... The sample of the study consists of 421 individuals over the age of 18 who use and do not use artificial intelligence applications.»
- **sampling: snowball** — Page 10, Procedure — «Participants were recruited via purposive and snowball sampling through social media announcements and completed a Google Forms survey»
- **ai_system: mixed** — Page 7, Table 1 — «Which artificial intelligence application are you using? Chatbots (ChatGPT, Google Gemini, Claude, etc.) 189 44,9; Image generation tools (DALLE, Midjourney, Stable Diffusion, etc.) 109 25,9»

**Остальные поля:**
- country: TUR — Page 1, Abstract — «examining the relationship between AI anxiety and AI dependency among 421 working adults in Turkey»
- data_years: 2025 (inferred; no collection dates are stated) — Page 10, Procedure — «Data collection was conducted online following ethical approval by the Social and Human Sciences Ethics Committee (September 24, 2025, Decision No. 14).»
- design: cross-sectional — Page 20, Cross-Sectional Design — «Correlational design prevents causal inference.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 7, Table 1 — «Age 18-24 43 10,2; 25-34 245 58,2; 35-44 203 25,5; 45+ 30 7,1»
- age_sd: NR — Page 7, Table 1 — «Age 18-24 43 10,2»
- age_min: 18 — Page 6, Participants — «421 individuals over the age of 18»
- age_max: NR — Page 7, Table 1 — «45+ 30 7,1»
- pct_female: 20.4 — Page 7, Table 1 — «Female 86 20,4»
- mode: online — Page 10, Procedure — «Data collection was conducted online ... completed a Google Forms survey»
- attention_checks: NR — Page 10, Procedure — «completed a Google Forms survey comprising demographic items and behavioral scales.»
- pub_status: journal — Page 1 — «SAGE Open Vol. 16(3): 1–25 © The Author(s) 2026 DOI: 10.1177/21582440261490661»
- language: English — Full text — «Afraid of AI, Addicted to AI: Unraveling the Fear–Dependency Paradox»
- funding_coi: No funding; author declares no conflicts of interest — Page 21, Funding; Declaration of Conflicting Interests — «The author received no financial support for the research, authorship, and/or publication of this article. ... The author declared no potential conflicts of in…»
- notes: 29.2% of the sample do not use AI tools. Age is reported only in categories, and the category counts do not add up to N. The DAI total score is probably available only for the 295 users. The population is coded as employees from the abstract's 'working adults', but Methods describe adults over 18, and some report educational or personal use.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive and snowball sampling through social media — Page 10, Procedure — «Participants were recruited via purposive and snowball sampling through social media announcements»
2. отклик: **unclear** — No response rate reported — Page 10, Procedure — «Participants were recruited via purposive and snowball sampling through social media announcements»
3. валидная шкала зависимости от ИИ: **yes** — Published scale (Morales-García et al., 2024) with a Turkish adaptation and validation (Savaş, 2024); EFA also reported in this sample — Page 9, Scale for Dependence on Artificial Intelligence — «The scale developed by Morales-Garcia et al., 2024 and adapted into Turkish by Savaş (2024) is unidimensional, rated from 1 (strongly disagree) to 5 (strongly …»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha = .949 in this sample — Page 10, Findings — «Cronbach's alpha was .827 for the AI Anxiety Scale and .949 for the AI Dependency Scale»
5. валидные шкалы коррелятов: **yes** — AI anxiety measured with the published AIAS (Wang & Wang, 2019), Turkish adaptation by Akkaya et al. (2021) — Page 8, Artificial Intelligence Anxiety Scale — «The scale developed by Wang and Wang (2019) and adapted into Turkish by Akkaya et al. (2021) consists of 16 items across four dimensions»
6. качество данных: **unclear** — No attention checks or rule for invalid responses reported — Page 10, Procedure — «completed a Google Forms survey comprising demographic items and behavioral scales.»

Правки:
- # verified E2/E3 single-predictor MGA standardized betas matching R2 (0.130, 0.108) in Fig. 1 p.11; gender subgroup overlap with E1 handled by CHE; sample reporting anomalies (age sum 521 vs 421) noted

Проверено: да

