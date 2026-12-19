# Проверка выписывания — файл 2 из 11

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

## ST134 · Elzeky 2026 · Nursing Forum

Основной отчёт R0692: [текст](../../fulltext/text/R0692.txt) · [PDF](../../fulltext/pdf/R0692.pdf) — «Association Between ChatGPT Reliance, Self‐Directed Learning, and Problem‐Solving Competencies Among Nursing Students: The Mediating Role of Academic Self‐Effi…» — [DOI](https://doi.org/10.1155/nuf/3301894)
Расхождения в тексте: The ROC–ASE correlation is printed as 'r = 0.248' but described as 'negatively associated'. Minus signs seem to have been lost in many places: Table 1 B = 0.248 for ROC→ASE is called a 'significant negative predictor', and the Abstract gives 'β = 0.248' as negative. Table 2/3 male β = 0.172 is negative in the text (β = −0.172), and some CIs look sign-stripped (e.g., indirect SDL CI [0.200, 0.099]). The sign should be checked against Supporting Table S1, which was not supplied. The text gives Table 3 Δβ p as <0.001 for ROC→ASE but Table 2 p = 0.574 for the same Δβ = 0.108. The ROCS-NS alpha for this sample is not reported.
Заметка ИИ: Only one effect was eligible. ASE maps to self_efficacy. SDL and problem-solving ability are not dictionary constructs. ROCS-NS subscale correlations are not reported. The correlation matrix (Supporting Table S1) was not available, so the value comes from the Results text.

### ST134-1 · Undergraduate nursing students, Faculty of Nursing, Mansoura University, Egypt (n=633)
Отчёты: R0692 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R0692_1 · total (T4) | **self_efficacy** · General Academic Self-Efficacy Scale, short 4-item version … | pearson | **0.248** | **633** | 1 | Page 6, 5.3 (Results text); Supporting Table S1 n… | «reliance was significantly and negatively associated with both ASE (r = 0.248, p < 0.001) and SDL (r = −0.197, p < 0.001)» |

- E1: α ИИ NR, α коррелята 0.919; заметка: Printed without minus sign, but the text describes the association as negative (likely r = -0.248; minus sign probably lost). Check Supporting Table S1. Value identical to the path B for ROC→ASE in Table 1.

**Ключевые поля выборки:**
- **n_analysed: 633** — Page 11, Supporting Information; Page 6, 5.2 — «Supporting Table S1: Descriptive statistics and correlation analysis between the study measures (N = 633)»
- **population: university_students** — Page 3, 4.2 — «The study targeted undergraduate nursing students»
- **sampling: convenience** — Page 3, 4.3 Data Collection — «The link was distributed through commonly used digital platforms, including university email and official WhatsApp or Telegram groups.»
- **ai_system: general_chatbot** — Page 3, 4.2 and 4.3 — «prior experience using ChatGPT for learning purposes ... A filter question on ChatGPT usage was included»

**Остальные поля:**
- country: EGY — Page 3, 4.2 Participants and Settings — «undergraduate nursing students enrolled at the Faculty of Nursing, Mansoura University, Egypt, during the 2024–2025 academic year»
- data_years: 2024 — Page 3, 4.3 Data Collection — «Data collection took place over a three-month period, from August to December 2024»
- design: cross-sectional — Page 3, 4.1 Study Design — «This study employed an analytical cross-sectional survey design»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 6, 5.2 — «most were aged 20–25 years (83.3%)»
- age_sd: NR — Page 6, 5.2 — «most were aged 20–25 years (83.3%)»
- age_min: NR — Page 6, 5.2 — «most were aged 20–25 years (83.3%)»
- age_max: NR — Page 6, 5.2 — «most were aged 20–25 years (83.3%)»
- pct_female: 69.8 — Page 6, 5.2 — «most were aged 20–25 years (83.3%) and female (69.8%)»
- mode: online — Page 3, 4.3 — «Data were collected through an online questionnaire»
- attention_checks: NR — Page 3, 4.3; Page 4, 4.5 — «The online survey was designed with mandatory response fields; therefore, no missing data were generated. Data completeness was further verified during the dat…»
- pub_status: journal — Page 1 — «Nursing Forum, 2026; 2026:3301894»
- language: English — Full text — «Association Between ChatGPT Reliance, Self-Directed Learning, and Problem-Solving Competencies Among Nursing Students»
- funding_coi: No specific funding; authors declare no conflicts of interest (note: first/last authors also developed the ROCS-NS) — Page 10, Funding; Conflicts of Interest — «This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors. ... The authors declare no conflicts of …»
- notes: Only ASE (GASE) maps to a dictionary construct (self_efficacy). SDL (SDLI) and problem-solving (PSI-20) correlates are not in the construct dictionary and were not extracted. Correlation matrix is in Supporting Table S1, which was not provided; the r value is taken from the Results text. Subscale correlations of ROCS-NS not reported. Exclusion criterion: students with diagnosed psychiatric disorders.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample of students at one faculty recruited via online link in lectures and messaging groups. — Page 3, 4.3 — «The link was distributed through commonly used digital platforms, including university email and official WhatsApp or Telegram groups.»
2. отклик: **unclear** — Number invited/eligible not reported; no response rate given. — Page 3, 4.2 — «Ultimately, 633 nursing students completed the survey, exceeding both minimum and power-based estimates.»
3. валидная шкала зависимости от ИИ: **yes** — ROCS-NS has a published development/validation study (Elzeky & Shahine 2025, ref 23). — Page 3, 4.4 Tool II — «The ROCS-NS is a validated instrument developed to assess nursing students' ROC in learning contexts [23].»
4. надёжность шкалы ИИ в выборке: **unclear** — Only development-study alpha (0.94) reported; no reliability for ROCS-NS in this sample. — Page 3, 4.4 Tool II — «high internal consistency (Cronbach's α = 0.94), and excellent test–retest reliability (ICC = 0.90)»
5. валидные шкалы коррелятов: **yes** — The extracted correlate (academic self-efficacy) measured with published GASE short version (Nielsen et al.). — Page 4, 4.4 Tool V — «The short version of the GASE, developed and validated by Nielsen et al. [8], was used to assess ASE.»
6. качество данных: **unclear** — Only mandatory fields and univariate outlier (Z-score) checks reported; no attention checks or careless-responding screening described. — Page 4, 4.5; Page 6, 5.1 — «Standardized Z scores were examined to identify potential univariate outliers»

Правки:
- E1.value = -0.248 # R0692.pdf p.6 Sec 5.3 and Abstract print r = -0.248 (minus glyph dropped in .txt extraction); matches Table 1 (-0.248)
- E1.quote = reliance was significantly and negatively associated with both ASE (r = –0.248, p < 0.001) and SDL (r = −0.197, p < 0.001)
- E1.note = alpha AI NR, alpha correlate 0.919, minus sign restored from R0692.pdf p.6 Sec 5.3 & Abstract (-0.248)

Проверено: да

---

## ST135 · Fan 2026 · Acta psychologica

Основной отчёт R0721: [текст](../../fulltext/text/R0721.txt) · [PDF](../../fulltext/pdf/R0721.pdf) — «Research on influencing factors of college students' dependence on AI painting tools: A hybrid method based on SEM-ANN.» — [DOI](https://doi.org/10.1016/j.actpsy.2026.107758)
Не выписано ИИ: Pilot pre-test of 43 college students (Section 4.1, p.4). It was used only to refine items, and no correlations are reported. Within the main sample, these correlates were not extracted because they fit no dictionary key: SE is AI painting-specific self-efficacy (AI-specific, out of scope; latent r with AID = 0.137). Also excluded: positive experience with AI tools (PE, 0.274), cognitive inertia (CI, 0.614) and information processing dependence (IPD, 0.663).
Расхождения в тексте: The text on p.7 says 'IPD (β = 0.522) and CI (β = 0.343) in the SEM model', but Table 6 and Table 9 give IPD → AID β = 0.547 and CI → AID β = 0.200. The abstract and discussion call SEM path coefficients 'positive correlations'; these are multivariable paths and were not extracted. Section 4.3 says 'aged 23 or above (1.3%)', while Table 1 says '23–25'. The age categories (<18, 19–22) leave out age 18. No observed correlation matrix is reported; only latent (Fornell-Larcker) correlations and HTMT ratios are given. Section 4.1 says the questionnaire was reviewed by experts and 'received ethical review by the Institutional Review Board'; the ethics statement names the Xinjiang Education Institute committee. Scale overall alpha = 0.905.
Заметка ИИ: One sample was extracted with one effect: the latent correlation between AI painting tool dependence and creative pressure, coded as academic_stress (mapping needs reviewer confirmation). The AI-dependence measure is a 3-item adaptation of the AICD for AI painting tools.

### ST135-1 · University students at three universities in one Chinese province, AI painting tool users (n=320)
Отчёты: R0721 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AICD · total (T4) | **academic_stress** · Creative Pressure (CP), 4 items adapted (Zhang, Yin et al.,… | latent | **0.438** | **320** | 1 | Page 6, Table 4 (Fornell-Larcker) | «Table 4 ... Construct AID IPD PE SE CI CP ... CP 0.438 0.317 0.226 0.011 0.417 0.845» |

- E1: α ИИ 0.876, α коррелята 0.908; заметка: Latent correlation from the Fornell-Larcker table (diagonal = sqrt AVE). The paper defines creative pressure as 'a form of academic stress experienced by students in artistic creation' (p.3), with items on academic workload, deadlines and evaluation anxiety. Mapping to academic_stress needs reviewe…

**Ключевые поля выборки:**
- **n_analysed: 320** — Page 5, Section 4.2 — «After excluding 47 invalid questionnaires, 320 valid questionnaires were obtained»
- **population: university_students** — Page 5, Section 4.2; Table 1 — «The study participants were selected from three universities in a specific province in China and had to meet both of the following criteria»
- **sampling: convenience** — Page 5, Section 4.2 — «This study employed purposive sampling. Due to limited research resources and time, the survey was conducted in a single province»
- **ai_system: task_assistant** — Page 5, Section 4.2; Page 1, Introduction — «they had used an AI painting tool at least once ... AI painting tools such as MidJourney and Stable Diffusion can efficiently convert text descriptions into high-quality images»

**Остальные поля:**
- country: CHN — Page 5, Section 4.2 — «The study participants were selected from three universities in a specific province in China»
- data_years: 2025 — Page 5, Section 4.2 — «From October to November 2025, a blended online and offline approach was used for the research.»
- design: cross-sectional — Page 5, Section 5.1.1 — «Given the cross-sectional design, there is a risk of common-method bias (CMB).»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 5, Table 1 — «Age <18 65 20.3% 19–22 251 78.4% 23–25 4 1.3%»
- age_sd: NR — Page 5, Table 1 — «Age <18 65 20.3% 19–22 251 78.4% 23–25 4 1.3%»
- age_min: NR — Page 5, Table 1 — «Age <18 65 20.3%»
- age_max: NR — Page 5, Table 1; Section 4.3 — «23–25 4 1.3%»
- pct_female: 65.3 — Page 5, Section 4.3; Table 1 — «females accounted for 65.3% of the sample, and males for 34.7%»
- mode: mixed — Page 5, Section 4.2 — «a blended online and offline approach was used for the research. The online questionnaire was distributed through the Wenjuanxing platform»
- attention_checks: NR — Page 5, Section 4.2 — «After excluding 47 invalid questionnaires, 320 valid questionnaires were obtained»
- pub_status: journal — Page 1 — «Acta Psychologica 270 (2026) 107758»
- language: English — Page 1 — «Research on influencing factors of college students' dependence on AI painting tools: A hybrid method based on SEM-ANN»
- funding_coi: National Social Science Fund of China (Project No. BLA220230); authors declare no competing interests — Page 9, Funding; Page 10, Declaration of competing interest — «National Social Science Fund of China "14th Five-Year Plan" 2022 Annual Education General Project ... Project Approval No. BLA220230. ... The authors declare t…»
- notes: AI dependence (AID) uses 3 items adapted from Zhang, Yin et al. (2025), the AI Chatbot Dependence Scale, reworded for AI painting tools; 7-point Likert. Age reported only in categories (<18: 20.3%; 19–22: 78.4%; 23–25: 1.3%). Age 18 is missing from the categories, and the text says '23 or above' while the table says '23–25'. About 20% of the sample is under 18, but they are coded as university students. 47 questionnaires were excluded as 'invalid' without stated criteria. Coded attention_checks NR / rob_6 unclear; the reviewer may judge otherwise. The AI tools are image generators (MidJourney…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive (non-probability) sample from three universities in one province; online part via Wenjuanxing. — Page 5, Section 4.2 — «This study employed purposive sampling.»
2. отклик: **yes** — Response rate 87.2% (367/421); valid response rate 76.0%. — Page 5, Section 4.2 — «A total of 421 students were invited, and 367 responded, yielding a response rate of 87.2%.»
3. валидная шкала зависимости от ИИ: **yes** — Items were adapted (3 items) from a published validated scale (AI Chatbot Dependence Scale, Zhang, Yin et al., 2025). CFA in this sample reported loadings, AVE = 0.710 and CR = 0.879. Note that the scale was shortened a… — Page 6, Table 3; Page 10, Appendix A — «AID (Zhang, Yin, et al., 2025) ... AID AID1 0.895 0.876 0.710 0.879»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha for AID = 0.876 in this sample. — Page 6, Table 3 — «AID AID1 0.895 0.876 0.710 0.879»
5. валидные шкалы коррелятов: **no** — The only extracted correlate (creative pressure) uses 4 items written or adapted for this study. They are attributed to Zhang, Yin et al. (2025), a chatbot dependence scale, not a published creative/academic stress inst… — Page 4, Section 4.1; Page 10, Appendix A — «an initial item pool was developed through adaptation ... CP (Zhang, Yin, et al., 2025) CP1 I feel that the academic burden of artistic creation is very heavy.»
6. качество данных: **unclear** — 47 questionnaires were excluded as invalid, but no criteria, attention checks or careless-responding rules are described. — Page 5, Section 4.2 — «After excluding 47 invalid questionnaires, 320 valid questionnaires were obtained, yielding a valid response rate of 76.0%.»

Правки:
- # verified Creative Pressure (CP1-CP4) = academic_stress; independent cohort (Oct-Nov 2025, n=320) vs R0722/ST018 (May-Jun 2026, n=580); 3-item AICD adaptation

Проверено: да

---

## ST136 · Faqeha-tul-Jannat 2026 · International Premier Journal of Languages & Literature

Основной отчёт R0727: [текст](../../fulltext/text/R0727.txt) · [PDF](../../fulltext/pdf/R0727.pdf) — «DIGITAL ATTACHMENT TO AI COMPANIONS AND LONELINESS IN YOUNG ADULTS: THE MEDIATING ROLE OF EMOTIONAL DEPENDENCY»
Расхождения в тексте: 1. The abstract gives r = .39 for digital attachment and loneliness. The Results text (3.1) and Table 1 both give r = .41, so .41 is extracted. 2. The abstract gives R² = .36 for the mediation model, but the Results text gives R² = 0.37. 3. The two instruments have different names in different places. The abstract calls them the 'Digital Attachment to AI Scale (adapted)' and the 'Emotional Dependency on Technology Scale'. The Methods call them the 'Digital Attachment to AI Companions Scale' and the 'Emotional Dependency on AI/Technology Scale'. 4. The correlation between attachment and dependency (r = .54) is between the two exposure instruments. It is not a dictionary correlate, so it is not extracted. The β = .19 (direct effect) and the PROCESS indirect effect are not extracted because they are not zero-order coefficients.
Заметка ИИ: The study is a single cross-sectional sample. The Methods describe the instruments only vaguely. No reliability values or demographics apart from the age range are given for this sample. Gender, mode of administration, data collection years and funding are not reported.

### ST136-1 · Young adult AI-companion users, Faisalabad, Pakistan (n=200)
Отчёты: R0727 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R0727_1 · total (T4) | **loneliness** · UCLA Loneliness Scale (Version 3) | pearson | **.47** | **200** | 1 | Page 7, Table 1 (continued from Page 6); also Pag… | «Loneliness / .41** .47** / -» |
| E2 | ADHOC_R0727_2 · total (T4) | **loneliness** · UCLA Loneliness Scale (Version 3) | pearson | **.41** | **200** | 1 | Page 7, Table 1 (continued from Page 6); also Pag… | «Loneliness / .41** .47** / -» |

- E1: заметка: Matches text: 'Emotional dependency and loneliness (r = 0.47, p < .01)'.
- E2: заметка: The abstract reports r = .39 for this pair. The table and Results section say .41, and the table value is used here.

**⚠ Проверка скриптом (обратите внимание):**
- E2: этого числа нет в независимом проходе ИИ по полному тексту — сверьте с таблицей

**Ключевые поля выборки:**
- **n_analysed: 200** — Page 7, Table 1 note — «Note: *p < .05, **p < .01. N = 200.»
- **population: general_adults** — Page 5, 2.2 Sample — «200 young adults between the ages of 18 and 30 from urban areas in Pakistan ... mainly from university campuses and social media»
- **sampling: convenience** — Page 5, 2.2 Sample — «Participants were chosen through convenience sampling, mainly from university campuses and social media.»
- **ai_system: ai_companion** — Page 5, 2.2 Sample — «To be included, they had to use AI companion apps like Replika or Character.AI at least once a week for three months or more.»

**Остальные поля:**
- country: PAK — Page 5, 2.2 Sample — «200 young adults between the ages of 18 and 30 from urban areas in Pakistan, specifically Faisalabad»
- data_years: NR — NR — «NR»
- design: cross-sectional — Page 5, 2.1 Research Design — «A cross-sectional survey was conducted to look at how digital attachment to AI companions, emotional dependency, and loneliness are connected among young adult…»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: 18 — Page 5, 2.2 Sample — «200 young adults between the ages of 18 and 30»
- age_max: 30 — Page 5, 2.2 Sample — «200 young adults between the ages of 18 and 30»
- pct_female: NR — NR — «NR»
- mode: NR — NR — «NR»
- attention_checks: NR — NR — «NR»
- pub_status: journal — Page 1, header — «INTERNATIONAL PREMIER JOURNAL OF LANGUAGES & LITERATURE (IPJLL) VOLUME 4, ISSUE 3 (s2), 2026»
- language: English — Full text — «This study looked into how young adults in Pakistan connect emotionally with AI companions»
- funding_coi: NR — NR — «NR»
- notes: Population is coded general_adults because participants were recruited from university campuses and social media, so they were not only students. Both AI instruments are adapted ad hoc scales, and the attachment scale is described only vaguely ('12–15 item', '5-point or 7-point'). No reliability values are reported for this sample.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sampling from university campuses and social media. — Page 5, 2.2 Sample — «Participants were chosen through convenience sampling, mainly from university campuses and social media.»
2. отклик: **unclear** — Response rate not reported. — NR — «NR»
3. валидная шкала зависимости от ИИ: **no** — Both AI-dependence measures are adapted, study-specific scales with an imprecise number of items and response format. No psychometric evidence is reported for this sample, only general claims about 'such adapted' instru… — Page 6, 2.3.1 and 2.3.3 — «A 10-item measure adapted from scales assessing emotional reliance on generative AI and technology-mediated relationships... Emerging research on AI dependency…»
4. надёжность шкалы ИИ в выборке: **unclear** — No alpha or omega reported for this sample for either AI measure. — Page 6, 2.3 — «Emerging research on AI dependency has shown acceptable reliability for such adapted instruments.»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate, loneliness, was measured with the published UCLA Loneliness Scale Version 3. — Page 6, 2.3.2 — «Developed by Russell (1996), this 20-item scale measures subjective feelings of loneliness.»
6. качество данных: **unclear** — No attention checks or data screening reported. — NR — «NR»

Правки:
- 

Проверено: да

---

## ST137 · Gökçearslan 2026 · New Directions for Child and Adolescent Development

Основной отчёт R0907: [текст](../../fulltext/text/R0907.txt) · [PDF](../../fulltext/pdf/R0907.pdf) — «GenAI Dependency Risk: Insights Through the Lens of Mindset, GenAI Literacy, and Academic Stress» — [DOI](https://doi.org/10.1155/cad/2647537)
Расхождения в тексте: (1) Table 6 has a column labelled 'Standardized estimates' (GenAI literacy→dependency 0.227; academic stress→dependency 0.038). In the text these values are called 'SE'. The Discussion gives different standardized betas (literacy→dependency β=0.39; academic stress→dependency β=0.17; growth mindset→literacy β=0.31; growth mindset→academic stress β=−0.22). Figure 2 shows 0.39 and 0.17. (2) The text says the academic stress path supports 'H4', but only H1–H3 are stated. (3) The text says 'Model estimate values are given in Table 4' and 'Model fit values are given in Table 5', but these are Tables 6 and 7. (4) The Academic Stress Scale is described as having 27 items (items 1–27) but a score range of 0–240, which implies 24 items. (5) The dependency scale is described as six items (Andreassen), while the job instrument list gives ZHANG5 as a 5-item scale. (6) The Discussion reports SEM path…
Заметка ИИ: I extracted one effect: GenAI dependency with academic stress, r = 0.106 (Table 5). GenAI literacy (r = 0.310) and growth mindset (r = 0.030) are not in the construct dictionary and were not extracted.

### ST137-1 · Turkish university students, online survey, n=276
Отчёты: R0907 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ZHANG5 · total (T4) | **academic_stress** · Academic Stress Scale (Zajacova et al., Turkish adaptation)… | pearson | **0.106** | **276** | 1 | Page 6, Table 5 | «3. Academic stress / 0.106 / 0.040 / — / —» |

- E1: α ИИ 0.743, α коррелята 0.94; заметка: Correlation type is not stated explicitly (correlational analyses in SPSS); assumed Pearson. Not significant (text: no other significant relationships, p > 0.05).

**Ключевые поля выборки:**
- **n_analysed: 276** — Page 4, 3.1 Participants; Page 6, Table 3 — «Responses from eight participants were excluded due to incomplete data, resulting in 276 valid cases for analysis.»
- **population: university_students** — Page 1, Abstract — «276 Turkish university students (67.4% female, 83% undergraduate students)»
- **sampling: convenience** — Page 4, 3.1 Participants — «A convenience sampling method was employed to select participants, focusing on students who actively use GenAI.»
- **ai_system: general_chatbot** — Page 4, 3.2.1 GenAI Dependency Scale — «In the GenAI adaptation, these items are tailored to AI tools (e.g., ChatGPT) to measure excessive reliance or "problematic use" of AI»

**Остальные поля:**
- country: TUR — Page 1, Abstract — «a questionnaire survey was administered to a sample of 276 Turkish university students»
- data_years: 2024 — Page 4, 3.1 Participants — «Data was collected from students through an online survey conducted between April and May 2024.»
- design: cross-sectional — Page 8, 6 Conclusion and Limitations — «Second, the cross-sectional design limits the ability to draw causal inferences»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 4, 3 Method — «The sociodemographic questionnaire collects information on participants' age, gender, type of university attended»
- age_sd: NR — NA — «NR»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: 67.4 — Page 6, Table 3 — «Female 186 (67.4%) 11 62 ± 4 17»
- mode: online — Page 4, 3.1 Participants — «Data were collected via an online survey (Google Form)»
- attention_checks: NR — Page 4, 3.1 Participants — «Responses from eight participants were excluded due to incomplete data»
- pub_status: journal — Page 1 — «New Directions for Child and Adolescent Development Volume 2026, Article ID 2647537, 12 pages»
- language: English — Page 1 — «GenAI Dependency Risk: Insights Through the Lens of Mindset, GenAI Literacy, and Academic Stress»
- funding_coi: No funding; authors declare no conflicts of interest — Page 10, Conflicts of Interest; Funding — «The authors declare no conflicts of interest. Funding No funding was received for this manuscript.»
- notes: Only one eligible correlate (academic stress). GenAI literacy and growth mindset are not in the construct dictionary and were not extracted. The report describes the dependency measure as six items adapted from Andreassen et al. (Bergen Facebook Addiction Scale) citing Zhang et al. [14]; the job maps it to ZHANG5 (5 items). The reviewer should check the item count. Age was collected but not reported.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through an online Google Form survey — Page 4, 3.1 Participants — «A convenience sampling method was employed to select participants»
2. отклик: **unclear** — Distributed to 'at least 400' students and 284 took part, so the response rate is at most about 71%. The exact denominator is not given and non-responders were not compared. — Page 4, 3.1 Participants — «Accordingly, the questionnaire was distributed to at least 400 students. ... A total of 284 students participated in the study.»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from a published scale (Andreassen et al.), with validation studies cited; this report also gives CFA/CR/AVE for GenAI dependency — Page 4, 3.2.1; Page 5-6, Tables 1-2 — «developed by Andreassen et al. [46] and has been validated in previous studies [35, 47]... GenAI dependency 0.874 0.560»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha 0.743 in this sample — Page 4, 3.2.1 — «In this study, Cronbach's alpha value was found to be 0.743.»
5. валидные шкалы коррелятов: **yes** — Academic stress was measured with the published Academic Stress Scale (Zajacova et al.), adapted into Turkish — Page 4, 3.2.3 — «The Academic Stress Scale was originally developed by Zajacova et al. [49] and adapted into Turkish.»
6. качество данных: **unclear** — Only incomplete responses were excluded. No attention checks or careless-responding screening are reported. — Page 4, 3.1 Participants — «Responses from eight participants were excluded due to incomplete data, resulting in 276 valid cases for analysis.»

Правки:
- E1.exposure_family = BERGEN_ADAPTED # p.4 Sec 3.2.1 uses 6-item BFAS adapted to GenAI (Zhang et al. 2024), coded BERGEN_ADAPTED (T1) per ST119-1

Проверено: да

---

## ST138 · Han 2026 · Computers and Education Artificial Intelligence

Основной отчёт R0929: [текст](../../fulltext/text/R0929.txt) · [PDF](../../fulltext/pdf/R0929.pdf) — «AI-mediated research agency formation in higher education: Autonomy, self-efficacy and innovation in early-career scientific training» — [DOI](https://doi.org/10.1016/j.caeai.2026.100674)
Расхождения в тексте: The text correlations (p. 7: r = −.355, −.321, −.279, −.112) match Table 4. Research autonomy (r = −.355) and self-reported innovative behaviour (r = −.279) were not extracted because no dictionary construct fits them. No latent correlations are reported (only HTMT, which is excluded). Supplementary tables S3–S11, including the AI-dependence inter-item correlations (S7), were not available.
Заметка ИИ: Supervisory support was coded as social_support and research self-efficacy as self_efficacy. Both are borderline and are flagged for the reviewer.

### ST138-1 · Astronomy PhD students and postdoctoral researchers, China, peer WeChat survey (n=420)
Отчёты: R0929 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R0929_1 · total (T2) | **self_efficacy** · Research self-efficacy (7 study-developed items) | pearson | **−.321** | **420** | 1 | p. 8, Table 4 | «3. Research self-efficacy / 4.083 / 1.430 / −.321*** / .551*** / 1» |
| E2 | ADHOC_R0929_1 · total (T2) | **social_support** · Supervisory support (7 study-developed items) | pearson | **−.112** | **420** | 1 | p. 8, Table 4 | «5. Supervisory support / 3.980 / 1.325 / −.112* / .532*** / .435*** / .512***» |

- E1: α ИИ .900, α коррелята .885; заметка: Domain-specific research self-efficacy (core research tasks), coded as academic self-efficacy; reviewer to confirm eligibility. Ad hoc scale.
- E2: α ИИ .900, α коррелята .871; заметка: BORDERLINE: perceived support from the research supervisor (encouragement, feedback, help during difficulty), not general perceived social support; reviewer to decide eligibility. Ad hoc scale.

**Ключевые поля выборки:**
- **n_analysed: 420** — p. 5, 3.1; Table 1 — «420 responses categorised as Normal were retained for the primary analyses»
- **population: mixed** — p. 5, Table 1 — «Academic stage PhD 237 56.4 Postdoc 183 43.6»
- **sampling: convenience** — p. 5, 3.1 — «The sample is therefore best understood as a convenience and network-based sample from Chinese astronomy research-training communities.»
- **ai_system: ai_unspecified** — p. 5, 3.2 Measures — «AI dependence was measured with 10 items capturing reliance on intelligent tools in literature organisation, coding and debugging, data analysis, writing, understanding complex literature, forming research ideas»

**Остальные поля:**
- country: CHN — p. 5, 3.1 Participants and procedure — «Participants were doctoral students and postdoctoral researchers working in astronomy-related fields in China.»
- data_years: NR — NA — «NR»
- design: cross-sectional — p. 11, 6. Limitations — «First, the study used cross-sectional self-report data.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NA — «NR»
- age_sd: NR — NA — «NR»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: NR — NA — «NR»
- mode: online — p. 5, 3.1 — «The study used an anonymous online questionnaire.»
- attention_checks: yes — p. 5, 3.2; p. 6, 3.4 — «Responses were classified using attention-check failures, excessive long-string responding, extremely low within-person variation and unusually low self-report…»
- pub_status: journal — p. 1, header — «Computers and Education: Artificial Intelligence 11 (2026) 100674»
- language: English — Full text — «AI-mediated research agency formation in higher education: Autonomy, self-efficacy and innovation in early-career scientific training»
- funding_coi: National Social Science Fund of China No. 24AGL034; authors declare no competing interests — p. 11, Funding; Declaration of competing interest — «National Social Science Fund of China No. 24AGL034. ... The authors declare that they have no known competing financial interests or personal relationships»
- notes: Population mixed: 237 PhD students (university_students) and 183 postdocs (employees). The AI-dependence scale and all correlate scales were developed for this study (7-point Likert). Age and sex not reported. 25 review and 55 removed cases excluded from the primary sample; sensitivity analyses at N=445 and N=500 report only path coefficients (Supplementary Table S11, not available). AI-use frequency was a control and was correlated with AI dependence (r = -.051), but it is not a dictionary construct.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience/network sample recruited through WeChat groups — p. 5, 3.1 — «The survey link was circulated through peer networks in WeChat student groups, classmate groups and academic communication groups.»
2. отклик: **unclear** — Number invited unknown; only the number of questionnaires received (500) is given, so no response rate — p. 5, 3.1 — «A total of 500 questionnaires were received.»
3. валидная шкала зависимости от ИИ: **yes** — Ad hoc scale, but this report gives psychometric validation: split-sample EFA/CFA, expert content review (I-CVI) and item-level CFA — p. 6, 4.2 — «In the independent confirmatory half-sample, the one-factor model fitted well, χ2(35) = 43.33, CFI = .990, TLI = .987, RMSEA = .034 and SRMR = .036»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach alpha .900 in this sample — p. 7, Table 3 — «AI dependence 10 .900 .902 .482 .600–.798»
5. валидные шкалы коррелятов: **no** — Research self-efficacy and supervisory support were measured with study-developed items and no published instrument is cited (CFA in this sample only) — p. 5, 3.2 — «Research self-efficacy was measured with seven items assessing confidence in completing core research tasks.»
6. качество данных: **yes** — Two attention checks, a seriousness item, and long-string and low-variance screening — p. 6, 4.1 — «55 responses with attention failures or other clear anomalous patterns were removed»

Правки:
- # verified Research SE -> self_efficacy (ST027/S095 precedent) and Supervisory support -> social_support (S022/S030 Teacher Support precedent)

Проверено: да

---

## ST139 · Hosoda-Urban 2026 · JMIR Publications Inc.

Основной отчёт R0993: [текст](../../fulltext/text/R0993.txt) · [PDF](../../fulltext/pdf/R0993.pdf) — «When young adults turn to AI chatbots for emotional support: Psychosocial correlates and dependence tendencies (Preprint)» — [DOI](https://doi.org/10.2196/preprints.104812)
Не выписано ИИ: There is no separate sample to exclude. The 439 participants of the 820 who never used AI chatbots for emotional self-disclosure were not given the AI-dependence subscales (dependence was reported only for users, n=381), so all correlations with dependence are based on n=381. The Pearson matrix for N=820 (Multimedia Appendix 1) has no AI-dependence variable, so nothing was extracted from it. The 380 people who failed the attention check were excluded by the authors.
Лонгитюд (для описания): NA. The study is cross-sectional. Its path models (Table 4) are cross-sectional SEM paths, not cross-lagged paths, and were not extracted.
Расхождения в тексте: 1. Publication status: the job lists the report as a preprint (DOI 10.2196/preprints.104812, preprint title "When young adults turn to AI chatbots..."). The full text supplied is the published JMIR Mental Health 2026;13:e104812 version, which has a different title, so pub_status is coded as journal. Please check this. 2. The text's Spearman values for emotional self-disclosure with emotional dependence (ρ=0.34) and with social anxiety–related dependence (ρ=0.32) match Multimedia Appendix 2. 3. Anxiety–depression correlation: r=0.88 is the Pearson value in the full N=820, while ρ=.86 is the Spearman value among the n=381 users. These are different statistics in different subsamples, not a disagreement. 4. Age, sex and the other demographics are reported only for the full N=820, not for the n=381 subsample in which the correlations were computed. 5. Correlate reliabilities in this sample …
Заметка ИИ: I extracted one sample with 8 Spearman effects: 2 AI-dependence subscales × self-esteem, loneliness, anxiety (GAD-7) and depression (PHQ-9), all from Multimedia Appendix 2 (n=381). I did not extract the ANCOVA F tests (F1,369 for loneliness) or the path β values, because they are multivariable estimates.

### ST139-1 · Japanese young adults, online research panel, emotional self-disclosure users (n=381 of 820), JPN
Отчёты: R0993 (main; incl. Multimedia Appendix 2)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R0993_1 · Emotional dependence (5 items) (T3) | **self_esteem** · Rosenberg Self-Esteem Scale (Japanese version) | spearman | **.00** | **381** | 1 | R0993 Multimedia Appendix 2 | «Self-Esteem / -.06 / .00 / -.04 / — ; P / .23 / .94 / .40» |
| E2 | ADHOC_R0993_1 · Social anxiety (4 items) (T4) | **self_esteem** · Rosenberg Self-Esteem Scale (Japanese version) | spearman | **-.04** | **381** | 1 | R0993 Multimedia Appendix 2 | «Self-Esteem / -.06 / .00 / -.04 / — ; P / .23 / .94 / .40» |
| E3 | ADHOC_R0993_1 · Emotional dependence (5 items) (T3) | **loneliness** · 3-item UCLA Loneliness Scale (UCLA-LS-3, Japanese version) | spearman | **.13** | **381** | 1 | R0993 Multimedia Appendix 2 | «Loneliness / .13 / .13 / .10 / -.49 / — ; P / .009 / .011 / .048 / <.001» |
| E4 | ADHOC_R0993_1 · Social anxiety (4 items) (T4) | **loneliness** · 3-item UCLA Loneliness Scale (UCLA-LS-3, Japanese version) | spearman | **.10** | **381** | 1 | R0993 Multimedia Appendix 2 | «Loneliness / .13 / .13 / .10 / -.49 / — ; P / .009 / .011 / .048 / <.001» |
| E5 | ADHOC_R0993_1 · Emotional dependence (5 items) (T3) | **anxiety** · GAD-7 (Japanese version) | spearman | **.24** | **381** | 1 | R0993 Multimedia Appendix 2 | «Anxiety Symptoms / .12 / .24 / .20 / -.33 / .45 / —» |
| E6 | ADHOC_R0993_1 · Social anxiety (4 items) (T4) | **anxiety** · GAD-7 (Japanese version) | spearman | **.20** | **381** | 1 | R0993 Multimedia Appendix 2 | «Anxiety Symptoms / .12 / .24 / .20 / -.33 / .45 / —» |
| E7 | ADHOC_R0993_1 · Emotional dependence (5 items) (T3) | **depression** · PHQ-9 (Japanese version) | spearman | **.23** | **381** | 1 | R0993 Multimedia Appendix 2 | «Depressive Symptoms / .08 / .23 / .19 / -.30 / .39 / .86 / —» |
| E8 | ADHOC_R0993_1 · Social anxiety (4 items) (T4) | **depression** · PHQ-9 (Japanese version) | spearman | **.19** | **381** | 1 | R0993 Multimedia Appendix 2 | «Depressive Symptoms / .08 / .23 / .19 / -.30 / .39 / .86 / —» |

- E1: α ИИ 0.80, α коррелята NR; заметка: Value from supplementary Multimedia Appendix 2; two decimals only.
- E2: α ИИ 0.81, α коррелята NR; заметка: Exposure is the social anxiety-related AI dependence subscale ('Social Anxiety-Related Dependence'). Supplement value; two decimals.
- E3: α ИИ 0.80, α коррелята NR; заметка: Supplement value; alpha .790 reported only from Japanese validation study, not this sample.
- E4: α ИИ 0.81, α коррелята NR; заметка: Supplement value; two decimals.
- E5: α ИИ 0.80, α коррелята NR; заметка: Supplement value; two decimals.
- E6: α ИИ 0.81, α коррелята NR; заметка: Supplement value; two decimals.
- E7: α ИИ 0.80, α коррелята NR; заметка: Supplement value; two decimals.
- E8: α ИИ 0.81, α коррелята NR; заметка: Supplement value; two decimals.

**Ключевые поля выборки:**
- **n_analysed: 381** — Multimedia Appendix 2 — «Spearman Correlations and Corresponding P values Among Emotional Self-Disclosure Users (n=381)»
- **population: general_adults** — p. 3, Recruitment — «Eligibility was limited to individuals aged 18 to 29 years, with no additional eligibility criteria.»
- **sampling: quota or online panel** — p. 3, Recruitment — «Participants were recruited using a nonprobability sampling approach, an online survey platform with a registered research panel»
- **ai_system: general_chatbot** — p. 3, AI Chatbot Use — «Both items referred to AI chatbots, with ChatGPT and Gemini provided as examples. Participants were not asked to identify the specific AI chatbot platforms they used.»

**Остальные поля:**
- country: JPN — p. 1, Abstract Methods — «A cross-sectional online survey of individuals aged 18 to 29 years was conducted in Japan.»
- data_years: 2026 — p. 3, Recruitment — «an online survey platform with a registered research panel, during February 2026.»
- design: cross-sectional — p. 3, Study Design — «This study used a cross-sectional online survey design»
- clinical_group: NA — NA — «NA»
- age_mean: 25.05 (full sample N=820; not reported for n=381 subgroup) — p. 5, Participant Characteristics; Table 1 — «The mean age of participants was 25.05 (SD 3.29) years»
- age_sd: 3.29 (full sample N=820) — p. 5; Table 1 — «The mean age of participants was 25.05 (SD 3.29) years»
- age_min: 18 (full sample N=820) — Table 1, p. 6 — «25.05 (3.29; 18-29) Age (years), mean (SD; range)»
- age_max: 29 (full sample N=820) — Table 1, p. 6 — «25.05 (3.29; 18-29) Age (years), mean (SD; range)»
- pct_female: 64.3 (full sample N=820; not reported for n=381 subgroup) — p. 5; Table 1 — «527 (64.3%) identified as women»
- mode: online — p. 3, Study Design — «This study used a cross-sectional online survey design»
- attention_checks: yes — p. 3, Recruitment — «380 (31.7%) were excluded because they failed an embedded attention check item, resulting in a final analytic sample of 820 (68.3%) participants.»
- pub_status: journal — p. 13 — «Originally published in JMIR Mental Health (https://mental.jmir.org), 11.Nov.2026.»
- language: English — p. 1 — «Psychosocial Correlates of AI Chatbot Use for Emotional Support Among Young Adults: Cross-Sectional Study»
- funding_coi: Japan Society for the Promotion of Science grant 23K16283; no conflicts of interest declared — p. 11, Funding; Conflicts of Interest — «funded by the Japan Society for the Promotion of Science (JSPS) grant-in-aid for scientific research (grant 23K16283). ... Conflicts of Interest None declared.»
- notes: AI dependence (emotional dependence and social anxiety-related dependence subscales, mean scores) was reported only for the 381 participants who used AI chatbots for emotional self-disclosure at least monthly. Demographics are for the full N=820. Correlations are Spearman, from supplementary Multimedia Appendix 2.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Nonprobability recruitment through an online registered research panel. — p. 3, Recruitment — «Participants were recruited using a nonprobability sampling approach, an online survey platform with a registered research panel»
2. отклик: **unclear** — Response rate could not be calculated (the 68.3% retained is the share passing the attention check, not a response rate). — p. 3, Recruitment — «Therefore, view, participation, and completion rates could not be calculated.»
3. валидная шкала зависимости от ИИ: **yes** — Two subscales of a published, validated scale (Tsuruta et al. 2023); only 2 of 5 subscales used. — p. 4, AI Chatbot Dependence — «assessed using 2 subscales from the Generative AI Dependence Tendency Scale for High School and University Students [22], a validated 22-item measure»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha in this sample .80 and .81. — p. 4, AI Chatbot Dependence — «internal consistency was good for the emotional dependence subscale (Cronbach α=0.80) and the social anxiety subscale (Cronbach α=0.81).»
5. валидные шкалы коррелятов: **yes** — All correlates measured with published validated Japanese versions: RSES, UCLA-LS-3 (3-item), GAD-7, PHQ-9. — p. 3, Measures — «Self-esteem was assessed using the 10-item Rosenberg Self-Esteem Scale (RSES)»
6. качество данных: **yes** — Embedded attention check item; failures excluded. — p. 3, Recruitment — «380 (31.7%) were excluded because they failed an embedded attention check item»

Правки:
- 

Проверено: да

---

## ST140 · Huang 2026 · Journal of Asian Medical Students Association

Основной отчёт R1012: [текст](../../fulltext/text/R1012.txt) · [PDF](../../fulltext/pdf/R1012.pdf) — «Artificial Companions and Social Well-being: From Artificial Intelligence Dependency to a Conceptual Framework for Balanced Human- Artificial Intelligence Ment…» — [DOI](https://doi.org/10.52629/jamsa.vi.1018)
Расхождения в тексте: This is a single abstract, so there is nothing to cross-check. Z-score distribution plots and comparative mean graphs are mentioned but not reproduced, so nothing was extracted from figures. The comparison of high vs. low AI dependency groups gives only p < 0.01 with no means, SDs or group sizes, so it cannot be converted.
Заметка ИИ: Conference poster abstract with minimal reporting. The one effect (AI Dependency – Social Dissatisfaction r = 0.5403, n = 295) is coded as loneliness because the correlate comes from the UCLA Loneliness Scale. Population, country, sampling and mode are not reported.

### ST140-1 · Survey of AI companion users (setting and country not described; authors from Chung Shan Medical University, Taiwan), n=295
Отчёты: R1012 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R1012_1 · total (T4) | **loneliness** · Social Dissatisfaction (adapted items from UCLA Loneliness … | pearson | **0.5403** | **295** | 1 | Page 1, Result | «Results indicated a moderate positive correlation between AI Dependency and Social Dissatisfaction (r = 0.5403)» |

- E1: заметка: Correlate is labelled 'Social Dissatisfaction' but built from UCLA Loneliness Scale elements; coded as loneliness, reviewer to confirm. Correlation type is not stated (assumed Pearson because the abstract gives r). Alpha 0.90 is reported for the questionnaire without saying which scale. Variables w…

**Ключевые поля выборки:**
- **n_analysed: 295** — Page 1, Method — «collecting data from 295 valid participants»
- **population: general_adults** — Page 1, Method — «collecting data from 295 valid participants»
- **sampling: NR** — Page 1, Method — «collecting data from 295 valid participants»
- **ai_system: ai_companion** — Page 1, Objective — «aiming to understand how interaction with Artificial Companions influences users' social satisfaction and emotional reliance»

**Остальные поля:**
- country: NR — Page 1, affiliation — «1Chung Shan Medical University (No. 110, Section 1, Jianguo N Rd, South District, Taichung City, Taiwan)»
- data_years: NR — NA — «NR»
- design: cross-sectional — Page 1, Method — «A quantitative research design was adopted, combining a structured survey with statistical correlation analysis.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NA — «NR»
- age_sd: NR — NA — «NR»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: NR — NA — «NR»
- mode: NR — Page 1, Method — «combining a structured survey with statistical correlation analysis»
- attention_checks: NR — Page 1, Method — «collecting data from 295 valid participants»
- pub_status: conference — Page 1, header and footer — «ABSTRACT BOOK EAMSC 2026 ... Scientific Poster»
- language: English — Page 1 — «Artificial Companions and Social Wellbeing: From AI Dependency to a Conceptual Framework for Balanced Human-AI Mental Support»
- funding_coi: NR — NA — «NR»
- notes: Conference poster abstract (EAMSC 2026 abstract book); very little methodological detail. Population is not described: coded general_adults only as a placeholder; reviewer to verify. Country is not stated for participants (authors' affiliation is in Taiwan). The AI system is described only as 'AI-based companions'/'Artificial Companions'; no specific products named. The questionnaire was adapted from the Internet Addiction Test (AI dependency) and the UCLA Loneliness Scale (social dissatisfaction). The single alpha (0.90) is not attributed to a specific scale. Variables were z-standardised.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Recruitment and sampling method not described. — Page 1, Method — «collecting data from 295 valid participants»
2. отклик: **unclear** — Response rate not reported. — Page 1, Method — «collecting data from 295 valid participants»
3. валидная шкала зависимости от ИИ: **no** — Ad hoc adapted questionnaire built from Internet Addiction Test elements; no validation evidence beyond one alpha. — Page 1, Method — «The adapted questionnaire integrated elements from the Internet Addiction Test and UCLA Loneliness Scale»
4. надёжность шкалы ИИ в выборке: **unclear** — One alpha of 0.90 is reported, but it is unclear whether it applies to the AI dependency score, the whole questionnaire or both. — Page 1, Method — «internal reliability was verified through Cronbach's Alpha (α = 0.90)»
5. валидные шкалы коррелятов: **no** — Social dissatisfaction was measured with adapted items drawn from the UCLA Loneliness Scale; no validation of the adapted version. — Page 1, Method — «The adapted questionnaire integrated elements from the Internet Addiction Test and UCLA Loneliness Scale»
6. качество данных: **unclear** — 'Valid participants' implies some exclusion, but no screening rule or attention check is described. — Page 1, Method — «collecting data from 295 valid participants»

Правки:
- 

Проверено: да

---

## ST141 · Kalimira 2026 · Sustainability

Основной отчёт R1165: [текст](../../fulltext/text/R1165.txt) · [PDF](../../fulltext/pdf/R1165.pdf) — «From Social Drivers to Sustainable AI Usage and Dependency in Higher Education: Roles of Trust, Perceived Competence, and Perceived Intelligence» — [DOI](https://doi.org/10.3390/su18031598)
Расхождения в тексте: Section 3.3 says Cronbach's alpha was ≥ 0.75, but Section 4.2.1 and Table 4 give a minimum of 0.747 (TAI). This does not affect the extracted scores (AID .884, FoMO .832). The hypothesis labels are inconsistent: Table 2 has H2 = WOM→AIU and H3 = SN→AIU, while Table 7 has H2 = SN→AIU and H3 = WOM→AIU. In the text, the AID-related PLS paths are only multivariable betas and were not extracted.
Заметка ИИ: The AI-dependency measure is a 6-item scale adapted from several sources. It is mapped to the CAPINDING family only because the job's instrument list says so; the report does not tie the AID items to Capinding (2024) specifically. The only eligible correlate is AI-specific FoMO, so check its eligibility for the fomo key.

### ST141-1 · University students, North Cyprus, n=965
Отчёты: R1165 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | CAPINDING · total (T2) | **fomo** · FoMO (4 adapted AI-context items) | latent | **0.671** | **965** | 1 | Page 13, Table 5 (Fornell-Larcker, below diagonal) | «FoMO / 0.671 / 0.582 / 0.816 (row FoMO, column AID; values below the diagonal are correlation coefficients between the constructs)» |

- E1: α ИИ 0.884, α коррелята 0.832; заметка: Latent (PLS construct) correlation. FoMO here is AI-specific (fear that peers using AI gain advantages), not general FoMO, so the reviewer should confirm it fits the fomo key. The HTMT value (0.782) was not extracted.

**Ключевые поля выборки:**
- **n_analysed: 965** — Page 11, Section 4.1 — «the analytic sample included 965 usable responses from students at North Cyprus universities»
- **population: university_students** — Page 11, Table 3 — «Undergraduate 660 68.4 Master's 224 23.2 Doctorate (PhD) or higher 81 8.4»
- **sampling: convenience** — Page 9, Section 3.1 — «We used convenience sampling across multiple recruitment channels (course mailing lists/Moodle, social media, and campus events)»
- **ai_system: ai_unspecified** — Page 9, Section 3.1 — «include only enrolled North Cyprus University students who reported prior academic use of AI tools»

**Остальные поля:**
- country: CYP (Northern Cyprus; not separately coded in ISO 3166) — Page 9, Section 3.1 — «The target sample consisted of undergraduate and graduate students from universities in North Cyprus.»
- data_years: 2025 — Page 9, Section 3.1 — «The recruitment phase extended from 10 April to 28 September 2025.»
- design: cross-sectional — Page 9, Section 3.1 — «The study employed a cross-sectional survey design in a higher education setting.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 11, Table 3 — «Age 17–25 Years Old 729 75.5»
- age_sd: NR — Page 11, Table 3 — «Age 17–25 Years Old 729 75.5»
- age_min: 17 (lower bound of youngest age category) — Page 11, Table 3 — «17–25 Years Old 729 75.5»
- age_max: NR (top category open: 36 years and above) — Page 11, Table 3 — «36 Years Old and Above 32 3.3»
- pct_female: 38.7 — Page 11, Table 3 — «Female 373 38.7»
- mode: online — Page 9, Section 3.1 — «course mailing lists/Moodle, social media, and campus events ... the survey link was distributed across multiple universities»
- attention_checks: yes — Page 9, Section 3.1 — «Following the data quality pre-registered screening program (poor attention or logic-check failure, straight-lining, near-zero within-scale variance), there we…»
- pub_status: journal — Page 1 — «Sustainability 2026, 18, 1598»
- language: English — Page 1 — «From Social Drivers to Sustainable AI Usage and Dependency in Higher Education»
- funding_coi: No funding; authors declare no conflicts of interest — Page 18 — «Funding: This research received no funding. ... Conflicts of Interest: The authors declare no conflicts of interest.»
- notes: AI dependency (AID) is a 6-item adapted scale (AID1–AID6). Its items were adapted from several sources [4,40,75–81], including Capinding 2024 [4]. The report does not say which source each AID item came from. The job's instrument list maps the scale to CAPINDING, but it is not the 33-item 3R's questionnaire and no subscales are reported. The only correlations are latent correlations from the PLS-SEM Fornell-Larcker table. Eligibility screening required prior academic use of AI.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience and purposive sampling through online and campus channels — Page 9, Section 3.1 — «We used convenience sampling across multiple recruitment channels»
2. отклик: **unclear** — No response rate among those invited. The 94.9% figure is the share of the 1017 submissions kept after screening, not a response rate. — Page 9, Section 3.1 — «There were a total of 1017 submissions. ... there were 965 complete cases. This gave an effective rate of 94.9 percent.»
3. валидная шкала зависимости от ИИ: **yes** — Adapted 6-item scale. Psychometric evidence is reported in this report (loadings ≥ .733, CR .912, AVE .633, Fornell-Larcker/HTMT). The source scale is not clearly named, and the authors say the modified measure needs fu… — Page 13, Table 4; Page 17, Section 5.2 — «AID1 0.803 0.884 0.912 0.633 ... The modified measure of dependency should support additional validation across disciplines, genders, and cultural contexts.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .884 for AID in this sample — Page 13, Table 4 — «AID1 0.803 0.884 0.912 0.633»
5. валидные шкалы коррелятов: **unclear** — FoMO uses AI-specific items adapted from unnamed 'validated scales', with no source instrument identified for FoMO — Page 10, Section 3.2 — «Items were adapted from previously validated scales and adjusted for context. Items sample included FoMO (e.g., "I fear that other students using AI tools are …»
6. качество данных: **yes** — Pre-registered screening for attention/logic-check failure, straight-lining and low variance — Page 9, Section 3.1; Page 10, Section 3.3 — «We removed submissions showing inattentive response patterns such as straight-lining across items or unusually low within-construct variance»

Правки:
- E1.exposure_family = ADHOC_R1165_1 # 6-item academic AI dependency citing Capinding IJEM 2024 (not 33-item IJIET CAPINDING 3Rs scale), 1 sample item printed -> T4 (requires ADHOC_R1165_1,total,T4 in instruments.csv)

Проверено: да

---

## ST142 · Kara 2026 · OSF Preprints (OSF Preprints)

Основной отчёт R1180: [текст](../../fulltext/text/R1180.txt) · [PDF](../../fulltext/pdf/R1180.pdf) — «Navigating Uncertainty in the Age of AI: AI Anxiety and AI Dependence as Serial Mediators Between Intolerance of Uncertainty and Mental Well-Being» — [DOI](https://doi.org/10.17605/osf.io/37wrp)
Расхождения в тексте: The job metadata gives the venue as OSF Preprints (DOI 10.17605/osf.io/37wrp). The full text is the typeset International Journal of Human–Computer Interaction article (DOI 10.1080/10447318.2026.2772696, published online 07 Dec 2026), so pub_status is coded as journal. The OSF DOI is the data repository named in the data availability statement. The Fornell–Larcker latent correlations are described but not reported as numbers. HTMT is reported only as a range (0.26–0.44) and is not extractable. Table 3 SEM paths are not zero-order and were not extracted. No figure-only coefficients other than the SEM diagram (Figure 1).
Заметка ИИ: One sample (n = 448, Turkish adults who use AI tools). Two effects were extracted from Table 2: DAI total with AI anxiety (0.32) and with mental well-being (−0.30).

### ST142-1 · Turkish adult AI users, online convenience sample (Kara), n=448
Отчёты: R1180 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **ai_anxiety** · Artificial Intelligence Anxiety Scale (Wang & Wang, 2022; T… | pearson | **0.32** | **448** | 1 | Page 7, Table 2 | «3. AI Dependence / 11.18 / 4.77 / 0.65 / −0.11 / 0.85 / 0.86 / 0.34 / 0.32 / –» |
| E2 | DAI · total (T4) | **wellbeing** · Warwick-Edinburgh Mental Well-Being Scale, 7-item Turkish f… | pearson | **−0.30** | **448** | 1 | Page 7, Table 2 | «4. Mental Well-Being / 25.66 / 5.07 / −0.31 / −0.29 / 0.84 / 0.85 / −0.22 / −0.30 / −0.30» |

- E1: α ИИ 0.85, α коррелята 0.94; заметка: Correlation type not stated explicitly; table gives two decimals; p < 0.01.
- E2: α ИИ 0.85, α коррелята 0.84; заметка: Value is in column 3 (AI Dependence) of row 4. Correlation type not stated explicitly; p < 0.01.

**Ключевые поля выборки:**
- **n_analysed: 448** — Page 5, 2.1 Procedure — «resulting in the removal of 15 cases prior to analysis. The final sample consisted of 448 participants.»
- **population: general_adults** — Page 5, 2.1 Procedure; Table 1 — «Participation was restricted to adults aged 18 and over ... Student 124 27.68 Unemployed 113 25.22 Public sector employee 114 25.45 Private sector employee 97 21.65»
- **sampling: convenience** — Page 5, 2.1 Procedure — «The study employed convenience sampling, with participants recruited via social media platforms.»
- **ai_system: ai_unspecified** — Page 5, 2.1 Procedure; Page 12, Limitations — «participants were asked whether they had previously used any AI tools ... the types and purposes of AI use were not measured ... the present findings refer to general AI use»

**Остальные поля:**
- country: TUR — Page 5, 2.1 Procedure; Page 6, 2.3 Measures — «ethical approval was obtained from the Social and Human Sciences Research Ethics Committee of Yildiz Technical University ... adapted into Turkish by Savaş (20…»
- data_years: 2026 — Page 5, 2.1 Procedure — «Data were collected in April 2026 using an online survey distributed through Google Forms»
- design: cross-sectional — Page 12, 6. Limitations — «First, the cross-sectional design precludes causal interpretation of the observed relationships.»
- clinical_group: NA — NA — «NA»
- age_mean: 29.70 — Page 5, 2.2 Participants — «with a mean age of 29.70 years (SD = 8.58)»
- age_sd: 8.58 — Page 5, 2.2 Participants — «with a mean age of 29.70 years (SD = 8.58)»
- age_min: 18 — Page 5, 2.2 Participants — «Participant ages ranged from 18 to 60 years»
- age_max: 60 — Page 5, 2.2 Participants — «Participant ages ranged from 18 to 60 years»
- pct_female: 76.56 — Page 5, 2.2 Participants — «76.56% (n = 343) were female and 23.44% (n = 105) were male»
- mode: online — Page 5, 2.1 Procedure — «Data were collected in April 2026 using an online survey distributed through Google Forms»
- attention_checks: yes — Page 5, 2.1 Procedure — «An attention check item was also included in the survey to maintain data quality. Participants who did not pass this check were removed from the dataset, resul…»
- pub_status: journal — Page 1 — «International Journal of Human–Computer Interaction ... Published online: 07 Dec 2026.»
- language: English — Page 2 — «Navigating Uncertainty in the Age of AI: AI Anxiety and AI Dependence as Serial Mediators Between Intolerance of Uncertainty and Mental Well-Being»
- funding_coi: No funding; no conflict of interest reported — Page 12-13, Disclosure statement; Funding — «No potential conflict of interest was reported by the author(s). ... Funding No funding was received.»
- notes: Only adults with prior AI use were surveyed. Table 2 coefficients are not labelled Pearson explicitly ('correlation coefficients'); coded as Pearson. Mental well-being was measured with the 7-item Turkish WEMWBS (i.e., short form). Intolerance of uncertainty (IUS-12) is also correlated with AI dependence (r = 0.34) but fits no dictionary construct, so it is not extracted.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited via social media — Page 5, 2.1 Procedure — «The study employed convenience sampling, with participants recruited via social media platforms.»
2. отклик: **unclear** — No response rate reported; only 15 attention-check exclusions noted — Page 5, 2.1 Procedure — «resulting in the removal of 15 cases prior to analysis. The final sample consisted of 448 participants.»
3. валидная шкала зависимости от ИИ: **yes** — Published scale (Morales-García et al., 2024) with Turkish adaptation (Savaş, 2024); CFA in this sample — Page 6, 2.3 Measures — «The Dependence on Artificial Intelligence Scale, developed by Morales-Garcıa et al. (2024), was adapted into Turkish by Savaş (2024).»
4. надёжность шкалы ИИ в выборке: **yes** — alpha = 0.85, omega = 0.86 in this sample — Page 6, 2.3 Measures; Table 2 — «the current study yielded acceptable internal consistency (a = 0.85, x = 0.86)»
5. валидные шкалы коррелятов: **yes** — AI Anxiety Scale (Wang & Wang, 2022; Turkish adaptation) and WEMWBS (Tennant et al., 2007; Turkish adaptation) are published instruments — Page 6, 2.3 Measures — «The Artificial Intelligence Anxiety Scale, was originally developed by Wang and Wang (2022) ... The Warwick-Edinburgh Mental Well-Being Scale, was originally d…»
6. качество данных: **yes** — Attention-check item; people who failed it were removed — Page 5, 2.1 Procedure — «An attention check item was also included in the survey to maintain data quality. Participants who did not pass this check were removed from the dataset»

Правки:
- # visually verified R1180.pdf Table 2 p.7 (0.32, -0.30); pub_status=journal correct (IJHCI doi:10.1080/10447318.2026.2772696)

Проверено: да

---

## ST143 · Kiran 2026 · ACADEMIA International Journal for Social Sciences

Основной отчёт R1278: [текст](../../fulltext/text/R1278.txt) · [PDF](../../fulltext/pdf/R1278.pdf) — «The Psychological Effects of AI Chatbot Dependency on Emotional Well-Being Among Young Adults» — [DOI](https://doi.org/10.63056/academia.5.3(s6).2026.2041)
Не выписано ИИ: The qualitative subsample (n = 25) was drawn from the quantitative sample of 385 and reports no correlations, so it is not extracted as a separate sample. The following correlates are not extracted because they fit no construct in the dictionary: DERS-16 emotion regulation difficulties and the Relationship Satisfaction Scale.
Расхождения в тексте: 1) Instrument mismatch: the report describes the ACDS as a 25-item, six-subscale scale by Insaidoo et al. (2023). The job's AICD family is the 8-item scale by Zhang, Yin et al. (2024). It was mapped to AICD as the job instructs, but the reviewer should confirm. The Limitations call the ACDS 'newly developed' and in need of further validation, which contradicts the earlier claim that it is a validated published instrument. 2) The scoring does not add up internally. 25 items cannot give six subscales each ranging 5-25, which would require 30 items and a total range of 30-150; the stated total range is 25-125. The subscale means (Table 2) sum to 83.05, not the reported total mean of 68.42. 3) Table 3 prints Relationship Satisfaction with ACDS total as .52 (positive), but the text reports r = -0.52. All Relationship Satisfaction cells are positive, including those with anxiety and depressio…
Заметка ИИ: Extraction covers one cross-sectional sample (N = 385). There are 21 Pearson rows: ACDS total and its six subscales, each with GAD-7, PHQ-9 and UCLA loneliness. The subscale rows are included because the extraction rule says to extract every score, but the job's instrument list defines total only, so the reviewer may drop them. The study shows serious credibility and integrity warning signs (see consistency_notes).

### ST143-1 · Young adult AI chatbot users aged 18-29, country not reported, n=385
Отчёты: R1278 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AICD · total (T4) | **anxiety** · GAD-7 | pearson | **.58** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E2 | AICD · total (T4) | **depression** · PHQ-9 | pearson | **.64** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65 / .78» |
| E3 | AICD · total (T4) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.61** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62 / .72 / .81» |
| E4 | AICD · Salience (Cognitive) (?) | **anxiety** · GAD-7 | pearson | **.52** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E5 | AICD · Salience (Cognitive) (?) | **depression** · PHQ-9 | pearson | **.56** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65» |
| E6 | AICD · Salience (Cognitive) (?) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.54** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62» |
| E7 | AICD · Tolerance (Neurological) (?) | **anxiety** · GAD-7 | pearson | **.48** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E8 | AICD · Tolerance (Neurological) (?) | **depression** · PHQ-9 | pearson | **.51** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65» |
| E9 | AICD · Tolerance (Neurological) (?) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.49** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62» |
| E10 | AICD · Mood Modification (Affective) (?) | **anxiety** · GAD-7 | pearson | **.61** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E11 | AICD · Mood Modification (Affective) (?) | **depression** · PHQ-9 | pearson | **.67** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65» |
| E12 | AICD · Mood Modification (Affective) (?) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.63** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62» |
| E13 | AICD · Conflict (Conative) (?) | **anxiety** · GAD-7 | pearson | **.54** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E14 | AICD · Conflict (Conative) (?) | **depression** · PHQ-9 | pearson | **.59** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65» |
| E15 | AICD · Conflict (Conative) (?) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.56** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62» |
| E16 | AICD · Withdrawal (Conative) (?) | **anxiety** · GAD-7 | pearson | **.57** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E17 | AICD · Withdrawal (Conative) (?) | **depression** · PHQ-9 | pearson | **.62** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65» |
| E18 | AICD · Withdrawal (Conative) (?) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.59** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62» |
| E19 | AICD · Relapse (Conative) (?) | **anxiety** · GAD-7 | pearson | **.59** | **385** | 1 | Page 22, Table 3 | «8. Anxiety / .58 .52 .48 .61 .54 .57 / .59» |
| E20 | AICD · Relapse (Conative) (?) | **depression** · PHQ-9 | pearson | **.65** | **385** | 1 | Page 22, Table 3 | «9. Depression / .64 .56 .51 .67 .59 .62 / .65» |
| E21 | AICD · Relapse (Conative) (?) | **loneliness** · UCLA Loneliness Scale Version 3 | pearson | **.62** | **385** | 1 | Page 22, Table 3 | «10. Loneliness / .61 .54 .49 .63 .56 .59 / .62» |

- E1: α ИИ 0.92, α коррелята 0.91; заметка: The matrix gives two decimals only; the text also reports r = 0.58. The report's ACDS (25 items, 6 subscales, Insaidoo et al. 2023) does not match the 8-item AICD family; it was mapped to AICD as the job instructs.
- E2: α ИИ 0.92, α коррелята 0.89; заметка: The text also reports r = 0.64. Instrument mismatch with the AICD family (see the first row).
- E3: α ИИ 0.92, α коррелята 0.93; заметка: The text also reports r = 0.61. Instrument mismatch with the AICD family (see the first row).
- E4: α ИИ 0.87, α коррелята 0.91; заметка: This subscale is not in the job's instrument list (AICD: total only). The report's ACDS has six subscales. The reviewer may drop this row.
- E5: α ИИ 0.87, α коррелята 0.89; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E6: α ИИ 0.87, α коррелята 0.93; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E7: α ИИ 0.84, α коррелята 0.91; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E8: α ИИ 0.84, α коррелята 0.89; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E9: α ИИ 0.84, α коррелята 0.93; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E10: α ИИ 0.89, α коррелята 0.91; заметка: This subscale is not in the job's instrument list (AICD: total only). The text also reports r = 0.61.
- E11: α ИИ 0.89, α коррелята 0.89; заметка: This subscale is not in the job's instrument list (AICD: total only). The text also reports r = 0.67.
- E12: α ИИ 0.89, α коррелята 0.93; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E13: α ИИ 0.82, α коррелята 0.91; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E14: α ИИ 0.82, α коррелята 0.89; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E15: α ИИ 0.82, α коррелята 0.93; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E16: α ИИ 0.86, α коррелята 0.91; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E17: α ИИ 0.86, α коррелята 0.89; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E18: α ИИ 0.86, α коррелята 0.93; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E19: α ИИ 0.88, α коррелята 0.91; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E20: α ИИ 0.88, α коррелята 0.89; заметка: This subscale is not in the job's instrument list (AICD: total only).
- E21: α ИИ 0.88, α коррелята 0.93; заметка: This subscale is not in the job's instrument list (AICD: total only).

**⚠ Проверка скриптом (обратите внимание):**
- E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21: часть шкалы ИИ не из списка её подшкал: проверьте, какая подшкала

**Ключевые поля выборки:**
- **n_analysed: 385** — Page 22, Table 3 — «Table 3: Pearson Correlation Matrix (N = 385)»
- **population: general_adults** — Page 14, Target Population; Page 19, Table 1 — «The target population consists of young adults aged 18-29 years who have used AI chatbots regularly for at least six months.»
- **sampling: convenience** — Page 14, Sampling Strategy — «A purposive sampling strategy was employed to recruit participants meeting specific inclusion criteria»
- **ai_system: general_chatbot** — Page 14, Sampling Strategy; Page 20, Table 1 — «regular AI chatbot usage at least three times weekly for minimum six months ... Primary Chatbot Purpose Emotional companionship 178 46.2% Therapeutic/mental health 95 24.7%»

**Остальные поля:**
- country: NR — Page 1 (affiliations); Page 14 (Sampling Strategy) — «Department of Applied Psychology, GCUF»
- data_years: NR — Page 18, Ethical Considerations — «This study received ethical approval from the Institutional Review Board (IRB Protocol #2025-487) before data collection.»
- design: cross-sectional — Page 11, Research Design — «The quantitative component utilizes a cross-sectional correlational design to examine relationships between AI chatbot dependency severity and indicators of em…»
- clinical_group: NA — NA — «NA»
- age_mean: 22.84 — Page 20, text below Table 1 — «with ages ranging from 18 to 29 years (M = 22.84, SD = 2.91)»
- age_sd: 2.91 — Page 20, text below Table 1 — «with ages ranging from 18 to 29 years (M = 22.84, SD = 2.91)»
- age_min: 18 — Page 20, text below Table 1 — «with ages ranging from 18 to 29 years»
- age_max: 29 — Page 20, text below Table 1 — «with ages ranging from 18 to 29 years»
- pct_female: 56.6 — Page 19, Table 1 — «Gender Female 218 56.6%»
- mode: NR — Page 19, Quantitative Results — «A total of 385 young adults participated in the quantitative survey.»
- attention_checks: NR — Page 16, Quantitative Data Analysis — «Data screening included examination of missing values, outliers, normality assumptions, and multicollinearity before primary analysis»
- pub_status: journal — Page 1, header — «ACADEMIA International Journal for Social Sciences Volume 5, Issue 3(s6), 2026 ISSN-L (Online): 3006-6638»
- language: English — Full text — «The Psychological Effects of AI Chatbot Dependency on Emotional Well-Being Among Young Adults»
- funding_coi: NR (no funding or conflict-of-interest statement) — Full text — «NR»
- notes: Mixed-methods study; only the quantitative strand is extracted. The chatbot types were collected but are not reported. The sample is mainly companion/therapeutic users (46.2% emotional companionship, 24.7% therapeutic), so the reviewer may prefer ai_system = mixed or ai_companion. 58.4% of participants are students. Sampling is purposive (coded as convenience). The reviewer should check study credibility (see consistency_notes).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Purposive (non-probability) sampling with inclusion criteria; recruitment channel not described. — Page 14, Sampling Strategy — «A purposive sampling strategy was employed to recruit participants meeting specific inclusion criteria»
2. отклик: **unclear** — No response rate or non-responder information reported. — Page 19 — «A total of 385 young adults participated in the quantitative survey.»
3. валидная шкала зависимости от ИИ: **yes** — The report cites a development/validation study (Insaidoo et al., 2023) and gives CFA fit and test-retest data for this study. Caveats: the cited source could not be checked, the Limitations call the ACDS 'newly develop… — Page 15, AI Chatbot Dependency Scale (ACDS) — «Construct validity was established through confirmatory factor analysis showing good model fit (χ²/df = 2.34, CFI = 0.94, TLI = 0.92, RMSEA = 0.06, SRMR = 0.05)»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha for the ACDS total in this sample is .92. — Page 21, Table 2 — «AI Chatbot Dependency (ACDS) 25-125 68.42 18.73 0.92»
5. валидные шкалы коррелятов: **yes** — All extracted correlates use published instruments: GAD-7, PHQ-9 and UCLA Loneliness Scale Version 3. — Page 15, Research Instruments — «Anxiety was measured using the Generalized Anxiety Disorder-7 (GAD-7) ... Patient Health Questionnaire-9 (PHQ-9) ... UCLA Loneliness Scale Version 3»
6. качество данных: **unclear** — Screening covered only missing values and outliers. No attention checks, careless-responding screening or rule for invalid responses is reported. — Page 16, Quantitative Data Analysis — «Data screening included examination of missing values, outliers, normality assumptions, and multicollinearity before primary analysis»

Правки:
- выборка удалить: Multiple critical data-integrity/fabrication indicators (unremoved Gemini_Generated_Image filename p.20, raw LaTeX, phantom Insaidoo 2023 citation vs newly developed ACDS, mathematically impossible Table 2 subscale means summing to 83.05 vs total 68.42 and 6x(5-25)=30-150 vs stated 25-125, and inverted Table 3 Relationship Satisfaction signs .52-.68 vs prose r=-0.52)

Проверено: да

