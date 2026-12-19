# Проверка выписывания — файл 9 из 11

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

## ST204 · Renanita 2026 · Jurnal Psikologi Sosial

Основной отчёт R7802: [текст](../../fulltext/text/R7802.txt) · [PDF](../../fulltext/pdf/R7802.pdf) — «Adaptasi dan validasi skala kelekatan terhadap kecerdasan artifisial Authors» — [DOI](https://doi.org/10.7454/jps.v24i1.1116)
Не выписано ИИ: Pretest sample (n = 17) used only to check that items were understood; no correlations reported. The expert raters (n = 5) are not a participant sample.
Расхождения в тексте: Age is given as M = 21.56, SD = 2.29 in the abstract (p. 3) and as M = 21.6, SD = 2.3 in the Methods (p. 7); this is rounding only. The Methods exclude '7 partisipan berusia 18 tahun ke bawah' (7 participants aged 18 or under), yet the final sample includes 18-year-olds (age range 18–42). The CI for Collective Connectedness omega is printed as '[.65, 74]' (missing decimal point). The bottom rows of Table 1 give unlabelled values .93/.69/.68 beside EC/SS/NR, which may be second-order loadings; their meaning is not stated. Gambar 1 (the model figure) contains no extractable correlations. Social connectedness (SCS-R) r = .29 was not extracted because the construct is not in the dictionary.
Заметка ИИ: There is one sample with only one eligible effect (AI attachment overall × loneliness, r = .04). The report gives no correlations for the Emotional Closeness or Social Substitution subscales and no supplementary observed-score correlations; the correlation reported uses CFA factor scores.

### ST204-1 · Indonesian adult generative-AI users, online convenience sample, n=404
Отчёты: R7802 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIAS · total (T3) | **loneliness** · UCLA Loneliness Scale-20 (Indonesian adaptation, Hudiyana e… | pearson | **.04** | **404** | 1 | Page 10, Hasil Penelitian (text) | «kelekatan terhadap kecerdasan artifisial berkorelasi positif dengan keterhubungan sosial (r = .29; p < .001) dan tidak berkorelasi dengan kesepian (r = .04; p = .397) [AI attachment correlated positi…» |

- E1: заметка: Pearson r between CFA estimated factor scores; text only, no matrix. How the overall AI-attachment score was formed is unclear, and it includes NR. UCLA-20 was modelled with 3 factors (omega .84/.79/.70); there is no omega for the overall loneliness score, and how it was formed is unclear. No corre…

**Ключевые поля выборки:**
- **n_analysed: 404** — Page 7, Partisipan — «sehingga tersisa 404 partisipan [leaving 404 participants]»
- **population: general_adults** — Page 7, Partisipan — «sehingga tersisa 404 partisipan yang berusia antara 18–42 tahun (M = 21.6 tahun; SD = 2.3) [leaving 404 participants aged 18–42]»
- **sampling: convenience** — Page 7, Partisipan — «Partisipan direkrut dengan convenience sampling dengan kriteria usia minimal 18 tahun dan pernah menggunakan kecerdasan artifisial generatif [Participants were recruited by convenience sampling; criteria: aged at least 18 and had used generative AI]»
- **ai_system: general_chatbot** — Page 7, Partisipan; Page 16, Lampiran — «Kecerdasan artifisial generatif yang sering digunakan adalah ChatGPT (43.5%), Gemini (30%), dan DeepSeek (12.6%) [The generative AI used most often was ChatGPT (43.5%), Gemini (30%) and DeepSeek (12.6%)]»

**Остальные поля:**
- country: IDN — Page 7, Tujuan dan manfaat penelitian — «mengadaptasi dan memvalidasi AI Attachment Scale ke dalam bahasa Indonesia serta membuktikan validitasnya pada konteks Indonesia [to adapt and validate the AI …»
- data_years: 2026 — Page 7, Partisipan — «Pengumpulan data dilakukan secara daring menggunakan Google Forms pada 9–15 Februari 2026 [Data were collected online using Google Forms on 9–15 February 2026]»
- design: validation study — Page 3, Abstrak — «Penelitian ini adalah studi adaptasi dan validasi skala kelekatan terhadap AI. [This study is an adaptation and validation study of the AI attachment scale.]»
- clinical_group: NA — NA — «NA»
- age_mean: 21.6 (abstract: 21.56) — Page 7, Partisipan; Page 3, Abstrak — «berusia antara 18–42 tahun (M = 21.6 tahun; SD = 2.3) [aged 18–42 (M = 21.6 years; SD = 2.3)]»
- age_sd: 2.3 (abstract: 2.29) — Page 7, Partisipan; Page 3, Abstrak — «usia 18 sampai 42 tahun (M=21.56, SD=2.29) [aged 18 to 42 years]»
- age_min: 18 — Page 7, Partisipan — «berusia antara 18–42 tahun [aged between 18–42 years]»
- age_max: 42 — Page 7, Partisipan — «berusia antara 18–42 tahun [aged between 18–42 years]»
- pct_female: 84.4 — Page 7, Partisipan — «Mayoritas partisipan adalah perempuan (84.4%) [Most participants were women (84.4%)]»
- mode: online — Page 7, Partisipan — «Pengumpulan data dilakukan secara daring menggunakan Google Forms [Data were collected online using Google Forms]»
- attention_checks: yes — Page 7, Partisipan — «Untuk mengidentifikasi respons tidak cermat, dua aitem attention check disisipkan di antara aitem-aitem skala ... 71 partisipan terindikasi adanya careless res…»
- pub_status: journal — Page 1 — «Jurnal Psikologi Sosial Volume 24 Number 1 Article 3 9-30-2026»
- language: Indonesian (English abstract) — Page 3, Abstrak/Abstract — «Penelitian ini adalah studi adaptasi dan validasi skala kelekatan terhadap AI. [This study is an adaptation and validation study of the AI attachment scale.]»
- funding_coi: Funded by RKAT Universitas Sebelas Maret 2026 (PKGR-UNS B scheme, no. 462/UN27.22/PT.01.03/2026); authors declare no conflict of interest — Page 13, Pernyataan Pendanaan; Penyataan Konflik Kepentingan — «Penelitian ini didanai oleh RKAT Universitas Sebelas Maret Tahun Anggaran 2026 ... Penulis menyatakan bahwa tidak terdapat konflik kepentingan [Funded by the U…»
- notes: Indonesian adaptation of the AI Attachment Scale (Kasturiratna & Hartanto). Job rule: extract the total, Emotional Closeness and Social Substitution scores, not Normative Regard. The report gives only one correlation per correlate for 'kelekatan terhadap AI' (AI attachment) overall, with no correlations for EC or SS, so only the total-score row was extracted. That overall score is computed from CFA estimated factor scores; how the three factors were combined is not described (possibly a second-order factor), and it includes Normative Regard. Social connectedness (SCS-R, r = .29) was not extra…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Online convenience sample — Page 7, Partisipan — «Partisipan direkrut dengan convenience sampling [Participants were recruited by convenience sampling]»
2. отклик: **unclear** — Response rate not reported. 484 people completed the form, but the number invited is unknown. — Page 7, Partisipan — «Partisipan yang mengisi Google Forms berjumlah 484 orang. [484 people filled in the Google Form.]»
3. валидная шкала зависимости от ИИ: **yes** — Published development study (Kasturiratna & Hartanto, 2026, CHB Reports). This report also adapts the scale and supports it with content validity and a CFA. — Page 8, Alat ukur; Pages 9-10, CFA results — «AI Attachment Scale dikembangkan oleh Kasturiratna dan Hartanto (2026) ... χ2(87) = 137.111 ... CFI = .985; TLI = .982; SRMR = .031»
4. надёжность шкалы ИИ в выборке: **yes** — Omegas are reported for every subscale in this sample (EC .84, SS .93, NR .88), all ≥ .70. No omega is reported for the overall/total score; the reviewer may prefer 'unclear'. — Page 10, Tabel 1 and text — «Estimasi reliabilitas McDonald’s Omega pada dimensi Emotional Closeness sebesar .84 ... dimensi Social Substitution sebesar .93 ... dimensi Normative Regard se…»
5. валидные шкалы коррелятов: **yes** — Loneliness was measured with the published UCLA Loneliness Scale (Version 3, 20 items), Indonesian adaptation by Hudiyana et al. (2022). — Page 8, Kesepian — «Kesepian diukur menggunakan UCLA Loneliness Scale-20 (UCLA-20) yang dikembangkan oleh Russel (1996) dan telah diadaptasi oleh Hudiyana et al. (2022). [Loneline…»
6. качество данных: **yes** — Two attention-check items; 71 careless responders were excluded. — Page 7, Partisipan — «dua aitem attention check disisipkan di antara aitem-aitem skala ... 71 partisipan terindikasi adanya careless responding [two attention-check items embedded .…»

Правки:
- rob_4 = unclear # Table 1 p.10 reports McDonald omega for subscales only (EC .84, SS .93, NR .88), not for the total AIAS factor score analysed in E1

Проверено: да

---

## ST205 · Shahina 2026 · Zenodo (CERN European Organization for Nuclear Research)

Основной отчёт R7855: [текст](../../fulltext/text/R7855.txt) · [PDF](../../fulltext/pdf/R7855.pdf) — «Attachment Styles and AI Attachment among Medical and Paramedical Students: The Role of Emotion Regulation and Social Support» — [DOI](https://doi.org/10.5281/zenodo.22302364)
Расхождения в тексте: (1) Table 2's text extraction is jumbled. I rebuilt the column order from how many cells each row has: 1 Secure, 2 Preoccupied, 3 Fearful, 4 Dismissive, 5 Significant others, 6 Family, 7 Friend, 8 Overall social support, 9-15 DERS subscales and total, 16 Emotional closeness, 17 Social substitution, 18 Normative regard, 19 AIA total. Please check this against the PDF. (2) The scale's author year is 2025 in the text but 2026 in the reference list. (3) Overall AI attachment ANOVA: the text gives F = 6.67, Table 3 gives 6.66. (4) Post hoc text says preoccupied students (M = 2.66) scored higher on social substitution than dismissive students (M = 2.71), which contradicts its own means. Table 3 gives 2.38 for dismissive on social substitution. (5) The labels of Tables 6 and 7 and the text describing them are mixed up. For example, the text says normative regard explains variance in 'emotional…
Заметка ИИ: Single sample. Effects: 12 Pearson correlations (AIAS total, EC and SS x MSPSS total and its three subscales). Attachment styles and DERS were not extracted because they have no dictionary key. The reviewer should decide whether to keep the MSPSS subscale rows or only the total.

### ST205-1 · Medical and paramedical undergraduates, Nandha Educational Institutions, Erode, Tamil Nadu, India (n = 658)
Отчёты: R7855 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIAS · total (T3) | **social_support** · MSPSS overall social support | pearson | **-.03** | **658** | 1 | Page 3, Table 2 (row 19 AIA total, col 8) | «AIA (total) .07 .33** .43** .23** .00 -.06 -.02 -.03 -.15**» |
| E2 | AIAS · total (T3) | **social_support** · MSPSS Significant others | pearson | **.00** | **658** | 1 | Page 3, Table 2 (row 19 AIA total, col 5) | «AIA (total) .07 .33** .43** .23** .00 -.06 -.02 -.03 -.15**» |
| E3 | AIAS · total (T3) | **social_support** · MSPSS Family | pearson | **-.06** | **658** | 1 | Page 3, Table 2 (row 19 AIA total, col 6) | «AIA (total) .07 .33** .43** .23** .00 -.06 -.02 -.03 -.15**» |
| E4 | AIAS · total (T3) | **social_support** · MSPSS Friends | pearson | **-.02** | **658** | 1 | Page 3, Table 2 (row 19 AIA total, col 7) | «AIA (total) .07 .33** .43** .23** .00 -.06 -.02 -.03 -.15**» |
| E5 | AIAS · Emotional Closeness (EC) (T3) | **social_support** · MSPSS overall social support | pearson | **.00** | **658** | 1 | Page 3, Table 2 (row 16 Emotional closeness, col … | «Emotional closeness .09* .32** .39** .23** .05 -.03 -.02 .00 -.15**» |
| E6 | AIAS · Emotional Closeness (EC) (T3) | **social_support** · MSPSS Significant others | pearson | **.05** | **658** | 1 | Page 3, Table 2 (row 16 Emotional closeness, col … | «Emotional closeness .09* .32** .39** .23** .05 -.03 -.02 .00 -.15**» |
| E7 | AIAS · Emotional Closeness (EC) (T3) | **social_support** · MSPSS Family | pearson | **-.03** | **658** | 1 | Page 3, Table 2 (row 16 Emotional closeness, col … | «Emotional closeness .09* .32** .39** .23** .05 -.03 -.02 .00 -.15**» |
| E8 | AIAS · Emotional Closeness (EC) (T3) | **social_support** · MSPSS Friends | pearson | **-.02** | **658** | 1 | Page 3, Table 2 (row 16 Emotional closeness, col … | «Emotional closeness .09* .32** .39** .23** .05 -.03 -.02 .00 -.15**» |
| E9 | AIAS · Social Substitution (SS) (T3) | **social_support** · MSPSS overall social support | pearson | **-.13** | **658** | 1 | Page 3, Table 2 (row 17 Social substitution, col … | «Social substitution .02 .31** .45** .10** -.09* -.14** -.09* -.13** -.08*» |
| E10 | AIAS · Social Substitution (SS) (T3) | **social_support** · MSPSS Significant others | pearson | **-.09** | **658** | 1 | Page 3, Table 2 (row 17 Social substitution, col … | «Social substitution .02 .31** .45** .10** -.09* -.14** -.09* -.13** -.08*» |
| E11 | AIAS · Social Substitution (SS) (T3) | **social_support** · MSPSS Family | pearson | **-.14** | **658** | 1 | Page 3, Table 2 (row 17 Social substitution, col … | «Social substitution .02 .31** .45** .10** -.09* -.14** -.09* -.13** -.08*» |
| E12 | AIAS · Social Substitution (SS) (T3) | **social_support** · MSPSS Friends | pearson | **-.09** | **658** | 1 | Page 3, Table 2 (row 17 Social substitution, col … | «Social substitution .02 .31** .45** .10** -.09* -.14** -.09* -.13** -.08*» |

- E1: α ИИ 0.93, α коррелята 0.92; заметка: Column order reconstructed from lower-triangular matrix: 5 Significant others, 6 Family, 7 Friend, 8 Overall social support.
- E2: α ИИ 0.93, α коррелята 0.90; заметка: Subscale of MSPSS; total also extracted.
- E3: α ИИ 0.93, α коррелята 0.91; заметка: Subscale of MSPSS; total also extracted.
- E4: α ИИ 0.93, α коррелята 0.88; заметка: Subscale of MSPSS; total also extracted.
- E5: α ИИ 0.87, α коррелята 0.92
- E6: α ИИ 0.87, α коррелята 0.90; заметка: Subscale of MSPSS.
- E7: α ИИ 0.87, α коррелята 0.91; заметка: Subscale of MSPSS.
- E8: α ИИ 0.87, α коррелята 0.88; заметка: Subscale of MSPSS.
- E9: α ИИ 0.93, α коррелята 0.92
- E10: α ИИ 0.93, α коррелята 0.90; заметка: Subscale of MSPSS.
- E11: α ИИ 0.93, α коррелята 0.91; заметка: Subscale of MSPSS.
- E12: α ИИ 0.93, α коррелята 0.88; заметка: Subscale of MSPSS.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.02, 0.07, 0.09, 0.10, 0.23, 0.25, 0.28, 0.29, 0.31, 0.32, 0.33, 0.39 … — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 658** — Page 3, Table 2 — «Table 2 Intercorrelation Matrix of Study Variables (N= 658)»
- **population: university_students** — Page 2, Participants — «658 undergraduate medical and paramedical students»
- **sampling: convenience** — Page 2, Participants — «The study participants consisted of a convenience sample of 658 undergraduate medical and paramedical students»
- **ai_system: ai_unspecified** — Page 2, Measures; Page 5, Discussion — «normative regard reflects the perceived importance, value, and place of AI in the user's life ... they start talking to Artificial Intelligence as it feels safe and non-judgmental»

**Остальные поля:**
- country: IND — Page 2, Participants — «The participants included students from MBBS, Nursing, Siddha, Ayurveda, Naturopathy, and Pharmacy in Nandha Educational Institution, Erode, Tamil Nadu.»
- data_years: NR — NR — «NR»
- design: cross-sectional — Page 2, Method — «The current study adopts a cross-sectional quantitative research design»
- clinical_group: NA — NA — «NA»
- age_mean: 21.03 — Page 2, Participants — «between 20 to 30 years (M = 21.03, SD = 1.25)»
- age_sd: 1.25 — Page 2, Participants — «between 20 to 30 years (M = 21.03, SD = 1.25)»
- age_min: 20 — Page 2, Participants — «between 20 to 30 years (M = 21.03, SD = 1.25)»
- age_max: 30 — Page 2, Participants — «between 20 to 30 years (M = 21.03, SD = 1.25)»
- pct_female: 75.7 (498/658, computed) — Page 2, Participants — «(male = 157, female = 498, prefer not to disclose = 3)»
- mode: online — Page 2, Procedure — «Data were collected through an online survey administered via Google Forms.»
- attention_checks: NR — NR — «NR»
- pub_status: journal — Page 1, header — «IAHRW International Journal of Social Sciences Review, 2026, 14(8), 1349-1354 Peer-reviewed and Indexed Journal»
- language: English — Full text — «Attachment Styles and AI Attachment among Medical and Paramedical Students: The Role of Emotion Regulation and Social Support»
- funding_coi: Funding NR; authors declare no known conflict of interest — Page 1, Author Note — «We have no known conflict of interest to disclose»
- notes: AI Attachment Scale (Kasturiratna & Hartanto): extracted total, Emotional Closeness and Social Substitution; Normative Regard not extracted (an attitude, not reliance; R1 decision 2026-12-16). Only observed Pearson correlations are reported (no latent ones). Eligible correlate is perceived social support (MSPSS total and its three subscales, all extracted; the reviewer may prefer the total). Not extracted because no dictionary key fits: adult attachment styles (secure/preoccupied/fearful/dismissive; AAS measures categorical styles, not ECR anxiety/avoidance dimensions) and DERS-18 emotion reg…

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample from one institution — Page 2, Participants — «The study participants consisted of a convenience sample of 658 undergraduate medical and paramedical students»
2. отклик: **unclear** — Response rate not reported — NR — «NR»
3. валидная шкала зависимости от ИИ: **yes** — AIAS has a published development and validation study (Kasturiratna & Hartanto, Computers in Human Behavior Reports) — Page 6, References — «Kasturiratna, K. T. A. S., & Hartanto, A. (2026). Attachment to artificial intelligence: Development of the AI Attachment Scale, construct validation»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha .93 for total; .87 and .93 for the extracted subscales — Page 2, Measures — «The reliability coefficient of AI attachment is 0.93, and for the subscales are 0.87, 0.93 and 0.85, respectively, for the present sample.»
5. валидные шкалы коррелятов: **yes** — Social support measured with the published MSPSS (Zimet et al., 1988) — Page 2, Measures — «Multidimensional Scale of Perceived Social Support (MSPSS; Zimet et al., 1988)»
6. качество данных: **unclear** — No attention checks or rule for invalid responses reported — Page 2, Procedure — «Data were collected through an online survey administered via Google Forms.»

Правки:
- 

Проверено: да

---

## ST206 · Shaker 2026 · International journal of body, mind and culture

Основной отчёт R7858: [текст](../../fulltext/text/R7858.txt) · [PDF](../../fulltext/pdf/R7858.pdf) — «Self-Reported Reliance on Artificial Intelligence Applications and Academic Stress among University Students: A Cross-Sectional Study» — [DOI](https://doi.org/10.61838/ijbmc.v13i7.1372)
Не выписано ИИ: Pilot sample of 30 students (Page 4) used only for item clarity and reliability checks. It is not part of the main sample and reports no correlations.
Расхождения в тексте: The abstract prints the correlation as "r =285" with the decimal point missing; Table 5 gives Spearman's rho .285, p = .001. The text and abstract call it "r", but it is a Spearman coefficient. The Discussion gives the DAI mean as "3.68 ± 12.89" (mean and SD swapped; Table 3 has M = 12.89, SD = 3.675) and the academic stress mean as "17.23 ±100.37" (also swapped; Table 4 has M = 100.37, SD = 17.226). The header labels the article "Qualitative Research", but the study is quantitative and cross-sectional. The SPSS version is given as "2026" in the Instruments section and as "26.0" in Data Analyses. The Discussion calls the design a "partial correlation design", but only a zero-order Spearman correlation is reported. The Limitations mention an "observed sleep deficiency", but sleep was not measured. The scale is abbreviated both DIA and DAI.
Заметка ИИ: Single-sample study with one eligible effect: DAI total × academic stress, Spearman rho .285, n = 380. Reliability for the analysed sample is not reported; the alphas come only from the pilot sample.

### ST206-1 · Diyala University students, Iraq, n=380
Отчёты: R7858 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **academic_stress** · Academic Stress Inventory (Lin & Chen, 2009), total score (… | spearman | **.285** | **380** | 1 | Page 7, Table 5 | «Academic Stress (AS) Spearman's rho .285** 1 Sig. (2-tailed) .001» |

- E1: заметка: Alphas only from a separate pilot sample (n=30): DAI α = 0.763, academic stress α = 0.799; not from the analysed sample.

**Ключевые поля выборки:**
- **n_analysed: 380** — Page 7, Table 5 — «Relationship between Dependence on AI Application Use (DAI) and Academic Stress among University Students (N= 380)»
- **population: university_students** — Page 3, Sample and Sampling — «380 samples were collected from a total of 32,508 students for the academic year 2025-2026»
- **sampling: convenience** — Page 3, Sample and Sampling — «Samples were collected from female and male students of Diyala University using non-probability convenience sampling.»
- **ai_system: ai_unspecified** — Page 4, Data Collection — «"Do you use artificial intelligence applications in your university studies?" was a direct question at the start of the questionnaire»

**Остальные поля:**
- country: IRQ — Page 3, Study Setting — «The study was conducted at Diyala University, a public university in Baquba»
- data_years: 2025 — Page 4, Data Collection — «Sample collection began on December 7th and continued until December 14th, 2025»
- design: cross-sectional — Page 2-3, Study Design — «A quantitative approach using a cross-sectional correlation design was employed.»
- clinical_group: NA — NA — «NA»
- age_mean: 22.4 — Page 5, Table 1 — «Age (Years) M±SD= 22.4±3.5»
- age_sd: 3.5 — Page 5, Table 1 — «Age (Years) M±SD= 22.4±3.5»
- age_min: NR (inclusion criterion: aged 18 or older; lowest category ≤ 19) — Page 3, Inclusion criteria; Page 5, Table 1 — «To be currently enrolled in studies, aged 18 or older»
- age_max: NR — Page 5, Table 1 — «23 + 157 41.3»
- pct_female: 41.3 — Page 5, Table 1 — «Sex Male 223 58.7 Female 157 41.3»
- mode: paper — Page 4, Data Collection — «Paper questionnaires were distributed to students in classrooms and campus gardens»
- attention_checks: yes — Page 4, Data Collection — «the completed questionnaires were examined, and those with missing information or that showed a blatant random pattern were eliminated.»
- pub_status: journal — Page 1, header — «International Journal of Body, Mind and Culture, 13(7), Article e2026-1372»
- language: English — Full text — «Self-Reported Reliance on Artificial Intelligence Applications and Academic Stress among University Students: A Cross-Sectional Study»
- funding_coi: Personal funding, no external financial support; authors declare no conflict of interest — Page 9, Declaration of Interest; Funding — «This research was carried out independently, with personal funding, and without financial support from any governmental or private institution or organization.»
- notes: Single university, convenience sample; participants who said they had psychological or mental illness were excluded (self-report). The Arabic translation of the DAI scale was not validated (the authors say its cultural adaptation 'remain[s] untested'). Number of questionnaires excluded for missing data or random patterns not reported.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability convenience sample from one university — Page 3, Sample and Sampling — «using non-probability convenience sampling»
2. отклик: **unclear** — No response rate or number of excluded/refused questionnaires reported — Page 4, Data Collection — «The questionnaire was distributed directly by the researcher to students who wished to participate.»
3. валидная шкала зависимости от ИИ: **yes** — DAI scale from Morales-García et al. (2024), a published development and validation study (Arabic translation itself not validated) — Page 3-4, Instruments — «Dependence on Artificial Intelligence Scale (DIA): Adapted from Morales-García et al. (2024), this is a well-developed scale with high reliability»
4. надёжность шкалы ИИ в выборке: **unclear** — Alpha (.763) reported only for a separate pilot sample of 30 students not in the main sample; no reliability for the analysed sample — Page 4, Instruments — «a pilot study was conducted with a sample of thirty students who were not included in the main study sample... the AI dependency scale's was (α = 0.763)»
5. валидные шкалы коррелятов: **yes** — Academic stress measured with published Academic Stress Inventory (Lin & Chen, 2009) — Page 3, Instruments — «Academic Stress Inventory Scale: This scale, developed by Lin & Chen (2009), measures academic stress among university students.»
6. качество данных: **yes** — Stated rule for removing questionnaires with missing data or blatant random response patterns — Page 4, Data Collection — «those with missing information or that showed a blatant random pattern were eliminated.»

Правки:
- 

Проверено: да

---

## ST207 · Suh 2026 · arXiv

Основной отчёт R7903: [текст](../../fulltext/text/R7903.txt) · [PDF](../../fulltext/pdf/R7903.pdf) — «Early Signals of Problematic AI Use: The Longitudinal Roles of Motivation and Emotional Engagement» — [DOI](https://doi.org/10.48550/arxiv.2611.10406)
Не выписано ИИ: No separate samples were excluded; there is one cohort (n=114). The 35 non-completers from the original 149 were not extracted because they have no problematic-AI-use data. The two experimental arms (AU n=69, BU n=45) are pooled in the report and were not extracted as separate samples. The AI dependence measure (T0, T1, T2; listed as DAI in the job but cited as Huang et al. [20]) has no zero-order correlations with any dictionary correlate, so no effects were extracted for it.
Лонгитюд (для описания): This is a panel with three occasions: T0 (June 2024), T1 (August 2024) and T2 (August 2025). Problematic AI use (adapted PCUS) was measured only at T2, so no cross-lagged paths between AI dependence and a dictionary correlate are reported. The longitudinal analyses regress T2 problematic AI use on AI-use motivation from T0 or T1 (out of scope), controlling for age, education and T0 mental-health status. T0 loneliness and T0 impulsivity were entered as predictors in a joint model of T2 problematic use and were not significant: loneliness β=.010, 95% CI [−.129, .148]; impulsivity β=.050, 95% CI [−.085, .185] (Table A12). Their lagged zero-order correlations with T2 problematic use were .03 and .06 (Table 3). Loneliness at T2 correlated .29 with concurrent problematic use and kept its association after adjusting for covariates (β=.33). Mean AI dependence (5–20 sum) rose from T0 to T2 (6.01…
Расхождения в тексте: 1. Concurrent T2 loneliness: the correlation with problematic use (r=.29) appears only in the text (Section 4.1). Table 3 lists only T0 loneliness (r=.03), so there is no conflict. 2. Loneliness reliability: Table 1 shows no reliability ("—") for loneliness, and no reliability is reported for impulsivity. 3. AI dependence source: the job lists the AI dependence measure as DAI (Morales-García et al., 2024), but Table A1 cites Huang et al. [20] as its source. The reviewer should verify which instrument it is. 4. PCUS item count is internally consistent: the text describes 10 items (9 of the original 11 plus 1 added item). 5. Figure-only values: the AI dependence facets in Fig. A1 (loss of control, withdrawal, jeopardization, over-reliance, excessive usage) are shown only as within-person change dz values in a figure. They are not correlations and were not extracted.
Заметка ИИ: Only two eligible correlates were extracted. Mental-health condition (a single item), social connectedness, age, AI-use motivation, use purpose and usage frequency fall outside the construct dictionary or were measured with ad hoc items. "Wave" coding: the T2 loneliness correlation is coded as wave "3" because problematic AI use exists only at T2. The reviewer should decide whether to treat it as this sample's cross-sectional estimate.

### ST207-1 · US Prolific follow-up cohort of the Chandra et al. 2024 AI experiment (USA, n=114)
Отчёты: R7903 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PCUS · total (T1) | **loneliness** · Loneliness (three-item; Hughes et al., 2004) at T2 | pearson | **.29** | **114** | 3 | Page 11, Section 4.1 | «We also found that problematic AI use was correlated with concurrent loneliness at T2 (r=.29. p=.002)» |
| E2 | PCUS · total (T1) | **impulsivity** · Impulsive Behavior Short Scale-8 (I-8), T0 | pearson | **.06** | **114** | lagged: T0-T2 | Page 12, Table 3 (lower panel, column 1) | «Impulsivity (T0) / .06 / .24 / .25 / −.00» |

- E1: α ИИ .87, α коррелята NR; заметка: Same-occasion correlation at T2, the third occasion (T0, T1, T2) and the only one at which problematic AI use was measured, so it is the only same-occasion estimate for this exposure. The value is reported in the text only. Table 3 gives the lagged correlation with T0 loneliness (.03), which was no…
- E2: α ИИ .87, α коррелята NR; заметка: Impulsivity was measured only at T0 and problematic AI use only at T2, so no same-occasion correlation exists. The matrix gives two decimals only.

**⚠ Проверка скриптом (обратите внимание):**
- E1: поздняя волна: в основной анализ не идёт, только в описание
- E2: корреляция между разными замерами (lagged): идёт в анализ, только если нет корреляции одного замера
- в независимом проходе были ещё числа: 0.03, 0.43 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 114** — Page 9, Table 2; Page 12, Table 3 — «Participant characteristics from the one-year follow-up study (N=114).»
- **population: general_adults** — Page 8, Section 3.3; Table 2 — «The sample skewed toward ages 26–45 (64.9%) and was predominantly White (73.7%).»
- **sampling: quota or online panel** — Page 8, Section 3.3 — «The 2024 study cohort was recruited from the U.S. Prolific panel based on a stratified sampling to balance gender identity, existence of any mental health condition, and prior AI usage tendency.»
- **ai_system: general_chatbot** — Page 21, Table A2; Appendix A.2 — «I constantly have thoughts related to AI conversational agents lingering in my mind. ... across 13 platforms: Microsoft Copilot, Google Gemini, ChatGPT, Pi AI, Perplexity, Claude, Deepseek, Snapchat AI, Grok, Replika, Character.AI, Meta AI»

**Остальные поля:**
- country: USA — Page 8, Section 3.3 — «The 2024 study cohort was recruited from the U.S. Prolific panel based on a stratified sampling»
- data_years: 2024-2025 — Page 5-6, Section 3.1.2 — «Time 0 (T0; June, 2024) is the pre-experiment screening and intake. Time 1 (T1; August, 2024) ... Time 2 (T2; August, 2025) is the one-year follow-up»
- design: panel — Page 5, Section 3.1.2 — «The full study, therefore, spans three measurement waves in approximately a 14-month period.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Page 8, Section 3.2.5 — «Age was collected as six age buckets (e.g., 18-25, 26-35, 56-65, 66+) and treated as continuous ordinal.»
- age_sd: NR — Page 8, Section 3.2.5 — «Age was collected as six age buckets (e.g., 18-25, 26-35, 56-65, 66+)»
- age_min: NR (lowest age bucket 18–25) — Page 9, Table 2 — «18–25 | 3 (2.6%)»
- age_max: NR (highest age bucket 66+) — Page 9, Table 2 — «66+ | 4 (3.5%)»
- pct_female: 52.6 — Page 9, Table 2 — «Female | 60 (52.6%)»
- mode: online — Page 5, Section 3.1.2 — «The follow-up was a single online Qualtrics survey administered to the [9] study participants who consented to be recontacted.»
- attention_checks: yes — Page 20, Appendix A.2; Page 21, Table A3 — «Attention-check items are shown where they were embedded and are excluded from all composites.»
- pub_status: preprint — Page 1 — «arXiv:2611.10406v1 [cs.HC] 7 Nov 2026»
- language: English — Page 1 — «Early Signals of Problematic AI Use: The Longitudinal Roles of Motivation and Emotional Engagement»
- funding_coi: NR (no funding or conflict-of-interest statement in the text) — NR — «NR»
- notes: One-year follow-up of the Chandra et al. 2024 five-week experiment; the AU and BU arms are pooled. Problematic AI use items refer to 'AI conversational agents' in general. The platform list includes companion apps (Replika, Character.AI), so 'mixed' is a possible alternative code for ai_system. The adapted PCUS has 10 items on a 5-point scale and is mean-scored. No individual-level age mean is available (age collected in buckets).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Participants were recruited from the Prolific online panel (stratified, not probability-based) — Page 8, Section 3.3 — «The 2024 study cohort was recruited from the U.S. Prolific panel based on a stratified sampling»
2. отклик: **yes** — Follow-up retention was 76.5%, and completers were compared with non-completers. The response rate of the original Prolific recruitment is not reported. — Page 8, Section 3.3 — «Of the 149 eligible participants, 114 completed the same one-year follow-up survey (76.5% retention). ... we compared 114 completers with the 35 non-completers…»
3. валидная шкала зависимости от ИИ: **yes** — Adapted from the published Problematic ChatGPT Use Scale (Yu et al., 2024). Modifications: 9 of 11 items kept, 1 item added, 5-point scale, mean score. — Page 6, Section 3.2.1 — «Problematic AI use (T2 only) was measured with 10 items adapted from Yu et al.'s Problematic ChatGPT Use Scale [52], rated on a 5-point agreement scale and ave…»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = .87 in this sample — Page 7, Table 1; Page 12, Table 3 — «Problematic AI use | T2 | 10 | 1–5 | .87 | 1.62 (0.68)»
5. валидные шкалы коррелятов: **yes** — Both correlates use published instruments: the three-item loneliness scale (Hughes et al., 2004) and the I-8 for impulsivity (Groskurth et al., 2022) — Page 20, Table A1 — «Loneliness (three-item) | T0, T2 | [21] | Yes; Trait impulsivity (I-8) | T0 | [17] | Yes»
6. качество данных: **yes** — Embedded attention-check items are reported, but no rule for excluding failed responses is stated — Page 20, Appendix A.2 — «Attention-check items are shown where they were embedded and are excluded from all composites.»

Правки:
- E1.wave = 1 # T2 is the first and only wave measuring PCUS (sole same-occasion estimate in cohort; keeps concurrent E1 in main analysis alongside lagged E2)
- + эффект: exposure_family=PCUS; exposure_part=total; exposure_alpha=.87; correlate_construct=escapism_motive; correlate_instrument=Motivation for AI Use scale (Huang et al., 2024), escape motivation subscale (T1); correlate_alpha=.94; direction_note=as named; stat_type=pearson; value=.43; ci_or_se=NR; n=114; wave=lagged: T1-T2; location=Page 12, Table 3; quote=2. Escape motivation (T1) 1.70 0.93 .94 .43; note=Escape motivation measured at T1 and PCUS measured at T2 (no T1 PCUS exists)
- # note: attention check embedded per Appendix A.2 p.20 (rob_6=yes retained though failure count unreported)

Проверено: да

---

## ST208 · Suriano 2026 · Technology Mind and Behavior

Основной отчёт R7915: [текст](../../fulltext/text/R7915.txt) · [PDF](../../fulltext/pdf/R7915.pdf) — «Emotional and cognitive factors in the relationship between autistic traits and emotional attachment to AI chatbots.» — [DOI](https://doi.org/10.1037/tmb0000182)
Расхождения в тексте: The correlations in the text match Table 2. For emotional attachment, the text gives r values only for autistic traits (.142), anthropomorphism (.237) and ToM (−.151). It does not mention the non-significant correlations with social anxiety (.039) and loneliness (.037), which come from Table 2 only. Table 2 does not state its n; I assumed 327. Some descriptives look odd: (1) an age SD of 7.34 is large for a range of 18–35; (2) anthropomorphism M = 9.86 (SD 10.80) is below the possible minimum of 5 for five items rated 1–7; (3) emotional attachment M = 22.50 (SD 12.40) is close to the floor of 12 for twelve items rated 1–7. The text says the AQ total ranges from 0 to 50 but describes 4-point Likert responses. For SIAS-6, the De Jong Gierveld scale and the AQ, the wording does not make clear whether the alphas come from this sample or from the literature. The SEM betas in Figure 1 and the…
Заметка ИИ: There is one sample, with two eligible effects: emotional attachment to ChatGPT (total score) with social anxiety (SIAS-6) and with loneliness (De Jong Gierveld). The AI-dependence measure is a 12-item adaptation of Thomson et al.'s brand Emotional Attachment Scale. No subscale correlations are reported.

### ST208-1 · Italian young adults (students and non-students), online survey, n=327
Отчёты: R7915 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7915_1 · total (T3) | **social_anxiety** · Social Interaction Anxiety Scale–Short Form-6 (SIAS-6) | pearson | **.039** | **327** | 1 | p.5, Table 2 | «6. Emotional attachment 22.50 (±12.40) .142* −.151* .039 .237** .037 —» |
| E2 | ADHOC_R7915_1 · total (T3) | **loneliness** · De Jong Gierveld Loneliness Scale—Short Version (6 items) | pearson | **.037** | **327** | 1 | p.5, Table 2 | «6. Emotional attachment 22.50 (±12.40) .142* −.151* .039 .237** .037 —» |

- E1: α ИИ .89, α коррелята .81 (sample unclear); заметка: Column 3 = social anxiety. Table 2 does not state its n; I assumed the full sample (327). The wording for alpha .81 ('has demonstrated') does not make clear whether it comes from this sample.
- E2: α ИИ .89, α коррелята .87 (sample unclear); заметка: Column 5 = loneliness. Table 2 does not state its n; I assumed 327. The wording for alpha .87 ('The instrument has demonstrated') does not make clear whether it comes from this sample.

**Ключевые поля выборки:**
- **n_analysed: 327** — p.3, Participants; Table 1 — «The sample consisted of 327 participants (139 men, 186 women, and two nonbinary)»
- **population: general_adults** — p.3, Participants; Table 1 — «Approximately, 70% of the participants were students, while the remainder were either employed or unemployed individuals.»
- **sampling: convenience** — p.3, Participants — «The questionnaire was distributed through personal contacts (e.g., WhatsApp) and social media platforms (e.g., Facebook, Instagram, and Telegram).»
- **ai_system: general_chatbot** — p.5, Emotional Attachment to the Chatbot — «adapted to the context by replacing references to the "brand/product" with "ChatGPT."»

**Остальные поля:**
- country: ITA — p.3, Participants — «This dissemination strategy enabled the collection of data from participants residing in different geographical regions of Italy»
- data_years: NR — NA — «NR»
- design: cross-sectional — p.7, Strengths, Limitations — «Another limitation concerns the cross-sectional and correlational nature of the study»
- clinical_group: NA — NA — «NA»
- age_mean: 23.77 — p.3, Participants — «aged between 18 and 35 years (M = 23.77; SD = 7.34)»
- age_sd: 7.34 — p.3, Participants — «aged between 18 and 35 years (M = 23.77; SD = 7.34)»
- age_min: 18 — p.3, Participants — «aged between 18 and 35 years»
- age_max: 35 — p.3, Participants — «aged between 18 and 35 years»
- pct_female: 56.88 — p.4, Table 1 — «Women 186 56.88»
- mode: online — p.3, Procedure — «The questionnaire was developed using the Google Forms web platform and subsequently distributed online.»
- attention_checks: NR — NA — «NR»
- pub_status: journal — p.1, header — «Technology, Mind, and Behavior © 2026 The Author(s) 2026, Vol. 7, No. 1, 32–42»
- language: English — p.1 — «Emotional and Cognitive Factors in the Relationship Between Autistic Traits and Emotional Attachment to AI Chatbots»
- funding_coi: No funding; authors declare no conflicts of interest — p.1, footnote — «Funding: No funding was received for conducting this study. Disclosures: The authors declare no conflicts of interest.»
- notes: Not preregistered. Recruitment was partly within online groups of ChatGPT users. Mean daily ChatGPT use was 1.57 h (SD 1.05). The emotional attachment subscales (affection, connection, passion) are not reported separately; only the total score is correlated. The other variables (autistic traits on the AQ, ToM on the Reading the Mind in the Eyes Test, chatbot anthropomorphism) are not dictionary constructs and were not extracted.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Convenience sample recruited through personal contacts and social media — p.3, Participants — «The questionnaire was distributed through personal contacts (e.g., WhatsApp) and social media platforms (e.g., Facebook, Instagram, and Telegram).»
2. отклик: **unclear** — No response rate reported (open online link) — p.4, Procedure — «Participants accessed the questionnaire through a digital link and completed it anonymously.»
3. валидная шкала зависимости от ИИ: **no** — Items adapted from a brand attachment scale (Thomson et al., 2005) by replacing 'brand/product' with 'ChatGPT'. The adapted version has no validation study, and the report gives only alpha. The reviewer may prefer 'uncl… — p.5, Emotional Attachment to the Chatbot — «measured using 12 items adapted from the Emotional Attachment Scale (Thomson et al., 2005), originally developed to assess emotional bonding and brand loyalty.»
4. надёжность шкалы ИИ в выборке: **yes** — Alpha of .89 reported for the adapted scale — p.5, Emotional Attachment to the Chatbot — «The adapted scale demonstrated good internal consistency, with Cronbach's α = .89.»
5. валидные шкалы коррелятов: **yes** — Both extracted correlates use published instruments (SIAS-6; De Jong Gierveld 6-item short scale) — p.4, Measures — «The Social Interaction Anxiety Scale–Short Form-6 (Peters et al., 2012)... The De Jong Gierveld Loneliness Scale—Short Version (De Jong-Gierveld & van Tilburg,…»
6. качество данных: **unclear** — No attention checks or screening for invalid responses reported — p.3-4, Procedure — «Participants accessed the questionnaire through a digital link and completed it anonymously.»

Правки:
- E1.correlate_alpha = NR # p.4 phrasing ("has demonstrated... alpha = .81") likely cites literature reliability rather than sample reliability
- E2.correlate_alpha = NR # p.4 phrasing ("has demonstrated... alpha = .87") likely cites literature reliability rather than sample reliability

Проверено: да

---

## ST209 · Sözen 2026 · Journal of Intelligence

Основной отчёт R7922: [текст](../../fulltext/text/R7922.txt) · [PDF](../../fulltext/pdf/R7922.pdf) — «Dependence on Generative AI for Intellectual Work in Higher Education: Serial Indirect Associations Between Academic Anxiety and Problematic Use Through Academ…» — [DOI](https://doi.org/10.3390/jintelligence14120342)
Не выписано ИИ: No sample was excluded; both samples are extracted. Some variables were not extracted: academic burnout (the ABS exhaustion, cynicism and inefficacy subscales) has no key in the construct dictionary, and depression explicitly excludes burnout. The GAIDS–PGAIUS correlation (0.60/0.60) was left out because both scales are AI-dependence exposures. Daily GAI use duration, gender and age are not correlates in the dictionary.
Расхождения в тексте: 1. Table 3 means and SDs are garbled, probably during extraction: the means read "10.98, 20.15" while the text says PGAIU means are 1.98 and 2.15, and SDs such as "10.08" should likely be 1.08. The correlations appear unaffected. 2. The text says dependency correlated with the academic maladjustment variables at "r = 0.22–0.53". In Table 3 the lowest such value is 0.25 (exhaustion, Turkish sample); 0.22 is the correlation with daily GAI use. 3. Latent (Fornell–Larcker) correlations are in Supplementary Table S4, which was not provided. The text gives latent r only for anxiety–burnout (0.54 Turkish; 0.84 English) and GAIDS–PGAIUS (0.72/0.68; item-level 0.70/0.68). Latent correlations of AAS with GAIDS or PGAIUS may exist in S4 and should be checked by the reviewer. 4. Reliabilities are reported as Turkish/English pairs, and the order is confirmed by the GAIDS AVE note. α was extracted; ω…
Заметка ИИ: Academic anxiety (AAS) was mapped to academic_stress because the dictionary routes test/academic anxiety there instead of to anxiety. The reviewer should confirm this mapping. PGAIUS maps to the PUCAI family and GAIDS to the DAI family, following the job's instrument list.

### ST209-1 · Turkish-speaking university students, public university in western Türkiye (TUR), n=271
Отчёты: R7922 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PUCAI · total (T1) | **academic_stress** · Academic Anxiety Scale (AAS, 6 items; Liu et al., 2026, ada… | pearson | **0.28** | **271** | 1 | Table 3, p. 14 | «Academic anxiety / 0.28 ***, 0.41 *** / 0.33 ***, 0.48 *** / 0.39 ***, 0.65 ***» |
| E2 | DAI · total (T4) | **academic_stress** · Academic Anxiety Scale (AAS, 6 items; Liu et al., 2026, ada… | pearson | **0.33** | **271** | 1 | Table 3, p. 14 | «Academic anxiety / 0.28 ***, 0.41 *** / 0.33 ***, 0.48 *** / 0.39 ***, 0.65 ***» |

- E1: α ИИ 0.85, α коррелята 0.83; заметка: Value left of the comma = Turkish-speaking sample. Exposure scored as PGAIUS. Academic anxiety coded as academic_stress (dictionary: test/academic anxiety).
- E2: α ИИ 0.82, α коррелята 0.83; заметка: Value left of the comma = Turkish-speaking sample. Exposure = GAIDS (perceived academic GAI dependency). AAS and GAIDS come from the same source study (Liu et al., 2026), which may inflate the association (p. 24).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.41, 0.48 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 271** — Section 2.1, p. 7; Table 2 — «The final Turkish sample consisted of 271 participants.»
- **population: university_students** — Section 2.1, p. 7 — «The Turkish sample consisted of 271 university students»
- **sampling: convenience** — Section 2.1, p. 7 — «In the Turkish sample, paper-based questionnaires were distributed in person at the beginning of regular class sessions.»
- **ai_system: general_chatbot** — Section 2.2, p. 9 — «In adapting the items for the PGAIUS, references to conversational AI were replaced with GAI. An example item is "I tried to cut down on the use of gen AI without success."»

**Остальные поля:**
- country: TUR — Section 2.1, p. 7 — «The Turkish sample consisted of 271 university students ... enrolled at a public university in western Türkiye.»
- data_years: NR — NA — «NR»
- design: cross-sectional — Abstract, p. 1 — «This cross-sectional study therefore examined whether academic anxiety was associated with problematic GAI use»
- clinical_group: NA — NA — «NA»
- age_mean: 20.97 — Section 2.1, p. 7 — «age range = 18–28 years, M = 20.97, SD = 1.39; two participants did not report their age»
- age_sd: 1.39 — Section 2.1, p. 7 — «age range = 18–28 years, M = 20.97, SD = 1.39»
- age_min: 18 — Section 2.1, p. 7 — «age range = 18–28 years»
- age_max: 28 — Section 2.1, p. 7 — «age range = 18–28 years»
- pct_female: 86.0 — Section 2.1, p. 7; Table 1 — «271 university students (86.0% women»
- mode: paper — Section 2.1, p. 7 — «paper-based questionnaires were distributed in person at the beginning of regular class sessions.»
- attention_checks: yes — Section 2.1, p. 7; Limitations, p. 24 — «Following data screening, 12 questionnaires were excluded because more than 20% of their responses were missing.»
- pub_status: journal — Page 1 — «J. Intell. 2026, 14, 342 https://doi.org/10.3390/jintelligence14120342»
- language: English (questionnaires administered in Turkish) — Section 2.2, p. 9 — «all scale items were translated into Turkish following established translation and cross-cultural adaptation procedures (Beaton et al., 2000).»
- funding_coi: No specific funding; authors declare no conflicts of interest — Funding / Conflicts of Interest, pp. 25-26 — «This research received no specific grant from any funding agency ... The authors declare no conflicts of interest.»
- notes: Exclusion rule was for >20% missing responses; no attention-check items were used. Careless responders (long string >=15 identical responses, n=8) were excluded only in a sensitivity SEM (Table 4/S9); Table 3 correlations use the full n=271. Seven missing item responses were mean-imputed. Academic anxiety (AAS) is coded academic_stress per the dictionary (academic/test anxiety). Burnout subscales (exhaustion, cynicism, inefficacy) are not extracted because no dictionary key fits.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Classroom convenience sample at one public university — Section 2.1, p. 7 — «paper-based questionnaires were distributed in person at the beginning of regular class sessions.»
2. отклик: **unclear** — No response rate among invited students is reported; 271 of the 283 who accessed the study were retained (completeness screening, not a response rate) — Section 2.1, p. 7 — «A total of 283 participants initially accessed the study. Following data screening, 12 questionnaires were excluded»
3. валидная шкала зависимости от ИИ: **yes** — PGAIUS was adapted from the published PUCAI and GAIDS from published scales; the report gives its own CFA, reliability and invariance evidence — Section 2.2, p. 9 — «All measurement instruments used in this study were adapted from previously validated scales ... the factor structure and reliability of each instrument were e…»
4. надёжность шкалы ИИ в выборке: **yes** — PGAIUS α = 0.85 and GAIDS α = 0.82 in the Turkish sample (first value) — Section 2.2, p. 9 — «(ω = 0.85/0.88, α = 0.85/0.88 ...) ... The GAIDS showed satisfactory reliability in both samples ... (ω = 0.83/0.92, α = 0.82/0.92»
5. валидные шкалы коррелятов: **yes** — The extracted correlate (academic anxiety) was measured with the AAS, adapted from the published Cassady Academic Anxiety Scale — Section 2.2, p. 10 — «the six-item AAS reported by Liu et al. (2026), which was adapted from the Academic Anxiety Scale developed by Cassady and colleagues (Finch et al., 2024)»
6. качество данных: **yes** — There was a stated exclusion rule for invalid (>20% missing) questionnaires. No attention checks were used, and long-string screening was applied only in a sensitivity analysis. — Section 2.1, p. 7; Limitations, p. 24 — «12 questionnaires were excluded because more than 20% of their responses were missing.»

Правки:
- rob_6 = unclear # only >20% missing-data exclusion applied to main Table 3 dataset; long-string screen used solely in sensitivity SEM
- attention_checks = NR # no attention checks or main-sample careless-responding exclusions (long-string N=8 was sensitivity-only)

Проверено: да

### ST209-2 · English-speaking university students recruited via Prolific (USA/CAN/GBR/other), n=207
Отчёты: R7922 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | PUCAI · total (T1) | **academic_stress** · Academic Anxiety Scale (AAS, 6 items; Liu et al., 2026, ada… | pearson | **0.41** | **207** | 1 | Table 3, p. 14 | «Academic anxiety / 0.28 ***, 0.41 *** / 0.33 ***, 0.48 *** / 0.39 ***, 0.65 ***» |
| E2 | DAI · total (T4) | **academic_stress** · Academic Anxiety Scale (AAS, 6 items; Liu et al., 2026, ada… | pearson | **0.48** | **207** | 1 | Table 3, p. 14 | «Academic anxiety / 0.28 ***, 0.41 *** / 0.33 ***, 0.48 *** / 0.39 ***, 0.65 ***» |

- E1: α ИИ 0.88, α коррелята 0.86; заметка: Value right of the comma = English-speaking sample. Exposure scored as PGAIUS. Academic anxiety coded as academic_stress.
- E2: α ИИ 0.92, α коррелята 0.86; заметка: Value right of the comma = English-speaking sample. Exposure = GAIDS. AAS and GAIDS come from the same source study (Liu et al., 2026).

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: 0.28, 0.33 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 207** — Section 2.1, p. 8; Table 2 — «the final sample consisted of 207 participants with complete survey responses.»
- **population: university_students** — Section 2.1, p. 7 — «The English-speaking sample consisted of 207 university students»
- **sampling: quota or online panel** — Section 2.1, p. 8 — «participants were recruited through Prolific using prescreening criteria requiring participants to be currently enrolled students»
- **ai_system: general_chatbot** — Section 2.1, p. 8; Section 2.2, p. 9 — «informed that the study focused on high levels of GAI use and that participation was intended for individuals who considered themselves regular GAI users.»

**Остальные поля:**
- country: MULTI: USA, CAN, GBR, other (16.4%) — Section 2.1, p. 7; Table 1 — «mainly from the United States (39.6%), Canada (23.7%), and the United Kingdom (20.3%)»
- data_years: NR — NA — «NR»
- design: cross-sectional — Abstract, p. 1 — «This cross-sectional study therefore examined whether academic anxiety was associated with problematic GAI use»
- clinical_group: NA — NA — «NA»
- age_mean: 28.65 — Section 2.1, p. 7 — «(55.1% women; age range = 18–76 years, M = 28.65, SD = 9.65) recruited via Prolific.»
- age_sd: 9.65 — Section 2.1, p. 7 — «M = 28.65, SD = 9.65»
- age_min: 18 — Section 2.1, p. 7 — «age range = 18–76 years»
- age_max: 76 — Section 2.1, p. 7 — «age range = 18–76 years»
- pct_female: 55.1 — Section 2.1, p. 7; Table 1 — «207 university students (55.1% women»
- mode: online — Section 2.1, p. 8 — «Because the survey was administered through an external Google Form link»
- attention_checks: no — Section 2.1, p. 8 — «No formal attention-check item or speed-based exclusion criterion was used in the English-speaking sample.»
- pub_status: journal — Page 1 — «J. Intell. 2026, 14, 342 https://doi.org/10.3390/jintelligence14120342»
- language: English — Section 2.1, p. 8 — «prescreening criteria requiring participants to be currently enrolled students and to report English as their first language.»
- funding_coi: No specific funding; authors declare no conflicts of interest — Funding / Conflicts of Interest, pp. 25-26 — «This research received no specific grant from any funding agency ... The authors declare no conflicts of interest.»
- notes: Recruitment framing targeted regular/heavy GAI users. A long-string careless-responding index (n=8 flagged) was applied only in a sensitivity SEM; Table 3 correlations use the full n=207. Academic anxiety (AAS) is coded academic_stress. Burnout subscales are not extracted (no dictionary key).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Prolific online panel recruitment — Section 2.1, p. 8 — «participants were recruited through Prolific using prescreening criteria»
2. отклик: **unclear** — Opt-in panel with no invitation response rate. 207 of the 248 who accessed the study completed it (~83%), but this is a completion rate. — Section 2.1, p. 8 — «A total of 248 participants initially accessed the study. Of these, 22 returned the study and 3 timed out on Prolific.»
3. валидная шкала зависимости от ИИ: **yes** — PGAIUS was adapted from the published PUCAI and GAIDS from published scales; the report gives its own CFA, reliability and invariance evidence — Section 2.2, p. 9 — «All measurement instruments used in this study were adapted from previously validated scales»
4. надёжность шкалы ИИ в выборке: **yes** — PGAIUS α = 0.88 and GAIDS α = 0.92 in the English-speaking sample (second value) — Section 2.2, p. 9 — «(ω = 0.85/0.88, α = 0.85/0.88 ...) ... (ω = 0.83/0.92, α = 0.82/0.92»
5. валидные шкалы коррелятов: **yes** — Academic anxiety was measured with the AAS, adapted from the published Cassady Academic Anxiety Scale — Section 2.2, p. 10 — «adapted from the Academic Anxiety Scale developed by Cassady and colleagues (Finch et al., 2024)»
6. качество данных: **no** — The report states there were no attention checks or speed-based exclusions. Long-string screening was retrospective and used only in a sensitivity analysis, not for the correlation table. — Section 2.1, p. 8; Limitations, p. 24 — «No formal attention-check item or speed-based exclusion criterion was used in the English-speaking sample.»

Правки:
- 

Проверено: да

---

## ST210 · Tan 2026 · Frontiers in psychology

Основной отчёт R7929: [текст](../../fulltext/text/R7929.txt) — «AI dependence and academic engagement among Chinese university students: a three-wave longitudinal conditional process study of self-efficacy and physical acti…» — [DOI](https://doi.org/10.3389/fpsyg.2026.1870626)
Лонгитюд (для описания): AI dependence was measured only at T1, so no cross-lagged model with reciprocal paths was estimated. Lagged zero-order Pearson correlations (Table 8): T1 AI dependence with T2 self-efficacy r = −0.259; T1 AI dependence with T3 academic engagement r = −0.151 (engagement is not a dictionary construct). Adjusted path in PROCESS Model 7 (controls: T1 self-efficacy, T1 engagement, physical activity, demographics and AI-use frequency/duration): T1 AI dependence → T2 self-efficacy β = −0.137 (SE 0.027, p < .001). In the unmoderated specification, β = −0.143. Physical activity moderated this path (interaction β = 0.073, ΔR2 = 0.005). Simple slopes: −0.210 at low, −0.137 at mean and −0.063 at high activity. T2 self-efficacy → T3 engagement β = 0.114. Index of moderated mediation = 0.0084, 95% CI [0.002, 0.017]. Latent autoregressive SEM: T1 AI dependence → T2 self-efficacy β = −0.150, 95% CI [−0…
Расхождения в тексте: No disagreements between text and tables were found. Table 1, Table 5 and the text agree on descriptives (AI dependence M = 2.92, SD = 0.71) and alphas (0.933, 0.946, 0.823). The text reports simple slopes and a CFA, but not the latent factor correlations between DAI and self-efficacy, so no latent correlations could be extracted. Figures 2 and 3 show predicted values and conditional effects; no correlations are shown only in figures.
Заметка ИИ: I extracted one effect: DAI total × MSLQ self-efficacy at T1. Academic engagement (UWES-S) and physical activity (PARS-3) are not in the construct dictionary, so I left them out. AI-use frequency and duration are exposure covariates, not correlates. The sampling method is not stated, so sampling is coded NR and rob_1 is rated unclear. Funding and conflicts of interest are not in the supplied text.

### ST210-1 · Chinese university students, three-wave panel, CHN, n=1,068
Отчёты: R7929 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · MSLQ self-efficacy for learning and performance subscale (T… | pearson | **-0.170** | **1068** | 1 | Table 8 | «8. ASE T1 / −0.014 / 0.022 / −0.010 / −0.101*** / −0.111*** / −0.170*** / 0.177*** / 1» |

- E1: α ИИ 0.933, α коррелята 0.946; заметка: Column 6 = T1 AI dependence. Same-occasion (T1) correlation. A lagged T1 AI dependence–T2 self-efficacy correlation (−0.259) is also reported but not extracted because a same-occasion value exists; see longitudinal_note.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.26 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 1068** — Results, Sample characteristics; Table 4 — «the final quality-screened, three-wave matched sample comprised 1,068 students»
- **population: university_students** — Table 4 — «Grade: Freshman | 204 | 19.1 ... Grade: Master student or above | 102 | 9.6»
- **sampling: NR** — Materials and methods, Study design and participants — «university students recruited from universities in two cities in central China and one university in Northeast China»
- **ai_system: general_chatbot** — Abstract; Table 4 — «Generative artificial intelligence (AI) can support university learning ... Used generative AI in the past month | 1,032 | 96.6»

**Остальные поля:**
- country: CHN — Materials and methods, Study design and participants — «recruited from universities in two cities in central China and one university in Northeast China»
- data_years: 2026 — Materials and methods, Study design and participants — «Data were collected across three waves in 2026 at approximately monthly intervals within a single academic period.»
- design: panel — Materials and methods, Study design and participants — «This study used a three-wave longitudinal survey design among university students»
- clinical_group: NA — NA — «NA»
- age_mean: 20.88 — Results, Sample characteristics; Table 4 — «mean age = 20.88 years, SD = 1.95»
- age_sd: 1.95 — Results, Sample characteristics — «mean age = 20.88 years, SD = 1.95»
- age_min: NR — NA — «NR»
- age_max: NR — NA — «NR»
- pct_female: 50.9 — Table 4 — «Sex: female | 544 | 50.9»
- mode: NR — Materials and methods, Study design and participants — «completed the baseline questionnaire in less than 180 s»
- attention_checks: yes — Materials and methods, Study design and participants — «Prespecified quality screening excluded respondents who did not provide consent, failed the instructed-response attention check, completed the baseline questio…»
- pub_status: journal — Header — «Year: 2026; venue: Frontiers in psychology»
- language: English — Full text — «AI dependence and academic engagement among Chinese university students»
- funding_coi: NR — NA — «NR»
- notes: Three-wave panel (T1 baseline, T2 week 4, T3 week 8). AI dependence (adapted DAI-5) measured only at T1. Only eligible correlate is self-efficacy for learning and performance (MSLQ subscale) at T1/T2; academic engagement and physical activity are not dictionary constructs. Sampling method not explicitly described (likely convenience but not stated). Funding/COI sections not included in the supplied text.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — Recruitment from three universities is described, but the sampling method (convenience vs probability) is not stated; no probability sampling described. — Materials and methods, Study design and participants — «university students recruited from universities in two cities in central China and one university in Northeast China»
2. отклик: **yes** — Initial response rate not reported, but completers (n=1,068) were compared with eligible non-completers (n=694) on baseline variables, with small differences; retention 60.6% of eligible T1 cohort. — Table 1; Results, Sample characteristics — «694 (39.4%) of those eligible respondents did not enter the complete-case analysis. Baseline univariate differences between final completers and other eligible…»
3. валидная шкала зависимости от ИИ: **yes** — DAI-5 has a published development study (Morales-García et al., 2024); Chinese learning-context adaptation, with CFA reported in this study. — Measures, AI dependence — «five-item Dependence on Artificial Intelligence Scale (DAI-5) developed by Morales-García et al. (2024). ... The original study supported a one-factor structure»
4. надёжность шкалы ИИ в выборке: **yes** — Cronbach's alpha = 0.933 in this sample. — Measures, AI dependence; Table 5 — «internal consistency in the present sample was α = 0.933»
5. валидные шкалы коррелятов: **yes** — Self-efficacy measured with published MSLQ self-efficacy for learning and performance subscale. — Measures, Self-efficacy for learning and performance — «eight-item self-efficacy for learning and performance subscale of the Motivated Strategies for Learning Questionnaire (MSLQ) (Pintrich et al., 1991)»
6. качество данных: **yes** — Instructed-response attention check, response-time screening and logical-consistency rules applied. — Materials and methods, Study design and participants — «failed the instructed-response attention check, completed the baseline questionnaire in less than 180 s, had missing core variables, or gave logically inconsis…»

Правки:
- 

Проверено: да

---

## ST211 · Tomimbang 2026 · International Journal of Research and Innovation in Social Science

Основной отчёт R7953: [текст](../../fulltext/text/R7953.txt) · [PDF](../../fulltext/pdf/R7953.pdf) — «Social Media and AI Dependence as Correlates of Mathematics Anxiety among Students» — [DOI](https://doi.org/10.47772/ijriss.2026.101200047)
Не выписано ИИ: Pilot sample (n = 79, Banisilan National High School): recruited only to test instrument reliability. It reports alphas only, with no correlations, so it was not extracted.
Расхождения в тексте: The AI-dependence correlations agree across the text, the abstract, the conclusions and Table 4 (total r = 0.23; emotional 0.23, functional 0.19, cognitive 0.18, loss of control 0.16). The Data Analysis section says Pearson's r was used, with Spearman 'considered when appropriate'. The Results state Pearson correlation analysis, so the rows are coded Pearson. Some printed p-values do not fit n = 345 with the two-decimal r values. For social media dependence, r = 0.12 is reported with p = .04 and r = 0.06 with p = .33; with n = 345 these p-values would be about .03 and .27. So the n analysed may be smaller than 345, or rounding explains the gap. The analytic n is never stated explicitly. The hypothesis labels are missing from the text (blank 'rejection of .'). The SMAS-SF subscale names in Table 4 (virtual tolerance, communication, problem, information) are not AI-dependence scores and w…
Заметка ИИ: I extracted one sample with 5 effects (the AIDep-22 total and 4 subscales, each correlated with AMAS math anxiety). The construct coding of math anxiety as academic_stress needs reviewer confirmation. No reliability is reported for the analysed sample; only pilot alphas are given. Age and sex distribution are not reported.

### ST211-1 · Grade 10 students, Valencia National High School, Bukidnon, Philippines (n = 345)
Отчёты: R7953 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | AIDEP22 · total (T4) | **academic_stress** · Abbreviated Math Anxiety Scale (AMAS), total | pearson | **0.23** | **345** | 1 | Page 7, Table 4 | «Artificial Intelligence Dependence / 0.23 / < 0.01 / Statistically significant» |
| E2 | AIDEP22 · Emotional dependence (5 items) (T1) | **academic_stress** · Abbreviated Math Anxiety Scale (AMAS), total | pearson | **0.23** | **345** | 1 | Page 7, Table 4 | «a. emotional dependence / 0.23 / <0.01 / Statistically significant» |
| E3 | AIDEP22 · Functional dependence (6 items) (T2) | **academic_stress** · Abbreviated Math Anxiety Scale (AMAS), total | pearson | **0.19** | **345** | 1 | Page 7, Table 4 | «b. functional dependence / 0.19 / 0.01 / Statistically significant» |
| E4 | AIDEP22 · Cognitive dependence (5 items) (T2) | **academic_stress** · Abbreviated Math Anxiety Scale (AMAS), total | pearson | **0.18** | **345** | 1 | Page 7, Table 4 | «c. cognitive dependence / 0.18 / 0.01 / Statistically significant» |
| E5 | AIDEP22 · Loss of control (6 items) (T1) | **academic_stress** · Abbreviated Math Anxiety Scale (AMAS), total | pearson | **0.16** | **345** | 1 | Page 7, Table 4 | «d. loss of control / 0.16 / 0.01 / Statistically significant» |

- E1: заметка: Math anxiety coded as academic_stress (domain-specific academic anxiety); reviewer to confirm. Only pilot alphas reported (AIDep-22 .951; AMAS .846; n = 79, other school). r is given to two decimals.
- E2: заметка: Math anxiety coded as academic_stress; reviewer to confirm. Only pilot alpha reported for AMAS (.846).
- E3: заметка: Math anxiety coded as academic_stress; reviewer to confirm.
- E4: заметка: Math anxiety coded as academic_stress; reviewer to confirm.
- E5: заметка: Math anxiety coded as academic_stress; reviewer to confirm.

**Ключевые поля выборки:**
- **n_analysed: 345** — Page 1, Abstract; Page 3 — «data were gathered from 345 Grade 10 learners selected via proportional stratified random sampling across 30 sections»
- **population: adolescents** — Page 3, Ethical Considerations — «Because the respondents were minors, written informed consent from parents or legal guardians and assent from the students were obtained»
- **sampling: probability** — Page 3, Respondents of the Study — «Stratified random sampling was employed, with each of the 30 sections serving as a stratum. Respondents were allocated proportionally according to section enrollment and randomly selected from the official class lists.»
- **ai_system: ai_unspecified** — Page 6–7; Page 5, Table 2 item 3 — «learners mostly treat AI tools as helpful study aids and stress relievers; Interacting with AI (e.g., via chat prompts) is a pleasant experience»

**Остальные поля:**
- country: PHL — Page 3, Research Design — «conducted at Valencia National High School in Valencia City, Bukidnon, Philippines, during School Year 2026–2027.»
- data_years: 2026 (School Year 2026–2027; exact months NR) — Page 3, Research Design — «during School Year 2026–2027»
- design: cross-sectional — Page 2–3, Research Design — «This study employed a quantitative descriptive-correlational research design.»
- clinical_group: NA — NA — «NA»
- age_mean: NR — NR — «NR»
- age_sd: NR — NR — «NR»
- age_min: NR — NR — «NR»
- age_max: NR — NR — «NR»
- pct_female: NR — NR — «NR»
- mode: NR — Page 3, Ethical Considerations — «assent from the students were obtained before administering the survey»
- attention_checks: NR — Page 3, Data Analysis — «The collected data were checked, encoded, and analyzed using the Statistical Package for the Social Sciences (SPSS).»
- pub_status: journal — Page 1, header — «INTERNATIONAL JOURNAL OF RESEARCH AND INNOVATION IN SOCIAL SCIENCE (IJRISS)»
- language: English — Full text — «Social Media and AI Dependence as Correlates of Mathematics Anxiety among Students»
- funding_coi: NR (no funding or conflict-of-interest statement) — Page 8, Acknowledgment — «The researcher would like to express sincere gratitude and appreciation to all individuals who have contributed»
- notes: Only correlate is mathematics anxiety (AMAS, 9 items). It is coded academic_stress because the dictionary puts test/academic anxiety there (anxiety excludes it); reviewer should confirm. Reliabilities reported only for a pilot sample (n = 79, another school): AIDep-22 alpha .951, AMAS alpha .846. AIDep-22 was developed for Chinese undergraduates; here it is used with Filipino Grade 10 students, with no report of adaptation or validation in this population. Social media dependence (SMAS-SF) is correlated only with math anxiety; no SMAS-AIDep correlation is reported.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **yes** — Proportional stratified random sample drawn from official class lists of a defined school population (N = 1,302) — Page 3, Respondents of the Study — «Respondents were allocated proportionally according to section enrollment and randomly selected from the official class lists.»
2. отклик: **unclear** — Response or participation rate not reported. Participation required parental consent and was voluntary, so non-response is possible. — Page 3, Ethical Considerations — «Participation in the study was strictly voluntary»
3. валидная шкала зависимости от ИИ: **yes** — AIDep-22 has a published development/validation study (Wu et al., 2026, Frontiers in Psychology), though in Chinese undergraduates, not adolescents — Page 3, Research Instruments; Page 9, Ref 19 — «Wu, H., Ni, H., Luo, W., & Wu, T. (2026). Development and validation of the AI dependence scale for Chinese undergraduates»
4. надёжность шкалы ИИ в выборке: **unclear** — Alpha (.951) reported only for a pilot sample of 79 at another school, not for the analysed sample — Page 3, Research Instruments — «pilot-tested among 79 participants at Banisilan National High School ... The 22-item Artificial Intelligence Dependency Scale (AIDep-22) yielded a Cronbach's a…»
5. валидные шкалы коррелятов: **yes** — Math anxiety measured with the published Abbreviated Math Anxiety Scale (Hopko et al., 2003) — Page 3; Page 9, Ref 8 — «the 9-item Abbreviated Mathematics Anxiety Scale (AMAS)»
6. качество данных: **unclear** — No attention checks or invalid-response rules reported; data were only 'checked, encoded' — Page 3, Data Analysis — «The collected data were checked, encoded, and analyzed using the Statistical Package for the Social Sciences (SPSS).»

Правки:
- 

Проверено: да

---

## ST212 · Valenzuela 2026 · INTERNATIONAL JOURNAL OF MULTIDISCIPLINARY RESEARCH AND ANALYSIS

Основной отчёт R7981: [текст](../../fulltext/text/R7981.txt) · [PDF](../../fulltext/pdf/R7981.pdf) — «AI Dependency and Academic Self-Efficacy Among Thai Senior High School Students: Towards A Proposed Guidance-Based Intervention Program» — [DOI](https://doi.org/10.47191/ijmra/v9-i12-13)
Расхождения в тексте: (1) The 15 dimension-level Spearman correlations are only partly reported. The text gives the range (ρ = −.12 to −.23) and two values: overreliance × self-regulated learning and effort regulation, ρ = −.23; impact on independent learning × capability to meet institutional demands, ρ = −.12. These involve AI-dependence subscales that are not in the job's family list (DAI total only), so they were not extracted. The correlations of the overall AI dependency score with the three self-efficacy dimensions are not given anywhere in the text. The tables appear to be missing from the extracted text, so the reviewer should check the PDF tables. (2) Sample size: 358 accumulated responses minus 7 incomplete gives 351, but the final n is 322. This is not explained. (3) Effect sizes for self-efficacy by AI-use frequency: the summary gives ε² = .04 to .06, but the results text gives .04–.05. (4) Inst…
Заметка ИИ: One sample and one eligible effect (overall AI dependency × overall academic self-efficacy). The report gives no reliability coefficients, funding statement or data-collection year. Tables are not present in the supplied text.

### ST212-1 · Bangpleeratbamrung School senior high students (M4–M6), Samut Prakan, Thailand, n=322
Отчёты: R7981 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | DAI · total (T4) | **self_efficacy** · Academic Self-Efficacy Scale (researcher-adapted), overall | pearson | **−.20** | **322** | 1 | Page 17, Summary of Findings 6; Page 1, Abstract | «Overall AI dependency and overall academic self-efficacy had a significant, weak negative relationship, r(320) = −.20, p < .001, supported by Spearman's coefficient, ρ(320) = −.17, p = .002.» |

- E1: заметка: The same pair is also reported as Spearman ρ = −.17 (p = .002). The authors used Pearson as the primary statistic for the overall scores. The correlation table is not reproduced in the text.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.23, -0.17, -0.12 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 322** — Page 6, Data Gathering Procedure; Page 17 — «The final dataset consisted of 322 responses from an accumulated responses of 358 with 7 incomplete ones.»
- **population: adolescents** — Page 7 — «with a mean age of 16.50 years (SD = 1.00). Fifteen-year-olds formed 19.88% of the group, while those aged 18 (f = 43, 13.35%) and 19 (f = 4, 1.24%) were the fewest.»
- **sampling: probability** — Page 1, Abstract; Page 4, Scope 1 — «a bilingual survey was administered to 322 students selected through proportional stratified random sampling»
- **ai_system: ai_unspecified** — Page 1, Abstract; Page 8 — «The rapid integration of generative artificial intelligence (AI) tools into students' academic routines ... relying on AI to write paragraphs, solve mathematics problems, or summarize readings»

**Остальные поля:**
- country: THA — Page 4, Scope and Limitation 1 — «Bangpleeratbamrung School, a government, bilingual secondary school in Samut Prakan, Thailand»
- data_years: NR — Page 6, Data Gathering Procedure — «Data collection was conducted over a one-month period.»
- design: cross-sectional — Page 5, Research Design — «favored a single-point, cross-sectional approach over a longitudinal design»
- clinical_group: NA — NA — «NA»
- age_mean: 16.50 — Page 7 — «with a mean age of 16.50 years (SD = 1.00)»
- age_sd: 1.00 — Page 7 — «with a mean age of 16.50 years (SD = 1.00)»
- age_min: 15 — Page 7 — «Fifteen-year-olds formed 19.88% of the group»
- age_max: 19 — Page 7 — «those aged 18 (f = 43, 13.35%) and 19 (f = 4, 1.24%) were the fewest»
- pct_female: 51.24 — Page 7 — «Female respondents made up a slight majority (f = 165, 51.24%), while male respondents accounted for 46.58% (f = 150), and seven students (2.17%) identified as…»
- mode: online — Page 6, Data Gathering Procedure — «The questionnaire was administered entirely through a Google Form.»
- attention_checks: NR — Page 6, Data Gathering Procedure — «Upon closing the data collection period, responses were checked for completeness, exported from Google Forms»
- pub_status: journal — Page 1, header — «INTERNATIONAL JOURNAL OF MULTIDISCIPLINARY RESEARCH AND ANALYSIS ... Volume 09 Issue 12 December 2026»
- language: English — Page 1 — «AI Dependency and Academic Self-Efficacy Among Thai Senior High School Students: Towards A Proposed Guidance-Based Intervention Program»
- funding_coi: NR — NA — «NR»
- notes: Single government bilingual school. Participation required written parental consent and student assent. The AI dependency scale is researcher-adapted with 3 dimensions; the job maps it to DAI. The lowest AI-use response option was '<1 hour/day', so non-users cannot be separated from light users. About 14.6% of respondents were aged 18–19 (all are senior high students).

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **unclear** — The report claims proportional stratified random sampling. However, the procedure says the link was sent to eligible students through class channels, and 358 responses were collected for a target of 322, so it is unclea… — Page 6, Data Gathering Procedure; Page 4, Scope 1 — «The survey link was distributed to eligible students through official class channels (e.g., school email or class group chats) with coordination from teachers …»
2. отклик: **unclear** — No response rate is reported. The relation between 358 accumulated responses, 7 incomplete ones and 322 analysed is unexplained. Non-responders were not compared. — Page 6 — «The final dataset consisted of 322 responses from an accumulated responses of 358 with 7 incomplete ones.»
3. валидная шкала зависимости от ИИ: **no** — The AI Dependency Scale was researcher-adapted (3 dimensions, at least 4 items each). The source instrument is not explicitly named, and the report gives no validity evidence. Its structure differs from the 5-item Moral… — Page 5, Instrumentation; Page 16 — «This study employed a researcher-adapted, structured survey questionnaire as the primary data-gathering instrument.»
4. надёжность шкалы ИИ в выборке: **unclear** — No reliability coefficient (alpha or omega) for the AI dependency scale is reported in the available text. — Page 5-6, Instrumentation — «two multidimensional Likert-scale sections measuring the study's principal variables, namely AI dependency and academic self-efficacy»
5. валидные шкалы коррелятов: **unclear** — The Academic Self-Efficacy Scale is part of a researcher-adapted questionnaire. Its source instrument is not explicitly named in the text, although the GASE (Nielsen et al.; van Zyl et al.) appears in the references. — Page 16 — «an adapted AI Dependency Scale, and an Academic Self-Efficacy Scale rated on a four-point scale»
6. качество данных: **unclear** — The only screening reported is a completeness check (incomplete responses removed). There are no attention checks or careless-responding screening. — Page 6 — «Upon closing the data collection period, responses were checked for completeness»

Правки:
- + эффект: exposure_family=DAI; exposure_part=total; exposure_alpha=NR; correlate_construct=self_efficacy; correlate_instrument=Academic Self-Efficacy Scale (researcher-adapted), Capability to meet institutional demands; correlate_alpha=NR; direction_note=as named; stat_type=spearman; value=-0.12; ci_or_se=NR; n=322; wave=1; location=Page 15, Table 23 (image-only table); quote=Overall AI dependency x Capability to meet institutional demands rho = -.12 (p = .033); note=Recovered from image-only Table 23 on PDF p.15, self-efficacy subscale mapped per S114 precedent
- + эффект: exposure_family=DAI; exposure_part=total; exposure_alpha=NR; correlate_construct=self_efficacy; correlate_instrument=Academic Self-Efficacy Scale (researcher-adapted), Academic performance expectations; correlate_alpha=NR; direction_note=as named; stat_type=spearman; value=-0.18; ci_or_se=NR; n=322; wave=1; location=Page 15, Table 23 (image-only table); quote=Overall AI dependency x Academic performance expectations rho = -.18 (p = .002); note=Recovered from image-only Table 23 on PDF p.15, self-efficacy subscale mapped per S114 precedent
- + эффект: exposure_family=DAI; exposure_part=total; exposure_alpha=NR; correlate_construct=self_efficacy; correlate_instrument=Academic Self-Efficacy Scale (researcher-adapted), Self-regulated learning and effort regulation; correlate_alpha=NR; direction_note=as named; stat_type=spearman; value=-0.16; ci_or_se=NR; n=322; wave=1; location=Page 15, Table 23 (image-only table); quote=Overall AI dependency x Self-regulated learning and effort regulation rho = -.16 (p = .003); note=Recovered from image-only Table 23 on PDF p.15, part of Academic Self-Efficacy Scale mapped per S114 precedent
- # note: sampling=probability with rob_1=unclear aligns with ST002..ST102 precedents (proportional stratified random sampling claimed despite Google Form class-channel distribution accumulating 358 responses)

Проверено: да

---

## ST213 · Vásquez 2026 · Trends in Higher Education

Основной отчёт R7998: [текст](../../fulltext/text/R7998.txt) · [PDF](../../fulltext/pdf/R7998.pdf) — «AI Chatbot Use, Avoidant Coping and Displacement of Face-to-Face Interaction: Associations with Loneliness and Academic Interference in Higher Education» — [DOI](https://doi.org/10.3390/higheredu5040158)
Не выписано ИИ: There is no second sample to extract. The pilot (n = 60 undergraduates) was used only for reliability, and no correlations are reported for it. The ADHOC_R7998_3 emotional dependence items (2 items) were dropped before modelling because their HTMT with academic interference was 0.997. No correlations with eligible correlates are reported for these items, so no effects were extracted.
Расхождения в тексте: Only latent correlations are reported (Table 5, ESEM-within-CFA). There is no matrix of observed (Pearson) correlations for the ATT or CTL scales. The CFA latent correlations are described only in summary: the maximum was 0.943 for ATT–CTL, and no full CFA matrix is given. HTMT values (Table S4, not attached) are not extractable. The WHO-5 items correlated positively with loneliness before recoding (r = +0.29). The authors recoded them (8 − x) based on the data, so the sign of the well-being correlations depends on this decision. Age is reported only in categories, so the mean and SD are not reported. For the multigroup analyses, the text and Table 7 agree. Figure 2 shows only path coefficients, so nothing was extracted from it.
Заметка ИИ: I extracted one sample with six latent correlations: ATT and CTL × loneliness, well-being and avoidant coping. Mapping the avoidant coping motive to escapism_motive needs the reviewer's confirmation. Socio-affective use and perceived emotional support from the chatbot were not extracted: the first fits no dictionary key, and support from AI is excluded under social_support. Academic interference fits no dictionary key.

### ST213-1 · Undergraduate students, four regions of northern Peru (Lambayeque, La Libertad, Piura, Cajamarca), n = 600
Отчёты: R7998 (main)

**Эффекты — ключевые числа сверить по таблице статьи:**

| | Шкала ИИ · часть (тип) | Коррелят · шкала | Стат. | **r** | **n** | Волна | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | ADHOC_R7998_2 · total (T3) | **loneliness** · UCLA Loneliness Scale, 8-item short form (Hays & DiMatteo) | latent | **0.66** | **600** | 1 | Table 5, p. 15 | «LON / 0.43 / 0.60 / 0.66 / 0.73 / 0.79 / 0.66 / 0.74 / 0.67 / — (columns INS, REC, SOC, AVC, SUP, ATT, CTL, DIS)» |
| E2 | ADHOC_R7998_2 · total (T3) | **wellbeing** · WHO-5 Well-Being Index (4 of 5 items) | latent | **−0.19** | **600** | 1 | Table 5, p. 15 | «WEL / −0.31 / −0.07 / −0.13 / −0.17 / −0.27 / −0.19 / −0.21 / −0.19 / −0.31 / −0.28 (ATT = 6th column)» |
| E3 | ADHOC_R7998_2 · total (T3) | **escapism_motive** · Avoidant coping (AVC) subscale, study-specific (use of chat… | latent | **0.77** | **600** | 1 | Table 5, p. 15 | «ATT / 0.22 / 0.57 / 0.58 / 0.77 / 0.66 / — (columns INS, REC, SOC, AVC, SUP)» |
| E4 | ADHOC_R7998_1 · total (T1) | **loneliness** · UCLA Loneliness Scale, 8-item short form (Hays & DiMatteo) | latent | **0.74** | **600** | 1 | Table 5, p. 15 | «LON / 0.43 / 0.60 / 0.66 / 0.73 / 0.79 / 0.66 / 0.74 / 0.67 / — (CTL = 7th column)» |
| E5 | ADHOC_R7998_1 · total (T1) | **wellbeing** · WHO-5 Well-Being Index (4 of 5 items) | latent | **−0.21** | **600** | 1 | Table 5, p. 15 | «WEL / −0.31 / −0.07 / −0.13 / −0.17 / −0.27 / −0.19 / −0.21 / −0.19 / −0.31 / −0.28 (CTL = 7th column)» |
| E6 | ADHOC_R7998_1 · total (T1) | **escapism_motive** · Avoidant coping (AVC) subscale, study-specific | latent | **0.72** | **600** | 1 | Table 5, p. 15 | «CTL / 0.30 / 0.57 / 0.57 / 0.72 / 0.66 / 0.81 / — (columns INS, REC, SOC, AVC, SUP, ATT)» |

- E1: α ИИ α = 0.941; ω = 0.853, α коррелята α = 0.966; ω = 0.966; заметка: Latent correlation from the ESEM-within-CFA measurement model. Two decimals only. No observed correlations are reported.
- E2: **направление: as named (items recoded 8 − x by the authors after data screening)**; α ИИ α = 0.941; ω = 0.853, α коррелята α = 0.948; ω = 0.949; заметка: Latent ESEM-within-CFA correlation. The well-being items were reverse-recoded based on the data, so the sign would be reversed without recoding. The reviewer should check this.
- E3: α ИИ α = 0.941; ω = 0.853, α коррелята α = 0.960; ω = 0.931; заметка: Latent correlation; both factors are in the same ESEM block. AVC example item: 'When I feel sad or anxious, I turn to the chatbot to avoid thinking about it.' Mapping to escapism_motive is a judgement call.
- E4: α ИИ α = 0.959; ω = 0.929, α коррелята α = 0.966; ω = 0.966; заметка: Latent ESEM-within-CFA correlation. Two decimals only.
- E5: **направление: as named (items recoded 8 − x by the authors after data screening)**; α ИИ α = 0.959; ω = 0.929, α коррелята α = 0.948; ω = 0.949; заметка: Latent ESEM-within-CFA correlation. The well-being items were reverse-recoded based on the data (see consistency_notes).
- E6: α ИИ α = 0.959; ω = 0.929, α коррелята α = 0.960; ω = 0.931; заметка: Latent correlation; both factors are in the same ESEM block. Mapping to escapism_motive is a judgement call.

**⚠ Проверка скриптом (обратите внимание):**
- в независимом проходе были ещё числа: -0.28 — нет ли пропущенных эффектов (они могут быть и не про эту выборку)

**Ключевые поля выборки:**
- **n_analysed: 600** — Table 2, p. 10; Section 2.1, p. 9 — «Table 2. Structure of the instrument and internal consistency (n = 600). ... There were no missing values on any variable.»
- **population: university_students** — Section 2.1, p. 9 — «The population consisted of undergraduate university students in northern Peru.»
- **sampling: convenience** — Section 2.1, p. 9 — «Through non-probability convenience sampling, a sample of 600 students was obtained from universities in four regions»
- **ai_system: general_chatbot** — Abstract, p. 1; Table 2, p. 10 — «Generative artificial intelligence chatbots have become part of university life ... I use AI chatbots to support my university assignments»

**Остальные поля:**
- country: PER — Section 2.1, p. 9 — «The population consisted of undergraduate university students in northern Peru.»
- data_years: 2026 — Section 2.2, p. 10 — «Data were collected in July 2026 through a self-administered online questionnaire (Google Forms).»
- design: cross-sectional — Section 2.1, p. 9 — «The study followed an associative strategy with an explanatory, cross-sectional design with latent variables»
- clinical_group: NA — NA — «NA»
- age_mean: NR — Table 1, p. 9 — «Age 18–20 years 185 30.8 | 21–23 years 196 32.7 | 24–26 years 123 20.5 | 27 years or older 96 16.0»
- age_sd: NR — Table 1, p. 9 — «Age 18–20 years 185 30.8 | 21–23 years 196 32.7 | 24–26 years 123 20.5 | 27 years or older 96 16.0»
- age_min: 18 — Section 2.1, p. 9 — «Enrolled students aged 18 years or older who agreed to participate after reading the informed consent were included.»
- age_max: NR — Table 1, p. 9 — «27 years or older 96 16.0»
- pct_female: 53.3 — Table 1, p. 9 — «Gender Man 270 45.0 | Woman 320 53.3 | Non-binary/prefer not to say 10 1.7»
- mode: online — Section 2.2, p. 10 — «Data were collected in July 2026 through a self-administered online questionnaire (Google Forms).»
- attention_checks: NR — Section 2.4, p. 12; Section 3.6, p. 19 — «the case that answered 1 on every item was excluded»
- pub_status: journal — p. 1, header — «Trends High. Educ. 2026, 5, 158 https://doi.org/10.3390/higheredu5040158 Article»
- language: English — Section 2.3, p. 10 — «Items were administered in Spanish; English translations are provided for illustration.»
- funding_coi: No external funding; authors declare no conflicts of interest. — Funding; Conflicts of Interest, p. 25 — «Funding: This research received no external funding. ... Conflicts of Interest: The authors declare no conflicts of interest.»
- notes: One straight-lining case (all 1s) was kept in the main analysis and excluded only in a sensitivity analysis. All correlations are latent correlations (ESEM-within-CFA). The well-being items were reverse-recoded by the authors based on the data.

**Риск смещения (6 пунктов AXIS, `forms/rob.md`):**
1. отбор выборки: **no** — Non-probability convenience sample recruited through an online questionnaire. — Section 2.1, p. 9 — «Through non-probability convenience sampling, a sample of 600 students was obtained»
2. отклик: **unclear** — No response rate is reported and non-responders are not compared. — Section 2.1, p. 9 — «a sample of 600 students was obtained from universities in four regions»
3. валидная шкала зависимости от ИИ: **yes** — ATT and CTL were written for this study, but this report gives validation evidence: expert judges (Aiken's V), a pilot (n = 60) and CFA/ESEM/bifactor analyses in the main sample. Caveats: weak discriminant validity (HTM… — Section 2.3, p. 10; Section 4.8, p. 23 — «Second, seven expert judges rated the items, and Aiken's V coefficient [101] ranged from 0.82 to 0.89 ... Fourth, construct validity was examined in the main s…»
4. надёжность шкалы ИИ в выборке: **yes** — In this sample, ATT α = 0.941 (ω = 0.853) and CTL α = 0.959 (ω = 0.929). — Table 4, pp. 14–15 — «Attachment to the chatbot (ATT) ESEM 0.385–0.683 0.119 (0.283) 0.941 0.853 | Loss of control (CTL) ESEM 0.397–0.877 0.094 (0.354) 0.959 0.929»
5. валидные шкалы коррелятов: **no** — Loneliness (UCLA-8) and well-being (WHO-5, 4 of 5 items) use published instruments. The avoidant coping (escapism_motive) subscale is ad hoc and was written for this study. — Section 2.3, p. 10 — «the items of the eight chatbot subscales were written for this study to cover that definition ... the two established measures, the UCLA short form and the WHO…»
6. качество данных: **unclear** — No attention checks or rules for excluding invalid responses are reported. One straight-lining case was excluded only in a sensitivity analysis. — Section 3.6, p. 19 — «Excluding the case that answered 1 on every item changed no coefficient by more than 0.002»

Правки:
- 

Проверено: да

