# Проверка выписывания — файл 4 из 11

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

## ST154 · Sharma 2026 · Annals of Indian Psychiatry

Основной отчёт R2285: [текст](../../fulltext/text/R2285.txt) · [PDF](../../fulltext/pdf/R2285.pdf) — «The Mediating Role of Academic Stress in ChatGPT Dependency and Executive Dysfunction with Special Reference to University Students» — [DOI](https://doi.org/10.4103/aip.aip_242_25)
Расхождения в тексте: 1) Sample size: the abstract says 122 students; Methods, Table 1 and Table 2 say n=112. The Table 1 percentages (Female 41.80, Other 3.27, Male 54.91, age 18–20 40.98) fit n=122. The ANOVA total df=112 (Table 4) implies n=113. 2) Recruitment: 171 students were invited, yet 178 showed interest; 153 were included and 41 excluded, leaving 112. 3) The p.5 text says 'behavioral stress ... shows significant associations with ... self-monitor (r = 0.511**) and ChatGPT use (r = 0.407**)'. In Table 2 these values belong to the academic stress total; Behavioral-ChatGPT is 0.495 in the table and later in the text. The table values were used. 4) The text calls the GEF index 'GEC' and 'GEF' interchangeably. 5) The standardized Path a in the PROCESS mediation (β=0.406) differs slightly from the zero-order r=0.407. 6) The Table 4 note reverses the predictors and the outcome. 7) Figure 1 gives standard…
Заметка ИИ: There is one sample with five effects: PCUS total with the SASS total and its four subscales, all coded academic_stress. Reliabilities for this sample are not reported; the alphas cited for PCUS (0.93) and SASS (0.84–0.92) come from the original validation studies. Sampling is not described, so it is coded NR and rob_1 unclear.

### ST154-1 · University of Delhi-affiliated college students, India, n=112
Отчёты: R2285 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PCUS · total (T1) | **academic_stress** · Students' Academic Stress Scale (SASS) total | pearson | **0.407** | **112** | 1 | Page 4, Table 2 | «ChatGPT usage / 0.401** / 0.357** / 1 / 0.312** / 0.495** / 0.303** / 0.232* / 0.407**» |
| E2 | PCUS · total (T1) | **academic_stress** · SASS Affective reaction subscale | pearson | **0.312** | **112** | 1 | Page 4, Table 2 | «ChatGPT usage / 0.401** / 0.357** / 1 / 0.312** / 0.495** / 0.303** / 0.232* / 0.407**» |
| E3 | PCUS · total (T1) | **academic_stress** · SASS Behavioral reaction subscale | pearson | **0.495** | **112** | 1 | Page 4, Table 2 | «ChatGPT usage / 0.401** / 0.357** / 1 / 0.312** / 0.495** / 0.303** / 0.232* / 0.407**» |
| E4 | PCUS · total (T1) | **academic_stress** · SASS Physiological reaction subscale | pearson | **0.303** | **112** | 1 | Page 4, Table 2 | «ChatGPT usage / 0.401** / 0.357** / 1 / 0.312** / 0.495** / 0.303** / 0.232* / 0.407**» |
| E5 | PCUS · total (T1) | **academic_stress** · SASS Cognitive reaction subscale | pearson | **0.232** | **112** | 1 | Page 4, Table 2 | «ChatGPT usage / 0.401** / 0.357** / 1 / 0.312** / 0.495** / 0.303** / 0.232* / 0.407**» |

- E1: заметка: Table 2 n=112, but the abstract reports N=122. PCUS is labelled 'ChatGPT usage'. Alpha 0.84–0.92 for the SASS subscales is cited from the original study only.
- E2: заметка: SASS subscale; the SASS total is extracted separately.
- E3: заметка: SASS subscale. The text on p.5 also says behavioral stress shows r=0.407 with ChatGPT use (that is the total-scale value), but it later gives r=0.495, which matches the table.
- E4: заметка: SASS subscale.
- E5: заметка: SASS subscale.

**Ключевые поля выборки:**
- **n_analysed: 112** — Page 4, Table 2 — «Table 2: Correlation among the study variables (n=112)»
- **population: university_students** — Page 3, Sample and procedure — «Subjects were between the age range of 18–27 years and were enrolled as regular students in Indian universities.»
- **sampling: NR** — Page 3, Sample and procedure — «171 students enrolled as regular students in colleges affiliated with the University of Delhi were informed about the purpose of the research and invited to participate.»
- **ai_system: general_chatbot** — Page 3, Tools — «the Problematic ChatGPT Use Scale (PCUS)[19] was used to assess problematic usage patterns of ChatGPT among adults.»

**Остальные поля:**
- country: IND — Page 3, Sample and procedure — «171 students enrolled as regular students in colleges affiliated with the University of Delhi»
- data_years: NR — NR — «NR»
- design: cross-sectional — Page 3, Research questions; Page 4, Table 2 — «How global executive functioning (GEF) and its dimensions are related to problematic ChatGPT use, academic stress, and its dimensions?»
- clinical_group: NA — NA — «NA»
- age_mean: 22 — Page 3, Table 1 — «Age, mean (SD) 22 (2.42)»
- age_sd: 2.42 — Page 3, Table 1 — «Age, mean (SD) 22 (2.42)»
- age_min: 18 — Page 3, Sample and procedure — «Subjects were between the age range of 18–27 years»
- age_max: 27 — Page 3, Sample and procedure — «Subjects were between the age range of 18–27 years»
- pct_female: 41.80 — Page 3, Table 1 — «Gender (%) Male 54.91 Female 41.80 Other 3.27»
- mode: NR — Page 3, Sample and procedure — «These 153 filled the standardized psychometrics test.»
- attention_checks: yes — Page 3, Sample and procedure — «Out of 153, 41 responses were found incomplete, or inconsistent responses were noticed, so they were excluded from the final analysis.»
- pub_status: journal — Page 1 — «© 2026 Annals of Indian Psychiatry | Published by Wolters Kluwer - Medknow ... Original Article»
- language: English — Page 3, Sample and procedure — «Given that all research questionnaires were administered in English»
- funding_coi: No funding; no conflicts of interest declared — Page 7, Financial support and sponsorship; Conflicts of int… — «Financial support and sponsorship Nil. Conflicts of interest There are no conflicts of interest.»
- notes: Sample size inconsistent across the report: abstract says 122, Methods/Tables say 112; Table 1 percentages (41.80%, 3.27%, 40.98%) fit n=122 better than n=112; ANOVA total df=112 implies n=113. Recruitment numbers are inconsistent too (171 invited, 178 interested, 153 included). Executive function (BRIEF-A) correlates are not in the construct dictionary and were not extracted. The PCUS score is labelled 'ChatGPT usage' in Table 2 and was treated as the PCUS total.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Students at University of Delhi-affiliated colleges were invited, but the report does not describe the sampling method or a sampling frame. — Page 3, Sample and procedure — «171 students enrolled as regular students in colleges affiliated with the University of Delhi were informed about the purpose of the research and invited to pa…»
2. отклик: **unclear** — Recruitment figures contradict each other (171 invited vs 178 interested), so no reliable response rate can be calculated, and non-responders were not compared. — Page 3, Sample and procedure — «171 students ... invited to participate. One hundred and seventy‑eight individuals showed their interest to participate, and according to their eligibility to …»
3. валидная шкала зависимости от ИИ: **yes** — The PCUS has a published development and validation study (Yu, Chen & Yang, 2024). — Page 3, Tools; Page 7, Ref 19 — «In PCUS, the exploratory and confirmatory factor analyses confirmed good construct validity.»
4. надёжность шкалы ИИ в выборке: **unclear** — The only alpha reported (0.93) comes from the original validation study. No reliability is reported for this sample. — Page 3, Tools — «The scale exhibited high internal consistency, with a Cronbach's alpha of 0.93, and strong test–retest reliability, r = 0.904.»
5. валидные шкалы коррелятов: **yes** — Academic stress was measured with the published Students' Academic Stress Scale (Busari, 2011). — Page 3, Tools; Page 7, Ref 17 — «To measure the academic stress among students, Students' Academic Stress Scale (SASS)[17] was used.»
6. качество данных: **yes** — Incomplete or inconsistent responses were excluded (41 cases). — Page 3, Sample and procedure — «Out of 153, 41 responses were found incomplete, or inconsistent responses were noticed, so they were excluded from the final analysis.»

Правки:
- rob_6 = unclear # p.3 states incomplete or inconsistent responses excluded without defined criteria or attention checks (consistent with S024/S027)
- attention_checks = NR # no attention checks or explicit careless-response criteria reported

Проверено: да

---

## ST155 · Sonkurt 2026 · DergiPark (Istanbul University)

Основной отчёт R2373: [текст](../../fulltext/text/R2373.txt) · [PDF](../../fulltext/pdf/R2373.pdf) — «Tıp Fakültesi Öğrencilerinde Problemli Yapay Zeka Kullanımı ve Psikososyal Yordayıcıları»
Расхождения в тексте: 1. ULS-6 response format: the text first calls it a four-point Likert scale (1 = Hiçbir zaman, 4 = Sıklıkla) and then a five-point Likert scale ('beşli likert tipinde'). The stated range 6–24 and the observed range 6–24 fit the four-point format. 2. Number of PCUS items: the report says 9 items, which fits the observed range 9–45. The job instrument list says 11 items. 3. Regression coefficients: these are labelled β but look unstandardized (e.g., 3.84 for usage time). They were not extracted. 4. DOI: the metadata says 'DOI: none', but the article header shows DOI 10.20515/otd.1928101. 5. The correlations in the text (r = 0.293, 0.216, 0.116, -0.050) match Table 2.
Заметка ИИ: Two Pearson correlations were extracted for one sample: PCUS total with loneliness (ULS-6) and with impulsivity (DERS-16 impulse subscale). Performance expectancy and usage time were not extracted. No reliabilities are reported for this sample.

### ST155-1 · Eskişehir Osmangazi University medical students, Türkiye, n=238
Отчёты: R2373 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PCUS · total (T1) | **loneliness** · UCLA Yalnızlık Ölçeği Kısa Formu-6 (ULS-6) | pearson | **0.116** | **238** | 1 | Page 5, Tablo 2 | «Yalnızlık / 0.116 / -0.085 / 0.404*** / — [Loneliness row; first column = Problemli ChatGPT kullanımı]» |
| E2 | PCUS · total (T1) | **impulsivity** · DDGÖ-16 (DERS-16) Dürtü Kontrolü / dürtüsellik subscale | pearson | **0.216** | **238** | 1 | Page 5, Tablo 2 | «Dürtüsellik / 0.216*** / 0.046 / — [Impulsivity row; first column = Problemli ChatGPT kullanımı]» |

- E1: заметка: The text gives the same value: r = 0.116, p > .05.
- E2: заметка: The correlate is the DERS-16 impulse-control-difficulties subscale, which the report calls 'dürtüsellik' (impulsivity). It measures emotion-dysregulation-related impulsivity rather than trait impulsivity (BIS/UPPS), so the reviewer should confirm it fits the impulsivity key. The text gives the same…

**Ключевые поля выборки:**
- **n_analysed: 238** — Page 5, Tablo 1 — «N 238 238 238 238 238»
- **population: university_students** — Page 1, Abstract — «The study was conducted using a cross-sectional correlational design with 238 medical students.»
- **sampling: convenience** — Page 3, 2.1 Katılımcılar — «18–25 yaş aralığında, iyi derecede Türkçe bilen ve çalışmaya katılmaya gönüllü olan ... öğrencileri [students aged 18–25, proficient in Turkish and volunteering to participate]»
- **ai_system: general_chatbot** — Page 1, Abstract; Page 4, 2.2 — «problematic use of artificial intelligence (AI) chatbots among medical students; Bireylerin ChatGPT kullanımına ilişkin problemli kullanım düzeylerini [individuals' problematic use levels of ChatGPT]»

**Остальные поля:**
- country: TUR — Page 3, 2.1 Katılımcılar — «Eskişehir Osmangazi Üniversitesi Tıp Fakültesi öğrencileri oluşturmuştur [consisted of Eskişehir Osmangazi University Faculty of Medicine students]»
- data_years: 2026 — Page 3, 2.1 Katılımcılar — «çevrim içi anket yoluyla 24 Şubat 2026 ile 10 Mart 2026 tarihleri arasında toplanmıştır [collected via online survey between 24 February 2026 and 10 March 2026]»
- design: cross-sectional — Page 3, 2. Gereç ve Yöntem — «kesitsel ve ilişkisel tarama deseninde yürütülmüştür [conducted in a cross-sectional and correlational survey design]»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: 18 (inclusion criterion; observed minimum NR) — Page 3, 2.1 Katılımcılar — «18–25 yaş aralığında [in the 18–25 age range]»
- age_max: 25 (inclusion criterion; observed maximum NR) — Page 3, 2.1 Katılımcılar — «18–25 yaş aralığında [in the 18–25 age range]»
- pct_female: 49.2 — Page 5, 3. Bulgular — «katılımcılarının %49.2’si kadın (n=117), %49.6’sı erkek (n=118) ve %1.3’ü ise cinsiyetini belirtmemeyi (n=3) [49.2% female, 49.6% male, 1.3% did not state]»
- mode: online — Page 3, 2.1 Katılımcılar — «çevrim içi anket yoluyla [via online survey]»
- attention_checks: yes — Page 3, 2.1 Katılımcılar — «eksik veya geçersiz veri içeren formlar analiz dışında bırakılmıştır [forms with missing or invalid data were excluded from analysis]»
- pub_status: journal — Page 1, header — «ARAŞTIRMA MAKALE Osmangazi Tıp Dergisi Öğrenci Özel Sayısı DOI: 10.20515/otd.1928101 [Research article, Osmangazi Medical Journal Student Special Issue]»
- language: Turkish (English abstract) — Page 1 — «Tıp Fakültesi Öğrencilerinde Problemli Yapay Zeka Kullanımı ve Psikososyal Yordayıcıları [Problematic Artificial Intelligence Use and Its Psychosocial Predicto…»
- funding_coi: NR (no funding or conflict-of-interest statement in the text) — NR — «NR»
- notes: Only one sample. The PCUS was given as the Turkish 9-item short form (Maral et al., 2025), scored 1–5; the observed range was 9–45. The job list describes the PCUS as 11 items. Only the total score was analysed; no subscales. The 'Performans beklentisi' (performance expectancy) score is out of scope and was not extracted. Daily usage time was not extracted. The text gives no number of invalid or excluded forms and no response rate.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample of volunteers at one medical faculty, recruited online. — Page 3, 2.1 Katılımcılar — «çalışmaya katılmaya gönüllü olan Eskişehir Osmangazi Üniversitesi Tıp Fakültesi öğrencileri [ESOGU medical students volunteering to participate]»
2. отклик: **unclear** — No response rate is reported and non-responders are not compared. — Page 3, 2.1 — «Veriler, katılımcılardan bilgilendirilmiş onam alındıktan sonra çevrim içi anket yoluyla ... toplanmıştır [data collected online after informed consent]»
3. валидная шкала зависимости от ИИ: **yes** — The PCUS has a published development study (Yu et al., 2024) and a published Turkish validation (Maral et al., 2025). — Page 4, 2.2 — «Yu ve arkadaşları tarafından geliştirilmiştir (29).Türkçe geçerlik güvenilirlik çalışması Maral ve arkadaşları tarafından 2025 yılında yapılmış [developed by Y…»
4. надёжность шкалы ИИ в выборке: **unclear** — The only alpha reported (0.903) comes from the Turkish validation study. No alpha is given for this sample. — Page 4, 2.2 — «iç tutarlılık katsayısı 0,903 olarak hesaplanmıştır (30) [internal consistency coefficient calculated as 0.903 (ref 30)]»
5. валидные шкалы коррелятов: **yes** — Loneliness was measured with the ULS-6 (Turkish adaptation by Elbi et al.). Impulsivity was measured with the DERS-16 impulse subscale (Turkish validation by Yiğit & Guzey Yiğit). Both instruments are published. — Page 3-4, 2.2 — «Araştırmada kullanılacak tüm ölçeklerin Türkçe geçerlik ve güvenirlik çalışmaları mevcuttur. [All scales used have Turkish validity and reliability studies.]»
6. качество данных: **yes** — The report states a rule that forms with missing or invalid data were excluded. — Page 3, 2.1 — «eksik veya geçersiz veri içeren formlar analiz dışında bırakılmıştır [forms with missing or invalid data were excluded from analysis]»

Правки:
- rob_6 = unclear # p.3 states exclusion of incomplete/invalid forms without criteria or excluded count (consistent with S015/S024)
- attention_checks = NR # no attention checks or careless-responding screen reported
- # note: E2 DERS-16 Impulse reflects affect-driven behavioral dyscontrol; 9-item Turkish PCUS mapped to PCUS total

Проверено: да

---

## ST156 · Soomro 2026 · Pakistan Journal of Positive Psychology

Основной отчёт R2374: [текст](../../fulltext/text/R2374.txt) · [PDF](../../fulltext/pdf/R2374.pdf) — «Generative AI Dependency and University Students’ Mental Health: Examining the Mediating Role of Academic Stress and Psychological Well-Being» — [DOI](https://doi.org/10.67785/pjpp.5.256)
Расхождения в тексте: Text and Table III agree: r = .362, -.328, .483, .494 and -.522. The simple-regression βs in the text (.362 and -.328) and the total effect (β = .483) equal the zero-order correlations. Table IV gives multivariable βs, e.g. the direct effect of GenAI dependency = .234; these were not extracted. The methods do not name the dependency instrument. The job list links the measure to Morales-García et al. (2024), but the report never makes that link explicitly. The Funding statement says 'The author' (singular), although the paper has four authors. No figure-only coefficients.
Заметка ИИ: There is one sample and three effects. PHQ-4 is coded as distress because it is a composite anxiety+depression score; the reviewer may want to confirm this choice. rob_3 is rated unclear because the instrument is not named in the report.

### ST156-1 · University students, three regions of Pakistan (Jamshoro, Faisalabad, Dera Ismail Khan), n=420
Отчёты: R2374 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **academic_stress** · Perception of Academic Stress Scale (PAS) | pearson | **.362** | **420** | 1 | Page 6, Table III | «2. Academic Stress / .362*** / --» |
| E2 | DAI · total (T4) | **wellbeing** · WHO-5 Well-Being Index | pearson | **-.328** | **420** | 1 | Page 6, Table III | «3. Psychological Well-Being / -.328*** / -.179*** / --» |
| E3 | DAI · total (T4) | **distress** · PHQ-4 (mental-health difficulties; composite of anxiety and… | pearson | **.483** | **420** | 1 | Page 6, Table III | «4. Mental-Health Difficulties / .483*** / .494*** / -.522*** / --» |

- E1: α ИИ .90, α коррелята .88; заметка: The report does not name the instrument; it is assigned to DAI per the job instrument list.
- E2: α ИИ .90, α коррелята .86; заметка: The report does not name the instrument; it is assigned to DAI per the job instrument list.
- E3: α ИИ .90, α коррелята .84; заметка: PHQ-4 total combines 2 anxiety and 2 depression items; coded as distress (composite). Separate anxiety and depression subscale correlations are not reported.

**Ключевые поля выборки:**
- **n_analysed: 420** — Page 5, Results — «The final sample included 420 students.»
- **population: university_students** — Page 5, Participants — «The final sample consisted of 420 university students aged 18 years or older who had experience using generative AI tools for academic purposes.»
- **sampling: convenience** — Page 5, Participants — «Researchers recruited participants from universities in the selected regions using a non-probability sampling approach.»
- **ai_system: general_chatbot** — Page 5, Participants — «who had experience using generative AI tools for academic purposes»

**Остальные поля:**
- country: PAK — Page 5, Participants — «collected data from university students in three geographically distinct regions of Pakistan: Jamshoro, Sindh; Faisalabad, Punjab; and Dera Ismail Khan, Khyber…»
- data_years: NR — Page 5, Method — «Data collection was conducted across the three selected regions»
- design: cross-sectional — Page 5, Participants — «This study employed a quantitative cross-sectional survey design»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 5, Participants — «420 university students aged 18 years or older»
- age_sd: NR — Page 5, Participants — «420 university students aged 18 years or older»
- age_min: NR (inclusion criterion: aged 18 or older; observed minimum not reported) — Page 5, Participants — «420 university students aged 18 years or older»
- age_max: NR — Page 5, Participants — «420 university students aged 18 years or older»
- pct_female: NR — Page 5, Method — «Respondents completed a structured questionnaire with demographic items»
- mode: NR — Page 5, Measures and Data Collection — «Respondents completed a structured questionnaire with demographic items and standardized measures»
- attention_checks: NR — Page 5, Results — «Screening identified no impossible scale values or severe univariate outliers.»
- pub_status: journal — Page 1, header — «Pakistan Journal of Positive Psychology ... Original Article»
- language: English — Full text — «GENERATIVE AI DEPENDENCY AND UNIVERSITY STUDENTS' MENTAL HEALTH»
- funding_coi: No funding; no conflict of interest reported — Page 8, Disclosure Statement; Funding — «No potential conflict of interest was reported by the authors. ... The author received no funding from any organizations.»
- notes: The methods section does not name the GenAI dependency instrument ('a validated dependency measure consistent with previous scale-development studies', p. 5). The job's instrument list assigns it to DAI (Morales-García et al., 2024), which is cited only in the introduction. Scored 1–5 (Table II). The mental-health outcome is the PHQ-4 composite (2 anxiety + 2 depression items) and is coded as distress. The only data screening reported is a check for impossible values and outliers. Age and sex distribution are not reported.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability (convenience) sampling at universities — Page 5, Participants — «using a non-probability sampling approach»
2. отклик: **unclear** — No response rate reported — Page 5, Participants — «Participation was voluntary»
3. валидная шкала зависимости от ИИ: **unclear** — The report does not name the instrument; it only says a 'validated dependency measure' was used. The job list attributes it to Morales-García et al. (2024), but the methods do not state this. — Page 5, Measures and Data Collection — «We assessed GenAI dependency using a validated dependency measure consistent with previous scale-development studies.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .90 in this sample — Page 5, Table I — «Generative AI Dependency .90 Excellent»
5. валидные шкалы коррелятов: **yes** — Correlates were measured with published instruments: Perception of Academic Stress Scale, WHO-5 and PHQ-4 — Page 5, Measures and Data Collection — «We measured academic stress with the Perception of Academic Stress Scale, psychological well-being with the WHO-5 Well-Being Index, and mental-health difficult…»
6. качество данных: **unclear** — No attention checks, careless-responding screening or invalid-response rule is reported; only checks for impossible values and outliers — Page 5, Results — «Screening identified no impossible scale values or severe univariate outliers.»

Правки:
- # verified PHQ-4 composite -> distress; unnamed dependency measure (rob_3=unclear) mapped to DAI pending instrument confirmation

Проверено: да

---

## ST157 · Sun 2026 · SAGE Open

Основной отчёт R2413: [текст](../../fulltext/text/R2413.txt) · [PDF](../../fulltext/pdf/R2413.pdf) — «A UTAUT-Based Study of AI Acceptance and Dependency in L2 Writing Among Chinese EFL Students» — [DOI](https://doi.org/10.1177/21582440261422350)
Расхождения в тексте: (1) For DE pairs, Table 3 (Fornell-Larcker off-diagonals: DE–AS 0.444, DE–SE -0.370) disagrees with Appendix 2 CFA correlations and the text (AS–DE .47, SE–DE -.41). The same happens for other pairs, e.g. PR–TR 0.606 vs 0.72 and UB–PE 0.605 vs 0.65. The Table 3 values look like CFA correlations attenuated by reliability, so they may be observed composite correlations, but the report does not say so. Both are extracted; the reviewer should choose one. (2) The Table 3 diagonals do not equal sqrt(AVE) from Table 2: DE 0.887 vs sqrt(.739) = 0.860; AS 0.881 vs sqrt(.701) = 0.837; SE 0.842 vs sqrt(.639) = 0.799. (3) Throughout the PDF text the minus sign is rendered as '2' (e.g., 'r = 2.41', '20.370'). (4) The academic stress item description numbers 'Item 2' twice. (5) The text cites one overall alpha (.816) for 'these scales', which conflicts with the per-scale alphas. (6) Appendix 3 gives …
Заметка ИИ: I extracted one sample with four effect rows covering two correlates: academic stress and academic self-efficacy. Each correlate has two latent-type rows, one from Appendix 2 (CFA) and one from Table 3 (Fornell-Larcker). These are redundant, so keep one per pair. Trust, privacy, PE, SI, BI and use behaviour are outside the construct dictionary and were not extracted.

### ST157-1 · Chinese EFL freshmen and sophomores, 8 universities, Northeast China (n=880)
Отчёты: R2413 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **academic_stress** · Academic stress scale (4 items adapted from You, 2018) | latent | **0.47** | **880** | 1 | Page 19, Appendix 2 (CFA Correlations); also text… | «Academic stress $ AI dependency 0.47» |
| E2 | DAI · total (T4) | **academic_stress** · Academic stress scale (4 items adapted from You, 2018) | latent | **0.444** | **880** | 1 | Page 8, Table 3 (Fornell-Larcker) | «DE 0.887 / AS 0.444 0.881» |
| E3 | DAI · total (T4) | **self_efficacy** · Academic self-efficacy (GASE, Nielsen et al., 2018; 5-item … | latent | **-0.41** | **880** | 1 | Page 19, Appendix 2 (CFA Correlations); also text… | «Self-efficacy $ AI dependency 20.41» |
| E4 | DAI · total (T4) | **self_efficacy** · Academic self-efficacy (GASE, Nielsen et al., 2018; 5-item … | latent | **-0.370** | **880** | 1 | Page 8, Table 3 (Fornell-Larcker) | «SE 20.370 20.155 20.014 0.198 0.130 0.842» |

- E1: α ИИ .918, α коррелята .894; заметка: CFA factor correlation, given to two decimals. The text (p.7) also gives r = .47. Table 3 gives a different value for this pair (0.444); see the next row and consistency_notes. Do not pool both rows.
- E2: α ИИ .918, α коррелята .894; заметка: Off-diagonal of the Fornell-Larcker table. Coded latent per protocol, but the value matches the CFA correlation attenuated by reliabilities, so it may be an observed composite correlation (type not stated). Reviewer should keep only one row for this pair.
- E3: α ИИ .918, α коррелята .859; заметка: The PDF renders the minus sign as '2' ('20.41' = -0.41). Text p.7 gives 'r = 2.41'. The Table 3 value differs (-0.370); do not pool both rows.
- E4: α ИИ .918, α коррелята .859; заметка: The minus sign is rendered as '2'. Fornell-Larcker off-diagonal: coded latent per protocol, but it may be an observed composite correlation (not stated). Reviewer should keep only one row for this pair.

**Ключевые поля выборки:**
- **n_analysed: 880** — Page 4 — «The final sample comprised 880 valid responses.»
- **population: university_students** — Page 4 — «freshmen and sophomores enrolled in compulsory college English courses from 8 universities»
- **sampling: convenience** — Page 4, Participants and Data Collection Procedures — «A total of 936 freshmen and sophomores enrolled in compulsory college English courses from 8 universities in Northeast China were invited to participate in the online questionnaire survey.»
- **ai_system: general_chatbot** — Page 5, Scales From UTAUT; Page 2 — «modifying the original context from ''using the system and using mobile Internet'' to ''using AI such as ChatGPT.''»

**Остальные поля:**
- country: CHN — Page 4, Participants and Data Collection Procedures — «A total of 936 freshmen and sophomores enrolled in compulsory college English courses from 8 universities in Northeast China were invited to participate»
- data_years: 2024-2025 — Page 4, Participants and Data Collection Procedures — «The data collection was conducted from November 2024 to May 2025.»
- design: cross-sectional — Page 4, Methods — «were invited to participate in the online questionnaire survey»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 5, Table 1 — «Age 17–20 years old 462 52.50; 21–25 years old 418 47.50»
- age_sd: NR — Page 5, Table 1 — «Age 17–20 years old 462 52.50; 21–25 years old 418 47.50»
- age_min: 17 — Page 5, Table 1 — «17–20 years old 462 52.50»
- age_max: 25 — Page 5, Table 1 — «21–25 years old 418 47.50»
- pct_female: 73.1 — Page 5, Table 1; Page 4 — «Of these, 26.9% were male and 73.1% were female.»
- mode: online — Page 4 — «administered using a local online survey tool (https://www.wjx.cn/)»
- attention_checks: NR — Page 4 — «Ten responses were excluded due to incomplete information from participants' lack of AI use experience (defined as respondents indicating that they had never u…»
- pub_status: journal — Page 1 — «SAGE Open July-September 2026: 1–20»
- language: English — Page 1 — «A UTAUT-Based Study of AI Acceptance and Dependency in L2 Writing Among Chinese EFL Students»
- funding_coi: Funded by Scientific Research Funds of the Department of Education of Jilin Province (JJKH20251489SK), Jilin Province Higher Education Teaching Reform Research Project, and a Jilin International Studies University project; authors declare no conflicts of interest. — Page 14, Funding; Declaration of Conflicting Interests — «This research was funded by the Scientific Research Funds of the Department of Education of Jilin Province (Grant No.: JJKH20251489SK)... The authors declared …»
- notes: The context is AI use in L2 (English) writing. The paper names ChatGPT and Deepseek, and its items mention 'AI tools' and 'AI writing assistants', so a task_assistant or mixed coding is also defensible. The DAI items were reworded for English writing (Appendix 1, DE1–DE5). Self-efficacy is the GASE (Nielsen et al., 2018) shortened from 7 to 5 items. Academic stress uses 4 items adapted from You (2018). Age is reported only in two bands. The 10 exclusions were for having no AI-use experience; this is an eligibility rule, not careless-response screening.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Students in compulsory English courses at 8 universities were invited; no probability sampling is described. — Page 4 — «A total of 936 freshmen and sophomores enrolled in compulsory college English courses from 8 universities in Northeast China were invited to participate»
2. отклик: **yes** — Response rate 95.09%. — Page 4 — «Of these, 890 responded to the survey... resulting in a response rate of 95.09%.»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from the published Morales-García et al. (2024) validation, and CFA was run in this sample. Items were reworded heavily for English writing. — Page 6, AI Dependency — «The AI dependency scale was adapted from Morales-García et al. (2024), named dependence on AI, which incorporated five components»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .918 in this sample. — Page 6; Page 8, Table 2 — «AI Dependency (Cronbach's a = .918).»
5. валидные шкалы коррелятов: **yes** — Both correlates come from published sources: self-efficacy from Nielsen et al. (2018) GASE, shortened and adapted, and academic stress from 4 items adapted from You (2018). Both were adapted to the writing context. — Page 6, Self-Efficacy; Academic Stress — «the academic self-efficacy scale developed by Nielsen et al. (2018) was employed... Students' academic stress in L2 writing was measured using four items adapt…»
6. качество данных: **unclear** — No attention checks or careless-response screening are reported. The only exclusion was respondents without AI experience. — Page 4 — «Ten responses were excluded due to incomplete information from participants' lack of AI use experience»

Правки:
- E2 удалить # duplicate latent academic_stress (0.444 from internally inconsistent Table 3); retain E1=0.47 from Appendix 2 CFA Correlations and text
- E4 удалить # duplicate latent self_efficacy (-0.370 from internally inconsistent Table 3); retain E3=-0.41 from Appendix 2 CFA Correlations and text

Проверено: да

---

## ST158 · Wang 2026 · Behavioral Sciences

Основной отчёт R2643: [текст](../../fulltext/text/R2643.txt) — «Initial Psychometric Evaluation of the Problematic Use of Generative Artificial Intelligence Scale Among Chinese School Students» — [DOI](https://doi.org/10.3390/bs16101763)
Не выписано ИИ: Of 40,120 returned questionnaires, 19,165 came from students who had never used GAI; they were excluded because they could not complete the PUGAIS. A further 1,471 GAI users were excluded for missing sex or grade, or for more than 20% missing responses. The exploratory (n = 9761) and validation (n = 9723) split halves are random subsets of the same sample and were not extracted separately.
Расхождения в тексте: The text says the full correlation matrix is in Table 3, but Table 3 is not in the supplied full text, so all coefficients were taken from section 3.2.5. Reviewer should check them against Table 3. The abstract range (r = 0.365–0.413) matches the values in the text. Item-level correlations (r = 0.293–0.374) are reported only as ranges and were not extracted. The 10-item PUGAIS was not correlated with the correlates; only PUGAIS-8 values are reported. Correlations are based on multiply imputed data, with complete-case sensitivity analyses described as substantively unchanged. Percent female is derived from 52.8% boys.
Заметка ИИ: There is one sample with four Pearson correlations, all with the PUGAIS-8 total score. Funding and COI were not in the supplied text. Short-video addiction was mapped to problematic_social_media_use and needs the reviewer to confirm.

### ST158-1 · Grades 4–9 school students who had used GAI, 72 schools, Wenzhou, China, n=19,484
Отчёты: R2643 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R2643_1 · total (T4) | **depression** · PHQ-9 | pearson | **0.396** | **19484** | 1 | 3.2.5 Concurrent Validity | «higher PUGAIS-8 scores were positively associated with depressive symptoms (r = 0.396)» |
| E2 | ADHOC_R2643_1 · total (T4) | **anxiety** · GAD-7 | pearson | **0.387** | **19484** | 1 | 3.2.5 Concurrent Validity | «anxiety symptoms (r = 0.387)» |
| E3 | ADHOC_R2643_1 · total (T4) | **sleep_quality** · Insomnia Severity Index (ISI) | pearson | **0.365** | **19484** | 1 | 3.2.5 Concurrent Validity | «insomnia symptoms (r = 0.365)» |
| E4 | ADHOC_R2643_1 · total (T4) | **problematic_social_media_use** · 6-item short-video addiction scale adapted from BSMAS | pearson | **0.413** | **19484** | 1 | 3.2.5 Concurrent Validity | «and short-video addiction (r = 0.413; all p < 0.01)» |

- E1: α ИИ 0.940, α коррелята 0.911; заметка: Value from text; Table 3 is not in the supplied text. Correlation computed on multiply imputed data.
- E2: α ИИ 0.940, α коррелята 0.932; заметка: Value from text; Table 3 is not in the supplied text.
- E3: **направление: reversed (higher ISI = more insomnia = poorer sleep quality)**; α ИИ 0.940, α коррелята 0.875; заметка: Value from text; Table 3 is not in the supplied text. Sign as printed; reverse when coding sleep quality.
- E4: α ИИ 0.940, α коррелята 0.874; заметка: Short-video addiction (BSMAS-adapted) is mapped to problematic_social_media_use; reviewer to confirm. Value from text; Table 3 is not in the supplied text.

**⚠ Проверка скриптом (обратите внимание):**
- E3: шкала коррелята «наоборот» (знак перевернём в анализе): проверьте направление

**Ключевые поля выборки:**
- **n_analysed: 19484** — 3.2.5 Concurrent Validity — «Concurrent validity was examined in the full analytic sample (n = 19,484).»
- **population: adolescents** — 2.1 Participants and Procedure — «Participants had a mean age of 12.14 years (SD = 1.75; range = 7–17 years).»
- **sampling: census** — 2.1 Participants and Procedure — «All students in Grades 4–9 at the participating schools were invited to participate.»
- **ai_system: general_chatbot** — 2.2.1 Problematic Use of Generative Artificial Intelligence — «The questionnaire defined GAI tools as systems capable of generating human-like content and provided examples of commonly available platforms in China.»

**Остальные поля:**
- country: CHN — 2.1 Participants and Procedure — «across 72 schools (51 primary schools and 21 secondary schools) in Wenzhou, Zhejiang Province, China»
- data_years: 2025 — 2.1 Participants and Procedure — «A cross-sectional, school-based survey was conducted in March 2025»
- design: validation study — Abstract — «This study evaluated the psychometric properties of the Problematic Use of Generative Artificial Intelligence Scale (PUGAIS) in a large school-based sample of …»
- clinical_group: NA — NA — «NA»
- age_mean: 12.14 — 2.1 Participants and Procedure — «Participants had a mean age of 12.14 years (SD = 1.75; range = 7–17 years).»
- age_sd: 1.75 — 2.1 Participants and Procedure — «Participants had a mean age of 12.14 years (SD = 1.75; range = 7–17 years).»
- age_min: 7 — 2.1 Participants and Procedure — «range = 7–17 years»
- age_max: 17 — 2.1 Participants and Procedure — «range = 7–17 years»
- pct_female: 47.2 (derived: 100 − 52.8% boys) — 3.1 Participant Characteristics — «The final analytic sample comprised 19,484 participants, of whom 52.8% were boys»
- mode: online — 2.1 Participants and Procedure — «Data were collected in classroom settings by trained fieldworkers using an electronic questionnaire system.»
- attention_checks: NR — 2.1 Participants and Procedure — «a further 1471 questionnaires were excluded because information on sex or grade was missing or because more than 20% of responses were missing across the key s…»
- pub_status: journal — Header — «venue: Behavioral Sciences; DOI: 10.3390/bs16101763»
- language: English — Full text — «Initial Psychometric Evaluation of the Problematic Use of Generative Artificial Intelligence Scale Among Chinese School Students»
- funding_coi: NR (funding and conflict-of-interest statements not included in the supplied text) — NA — «NR»
- notes: Only students who reported prior GAI use were analysed (19,165 never-users excluded). The only exclusion rule concerns missing data (>20% missing), not careless responding; reviewer to decide whether this counts as a rule for invalid responses. The text says Table 3 gives the full correlation matrix, but the table is not in the supplied text, so the values come from the text in section 3.2.5. Missing data were handled by multiple imputation (20 datasets).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — All students in participating schools were invited (a census within schools), but the report does not say how the 72 schools were selected. — 2.1 Participants and Procedure — «All students in Grades 4–9 at the participating schools were invited to participate.»
2. отклик: **unclear** — The number of students invited is not reported, so no response rate can be calculated. 93.0% of GAI users were retained after exclusions, but this is a retention figure, not a response rate. — 2.1 Participants and Procedure — «A total of 40,120 questionnaires were returned... The final analytic sample comprised 19,484 students, representing 93.0% of those who reported prior GAI use.»
3. валидная шкала зависимости от ИИ: **yes** — The PUGAIS was adapted from the SAS-SV, and this report gives its psychometric validation (EFA/CFA, invariance). — Abstract; 3.2 — «This study evaluated the psychometric properties of the Problematic Use of Generative Artificial Intelligence Scale (PUGAIS)»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha is .940 and omega is .966 in the full sample. — 3.2.4 Internal Consistency — «high internal consistency in the full analytic sample (n = 19,484; Cronbach’s α = 0.940; ordinal McDonald’s ω = 0.966)»
5. валидные шкалы коррелятов: **yes** — PHQ-9, GAD-7 and ISI are published instruments. The short-video addiction measure was adapted from the BSMAS and used in an earlier published study (Sun et al., 2024); reviewer to confirm. — 2.2.5 Short-Video Addiction — «a 6-item measure adapted from the Bergen Social Media Addiction Scale (BSMAS; Andreassen et al., 2012)... previously been used among Chinese school students an…»
6. качество данных: **unclear** — No attention checks or careless-responding screening are reported. There is only an exclusion rule for missing data. — 2.1 Participants and Procedure — «more than 20% of responses were missing across the key study measures»

Правки:
- sampling = NR # 72 Wenzhou schools selected by unreported procedure prior to within-school census, aligning with rob_1=unclear

Проверено: да

---

## ST159 · Wang 2026 · Preprints.org

Основной отчёт R2647: [текст](../../fulltext/text/R2647.txt) · [PDF](../../fulltext/pdf/R2647.pdf) — «Physical Activity in Relation to University Students’ Large Language Model Dependence: Moderated Mediation Effect Between Self-Control and Exploratory Learning…» — [DOI](https://doi.org/10.20944/preprints202609.0080.v1)
Расхождения в тексте: The r values in the text and in Table 1 agree (self-control with LLM dependence r = −0.332). Instrument mismatch: the job maps the LDS to family LLMD12 (LLM-D12: 12 items; Instrumental and Relationship Dependency subscales). This report describes the LDS (Z. Li et al., 2025) as 18 items scored 18–90, with 'functional dependence' and 'existential dependence' dimensions. The reviewer should check the item count and the subscale labels. The example items also seem attached to the wrong dimensions: the introduction links functional reliance to belief in the LLM's omnipotence, but in the Measures section the 'discomfort and anxiety' item is given as functional and the 'reliably provide the results' item as existential. Grade is coded 1–4, but the sample has only freshmen and sophomores. Not extracted: the regression coefficients in Table 2, the conditional effects in Tables 3–4, and the path…
Заметка ИИ: There is one eligible effect: LDS total with self-control. pub_status is coded preprint from the job metadata, but the text carries journal (Behav. Sci.) formatting.

### ST159-1 · Undergraduates, one university in Guangzhou, China, n=602
Отчёты: R2647 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | LLMD12 · total (T4) | **self_control** · Self-Control Scale for Chinese college students (SCS; Tan &… | pearson | **−0.332** | **602** | 1 | p.7, Table 1 | «3. Large language model dependence / 39.79 / 15.09 / −0.137 ** / −0.332 *** / 1» |

- E1: α ИИ 0.86, α коррелята 0.83; заметка: The table matches the text (r = −0.332, p < 0.001). The report describes the LDS as 18 items with functional and existential dimensions. Subscale correlations are not reported.

**Ключевые поля выборки:**
- **n_analysed: 602** — p.5, Section 2.1 — «a valid sample size of 602 was finally obtained in this work»
- **population: university_students** — p.4, Section 2.1 — «full-time undergraduate students at a comprehensive university in Guangzhou, China»
- **sampling: probability** — p.5, Section 2.1 — «The stratified cluster sampling method was employed, utilizing public physical education classes as sampling clusters... 18 classes from public physical education were randomly selected»
- **ai_system: general_chatbot** — p.4, Section 2.1; p.6, Section 2.2.3 — «(6) utilization of large language models in daily life»

**Остальные поля:**
- country: CHN — p.4, Section 2.1 — «full-time undergraduate students at a comprehensive university in Guangzhou, China»
- data_years: 2025-2026 — p.5, Section 2.1 — «recruited from a university in Guangzhou between December 2025 and February 2026»
- design: cross-sectional — p.4, Section 2.1 — «A cross-sectional survey was conducted among full-time undergraduate students»
- clinical_group: NA — NA — «NA»
- age_mean: 20.11 — p.5, Section 2.1 — «their mean age was 20.11 years (SD = 1.54)»
- age_sd: 1.54 — p.5, Section 2.1 — «their mean age was 20.11 years (SD = 1.54)»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 49.51 — p.5, Section 2.1 — «consisting of 298 female students (49.51%) and 304 male students (50.49%)»
- mode: online — p.4, Section 2.1 — «The questionnaire was distributed to each participant via the Wenjuanxing platform (https://www.wjx.cn/).»
- attention_checks: yes — p.5, Section 2.1 — «exclusion of 48 participants due to excessively short completion times with 19 subjects (less than 10 min), incomplete data with 16 subjects (missing items), a…»
- pub_status: preprint — Job metadata; p.1 header — «Behav. Sci. 2026, 16, 2113»
- language: English — Full text — «Physical Activity in Relation to University Students' Large Language Model Dependence»
- funding_coi: Funded by Ministry of Education Humanity and Social Sciences Youth Foundation, National Social Sciences Foundation Youth Project, Fundamental Research Funds for Central Universities, Guangdong Education Sciences Planning Project and SCUT student/university programmes; authors declare no conflicts o… — p.14 Funding; p.15 Conflicts of Interest — «This research was funded by the Youth Foundation Project of Humanity and Social Sciences for the Ministry of Education in P.R.China (No. 24YJC890061)... The au…»
- notes: Single university. Students were randomly sampled at the class level (18 PE classes, stratified by liberal arts or sciences), but the analyses ignore clustering and no ICCs are reported. Only students who use LLMs in daily life were included. 650 were recruited and 602 kept (92.6%). The only eligible correlate is self-control. Physical activity (PARS-3) and exploratory learning ability (ELS) match no key in the construct dictionary and were not extracted. The full text is formatted as an MDPI Behavioral Sciences article ('Published: 6 November 2026'), but the job lists the venue as Preprints.…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **yes** — Stratified cluster sampling with PE classes randomly selected within one university. This is a probability sample of that university's PE classes, but it is limited to one institution and to LLM users. — p.5, Section 2.1 — «18 classes from public physical education were randomly selected by us, with half of them from liberal arts and the other half from sciences»
2. отклик: **yes** — Effective response rate of 92.6% (602/650), which is above 60%. — p.5, Section 2.1 — «The effective response rate of this survey was 92.6%»
3. валидная шкала зависимости от ИИ: **yes** — The LDS has a published development and validation study (Li et al., 2025, International Journal of Information Management). — p.6, Section 2.2.3; References — «The Large Language Model Dependence Scale (LDS), developed by Z. Li et al. (2025)... Development and validation of the large language model dependence scale»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha was 0.86 in this sample. — p.6, Section 2.2.3 — «the Cronbach's alpha in this study was 0.86»
5. валидные шкалы коррелятов: **yes** — Self-control was measured with the published Self-Control Scale for Chinese college students (Tan & Guo, 2008). — p.5, Section 2.2.2 — «The Self-Control Scale for Chinese college students (SCS), revised by Tan and Guo (2008), was adopted in this study»
6. качество данных: **yes** — Stated exclusion rules for too-fast completion, incomplete responses and logically inconsistent responses. — p.4-5, Section 2.1 — «those who submitted incomplete questionnaires or completed surveys implausibly fast were also directly excluded... responses identified as incomplete or logica…»

Правки:
- E1.exposure_family = ADHOC_R1478_1 # p.6 Sec 2.2.3 uses 18-item LDS (Z. Li et al., 2025 = ADHOC_R1478_1 T4 in instruments.csv), not 12-item LLMD12
- pub_status = journal # full text is published Behav. Sci. 2026, 16, 2113 (doi:10.3390/bs16112113), not preprint

Проверено: да

---

## ST160 · Watanabe 2026 · Computers in Human Behavior Artificial Humans

Основной отчёт R2660: [текст](../../fulltext/text/R2660.txt) · [PDF](../../fulltext/pdf/R2660.pdf) — «How workplace AI feedback shapes AI dependency: A randomized controlled trial on the moderating role of workplace social support among Japanese office workers» — [DOI](https://doi.org/10.1016/j.chbah.2026.100365)
Лонгитюд (для описания): Not a longitudinal panel study, and no cross-lagged paths are reported. Workplace social support was measured at the screening survey (T1, January 2026). AI dependence was measured only once, in the post-experimental survey one week after five daily chatbot sessions (February 2–6, 2026). All extracted correlations are therefore cross-occasion (T1 support with T2 AI dependence). No same-occasion correlation exists. The correlations pool three RCT arms; the positive-feedback arm increased AI dependence.
Расхождения в тексте: 1. Item counts: the instrument list gives 5/6/5/6 items per subscale, but this study used an abbreviated 11-item version (Emotional 3, Functional 3, Cognitive 3, Loss of Control 2). 2. Year mismatch: the instrument list cites Wu et al. 2026, while the report cites Wu et al. (2025), Frontiers in Psychology. 3. Latent vs observed correlations: the CFA interfactor (latent) correlations among AI-dependence subscales (.73–.96, p.7) differ from the observed Table 2 values (.60–.82). Both concern exposure-exposure pairs only, so neither was extracted. 4. Response figures: the text gives 303 (70.1%) who engaged in sessions and 294 (68.1%) who completed the post survey. These figures are consistent. 5. No text/table disagreements for the extracted values. 6. Fig. 3 shows simple slopes only; there are no figure-only correlations.
Заметка ИИ: Social support (workplace support from supervisors and colleagues) is the only dictionary construct correlated with AI dependence. Rows were extracted for the SS total and its three facets; the reviewer may keep only the total. Table 2 has a column labelled "Emotional" for the AI-dependence subscale (row 2) and a row labelled "Emotional" for the support facet (row 9); take care not to confuse them.

### ST160-1 · Japanese office workers, Lancers crowdsourcing RCT, JPN, n=294
Отчёты: R2660 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIDEP22 · total (T4) | **social_support** · Workplace social support short-form scale (Mori & Miura, 20… | pearson | **.06** | **294** | lagged: T1-T2 | Table 2, p.7 | «6. Workplace Social Support (total) 3.80 0.74 .06 .06 .07 .02 .06» |
| E2 | AIDEP22 · Emotional dependence (5 items) (T1) | **social_support** · Workplace social support short-form scale (Mori & Miura, 20… | pearson | **.06** | **294** | lagged: T1-T2 | Table 2, p.7 | «6. Workplace Social Support (total) 3.80 0.74 .06 .06 .07 .02 .06» |
| E3 | AIDEP22 · Functional dependence (6 items) (T2) | **social_support** · Workplace social support short-form scale (Mori & Miura, 20… | pearson | **.07** | **294** | lagged: T1-T2 | Table 2, p.7 | «6. Workplace Social Support (total) 3.80 0.74 .06 .06 .07 .02 .06» |
| E4 | AIDEP22 · Cognitive dependence (5 items) (T2) | **social_support** · Workplace social support short-form scale (Mori & Miura, 20… | pearson | **.02** | **294** | lagged: T1-T2 | Table 2, p.7 | «6. Workplace Social Support (total) 3.80 0.74 .06 .06 .07 .02 .06» |
| E5 | AIDEP22 · Loss of control (6 items) (T1) | **social_support** · Workplace social support short-form scale (Mori & Miura, 20… | pearson | **.06** | **294** | lagged: T1-T2 | Table 2, p.7 | «6. Workplace Social Support (total) 3.80 0.74 .06 .06 .07 .02 .06» |
| E6 | AIDEP22 · total (T4) | **social_support** · Workplace social support (Mori & Miura, 2006), Informationa… | pearson | **.07** | **294** | lagged: T1-T2 | Table 2, p.7 | «7. Informational 3.82 0.82 .07 .07 .08 .04 .09 .88***» |
| E7 | AIDEP22 · Emotional dependence (5 items) (T1) | **social_support** · Workplace social support (Mori & Miura, 2006), Informationa… | pearson | **.07** | **294** | lagged: T1-T2 | Table 2, p.7 | «7. Informational 3.82 0.82 .07 .07 .08 .04 .09 .88***» |
| E8 | AIDEP22 · Functional dependence (6 items) (T2) | **social_support** · Workplace social support (Mori & Miura, 2006), Informationa… | pearson | **.08** | **294** | lagged: T1-T2 | Table 2, p.7 | «7. Informational 3.82 0.82 .07 .07 .08 .04 .09 .88***» |
| E9 | AIDEP22 · Cognitive dependence (5 items) (T2) | **social_support** · Workplace social support (Mori & Miura, 2006), Informationa… | pearson | **.04** | **294** | lagged: T1-T2 | Table 2, p.7 | «7. Informational 3.82 0.82 .07 .07 .08 .04 .09 .88***» |
| E10 | AIDEP22 · Loss of control (6 items) (T1) | **social_support** · Workplace social support (Mori & Miura, 2006), Informationa… | pearson | **.09** | **294** | lagged: T1-T2 | Table 2, p.7 | «7. Informational 3.82 0.82 .07 .07 .08 .04 .09 .88***» |
| E11 | AIDEP22 · total (T4) | **social_support** · Workplace social support (Mori & Miura, 2006), Instrumental… | pearson | **.09** | **294** | lagged: T1-T2 | Table 2, p.7 | «8. Instrumental 3.82 0.87 .09 .11 .10 .04 .07 .88*** .68***» |
| E12 | AIDEP22 · Emotional dependence (5 items) (T1) | **social_support** · Workplace social support (Mori & Miura, 2006), Instrumental… | pearson | **.11** | **294** | lagged: T1-T2 | Table 2, p.7 | «8. Instrumental 3.82 0.87 .09 .11 .10 .04 .07 .88*** .68***» |
| E13 | AIDEP22 · Functional dependence (6 items) (T2) | **social_support** · Workplace social support (Mori & Miura, 2006), Instrumental… | pearson | **.10** | **294** | lagged: T1-T2 | Table 2, p.7 | «8. Instrumental 3.82 0.87 .09 .11 .10 .04 .07 .88*** .68***» |
| E14 | AIDEP22 · Cognitive dependence (5 items) (T2) | **social_support** · Workplace social support (Mori & Miura, 2006), Instrumental… | pearson | **.04** | **294** | lagged: T1-T2 | Table 2, p.7 | «8. Instrumental 3.82 0.87 .09 .11 .10 .04 .07 .88*** .68***» |
| E15 | AIDEP22 · Loss of control (6 items) (T1) | **social_support** · Workplace social support (Mori & Miura, 2006), Instrumental… | pearson | **.07** | **294** | lagged: T1-T2 | Table 2, p.7 | «8. Instrumental 3.82 0.87 .09 .11 .10 .04 .07 .88*** .68***» |
| E16 | AIDEP22 · total (T4) | **social_support** · Workplace social support (Mori & Miura, 2006), Emotional su… | pearson | **−.02** | **294** | lagged: T1-T2 | Table 2, p.7 | «9. Emotional 3.76 0.86 −.02 −.02 .00 −.04 −.00 .86*** .63*** .62***» |
| E17 | AIDEP22 · Emotional dependence (5 items) (T1) | **social_support** · Workplace social support (Mori & Miura, 2006), Emotional su… | pearson | **−.02** | **294** | lagged: T1-T2 | Table 2, p.7 | «9. Emotional 3.76 0.86 −.02 −.02 .00 −.04 −.00 .86*** .63*** .62***» |
| E18 | AIDEP22 · Functional dependence (6 items) (T2) | **social_support** · Workplace social support (Mori & Miura, 2006), Emotional su… | pearson | **.00** | **294** | lagged: T1-T2 | Table 2, p.7 | «9. Emotional 3.76 0.86 −.02 −.02 .00 −.04 −.00 .86*** .63*** .62***» |
| E19 | AIDEP22 · Cognitive dependence (5 items) (T2) | **social_support** · Workplace social support (Mori & Miura, 2006), Emotional su… | pearson | **−.04** | **294** | lagged: T1-T2 | Table 2, p.7 | «9. Emotional 3.76 0.86 −.02 −.02 .00 −.04 −.00 .86*** .63*** .62***» |
| E20 | AIDEP22 · Loss of control (6 items) (T1) | **social_support** · Workplace social support (Mori & Miura, 2006), Emotional su… | pearson | **−.00** | **294** | lagged: T1-T2 | Table 2, p.7 | «9. Emotional 3.76 0.86 −.02 −.02 .00 −.04 −.00 .86*** .63*** .62***» |

- E1: α ИИ .932, α коррелята .897; заметка: SS measured at screening, AI dependence post-intervention; pooled across RCT arms
- E2: α ИИ .883, α коррелята .897; заметка: Abbreviated subscale with 3 items; pooled across arms
- E3: α ИИ .794, α коррелята .897; заметка: Abbreviated subscale with 3 items
- E4: α ИИ .817, α коррелята .897; заметка: Abbreviated subscale with 3 items
- E5: α ИИ .788, α коррелята .897; заметка: Abbreviated subscale with 2 items (r = .651)
- E6: α ИИ .932, α коррелята .812; заметка: Subscale of the SS measure; the total SS row may be preferred
- E7: α ИИ .883, α коррелята .812; заметка: Abbreviated subscale with 3 items
- E8: α ИИ .794, α коррелята .812; заметка: Abbreviated subscale with 3 items
- E9: α ИИ .817, α коррелята .812; заметка: Abbreviated subscale with 3 items
- E10: α ИИ .788, α коррелята .812; заметка: Abbreviated subscale with 2 items
- E11: α ИИ .932, α коррелята .857; заметка: Subscale of the SS measure
- E12: α ИИ .883, α коррелята .857; заметка: Abbreviated subscale with 3 items
- E13: α ИИ .794, α коррелята .857; заметка: Abbreviated subscale with 3 items
- E14: α ИИ .817, α коррелята .857; заметка: Abbreviated subscale with 3 items
- E15: α ИИ .788, α коррелята .857; заметка: Abbreviated subscale with 2 items
- E16: α ИИ .932, α коррелята .891; заметка: Row 9 is the emotional SUPPORT facet, not emotional dependence
- E17: α ИИ .883, α коррелята .891; заметка: Abbreviated subscale with 3 items
- E18: α ИИ .794, α коррелята .891; заметка: Abbreviated subscale with 3 items
- E19: α ИИ .817, α коррелята .891; заметка: Abbreviated subscale with 3 items
- E20: α ИИ .788, α коррелята .891; заметка: Printed as −.00; abbreviated subscale with 2 items

**⚠ Проверка скриптом (обратите внимание):**
- E1, E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20: корреляция между разными замерами (lagged): идёт в анализ, только если нет корреляции одного замера

**Ключевые поля выборки:**
- **n_analysed: 294** — p.3, 2.2; Table 1 — «completed by 294 participants ... who formed the final analytic sample»
- **population: employees** — p.3, 2.2 — «recruitment targeted office workers who regularly collaborate with colleagues»
- **sampling: quota or online panel** — p.3, 2.2 — «Participants were recruited in January 2026 through Lancers, a prominent Japanese crowdsourcing platform.»
- **ai_system: ai_unspecified** — p.6, 2.4.1 — «Because all items refer to AI use in the workplace in general rather than to the specific chatbot employed in this study»

**Остальные поля:**
- country: JPN — p.3, 2.2 Participants — «Participants were recruited in January 2026 through Lancers, a prominent Japanese crowdsourcing platform.»
- data_years: 2026 — p.3, 2.2; p.5, 2.3 — «recruited in January 2026 ... five consecutive workdays (Monday to Friday, February 2–6, 2026)»
- design: other — p.5, 2.3; p.6, 2.4.2 — «The experiment consisted of a screening survey, five daily chatbot sessions, and a post-experimental survey administered one week after the final session.»
- clinical_group: NA — NA — «NA»
- age_mean: 43.7 — p.3, 2.2; Table 1 — «The mean age of the analytic sample was 43.7 years (SD = 9.9)»
- age_sd: 9.9 — p.3, 2.2 — «The mean age of the analytic sample was 43.7 years (SD = 9.9)»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: 35.7 — Table 1, p.4 — «Female 38 (36.5) 36 (38.3) 31 (32.3) 105 (35.7)»
- mode: online — p.5, 2.3; p.6 — «The screening survey was conducted online ... The final post-experimental survey was administered online one week after the completion of Day 5»
- attention_checks: yes — p.3, 2.2 Screening and Randomization — «data quality issues (e.g., extremely short/long response times, failed attention checks, or extensive missing data; n = 90)»
- pub_status: journal — p.1, header — «Computers in Human Behavior: Artiϧcial Humans 9 (2026) 100365»
- language: English — Full text — «How workplace AI feedback shapes AI dependency: A randomized controlled trial»
- funding_coi: Funded by The Yoshiko Shinohara Memorial Foundation; authors declare no competing interests — p.12, Funding declaration; Declaration of competing interest — «The authors received support from The Yoshiko Shinohara Memorial Foundation, Tokyo, Japan ... The authors have no relevant financial or non-financial interests…»
- notes: Data come from a 3-arm RCT (positive feedback, negative feedback, control GPT-4o chatbot sessions). Workplace social support was measured at screening; AI dependence was measured only post-intervention (one week after Day 5), and positive feedback raised AI dependence (B = 0.24). The Table 2 correlations pool all three arms. AI dependence: abbreviated 11-item Japanese AIDep-22 (3/3/3/2 items per subscale), not the full 22 items. The AI use frequency item (AI chatbots) is not a dictionary construct and was not extracted.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Crowdsourcing platform (Lancers) recruitment — p.3, 2.2 — «recruited in January 2026 through Lancers, a prominent Japanese crowdsourcing platform»
2. отклик: **yes** — 68.1% of invited randomized participants completed the post survey, and completers were compared with non-completers on baseline characteristics. The response rate to the initial recruitment call is unknown. — p.7, Attrition Analysis — «432 were invited to participate, of whom 294 (68.1%) completed the post-experimental survey ... completers and non-completers were compared on baseline charact…»
3. валидная шкала зависимости от ИИ: **yes** — AIDep-22 has a published validation (Wu et al., 2025). This study used an abbreviated 11-item Japanese version with CFA in this report: acceptable fit, but discriminant validity between subscales was insufficient. — p.6, 2.4.1; p.7 Convergent and Discriminant Validity — «The four-factor model for the AI dependency scale (11 items) demonstrated acceptable fit (χ2(38) = 97.36, p < .001; CFI = .973»
4. надёжность шкалы ИИ в выборке: **yes** — Total alpha .932; subscale alphas .788–.883 — p.6, 2.4.1 — «Internal consistency in the present study was α = .932 for the total scale»
5. валидные шкалы коррелятов: **yes** — Workplace social support is measured with a published short-form scale (Mori & Miura, 2006) — p.6, 2.4.2 — «Workplace social support was assessed in the screening survey using a short-form scale developed by Mori and Miura (2006).»
6. качество данных: **yes** — Attention checks and response-time screening were applied at the screening stage — p.3, 2.2 — «data quality issues (e.g., extremely short/long response times, failed attention checks, or extensive missing data; n = 90)»

Правки:
- 

Проверено: да

---

## ST161 · Wu 2026 · SAGE Open

Основной отчёт R2692: [текст](../../fulltext/text/R2692.txt) · [PDF](../../fulltext/pdf/R2692.pdf) — «Antecedents and Consequences of Generative Artificial Intelligence Addiction Among Chinese College Students: A Self-Regulated Learning Perspective» — [DOI](https://doi.org/10.1177/21582440261477182)
Не выписано ИИ: Interview study (N = 30) and pilot study used for scale development: no correlations reported, not extracted. Subgroups by education level (junior college n=510, undergraduate n=304, graduate n=208) are parts of the single recruited sample and only SEM path coefficients are reported for them (Table 3); not extracted as separate samples.
Расхождения в тексте: (1) No zero-order correlation matrix: Table 1 reports AVE (diagonal), shared variances = squared latent correlations (below diagonal) and HTMT (above diagonal); the extracted values are squared, so sign is lost. The squared values match HTMT (sqrt(.33)=.57 vs HTMT .58; sqrt(.19)=.44 vs HTMT .44). (2) Table 1 notes abbreviate Teamwork Performance as TP while header uses TWP. (3) Moderation: text reports goal orientation interactions as β = .07 and .08 (positive), whereas Table 2 prints -.065 and -.076; text also refers to differences "between the two groups" although interactions with continuous goal orientation were tested. (4) Exclusion percentage 10.3% = 105/1022, not 105/1127. (5) Section 4.3 says SEM was "based on the senior samples" although the full sample was analysed. (6) Practical implications speak of "negative associations between GAI addiction and creativity, teamwork, and d…
Заметка ИИ: Single cross-sectional sample. GAI Addiction used a 3-item adapted version of the AI Chatbot Dependence Scale (Zhang et al., 2025 & authors), mapped to AICD total. Only ai_anxiety correlates (GAI skill anxiety and replacement anxiety) qualify. Their associations with GAI Addiction are available only as squared latent correlations (shared variances), so they are flagged for the reviewer. HTMT values and SEM betas were not extracted.

### ST161-1 · Chinese college students (junior college, undergraduate, graduate), Credamo online survey, CHN, n=1022
Отчёты: R2692 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AICD · total (T4) | **ai_anxiety** · GAI Skill Anxiety (adapted from Wang & Wang, 2022 AI Anxiet… | latent | **.33** | **1022** | 1 | Page 9, Table 1 (below diagonal, row GAI Addictio… | «GAI Addiction / .05 / .07 / .33 / .19 / .23 / .27 / .08 / .50 (columns AIL, AISE, AISA, AIRA, PP, SI, NFC, AIA; below diagonal = SV: squared inter-construct correlations)» |
| E2 | AICD · total (T4) | **ai_anxiety** · GAI Replacement Anxiety (adapted from Wang & Wang, 2022 AI … | latent | **.19** | **1022** | 1 | Page 9, Table 1 (below diagonal, row GAI Addictio… | «GAI Addiction / .05 / .07 / .33 / .19 / .23 / .27 / .08 / .50 (columns AIL, AISE, AISA, AIRA, PP, SI, NFC, AIA; below diagonal = SV: squared inter-construct correlations)» |

- E1: α ИИ .744, α коррелята .849; заметка: Printed value is a SHARED VARIANCE (squared latent correlation), not a correlation; implied |r| = sqrt(.33) ≈ .57; sign not printed (SEM path positive, β = .324; HTMT = .58). Reviewer must decide whether to convert. Exposure is a 3-item adapted AICD.
- E2: α ИИ .744, α коррелята .789; заметка: Printed value is a SHARED VARIANCE (squared latent correlation), not a correlation; implied |r| = sqrt(.19) ≈ .44; sign not printed (SEM path positive, β = .154; HTMT = .44). Reviewer must decide whether to convert. Exposure is a 3-item adapted AICD.

**Ключевые поля выборки:**
- **n_analysed: 1022** — Page 8, Section 4.1 — «A total of 1,022 valid responses were retained after removing incomplete responses»
- **population: university_students** — Page 8, Section 4.1 — «510 (49.90%) were junior college students, 304 (29.75%) were undergraduate students, and 208 (20.35%) were graduate students»
- **sampling: quota or online panel** — Page 7, Section 3.1 — «A convenience and purposive sampling method was adopted to recruit college students. Participants were recruited from Credamo's panel members.»
- **ai_system: general_chatbot** — Page 7, Section 3.1; Appendix Table II — «GAI tools [e.g., ChatGPT, Deepseek, Gemini, Kimi, Midjourney, and etc.] function as interactive cognitive partners that support tasks like learning, writing, problem-solving, and creative production.»

**Остальные поля:**
- country: CHN — Page 7, Section 3 — «The target population of this study comprised college students in China.»
- data_years: 2025 — Page 7, Section 3.1 — «data were collected between June and July 2025 through a self-administered online questionnaire distributed via Credamo»
- design: cross-sectional — Page 14, Section 6 — «this study adopted a cross-sectional research design, which limits the ability to establish causal relationships among the variables»
- clinical_group: NA — NA — «NA»
- age_mean: 21 — Page 8, Section 4.1 — «The average age of the students was 21 years (SD = 2.32), ranging from 18 to 36 years old.»
- age_sd: 2.32 — Page 8, Section 4.1 — «The average age of the students was 21 years (SD = 2.32)»
- age_min: 18 — Page 8, Section 4.1 — «ranging from 18 to 36 years old»
- age_max: 36 — Page 8, Section 4.1 — «ranging from 18 to 36 years old»
- pct_female: 68.3 (computed: 100 - 31.7% male; female not reported directly) — Page 8, Section 4.1 — «Among the 1,022 valid responses (NMale = 324, f = 31.7%)»
- mode: online — Page 7, Section 3.1 — «a self-administered online questionnaire distributed via Credamo»
- attention_checks: yes — Page 7, Section 3.2; Page 8, Section 4.1 — «two attention-check questions were embedded in the questionnaire (e.g., "Please choose 'Strongly Disagree/Neutral/Agree' for this statement.")»
- pub_status: journal — Page 1, header — «SAGE Open Vol. 16(3): 1–21 © The Author(s) 2026 DOI: 10.1177/21582440261477182»
- language: English — Full text — «Antecedents and Consequences of Generative Artificial Intelligence Addiction Among Chinese College Students»
- funding_coi: No funding; authors declare no competing interests — Page 14, Funding; Declaration of Conflicting Interests — «The authors received no financial support for the research, authorship, and/or publication of this article. ... The authors declare that they have no known com…»
- notes: GAI Addiction measured with only 3 items ('Zhang et al., 2025 & Authors'), i.e., an adapted short form of the AI Chatbot Dependence Scale, not the 8-item original; some items may be author-written. 5-point Likert. No observed correlation matrix is reported; Table 1 gives only shared variances (squared latent correlations, below diagonal) and HTMT (above diagonal). The only dictionary-eligible correlates are GAI Skill Anxiety and GAI Replacement Anxiety (adapted from Wang & Wang 2022 AI Anxiety Scale) -> ai_anxiety. Other correlates (GAI literacy, GAI self-efficacy, peer pressure, social ident…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience/purposive sample recruited from Credamo online panel — Page 7, Section 3.1 — «A convenience and purposive sampling method was adopted to recruit college students. Participants were recruited from Credamo's panel members.»
2. отклик: **unclear** — Response rate not reported; only number excluded for incompleteness/failed attention checks (105) given — Page 8, Section 4.1 — «removing incomplete responses from participants who voluntarily terminated the survey midway or failed the attention-check questions (N = 105 [10.3%]»
3. валидная шкала зависимости от ИИ: **yes** — Items adapted from published validated AI Chatbot Dependence Scale (Zhang et al., 2025) and CFA in this sample (loadings > .50, AVE .50, CR .743); caveat: only 3 items, partly author-modified — Appendix Table I; Page 9, Table 1 — «GAI Addiction (Zhang et al., 2025 & Authors) If unable to use GAI, I would feel anxious or uncomfortable. .731 GAI has become part of my life. .579 I need to o…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha .744 (CR .743) in this sample — Page 9, Table 1 — «GAI Addiction .05 .07 .33 .19 .23 .27 .08 .50 .47 .51 .57 .743 .744»
5. валидные шкалы коррелятов: **yes** — Both extracted correlates (GAI skill anxiety, GAI replacement anxiety) adapted from published AI Anxiety Scale (Wang & Wang, 2022); 3 items each — Appendix Table I — «GAI Skill Anxiety (Wang & Wang, 2022) ... GAI Replacement Anxiety (Wang & Wang, 2022)»
6. качество данных: **yes** — Two attention-check items; failures removed — Page 7, Section 3.2; Page 8, Section 4.1 — «To ensure the reliability and attentiveness of responses, two attention-check questions were embedded in the questionnaire»

Правки:
- E1.value = 0.574 # Table 1 lower triangle prints shared variance r2=0.33 -> sqrt(0.33)=0.5745, positive per SEM path beta=.324 and HTMT=.58
- E2.value = 0.436 # Table 1 lower triangle prints shared variance r2=0.19 -> sqrt(0.19)=0.4359, positive per SEM path beta=.154 and HTMT=.44

Проверено: да

---

## ST162 · Wu 2026 · Computers in Human Behavior Reports

Основной отчёт R2697: [текст](../../fulltext/text/R2697.txt) · [PDF](../../fulltext/pdf/R2697.pdf) — «Problematic smartphone use and AI chatbot dependence: A cross-sectional study using latent profile and dimensional analyses» — [DOI](https://doi.org/10.1016/j.chbr.2026.101337)
Расхождения в тексте: There is no zero-order correlation between the MPATS total score and AICD. PSU total appears only in the multivariable continuous-PSU path model (Table 6: PSU → DE beta = 0.171) and in the profile ANCOVA (Table 4: AICD by low/moderate/high PSU profile, 4.02/4.59/5.57). Neither was extracted: the first is a multivariable path and the second compares three groups. The Table 2 alpha for MPATS covers the total only. The text cites the AICD as Zhang et al., 2025 (CBSN 28(2)), while the job list gives 2024; it is the same instrument. In the text, 538 + 8 + 6 + 11 = 563 initiators, and 538/563 = 95.56%, matching the stated 95.55% completion rate. No figure-only coefficients relevant to the dictionary were found. Fig. 3/4 show path coefficients among the AIDUA variables, which are not extracted.
Заметка ИИ: I extracted four effects: AICD total with each of the four MPATS subscales (problematic_smartphone_use). Other correlates (the AIDUA evaluations and AI familiarity) are outside the construct dictionary.

### ST162-1 · Naodao online panel AI chatbot users, China, n=538
Отчёты: R2697 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AICD · total (T4) | **problematic_smartphone_use** · MPATS (Mobile Phone Addiction Tendency Scale for University… | pearson | **0.51** | **538** | 1 | Page 5, Table 2 (row 12, column 4) | «12.AI Chatbot Dependency / −0.11** / 0.12** / 0.50*** / 0.51*** / 0.43*** / 0.43*** / 0.44***» |
| E2 | AICD · total (T4) | **problematic_smartphone_use** · MPATS Compulsive Behaviour | pearson | **0.43** | **538** | 1 | Page 5, Table 2 (row 12, column 5) | «12.AI Chatbot Dependency / −0.11** / 0.12** / 0.50*** / 0.51*** / 0.43*** / 0.43*** / 0.44***» |
| E3 | AICD · total (T4) | **problematic_smartphone_use** · MPATS Social Comfort | pearson | **0.43** | **538** | 1 | Page 5, Table 2 (row 12, column 6) | «12.AI Chatbot Dependency / −0.11** / 0.12** / 0.50*** / 0.51*** / 0.43*** / 0.43*** / 0.44***» |
| E4 | AICD · total (T4) | **problematic_smartphone_use** · MPATS Mood Changes | pearson | **0.44** | **538** | 1 | Page 5, Table 2 (row 12, column 7) | «12.AI Chatbot Dependency / −0.11** / 0.12** / 0.50*** / 0.51*** / 0.43*** / 0.43*** / 0.44***» |

- E1: α ИИ 0.92, α коррелята NR; заметка: Subscale score. Alpha reported only for the MPATS total (.93), not for subscales.
- E2: α ИИ 0.92, α коррелята NR; заметка: Subscale score. Alpha reported only for the MPATS total (.93).
- E3: α ИИ 0.92, α коррелята NR; заметка: Subscale score. Alpha reported only for the MPATS total (.93).
- E4: α ИИ 0.92, α коррелята NR; заметка: Subscale score. Alpha reported only for the MPATS total (.93).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 4.02 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 538** — Page 5, Table 2 note — «Note. N = 538.»
- **population: general_adults** — Page 4, Table 1; Page 9, 4.3 — «the sample was recruited from a Chinese online survey platform and was relatively young, highly educated»
- **sampling: quota or online panel** — Page 3, 2.1 Participants — «recruited through a paid online survey administered via the Naodao platform, a Chinese online participant recruitment service»
- **ai_system: general_chatbot** — Page 4, Table 1 — «Most frequently used AI chatbots ChatGPT 397 73.8% Kimi 77 14.3% Doubao 64 11.9%»

**Остальные поля:**
- country: CHN — Page 3, 2.1 Participants — «Participants were recruited through a paid online survey administered via the Naodao platform, a Chinese online participant recruitment service.»
- data_years: 2026 — Page 3, 2.1 Participants — «Data were collected between January and February 2026.»
- design: cross-sectional — Page 1, Title — «A cross-sectional study using latent profile and dimensional analyses»
- clinical_group: NA — NA — «NA»
- age_mean: 24.60 — Page 5, Table 2 — «M | 1.60 | 24.60 | 3.65»
- age_sd: 5.30 — Page 5, Table 2 — «SD | 0.49 | 5.30 | 0.76»
- age_min: NR (lowest age band 18-25) — Page 4, Table 1 — «Age 18-25 376 70.0%»
- age_max: NR (highest age band 51-60) — Page 4, Table 1 — «51-60 1 0.2%»
- pct_female: 59.6 — Page 3, 2.1 Participants; Table 1 — «Of the final sample, 40.4% were male and 59.6% were female.»
- mode: online — Page 3, 2.1 Participants — «paid online survey administered via the Naodao platform»
- attention_checks: yes — Page 3, 2.1 Participants — «Instructional attention-check items, such as "Please select 'Disagree'" ... were embedded in the questionnaire, and 11 respondents who failed any attention che…»
- pub_status: journal — Page 1 — «Computers in Human Behavior Reports 24 (2026) 101337»
- language: English — Page 1 — «Problematic smartphone use and AI chatbot dependence: A cross-sectional study using latent profile and dimensional analyses»
- funding_coi: NSFC Grant 62377025; Fundamental Research Funds for the Central Universities (CCNU24JCPT033, 2026CXTD002); authors declare no competing interests — Page 9, Funding; Declaration of competing interest — «This work was supported by the National Natural Science Foundation of China [Grant No. 62377025] and the Fundamental Research Funds for the Central Universitie…»
- notes: Users of ChatGPT/Kimi/Doubao screened for prior chatbot use; mainly task-oriented use (92%). Table 2 reports correlations of AICD with only the four MPATS subscales; the MPATS total score–AICD correlation is not reported (only a multivariable path, beta = 0.171, Table 6, not extracted). The AIDUA evaluations (hedonic motivation, effort expectancy, performance expectancy, emotional experience) and AI familiarity do not fit any key in the dictionary, so they were not extracted. Population coded general_adults: the sample came from an online panel, not a university, although the PSU scale is the…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Paid online participant-recruitment platform (Naodao) — Page 3, 2.1 Participants — «recruited through a paid online survey administered via the Naodao platform»
2. отклик: **unclear** — Only a completion/retention rate among people who started the survey (538/563 after exclusions) is given; there is no response rate among those invited and no comparison of non-responders — Page 3, 2.1 Participants — «538 valid questionnaires were retained, yielding a completion rate of 95.55% among respondents who initiated the survey»
3. валидная шкала зависимости от ИИ: **yes** — Published development/validation study of AICD (Zhang et al., 2025, CBSN); CFA also run in this sample — Page 4, 2.3.1 — «assessed with the eight-item Artificial Intelligence Chatbot Dependence Scale (Zhang et al., 2025)»
4. надёжность шкалы ИИ в выборке: **yes** — alpha = 0.92 in the current sample — Page 4, 2.3.1 — «In the current sample, Cronbach's α was 0.92, McDonald's ω was 0.92»
5. валидные шкалы коррелятов: **yes** — The only extracted correlate (PSU) uses a published scale, MPATS (Xiong et al., 2012) — Page 4, 2.3.3 — «PSU was assessed with the 16-item Mobile Phone Addiction Tendency Scale for University Students (Xiong et al., 2012)»
6. качество данных: **yes** — Instructional attention checks were used and failures excluded; inconsistent screening responses were also excluded — Page 3, 2.1 Participants — «11 respondents who failed any attention check were excluded»

Правки:
- 

Проверено: да

---

## ST163 · Xu 2026 · Proceedings of the 2026 3rd International Conference on Digital Society and Art…

Основной отчёт R2727: [текст](../../fulltext/text/R2727.txt) · [PDF](../../fulltext/pdf/R2727.pdf) — «The Formation Mechanism of Generative AI Dependency: A PLS-SEM Study Based on the I-PACE Model» — [DOI](https://doi.org/10.1145/3833541.3833814)
Расхождения в тексте: The text's claim that each construct's square root of AVE exceeds its correlations is consistent with Table 3. The AISE→AIA path (-0.304) equals the AISE-AIA correlation in Table 3, as expected for a single-predictor path. The simple slope at high NFCC is described as 'this negative association became non-significant (β=0.188)', but the printed coefficient is positive. Figures 2 and 3 show path coefficients and the moderation plot only; no zero-order correlations are shown only in figures. No other disagreements were found.
Заметка ИИ: There is one eligible effect: the AID total correlated with AI anxiety (latent correlation -0.072, n=278). The other correlates (AI self-efficacy, performance expectation, NFCC) are not in the construct dictionary.

### ST163-1 · Chinese GenAI users, online/unspecified survey, China, n=278
Отчёты: R2727 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R2727_1 · total (T1) | **ai_anxiety** · AI anxiety (AIA), 3 adapted items | latent | **-0.072** | **278** | 1 | Page 4, Table 3 (Fornell-Larcker discriminant val… | «AID / -0.072 / 0.334 / 0.435 / 0.276 / 0.770» |

- E1: α ИИ 0.772, α коррелята 0.750; заметка: Construct correlation from the PLS-SEM Fornell-Larcker table (first column = AIA). No observed Pearson correlation reported.

**Ключевые поля выборки:**
- **n_analysed: 278** — Page 2, Section 3 Method — «After screening and data cleaning, 278 valid responses remained.»
- **population: general_adults** — Page 2, Section 3 Method; Page 3, Table 1 — «Most respondents were between 21 and 40 years old and held at least a bachelor's degree.»
- **sampling: NR** — Page 2, Section 3 Method — «A survey was conducted in May 2025 among Chinese users with prior GenAI experience.»
- **ai_system: general_chatbot** — Page 2, Section 3 Method; Page 3, Table 2 — «among Chinese users with prior GenAI experience ... I spend a lot of time thinking about GenAI.»

**Остальные поля:**
- country: CHN — Page 2, Section 3 Method — «A survey was conducted in May 2025 among Chinese users with prior GenAI experience.»
- data_years: 2025 — Page 2, Section 3 Method — «A survey was conducted in May 2025 among Chinese users with prior GenAI experience.»
- design: cross-sectional — Page 5, Section 5.2 — «the use of self-reported cross-sectional data may still introduce social desirability and recall biases»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 3, Table 1 — «Age reported only in categories»
- age_sd: NR — Page 3, Table 1 — «Age reported only in categories»
- age_min: NR — Page 3, Table 1 — «aged 20 years or below 21 7.6»
- age_max: NR — Page 3, Table 1 — «aged above 50 years 9 3.2»
- pct_female: 51.8 — Page 3, Table 1 — «Female 144 51.8»
- mode: NR — Page 2, Section 3 Method — «A survey was conducted in May 2025 among Chinese users with prior GenAI experience.»
- attention_checks: yes — Page 2, Section 3 Method — «After screening and data cleaning, 278 valid responses remained.»
- pub_status: conference — Page 1, ACM Reference Format — «In 2026 3rd International Conference on Digital Society and Artificial Intelligence (DSAI 2026), April 24–26, 2026, Wuhan, China.»
- language: English — Full text — «The Formation Mechanism of Generative AI Dependency: A PLS-SEM Study Based on the I-PACE Model»
- funding_coi: No funding statement or COI declaration; acknowledgments cite institutional support from Qingdao University of Technology — Page 5, Acknowledgments — «We sincerely acknowledge the substantial support provided by Qingdao University of Technology, including research resources, an enabling academic environment, …»
- notes: GenAI unspecified (no specific tool named); coded general_chatbot per rule for unspecified generative AI. Screening is mentioned only vaguely ('screening and data cleaning'), with no criteria given. Age only in categories (≤20 to >50). Recruitment method and survey mode not described. Other constructs (AI self-efficacy, performance expectation, need for cognitive closure) are not in the dictionary and were not extracted.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Recruitment/sampling method not described beyond 'Chinese users with prior GenAI experience'. — Page 2, Section 3 Method — «A survey was conducted in May 2025 among Chinese users with prior GenAI experience.»
2. отклик: **unclear** — No response rate or number invited reported. — Page 2, Section 3 Method — «After screening and data cleaning, 278 valid responses remained.»
3. валидная шкала зависимости от ИИ: **unclear** — Four AID items said to be from 'established scales adapted to the GenAI context' but no source instrument cited. Measurement-model evidence (loadings .747-.800, CR .853, AVE .593) is reported in this paper. Reviewer sho… — Page 2, Section 3; Page 3, Table 2 — «All constructs were measured using established scales adapted to the GenAI context on a 5-point Likert scale.»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha for AID = 0.772 in this sample. — Page 3, Table 2 — «AID 𝛼=0.772; CR=0.853; AVE=0.593»
5. валидные шкалы коррелятов: **unclear** — AI anxiety measured with 3 items adapted to the GenAI context. No source instrument is named or cited. — Page 2, Section 3; Page 3, Table 2 — «AI self-efficacy, AI anxiety, performance expectation, AI dependency, and NFCC were assessed with validated items.»
6. качество данных: **yes** — Screening and data cleaning stated, but criteria are not described (vague). — Page 2, Section 3 Method — «After screening and data cleaning, 278 valid responses remained.»

Правки:
- rob_6 = unclear # p.2 gives only vague "After screening and data cleaning" without criteria, attention checks, or exclusion count (consistent with S067/S068)
- attention_checks = NR # no attention checks or careless-response screen described

Проверено: да

