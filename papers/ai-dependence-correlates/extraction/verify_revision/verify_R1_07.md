# Проверка выписывания — файл 7 из 11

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

## ST184 · Dover 2026 · Technology Mind and Behavior

Основной отчёт R7252: [текст](../../fulltext/text/R7252.txt) · [PDF](../../fulltext/pdf/R7252.pdf) — «Emerging adults’ use of AI companions for enhancing and replacing human relationships: A machine learning approach.» — [DOI](https://doi.org/10.1037/tmb0000211)
Не выписано ИИ: Of the 4,115 participants recruited, those who had never chatted with a romantic AI companion were excluded from the analysis and are not reported separately. There is no other sample.
Расхождения в тексте: Zero-order Pearson correlations between problematic AI use and depression (CES-D 8) and social interaction anxiety (SIAS-6) appear only in Figure 1 (corrplot of correlations between continuous predictors). They are not given as numbers in the text, so they were not extracted. The reviewer should check whether the figure prints numbers, and also the OSF materials (https://osf.io/74v8s) or the supplement (doi 10.1037/tmb0000211.supp). The text reports problematic AI use with perceived realism (r = .74) and point-biserial correlations with the enhance/replace outcomes (.51/.49); neither is an eligible dictionary construct. The SHAP values from the machine learning model are not zero-order correlations. No disagreements between text and tables were found.
Заметка ИИ: No effects were extracted: the only eligible correlations are shown graphically (Figure 1). The AI-dependence measure is an ad hoc adaptation of the PPCS-6 to romantic AI companions.

### ST184-1 · AI and Human Relationships Survey, USA, emerging adults who had used romantic AI companions, n=3,134
Отчёты: R7252 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| — | ИИ не нашёл ни одного эффекта для этой выборки | | | | | | | |


**Ключевые поля выборки:**
- **n_analysed: 3134** — Page 5, Participants — «The final sample (n = 3,134) was diverse across a broad range of demographic characteristics.»
- **population: general_adults** — Page 2, Abstract — «a large (n = 3,134), national sample of emerging adults (aged 18–30 years) who had used AI romantic companions»
- **sampling: quota or online panel** — Page 4, Participants — «Quota sampling was implemented based on age (18–30 years), gender (52% women), race/ethnicity ... and geographic region within the United States»
- **ai_system: ai_companion** — Page 5, Participants; Page 12, Limitations — «we limited the analysis to include individuals who reported that they had ever chatted with an AI companion that acts like a committed romantic partner.»

**Остальные поля:**
- country: USA — Page 4, Participants — «The survey recruited 4,115 participants aged 18–30 years from across the United States»
- data_years: NR — NR — «NR»
- design: cross-sectional — Page 4, Participants — «The AI and Human Relationships Survey was administered online to maximize reach through a third-party survey platform known as Qualtrics.»
- clinical_group: NA — NA — «NA»
- age_mean: 24.7 — Page 5, Participants — «ranged from 18 to 30 years old (M = 24.7, SD = 3.5)»
- age_sd: 3.5 — Page 5, Participants — «ranged from 18 to 30 years old (M = 24.7, SD = 3.5)»
- age_min: 18 — Page 5, Participants — «ranged from 18 to 30 years old (M = 24.7, SD = 3.5)»
- age_max: 30 — Page 5, Participants — «ranged from 18 to 30 years old (M = 24.7, SD = 3.5)»
- pct_female: 53.0 — Page 5, Participants — «53.0% of the sample reported being women, 45.1% reported being male, and 1.9% reported being another gender»
- mode: online — Page 4, Participants — «administered online to maximize reach through a third-party survey platform known as Qualtrics»
- attention_checks: yes — Page 5, Participants — «the survey included both checks for attention (e.g., "If you're reading this, please select the vegetable") and straight lining»
- pub_status: journal — Page 1 — «Technology, Mind, and Behavior ... Online First Publication, November 2, 2026.»
- language: English — Whole text — «Emerging Adults' Use of AI Companions for Enhancing and Replacing Human Relationships: A Machine Learning Approach»
- funding_coi: Internal university funding (BYU); authors declare no conflicts of interest — Page 2, author note — «Funding for the data collection was used from internal university funding at Rebekah M. Hakala's and Brian J. Willoughby's institution. Disclosures: The author…»
- notes: Subsample (n=3,134) of 4,115 recruited participants, limited to people who had ever chatted with a romantic AI companion. The AI-dependence measure is the 'Problematic AI use' scale, adapted from the PPCS-6 (α=.94; ω=.96). Possible correlates: depression (CES-D 8, α=.85) and social interaction anxiety (SIAS-6, α=.88). Their correlations with problematic AI use appear only in Figure 1 (corrplot), with no numbers in the text, so no effects were extracted. The limitations section notes that some participants may have used general-purpose tools such as ChatGPT as a romantic companion. Missing dat…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Qualtrics online quota panel — Page 4, Participants — «Quota sampling was implemented based on age (18–30 years), gender (52% women), race/ethnicity»
2. отклик: **unclear** — Response rate not reported; 4,115 recruited, and the analysed subset was selected by AI companion use — Page 4, Participants — «The survey recruited 4,115 participants aged 18–30 years from across the United States»
3. валидная шкала зависимости от ИИ: **no** — Adapted from the validated PPCS-6, but no validation study of the AI-adapted version is cited and this report gives no validity evidence (only reliability). The reviewer may prefer 'unclear'. — Page 4, Adapted AI Scales — «The problematic AI use scale was adapted from the Problematic Pornography Consumption Scale–6 (Bőthe et al., 2021).»
4. надёжность шкалы ИИ в выборке: **yes** — α=.94, ω=.96 in this sample — Page 4; Table 1 — «This scale also demonstrated good reliability (α = .94; ω = .96).»
5. валидные шкалы коррелятов: **yes** — Possible correlates (depression, social anxiety) use published instruments; however, no effects were extracted — Table 1 — «Depression Average for CES-D 8 (Turvey et al., 1999) ... Social interaction anxiety Average for SIAS-6 (Peters et al., 2012)»
6. качество данных: **yes** — Attention checks, straight-lining checks, reCAPTCHA and bot screening — Page 5, Participants — «With mounting concerns regarding AI bots in surveys, reCAPTCHA and metadata were provided via Qualtrics to flag and remove bots.»

Правки:
- + эффект: exposure_family=ADHOC_R7252_1; exposure_part=total; exposure_alpha=.94 (omega=.96); correlate_construct=depression; correlate_instrument=CES-D 8; correlate_alpha=.85 (omega=.88); direction_note=as named; stat_type=pearson; value=0.08; ci_or_se=NA; n=3134; wave=1; location=Page 6, Figure 1; quote=Figure 1 corrplot cell (Problematic_AI_Use x Depression) = 0.08; note=Value read directly from printed number in PDF Figure 1 (printed p. 6 / PDF p. 7)
- + эффект: exposure_family=ADHOC_R7252_1; exposure_part=total; exposure_alpha=.94 (omega=.96); correlate_construct=social_anxiety; correlate_instrument=SIAS-6; correlate_alpha=.88 (omega=.90); direction_note=as named; stat_type=pearson; value=0.22; ci_or_se=NA; n=3134; wave=1; location=Page 6, Figure 1; quote=Figure 1 corrplot cell (Social_Anxiety x Problematic_AI_Use) = 0.22; note=Value read directly from printed number in PDF Figure 1 (printed p. 6 / PDF p. 7)

Проверено: да

---

## ST185 · Elsayed 2026 · Discover Psychology

Основной отчёт R7269: [текст](../../fulltext/text/R7269.txt) · [PDF](../../fulltext/pdf/R7269.pdf) — «A network analysis of loneliness in intimate relationships and AI attachment among married individuals in Saudi Arabia» — [DOI](https://doi.org/10.1007/s44202-026-00955-6)
Расхождения в тексте: (1) Report status: the job metadata gives the journal Discover Psychology (DOI 10.1007/s44202-...), but the full text is the Research Square preprint (posted July 7th, 2026; DOI 10.21203/rs.3.rs-10026296/v1). The titles also differ: 'Married Saudi Couples' in the preprint versus 'married individuals in Saudi Arabia' in the metadata. pub_status was coded 'journal' from the metadata; please verify. (2) The text and Table 4 agree: the cross-scale correlations range from .158 to .379. (3) AIAS CFA: χ²(87) = 174.78 is reported with p = .011, which looks implausibly large for these values. (4) The Measures section lists 'average daily social media usage' among the demographic items, but the Participants section reports daily AI application usage. (5) The network edge weights in Fig. 2 are regularised partial correlations and were not extracted. A correlation heatmap is mentioned in the analys…
Заметка ИИ: Recruitment method, survey mode and data collection years are not reported. Ethics approval was dated 20 May 2026. The paper describes the scales as Arabic versions, but it does not explicitly state the language the questionnaire was given in.

### ST185-1 · Married adults, Saudi Arabia, n=306
Отчёты: R7269 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIAS · Emotional Closeness (EC) (T3) | **loneliness** · Loneliness in Intimate Relationships Scale (LIRS) Detachment | pearson | **.233** | **306** | 1 | p.9, Table 4 | «4. LON Detachment / .233 / .312 / .250» |
| E2 | AIAS · Emotional Closeness (EC) (T3) | **loneliness** · Loneliness in Intimate Relationships Scale (LIRS) Emotional… | pearson | **.287** | **306** | 1 | p.9, Table 4 | «5. LON Emotional Hurt / .287 / .375 / .188 / .760» |
| E3 | AIAS · Emotional Closeness (EC) (T3) | **loneliness** · Loneliness in Intimate Relationships Scale (LIRS) Guilt | pearson | **.251** | **306** | 1 | p.9, Table 4 | «6. LON Guilt / .251 / .379 / .158 / .724 / .790» |
| E4 | AIAS · Social Substitution (SS) (T3) | **loneliness** · Loneliness in Intimate Relationships Scale (LIRS) Detachment | pearson | **.312** | **306** | 1 | p.9, Table 4 | «4. LON Detachment / .233 / .312 / .250» |
| E5 | AIAS · Social Substitution (SS) (T3) | **loneliness** · Loneliness in Intimate Relationships Scale (LIRS) Emotional… | pearson | **.375** | **306** | 1 | p.9, Table 4 | «5. LON Emotional Hurt / .287 / .375 / .188 / .760» |
| E6 | AIAS · Social Substitution (SS) (T3) | **loneliness** · Loneliness in Intimate Relationships Scale (LIRS) Guilt | pearson | **.379** | **306** | 1 | p.9, Table 4 | «6. LON Guilt / .251 / .379 / .158 / .724 / .790» |

- E1: α ИИ .81, α коррелята .84; заметка: Relationship-specific (marital) loneliness subscale. No LIRS total correlation is reported.
- E2: α ИИ .81, α коррелята .76; заметка: Subscale of a marital loneliness scale. The reviewer should check whether it is eligible as 'loneliness'.
- E3: α ИИ .81, α коррелята .81; заметка: Guilt subscale of a marital loneliness scale. The reviewer should check whether it is eligible as 'loneliness'.
- E4: α ИИ .88, α коррелята .84; заметка: Relationship-specific (marital) loneliness subscale.
- E5: α ИИ .88, α коррелята .76; заметка: Subscale of a marital loneliness scale. The reviewer should check whether it is eligible as 'loneliness'.
- E6: α ИИ .88, α коррелята .81; заметка: Guilt subscale of a marital loneliness scale. The reviewer should check whether it is eligible as 'loneliness'.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.16, 0.19 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 306** — p.9, Table 3 / Table 4 — «Descriptive Statistics for AI Attachment and Loneliness Subscales (N = 306).»
- **population: general_adults** — p.4-5, Participants — «All participants were currently married, and the sample was drawn from individuals residing in Kingdom of Saudi Arabia»
- **sampling: NR** — p.4, Participants — «A total of 306 married participants were recruited for this study.»
- **ai_system: ai_unspecified** — p.5, Participants — «In terms of daily AI application usage, the majority of participants reported using AI for less than two hours per day»

**Остальные поля:**
- country: SAU — p.5, Participants — «the sample was drawn from individuals residing in Kingdom of Saudi Arabia»
- data_years: NR — p.13, Declarations — «Approval No. REC-FAH-KAU-2026-019; approved on 20 May 2026»
- design: cross-sectional — p.4, Design — «A cross-sectional, correlational design was employed to examine the network structure of AI attachment and marital loneliness.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — p.4, Participants — «the largest proportion fell within the 35 years and older category (n = 156, 51.0%)»
- age_sd: NR — p.4, Participants — «The age distribution of participants was as follows»
- age_min: NR — p.4, Participants — «and under 20 years (n = 30, 9.8%)»
- age_max: NR — p.4, Participants — «the largest proportion fell within the 35 years and older category (n = 156, 51.0%)»
- pct_female: 75.5 — p.4, Participants — «The sample comprised 231 females (75.5%) and 75 males (24.5%)»
- mode: NR — Methodology — «A total of 306 married participants were recruited for this study.»
- attention_checks: NR — p.8, Results — «The final sample comprised 306 participants.»
- pub_status: journal — Job metadata (venue: Discover Psychology; DOI 10.1007/s4420… — «Year: 2026; venue: Discover Psychology; DOI: 10.1007/s44202-026-00955-6»
- language: English — Full text — «A Network Analysis of Loneliness in Intimate Relationships and AI Attachment Among Married Saudi Couples»
- funding_coi: Funded by KAU Endowment (WAQF) at King Abdulaziz University, with support from the Deanship of Scientific Research; authors declare no competing interests — p.13, Acknowledgement; Competing interests — «This project was funded by KAU Endowment (WAQF) at King Abdulaziz University, Jeddah, Saudi Arabia... The authors declare that they have no competing interests.»
- notes: Instrument decision (R1, 2026-12-16): only the AIAS EC and SS subscales are extracted; Normative Regard (here called 'Moral Appreciation') is not. No AIAS total-score correlations are reported. Correlates are the subscales of the Loneliness in Intimate Relationships Scale (marital loneliness: Detachment, Emotional Hurt, Guilt), all coded as loneliness; the reviewer should check whether the Emotional Hurt and Guilt subscales are eligible. Ages are reported only in categories, and 9.8% were under 20, so participants under 18 are possible.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — The report does not describe how participants were recruited or which sampling method was used. — p.4, Participants — «A total of 306 married participants were recruited for this study.»
2. отклик: **unclear** — No response rate is reported and non-responders are not described. — p.8, Results — «The final sample comprised 306 participants.»
3. валидная шкала зависимости от ИИ: **yes** — The AIAS comes from a published development and validation study (Kasturiratna & Hartanto). This report also gives a CFA. — p.5, Measures; p.5-6, Factorial validity — «the study adopted the AI Attachment Scale developed by Kasturiratna and Hartanto [6]... The three-factor correlated model demonstrated acceptable-to-good fit»
4. надёжность шкалы ИИ в выборке: **yes** — In this sample, alpha is .90 for the total scale, .81 for EC and .88 for SS. — p.6, after Table 1 — «Cronbach's α for the total scale was .90 (Guttman's λ6 = .92). Subscale α coefficients were .81 (emotional closeness), .88 (social substitution), and .82 (mora…»
5. валидные шкалы коррелятов: **yes** — Loneliness was measured with the published LIRS (Rokach et al., 2022). — p.6, Measures 3 — «To measure feelings of loneliness within marital relationships, the Loneliness in Marital Relationships Scale [13] was applied.»
6. качество данных: **unclear** — The report mentions no attention checks, careless-responding screening or exclusion rules. — p.8, Results — «The final sample comprised 306 participants.»

Правки:
- E3 удалить # LIRS Guilt (items e.g. G4 "guilty about my role in difficulties") measures marital relationship guilt, not loneliness
- E6 удалить # same LIRS Guilt exclusion
- # note: E2/E5 LIRS Emotional Hurt retained as affective facet of marital loneliness scale; full-text PDF in repo is Research Square preprint 10.21203/rs.3.rs-10026296/v1, crossref updated to Discover Psychology doi:10.1007/s44202-026-00955-6

Проверено: да

---

## ST186 · González‐Cabrera 2026 · International Journal of Interactive Multimedia and Artificial Intelligence

Основной отчёт R7334: [текст](../../fulltext/text/R7334.txt) · [PDF](../../fulltext/pdf/R7334.pdf) — «Adaptation of the AIlessphobia Scale in Education in a Sample of Spanish Adolescents» — [DOI](https://doi.org/10.9781/ijimai.2026.2258)
Расхождения в тексте: (1) Methods (p.3) say that convergent validity was tested with Spearman correlations, but Results (p.4) report "r = .39" and "r = .37". (2) 1,167 AI users are reported as 64.4%, but 1167/1905 = 61.3%. The frequency-of-use counts (253+543+228+137) add up to 1,161, not 1,167. 824 is given as 70.4% of AI users; 824/1167 = 70.6%. (3) Grade distribution: 287 third-graders are given as 25.1%; 287/1905 = 15.1%, and the reported percentages sum to 110%. (4) The n for the AIlessphobia analyses differs across tables: Table II n = 796; Table IV boys 378 + girls 401 = 779 and grades 388 + 241 + 159 = 788; Table V n = 380–403 per sex. The n for the nomophobia correlations is not reported. (5) The text gives the F1–F2 correlation as .77, while Table IV shows a latent covariance of .92 (ψ). (6) Cut-offs: the abstract says "above 36 points total", while the text and Table V give 95th-percentile totals …
Заметка ИИ: No effect rows were extracted. The only correlate in the report is nomophobia, measured with the NMP-SF: total rho = .41, F1 = .39, F2 = .37. Nomophobia is not a key in the construct dictionary. If the reviewers decide to map it to problematic_smartphone_use, three rows can be added from Page 4, Results C. The exposure is ADHOC_R7334_1, with alpha .95 for the total, .93 for Academic Self-efficacy Anxiety (items 1–10) and .89 for Lack of Academic Confidence without AI (items 11–18). The correlate alpha is .90 and the n is NR.

### ST186-1 · Spanish secondary-school students (CSE grades 1-3), 26 schools in 10 regions, ESP; total N = 1,905, AIlessphobia completers n = 796
Отчёты: R7334 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| — | ИИ не нашёл ни одного эффекта для этой выборки | | | | | | | |


**Ключевые поля выборки:**
- **n_analysed: NR for the correlation (no n given); AIlessphobia scale completed by n = 796 (Table II) of 824 who passed the AI-for-homework screening; total sample 1,905** — Page 5, Table II; Page 4, Results A — «Spanish version of the AIlessphobia Scale (n = 796)»
- **population: adolescents** — Page 2, Methods A — «It comprised 1,905 students aged 11 to 14 years»
- **sampling: convenience** — Page 2, Methods A — «A non-probabilistic incidental sampling procedure was used in this study as the schools were selected based on formal collaboration agreements»
- **ai_system: general_chatbot** — Page 3, Methods B — «In general, we refer to models such as ChatGPT, GPT-4, Copilot, Gemini, LLaMA, or LuzAI (among others). All of them are AI-based language models»

**Остальные поля:**
- country: ESP — Page 2, Methods A — «Participants were recruited from 26 secondary schools across 10 Spanish regions»
- data_years: 2024 — Page 2, Methods A — «The sample was obtained between October and December 2024.»
- design: validation study — Page 2, Methods A; Page 2, objectives — «An instrumental, analytical, and cross-sectional study was conducted.»
- clinical_group: NA — NA — «NA»
- age_mean: 12.60 (total sample N = 1,905; not reported for the n = 796 subsample) — Page 2, Methods A — «The participants’ mean age was 12.60 years (SD = 0.82)»
- age_sd: 0.82 (total sample) — Page 2, Methods A — «The participants’ mean age was 12.60 years (SD = 0.82)»
- age_min: 11 — Page 2, Methods A — «1,905 students aged 11 to 14 years»
- age_max: 14 — Page 2, Methods A — «1,905 students aged 11 to 14 years»
- pct_female: 49.0 (total sample; 933/1,905) — Page 2, Methods A — «938 males, 49.2%; 933 females, 49%; and 34 (1.8%) students who preferred not to answer»
- mode: online — Page 3, Methods C — «The questionnaires were administered online to the students during school hours, using the Survey Monkey© platform»
- attention_checks: no — Page 3, Methods C — «No other exclusion criteria were applied other than refusals to participate by students or their legal guardians.»
- pub_status: journal — Page 1, header — «International Journal of Interactive Multimedia and Artificial Intelligence, Vol. 9, Nº7»
- language: English — Full text — «Adaptation of the AIlessphobia Scale in Education in a Sample of Spanish Adolescents»
- funding_coi: Funded by ITEI, Universidad Internacional de La Rioja (ITEI B24-012 & B24-013); authors declare no conflict of interest — Page 7, Acknowledgment; Declaration of Conflicts of Interest — «This work was supported by the Institute of Transfer and Research [Instituto de Transferencia e Investigación (ITEI)] [ITEI B24-012 & B24-013]... The authors h…»
- notes: Only correlate reported is nomophobia (NMP-SF / NMPQ-SF, alpha = .90): total rho = .41, F1 = .39, F2 = .37 (p < .001), Page 4, Results C. Nomophobia has no key in the construct dictionary (closest is problematic_smartphone_use, but nomophobia is not listed there and the authors frame it as a phobia rather than addiction), so no effect rows were extracted. Reviewer should decide whether nomophobia should be mapped to problematic_smartphone_use; if so, n is NR (likely ~796). AIlessphobia scale was administered only to students who had used AI for homework/study.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probabilistic incidental (convenience) sampling of schools with collaboration agreements — Page 2, Methods A — «A non-probabilistic incidental sampling procedure was used in this study as the schools were selected based on formal collaboration agreements between the scho…»
2. отклик: **yes** — Fewer than 2% of parents and fewer than 0.5% of students declined, implying a participation rate well above 60% — Page 3, Methods C — «Less than 2% of parents/guardians declined participation, and less than 0.5% of students opted out.»
3. валидная шкала зависимости от ИИ: **yes** — Adaptation of the published AIlessphobia in Education Scale (Gezgin & Kurtça, 2025); CFA, invariance and reliability are reported in this report — Page 3, Methods B; Page 4, Results B — «is an adaptation in Spanish of the questionnaire for Turkish university students of Gezgin and Kutça [8]... This two-factor correlated model, with factor loadi…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .95 for the total, .93 for F1 and .89 for F2 in this sample — Page 4, Results B — «the total score of the AIlessphobia Scale obtained an α = .95. Likewise, Factor 1 —F1— (Academic self-efficacy anxiety) presented an α = .93, and F2 (Lack of a…»
5. валидные шкалы коррелятов: **yes** — No dictionary correlate was extracted; the only correlate measured (nomophobia) used the published NMP-SF. Reviewer may prefer NA/unclear. — Page 3, Methods B — «The Nomophobia Questionnaire (NMP-SF [31]) is a 10-item scale... Cronbach’s alpha for this sample was .90.»
6. качество данных: **no** — No careless-responding screening or invalid-response rule is reported; the authors state that refusals were the only exclusion criterion — Page 3, Methods C — «No other exclusion criteria were applied other than refusals to participate by students or their legal guardians.»

Правки:
- n_analysed = 796 # Table II n=796 for adapted AIlessphobia Scale
- + эффект: exposure_family=ADHOC_R7334_1; exposure_part=total; exposure_alpha=.95; correlate_construct=problematic_smartphone_use; correlate_instrument=Nomophobia Questionnaire Short-Form (NMPQ-SF, 10 items); correlate_alpha=.90; direction_note=as named; stat_type=spearman; value=.41; ci_or_se=NA; n=796; wave=1; location=Page 4, Results III.C; quote=the correlation between total scores on the NMPQ-SF and the total score on the AIlessphobia adapted scale was .41 (p < .001); note=Nomophobia mapped to problematic_smartphone_use per S038 precedent (Methods II.D specifies Spearman despite text printing r, pairwise n=796 per Table II)
- + эффект: exposure_family=ADHOC_R7334_1; exposure_part=Academic Self-efficacy Anxiety (items 1–10); exposure_alpha=.93; correlate_construct=problematic_smartphone_use; correlate_instrument=Nomophobia Questionnaire Short-Form (NMPQ-SF, 10 items); correlate_alpha=.90; direction_note=as named; stat_type=spearman; value=.39; ci_or_se=NA; n=796; wave=1; location=Page 4, Results III.C; quote=Factors 1 and 2 also correlated positively and significantly with the NMPQ-SF (r = .39, p < .001, and r = .37, p < .001, respectively); note=Nomophobia mapped to problematic_smartphone_use per S038 precedent (Spearman per Methods II.D, n=796 per Table II)
- + эффект: exposure_family=ADHOC_R7334_1; exposure_part=Lack of Academic Confidence without AI (items 11–18); exposure_alpha=.89; correlate_construct=problematic_smartphone_use; correlate_instrument=Nomophobia Questionnaire Short-Form (NMPQ-SF, 10 items); correlate_alpha=.90; direction_note=as named; stat_type=spearman; value=.37; ci_or_se=NA; n=796; wave=1; location=Page 4, Results III.C; quote=Factors 1 and 2 also correlated positively and significantly with the NMPQ-SF (r = .39, p < .001, and r = .37, p < .001, respectively); note=Nomophobia mapped to problematic_smartphone_use per S038 precedent (Spearman per Methods II.D, n=796 per Table II)

Проверено: да

---

## ST187 · Indriani 2026 · Open Access Indonesia Journal of Social Sciences

Основной отчёт R7399: [текст](../../fulltext/text/R7399.txt) · [PDF](../../fulltext/pdf/R7399.pdf) — «The Algorithmic Sanctuary: Social-Interaction Burnout, Loneliness, and Emotional Attachment to AI Companions Among Young Adults in Indonesia» — [DOI](https://doi.org/10.37275/oaijss.v9i3.327)
Расхождения в тексте: Text and Table 2 agree for the attachment–loneliness correlation (r = 0.532). Other points to check: (1) the VIF range is printed as '1.60–1.47', which looks reversed or mistyped; (2) data were collected Jan–Mar 2026, but the ethics approval number is '2025/281'; (3) 1,236 of 1,412 questionnaires were returned (87.5%), while the stated 'effective response rate' of 85.0% is 1,200/1,412; (4) the sample is described as 'young adults', but 7.5% are over 40; (5) the abstract says 'validated scales', but the limitations section says the scales were adapted and their cross-cultural equivalence still needs validation. Figures 1–3 show path and regression coefficients only; no correlations appear only in figures.
Заметка ИИ: Only one effect is extracted (emotional attachment to AI × loneliness). Burnout, judgment apprehension and parasocial interaction do not fit the construct dictionary, so they were left out.

### ST187-1 · Young adult AI-companion users recruited via a public organization, Palembang, Indonesia (N = 1,200)
Отчёты: R7399 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7399_1 · total (T4) | **loneliness** · Subjective loneliness (8 items adapted from UCLA Loneliness… | pearson | **0.532** | **1200** | 1 | Page 4, Table 2 (row 5, column 3) | «5. AI emotional attachment 3.53 0.78 0.559*** 0.326*** 0.532*** 0.569*** (0.89)» |

- E1: α ИИ 0.89, α коррелята 0.91; заметка: Text gives 95% CI [0.490, 0.571] (Page 4, 3.5). McDonald's omega range 0.84–0.91 reported for all scales but not per scale.

**Ключевые поля выборки:**
- **n_analysed: 1200** — Page 4, Table 2 note — «Note: N = 1,200. Cronbach's α on the diagonal (parentheses).»
- **population: mixed** — Page 2, 2.4; Page 3, Table 1 — «the largest occupational groups were young professionals (39.1%) and students (36.4%)»
- **sampling: convenience** — Page 2, 2.3 Population and sampling — «Respondents were recruited through proportionate convenience sampling across student and early-career professional strata.»
- **ai_system: ai_companion** — Page 2, 2.3 Population and sampling — «The target population comprised young adults who reported regular use of an LLM-based AI companion application.»

**Остальные поля:**
- country: IDN — Page 2, 2.2 Design and setting — «young adults recruited through a public organization in Palembang, South Sumatera, Indonesia»
- data_years: 2026 — Page 2, 2.2 Design and setting — «A cross-sectional survey was conducted between January and March 2026»
- design: cross-sectional — Page 2, 2.2 Design and setting — «A cross-sectional survey was conducted between January and March 2026»
- clinical_group: NA — NA — «NA»
- age_mean: 25.8 — Page 2, 2.4; Page 3, Table 1 — «with a mean age of 25.8 years (SD = 4.9)»
- age_sd: 4.9 — Page 2, 2.4 — «with a mean age of 25.8 years (SD = 4.9)»
- age_min: 18 — Page 3, Table 1 — «Age 18–23 y (students) 462 (38.5)»
- age_max: NR — Page 3, Table 1 — «Age >40 y 90 (7.5)»
- pct_female: 52.8 — Page 2, 2.4; Page 3, Table 1 — «The sample was balanced by sex (47.2% male, 52.8% female)»
- mode: NR — Page 2, 2.3 — «Of 1,412 questionnaires distributed, 1,236 were returned»
- attention_checks: yes — Page 2, 2.3 Population and sampling — «1,200 were retained after screening for completeness and attention checks»
- pub_status: journal — Page 1, header — «Open Access Indonesia Journal of Social Sciences Vol. 9 · No. 3 · 2026 · pp. 138–145 · Article ID 327»
- language: English — Full text — «The Algorithmic Sanctuary: Social-Interaction Burnout, Loneliness, and Emotional Attachment to AI Companions Among Young Adults in Indonesia»
- funding_coi: No specific funding; authors declare no competing interests. — Page 8, Declarations — «This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors. ... The authors declare that they have n…»
- notes: Single sample. Only one eligible correlate (loneliness). Other correlates in Table 2 not extracted: social-interaction burnout (no dictionary key), collectivist judgment apprehension (ad hoc 5-item cultural construct about anticipated judgment when disclosing distress to kin/peers; reviewer may consider whether it fits social_anxiety/fear of negative evaluation – not extracted here), AI parasocial interaction (AI-related, no key). Population coded 'mixed' (students, young professionals, freelancers); 'general_adults' could also be argued. Age range: groups include '>40 y' so max NR.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sampling through a single public organization. — Page 2, 2.3 — «Respondents were recruited through proportionate convenience sampling across student and early-career professional strata.»
2. отклик: **yes** — Effective response rate 85.0% (1,200/1,412). — Page 2, 2.3 — «Of 1,412 questionnaires distributed, 1,236 were returned and 1,200 were retained ... an effective response rate of 85.0%.»
3. валидная шкала зависимости от ИИ: **yes** — Six-item emotional attachment scale adapted from attachment measures validated in human–chatbot research (refs 2, 17-18); CFA, CR, AVE and HTMT reported in this report. Reviewer should note it is an adapted, unnamed sca… — Page 2, 2.5; Page 4, 3.3 — «emotional attachment to AI, capturing felt bonding and anticipated loss (six items), were adapted from parasocial-interaction and attachment measures validated…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.89 in this sample. — Page 3, 3.2; Page 4, Table 2 — «emotional attachment to AI (α = 0.89)»
5. валидные шкалы коррелятов: **yes** — Loneliness (the only extracted correlate) adapted from UCLA Loneliness Scale Version 3 (8 items). — Page 2, 2.5 — «Subjective loneliness (eight items) was adapted from the UCLA Loneliness Scale Version 3.»
6. качество данных: **yes** — Screening for completeness and attention checks. — Page 2, 2.3 — «1,200 were retained after screening for completeness and attention checks»

Правки:
- 

Проверено: да

---

## ST188 · KUŞCU 2026 · Ombudsman Akademik

Основной отчёт R7507: [текст](../../fulltext/text/R7507.txt) · [PDF](../../fulltext/pdf/R7507.pdf) — «SAĞLIK HİZMETİ TALEP ERTELEME DAVRANIŞI İLE VAROLUŞSAL YALNIZLIK ARASINDAKİ İLİŞKİDE YAPAY ZEKÂ SOHBET BOTU BAĞIMLILIĞININ ROLÜ» — [DOI](https://doi.org/10.32002/ombudsmanakademik.1977251)
Расхождения в тексте: The Table 4 correlations match the text (r = 0,251 and 0,281; the existential loneliness–healthcare procrastination r = 0,112 is not significant). In the text the existential loneliness SD is given as 0,89, while Table 2 gives 0,897 (rounding). The AI chatbot addiction SD is 1,60 in the text and 1,602 in Table 2. The Methods mention a correlation heatmap ('korelasyon ısı haritası') that is not in the supplied text, and nothing was extracted from it. In Table 3, the Claude row shows 2,07±0,8 for both healthcare procrastination and existential loneliness, which may be a copy error; it does not affect the extracted effects. The text says 'tam aracı aracı' (full mediation, word doubled). The report cites the AI-dependence scale as Zhang et al. (2025), whereas the job's instrument list gives Zhang, Yin et al. (2024).
Заметка ИИ: I extracted one sample with two Pearson effects, both from Table 4, and both correlates are flagged for eligibility review. The existential loneliness correlate was mapped to the loneliness key. The healthcare demand procrastination correlate was mapped to the procrastination key. The PROCESS path coefficients (a, b, c, c′) were not extracted. Coefficients are copied with decimal commas as printed.

### ST188-1 · Young adult AI chatbot users, Türkiye (online WhatsApp survey), n=271
Отчёты: R7507 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AICD · total (T4) | **loneliness** · Varoluşsal Yalnızlık Ölçeği Kısa Formu (Brief Scale of Exis… | pearson | **0,281** | **271** | 1 | Page 16, Table 4 | «1. Yapay zekâ sohbet botu bağımlılığı — / 2. Sağlık hizmeti talep erteleme davranışı 0,251** — / 3. Varoluşsal yalnızlık 0,281** 0,112 —» |
| E2 | AICD · total (T4) | **procrastination** · Sağlık Hizmeti Talep Erteleme Davranışı Ölçeği (Healthcare … | pearson | **0,251** | **271** | 1 | Page 16, Table 4 | «1. Yapay zekâ sohbet botu bağımlılığı — / 2. Sağlık hizmeti talep erteleme davranışı 0,251** —» |

- E1: α ИИ 0.936, α коррелята 0.963; заметка: The correlate is EXISTENTIAL loneliness (feeling separate, disconnected and alone), not UCLA-type social or emotional loneliness. The reviewer should confirm this fits the loneliness key. Decimal comma as printed (= 0.281). Text gives r = 0,281, p < 0,01.
- E2: α ИИ 0.936, α коррелята 0.897; заметка: ELIGIBILITY CHECK: this is domain-specific procrastination (delaying professional healthcare), not general or academic procrastination. It is extracted by analogy with the included bedtime procrastination; the reviewer may exclude it. Decimal comma as printed (= 0.251).

**Ключевые поля выборки:**
- **n_analysed: 271** — Page 9, section 2.3; Page 12, Table 1 — «Toplam 271 100 [Total 271 100]»
- **population: general_adults** — Page 7, section 2.1; Page 11, Table 1 — «18–30 yaş aralığında olmak ... Çalışıyorum 83 30,6 | Öğrenciyim 120 44,3 | Hem çalışıyorum hem öğrenciyim 43 15,9 | Hiçbiri 25 9,2 [aged 18–30; employed 30.6%, students 44.3%, both 15.9%, neither 9.2%]»
- **sampling: snowball** — Page 9, section 2.3; Page 10 — «kolayda ve kartopu örnekleme yöntemleriyle ulaşılan toplam 271 birey [a total of 271 individuals reached by convenience and snowball sampling]; ...bağlantıyı ... kendi sosyal çevrelerindeki kişilerle paylaşmaları istenmiştir [asked to share the link with peop…»
- **ai_system: general_chatbot** — Page 12, Table 1 — «En sık kullanılan yapay zekâ uygulaması ChatGPT 108 39,9 | Gemini 90 33,2 | Copilot 21 7,7 | Claude 52 19,2 [Most frequently used AI application]»

**Остальные поля:**
- country: TUR — Page 9, section 2.3 — «Araştırmanın hedef grubunu Türkiye’de yaşayan aktif yapay zekâ sohbet botu kullanan genç yetişkinler oluşturmuştur. [The target group was young adults living i…»
- data_years: 2026 — Page 10, section 2.3 — «Araştırma verileri Mayıs-Haziran 2026 tarihleri arasında çevrim içi anket formu aracılığıyla elde edilmiştir. [Data were collected between May and June 2026 vi…»
- design: cross-sectional — Page 7, section 2.1 — «18–30 yaş aralığındaki genç yetişkinlerle gerçekleştirilen tanımlayıcı ve kesitsel bir araştırmadır. [a descriptive, cross-sectional study of young adults aged…»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 11, Table 1 — «18-24 yaş arası 163 60,1 | 25-30 yaş arası 108 39,9 [age reported only in categories]»
- age_sd: NR — Page 11, Table 1 — «18-24 yaş arası 163 60,1 | 25-30 yaş arası 108 39,9»
- age_min: 18 — Page 7, section 2.1 — «Araştırmaya dâhil edilme kriterleri; 18–30 yaş aralığında olmak [Inclusion criteria: being aged 18–30]»
- age_max: 30 — Page 7, section 2.1 — «Araştırmaya dâhil edilme kriterleri; 18–30 yaş aralığında olmak [Inclusion criteria: being aged 18–30]»
- pct_female: 57.9 — Page 11, Table 1 — «Kadın 157 57,9 | Erkek 114 42,1 [Female 157 57.9 | Male 114 42.1]»
- mode: online — Page 10, section 2.3 — «çevrim içi anket formu aracılığıyla elde edilmiştir. Anket bağlantısı WhatsApp üzerinden ... ulaştırılmış [obtained via an online survey form; the link was dis…»
- attention_checks: NR — Pages 9-10, sections 2.3-2.4 — «No attention checks, careless-responding screening or exclusion rule reported.»
- pub_status: journal — Page 1, header — «OMBUDSMAN AKADEMİK – ÖZEL SAYI 4, YAPAY ZEKÂ/SPECIAL ISSUE 4, ARTIFICIAL INTELLIGENCE»
- language: Turkish (English abstract) — Pages 1-2 — «Öz ... Abstract»
- funding_coi: NR (no funding or conflict-of-interest statement in the provided text; ethics approval reported) — Page 10, section 2.5 — «Hatay Mustafa Kemal Üniversitesi Sosyal ve Beşeri Bilimler Bilimsel Araştırma ve Yayın Etiği Kurulu tarafından değerlendirilmiş [evaluated by the university et…»
- notes: Single-author Turkish study; inclusion required active use of at least one AI chatbot. Mixed students/workers aged 18–30, coded general_adults. Sampling was convenience plus snowball (WhatsApp link sharing); coded snowball. The AI-dependence scale is cited as Zhang et al. (2025), Cyberpsychology, Behavior, and Social Networking 28(2) — the same 8-item AI Chatbot Dependence Scale as the job's AICD entry (listed there as 2024). It was used in the Turkish adaptation by Yıldız Durak & Balıkçı (2025), with a 7-point scale scored as the item mean.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience and snowball sampling via WhatsApp — Page 9, section 2.3; Page 22 — «Katılımcılara kolayda ve kartopu örnekleme yöntemleriyle ulaşılmış olması da örneklemin temsil gücünü sınırlandırabilir. [Reaching participants via convenience…»
2. отклик: **unclear** — No response rate reported (snowball online link) — Page 10, section 2.3 — «veri toplama süreci 271 katılımcı ile tamamlanmıştır. [data collection was completed with 271 participants.]»
3. валидная шкала зависимости от ИИ: **yes** — Published scale (Zhang et al. 2025) with a Turkish adaptation and CFA reported (Yıldız Durak & Balıkçı 2025) — Page 8, section 2.2 — «Zhang ve arkadaşları (2025) tarafından geliştirilen ve Yıldız Durak ve Balıkçı (2025) tarafından Türkçeye uyarlanan Yapay Zekâ Sohbet Botu Bağımlılığı Ölçeği k…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach alpha = 0.936 in this sample — Page 8, section 2.2; Page 12, Table 2 — «Bu araştırma kapsamında ölçeğin Cronbach alfa güvenirlik katsayısı 0,936 olarak hesaplanmıştır.»
5. валидные шкалы коррелятов: **yes** — Both correlates measured with published scales: Brief Scale of Existential Loneliness (McKenna-Plumley et al., 2024; Turkish adaptation by Kaymakçı et al., 2025) and Healthcare Demand Procrastination Scale (Söyler et al… — Pages 8-9, section 2.2 — «Söyler ve arkadaşları (2022) tarafından geliştirilen Sağlık Hizmeti Talep Erteleme Davranışı Ölçeği ... McKenna-Plumley ve arkadaşları (2024) tarafından gelişt…»
6. качество данных: **unclear** — No data-quality screening reported — Page 10, section 2.4 — «Verilerin normal dağılıma uygunluğu çarpıklık ve basıklık katsayıları üzerinden incelenmiştir. [Only normality was checked.]»

Правки:
- E2 удалить # Healthcare Demand Procrastination Scale (delay in seeking medical care) outside procrastination dictionary scope (general/academic/bedtime)
- # confirmed distinct sample from ST209-1/R7922 (coincidental n=271); E1 Existential Loneliness retained with note

Проверено: да

---

## ST189 · Kök 2026 · Research Square

Основной отчёт R7509: [текст](../../fulltext/text/R7509.txt) · [PDF](../../fulltext/pdf/R7509.pdf) — «Exploring the Role of Critical Thinking and Academic Procrastination in GenAI Dependency and Cognitive Engagement: A Mediation Analysis Among Pre-Service Engli…» — [DOI](https://doi.org/10.21203/rs.3.rs-11833579/v1)
Расхождения в тексте: (1) The Data Analysis section (p.14) describes a 'serial mediation model' run with PROCESS Model 4: academic procrastination as the independent variable, GenAI dependency and cognitive engagement as mediators, and critical thinking as the dependent variable. The Results (p.14–16) report a parallel mediation instead: GenAI dependency is X, critical thinking and procrastination are mediators, and cognitive engagement is Y. (2) The text labels the coefficients β (standardized), but the Table 5 note says 'Unstandardized coefficients are reported'. (3) The text gives the indirect effect via procrastination as β = −.005, 95% CI [−.095, .093]; Table 5 gives −0.01 [−0.10, 0.09]. (4) The model figure (p.6) shows 'b1 = -.137*', which does not match the reported a-path of −.22 or any other path in Table 4. (5) The normality criterion is ±1.5 in Data Analysis but ±2 in Results. (6) The APS validati…
Заметка ИИ: One effect extracted: GenAI dependency (DAI, Turkish adaptation) with academic procrastination, r = .01, n = 201. The report gives no reliability coefficients and no data-collection years.

### ST189-1 · Pre-service English language teachers, state university in northern Türkiye (TUR), n=201
Отчёты: R7509 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **procrastination** · Academic Procrastination Scale – Short Form (APS; McCloskey… | pearson | **.01** | **201** | 1 | Page 15, Table 3 | «1. Academic Procrastination — / 2. GenAI Dependency .01 —» |

- E1: заметка: Non-significant; matrix gives two decimals only. Text: 'academic procrastination was not significantly associated with GenAI dependency'.

**Ключевые поля выборки:**
- **n_analysed: 201** — Page 15, Table 2 — «GenAI Dependency 201 5 25 12.60 4.49»
- **population: university_students** — Page 12, Participants and Setting — «the participants were 201 pre-service language teachers in ELT who were readily accessible to the researcher.»
- **sampling: convenience** — Page 12, Research Design — «Data were collected using a convenience sampling, targeting pre-service language teachers studying in the ELT program and were easily accessible to the researcher.»
- **ai_system: general_chatbot** — Page 2, Abstract; Page 13, Data collection tools — «generative artificial intelligence (GenAI) dependency ... The 5-item scale measures the level of dependence on artificial intelligence among university students»

**Остальные поля:**
- country: TUR — Page 2, Abstract — «201 pre-service English language teachers studying at a state university in northern Türkiye»
- data_years: NR — NR — «NR»
- design: cross-sectional — Page 12, Research Design — «This study employed a cross-sectional research design to examine the relationships among GenAI dependency, cognitive engagement, critical thinking, and academi…»
- clinical_group: NA — NA — «NA»
- age_mean: 21.09 — Page 12, Participants and Setting — «Participants' ages ranged from 18 to 47 years (M = 21.09, SD = 2.84).»
- age_sd: 2.84 — Page 12, Participants and Setting — «Participants' ages ranged from 18 to 47 years (M = 21.09, SD = 2.84).»
- age_min: 18 — Page 12, Participants and Setting — «Participants' ages ranged from 18 to 47 years»
- age_max: 47 — Page 12, Participants and Setting — «Participants' ages ranged from 18 to 47 years»
- pct_female: 63.7 — Page 12, Table 1 — «Gender Female 128 63.7 Male 73 36.3»
- mode: online — Page 13, Data collection process and tools — «A survey battery ... was administered in person by the researcher. ... participants were invited to complete the survey by scanning a QR code.»
- attention_checks: NR — Page 14, Data Analysis — «Prior to the main analyses, data were screened for missing values, normality, and outliers.»
- pub_status: preprint — Page 1 — «Research Article ... Posted Date: December 2nd, 2026 DOI: https://doi.org/10.21203/rs.3.rs-11833579/v1»
- language: English — Full text — «Exploring the Role of Critical Thinking and Academic Procrastination in GenAI Dependency and Cognitive Engagement»
- funding_coi: Funding NR; no competing interests reported — Page 1 — «Additional Declarations: No competing interests reported.»
- notes: AI system coded general_chatbot because the exposure is generative AI (GenAI) dependency without naming specific tools; the scale items refer to 'artificial intelligence' generally (could alternatively be ai_unspecified). Mode: researcher administered in person during class breaks, but responses were given via a QR-code (online) survey. No reliability coefficients reported for any scale. Screening was only for missing values, normality and univariate outliers (z ±3.29); no careless-responding screening.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample of students accessible to the researcher. — Page 12, Research Design — «Data were collected using a convenience sampling, targeting pre-service language teachers studying in the ELT program and were easily accessible to the researc…»
2. отклик: **unclear** — Response rate and number invited not reported. — Page 13 — «Participation was facilitated during class breaks with their instructors' permission»
3. валидная шкала зависимости от ИИ: **yes** — Dependence on AI scale (Morales-García et al., 2024), Turkish adaptation with published validity/reliability study (Savaş, 2024). — Page 13, Data collection tools — «The scale, developed by Morales-García et al. (2024), was adapted into Turkish by Savaş (2024) to examine its reliability and validity.»
4. надёжность шкалы ИИ в выборке: **unclear** — No alpha or omega reported for this sample. — Page 13 — «The 5-item scale measures the level of dependence on artificial intelligence among university students, using a 5-point Likert-type scale.»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (academic procrastination) was measured with the published APS short form (McCloskey, 2011; Turkish validation Balkıs & Duru). — Page 13 — «The short form of the APS, developed by McCloskey (2011), was validated by Balkıs and Duru (2021) on tertiary-level students.»
6. качество данных: **unclear** — Only missing values, normality and outliers screened; no attention checks or careless-responding rule reported. — Page 14, Data Analysis — «Prior to the main analyses, data were screened for missing values, normality, and outliers.»

Правки:
- 

Проверено: да

---

## ST190 · Lau 2026 · PsyArXiv

Основной отчёт R7523: [текст](../../fulltext/text/R7523.txt) · [PDF](../../fulltext/pdf/R7523.pdf) — «Maladaptive AI Use for Learning: A Regulatory-Failure Framework, Scale Development, Nomological Network, and Links to Reduced Learning Outcomes» — [DOI](https://doi.org/10.31234/osf.io/qdjuz_v1)
Не выписано ИИ: Study 1 (5 undergraduate judges): content validation only. Study 2 (n = 200, US Prolific): EFA of MAUL items only. Study 3 (n = 279, US Prolific): CFA only. None of the three has correlates. Study 5 (n = 64, Singapore subject pool): one-week test-retest of MAUL only. Study 6 (n = 83, Singapore subject pool): outcomes are GPA, writing-task performance and overconfidence, which are not dictionary constructs, and only regression coefficients are reported.
Лонгитюд (для описания): NA. Study 5 is a one-week test-retest of the MAUL only (r = .78, ICC = .77) and has no correlates.
Расхождения в тексте: The text (pp. 31-35) matches Tables 2 and 3. The text reports AI literacy as "r ≈ .00"; this pair is not extracted. Figures 3 and 4 show the same total-score coefficients as path diagrams; nothing extra was extracted from them. Subscale values in Table 2 come from the validity CFA model and those in Table 3 from the nomological CFA model; the two models differ. Table S1 labels openness alpha (.66) as "Openness to Experience", while Table 3 says "Open-mindedness". Not extracted (no dictionary key): Negative affect (PANAS-SF; total .11, UR .14, SP .15, IC .04), maladaptive coping, controlled motivation, AI attachment, social influence, AI attitudes, AI fatigue, AI literacy, critical thinking in AI use, and surface motive/strategy. Negative affect could arguably be coded as distress or neuroticism; the reviewer should decide. Correlations of the MAUL with GAIDS Cognitive preoccupation (.59…
Заметка ИИ: Only Study 4 gives zero-order associations between AI-dependence scores and dictionary correlates. Total-score rows are observed correlations; subscale rows are latent-factor correlations. The GAIDS subscales were measured, but no correlations with eligible correlates are reported for them.

### ST190-1 · Study 4: US higher education students via Prolific (n = 283)
Отчёты: R7523 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7523_1 · total (T2) | **wellbeing** · PANAS Short Form (Thompson, 2007) Positive affect | pearson | **.02** | **283** | 1 | Table 2, p. 33 | «Positive affect / .02 / .00 / −.06 / .10» |
| E2 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **wellbeing** · PANAS Short Form (Thompson, 2007) Positive affect | latent | **.00** | **283** | 1 | Table 2, p. 33 | «Positive affect / .02 / .00 / −.06 / .10» |
| E3 | ADHOC_R7523_1 · Shallow Processing (T2) | **wellbeing** · PANAS Short Form (Thompson, 2007) Positive affect | latent | **−.06** | **283** | 1 | Table 2, p. 33 | «Positive affect / .02 / .00 / −.06 / .10» |
| E4 | ADHOC_R7523_1 · Illusory Competence (T2) | **wellbeing** · PANAS Short Form (Thompson, 2007) Positive affect | latent | **.10** | **283** | 1 | Table 2, p. 33 | «Positive affect / .02 / .00 / −.06 / .10» |
| E5 | ADHOC_R7523_1 · total (T2) | **ai_anxiety** · Artificial Intelligence Anxiety Scale (Wang & Wang, 2022) t… | pearson | **.12** | **283** | 1 | Table 3, p. 37 | «AI anxiety / .12* / .16* / .22** / −.01» |
| E6 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **ai_anxiety** · Artificial Intelligence Anxiety Scale (Wang & Wang, 2022) t… | latent | **.16** | **283** | 1 | Table 3, p. 37 | «AI anxiety / .12* / .16* / .22** / −.01» |
| E7 | ADHOC_R7523_1 · Shallow Processing (T2) | **ai_anxiety** · Artificial Intelligence Anxiety Scale (Wang & Wang, 2022) t… | latent | **.22** | **283** | 1 | Table 3, p. 37 | «AI anxiety / .12* / .16* / .22** / −.01» |
| E8 | ADHOC_R7523_1 · Illusory Competence (T2) | **ai_anxiety** · Artificial Intelligence Anxiety Scale (Wang & Wang, 2022) t… | latent | **−.01** | **283** | 1 | Table 3, p. 37 | «AI anxiety / .12* / .16* / .22** / −.01» |
| E9 | ADHOC_R7523_1 · total (T2) | **procrastination** · Academic Procrastination Scale short form (McCloskey, 2011) | pearson | **.29** | **283** | 1 | Table 3, p. 37 | «Academic procrastination / .29*** / .28*** / .40*** / .18*» |
| E10 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **procrastination** · Academic Procrastination Scale short form (McCloskey, 2011) | latent | **.28** | **283** | 1 | Table 3, p. 37 | «Academic procrastination / .29*** / .28*** / .40*** / .18*» |
| E11 | ADHOC_R7523_1 · Shallow Processing (T2) | **procrastination** · Academic Procrastination Scale short form (McCloskey, 2011) | latent | **.40** | **283** | 1 | Table 3, p. 37 | «Academic procrastination / .29*** / .28*** / .40*** / .18*» |
| E12 | ADHOC_R7523_1 · Illusory Competence (T2) | **procrastination** · Academic Procrastination Scale short form (McCloskey, 2011) | latent | **.18** | **283** | 1 | Table 3, p. 37 | «Academic procrastination / .29*** / .28*** / .40*** / .18*» |
| E13 | ADHOC_R7523_1 · total (T2) | **anxiety** · STAI Trait anxiety subscale (Spielberger et al., 1983) | pearson | **.19** | **283** | 1 | Table 3, p. 37 | «Trait anxiety / .19** / .22** / .27*** / .07» |
| E14 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **anxiety** · STAI Trait anxiety subscale (Spielberger et al., 1983) | latent | **.22** | **283** | 1 | Table 3, p. 37 | «Trait anxiety / .19** / .22** / .27*** / .07» |
| E15 | ADHOC_R7523_1 · Shallow Processing (T2) | **anxiety** · STAI Trait anxiety subscale (Spielberger et al., 1983) | latent | **.27** | **283** | 1 | Table 3, p. 37 | «Trait anxiety / .19** / .22** / .27*** / .07» |
| E16 | ADHOC_R7523_1 · Illusory Competence (T2) | **anxiety** · STAI Trait anxiety subscale (Spielberger et al., 1983) | latent | **.07** | **283** | 1 | Table 3, p. 37 | «Trait anxiety / .19** / .22** / .27*** / .07» |
| E17 | ADHOC_R7523_1 · total (T2) | **neuroticism** · BFI-2-S Negative emotionality | pearson | **.04** | **283** | 1 | Table 3, p. 37 | «Negative emotionality / .04 / .07 / .13 / −.07» |
| E18 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **neuroticism** · BFI-2-S Negative emotionality | latent | **.07** | **283** | 1 | Table 3, p. 37 | «Negative emotionality / .04 / .07 / .13 / −.07» |
| E19 | ADHOC_R7523_1 · Shallow Processing (T2) | **neuroticism** · BFI-2-S Negative emotionality | latent | **.13** | **283** | 1 | Table 3, p. 37 | «Negative emotionality / .04 / .07 / .13 / −.07» |
| E20 | ADHOC_R7523_1 · Illusory Competence (T2) | **neuroticism** · BFI-2-S Negative emotionality | latent | **−.07** | **283** | 1 | Table 3, p. 37 | «Negative emotionality / .04 / .07 / .13 / −.07» |
| E21 | ADHOC_R7523_1 · total (T2) | **extraversion** · BFI-2-S Extraversion | pearson | **−.04** | **283** | 1 | Table 3, p. 37 | «Extraversion / −.04 / −.04 / −.08 / .01» |
| E22 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **extraversion** · BFI-2-S Extraversion | latent | **−.04** | **283** | 1 | Table 3, p. 37 | «Extraversion / −.04 / −.04 / −.08 / .01» |
| E23 | ADHOC_R7523_1 · Shallow Processing (T2) | **extraversion** · BFI-2-S Extraversion | latent | **−.08** | **283** | 1 | Table 3, p. 37 | «Extraversion / −.04 / −.04 / −.08 / .01» |
| E24 | ADHOC_R7523_1 · Illusory Competence (T2) | **extraversion** · BFI-2-S Extraversion | latent | **.01** | **283** | 1 | Table 3, p. 37 | «Extraversion / −.04 / −.04 / −.08 / .01» |
| E25 | ADHOC_R7523_1 · total (T2) | **agreeableness** · BFI-2-S Agreeableness | pearson | **−.05** | **283** | 1 | Table 3, p. 37 | «Agreeableness / −.05 / −.13 / −.14 / .10» |
| E26 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **agreeableness** · BFI-2-S Agreeableness | latent | **−.13** | **283** | 1 | Table 3, p. 37 | «Agreeableness / −.05 / −.13 / −.14 / .10» |
| E27 | ADHOC_R7523_1 · Shallow Processing (T2) | **agreeableness** · BFI-2-S Agreeableness | latent | **−.14** | **283** | 1 | Table 3, p. 37 | «Agreeableness / −.05 / −.13 / −.14 / .10» |
| E28 | ADHOC_R7523_1 · Illusory Competence (T2) | **agreeableness** · BFI-2-S Agreeableness | latent | **.10** | **283** | 1 | Table 3, p. 37 | «Agreeableness / −.05 / −.13 / −.14 / .10» |
| E29 | ADHOC_R7523_1 · total (T2) | **conscientiousness** · BFI-2-S Conscientiousness | pearson | **−.13** | **283** | 1 | Table 3, p. 37 | «Conscientiousness / −.13* / −.19** / −.25*** / .03» |
| E30 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **conscientiousness** · BFI-2-S Conscientiousness | latent | **−.19** | **283** | 1 | Table 3, p. 37 | «Conscientiousness / −.13* / −.19** / −.25*** / .03» |
| E31 | ADHOC_R7523_1 · Shallow Processing (T2) | **conscientiousness** · BFI-2-S Conscientiousness | latent | **−.25** | **283** | 1 | Table 3, p. 37 | «Conscientiousness / −.13* / −.19** / −.25*** / .03» |
| E32 | ADHOC_R7523_1 · Illusory Competence (T2) | **conscientiousness** · BFI-2-S Conscientiousness | latent | **.03** | **283** | 1 | Table 3, p. 37 | «Conscientiousness / −.13* / −.19** / −.25*** / .03» |
| E33 | ADHOC_R7523_1 · total (T2) | **openness** · BFI-2-S Open-mindedness | pearson | **−.17** | **283** | 1 | Table 3, p. 37 | «Open-mindedness / −.17** / −.19** / −.16* / −.15*» |
| E34 | ADHOC_R7523_1 · Uncritical Reliance (T2) | **openness** · BFI-2-S Open-mindedness | latent | **−.19** | **283** | 1 | Table 3, p. 37 | «Open-mindedness / −.17** / −.19** / −.16* / −.15*» |
| E35 | ADHOC_R7523_1 · Shallow Processing (T2) | **openness** · BFI-2-S Open-mindedness | latent | **−.16** | **283** | 1 | Table 3, p. 37 | «Open-mindedness / −.17** / −.19** / −.16* / −.15*» |
| E36 | ADHOC_R7523_1 · Illusory Competence (T2) | **openness** · BFI-2-S Open-mindedness | latent | **−.15** | **283** | 1 | Table 3, p. 37 | «Open-mindedness / −.17** / −.19** / −.16* / −.15*» |

- E1: α ИИ .88, α коррелята .84; заметка: Observed-score correlation (standardised covariance from an observed covariance model)
- E2: α ИИ .81, α коррелята .84; заметка: Latent-factor correlation from the validity CFA model
- E3: α ИИ .76, α коррелята .84; заметка: Latent-factor correlation from the validity CFA model
- E4: α ИИ .77, α коррелята .84; заметка: Latent-factor correlation from the validity CFA model
- E5: α ИИ .88, α коррелята .95; заметка: Observed-score correlation
- E6: α ИИ .81, α коррелята .95; заметка: Latent-factor correlation from the nomological CFA model
- E7: α ИИ .76, α коррелята .95; заметка: Latent-factor correlation from the nomological CFA model
- E8: α ИИ .77, α коррелята .95; заметка: Latent-factor correlation from the nomological CFA model
- E9: α ИИ .88, α коррелята .94; заметка: Observed-score correlation
- E10: α ИИ .81, α коррелята .94; заметка: Latent-factor correlation from the nomological CFA model
- E11: α ИИ .76, α коррелята .94; заметка: Latent-factor correlation from the nomological CFA model
- E12: α ИИ .77, α коррелята .94; заметка: Latent-factor correlation from the nomological CFA model
- E13: α ИИ .88, α коррелята .92; заметка: Observed-score correlation
- E14: α ИИ .81, α коррелята .92; заметка: Latent-factor correlation from the nomological CFA model
- E15: α ИИ .76, α коррелята .92; заметка: Latent-factor correlation from the nomological CFA model
- E16: α ИИ .77, α коррелята .92; заметка: Latent-factor correlation from the nomological CFA model
- E17: α ИИ .88, α коррелята .85; заметка: Observed-score correlation
- E18: α ИИ .81, α коррелята .85; заметка: Latent-factor correlation from the nomological CFA model
- E19: α ИИ .76, α коррелята .85; заметка: Latent-factor correlation from the nomological CFA model
- E20: α ИИ .77, α коррелята .85; заметка: Latent-factor correlation from the nomological CFA model
- E21: α ИИ .88, α коррелята .77; заметка: Observed-score correlation
- E22: α ИИ .81, α коррелята .77; заметка: Latent-factor correlation from the nomological CFA model
- E23: α ИИ .76, α коррелята .77; заметка: Latent-factor correlation from the nomological CFA model
- E24: α ИИ .77, α коррелята .77; заметка: Latent-factor correlation from the nomological CFA model
- E25: α ИИ .88, α коррелята .76; заметка: Observed-score correlation
- E26: α ИИ .81, α коррелята .76; заметка: Latent-factor correlation from the nomological CFA model
- E27: α ИИ .76, α коррелята .76; заметка: Latent-factor correlation from the nomological CFA model
- E28: α ИИ .77, α коррелята .76; заметка: Latent-factor correlation from the nomological CFA model
- E29: α ИИ .88, α коррелята .81; заметка: Observed-score correlation
- E30: α ИИ .81, α коррелята .81; заметка: Latent-factor correlation from the nomological CFA model
- E31: α ИИ .76, α коррелята .81; заметка: Latent-factor correlation from the nomological CFA model
- E32: α ИИ .77, α коррелята .81; заметка: Latent-factor correlation from the nomological CFA model
- E33: α ИИ .88, α коррелята .66; заметка: Observed-score correlation; correlate alpha below .70
- E34: α ИИ .81, α коррелята .66; заметка: Latent-factor correlation from the nomological CFA model
- E35: α ИИ .76, α коррелята .66; заметка: Latent-factor correlation from the nomological CFA model
- E36: α ИИ .77, α коррелята .66; заметка: Latent-factor correlation from the nomological CFA model

**⚠ Проверка скриптом (обратите внимание):**
- E1, E2, E3, E4, E23, E24, E27, E28: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей

**Ключевые поля выборки:**
- **n_analysed: 283** — p. 23; p. 37 (female n = 156; male n = 127) — «we used Prolific to recruit 283 higher education students from the U.S.»
- **population: university_students** — p. 23 — «283 higher education students from the U.S. (55.12% female; aged 18–41 years»
- **sampling: quota or online panel** — p. 23, Study 4 Participants and Procedure — «we used Prolific to recruit 283 higher education students from the U.S.»
- **ai_system: ai_unspecified** — p. 19, Table 1 preamble — «These tools include generative AI systems (e.g., ChatGPT, Gemini, Claude) as well as other AI-enabled applications that generate instant answers, summaries, and step-by-step solutions for schoolwork»

**Остальные поля:**
- country: USA — p. 23, Study 4 Participants and Procedure — «we used Prolific to recruit 283 higher education students from the U.S.»
- data_years: NR — NR — «NR»
- design: validation study — p. 22, Study 4 — «Study 4 aimed to evaluate evidence for convergent and discriminant validity, examine the maladaptive AI use for learning construct's nomological network, and t…»
- clinical_group: NA — NA — «NA»
- age_mean: 25.64 — p. 23 — «aged 18–41 years; Mage = 25.64, SDage = 6.31»
- age_sd: 6.31 — p. 23 — «Mage = 25.64, SDage = 6.31»
- age_min: 18 — p. 23 — «aged 18–41 years»
- age_max: 41 — p. 23 — «aged 18–41 years»
- pct_female: 55.12 — p. 23 — «(55.12% female; aged 18–41 years»
- mode: online — p. 23 — «we used Prolific to recruit 283 higher education students»
- attention_checks: NR — NR — «NR»
- pub_status: preprint — Header metadata — «venue: PsyArXiv; DOI: 10.31234/osf.io/qdjuz_v1»
- language: English — Full text — «Maladaptive AI Use for Learning: A Regulatory-Failure Framework, Scale Development, Nomological Network, and Links to Reduced Learning Outcomes»
- funding_coi: Singapore MOE Academic Research Fund Tier 1 (25-SOSS-SMU-006) and Lee Kong Chian Fund (via SMU) grants to A. Hartanto; no conflicts of interest declared — p. 1, Author Note — «the corresponding authors report no financial or non-financial conflicts of interest. This research was supported by grants awarded to Andree Hartanto by Singa…»
- notes: Exposure is the study-specific Maladaptive AI Use for Learning Scale (12 items). Total-score correlations are observed-score correlations (standardised covariances from an observed covariance model). Subscale correlations are latent-factor correlations from CFA models; the correlates enter as observed composites. The scale asks about 'AI tools' broadly, with examples ChatGPT, Gemini and Claude; the reviewer may prefer general_chatbot. GAIDS Cognitive preoccupation and Negative consequences were measured, but they were correlated only with the MAUL scale, not with any eligible correlate, so no…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Recruited via the Prolific crowdsourcing panel — p. 23 — «we used Prolific to recruit 283 higher education students from the U.S.»
2. отклик: **unclear** — No response rate reported — NR — «NR»
3. валидная шкала зависимости от ИИ: **yes** — Scale developed and validated in this report (content validation, EFA, CFA, invariance, test-retest) — p. 2, Abstract — «developed and validated a 12-item measure... Studies 3 and 4 confirmed this structure, with robust factor loadings and good internal consistency»
4. надёжность шкалы ИИ в выборке: **yes** — Total alpha = .88; subscale alphas .76-.81 — p. 23, Measures — «Reliability was good for the total score (α = .88) and ranged from acceptable to good across all dimensions: Uncritical Reliance (α = .81), Shallow Processing …»
5. валидные шкалы коррелятов: **yes** — All extracted correlates use published instruments (PANAS-SF, AIAS, Academic Procrastination Scale short form, STAI-T, BFI-2-S) — Table S1, pp. 92-95 — «Positive and Negative Affect Schedule Short Form (Thompson, 2007)... Short form of the Academic Procrastination Scale (McCloskey, 2011)... Big Five Inventory–2…»
6. качество данных: **unclear** — No attention checks or careless-responding screening reported for Study 4 — NR — «NR»

Правки:
- 

Проверено: да

---

## ST191 · Li 2026 · Scientific Reports

Основной отчёт R7540: [текст](../../fulltext/text/R7540.txt) · [PDF](../../fulltext/pdf/R7540.pdf) — «Academic stress and AI dependence among university students: a moderated mediation model of cognitive offloading motivation and critical thinking» — [DOI](https://doi.org/10.1038/s41598-026-82906-8)
Расхождения в тексте: The text and Table 2 agree (academic stress–AI dependence r = 0.225). Latent factor correlations are given only in part: range -0.132 to 0.437, COM–AI dependence 0.437 and stress–critical thinking -0.062. The latent stress–AI dependence correlation is not reported, so no latent row is extracted. Figures 2 and 3 show model-based fitted values and conditional indirect effects, not correlations; nothing was extracted from them. The abstract's b = .265 (stress→COM) equals the zero-order r = 0.265 in Table 2. Unusual dates: received 7 October 2026, accepted 25 November 2026.
Заметка ИИ: One eligible pair (AI dependence total × academic stress). Cognitive offloading motivation and AI-context critical thinking are not dictionary constructs, so they were not extracted. Reviewer should check two ratings: rob_3 (ad hoc items with in-report CFA, rated yes) and rob_5 (adapted PAS short form, rated no).

### ST191-1 · Three universities in Guangxi, CHN, university students, n=1178
Отчёты: R7540 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7540_1 · total (T4) | **academic_stress** · Academic stress, 5 items adapted from the Perception of Aca… | pearson | **0.225** | **1178** | 1 | Table 2 (page 7); also Results text page 6 | «3. AI dependence / 2.727 / 0.736 / 0.225*** / 0.380*** / 1.000» |

- E1: α ИИ 0.880 (omega 0.905), α коррелята 0.860 (omega 0.892); заметка: Correlate is a study-specific 5-item adaptation of PAS. The latent (CFA) correlation for this pair is not reported (only its range -0.132 to 0.437 is given).

**Ключевые поля выборки:**
- **n_analysed: 1178** — Page 4, Method; Table 1 — «The analytic sample comprised 1,178 students.»
- **population: university_students** — Page 4, Method — «Full-time undergraduate and postgraduate students were recruited»
- **sampling: convenience** — Page 4, Method; Page 11, Limitations — «Full-time undergraduate and postgraduate students were recruited through class WeChat groups, course instructors' assistance, and campus online forums. The questionnaire was administered via Wenjuanxing»
- **ai_system: general_chatbot** — Page 4, Method — «Eligibility required current enrollment and at least one use of generative AI for academic purposes in the past month.»

**Остальные поля:**
- country: CHN — Page 4, Method — «at three universities in Guangxi, China: a provincial key normal university, a comprehensive university, and a local undergraduate college.»
- data_years: 2025 — Page 4, Method — «Data were collected from March 1 to June 15, 2025, at three universities in Guangxi, China»
- design: cross-sectional — Page 4, Method — «We used a cross-sectional online survey design.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 1 — «Age | 18–20 | 530 | 45.0 | 21–23 | 531 | 45.0 | 24–28 | 117 | 10.0»
- age_sd: NR — Table 1 — «Age | 18–20 | 530 | 45.0 | 21–23 | 531 | 45.0 | 24–28 | 117 | 10.0»
- age_min: 18 — Page 4, Method — «participants were 18 to 28 years old»
- age_max: 28 — Page 4, Method — «participants were 18 to 28 years old»
- pct_female: 52.1 — Page 4, Method; Table 1 — «The final sample included 564 men (47.9%) and 614 women (52.1%)»
- mode: online — Page 4, Method — «The questionnaire was administered via Wenjuanxing (www.wjx.cn).»
- attention_checks: yes — Page 4, Method — «The screening log classified these exclusions as 74 under the completion-time rule (< 60 s), 39 under the straightlining rule, and 9 meeting both criteria.»
- pub_status: journal — Page 1 — «Scientific Reports | (2026) 16:42274»
- language: English — Page 1 — «Academic stress and AI dependence among university students: a moderated mediation model of cognitive offloading motivation and critical thinking»
- funding_coi: No specific funding; authors declare no competing interests — Page 13, Funding; Declarations — «This research received no specific grant from any public, commercial, or not-for-profit funding agency. ... The authors declare no competing interests.»
- notes: Single pooled sample from three universities (A n=471, B n=412, C n=295) analysed together; ICCs 0.001–0.012. AI system described only as 'generative AI' (coded general_chatbot). Age reported only in bands (18–20, 21–23, 24–28). Other variables (cognitive offloading motivation, AI-context critical thinking) are not in the construct dictionary and were not extracted. 1,300 submissions, 122 excluded by screening; 90.6% is a retention rate, not a response rate.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Nonprobability convenience sample recruited via WeChat groups, instructors and forums, collected through Wenjuanxing. — Page 11, Limitations — «the sample was a nonprobability sample from three universities in Guangxi, China. Recruitment through class WeChat groups, instructor assistance, and campus fo…»
2. отклик: **unclear** — No invitation response rate reported; the 90.6% figure is explicitly the retention after screening. — Page 4, Method — «The 90.6% figure is the proportion of records retained after screening (1,178/1,300), not an invitation response rate.»
3. валидная шкала зависимости от ИИ: **yes** — Six study-developed items with no published validation, but this report gives psychometric evidence: four-factor ordinal CFA (loadings .752-.814, good fit), CR and AVE. Reviewer should check whether in-report CFA is eno… — Page 5, Measures; Table 3 — «AI dependence was measured with six items developed by the research team before data collection ... AI dependence | 6 | 0.880 | 0.905 | 0.905 | 0.613 | 0.752-0…»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha = .880 and omega = .905 in this sample. — Page 5, Measures; Table 3 — «Internal consistency was alpha = 0.880 and omega = 0.905.»
5. валидные шкалы коррелятов: **no** — Academic stress was measured with a five-item, study-specific adaptation of selected PAS content, using a different response format. This short form has no published validation; only in-sample CFA is reported. — Page 5, Measures — «Academic stress was measured with five Chinese-language items adapted for this study from selected content in the original 18-item PAS»
6. качество данных: **yes** — Rules for completion time (<60 s), straightlining and duplicate submissions applied. — Page 4, Method — «74 under the completion-time rule (< 60 s), 39 under the straightlining rule, and 9 meeting both criteria. Duplicate-submission flags were included within thes…»

Правки:
- 

Проверено: да

---

## ST192 · Li 2026 · Behavioral Sciences

Основной отчёт R7542: [текст](../../fulltext/text/R7542.txt) · [PDF](../../fulltext/pdf/R7542.pdf) — «AI Attitudes and Academic Procrastination in University Students: The Serial Mediating Roles of Maladaptive Perfectionism and AI Dependence» — [DOI](https://doi.org/10.3390/bs16122379)
Расхождения в тексте: The text and Table 2 agree. The text gives r = 0.337 for maladaptive perfectionism–procrastination and r = −0.428 for positive attitudes–risk tolerance, both matching the table. The correlation of AI dependence with procrastination appears only in Table 2 (0.296). The report gives no correlations with procrastination for the two AI-dependence factors ("AI involvement and craving", α = 0.848; "AI coping and negative consequences", α = 0.773); they were used only as mediators. Correlations with the frequency-only PASS score are also not reported. Figure 3 (LPA profiles) shows profile means only and contains no correlations.
Заметка ИИ: Correlates in Table 2 that were not extracted because they fit no dictionary key: maladaptive perfectionism (r = 0.449), adaptive perfectionism (0.268) and GAAIS positive attitudes toward AI (0.474). The GAAIS "AI risk tolerance" score (negative-attitudes subscale, reverse-scored; r = −0.307; α = 0.739) was also not extracted. It measures concern, distrust and negative emotions toward AI, which overlaps with ai_anxiety (reversed), but it is a general attitude scale, not an AI-anxiety instrument. The reviewer should decide whether to code it as ai_anxiety (direction reversed). Table 2 row: "AI…

### ST192-1 · Chinese university students (undergraduate and graduate), Wenjuanxing online survey, CHN, n=1102
Отчёты: R7542 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | BERGEN_ADAPTED · total (T1) | **procrastination** · Procrastination Assessment Scale–Students (PASS), Chinese v… | pearson | **0.296** | **1102** | 1 | Page 11, Table 2 | «Academic procrastination 3.35 0.66 0.297 *** −0.325 *** 0.296 *** (0.913)» |

- E1: α ИИ 0.843, α коррелята 0.913; заметка: PASS total includes frequency, distress and wish-to-reduce items. The correlation with the frequency-only score was not reported.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.31 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 1102** — Page 11, Table 2 — «Table 2. Descriptive statistics, reliability, and correlation matrix of the study variables (N = 1102).»
- **population: university_students** — Page 7, Table 1 — «Undergraduate 486 44.1 | Master's student 521 47.3 | Doctoral student 95 8.6»
- **sampling: convenience** — Page 6, Section 2.1 — «The present study adopted a combination of convenience sampling and snowball sampling.»
- **ai_system: ai_unspecified** — Page 8, Section 2.2.3 — «the present study replaced "social media" in the BSMAS with "AI tools" while keeping the remaining content unchanged»

**Остальные поля:**
- country: CHN — Page 18, Section 4 — «in a sample of 1102 Chinese university students using a cross-sectional design»
- data_years: 2026 — Page 6, Section 2.1 — «Questionnaires were distributed via the Wenjuanxing (Questionnaire Star) platform from March to April 2026»
- design: cross-sectional — Page 1, Abstract — «A cross-sectional survey was conducted with 1102 university students.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 7, Table 1 — «Age group 18–25 years 907 82.3 | 26–30 years 195 17.7»
- age_sd: NR — Page 7, Table 1 — «Age group 18–25 years 907 82.3 | 26–30 years 195 17.7»
- age_min: 18 (lower bound of lowest age group; exact minimum NR) — Page 7, Table 1 — «Age group 18–25 years 907 82.3»
- age_max: 30 (upper bound of highest age group; exact maximum NR) — Page 7, Table 1 — «26–30 years 195 17.7»
- pct_female: 48.3 — Page 7, Table 1 — «Female 532 48.3»
- mode: online — Page 6, Section 2.1 — «Questionnaires were distributed via the Wenjuanxing (Questionnaire Star) platform»
- attention_checks: yes — Page 6, Section 2.1 — «after excluding those that failed the attention-check items or were completed too quickly, 1102 valid questionnaires were obtained»
- pub_status: journal — Page 1 — «Behav. Sci. 2026, 16, 2379 https://doi.org/10.3390/bs16122379 Article»
- language: English — Page 1 — «AI Attitudes and Academic Procrastination in University Students: The Serial Mediating Roles of Maladaptive Perfectionism and AI Dependence»
- funding_coi: No external funding; authors declare no conflicts of interest — Page 24 — «Funding: This research received no external funding. ... Conflicts of Interest: The authors declare no conflicts of interest.»
- notes: Recruitment combined convenience and snowball sampling. Graduate students make up 55.9% of the sample. The number and location of institutions were not recorded. The AI-dependence measure has a two-factor structure. Only the total score is correlated with correlates in Table 2.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience and snowball sampling via Wenjuanxing, social media and university communities — Page 6, Section 2.1 — «The present study adopted a combination of convenience sampling and snowball sampling. Questionnaires were distributed via the Wenjuanxing (Questionnaire Star)…»
2. отклик: **unclear** — Response rate not reported; only 1114 collected and 1102 valid — Page 6, Section 2.1 — «A total of 1114 questionnaires were collected; after excluding those that failed the attention-check items or were completed too quickly, 1102 valid questionna…»
3. валидная шкала зависимости от ИИ: **yes** — Adapted BSMAS; validation reported in this report (EFA, CFA, bifactor, criterion validity), though the one-factor structure fit poorly (two factors, RMSEA = 0.206) — Page 10, Section 3.2.1 — «Regarding construct validity, in the exploratory factor analysis, KMO = 0.801 ... parallel analysis suggested extracting two factors»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.843 in this sample — Page 10, Section 3.2.1 — «the Cronbach's α of the total scale was 0.843»
5. валидные шкалы коррелятов: **yes** — Academic procrastination was measured with the published PASS (Chinese version by Guan, 2006) — Page 8, Section 2.2.4 — «The Procrastination Assessment Scale–Students (PASS), developed by Solomon and Rothblum (1984), was used to measure academic procrastination.»
6. качество данных: **yes** — Attention-check items and a rule excluding responses completed too quickly — Page 6, Section 2.1 — «after excluding those that failed the attention-check items or were completed too quickly»

Правки:
- 

Проверено: да

---

## ST193 · Li 2026 · Frontiers in psychology

Основной отчёт R7553: [текст](../../fulltext/text/R7553.txt) · [PDF](../../fulltext/pdf/R7553.pdf) — «The association between large language model dependence and academic anxiety among nursing students: statistical indirect associations through artificial intel…» — [DOI](https://doi.org/10.3389/fpsyg.2026.1917190)
Расхождения в тексте: The text, abstract and tables agree. Reliability is the same throughout (α 0.914–0.944, CR 0.935–0.954, AVE 0.560–0.721), and the HTMT range is 0.485–0.733. The latent LMD–AIA correlation in Table 3 (0.580) equals the LMD→AIA path in Table 5, as expected for a single-predictor path. Not extracted: HTMT ratios (Table 2) and the path coefficients and indirect effects in Tables 5 and 7 and Figure 2 (SEM betas adjusted for age and sex). Correlations with academic burnout (AB) were also left out because burnout has no key in the dictionary. Figure 2 shows path coefficients only, not correlations.
Заметка ИИ: Exposures are two shortened AI scales: LMD (11 items) and AIA (9 items). The only correlate that fits the dictionary is academic anxiety, which is coded as academic_stress. The only correlations are latent PLS construct correlations from Table 3. Age was reported in categories only.

### ST193-1 · Nursing students incl. clinical placements, Guangdong, China (n=473)
Отчёты: R7553 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7553_1 · total (T4) | **academic_stress** · Academic Anxiety Scale (Bülbül & Odacı, 2025), 6 selected i… | latent | **0.487** | **473** | 1 | Page 7, Table 3 (Fornell–Larcker) | «LMD / 0.487 / 0.532 / 0.580 / 0.748» |
| E2 | ADHOC_R7553_2 · total (T1) | **academic_stress** · Academic Anxiety Scale (Bülbül & Odacı, 2025), 6 selected i… | latent | **0.448** | **473** | 1 | Page 7, Table 3 (Fornell–Larcker) | «AIA / 0.448 / 0.505 / 0.796» |

- E1: α ИИ 0.923, α коррелята 0.914; заметка: PLS-SEM construct correlation from Fornell–Larcker table (column AA). No observed Pearson correlation reported. Academic anxiety coded as academic_stress per dictionary.
- E2: α ИИ 0.928, α коррелята 0.914; заметка: PLS-SEM construct correlation from Fornell–Larcker table (column AA). No observed Pearson correlation reported. Academic anxiety coded as academic_stress per dictionary.

**Ключевые поля выборки:**
- **n_analysed: 473** — Page 5, 3.1 Participants; Page 6, 4.2 — «473 valid questionnaires were retained for the final analysis, representing 94.6% of those invited.»
- **population: university_students** — Page 4-5, 3.1 Participants — «All participants were enrolled nursing students, including those undertaking clinical placements as part of their nursing education. Students undertaking clinical placements retained their student status.»
- **sampling: convenience** — Page 5, 3.1 Participants — «A cross-sectional survey was conducted from March to April 2026 using convenience sampling.»
- **ai_system: general_chatbot** — Page 5, 3.2.1 and 3.2.2 — «An example item was “I believe that large language models possess all the functions I expect.” ... “I often use AI tools for longer or more frequently than I originally intended.”»

**Остальные поля:**
- country: CHN — Page 5, 3.1 Participants — «Nursing students were recruited from higher education institutions in Guangdong Province, China»
- data_years: 2026 — Page 5, 3.1 Participants — «A cross-sectional survey was conducted from March to April 2026 using convenience sampling.»
- design: cross-sectional — Page 5, 3.1 Participants — «A cross-sectional survey was conducted from March to April 2026 using convenience sampling.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 5, 3.1 Participants — «In terms of age distribution, 43.55% were aged 18–20 years, 46.09% were aged 21–23 years»
- age_sd: NR — Page 5, 3.1 Participants — «Age was reported only in categories»
- age_min: 18 (lowest reported age category) — Page 5, 3.1 Participants — «43.55% were aged 18–20 years»
- age_max: NR (open top category: 30 years and above) — Page 5, 3.1 Participants — «and 1.69% were aged 30 years and above.»
- pct_female: 80.3 — Page 5, 3.1 Participants — «Among them, 19.7% were male and 80.3% were female.»
- mode: online — Page 5, 3.1 Participants — «Questionnaire links were distributed through student groups, placement-related communication groups, and relevant online channels.»
- attention_checks: yes — Page 5, 3.1 Participants — «After screening and excluding invalid questionnaires, including incorrectly completed questionnaires and duplicate submissions, 473 valid questionnaires were r…»
- pub_status: journal — Page 1 — «Frontiers in Psychology ... TYPE Original Research»
- language: English — Full text — «The association between large language model dependence and academic anxiety among nursing students»
- funding_coi: No financial support received; authors declare no conflicts of interest. — Page 12, Funding; Conflict of interest — «The author(s) declared that financial support was not received for this work and/or its publication. ... conducted in the absence of any commercial or financia…»
- notes: Only latent (PLS Fornell-Larcker) correlations reported; no observed Pearson matrix. Academic anxiety (Academic Anxiety Scale, Bülbül & Odacı 2025) coded as academic_stress per dictionary (academic anxiety excluded from 'anxiety'). Academic burnout not in construct dictionary, not extracted. LMD–AIA correlation (.580) is between two exposure instruments, not extracted. ai_system coded general_chatbot because the LMD scale concerns large language models; AIA items refer to 'AI tools' generally (reviewer may prefer 'mixed').

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sampling via online student and placement groups. — Page 5, 3.1 Participants — «A cross-sectional survey was conducted from March to April 2026 using convenience sampling.»
2. отклик: **yes** — 94.6% of 500 invited students gave valid questionnaires. — Page 5, 3.1 Participants — «473 valid questionnaires were retained for the final analysis, representing 94.6% of those invited.»
3. валидная шкала зависимости от ИИ: **yes** — 11 items selected from published, validated LLM Dependence Scale (Li et al., 2025) and 9 from validated AIA scale (El-Sayed et al., 2025); the shortened versions have measurement-model evidence in this report (loadings,… — Page 5, 3.2.1-3.2.2; Page 7, Table 1 — «Large language model dependence was assessed using 11 items selected from the instrument developed by Li et al. (2025).»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .923 (LMD) and .928 (AIA) in this sample. — Page 5, 3.2.1-3.2.2; Table 1 — «Cronbach’s α was 0.923 in the present sample. ... Cronbach’s α was 0.928 in the present sample.»
5. валидные шкалы коррелятов: **yes** — Academic anxiety measured with 6 items from a published Academic Anxiety Scale (Bülbül & Odacı, 2025); alpha .914. — Page 5, 3.2.3 — «Academic anxiety was assessed using six items selected from the Academic Anxiety Scale developed by Bülbül and Odacı (2025).»
6. качество данных: **yes** — Stated exclusion of invalid (incorrectly completed) and duplicate questionnaires. — Page 5, 3.1 Participants — «After screening and excluding invalid questionnaires, including incorrectly completed questionnaires and duplicate submissions»

Правки:
- 

Проверено: да

