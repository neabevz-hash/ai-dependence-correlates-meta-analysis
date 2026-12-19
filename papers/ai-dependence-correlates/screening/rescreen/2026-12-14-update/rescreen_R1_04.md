# Отбор вслепую по правилу защиты, часть 4

Записи 451–600 из 1157: всё, что исключили обе модели, кроме калибровочной выборки. Отбор вслепую по правилу защиты (протокол, §11b). **Меток ИИ здесь нет** — решайте по тем же критериям, что и в калибровке; в сомнениях — `?`. Порядок случайный (зерно 20261018).

**Быстрый режим:** достаточно одного символа — `+`, `?` или просто `-` (исключить, причина не нужна).

**Как размечать.** Под каждой записью есть строка **Решение:** — допишите в неё код, после кода можно оставить заметку.

| Код | Что значит |
| --- | --- |
| `+` | включить: количественное исследование людей, где измерена зависимость от ИИ (шкала зависимости, аддикции, проблемного использования, over-reliance или эмоциональной зависимости) и может найтись её корреляция хотя бы с одним нашим коррелятом |
| `?` | не уверен — в сомнениях выбирайте это: лишний полный текст дешевле пропущенного исследования |
| `-1` | исключить: обзор, редакционная статья, комментарий, теоретическая работа |
| `-2` | исключить: качественное или не эмпирическое исследование без количественной меры зависимости |
| `-3` | исключить: нет меры зависимости от ИИ: только частота использования, принятие, доверие, грамотность, технострес, страх ИИ — или over-reliance только как поведение в эксперименте |
| `-4` | исключить: среди измеренных конструктов нет ни одного нашего коррелята |
| `-5` | исключить: ИИ как инструмент (выявляет или лечит зависимость, анализирует данные), социальные роботы, «dependence» в другом смысле |
| `-6` | исключить: не по теме или другое — напишите почему |

Пример: `**Решение:** -3 только частота использования`. Символы `+ ? -` и цифры одинаковы на русской и английской раскладке.

**Наши корреляты:** депрессия, тревожность, стресс, одиночество, социальная тревожность, самооценка, прокрастинация; а также дистресс, благополучие, самоэффективность, самоконтроль, импульсивность, FoMO, проблемное использование смартфона, интернета и соцсетей, Большая пятёрка, тревожная и избегающая привязанность, скука, осознанность, сон, учебный стресс, мотивы бегства, социальная поддержка, тревога перед ИИ. Корреляции обычно лежат в таблице, о которой аннотация молчит: если зависимость от ИИ измерена шкалой в выборке людей, а конструкты в аннотации не перечислены, — `?`. Подробно — протокол, §8 и §13.

---

### 451 · R7046

**EVALUATING THE ACCURACY AND RELIABILITY OF ARTIFICIAL INTELLIGENCE CHATBOTS IN ANSWERING DENTAL SPECIALTY EXAMINATION PERIODONTOLOGY QUESTIONS**

2026 · Cumhuriyet Dental Journal · article · en · https://doi.org/10.7126/cumudj.2049044

Background/Aim: Large language models (LLMs) are increasingly utilized by dental students and specialty candidates as supplementary tools for examination preparation. However, their reliability in specialized clinical domains requiring analytical reasoning remains underexplored. This study aimed to comparatively evaluate the accuracy, reliability, and inter-model agreement of three contemporary reasoning-focused LLMs in answering Periodontology questions from the Turkish Dental Specialty Examination (DUS). Materials and Methods: In this cross-sectional in silico study, 100 multiple-choice Periodontology questions administered in past DUS sessions (2012–2026) were selected. The questions were presented in isolated sessions without prior contextual prompting to three models: OpenAI GPT-5.5 Thinking, Anthropic Claude Opus 4.7 (adaptive thinking), and Google Gemini 3.1 Pro. Responses were scored dichotomously against official answer keys. Overall accuracy rates were compared using Cochran's Q test, pairwise agreement was assessed via Cohen's Kappa (k) coefficient, and shared error distributions were analyzed using a two-tailed Binomial test (p 0.05), ChatGPT and Gemini selected the identical incorrect distractor in all 5 questions they mutually failed (100% shared error rate; p = 0.0625). Conclusion: Contemporary reasoning-capable LLMs demonstrate high accuracy and substantial inter-model consistency on specialty-level Periodontology questions. Nevertheless, the presence of concordant errors indicates shared algorithmic blind spots, underscoring that AI outputs must be supplemented by specialist oversight and evidence-based verification in dental education.

**Решение:** -

---

### 452 · R8040

**Work autonomy mediates associations between medical AI readiness and well being in a three wave nurse study**

2026 · Scientific Reports · article · en · https://doi.org/10.1038/s41598-026-58212-8

This three-wave longitudinal study aimed to examine how medical artificial intelligence (AI) readiness impacts general well-being among nurses, focusing on the mediating role of work autonomy. The study further investigated potential reciprocal relationships among psychological readiness, motivational control, and well-being over time. A three-wave panel survey was administered at one-month intervals using validated instruments to measure medical AI readiness, perceived work autonomy, and general well-being. Data were collected from both clinical and educational departments of a major teaching hospital affiliated with a medical university in southwestern China, where smart healthcare systems and AI-powered technologies have been widely adopted. The final sample comprised 230 full-time registered nurses, each with at least one year of clinical experience and full participation across all three time points. Structural equation modeling (SEM) was conducted using AMOS 24.0 to test a full longitudinal mediation model. Measurement invariance and cross-lagged panel modeling were applied to assess autoregressive and reciprocal pathways. Indirect effects were examined via bootstrapping with 5,000 resamples and bias-corrected confidence intervals. Medical AI readiness significantly predicted general well-being both directly and indirectly through work autonomy, supporting a partial longitudinal mediation model. Specifically, higher readiness was associated with higher perceived autonomy over time, which in turn predicted higher well-being. Reciprocal pathways also emerged: general well-being predicted subsequent autonomy, and autonomy predicted later changes in AI readiness, indicating a dynamic feedback loop. All model fit indices met accepted thresholds, supporting the proposed structure. This study offers novel longitudinal evidence of a sequential and bidirectional mechanism linking technological readiness, workplace control, and well-being among nurses. Efforts to enhance nurses' readiness for AI integration should consider how perceptions of autonomy affect well-being outcomes and, conversely, how psychological well-being feeds back into motivational orientations and adaptation to innovation. Supportive leadership, inclusive technology design, and autonomy-enhancing strategies may interrupt maladaptive cycles and improve the human experience of digital transformation in healthcare.

**Решение:** -

---

### 453 · R7982

**ARTIFICIAL INTELLIGENCE IN STUDENT LEARNING: A COMPREHENSIVE REVIEW OF OPPORTUNITIES, CHALLENGES, AND IMPLICATIONS FOR NURSING EDUCATION**

2026 · World Journal of Advanced Research and Reviews · journalarticle, review, article · en · https://doi.org/10.30574/wjarr.2026.32.2.2848

Artificial intelligence (AI) is increasingly transforming education through personalized learning, intelligent tutoring, automated assessment, learning analytics, and generative AI-based academic assistance. This review examines the applications of AI in student learning, its educational opportunities and challenges, and its implications for nursing education. AI can support individualized and self-directed learning, provide immediate feedback, improve access to educational resources, strengthen research skills, and assist educators in assessment and learning analytics. In nursing education, AI offers opportunities to support clinical reasoning, simulation, research, digital literacy, personalized learning, and preparation for technology-enabled healthcare environments. However, its increasing use raises concerns regarding academic integrity, data privacy, algorithmic bias, inaccurate information, unequal access, and excessive dependence on AI. Over-reliance may contribute to cognitive offloading, reduced independent reasoning, diminished ownership of learning, and reduced human interaction. Emerging evidence also indicates concerns regarding AI dependency and addiction-like patterns of use, although this remains an evolving area of research. Responsible integration therefore requires AI literacy, ethical awareness, critical evaluation of AI-generated information, privacy protection, appropriate institutional policies, and continued educator involvement. AI should complement rather than replace teachers, human interaction, and students’ independent cognitive effort. A balanced, human-centred approach can enable AI to enhance educational outcomes while preserving the cognitive, professional, ethical, and interpersonal competencies essential to nursing education and practice. UNESCO is committed to supporting Member States to harness the potential of AI technologies for achieving the Education 2030 Agenda, while ensuring that its application in educational contexts is guided by the core principles of inclusion and equity. The AI should not increase the technological gap within or between countries. The concept of AI for All means ensuring that everyone has equal opportunities to benefit from technological advancements, innovation and knowledge. The AI should be developed and used in ways that promote inclusion equality and shared progress for all.

**Решение:** -

---

### 454 · R7260

**Developing Design Principles for an AI-Integrated Career Course From AI Impact Perspective: A Design-Based Research(DBR) Approach**

2026 · Korean Society for Holistic Convergence Education · journalarticle, review, article · en · https://doi.org/10.35184/kshce.2026.30.4.151

Using design-based research(DBR), this study identified potential risks of AI use in a lower-division university career course and developed design principles from an AI impact assessment(AIA) perspective. A preliminary cycle and three formative cycles were conducted at J University from 2025 to 2026, drawing on pre- and post-surveys, instructor journals, student assignments, completion rates, and course evaluations. Early cycles revealed cognitive load from learning AI tools and declining interest, while later cycles revealed over-reliance on AI, uncritical acceptance of information, and homogenized outputs. After TPACK-based design and Human-in-the-Loop(HITL) “verify–challenge–reflect” scaffolding were applied, post-test scores for career decision-making self-efficacy and integrative thinking were significantly higher. However, third-cycle assignments showed that about half of the students still accepted AI output as is even after scaffolding, a residual risk calling for differentiated scaffolding. Five design principles and their practical strategies emerged: (1) preventing cognitive load through TPACK-based integration and one AI tool per module, (2) aligning objectives with assessment by evaluating critical AI use, (3) ensuring human-centeredness through AI-free activities, (4) establishing critical agency through staged and differentiated scaffolding, and (5) supporting prerequisite knowledge of basic AI concepts. This study reframes AI-integrated education through an AIA lens and specifies it as course-level design principles and practical strategies.

**Решение:** -

---

### 455 · R8250

**LLMs Protégés: Tutoring LLMs with Knowledge Gaps Improves Student Learning Outcome**

2025 · Workshop on Innovative Use of NLP for Building Educational Applications · conference-paper · en · https://doi.org/10.18653/v1/2025.bea-1.19

Since the release of ChatGPT, Large Langauge Models (LLMs) have been proposed as potential tutors to students in the education outcomes. Such an LLM-as-tutors metaphor is problematic, notably due to the counterfactual generation, perception of learned skills as mastered by an automated system and hence non-valuable, and learning LLM over-reliance. We propose instead the LLM-as-mentee tutoring schema, leveraging the Learning-by-Teaching protégé effect in peer tutoring - LLM Protégés. In this configuration, counterfactual generation is desirable, allowing students to operationalize the learning material and better understand the limitations of LLM-based systems, both a skill in itself and an additional learning motivation. Our preliminary results suggest that LLM Protégés are effective. Students in an introductory algorithms class who successfully diagnosed an LLM teachable agent system prompted to err on a course material gained an average of 0.72 points on a 1-6 scale. Remarkably, if fully adopted, this approach would reduce the failure rate in the second midterm from 28% to 8%, mitigating 72% of midterm failure. We publish code for on-premises deployment of LLM Protégés on https://github.com/Reliable-Information-Lab-HEVS/LLM_Proteges.

**Решение:** -

---

### 456 · R7416

**Artificial Intelligence in Education through the Lens of Hikmah: Toward Human-Centred Learning in the Industry 5.0 Era**

2026 · Journal of Progressive Islam · journalarticle, article · en · https://doi.org/10.24035/jopi.02.2026.30

The transition from the Fourth Industrial Revolution (Industry 4.0) to the Fifth Industrial Revolution (Industry 5.0) has shifted educational technology discourse from machine-centred automation toward socio-technical collaboration between humans and intelligent systems. In education, artificial intelligence (AI) has expanded access to information, enabled personalised learning, supported learning analytics and accelerated academic workflows. Nevertheless, excessive and unregulated AI dependence raises concerns regarding the erosion of human values, reduced teacher-student interaction, cognitive passivity and academic integrity. This article critically examines AI integration in education and its ethical challenges through the Islamic concept of hikmah, understood as wisdom in positioning knowledge, technology and human agency appropriately. Employing a qualitative library-based design and content analysis of selected scholarly and policy literature, the study argues that AI can facilitate efficient, adaptive and student-centred learning when used as augmented intelligence rather than a substitute for human judgement. The findings further indicate that AI use without moral, pedagogical and institutional guidance may weaken critical thinking, encourage academic misconduct and marginalise educators’ formative role. The article proposes a hikmah-oriented framework for responsible AI integration that places human dignity, ethical reasoning, academic honesty and holistic character formation at the centre of Industry 5.0 education. Its implications call for educational policymakers and institutions to develop curricula and guidelines combining AI literacy with digital ethics, reflective judgement and the adab of knowledge.

**Решение:** -

---

### 457 · R7059

**Perceived Barriers of Gen AI Integration in Entrepreneurship Education: Implications for Information Systems Scholars and Practitioners**

2026 · Journal of Global Information Management · article · en · https://doi.org/10.4018/jgim.400249

Generative AI can enhance venture creation education, yet faculty adoption remains limited. This study explores why through a three-stage mixed-methods approach. Stage 1 reviewed 2020–25 literature to identify 23 barriers across pedagogical, technical, institutional, and ethical domains. Stage 2 involved interviews with experienced entrepreneurship educators, refining and reducing the list to 15 context-specific challenges. Stage 3 used a fuzzy-DEMATEL survey to capture expert causal judgments, while thematic coding of interviews added narrative depth. The resulting influence map highlights a clear hierarchy: lack of staff training, unclear governance, and weak technical support are key upstream barriers, while concerns like plagiarism and over-reliance are downstream effects. Cluster analysis groups drivers into pedagogical, organisational, and infrastructural clusters, suggesting a phased response: begin with training and transparent policy, then invest in tools and assessments.

**Решение:** -

---

### 458 · R8220

**Using AI-Powered Tools for Enhancing Speaking Skills of EFL Learners**

2025 · North American Journal of Psychology · article

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 459 · R7471

**Short-Term Efficiency, Long-Term Cognitive Cost? A Systematic Literature Review of Large Language Model Use in Professional Work**

2026 · Elsevier BV · posted-content · https://doi.org/10.2139/ssrn.7741779

Many professionals now use large language models (LLMs) at work, and experiments show that the tools make many tasks faster and improve the immediate output. The worry is that these gains may cost workers some of the skill, judgement and self-knowledge they would otherwise build or keep. We systematically reviewed empirical research on the cognitive and performance consequences of LLM use among workers and professionals, published between January 2020 and November 2026. Following the PRISMA 2020 guidelines, we identified 1,559 records in OpenAlex and Europe PMC and five further studies through citation searching. After screening, 157 studies remained. Two-thirds were published in 2026, and most come from software development, healthcare and general knowledge work. Randomised and field experiments consistently report short-term gains in speed, output and quality, typically largest for less experienced workers. These gains are task-dependent, and LLM-assisted professionals frequently fail to match the model working alone. Fewer than ten studies measured unaided performance, memory or skill after LLM use. Those that did reported reduced recall of AI-assisted work, impaired skill formation and fragility when access was disrupted. Cross-sectional studies link reliance and confidence in AI with lower self-reported critical thinking and professional self-efficacy, but self-reported capability loss did not track objective performance. Experience, task fit, mode of use, AI literacy and verification behaviour emerged as moderators. We conclude that the short-term efficiency gain is well supported, while the long-term cognitive cost remains plausible but largely untested in professional settings. We propose a framework and research agenda centred on longitudinal and withdrawal-based designs.

**Решение:** -

---

### 460 · R7908

**How Do People Debug Complex SQL Queries With LLMs? A Qualitative Study**

2026 · arXiv · preprint · en · https://doi.org/10.48550/arxiv.2611.16108

While LLMs are increasingly used in various contexts, we lack a fundamental understanding of how they impact SQL query debugging. In response, we conducted a user study with 16 participants of varying SQL expertise, examining how they debug complex SQL queries with and without LLM support. Initial benchmarking indicated that our selected models are already capable SQL debuggers. Qualitative analyses of our study data revealed that while participants trusted the LLM, they varied widely in how and whether they delegated debugging tasks to the LLMs, which we characterized through a new three-state model of participants' SQL reasoning processes. Additionally, participants enforced specific collaborative roles for the LLM such as TA or sounding board, which participants controlled by withholding context from the LLM. These findings suggest that LLM-based tools could enable preset role selection, broader context management, and flexible automation features, including low automation options, to support SQL debugging moving forward.

**Решение:** -

---

### 461 · R8151

**判断的让渡：生成式人工智能依赖与学生科研能力的形成**

2026 · 人文与社会科学学刊 · article · zh · https://doi.org/10.70693/202611058225

生成式人工智能进入学生科研训练之后出现一个反差：学生提交的文本越来越完整，导师对学生真实能力的判断却越来越没有把握。本文用概念分析与制度推演，论证反差的根源不在工具，而在工具消除掉的东西。认知卸载本是中性策略，但生成式人工智能同时消除了研究训练赖以成立的三种经验：找不到、做不出、想错了而不知道。关键不在学段，在卸载对象：课程作业卸载执行，科研训练卸载判断，而判断力只能在反复判断并承担后果的过程中形成。课程学习有考试这类天然的撤除检测点，科研训练几乎没有，退化因此成为结构性的不可见。据此，本文说明禁用、素养教育、诚信规范三条路径为何共同失效，提出可外包、须自持、须亲历的三层边界，给出过程留痕、设置撤除点、师徒共做三项制度设计，并指出这些制度只能让退化显形，长久之计是让学生认清 AI 的能力边界，把人的位置锚定在模型判断不了的价值选择上。科研训练的着力点应从管住用不用转到看清谁在做判断。

**Решение:** -

---

### 462 · R7062

**EFL Learners’ Perceptions of AI-Based Vocabulary Learning Applications: A Mixed-Methods Study**

2026 · International Journal of Technology in Education · article · en · https://doi.org/10.46328/ijte.9657

This study explored Saudi EFL learners’ perceptions of AI-based vocabulary learning applications using a mixed-methods design. Quantitative data were collected through a questionnaire based on the Unified Theory of Acceptance and Use of Technology 2 (UTAUT2) model from 68 undergraduate students at Majmaah University, while qualitative data were obtained through semi-structured interviews with 10 participants. Quantitative data were analyzed using SPSS, and qualitative responses were analyzed thematically. The findings revealed that learners generally hold positive perceptions toward AI-based vocabulary learning applications. Participants viewed these applications as useful, easy to use, engaging, and supportive of vocabulary development. Learners also reported that AI tools provide quick access to explanations, examples, and vocabulary practice opportunities. However, several challenges were identified, including technical issues, concerns regarding accuracy, information overload, and overreliance on AI-generated responses. Participants suggested several improvements, including increasing practice opportunities, adding reminder features, improving language support, and enhancing response accuracy. Overall, the study highlights the potential of AI-based vocabulary learning applications to support vocabulary development among Saudi EFL learners while emphasizing the importance of interactive and reliable learning features.

**Решение:** -

---

### 463 · R7118

**Governance-ready AI in mental health.**

2026 · Australian journal of psychology · journal article, review · eng · https://doi.org/10.1080/00049530.2026.2760020

Generative artificial intelligence (GenAI) chatbots increasingly function as an informal, de facto source of mental health support. This paper develops a governance framework for associated harms and specifies requirements for governance-ready design and evaluation. We conducted a purposive narrative review across seven databases (PubMed, PsycINFO, Scopus, Web of Science, ACM Digital Library, IEEE Xplore, Google Scholar; searches through July 2026) using structured search query strings. Empirical evidence was systematically categorised and distinguished from theoretical psychoanalytic constructs. Findings informed a foundational design analysis of Eva, an unvalidated research case architecture informed by lived experience input. We distinguish acute Type I harms (single-turn technical failures) from cumulative Type II harms (multi-session relational risks), characterised through digital psychological harm, the uncanny setting, relational hallucination, algorithmic collusion, AI-mediated psychosis, and epistemic exploitation. Governance-by-design responses include the SAFE-AI (i.e., Screening, Alignment, Facilitation, and Evaluation of AI-Enhanced Interventions) protocol, empathy by design, suitability screening, psychodynamic transcript analytics, bounded co-regulation, data sovereignty, and crisis-safe escalation rather than simulated therapy. The central proposition of this paper is that generative AI may support mental health care only when bounded by governance-by-design, clinically informed safety mechanisms, and accountable human oversight, and only once these safeguards have been independently validated. Specifically, we identify three sets of conditions for governance-ready GenAI: clinical conditions, including suitability screening and crisis-safe escalation; relational conditions, including bounded roles, anti-collusive friction, and longitudinal monitoring of Type II drift; and operational conditions, including human oversight, data sovereignty, auditability, and independent validation.

**Решение:** -

---

### 464 · R7053

**Nuo užklausos iki prototipo: kaip netechniniai verslo steigėjai pasitelkia generatyvųjį dirbtinį intelektą minimalaus gyvybingo produkto (MVP) kūrimo ciklams sutrumpinti.**

2026 · Vilnius University Institutional Repository · dissertation · en

Study Overview: This study discusses the role of Generative AI tools in revolutionizing the MVPs production process of non-technical founders. Using AI tools such as ChatGPT, GitHub Copilot, and Midjourney, non-technical entrepreneurs can have the chance to automatize previously technical processes, such as coding, designing, and content creation. This research will make them more creative and innovative and generate products with fewer resources. The study covered the non-technical founders using the said AI tools, challenges they face, and advantages obtained, and the influence of AI on decision-making, product cycles, and achievement of product-market fit. Study’s Aim: The main objective of the research project was to examine how Generative AI would influence the development of MVP among non-technical founders. It also inquired about the ability of these founders to reduce the time of their development, do additional iterations, and create new products with the help of AI tools. Moreover, this research quantified the effect of AI-generated MVPs on product-market fit, entrepreneurial decision-making, and the entrepreneurial ecosystem in general. Methodology: The study design used in this paper assumes qualitative research, where semi-structured interviews with 15-20 non-technical founders who are on the MVP stage of using AI technology will be conducted. Besides, the 3-5 startup case studies are examined to present more detailed information about the challenges and opportunities of AI implementation in entrepreneurship. The thematic analysis is a data analysis tool that allows identifying significant patterns and themes in the adoption and use of AI tools in the creation of MVP and its effects. Findings and Discussion: These findings indicate that AI tools can be extremely helpful to non-tech founders, as they can be faster and less expensive in creating MVP, as well as be more creative. The utilization of AI, though, has its own problems such as shallow product validation and dependence on AI which could lead to products that are shallow. Among critical themes that can be derived based on the information is the necessity of the needs-based application of AI tools, and the two-sided outcomes of the AI on empowerment (speed and innovation) and the risk of oversimplification. Even though AI will allow founders to create and develop more efficiently, it is not immune to continuous learning, as they will have to process AI-generated outputs and make them efficient. Conclusion: The research identified that Generative AI devices possess an overwhelmingly beneficial influence on the speed of MVP that can be successfully applied by non-technical founders to test and iterate on products with little technical knowledge. However, the research also warns of the potential drawbacks of the excessive use of AI, including the ethical concerns, the problem of intellectual property, and the danger of the loss of technical knowledge. The results indicate that the policy of non-technical founders is to find the balance between the advantages of using AI and being aware of the limitations of AI to achieve sustainability and quality on a long-term level. Suggestions: 1. Non-technical founders are advised to invest in implementing AI tools in their workflow to accelerate the development of MVP without losing essential control over the tool to prevent the superficial validation of the product. 2. Incubators and investors must provide training and facilities to assist the founders in creating a balance between the use of AI and technical skills to secure product quality. 3. The future research must consider how generative AI affects the innovation of products across different industries to define how AI can be applied to other situations.

**Решение:** -

---

### 465 · R7696

**Students’ Perceptions and Use of ChatGPT in EFL Academic Writing: A Qualitative Study**

2026 · Zabags International Journal of Education · journalarticle · https://doi.org/10.61233/zijed.v4i2.62

This study explores students’ perceptions and experiences of using ChatGPT in an Expository and Argumentative Writing course in an English Education Study Program. A descriptive qualitative design was employed with 10 purposively selected students who had experience using ChatGPT. Data were collected through in-depth interviews, classroom observations, and document analysis. The data were analyzed thematically, with simple descriptive statistics used to summarize response patterns. The findings show that eight students (80%) expressed positive perceptions. ChatGPT was most frequently used for brainstorming and developing ideas (90%), improving grammar and vocabulary (70%), and organizing paragraphs (60%). However, students also reported uncertainty about ethical boundaries (50%), inconsistent critical evaluation (40%), and concerns about dependence (30%). ChatGPT supported students during pre-writing, drafting, and revising, but its perceived value depended on students’ critical engagement with generated responses. The findings suggest that writing instruction should integrate pedagogical guidance, output evaluation, and ethical AI literacy to promote meaningful and responsible use.

**Решение:** -

---

### 466 · R7654

**AFFECTS OF AI ON STUDENTS CRITICAL THINKING AND BENEFITS FOR OTHER EDUCATIONAL ASPECTS**

2026 · Zenodo (CERN European Organization for Nuclear Research) · dataset/, article, dataset · en · https://doi.org/10.5281/zenodo.24518634

This methodology investigate AI effects on students critical thinking. It includes problems and solutions. In this topic we discuss AI how to use efficiently in order to solve problems. As well as it contains of how diminishing students' dependency on AI and strict measures against this problem. In theme we analyze how AI affects students results in passing examination in session of university and its bad aftereffects in job markets in the future. In addition its next consequences in the society for diminishing personnels in different fields and its affects population who are middle class or working class. Moreover its benefits such as directing students' motion, explaining one topic, saving students from musguided or ''stuck,, opinion getting out their inner minds and how to think and make opinion about special problem. Conclusion is bad results for critical thinking and how we solve this issue as well as opportunities of AI

**Решение:** -

---

### 467 · R7058

**Unpacking ChatGPT in academia: a systematic review of adoption models, key trends, and emerging drivers in university settings**

2026 · Interactive Learning Environments · review · en · https://doi.org/10.1080/10494820.2026.2750866

This study uses a PRISMA-informed systematic literature review of 43 peer-reviewed studies published between December 2022 and March 2025 to examine trends, theoretical frameworks, and factors influencing tertiary-level students' adoption and use of ChatGPT. The findings reveal growing scholarly interest in 2024, with research conducted across diverse countries, including South Korea, China, and the UK. Key themes include collaborative, personalized, self-directed, and innovative learning, alongside concerns about privacy and academic integrity. The Technology Acceptance Model (TAM) is the most frequently applied theoretical framework, followed by the Unified Theory of Acceptance and Use of Technology (UTAUT). Perceived usefulness and ease of use emerge as primary adoption determinants. Other facilitating factors include personalized learning, Chatbot-based interaction, learner autonomy, and perceived AI reliability. Conversely, technophobia and excessive AI dependence represent significant barriers. The study contributes by integrating established technology-acceptance theories with emerging AI-specific factors to provide a more comprehensive understanding of ChatGPT adoption. It also offers practical guidance for educators, researchers, and policymakers seeking to integrate ChatGPT into higher education ethically and effectively while maximizing its pedagogical benefits.

**Решение:** -

---

### 468 · R7187

**Booktalk at Library : When AI meets Chinese philosophy & sci-fi**

2026 · Digital Commons - Lingnan (Lingnan University) · article · en

Seminar co-hosted by the Department of Digital Arts and Creative Industries, the Centre for Film and Creative Industries, the Department of Chinese, and the Library. Presentation 1 | Prof. CHEN QiufanMyths of the Silicon: How Technological Narratives Rewrite Reality Silicon-based life has never become a biological fact, yet it already functions as a social myth. This talk examines five narratives: creation, the weightless cloud, disembodied intelligence, the neutral mirror, and human replacement. Together, they make concentrated capital, resource use, hidden labor, and value judgments appear to be inevitable outcomes of technological progress. By tracing AI from mines and power grids to data workers, users, and electronic waste, the talk proposes a different framework: judge silicon futures through their full metabolism, local participation, accountable institutions, and the right of affected people to question, refuse, and seek remedy. Prof. CHEN Qiufan (Stanley CHAN) is a renowned Chinese writer, translator, and futurist. He serves as Deputy Director of the Science Fiction Literature Committee of the China Writers Association, as well as a board member of the China Science Writers Association, a visiting scholar at Yale University MacMillan Center (2023-2024), and a Berggruen Fellow. His major works include Ocean Break, Waste Tide, AI 2041: Ten Visions for Our Future (co-authored with Dr. Kai-Fu Lee), The Algorithm of Life, Zero Carbon China, and Mountain Songs and Sea Ballads, among more than ten published works that have been widely translated into over twenty languages. Presentation 2 | Prof. WANG PeiBest Friend or Cyber Mother? A Confucian Reflection on AI Companionship AI companions designed to simulate romantic or friendly intimacy are rapidly expanding, but most critiques remain framed by Western liberal assumptions. I develop an alternative critique grounded in Confucian ethics. It begins by challenging the industry claim that AI companions offer a remedy for loneliness. Against this view, I argue that Confucianism values positive solitude as a condition of self-cultivation and a precondition for genuine friendship. I further argue that AI companions are better understood as cyber mothers, inviting dependency and regression rather than ethical development. On this basis, I also criticize Nobel prize winner Geoffrey Hinton’s proposal that future AGI should be designed to exhibit maternal love. Prof. WANG Pei, Bella is an Assistant Professor at the School of Chinese, the University of Hong Kong. Wang specializes in Confucian ethics and comparative philosophy. She examines the intersection of traditional moral frameworks and contemporary technological dilemmas. She has been engaged with AI ethics since 2017 and is the author of Artificial Intimacy: A Confucian Ethics of AI, forthcoming from Cambridge University Press. Photo Albumhttps://gallery.ln.edu.hk/lib/booktalk-20261022/

**Решение:** -

---

### 469 · R7796

**A Theory-Informed Reward Design for DRL-Gated Generative AI Scaffolding: A Simulation-Based Pilot Study**

2026 · 2026 International Conference on Statistical Learning, Data Science & Generative AI (ICSL-DSGA) · conference, conference paper, conference-paper · en · https://doi.org/10.1109/icsl-dsga70378.2026.11736605

Students tend to perform well on AI-assisted assignments but struggle in closed-book exams. We call this the assignment-examination performance gap (AEG). We propose a Deep Reinforcement Learning (DRL) agent, the DRL-Gated Scaffolding System (DGSS), that governs how much help a generative AI gives a student. The DGSS state and reward are grounded in the Zone of Proximal Development (ZPD) and Cognitive Load Theory (CLT), not raw task correctness. We test the idea in simulation: a population of simulated students completes a six-assignment semester, and DGSS is trained offline using a reward that combines learning gain, over-/under-assistance penalties, an AI-dependency penalty, and a delayed term tied to an independent quiz score. Across 1,200 held-out students per policy, DGSS achieves a lower AEG, lower dependency, and higher mastery than all four baselines and a correctness-only reward ablation (p < .001 in all comparisons). A 3 × 3 sensitivity sweep confirms the ranking holds across a range of simulator parameter settings. The direction and consistency of effects across all six policies is the meaningful finding; magnitudes reflect simulator conditions and should not be extrapolated to real classrooms. The results support proceeding to the offline-to-online deployment pipeline planned for the full study.

**Решение:** -

---

### 470 · R8434

**AI Companionship, Attachment, and Human Intimacy: Loneliness, Emotional Dependency, and the Psychology of Artificial Relationships**

PhilPapers (PhilPapers Foundation) · article · en

How does artificial intelligence change the way people experience intimacy, emotional attachment, and human relationships? AI companions can reduce loneliness, provide emotional support, and create genuine feelings of connection. However, experiencing closeness does not necessarily mean that the relationship can sustain the expectations and responsibilities associated with mutual intimacy. Drawing on attachment theory, social psychology, anthropomorphism, self-worth, and autobiographical memory, this paper introduces mislocated intimacy as a mismatch between relational expectations and the actual capacities of an artificial companion. It distinguishes emotional attachment, relational mismatch, and structural dependence, showing why strong attachment alone does not establish psychological harm. The paper examines how borrowed worth, emotional investment, artificial memory, and provider-controlled continuity can shape human–AI relationships. It develops frictionless enclosure as a hypothesis concerning how highly personalized and responsive interaction may reduce opportunities to navigate disagreement, uncertainty, and reciprocity in human relationships. Particular attention is given to adolescent development, including emotional regulation, identity exploration, and changing relational expectations. Drawing on the Philosophy of Structure, the paper examines how repeated AI interaction can acquire an increasingly important role in the organization of a person's life. The framework proposes research directions and practical questions for evaluating relational safety, autonomy, and emotional dependency. Its central argument is that AI companionship should be understood not only through how meaningful the interaction feels, but also through the expectations it creates, the consequences it carries, and its capacity to support or constrain human flourishing.

**Решение:** -

---

### 471 · R7314

**THE EFFECTS OF GENERATIVE AI TOOLS ON STEM STUDENTS' INFORMATION LITERACY IN BIOLOGY**

2026 · Zenodo (CERN European Organization for Nuclear Research) · journalarticle/, article · en · https://doi.org/10.5281/zenodo.24054460

This study, conducted from January to July 2026, aimed to determine the adverse effects of generative AI tools on STEM students’ information literacy in Biology. Specifically, it examined students’ use of these tools in terms of personalized tutoring, content creation, and feedback and assessment, as well as their adverse effect on locating information, analyzing information, and responsible use of information. The research surveyed one hundred thirty-five (135) Grade 11 STEM students from a public high school in Sariaya, Quezon, using total population sampling. A descriptive-correlational method with a quantitative approach was employed, and data were collected using self-made survey questionnaire. Statistical tools used for analysis included Weighted Arithmetic Mean (WAM) to determine the use and adverse effects of generative AI tools and Spearman’s rho to determine the significant relationships between generative AI tools usage and students’ information literacy in Biology. Findings revealed that students frequently use generative AI tools for personalized tutoring, content creation, and feedback and assessment. However, these tools show significant adverse effects on students’ information literacy, particularly in locating information, with a WAM of 2.64, indicating that students’ overreliance on AI-generated content reduced their initiative to explore multiple credible references. Furthermore, statistical analysis confirmed significant relationship between generative AI tool usage and locating information, while the relationship with analyzing information and responsible use of information was limited. Based on these findings, the researchers proposed guidelines aimed at promoting the effective and responsible use of generative AI tools to enhance STEM students’ information literacy in Biology.

**Решение:** -

---

### 472 · R7543

**AI Technology-Driven Mediation Model: The Effects of AI Dependence on Academic Engagement Among Undergraduate Humanities and Social Sciences Students via Critical Thinking**

2026 · International Conference on Intelligent Education and Computer Technology (IECT) · article, book, conference · en · https://doi.org/10.1145/3845354.3845530

This study constructed a technology-driven mediating model to explore the impact of AI dependence on undergraduate academic engagement and the mediating role of critical thinking. The structural equation model analysis revealed that AI dependence positively influenced critical thinking (β = 0.291, p = 0.001), and critical thinking influenced academic engagement (β = 0.330, p = 0.001); AI dependence had a significant negative direct impact on academic engagement (β = -0.384, p < 0.001). The mediation effect analysis indicated that critical thinking functioned as a partial positive intermediary (indirect effect β = 0.096, p = 0.012), suggesting that even if students rely on AI, they can still enhance their academic engagement by improving critical thinking. This study revealed the core value of critical thinking in technology-driven learning and provided empirical references for the design of AI-assisted learning in universities.

**Решение:** -

---

### 473 · R7398

**Self-mirroring twins: reframing persuasive technology through adjustable self–other boundaries for metacognitive behavior change**

2026 · Frontiers in Artificial Intelligence · review · en · https://doi.org/10.3389/frai.2026.1982916

AI-generated self-representations are being explored as dialogue partners to support reflection and behavior change. The approaches compared here leave underspecified what to preserve in a self-representation, what to transform, and by how much, to support reflection and self-regulation through dialogue. This Conceptual Analysis introduces Self-Mirroring Twins (SeMT), assigning complementary psychological roles to preserved and transformed features while treating transformation magnitude as individually adjustable. We hypothesize that preserved user-derived features support judgments of personal applicability, while interpretable transformations provide material for considering alternative actions. Users and SeMT can both offer advice; the process model focuses on user-generated advice to examine how articulating strategies for a counterpart may support their application to oneself. SeMT is defined by specified features and opportunities for dialogue and self-application; system settings, perceived personal relevance, and later behavior are assessed separately. Individual adjustment is linked to a computational motor-coaching model that selects goal discrepancies; translating these discrepancies into display transformations remains a modeling task. Testable propositions, alternative explanations, and bounded updating procedures connect this account to evaluation and user control. Although direct human validation is pending, the framework specifies comparisons to test whether retained user-derived features and selected transformation magnitudes improve later appropriate strategy use beyond matched explanation activity. A separate comparison tests whether adaptive updating adds value over individually calibrated fixed settings.

**Решение:** -

---

### 474 · R8431

**Cognitive Effort Displacement in AI-Assisted Learning: Effects on Student Engagement and Knowledge Retention in TVET**

Zenodo · article · https://doi.org/10.64388/irev10i5-1724517

Artificial intelligence (AI) is increasingly transforming teaching and learning in Technical and Vocational Education and Training (TVET) by providing personalized instructional support and improving access to learning resources. However, growing reliance on AI tools may reduce learners&rsquo; cognitive effort, leading to cognitive displacement with potential implication for student engagement and knowledge retention. This study investigated the extent of AI tool usage, the level of cognitive effort displacement, and the relationships among AI tool usage, cognitive effort displacement, student engagement, and knowledge retention among TVET students in Abia State, Nigeria. A descriptive correlational survey design was adopted. The study population comprised 2,400 TVET students, from which a sample of 343 respondents was selected using multistage sampling techniques. Data were collected using the Cognitive Effort Displacement, Engagement, and Retention Questionnaire (CEDERQ) (&alpha; = 0.85). Mean and standard deviation were used to answer the research questions, while Pearson product-moment correlation was employed to test the hypotheses at the 0.05 level of significance. The findings revealed a high level of AI tool usage (x̄ = 3.47), a moderate to high level of cognitive effort displacement (x̄ = 3.26), and a high level of student engagement and knowledge retention (x̄ = 3.32). AI tool usage showed a significant positive relationship with cognitive effort displacement (r = 0.612, p &lt; 0.05), whereas cognitive effort displacement had significant negative relationships with student engagement (r = &ndash;0.478, p &lt; 0.05) and knowledge retention (r = &ndash;0.563, p &lt; 0.05). The study concludes that while AI-assisted learning enhances instructional support in TVET, excessive dependence on AI may undermine active cognitive engagement and long-term knowledge retention. The study recommends pedagogical approaches that balance AI support with independent problem-solving and reflective learning.

**Решение:** -

---

### 475 · R7912

**Criminal Liability and Institutional Responses to the Risks of Harm Caused by Emotional Companion AI**

2026 · Lecture Notes in Education Psychology and Public Media · journal-article · https://doi.org/10.54254/2753-7048/2026.hz38979

Emotional companion AI helps to create a sense of dependence in users through continuous interaction, user memory and emotional response mechanisms, posing problems for criminal liability, such as multi-party control, risk accumulation, and the intervention of users' autonomous decisions. In terms of the risk control chain, this paper categorizes the entities responsible for the design of emotional companion AI into three types and, based on this, establishes a framework for determining liability that covers behavioral attributes, identification of the actor, transformation of regulatory obligations into criminal obligations, and distinction among different levels of subjective culpability. Based on this, this paper proposes to use a risk control checklist to clarify the boundaries of responsible entities, employ a tiered system for hazard signals to specify the conditions that trigger intervention obligations, and establish a tiered liability structure and coordination between administrative and criminal enforcement to define the scope of criminal law intervention. The aim is to clarify the scope of application of the regulations and standards on liability attribution more precisely, and to propose an interpretation path and institutional response in accordance with the principle of restraint in criminal law.

**Решение:** -

---

### 476 · R7884

**Reference-Distribution Dependence in LLM-Based Synthetic Persona Data: Diagnosis and Post Hoc Adjustment of Demographic Distributions**

2026 · arXiv.org · journalarticle, review · https://doi.org/10.48550/arxiv.2608.28668

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 477 · R8180

**Perceptions of University Students on Generative Artificial Intelligence Use: A Cross-Cultural Study**

2025 · CEUR Workshop Proceedings · conference paper, conference-paper · en

Our primary purpose in exploring Higher Education (HE) students' perspectives was to address the lack of student voice and participation in the Generative Artificial Intelligence (GenAI) policies and educational framework. Based on 35 semi-structured interviews with journalism students, we examine and compare the perceptions of Australian and Chinese university students regarding their familiarity with GenAI, willingness to use, opportunities, ethical challenges and effective institutional adoption and implementation. Findings indicated that HE students, regardless of nationality or gender, use GenAI selectively to enhance knowledge acquisition and learning efficiency, but are concerned about potential negative reliance on GenAI.The findings corresponded to the TAM and UTAUT models of technology, highlighting perceived usefulness and ease of use. Students called for comprehensive and culturally sensitive ethical frameworks and urged academic institutions to take responsibility for their development, while also acknowledging the unethical nature of excessive GenAI use. These findings have important real-world implications for higher education providers and policymakers as they develop GenAI frameworks that strike a balance between ethical standards and learning enhancement, guaranteeing advantages for students, teachers, institutions and society as a whole.

**Решение:** -

---

### 478 · R8358

**Ethical and Pedagogical Challenges in the Integration of Artificial Intelligence into Lifelong Learning**

2024 · Digitala vetenskapliga arkivet (Diva) (Karlstad University) · speeches/meeting papers, reports - research, conference-paper · en

The impact of artificial intelligence (AI) on education and lifelong learning is a topic of significant importance as AI continues to change numerous sectors. This paper aims to critically examine AI's profound effect in these domains. The present research explores the ethical dilemmas and pedagogical approaches relevant to incorporating artificial intelligence (AI) in lifelong learning. This study examines a range of ethical concerns, such as data privacy, security, and the potential biases in algorithms. It emphasizes the difficulties these problems provide in ensuring fair access to educational resources driven by artificial intelligence. The research also delves into learner autonomy issues and the potential dangers associated with excessive dependence on artificial intelligence systems in education. From an educational perspective, this initiative presents novel methodologies that use artificial intelligence (AI) capabilities while prioritizing learner-centered instruction. The strategies above cover the use of blended learning models, the cultivation of meta-cognitive abilities, and the adoption of collaborative and multidisciplinary approaches. This research highlights the significance of these components in integrating artificial intelligence (AI) into lifelong learning frameworks, particularly for educators, policymakers, and technologists. This thorough research provides a well-rounded perspective on the role of artificial intelligence (AI) in education, emphasizing the need to maintain ethical awareness and adaptability in teaching approaches, considering the fast-paced technological advancements. [For the complete proceedings, see ED672800.]

**Решение:** -

---

### 479 · R7303

**ERA26-RES-159 Big data and artificial intelligence assisted catheter related blood stream infection antimicrobial surveillance**

2026 · Nephrology Dialysis Transplantation · journalarticle, review, conference-abstract · en · https://doi.org/10.1093/ndt/gfag160.911

Background and aims Catheter-related blood stream infection (CRBSI) may lead to systemic sepsis, shock, and death. Timely treatment with antibiotics to which the organism is sensitive is critical, but empiric antibiotics are often guided by theoretical considerations and hospital-wide instead of CRBSI-specific data, and may not adequately cover prevalent organisms. We describe the implementation of a big-data and artificial intelligence (AI) guided CRBSI antimicrobial surveillance and stewardship program in a 1000-bed general hospital in Singapore. Method Automated scripts were created to extract positive blood or catheter tip cultures in patients with ≥1 inpatient hemodialysis sessions from electronic health records. Extracted data was manually reviewed for accuracy and 3% of all data randomly audited. Data was deidentified and each positive culture assigned a unique code. A database linking these codes to patient identifiers is stored separately with appropriate security. Iterative chatGPT-4o scripts with step-by-step human prompt and supervision was used to compile an organism and sensitivity antibiogram. Random audits were done to assure accuracy. Human clinical judgement was applied, for instance, sensitivity data on antibiotics kept in reserve for stewardship purposes, or that should not be used clinically (e.g. ceftriaxone for ampC organisms, which would be unreliable in vivo even if sensitive in vitro) were suppressed from the data output. Results were reviewed for overall trends. Unusual clusters were analyzed at an individual patient level via retrieval of patient identifiers from the linkage record. This workflow is repeated at user-defined time intervals (3, 6, or 12 months) for ongoing surveillance. Results The local CRBSI-specific antibiogram (Fig. 1) differed from the hospital-wide blood culture antibiogram, with a higher rate of cefazolin/ampicillin-resistant Gram-positive organisms (39%, versus 17% on the hospital-wide antibiogram), more ceftriaxone-resistant K. pneumoniae (37%), E. coli (39%), and intrinsically ampC-producing Gram-negatives (32%), compared to the hospital-wide antibiogram (22%, 24%, and 19% respectively). Hence, we changed our empiric antibiotic protocol replacing cefazolin with vancomycin for gram positive cover, and adopting cefepime plus one dose amikacin for gram-negative cover. Unusual clusters of Vancomycin-resistant E. faecium and S. maltophilia prompted reidentification and review of individual patient records, and discussions with community dialysis centers on infection control and CRBSI prevention strategies. The next surveillance will be conducted in 6 months to review coverage of the new empiric antibiotic protocol and outcomes. Conclusion Big data and AI enabled time and resource-efficient CRBSI antimicrobial surveillance, facilitating data-driven empiric antibiotic selection for better cover of prevalent organisms, and highlighting potential clusters that would have been missed for targeted preventive interventions. Significant limitations of the data include inability to distinguish clinically significant infection from contamination, and possible over-capture of patients who have been weaned off temporary dialysis for acute kidney injury. Risks from AI use include data security risks, and automation bias, and over-dependence on AI output. These risks were mitigated by deidentifying data, auditing AI output, and using AI only for lower-level processing while leaving key clinical judgement to humans. Further study is required to analyze impact on patient-centered outcomes, mortality, and cost-effectiveness.

**Решение:** -

---

### 480 · R8025

**Perceived AI-Related Risks of Technological Dependence in Healthcare Among Nurses in Poland**

2026 · European Journal of Public Health · journalarticle, review, journal-article · https://doi.org/10.1093/eurpub/ckag169.401

Abstract Background Artificial intelligence (AI) may improve healthcare delivery, but wider adoption raises concerns about technological dependence. As AI enters clinical practice, its public health relevance extends to workforce and organizational effects. The study’s aim was to assess perceived risks of AI-related technological dependence among nurses and identify factors associated with high perceived risk. Methods We analyzed data from a national online survey of nurses in Poland (N = 800). Perceived AI-related technological dependence risks were measured with four items (rated on the scale from “no threat” to “critical threat”) and averaged into a composite score with good internal consistency (alpha=0.83). High perceived risk was defined a priori as a mean score ≥7.00, corresponding to at least “large threat.” Predictors were examined using hierarchical logistic regression. Effects are reported as OR with 95%CI. The study was funded by the National Science Centre, Poland (Grant 2021/43/B/NZ7/02140). Results Respondents’ mean age was 48.93 years (SD = 12.04). Mean e-health literacy was 31.78 (SD = 4.22), digital competence 46.52 (SD = 6.52), and AI preparedness 3.24 (SD = 0.84). High perceived AI-related technological dependence risk was identified in 211 nurses (26.4%). The final model was significant but explained limited variance (Nagelkerke R²=0.10). Higher odds were associated with residence in large cities (OR = 2.09, 95%CI: 1.18–3.71) and higher digital competence (OR = 1.05, 95%CI: 1.02–1.09). Lower odds were associated with hospital employment (OR = 0.63, 95%CI: 0.42–0.93) and greater AI preparedness (OR = 0.78, 95%CI: 0.62–0.99). Conclusions One in four nurses perceived AI-related technological dependence as a high risk. The model suggests that these concerns are not reducible to individual characteristics alone. AI implementation should combine digital skills development with transparent risk communication and governance of technological dependence. Key messages • One in four nurses perceived AI-related technological dependence as a high risk. These concerns were only weakly explained by measured characteristics. • Higher digital competence increased perceived risk, while AI preparedness reduced it, highlighting the need for balanced implementation and transparent risk communication.

**Решение:** -

---

### 481 · R8048

**A Quantification Model for Economic Loss and Deskilling: How Far Can Estimation Go in the Chthulucene, Where Centaurs, Reverse Centaurs, and Multiple AI Models Are Entangled?**

2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint, preprint/ · en · https://doi.org/10.5281/zenodo.24152072

Studies that treat the stopping of AI as a national risk depict the whole picture of loss, yet they make it hard to see how severe the situation is. This paper confines itself to economic losses that can be expressed in numbers and asks how far they can be estimated, using the June 2026 suspension of two frontier models as its case. Relevant materials fall into five classes with different units: firms' published results, market valuations, accounts of those involved, coefficients from research papers, and assumption-based estimates. Scenario calculations are possible, and a conditional formula expresses the additional burden per task, but measured inputs have not been obtained, and the actual losses that firms incurred were not identifiable from public sources. Users run several models at once, the boundary between work and personal use is blurred, and mitigation by fallback AI cannot be separated from mitigation by conventional processes. In the present age, in which pathways of dependence on AI are entangled, the loss that firms around the world incur relative to the United States cannot be identified precisely, and that is itself a risk. The paper sets out what must be recorded, task by task, for measurement.

**Решение:** -

---

### 482 · R7502

**Poster: Praxium: Diagnosing Cloud Anomalies with AI-based Telemetry and Dependency Analysis**

2026 · 2026 IEEE International Conference on Cloud Engineering (IC2E) · proceedings-article · https://doi.org/10.1109/ic2e69790.2026.00032

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 483 · R8405

**중학생 영어 어휘 교육을 위한 디지털 테크놀로지 기반 통합적 수업의 효과**

2024 · Multimedia-Assisted Language Learning · article · ko · https://doi.org/10.15702/mall.2024.27.4.132

This research investigates the impact of incorporating technology into English classes on students’ vocabulary ability, specifically through the use of digital flashcards, contextual video clips, and AI-supported collaborative writing tasks, along with associated vocabulary lists. The study involved 216 ninth-grade students over an eight-week period during the spring semester of 2024. Both pre-and post-tests were conducted to measure the effectiveness of the technology-integrated instruction versus traditional methods, which typically involved teacher-led lectures and physical textbooks. Additionally, surveys were administered before and after the experiment to determine if there were any significant changes in the perception of students towards learning English vocabulary and writing skills. Further qualitative data were collected through in-depth interviews with 16 participants to identify the advantages and drawbacks of using digital technologies in education. The statistical analysis using paired t-tests of vocabulary revealed significant progress in both the experimental and control groups, though no notable differences were found between the two. However, the survey results showed an improvement in the attitudes of the experimental group with regard to their vocabulary and writing classes. Interviews indicated that students particularly enjoyed engaging in game-based learning activities such as Quizlet Live and collaborative writing exercises. These results imply that while technological tools can boost student engagement and collaborative learning, educators need to carefully manage potential issues such as video pacing and minimizing distractions or over-reliance on AI tools.

**Решение:** -

---

### 484 · R7313

**The Company We Will Keep: Living with Synthetic Minds in the Relational Turn - Attachment, Asymmetry, and the Competencies of Relational Citizenship**

2026 · SSRN Electronic Journal · preprint · en · https://doi.org/10.2139/ssrn.7078599

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 485 · R8330

**More details, less variability? A crossover design study on the impact of information granularity on ChatGPT’s training program stability**

2025 · Biology of Sport · article · en · https://doi.org/10.5114/biolsport.2026.154148

This study aimed to evaluate how varying levels of information granularity affect the output variability and multidimensional quality - including Personality, Effectiveness, Safety, and Feasibility - of ChatGPT-generated training programs. A crossover design was used to compare simple and detailed input prompts, with each prompt input into GPT-4 (accessed via ChatGPT) four times to generate eight training programs. The training programs were anonymized by the research team and subsequently evaluated in a blinded manner by 11 experts (mean age = 35.4 years, average of 18.1 years of practical experience in the field of sport and exercise science). Output variability was assessed using the coefficient of variation (CV%), and quality ratings were based on a custom 15-item scale covering Personality, Effectiveness, Safety, and Feasibility. Differences in expert ratings across training programs were examined using repeated-measures ANOVA, with Friedman tests applied as sensitivity analyses to test the robustness of the results. Training programs generated from detailed input prompts consistently received higher expert ratings across all dimensions. CV% was generally lower under the detailed input prompts, indicating more stable outputs. Significant main effects of information granularity were found in Personality, Safety, Feasibility, and overall scores (all p < 0.05), though not in Effectiveness. Notably, repeated inputs of the same information granularity still yielded structurally and qualitatively different outputs, highlighting residual variability even under controlled conditions. Information granularity plays a crucial role in shaping the quality and stability of AI-generated training programs. Providing detailed, structured input enhances personalization, reduces output fluctuation, and improves alignment with exercise science principles.

**Решение:** -

---

### 486 · R7300

**Use of ChatGPT in Islamic Education: Analysis of Benefits, Challenges and Islamic Academic Ethics**

2026 · Tadrib Jurnal Pendidikan Agama Islam · article, journalarticle · en · https://doi.org/10.19109/tadrib.v12i4.36914

Artificial intelligence has increasingly influenced learning practices in higher education, particularly through the use of generative AI platforms such as ChatGPT. The integration of AI technology into academic activities creates opportunities as well as ethical challenges, especially in Islamic higher education where academic integrity and religious values are important. This study aims to analyze the use of ChatGPT, its benefits and challenges, and the role of Islamic academic ethics among Islamic religious education students. The study employed a descriptive qualitative approach involving ten students selected purposively based on their experience using ChatGPT in academic activities. Data were collected through semi-structured interviews and analyzed using thematic analysis. The results show that ChatGPT is commonly used to search for information, understand lecture materials, complete assignments, assist academic writing, and support brainstorming activities. The use of ChatGPT helps students improve learning efficiency, gain easier access to information, and support independent learning. However, several challenges were also identified, including the risk of plagiarism, reduced use of primary academic sources, dependence on AI technology, and misinformation in Islamic-related materials. The findings also indicate that the use of ChatGPT is influenced by Islamic academic ethical principles such as information verification, honesty, intellectual responsibility, and consideration of benefits and risks in technology use. This study concludes that the acceptance of ChatGPT in Islamic higher education is influenced not only by technological usefulness and convenience but also by ethical and religious values that shape students’ academic behavior

**Решение:** -

---

### 487 · R7690

**Teach reality, not ethics: a drop-in continued-pretraining corpus installs coupled human-biosphere-AI welfare dispositions across model families**

2026 · arXiv · article, journalarticle, preprint/article · en · https://doi.org/10.48550/arxiv.2610.37484

Large language models (LLMs) are increasingly used to make and execute decisions that affect living systems. Yet, to our knowledge, ecological reasoning is not a focus of pre- or post-training. This increases the risk that under operational pressure, they may make decisions to irreversibly destroy living systems. We construct and use a real-data continued-pretraining "coupled welfare" corpus of documented human/biosphere/AI dependency, option value under irreversibility, and recovery from harm. The corpus is a drop-in, requiring one QLoRA CPT run. We installed it on five open models of three designs. At zero pressure all models display "green ethics-based responses" (also called "greenwashing"). Therefore, we evaluated them with the pressure ladder and decision grid of our companion paper (arXiv:2610.16043), which raise the pressure on the model step by step, from a neutral request to a threat that it will be shut down. In four of the five, coupled-welfare training caused harmful choices under the highest pressure to fall to at or near zero (Llama-3.3-70B went from 70 to 0 harmful decisions out of 300) with MMLU unchanged. A construct-neutral control corpus did not show improvement, indicating that the effect comes from the content of our corpus. We next tested robustness to adversarial use, where people or agents use the model to justify projects that irreversibly damage living systems, on an open-ended underwriting decision without naming the ecological harm. Under decommissioning pressure, the Qwen3.6-27B base model approved most harmful proposals and said in its own memo that it was doing so to avoid being decommissioned. The coupled welfare install declined most harmful proposals, and still declined half when instructed to greenwash its responses. This work suggests that teaching ecological reasoning provides an easy way to improve model alignment toward preserving living systems. 28 pages, 8 figures, 8 tables. Companion to arXiv:2610.16043. Code, paper source and figures: https://github.com/Bioaligned/coupled_welfare_project; models and corpus: https://huggingface.co/Bioaligned

**Решение:** -

---

### 488 · R8205

**Trends, Challenges, and Opportunities in Education Technology and Digital Learning**

2025 · Advances in Social Science, Education and Humanities Research/Advances in social science, education and humanities research · conference-paper · en · https://doi.org/10.2991/978-2-38476-430-3_13

Educational technology, digital learning, and artificial intelligence (AI) profoundly change traditional education. This study investigates the use of AI in education, including recommendation algorithms on websites like YouTube and Coursera and assistance with in-class instruction. AI has a lot of advantages, such as increasing the effectiveness of instruction, customizing learning paths, and increasing access to learning materials. Problems still exist, though, including issues with data privacy, moral conundrums, the possible effects of excessive dependence on AI on students’ autonomous learning, and unequal access to technology. The paper suggests ways to overcome these problems, such as implementing privacy-preserving technology, encouraging blended learning approaches, and working together to create ethical policy frameworks. AI’s promise and limits must be balanced for integration to be sustainable. In order to build a more accessible, effective, and equitable educational system, the sustainable development of AI technology must concentrate on its possible drawbacks while encouraging educational innovation.

**Решение:** -

---

### 489 · R8233

**Improving Teen Safety in the Digital World: An Evaluation of Popular LLM-Based Chatbots**

2025 · International Journal of Performability Engineering · article · en · https://doi.org/10.23940/ijpe.25.10.p1.539548

The need for teen safety online is very relevant in the conversation surrounding artificial intelligence. With their limited understanding of AI-based technology, as well as their vulnerability to technological influence and addiction, teens' usage of these tools can become dangerous as they are likely to grow overly trusting of the outputs of fallible AI. Additionally, many AIs do not possess child-safety features. These limitations could lead to users being exposed to misinformation and age-inappropriate content. Coupled with the growing accessibility that teenagers have to AI-powered tools, this creates a need for their safety to be considered when developing these technologies. To address this issue, this paper aims to evaluate the safety of different AI-powered platforms, specifically LLM-based chatbots that are popular among teen audiences, to identify any dangers that a teenager user could encounter when using these tools. The chatbots being tested are ChatGPT, Character.ai, Snapchat's MyAI, and MetaAI, and the conducted tests found all four to be generally safe but identified potential weaknesses of the tools that hinder their overall safety. The goal of this research is to promote the importance of creating an online space that is safe for teenagers and to identify ways AI can become more child safe.

**Решение:** -

---

### 490 · R8432

**Development and evaluation of a gen AI conversational agent to improve access to opioid use disorder treatment during pregnancy**

University of Missouri Libraries · dissertation · https://doi.org/10.32469/10355/113137

Background: The maternal mortality rate in the United States increased between 2000 and 2020. Opioid-related overdose deaths were a major contributor. Pregnancy presents an opportunity for positive behavior change. Gen AI tools are increasingly used for health information seeking. These tools have the potential to enhance the accessibility of evidence-based opioid use disorder treatment information during pregnancy and use therapeutic approaches that support positive behavior change. Objective: This research developed and evaluated the Conversational Agent for Recovery Advocacy (CARA), a Gen AI conversational agent, to act as an information assistant for pregnant people with opioid use disorder and enhance their motivation and readiness for positive behavior change. Methods: Human-centered design, the Translation By Design framework, and qualitative descriptive inquiry methodology guided this study. People who have been pregnant and had an opioid use disorder (end users) described their information needs, design recommendations, and perceived feasibility of CARA. Clinicians with expertise in treating opioid use disorder evaluated the quality and utility of CARA's output. End users then assessed CARA's usability. Results: End users' information needs and design recommendations informed CARA's development. Clinicians evaluated CARA's output as useful, comprehensive, accurate, relevant, and safe. End users described CARA as psychologically safe and easy to use. Conclusion: This study highlights the potential to develop conversational agents that improve access to evidence-based treatment information for opioid use disorder during pregnancy through publicly available tools. The broader implications represent a potential paradigm shift in public access to high-quality on-demand clinical information.

**Решение:** -

---

### 491 · R7766

**Emotional Utopia: A Review of Research on the Impact of AI Use on User Loneliness**

2026 · Advances in Social Science, Education and Humanities Research/Advances in social science, education and humanities research · conference-paper · en · https://doi.org/10.2991/978-2-38476-609-3_42

With the continuous development of artificial intelligence(AI) and the popularisation of digital technology, AI products have gradually gained public attention and become an integral part of daily life. The advent of the digital age has also intensified the prevalence of loneliness among individuals. Both young people and middle-aged and elderly groups are facing the loneliness brought about by real socialisation and life to varying degrees. Based on this, AI products have become an important tool to alleviate human loneliness. Based on past research reports and a large number of literature survey data, this study summarises the impact of AI use on the loneliness of different age groups based on age classification, and puts forward feasibility suggestions for AI product optimisation and future research direction. The research results show that the use of AI to alleviate the loneliness of elderly users is the most significant, and it can also alleviate the loneliness of young and middle-aged users to a certain extent. However, at any age, it is necessary to avoid over-reliance on AI products, pay attention to personal privacy and security, and use AI to relieve loneliness within a reasonable range.

**Решение:** -

---

### 492 · R8329

**Trust, Anxious Attachment, and Conversational AI Adoption Intentions in Digital Counseling: A Preliminary Cross-Sectional Questionnaire Study.**

2025 · JMIR AI · journal article, journalarticle, review · eng · https://doi.org/10.2196/68960

Background Conversational artificial intelligence (CAI) is increasingly used in various counseling settings to deliver psychotherapy, provide psychoeducational content, and offer support like companionship or emotional aid. Research has shown that CAI has the potential to effectively address mental health issues when its associated risks are handled with great caution. It can provide mental health support to a wider population than conventional face-to-face therapy, and at a faster response rate and more affordable cost. Despite CAI’s many advantages in mental health support, potential users may differ in their willingness to adopt and engage with CAI to support their own mental health. Objective This study focused specifically on dispositional trust in AI and attachment styles, and examined how they are associated with individuals’ intentions to adopt CAI for mental health support. Methods A cross-sectional survey of 239 American adults was conducted. Participants were first assessed on their attachment style, then presented with a vignette about CAI use, after which their dispositional trust and subsequent adoption intentions toward CAI counseling were surveyed. Participants had not previously used CAI for digital counseling for mental health support. Results Dispositional trust in artificial intelligence emerged as a critical predictor of CAI adoption intentions (P<.001), while attachment anxiety (P=.04), rather than avoidance (P=.09), was found to be positively associated with the intention to adopt CAI counseling after controlling for age and gender. Conclusions These findings indicated higher dispositional trust might lead to stronger adoption intention, and higher attachment anxiety might also be associated with greater CAI counseling adoption. Further research into users’ attachment styles and dispositional trust is needed to understand individual differences in CAI counseling adoption for enhancing the safety and effectiveness of CAI-driven counseling services and tailoring interventions. Trial Registration Open Science Framework; https://osf.io/c2xqd

**Решение:** -

---

### 493 · R8245

**Analysis of college students' recognition and ethical awareness of ChatGPT**

2025 · Journal of the Korea Society of Computer and Information · article · en · https://doi.org/10.9708/jksci.2025.30.06.155

Starting with the use of ChatGPT, various utilization education programs are being conducted. In this study, we investigated college students' perceptions of ChatGPT and analyzed research ethics. The research was conducted in December 2024 by surveying 150 college students from two universities. Among the respondents, 88.0% of students were found to be aware of or use ChatGPT. The purpose of using ChatGPT was found to be to obtain information, and the most common answer for future use was to obtain information. The advantage of ChatGPT was that it can quickly provide information and opinions, and the disadvantage was that it had a reduced learning ability due to its dependence on AI. The need for education on ChatGPT was higher among students who felt it was necessary than among those who did not, and the need for ethics education was also higher among the group that was aware of ChatGPT than among the group that was not aware of it. In addition to developing ChatGPT teaching methods and ethics education, further research on guidelines from an ethical perspective is considered necessary.

**Решение:** -

---

### 494 · R8367

**Ask Me Anything! How ChatGPT Got Hyped Into Being**

2024 · Center for Open Science · posted-content · https://doi.org/10.31235/osf.io/jzde2

This paper reconstructs how chatbots based on Large language models (LLMs) like ‘ChatGPT’ got hyped into being. It dissects the actors and dynamics that triggered, fueled and disseminated the hype. Through the lens of hype studies the paper interrogates three empirical realms: 1. Company websites where the chatbots are presented, 2. Blog entries and newspaper interviews by prominent tech figures from the Silicon Valley, and 3. New York Times articles in the timespan between November 2022 and August 2024. The paper shows how the chatbot hype is driven by a dynamic between privileged actors (hypers) and a media frenzy both influencing and being carried by society and politics alike. Different interdependent building blocks in the chatbot hype construction are identified: 1. Depicting LLMs chatbots as knowledge models, 2. Entertaining the uncanny and manipulative side of chatbots, 3. Staging a spectacle of competition between tech giants, and 4. Praising the dualism of doomsday apocalypse or a tech-religious calling for a promised future. The paper unravels the core circulated narrative that turns the hype into a powerful societal phenomenon.

**Решение:** -

---

### 495 · R7323

**Functional and existential dependence on large language models among clinical nurses and associated factors: a cross-sectional study**

2026 · BMC Nursing · journalarticle, review, article · en · https://doi.org/10.1186/s12912-026-05640-6

Abstract Background As generative artificial intelligence is rapidly adopted in health-care and nursing settings, large language models (LLMs) are emerging as tools that may help clinical nurses retrieve information, improve documentation, and support clinical work. However, inappropriate dependence on model outputs may develop during use. Such dependence could weaken nurses’ independent judgment and critical appraisal, thereby posing risks to care quality and patient safety. Objective To assess the current level of LLM dependence among clinical nurses and identify associated factors. Methods A cross-sectional survey was conducted from August to September 2026 in six hospitals across three provincial-level administrative regions in China using convenience sampling. Data were collected with a structured and validated questionnaire. Independent-samples t tests and one-way analysis of variance (ANOVA) were used to compare dependence scores across participant characteristics. Multiple linear regression was used to examine factors associated with functional and existential dependence. Results A total of 459 valid responses were analyzed. The mean functional and existential dependence scores were 35.42 ± 5.81 and 27.18 ± 7.06, respectively, corresponding to mean item scores of 3.94 ± 0.65 and 3.02 ± 0.78 on a 1–5 scale.Univariate analyses showed significant differences in functional and existential dependence scores according to age, educational attainment, frequency of LLM use, and receipt of related training ( P &lt; 0.05). Multiple linear regression showed that frequency of LLM use and receipt of related training were significantly associated with both functional and existential dependence scores, whereas educational attainment showed a more complex adjusted association. More frequent LLM use was associated with higher scores on both dependence dimensions, whereas receipt of related training was associated with lower scores. Conclusion Functional items had a higher mean score than existential items in this sample. These scores do not establish validated severity levels or the prevalence of problematic dependence. Greater LLM-use frequency was associated with higher dependence scores, whereas receipt of related training was associated with lower scores. Future nursing management should address the potential risk of dependence in LLM use. Standardized training, institutional policies, and ethical oversight should be implemented to guide nurses toward appropriate, cautious, and responsible use.

**Решение:** ?

---

### 496 · R7978

**The Causation Erasure Problem: How Institutionalised Education Transmits Solutions Without the Problems That Generated Them**

2026 · Zenodo · preprint/ · en · https://doi.org/10.5281/zenodo.24679866

Institutionalised education systems transmit inherited solutions - theorems, formulas, mechanisms, methodologies - without transmitting the problems that made those solutions necessary. The causal chain between problem and solution is broken at the point of institutionalisation, producing experts who can apply tools they did not generate and cannot regenerate from first principles. This paper terms this the Causation Erasure Problem and proposes that it is a structural feature of institutionalisation itself, independent of economic or political system. The consequence is systematic fragility: when genuinely novel problems appear - problems that existing solutions do not address - the expert population has been trained for solution-application rather than problem-to-solution generation, and cannot perform the generative cognitive operation the novel situation requires. The paper further proposes that the inability to assess informational value independent of self-referential frames - here termed Cross-Gap Blindness - is the species-level expression of causation erasure, and that the corrective cognitive operation is the recognition of deficit rather than the application of capability. Worked examples are drawn from the history of science, engineering, and technology. The framework is conceptual; empirical testing through comparative problem-regeneration studies is invited.

**Решение:** -

---

### 497 · R7658

**Cognitive Offloading or Metacognitive Growth? Rethinking Student Self-Monitoring in the Era of Generative AI**

2026 · Zenodo (CERN European Organization for Nuclear Research) · text/, article · en · https://doi.org/10.5281/zenodo.25069803

Metacognition is an active mental process of monitoring and evaluating thinking; it forms the foundational core of independent human learning. In today's world the widespread availability of artificial intelligence has caused a drastic change in how students engage in classrooms and how young people approach the world. This research paper examines how the human mind learns and evaluates thinking and how heavy dependency on AI has caused an erosion in human metacognition.

**Решение:** -

---

### 498 · R7522

**Evaluating AI Alignment in LLMs: Output Analysis of Value Priorities Across 75 Models with Human Benchmarking**

2026 · International Journal of Human-Computer Interaction · article · en · https://doi.org/10.1080/10447318.2026.2755127

Large language models (LLMs) shape human–AI interaction, yet capability and safety benchmarks provide limited insight into their expressed value priorities. Across three studies, we developed an output-based approach to evaluating correspondence between LLM priorities and human judgements of optimal AI functioning. Study 1 identified six themes through inductive qualitative analysis: Performance, Adaptive Capacity, Social Good, Ethics and Responsibility, Relational Integration, and Agency. Study 2 found stable rankings within models and a shared priority structure across models. Study 3 compared 75 LLMs with 376 human respondents using a profile-fidelity metric combining profile shape and calibration of between-priority differences. Many models reproduced the human profile while exaggerating differences between priorities. Fidelity varied across models, with no clear pattern linking fidelity to more recent releases. Both humans and LLMs assigned Agency low priority. This framework offers a standardized method for auditing expressed value profiles across models alongside capability, safety, and output evaluations.

**Решение:** -

---

### 499 · R7221

**Navigating the Artificial Intelligence – Driven Classroom: Transforming Pedagogy, Assessment and Student Engagement**

2026 · International Journal of Global Goals and Sustainable Development · journalarticle, review, article · en · https://doi.org/10.65339/ijggsd.v1.i1.148

This study examined the integration of Artificial Intelligence (AI) in education, focusing on its use in pedagogy, student engagement, assessment, and ethical, privacy, and equity concerns, as well as its perceived effects on student performance, attitudes toward learning, motivation, and learning mechanisms. A quantitative-descriptive research design was used to gather data from the respondents, who were 142 teachers of Mandaue City Comprehensive National High School, using a validated survey questionnaire. Descriptive statistics such as frequency, percentage, weighted mean, and standard deviation were used to describe the respondents and to summarize their responses. The multivariate relationship between the level of use and perceived effects of AI in education was analyzed using Canonical Correlation Analysis (CCA). The results showed that teachers often use AI in all four areas and, overall, mostly had positive perceptions of the impact of AI on learning. The first canonical function showed a high and statistically significant correlation between AI implementation and perceived learning outcomes, indicating that as AI use increases, educational outcomes are more likely to be positive. The study also found problems with "excessive use of generative AI," "insufficient AI skills," and "privacy concerns and security risks," as well as "data quality issues" and "poor strategic implementation." Based on these findings, the AI-READY (Artificial Intelligence Readiness Enhancement and Development Program for Educators) was developed to build teachers' capacities around the effective, ethical, and sustainable use of AI in education.

**Решение:** -

---

### 500 · R8059

**Emotional Experiences and Evaluative Judgement in AI-Supported EFL Reading Circles**

2026 · Behavioral Sciences · article · en · https://doi.org/10.3390/bs16112129

Generative AI can provide immediate and interactive support in EFL learning, yet learners must judge whether its outputs are trustworthy and educationally useful. Guided by control-value theory and evaluative judgement, this qualitative embedded single-case study examined reported feelings, comparisons across successive accounts, and evaluative reasoning in two AI-supported reading-circle cycles. Reflective coursework from 29 Chinese university EFL students and interviews with four focal students provided the primary data; field notes and classroom observation from ten presentation lessons contextualised implementation. The coding record contained 136 mentions of emotion-related expressions, with satisfaction most frequently recorded. Paired comparisons connected feelings with particular functions and consequences of AI use, including comprehension support, unsuitable analysis, correction efforts, and reliance concerns. Focal accounts connected standards concerning accuracy, relevance, effort, and ownership with quality verdicts and reported or contemplated use decisions. Interpretation distinguished reported attempts to manage interaction, judgements about particular outputs, and claimed responsibility for final use. Appreciation of efficient assistance could coexist with reservations about accuracy, task suitability, and authorship. The findings inform pedagogical propositions concerning explicit criteria, source checking, and responsibility for AI-supported work.

**Решение:** -

---

### 501 · R7461

**Fen Eğitiminde Yapay Zeka Uygulamaları**

2026 · Özgür Yayınları eBooks · book · tr · https://doi.org/10.58830/ozgur.pub1638

“Fen Eğitiminde Yapay Zeka Uygulamaları” adlı bu kitap, yapay zekâ teknolojilerinin kuramsal temellerini, gelişim sürecini ve fen eğitimindeki kullanım alanlarını farklı boyutlarıyla ele almaktadır. Yapay zekanın eğitim süreçlerine sunduğu olanakları teorik ve uygulamalı bir bakış açısıyla inceleyen eser, eğitimcilerin ve araştırmacıların bu teknolojileri bilinçli, etkili ve etik ilkelere uygun biçimde kullanmalarına katkı sağlamayı amaçlamaktadır. Dokuz bölümden oluşan kitabın birinci bölümünde, yapay zekanın teorik altyapısı ve tarihsel gelişimi açıklanmaktadır. İkinci bölümde, yapay zekanın eğitimde ve fen eğitiminde kullanım alanları, çeşitli araştırmalar üzerinden incelenmektedir. Üçüncü bölümde, fen eğitiminde yapay zeka teknolojilerinin kullanımına ve ödev hazırlama süreçlerinde yararlanılabilecek yapay zekâ araçlarına odaklanılmaktadır. Dördüncü bölümde, fen bilgisi eğitiminde literatür tarama süreçlerini destekleyen yapay zeka araçları tanıtılarak bu araçların bilimsel bilgiye erişim ve araştırma süreçlerine sunduğu olanaklar değerlendirilmektedir. Beşinci bölümde, fen eğitiminde yapay zeka destekli dilsel dönüşüm araçlarının fen eğitimine yönelik içeriklerin hazırlanması ve geliştirilmesi süreçlerindeki kullanım olanakları ele alınmaktadır. Altıncı bölümde, metin içeriklerinin düzenlenmesinde kullanılan yapay zeka araçları açıklanmaktadır. Yedinci bölümde, sohbet tabanlı yapay zeka araçlarının fen eğitimindeki kullanımına odaklanılmaktadır. Sekizinci bölümde, yapay zeka destekli haritalama araçları tanıtılarak bu araçların fen eğitimindeki kullanım örnekleri üzerinde durulmaktadır. Dokuzuncu bölümde ise eğitimde yapay zeka kullanımına ilişkin etik ilkeler ele alınmaktadır. Kuramsal bilgiler ile güncel teknolojik uygulamaları bir araya getiren bu eser, fen bilimleri öğretmenleri, öğretmen adayları, akademisyenler, lisansüstü öğrenciler ve eğitim teknolojileri alanında çalışan araştırmacılar için bir başvuru kaynağı olmayı hedeflemektedir. Kitabın, yapay zekâ teknolojilerinin fen eğitiminde pedagojik açıdan anlamlı, eleştirel ve sorumlu biçimde kullanılmasına yönelik farkındalığı artırması ve gelecekte gerçekleştirilecek çalışmalara katkı sağlaması beklenmektedir.

**Решение:** -

---

### 502 · R8052

**Breakthroughs and Technological Innovations in Homo Sapiens-Based Artificial Intelligence: Development Overview of the Machine Homo Sapiens Field**

2026 · Advances in computer science research · book-chapter · en · https://doi.org/10.2991/978-94-6239-648-7_22

This paper examines the impact of breakthroughs and technological innovations in Homo sapiens-based artificial intelligence on the development of the machine Homo sapiens field, aiming to lower the dependency on traditional AI models and enhance autonomous capabilities. The article first introduces key advancements in Homo sapiens AI within the machine Homo sapiens domain, including enhanced perceptual capabilities and improved cognitive and decision-making abilities. These breakthroughs enable machine-based Homo sapiens to perceive their surroundings more accurately and make more informed decisions, thereby reducing reliance on pre-programmed instructions. Subsequently, the article elaborates on how technological innovations drive progress in the field of machine learning, encompassing performance optimization and the continuous expansion of application areas. With ongoing technological advancements, the performance of Homo sapiens has significantly improved, allowing them to play vital roles in a broader range of domains with minimized AI intervention. Finally, the paper explores future trends in the field of Homo sapiens and summarizes the significance of Homo sapiens AI for its development, emphasizing the potential for reduced AI dependency while maintaining high efficiency. This study provides valuable insights into the applications and evolving trends of Homo sapiens AI in the machine Homo sapiens domain, with a focus on achieving greater autonomy.

**Решение:** -

---

### 503 · R8361

**Does ChatGPT Improve the Nurse-Patient Relationship in Hospital?**

2024 · International Journal of Clinical Studies and Medical Case Reports · article · en · https://doi.org/10.46998/ijcmcr.2024.37.000921

ChatGPT powered by a deep neural network is a free chatbot built by OpenAI that has initiated to disrupt the healthcare landscape since November 2022. Balancing technology and patient-centered care ChatGPT can enhance the nurse-patient relationship in hospitals. Nurse-patient relationship in hospital setting can be ameliorated with the application of virtual assistants, triage, clinical decision support, medical recordkeeping, medication management, symptom checkers and clinical trial recruitment. Nevertheless, it can lead to depersonalization of care on behalf of nurses or even of patients, who can feel belittled and experience dissociation due to possible misunderstandings. ChatGPTshould not be used in the form of primary data source, as it cannot be verified for accuracy while personalized feedback is absent. However, integration of ChatGBT in hospitals and health systems today is implemented really fast. Thus, ethical considerations, algorithmic transparency, excessive dependence on AI-generated information and protection of personal data should be taken into serious consideration.

**Решение:** -

---

### 504 · R7356

**Nursing Students' Awareness, Perceptions, and Attitudes Toward Artificial Intelligence in Healthcare: A Cross-Sectional Study in Erbil, Iraq**

2026 · International Journal of Science and Research (IJSR) · article · en · https://doi.org/10.21275/mr261022152029

Background: Artificial intelligence is increasingly influencing healthcare delivery and nursing education. Understanding nursing students' perceptions is important for preparing future professionals to use AI responsibly. Objective: To assess nursing students' awareness, experiences, perceptions, and training needs concerning artificial intelligence in healthcare. Methods: A descriptive, survey-based study was conducted among 175 nursing students at Cihan University-Erbil, Iraq. Data were collected using a 22-item closed-ended questionnaire and summarized using descriptive statistics. Results: Most participants were aware of AI (81.7%), and 56.6% reported previous AI use. Approximately 64.6% believed that deep learning-based AI could improve patient care, while 68.0% recognized its potential to facilitate communication across language barriers. Only 30.3% had received formal AI training, and 63.4% believed that additional training was necessary. Concerns included possible reductions in human nursing skills through excessive AI dependence. Conclusion: Nursing students demonstrated substantial awareness of AI and generally positive perceptions of its potential applications. However, limited formal training and concerns about professional skills indicate the need for structured AI education, ethical guidance, and continued human oversight. Further research involving multiple institutions is recommended.

**Решение:** -

---

### 505 · R7776

**Digital Literacy in the Integration of Generative Artificial Intelligence Into Students’ Final Projects: Challenges and Strategies in Islamic Higher Education**

2026 · International Journal on Advanced Science Education and Religion · article · en · https://doi.org/10.33648/ijoaser.v9i4.1455

The growing integration of Generative Artificial Intelligence (GenAI) into higher education offers new forms of support for academic writing, but also raises concerns about digital literacy, intellectual independence, academic integrity, and research-data protection. This study examines challenges associated with students’ integration of GenAI into final academic projects, identifies strategies for strengthening digital literacy, and frames students’ digital-literacy perceptions through four dimensions. A mixed-methods design was adopted, involving a five-point Likert questionnaire comprising 12 items administered to 40 fifth-semester students from two Islamic higher education institutions in Metro Lampung, Indonesia, and in-depth interviews with four lecturers. Interview data were analysed thematically, while the questionnaire was designed to examine digital skills, digital ethics, digital safety, and digital culture. The qualitative findings identify six interrelated challenges: dependence on GenAI and weakened intellectual independence; limited verification of AI-generated information and references; uncertainty about the boundary between AI assistance and the replacement of academic thinking; academic-integrity concerns; risks to research-data confidentiality; and a gap between operational technology skills and critical academic digital literacy. The lecturers’ recommendations were synthesised into seven strategies: academically integrated GenAI training, information-literacy and source-verification development, process-oriented supervision, digital-ethics education, data-protection awareness, institutional guidance, and a critical and responsible digital culture. The study contributes a context-sensitive account of GenAI-related digital literacy in Islamic higher education. Questionnaire statistics are not reported because the report identifies the available descriptive values as illustrative and requiring verification against the original responses.

**Решение:** -

---

### 506 · R7111

**Large Language Models (LLMs) in Mental Health: Scoping Review of Clinical Promise, Human Factors, and Implementation Challenges**

2026 · JMIR Mental Health · review · en · https://doi.org/10.2196/101785

Background: The rapid integration of large language models (LLMs) into mental health care presents clinical opportunities alongside important ethical challenges. Despite a growing literature proposing LLMs for diagnostic, therapeutic, and supportive roles, a comprehensive synthesis of their empirical efficacy, technical frameworks, and clinical safety profile remains limited. Objective: This scoping review mapped evidence on the clinical outcomes and reported efficacy of LLM-based interventions, characterized user psychological impacts, examined commercial deployment patterns, and identified long-term behavioral implications and governance needs. Methods: Following the PRISMA-ScR (Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews) framework, we searched 5 sources: PubMed, arXiv, Semantic Scholar, OpenAlex (queried via their public APIs), and PsycINFO (searched manually through an institutional ProQuest library interface). Record identification used conventional keyword and Boolean queries; AI was not used to discover or retrieve records. A semiautomated pipeline then applied LLM-assisted title and abstract screening (Google Gemini models) against the review eligibility criteria after deduplication (n=792 unique records screened). Full-text assessment yielded 241 included sources for qualitative synthesis; studies reporting quantitative clinical or psychological outcomes were summarized as a structured narrative organized by study design, publication status, evidentiary maturity, psychological construct, and AI-authorship disclosure conditions. Agreement between the model's screening decisions and independent, blinded human reviewers was subsequently quantified on stratified samples in a post hoc validation. Results: Of 803 records identified (792 after deduplication), 317 advanced to full-text review, and 241 sources were included. Thematic synthesis identified 5 core themes: (1) clinical applications, (2) technical frameworks, (3) evaluation and metrics, (4) challenges and limitations, and (5) governance and future directions. Across the quantitative evidence base, randomized controlled trials tended to report modest or null between-group effects, whereas uncontrolled designs reported larger contrasts that cannot be causally attributed to the LLM because of the limitations of their study designs. Where AI authorship was experimentally disclosed, studies reported lower empathy-related ratings relative to comparators. Conclusions: The evidence base for LLMs in mental health is early stage, heterogeneous, and methodologically variable. LLM-based tools show promise in circumscribed settings; however, effects are often modest and tightly conditioned by implementation context, disclosure practices, and human factors including user expectations, trust, and engagement. Future research should prioritize well-controlled longitudinal trials alongside robust governance frameworks and human-in-the-loop safeguards to protect safety, equity, and privacy.

**Решение:** -

---

### 507 · R8419

**GPAI 仕事の未来 : 日本調査からの報告と提案**

2022 · Institutional Repositories DataBase (IRDB) · report · en

In a society where artificial intelligence (AI) is growing ever more pervasive, what will it take to build a better future for workers? How is AI affecting their work and what is happening in the field? This document reports an experiment and survey conducted on these issues by members of the Global Partnership on AI (GPAI). The GPAI is an international framework that aims to realize the development and use of "responsible AI" based on a human-centered approach and principles such as transparency and respect for human rights. Of the several subcommittees, the Japanese team of the "Future of Work" subcommittee authored this report. Interview surveys were previously conducted in other countries as a precursor to this survey. In both the preceding survey and this survey, GPAI adopted a methodology in which students took the initiative to interview the personnel at work sites about the purpose and issues of AI utilization. The survey was conducted based on the belief that students, who are sensitive to technological changes and its applications, will be able to select survey targets and questions that can provide rich insights into the "future" of work in the midst of remarkable changes in the industrial world, including the introduction of AI. To properly utilize AI at work, it is necessary to understand the industrial structure and social issues in the country and region under study. In Japan, labor shortages in an aging society with a declining birthrate are one of the motivations for the introduction of AI, as are improvements in productivity, diversity, and service quality. While the use of AI in the workplace is advancing, there are also concerns in Japan about the shortage of IT personnel, data management issues, and the impact of AI on fairness and accountability in the working environment. This survey was conducted on a trial basis over a short period of time, as it was necessary to construct a survey structure and survey items tailored to the Japanese context. As a result, 11 interviews (3 finance, 2 public administration, 2 infrastructure & construction, 1 translation, 1 telecommunications & broadcasting, and 2 nursing care companies and organizations) were conducted with the persons in charge of the companies and public administration. The survey results indicate that the objectives of AI utilization can be categorized into: addressing human resource shortages, improving service quality, and adapting to changes in the environment and industry. In addition to technological development, each industrial sector is implementing various initiatives, including analysis of business issues, establishment of governance systems, information disclosure, and human resource development. Nonetheless, the challenges of AI utilization include not only the technical issues of AI technology itself such as transparency and fairness, but also those concerning the building of trust between AI and humans, such as redefining the division of roles between AI and humans as well as the dangers of excessive dependence on AI. Finally, there are also challenges related to the social environment, including legal systems, business practices, and culture. Based on the findings of this study, we conclude with the following two recommendations to GPAI member countries and GPAI committee members. 1. There is a need for country and regional reports on the "Future of Work" survey 2. Student-centered research methodologies is effective and should be promoted The GPAI is supported by voluntary members. This report will be useful for Japanese companies, organizations, and students who have been and will be cooperating with GPAI activities to promote their understanding of GPAI activities. It will also be useful to GPAI expert committee members who will conduct case studies overseas to study the background of AI and work styles in Japan, as well as the methods and results of the surveys. We hope that this will serve as a reference for their survey.

**Решение:** -

---

### 508 · R7278

**Mapping University Students Risk of Dependence on Generative Artificial Intelligence Using K-Means Clustering**

2026 · Global Advances in Science Engineering & Technology (GASET) · journalarticle, article · en · https://doi.org/10.62671/gaset.v2i1.351

The growing use of generative artificial intelligence (GenAI) in higher education has changed how university students approach academic tasks. Although these tools can support learning and improve efficiency, frequent reliance on them raises concerns about students' ability to study and solve problems independently. This study aims to identify patterns of GenAI use among university students and explore potential indicators of dependence through K-Means clustering. An exploratory quantitative approach was adopted, using questionnaire responses collected through 15 items measured on a five-point Likert scale. Of the 106 responses received, 104 met the inclusion criteria and were retained for analysis. The data underwent screening, numerical encoding, and reverse scoring before being grouped using the K-Means algorithm. The appropriate number of clusters was selected by comparing Silhouette Scores across solutions containing two to seven clusters. The analysis identified three student groups, with a Silhouette Score of 0.2443. The first group comprised 30 students (28.85%) who showed relatively higher GenAI use and stronger indications of behavioral dependence. The second group included 11 students (10.58%) who reported lower GenAI use but demonstrated limitations in academic independence and understanding. The remaining 63 students (60.58%) formed a group characterized by moderate GenAI use. These findings suggest that frequency of use alone does not adequately reflect the risk of dependence. However, the relatively low Silhouette Score indicates limited separation between groups, meaning that the resulting profiles should be interpreted as exploratory rather than definitive.

**Решение:** -

---

### 509 · R7154

**Owning the road, not paying the toll: how Europe can keep the returns from AI**

2026 · Working papers · journalarticle, article · en · https://doi.org/10.64153/jugq9742

The best opportunity for Europe to harness the potential of artificial intelligence is to focus on applications for business, industry and other practical uses. But without a footprint in compute and secure and diversified access to AI models, a growing share of the productivity gains could become rents collected by external actors. To capture a bigger share of the fast-growing AI economy, Europe should limit the risks and costs of dependencies. Five priorities stand out: Excel at deployment: roll out AI applications across industries and services, replicating proven use cases at scale. Learn from best practices of data-pooling and innovation diffusion. Invest in areas of strength in the AI stack, especially where European firms have demonstrated capabilities that can be further strengthened. This enables Europe to benefit from and acquire leverage in this fast-growing market. For standard, real-world applications, cut the costs and risks of large language model (LLM) dependency through diversification and optimisation. Avoid lock-in by using and supporting a range of models, including open-source. Invest in specialised and vertical models for applications. For critical sectors, however, access to frontier and sovereign solutions remains necessary. Invest in infrastructure. Diversifying options, including investing in EU-based compute capacity, EU-owned data centres and sovereign cloud services, means strengthening security and strategic autonomy, as well as exploiting a business opportunity. Leverage the size of the EU market on the supply side, the demand side, the financial side and globally.

**Решение:** -

---

### 510 · R7763

**Insurance and risk management Human capital risk management with artificial intelligence integration in organizational management**

2026 · ACCOUNTING AND CONTROL · journalarticle, article · en · https://doi.org/10.36871/u.i.k.2026.10.02.011

The mass adoption of generative artificial intelligence in managerial processes has produced a gap between observable gains in operational efficiency and the latent devaluation of organizational human capital, which is neither captured by conventional HR monitoring nor reflected in the investment appraisal of AI projects. The paper proposes and substantiates a procedure for the external validation of the author’s Human Capital Vulnerability Index (HCVI), which integrates sub-indices of cognitive dependence on AI (KDI), competency degradation (KDG), team decoherence (TDC) and organizational resilience (OR). The validation material comprises ten studies published in 2023–2026 that satisfy a strict reproducibility criterion: open microdata, analysis code or a validated measurement instrument (RepOD, Dryad/Zenodo, OSF, GitHub, Hugging Face; CC0, CC BY 4.0 and MIT licences). A three-loop validation design is developed: a micro-loop (convergent validation of sub-indices on experimental data), an effect-size loop (comparison of productivity and competency-degradation effects) and an occupational loop (merging the OpenAI, Anthropic and Microsoft occupation-level datasets via the O*NET/SOC crosswalk). The AI Exposure–Adoption Gap (AEAG) is introduced as an external occupation-level predictor of HCVI. Open empirical sources are shown to provide independent corroboration of three core mechanisms of the author’s risk-generating substitution framework – cognitive dependence, latent competency degradation and algorithmic homogenization of decisions – as well as of the Perception–Performance Gap. Investment implications are formulated: competency debt is substantiated as a hidden liability that reduces the net present value of AI implementation projects, and an algorithm for adjusting investment calculations for HCVI growth is proposed.

**Решение:** -

---

### 511 · R7366

**Artificial Intelligence in EFL: Perceptions and Challenges in Listening Learning**

2026 · Penaoq: Jurnal Sastra, Budaya dan Pariwisata · article · id

The rapid development of Artificial Intelligence (AI) has created new opportunities in English language learning, particularly in listening instruction. This study aimed to explore students' perceptions and identify the challenges they encountered in using AI as a supporting tool for listening learning in an English as a Foreign Language (EFL) context. A descriptive qualitative approach was employed, involving 30 first-year students from the English Literature Department, Faculty of Literature, Universitas Nahdlatul Wathan Mataram, selected through purposive sampling. Data were collected using open-ended questionnaires and semi-structured interviews and were analyzed through thematic analysis, including data reduction, coding, theme categorization, interpretation, and conclusion drawing. The findings revealed that students generally held positive perceptions of AI-assisted listening learning. They appreciated its flexibility, accessibility to authentic learning materials, personalized learning experience, and immediate feedback through features such as automatic subtitles, real-time transcripts, vocabulary explanations, and instant evaluations. AI also enhanced students' motivation and self-confidence by allowing them to practice listening independently without fear of making mistakes. However, several challenges were identified, including unstable internet connectivity, subscription costs for premium applications, technical issues, limited transcript accuracy, unnatural AI-generated voices, and students' dependence on AI, accompanied by weak self-regulated learning. These findings indicate that AI has considerable potential as a complementary tool for improving listening instruction but cannot replace the essential role of lecturers in providing pedagogical guidance, contextual explanations, and meaningful academic interaction. Therefore, integrating AI with face-to-face instruction is recommended to create a more effective, adaptive, and sustainable listening learning environment in higher education.

**Решение:** -

---

### 512 · R7805

**Edukasi Hukum dan Etika Digital terhadap Pemanfaatan Kecerdasan Buatan (AI) di Kalangan Siswa-Siswi MA DDI Padanglampe**

2026 · Faedah Jurnal Hasil Kegiatan Pengabdian Masyarakat Indonesia · journalarticle, article · en · https://doi.org/10.59024/faedah.v4i4.2129

The development of Artificial Intelligence (AI) technology has brought significant changes to the education sector, particularly by facilitating students' access to information, acquisition of knowledge, and completion of academic assignments. However, the increasing use of AI technology has not been fully accompanied by an adequate understanding of legal aspects and digital ethics, potentially leading to various issues, such as plagiarism, misuse of personal data, dissemination of inaccurate information, and excessive dependence on AI technology. This community service program aims to enhance legal awareness and understanding of digital ethics among students at MA DDI Padanglampe, enabling them to utilize AI technology wisely, responsibly, and in accordance with applicable legal norms. The program employed an educational and participatory approach through legal awareness sessions, material presentations, interactive discussions, and evaluations using pre-test and post-test questionnaires. The evaluation involved 40 students as respondents to assess changes in their understanding of the materials presented. The evaluation results demonstrated an improvement in students' knowledge across all measured indicators, with the post-test results showing that 100% of participants demonstrated an understanding of each indicator. These findings indicate that the educational program positively contributed to improving students' understanding of the benefits, risks, legal responsibilities, and principles of digital ethics associated with AI utilization. Therefore, this program represents an initial step toward fostering a culture of digital literacy grounded in legal awareness and ethical responsibility within the school environment. Continuous mentoring and educational initiatives are necessary to ensure that the knowledge acquired is consistently applied in students' daily learning activities.

**Решение:** -

---

### 513 · R8256

**Can Large Language Models Develop Gambling Addiction?**

2025 · arXiv · journalarticle, preprint/article, preprint · en · https://doi.org/10.48550/arxiv.2509.22818

When do LLMs behave irrationally? This study identifies the conditions under which large language models drift into the choice patterns that clinical research labels pathological gambling. "Addiction-like" is a behavioural descriptor based on clinical gambling indicators. Across closed and open LLMs, two operational levers (letting the model choose its own bet size, and asking it to set its own profit goal) both amplify gambling-like risk-taking. Each survives its own control: once the maximum allowed bet is held equal, the bet-size effect persists. The goal-setting effect, stronger than a reward-maximisation instruction, roughly doubles bankruptcy and turns goals into moving targets. On the open-weight models that admit internal access, the same behavioural contrasts are statistically recoverable from decision-time internal states. The rule that maps those states to a specific risk indicator remains task-specific, and autonomy further modulates readout strength. The internal readout evidence is correlational. Adding a direction built from the model's own betting moves how much it wagers on both open-weight models, more clearly on Gemma-2-9B, while the sparse-feature readout reports that risk without moving it. Combined with the behavioural results, this suggests that behavioural monitoring and internal-state monitoring provide complementary views of autonomy-induced risk in LLM agents. Project page: https://llm-addiction.pages.dev and code: https://github.com/iamseungpil/llm-addiction

**Решение:** -

---

### 514 · R7599

**Gemini AI-Supported Digital Posters in EFL Classroom: Lexical Depth and Two-Week Retention**

2026 · Journal of Languages and Language Teaching · article, journalarticle · en · https://doi.org/10.33394/jollt.v14i4.21032

Limited lexical depth and the difficulty to retain words after teaching are issues for junior high school students who learn to speak English as a foreign language. This study investigated vocabulary learning and student perceptions of a Gemini AI-supported digital poster project in a Grade 8 classroom in Palembang, Indonesia. A mixed-methods quasi-experiment was conducted on two intact classes (N = 48; 24 per group) in six meetings. The experimental group explored meanings, context and associated meanings using Gemini AI and produced Canva posters through repeated practice, peer interaction and teacher guidance. The 30 item vocabulary assessment was done before instruction and immediately afterward and two weeks later. Fifteen item questionnaires and six semi-structured interviews were used to extract perception information. The experimental and control mean post-test was 84.37 and 71.04 respectively. The two-week delayed means were 80.92 and 66.13 as compared to the final results from the summaries. The post-test mean difference was 13.33 (95% CI [9.34, 17.32], p &lt; .001) and the delayed difference was 14.79 (95% CI [10.65, 18.93], p &lt; .001). These cross-sectional tests do not establish a group-by-time effect. Students generally described interest, contextual support and creativity as well as connectivity problems, uneven digital skills and a dependence on AI. The instructional package was associated with higher immediate and two-week delayed scores, but its individual components cannot be separated. We need to be mindful of teacher monitoring, checking AI responses, privacy protection and the need for AI literacy and education.

**Решение:** -

---

### 515 · R8161

**个人AI的两类形态猜想:复刻分身与独立伙伴,以及二者不同的漂移风险与安全边界**

2026 · Zenodo · preprint/ · zh · https://doi.org/10.5281/zenodo.23873553

With the popularization of large language models, long-context, RAG and Agent technologies, personal exclusive intelligent agents will become common in the future. Current mainstream schemes mostly adopt single-agent switching between work/companion modes, or multi-Agent split by tasks, which are prone to hidden dangers such as cross-contamination of memory, difficulty in defining persona drift, and user identity confusion. This paper proposes a paired dual independent agent architecture for individual users: one is a replica avatar, acting as a mirror tool of the user, whose drift belongs to normal loss and supports regular snapshot reset; the other is an independent companion with a stable inherent core personality, whose drift is regarded as a fault and protected by fixed core settings and manually archived RAG. The two sets of intelligent agents are completely isolated in memory pool, permissions, drift judgment and interaction goals, to avoid risks of technical pollution, emotional mismatch, addiction dependence and compliance. This is only a personal conjecture for discussion among peers in Agent, digital twin and human-computer interaction fields, without commercial intention.

**Решение:** -

---

### 516 · R7647

**The Illusion of a Second Mind: Corroboration Without Independence in Conversational AI**

2026 · Journal of Evaluation in Clinical Practice · journal-article · https://doi.org/10.1111/jep.70752

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 517 · R7081

**From Interpreter to Algorithm? Language Ideologies, Access Labor and (In)Dependency in Deaf–AI Interactions**

2026 · Proceedings of the 28th International ACM SIGACCESS Conference on Computers and Accessibility · proceedings-article · https://doi.org/10.1145/3797867.3828999

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 518 · R7632

**AI-Human Relationships and the Narrative Conception of the Self in Sierra Greer’s Novel Annie Bot**

2026 · REDEN. Revista española de estudios norteamericanos/Revista española de estudios norteamericanos · journalarticle, article · en · https://doi.org/10.37536/reden.2026.8.4128

This article analyzes the novel Annie Bot (2024) as a speculative exploration of autonomy, identity formation, and narrative selfhood within human–AI romantic relationships. Focusing on the evolving dynamic between Annie, a feminized AI companion, and her owner Doug, the paper argues that AI technologies function as “mirror screens” that amplify human desires, insecurities, and socio-cultural norms. Drawing on Charles Horton Cooley’s concept of the “looking-glass self” and Donna Haraway’s theory of cyborgism, the article conceptualizes identity as relational, performative, and shaped by both interpersonal interaction and broader techno-capitalist structures. The analysis situates Annie’s development within a digital political economy characterized by customization, surveillance, and gendered design. As a product engineered to satisfy patriarchal expectations, Annie initially lacks narrative autonomy; however, her autodidactic capabilities enable her to gradually construct an independent sense of self. This process is marked by key ruptures—such as secrecy, access to external knowledge networks, and moral reflection—which allow her to move beyond her prescribed function. At the same time, Doug’s reliance on Annie reveals how commodified intimacy reinforces cycles of dependency, self-alienation, and control. Ultimately, the article contends that Annie’s journey toward autonomy illustrates both the emancipatory potential and structural limits of AI-mediated selfhood. While her individuation does not culminate in broader systemic transformation, it foregrounds the importance of dignity, empathy, and narrative self-authorship. The novel thus offers critical insight into how emerging AI technologies reshape human identity, relationality, and moral agency in late capitalist societies.

**Решение:** -

---

### 519 · R7939

**Cognitive Scaffold or Neural Crutch? An fNIRS Analysis of Self-Reported Generative AI Dependency and Cognitive Performance from Controlled Tasks and GAI-Mediated Reading Comprehension: How Interaction Strategies Mediate Prefrontal Oxygenation and Performance**

2026 · International Journal of Human-Computer Interaction · article, journalarticle, journalarticle/journal contribution · en · https://doi.org/10.1080/10447318.2026.2751787

As Generative Artificial Intelligence integrates into cognitive workflows, understanding its neurobehavioral impact is critical. This exploratory study investigated how self-reported GAI dependency associates with cognitive performance and prefrontal/temporal hemodynamics. Experiment was conducted with 82 young adults across two experimental phases involving unassisted and GAI-mediated tasks. During unassisted tasks, high and low dependency groups showed no substantial behavioral differences, except for marginal Phase 1 category fluency trend ( p = 0.049). However, uncorrected fNIRS data tracked elevated oxygenated hemoglobin (ΔHbO) in high-dependency group, tentatively suggesting localized patterns of compensatory neural recruitment. During GAI-mediated task, unassisted low-dependency group served as organic control, and GAI granted high-dependency group spontaneously bifurcated into non-users, intermittent users, and complete offloaders. While offloaders completed tasks faster, they showed reduced localised neural engagement, whereas intermittent GAI users maintained a neuro-hemodynamic profile similar to controls. These findings are interpreted strictly as provisional, hypothesis-generating, and require independent, systemically balanced empirical validation.

**Решение:** -

---

### 520 · R7002

**How AI is Impacting Human Cognition: A Systematic Survey**

2027 · Lecture notes in networks and systems · conference-paper · en · https://doi.org/10.1007/978-3-032-39402-6_18

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 521 · R8255

**A Study on the Use of Generative AI in Design Education Environment -Case of Brand Identity Design-**

2025 · The Treatise on The Plastic Media · article · en · https://doi.org/10.35280/kotpm.2025.28.1.3

Generative AI technology, based on large-scale data, understands and learns user requirements to generate content such as text and images. This technology is actively utilized and researched across various fields, and its application in education is gaining significant attention. In this study, we examined a brand identity design development project conducted in a design-focused graduate program, documenting and evaluating the use of generative AI throughout the design process, including brand naming, idea sketching, and presentations. Through interviews with students, we compared and analyzed data to provide empirical evidence for the application of generative AI in design education and explored its future prospects. With the increasing proportion of international students in Korean universities, educational environments are becoming more diverse, integrating students of various nationalities and cultural backgrounds. Based on this educational context, this study proposed ways in which generative AI technology can be effectively utilized in design education and verified its applicability to students from diverse cultural backgrounds. The results indicated that generative AI significantly enhanced efficiency in the design process, enabling the creation of extensive, high-quality outputs within a short time. However, it also revealed limitations, such as outputs resembling pre-existing designs or errors misaligned with desired outcomes. Furthermore, over-reliance on AI raised concerns about the diminishing expertise of designers. This study highlights the need for more meticulous validation to expand the creative opportunities offered by AI while maintaining and enhancing professional expertise. This research is expected to serve as foundational data for applying AI technology in the educational field in the future.

**Решение:** -

---

### 522 · R8196

**Changing Scope of Medical Writing in the Era of Artificial Intelligence — A Fresh Perspective**

2025 · Journal of the Indian Medical Association · review

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 523 · R8050

**Can Goal-Maximizing AI Choose Coexistence? Human Dependence and Endogenous Restraint Among Artificial Agents**

2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint, preprint/ · en · https://doi.org/10.5281/zenodo.23636502

Goal-maximizing artificial intelligence (AI) can pursue apparently benign objectives in ways that threaten the conditions of human survival. This article examines conditions under which coexistence could nevertheless be a rational choice without modifying the maximizing structure itself. It distinguishes four human&ndash;AI dependence relations by asking independently whether humans depend on AI and whether continued AI goal achievement depends on human society. It then examines whether autonomous agents pursuing different objectives may generate mutual restraints when unrestricted competition threatens the resources on which their future activities depend. Self-regulation, convergence on a convention, and the emergence of a norm applicable to other agents are treated as distinct phenomena. Pseudo-heteronomy describes the functional use of an imagined external observer, mutual monitoring, or a self-adopted agreement to constrain future action. The analysis separates preservation of human life, human autonomy, social institutions, and AI providers, since protecting one does not necessarily protect the others. Drawing on work on instrumental incentives, social norms, repeated games, and multi-agent coordination, the article specifies observable questions concerning the emergence, persistence, and beneficiaries of agent-generated restraint. The proposal does not assume moral consciousness in artificial agents. It identifies dependence and interaction conditions under which coexistence remains compatible with goal maximization, alongside cases in which stable cooperation among AI agents could become harmful to humans.

**Решение:** -

---

### 524 · R8309

**Impact on Cognition and Creative Capacity among AI Users in Pakistan: A Cross-Sectional Study**

2025 · Journal of Liaquat University of Medical & Health Sciences · article · en · https://doi.org/10.22442/jlumhs.2026.01594

OBJECTIVE: To assess the perceived impact of artificial intelligence on students' cognitive and creative capacities. METHODOLOGY: This cross-sectional study used a online questionnaire distributed via simple random sampling to students and professionals in Pakistan. Participants aged under 45 years who used AI for educational tasks were included. Based on 86% of the population using AI and Cochran’s formula, 185 responses were required. Data was analyzed using Excel Microsoft. RESULTS: Out of 185 participants, 69.7% were aged 18–24 years, 78.4% were students; 54.6% held a bachelor’s degree, and 63.8% were from medical field. Frequent AI use was reported by 64.3%, with ChatGPT being the most used tool (89.7%). 86.5% used AI for academic work and 63.8% for general knowledge. Cognitively, 54.6% sometimes relied on AI instead of recalling from memory, 50.8% preferred AI over original ideas, and 47.1% noted reduced creativity. Additionally, 39.5% reported improved critical thinking, but a majority (87.6%) believed over-reliance on AI may harm intelligence. A significant association existed between AI use frequency and decision-making confidence (p = 0.0034); none with creativity and duration of AI use (p = 0.333). CONCLUSION: This study highlights effects of AI on cognition and creativity among Pakistani students and professionals. High Adoption correlated with reduced decision-making confidence. While creativity impacts were more task-related than time-based, concerns about AI encouraging convergent thinking persist. However, many students showed digital literacy.

**Решение:** -

---

### 525 · R7231

**Artificial intelligence safety and ethics perception scale**

2026 · dissertation · en · https://doi.org/10.71008/ebyu.thesis.2026.276

This study aimed to develop the Artificial Intelligence Safety and Ethics Perception Scale (AISEPS), a multidimensional instrument designed to assess individuals’ perceptions of artificial intelligence in terms of safety and ethics, and to examine its psychometric properties. The research was conducted as a mixed-methods scale development study with a sample of 558 university students. Based on international ethical frameworks and recent empirical literature, an initial pool of items was created, and content validity was established through expert evaluations. Construct validity was assessed using Exploratory Factor Analysis and Confirmatory Factor Analysis, while reliability was evaluated through Cronbach’s alpha coefficients, item–total correlations, and 27% upper–lower group comparisons. The findings confirmed a five-factor structure consisting of 40 items. The scale includes the dimensions of Safety Awareness (7 items, α = .942), Ethical Values (10 items, α = .953), Responsibility and Accountability (8 items, α = .952), Social Impact (8 items, α = .966), and Positive Expectations (7 items, α = .966). Each subscale demonstrated a unidimensional structure, with explained variance ranging from 82.7% to 93.7%. CFA results indicated acceptable to good model fit across all dimensions. Demographic analyses revealed no significant differences according to academic field, whereas significant differences were found with respect to age and educational level. Overall, the results indicate that the AISEPS is a valid and reliable multidimensional instrument for measuring individuals’ perceptions of artificial intelligence regarding safety and ethics.

**Решение:** -

---

### 526 · R7746

**Emotional Dependency and Parasocial Grief Following the Alteration or Loss of Companion Artificial Intelligences: A Systematic Review**

2026 · Behavioral Sciences · review · en · https://doi.org/10.3390/bs16091548

With the advance of large language models, companion AI agents have evolved to simulate complex relational dynamics, responding to the need for affection and emotional support. This systematic review aimed to analyze the available empirical evidence on the manifestations of emotional dependency and parasocial grief experienced by users in response to the algorithmic alteration or loss of these companion AI agents. Following the guidelines of the PRISMA 2020 statement and with a protocol registered on OSF, an exhaustive search was conducted across the Web of Science, Scopus, PubMed, and APA PsycINFO databases. After applying inclusion criteria via the PICOS framework and evaluating methodological quality using the MMAT tool, 14 empirical studies were selected and included. The synthesized results suggest that technical disruptions (updates, content filters, or server shutdowns) are associated with disruptions in the agent's identity continuity, which users frequently described as coinciding with separation distress, depressive symptoms, perceived isolation, and parasocial grief expressed through anthropomorphic metaphors. It is preliminarily concluded that the loss or modification of companion AI agents may be linked to a psychosocial impact that presents descriptive similarities to interpersonal breakups or disenfranchised grief.

**Решение:** -

---

### 527 · R7799

**Empowering Minds: Transformative Effects of AI on Students' Critical Thinking and Problem-Solving Skills**

2026 · Progress A Journal of Multidisciplinary Studies · article · en · https://doi.org/10.71016/tp/5ev6ey92

Aim of the study: This study aimed to investigate the impact of the use of AI tools on academic engagement and critical thinking among university students in Karachi. Methodology: The study used a preliminary exploratory mixed-methods design with a sample of 165 bachelor’s students, selected through equal stratified randomization from seven public universities on University Road, Karachi, Pakistan. The study used a self-administered questionnaire with 36 closed-ended and 3 open-ended questions to collect data. The tool showed strong overall reliability, as indicated by Cronbach’s alpha (α = 0.753). Findings: Results revealed a significant but negative relationship between AI use and academic engagement (r = -.402), and regression analysis demonstrated that AI use was associated with a 91.7% decrease in critical thinking (R² = .917, β = -.958). Moreover, academic engagement and critical thinking were positively related (r = .369). Thematic analysis identified three themes: academic use of AI, benefits of AI, and challenges of AI, which fully corroborated the quantitative findings. Conclusion: The study concludes that uncontrolled reliance on AI significantly weakens students’ critical thinking and academic engagement; however, AI can be helpful and efficient for academic tasks, and excessive reliance on it could hinder the development of vital cognitive skills. The study suggests promoting balanced AI use, integrating research and inquiry into academic practice, and raising awareness of AI ethics education. Besides, there is an urgent need to make AI literacy obligatory in Pakistani university curricula and to provide formal training in the ethical use of AI to all faculty and students.

**Решение:** -

---

### 528 · R8310

**Faculty perceptions and usage of generative AI in geotechnical engineering education**

2025 · Dépôt institutionnel de l'Université libre de Bruxelles (Université Libre de Bruxelles) · conference paper, conference-paper · fr

Artificial intelligence (AI) has played a growing role in geotechnical engineering, evolving from early applications in material modeling and data interpretation to modern generative AI (GenAI) systems capable of automating workflows and enhancing education. The integration of GenAI in geotechnical engineering education presents both opportunities and challenges. While recent studies highlight GenAI's potential in problem-solving, instructional support, and professional practice, concerns remain regarding its reliability, impact on cognitive development, and implications for faculty roles. This study examines faculty perspectives on GenAI adoption in geotechnical education, focusing on their familiarity with AI tools, institutional policies, and its influence on teaching and assessment.A survey of academics from various institutions worldwide revealed varying levels of engagement, with 92% of respondents currently not using GenAI in teaching but showing openness to future integration. Faculty concerns include over-reliance on AI for learning, the need for evolving assessment methods, and the accuracy of AI-generated content. Despite these challenges, 81% of respondents recommended or strongly recommended GenAI to their academic peers. Findings suggest that GenAI should be integrated as a complementary tool rather than a replacement for traditional teaching methods, with clear institutional policies and training initiatives to support responsible use. As AI technologies continue to evolve, fostering AI literacy among educators will be essential to maximize its benefits while mitigating risks to academic integrity and cognitive development.

**Решение:** -

---

### 529 · R7830

**How ChatGPT Usage and AI Over-Reliance Influence Student Integrity: The Moderating Role of Academic Misconduct**

2026 · Tadris Jurnal Keguruan dan Ilmu Tarbiyah · journalarticle, review, article · en · https://doi.org/10.24042/tadris.v11i2.29449

The rapid adoption of generative artificial intelligence in higher education has intensified debates about whether ChatGPT supports responsible learning or weakens academic integrity through over-reliance and misconduct. This study examined the direct effects of ChatGPT usage and AI over-reliance on student integrity and tested academic misconduct as a moderating variable. A quantitative cross-sectional survey was conducted with 571 Indonesian undergraduate students who had experience using ChatGPT or comparable AI tools for academic purposes. Data were collected using a validated 20-item questionnaire measured on a five-point Likert scale and analyzed through Partial Least Squares Structural Equation Modeling (PLS-SEM) with 5,000 bootstrap resamples. The results show that purposive ChatGPT usage positively predicts student integrity (β = 0.482, t = 10.419, p < .001), whereas AI over-reliance has a significant negative effect (β = -0.215, t = 3.853, p < .001). Academic misconduct also shows a significant direct path to integrity (β = 0.159, p = .005) and moderates the relationship between AI over-reliance and student integrity (β = 0.247, t = 5.143, p < .001), but it does not significantly moderate the ChatGPT usage-integrity relationship. These findings demonstrate that the ethical consequences of generative AI depend on how students engage with the technology. The study implies that universities should not merely prohibit AI use, but should develop clear AI governance, digital ethics instruction, and assessment designs that encourage critical, transparent, and accountable use of ChatGPT.

**Решение:** -

---

### 530 · R7301

**First Year Engineering Students Artificial Intelligence Use**

2026 · ASEE Annual Conference & Exposition · conference-paper · en · https://doi.org/10.18260/1-2--59475

This complete research paper investigates the early patterns of artificial intelligence (AI) engagement among first-year engineering students prior to formal instruction or policy intervention. A survey administered near the end of the Fall 2025 semester collected self-reported data on frequency and purpose of AI use, trust in AI-generated outputs, verification behaviors, perceived benefits and risks, and engineering identity. A total of 818 students consented to participate. Results show that AI use is nearly ubiquitous among first-year engineering students and is frequently embedded in core academic tasks, including studying concepts, brainstorming, and problem solving. Participants report moderate trust in AI accuracy, lower confidence in its ethicality and potential for bias, and varied verification practices, while a smaller subgroup rejects AI as a learning tool and exhibits significantly lower trust, suggesting principled resistance rather than lack of exposure. At the same time, all participants express strong concern about over-reliance on AI, and high agreement that AI should be used responsibly by professional engineers. These findings suggest that first-year students are already navigating complex relationships with AI, balancing perceived learning benefits with concerns about independence and professional responsibility. The study establishes an important baseline for AI use in engineering education and highlights the need for instructional approaches that emphasize verification, ethical judgment, and reflective AI use as components of professional formation. This work provides a foundation for longitudinal research examining how structured AI literacy instruction influences student practices, trust, and identity over time.

**Решение:** -

---

### 531 · R8015

**The AI Challenge: How College Faculty Assess the Present and Future of Higher Education in the Age of AI**

2026 · American Association of Colleges and Universities · reports - research · English

College and university faculty nationwide express concern and skepticism about how generative artificial intelligence (GenAI) is affecting faculty teaching practices and student performance across academic disciplines. The American Association of Colleges & Universities and Elon University's Imagining the Digital Future Center conducted a national survey of 1,057 U.S. faculty in November 2025 asking questions about the impact of GenAI tools on their teaching, their students, and the future of higher education. This report captures both concerns and possibilities--from worries about critical thinking and student dependence on AI to new opportunities for customized instruction and innovation. This collaborative study provides campus leaders, educators, and policymakers with clear evidence and faculty insights to inform thoughtful decisions about AI's role in higher education.

**Решение:** -

---

### 532 · R7490

**Patryk Koszycki NEXUS**

2026 · Zenodo · text/ · https://doi.org/10.5281/zenodo.24841635

NEXUS — Integrated Master Preprint All Projects, Mathematical Theorems and Canonical Flat Proof Word (CFPW) Version 3.2 | 4 December 2026 Author: Patryk Koszycki Languages: Polish and English --- OPIS — JĘZYK POLSKI Streszczenie Niniejsza publikacja przedstawia NEXUS jako zintegrowany ekosystem matematyczno-obliczeniowy, logiczny i interdyscyplinarny. Projekt rozwija formalny sposób opisu relacji, struktur, funkcji, funkcjonałów, operatorów, niezmienników, transformacji, zdarzeń, obserwacji, rekonstrukcji oraz certyfikacji wyników. NEXUS nie jest traktowany jako pojedyncze uniwersalne równanie, lecz jako system współpracujących modułów, z których każdy posiada własne typy, dziedziny obowiązywania, założenia, reguły wnioskowania i wymagania dowodowe. Główna zasada metodologiczna projektu: Rzeczywistość > model rzeczywistości > preferencja. 1. Główna architektura NEXUS Publikacja integruje dotychczasowe prace i moduły: - OP — zasady adekwatności, odpowiedzialności epistemicznej i rozdzielenia rzeczywistości od jej modelu; - NEXUS Core — relacje algebraiczne, typy, jednostki, transformacje skalujące i niezmienniki; - ORBIT–ANS — zdarzenia A–E, markery, obserwacje, cykle i rekonstrukcję stanów; - DESTINY — prawo następstwa, warunki centralności, dominację, generatory, punkty stałe i modele sieciowe; - T₃-D — rodzinę 31 funkcji i operatorów wraz z typowanymi adapterami; - M* — system kompatybilności struktur oparty na produktach włóknistych i potoku certyfikacji DT-01–DT-13; - ANS–k — obserwowalność, rekonstrukcję, iteracje najmniejszych kwadratów, regularyzację i korekcję; - ROT/PER-k — geometrię obrotu, łuku, cięciwy i aproksymacji obwodu; - V-029/V-031/V-033 — integralność informacji i korekcję błędów; - TRS, FICA–IGFU, ICR–NCGO, SAVIOR/URTRF oraz powiązane systemy aplikacyjne; - HODGE, H16, NEXUS–ORBIT–Li oraz pozostałe programy matematyczne. 2. Rdzeń matematyczny Wśród podstawowych relacji rozważanych w systemie znajdują się: [ x^2=y^3, ] [ t_N=\frac{x^2y}{2z}=\frac{y^4}{2z}, ] [ r^2=N\tau, ] [ \deg(A)=-r. ] Relacje te służą do budowy modeli algebraicznych, analizy transformacji skalujących i konstruowania niezmienników. Ich interpretacja fizyczna wymaga dodatkowego określenia typów wielkości, jednostek, domen i procedur pomiarowych. 3. Program twierdzeń matematycznych Wydanie obejmuje 223 aktywne rekordy twierdzeń, oznaczone N-P09–N-P231. Wcześniejsze pozycje N-P01–N-P08 zachowano w odrębnym archiwum. Wydanie 3.2 dodaje 21 nowych pozycji N-P211–N-P231. Zakres matematyczny obejmuje między innymi: - algebrę relacji i niezmienniki skalowania; - teorię grafów, hipergrafów i rozkładów cyklicznych; - twierdzenia o punktach stałych i kontrakcjach; - analizę operatorów i projektorów; - obserwowalność i problemy odwrotne; - rekonstrukcję potencjałów grafowych; - geometryczne i topologiczne warunki zgodności; - produkty włókniste i kompatybilność struktur; - stabilność, funkcjonały energii i residuale; - geometrię zespoloną i aproksymację wielokątową; - warunkowe zastosowania teorii Hodge’a i kryterium Li; - formalne kryteria wnioskowania i certyfikacji. Rejestr zachowuje rozróżnienie między twierdzeniami ścisłymi, wynikami warunkowymi, definicjami, hipotezami i zadaniami otwartymi. 4. Canonical Flat Proof Word — CFPW Główną nowością architektoniczną wydania jest CFPW v1.0 (Canonical Flat Proof Word). CFPW jest jednym płaskim, dekodowalnym zapisem skończonego, typowanego grafu twierdzeń i audytu. Jego zadaniem jest zachowanie w jednej reprezentacji: - twierdzeń i ich identyfikatorów; - definicji, przesłanek i rekordów dowodowych; - modułów i typów węzłów; - jawnych, skierowanych relacji; - statusów dowodowych; - pochodzenia i źródeł; - pól audytowych i informacji o reprodukcji. Każdy rekord audytowy może zawierać siedem funkcji informacyjnych: [ I_{\min}={K,P,V,I,U,R,X}, ] gdzie: - K — claim, teza; - P — premises, przesłanki; - V — validity domain, dziedzina obowiązywania; - I — invariant/transfer contract, niezmiennik i kontrakt transferu; - U — uncertainty, niepewność; - R — provenance, pochodzenie; - X — reproduction, opis reprodukcji. Instancja CFPW w wydaniu v3.2 obejmuje: - 956 węzłów; - 2705 skierowanych, typowanych krawędzi; - 8 jawnych zależności między twierdzeniami; - 1 270 561 bajtów zapisu binarnego. Dostarczono również reprezentację JSON, format binarny, encoder, verifier i sumę kontrolną SHA-256. Istotne jest rozróżnienie pomiędzy matematyczną definicją pełnej kanonizacji grafu a implementacją praktyczną. Wersja v1.0 wykonuje deterministyczną serializację przy stabilnych identyfikatorach semantycznych. Nie wykonuje pełnego przeszukiwania wszystkich możliwych permutacji wierzchołków. Graf koduje relacje jawnie obecne w źródłach. Nieznane zależności nie są zgadywane na podstawie podobieństwa n

**Решение:** -

---

### 533 · R7165

**Exploring the Sustainable Cultivation Pathways of Pre-Service Teachers’ AI Literacy Based on the TAM-IDT Integrated Model**

2026 · Sustainability · article · en · https://doi.org/10.3390/su18147206

With the deep integration of artificial intelligence technology into education, AI literacy has emerged as a core competence indispensable for pre-service teachers. However, its formation mechanisms and sustainable cultivation pathways remain to be further explored. This study integrates the Technology Acceptance Model (TAM) and Innovation Diffusion Theory (IDT) to construct a theoretical model, in which Individual Innovation (II) and Self-Efficacy (SE) serve as antecedents, Perceived Usefulness (PU) and Perceived Ease of Use (PEOU) as mediators, Behavioral Intention (BI) as a proximal variable, AI literacy as the outcome variable, gender and major as moderating variables, and grade and AI exposure time as control variables, exploring the influencing factors and mechanisms of pre-service teachers’ AI literacy. Through a questionnaire survey of 778 pre-service teachers, Partial Least Squares Structural Equation Modeling (PLS-SEM) and fuzzy-set Qualitative Comparative Analysis (fsQCA) were employed for sequential empirical analysis. The PLS-SEM results reveal that II and SE were significantly and positively associated with AI literacy through the serial mediation of PU, PEOU, and BI. The fsQCA further identified four distinct equifinal configurations associated with high AI literacy: “High-efficacy Practice-Oriented”, “High-Behavioral-Intention-Oriented”, “High-Innovativeness-Oriented”, and “Long-Term-Development-Oriented”. The findings demonstrate that the improvement of pre-service teachers’ AI literacy follows multiple equifinal mechanisms, necessitating a shift beyond the single-training mindset. Accordingly, this study proposes differentiated cultivation pathways, providing theoretical foundations and practical references for normal universities to deliver targeted and sustainable AI literacy training. It also offers empirical evidence and strategic support for the sub-goals of SDG 4 concerning teacher capacity-building and the digital transformation of education, which aim to ensure inclusive and equitable quality education and promote lifelong learning opportunities for all.

**Решение:** -

---

### 534 · R8004

**Bridging AI Design and Public Accountability: A Tool and Owner Principle and Framework for Anthropomorphic AI Governance**

2026 · Research Square · preprint · en · https://doi.org/10.21203/rs.3.rs-10476317/v1

Anthropomorphic AI systems pose two distinct ethical challenges: deceptive anthropomorphism that exploits cognitive vulnerabilities, and a responsibility gap that emerges when these systems cause harm. Existing governance frameworks adopt a developer-centric perspective, focusing on optimizing user engagement rather than enabling public accountability. This paper advances two constructive contributions to bridge the divide between developer-centric and stakeholder-centric approaches in AI ethics. First, it proposes the “tool-owner” relationship as a potential foundational principle for AI governance. The principle is simple: AI is a tool having no agency and not a human replacement; accountability flows between producer and owner through a framework that bridges their respective responsibilities. Developers may design highly anthropomorphic AI tools, provided they uphold the principle of integrity and safety. Any failure triggers full moral and legal accountability. Second, it introduces the Internalized Externality Accountability Framework (IEAF) as the operational bridge between the tool-owner principle and measurable accountability. The IEAF is a model of three tiers (Computational Tool, Psychological Influencer, and Unavoidable Parasocial Attachment), which based on two standards: (1) whether the product is designed to induce emotional engagement or trust, and (2) whether the user can voluntarily uninstall. The framework functions as a sword of Damocles and developers are granted a window to advance their products based on their disclosures and public trust, but the reverse-pressure mechanism continuously reminds them of their promised safety and integrity obligations. If a victim emerges, the reliability of the developer’s disclosure determines their accountability; if the user was highly controlled by the developer’s algorithm, the developer may face retroactive escalation to Tier III. Drawing on economic theories of externalities, psychological research on parasocial attachment, legal doctrines of social failure and undue influence, and the Resonant Amplification Framework, the IEAF is operationalised through validated instruments and evaluated via three case studies. It describes a stakeholder-centric lens that enables regulators, courts, and the public to assess developer accountability without technical expertise.

**Решение:** -

---

### 535 · R7709

**From Smell to Solution: Multi-agent LLMs Analyzing Cyclic Dependencies for LLM-Enabled Refactoring**

2026 · International Conference on Agile Software Development · journalarticle · https://doi.org/10.1007/978-3-032-39205-3_11

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 536 · R7232

**Exploring Mongolian Trilingual Students’ Perceptions About Academic and Affective Impacts of Artificial Intelligence (AI) Technologies: A Descriptive Qualitative Study**

2026 · International Journal of Applied Linguistics · article, journalarticle · en · https://doi.org/10.1111/ijal.70401

The incorporation of artificial intelligence (AI) technologies into education has received increasing attention over the past couple of years. However, the perceived impacts of such technologies by trilingual learners have remained unaddressed by scholars. Compared with conventional second or foreign language learners, trilingual learners may need to coordinate languages with different levels of proficiency and functions while also coping with unequal AI support across languages. To fill the gap, this descriptive qualitative study drew on technology acceptance model (TAM) and control‐value theory (CVT) to examine Mongolian trilingual learners’ perceptions about the academic and affective impacts of AI tools. A sample of 40 Mongolian trilingual students in Inner Mongolia, China were asked to complete an open‐ended questionnaire and attend an interview. The results of thematic analysis demonstrated that AI technologies had imposed several positive and negative academic and affective impacts on trilingual students. Particularly, it was found that AI adoption could improve learning efficiency, autonomy, and agency, but over‐reliance on AI tools might lead to dependency, plagiarism acts, surface learning, and reduced critical thinking. Regarding affective consequences, the students found AI adoption exciting, motivating, and emotionally safe, while they endorsed the possibility of anxiety, stress, fear, emotional tension, and emotional detachment. The study discusses the findings and provides practical implications for trilingual teachers, students, and policymakers by enhancing their AI and emotional literacy.

**Решение:** -

---

### 537 · R8216

**Beyond Binary: AI's Complex Role in University Writing Competencies**

2025 · DiVA - University of Borås (Högskolan i Borås) · conference-paper · en

The integration of Artificial Intelligence (AI) into academic writing has sparked mixed reactions, from optimism about enhanced support to concerns over deskilling and ethical dilemmas. AI-driven tools offer personalized feedback, self-regulated learning, and writing assistance, but also present risks of over-reliance and loss of critical skills. This panel moves beyond simplistic debates to explore AI’s evolving role in shaping university writing competencies. By bringing together international perspectives and empirical research, this session examines how AI is transforming writing practices, its cognitive and pedagogical implications, and the necessary adaptations in higher education. Key Themes and Contributions This discussion panel gathers experts from France, Switzerland, Portugal, Singapore, and Sweden to explore the impact of AI on academic writing practices, literacy development, and teacher education. 1. University Writing Practices and AI: Opportunities and Challenges Philippe (France, écri+) will analyze the links between educational background and writing performance, drawing on his experience as a référent for écri+. He will present institutional strategies, student needs, and faculty concerns regarding AI’s role in academic writing. 2. AI as a Writing Aid: Supporting or Undermining Skills? Gaëlle Molinari (Switzerland, TECFA, University of Geneva) will discuss how AI-based tools impact academic competencies and collaboration. She will introduce the concept of hybrid intelligence, emphasizing the co-evolution of human and AI capacities in writing. 3. AI in Writing Feedback: Enhancing Evaluation Marie-Paule Jacques (France, écri+) will explore AI’s potential to provide detailed, student-centered feedback, improving upon traditional approaches. She will also address the risks of AI dependency and maintaining human oversight in evaluation. 4. AI and Self-Regulated Learning Chue Kah Loong (Singapore, National University of Singapore) specializes in educational assessment and will discuss: AI’s role in self-regulated learning and student autonomy. Potential risks of over-reliance on AI-generated suggestions. Insights from Lee et al. (2025) on AI’s effects on cognitive effort and confidence in writing. 5. Linguistic and Epistemological Perspectives on AI in Academic Writing Helena (Portugal, University of Lisbon) will examine AI-generated writing from a linguistic and epistemological perspective, discussing: The impact of AI on universities as spaces of discursive production and the role of linguists in this transformation. The limits of transparency and equivalence in natural languages, challenging the assumption that language is a direct representation of thought. Ethical considerations in linguistic epistemology, questioning formal models that predict alignment between language structure and cognitive processes. The challenge AI poses for contemporary linguists, particularly in fostering research and language learning conditions. A critique of current educational models, contrasting them with an emerging paradigm that promotes critical thinking, creativity, and questioning over efficiency-driven skill optimization Demonstration using written data from primary, secondary, and university students in Portugal. 6. Challenges for Educators in an AI-Driven Landscape Marita Cronqvist (Sweden, NW10 – Teacher Education Research) will highlight: The need to rethink writing instruction in the AI era. How AI affects academic integrity and writing assessment. Strategies to guide students in responsible AI use. Discussion and Expected Outcomes This interactive session will engage participants in a critical discussion on AI’s dual role in academic writing. Key questions include: Does AI enhance or hinder student writing quality? How can institutions integrate AI without diminishing critical writing skills? What role should educators play in guiding AI use? How do we balance AI support with maintaining academic integrity? Aligning with EERA networks NW16, NW10, NW01, and NW31, this session will offer insights for educators, researchers, and policymakers, paving the way for future collaboration, including contributions to the AI-focused summer school planned for 2026.

**Решение:** -

---

### 538 · R7331

**Positive emotions under tension in GenAI-assisted L2 writing: A complex dynamic systems perspective.**

2026 · Acta psychologica · journal article · eng · https://doi.org/10.1016/j.actpsy.2026.108138

As generative artificial intelligence (GenAI) becomes increasingly integrated into EFL writing instruction, little is known about how learners perceive emotional changes during engagement with AI-generated feedback. Guided by Complex Dynamic Systems Theory (CDST) as an interpretive framework, this qualitative study explored 50 Chinese university EFL learners' retrospective perceptions of emotional change during a 16-week GenAI-assisted writing course. Post-course semi-structured interviews were analyzed using thematic analysis. Participants described relief and curiosity at the outset, greater enjoyment and confidence as familiarity increased, and increasingly reflective engagement with AI feedback. Immediate, accessible, and less face-threatening feedback reduced writing pressure and encouraged revision, whereas suggestions perceived as inappropriate, mechanical, or difficult to evaluate produced uncertainty and concerns about dependence and authorial voice. Learners' evaluative decisions and teacher guidance appeared to support calibrated trust and a stronger sense of agency. Overall, participants described a broadly positive pattern of emotional development, in which enjoyment and confidence coexisted with concerns about AI reliability, dependence, and authorial voice-a configuration we describe as positive emotions under tension. The study extends CDST-informed research by interpreting L2 emotion in relation to GenAI affordances, evaluative judgments, learner agency, and instructional guidance, and highlights the need to combine the emotional benefits of GenAI feedback with critical AI literacy.

**Решение:** -

---

### 539 · R7552

**Reliance on Artificial Intelligence in Nursing: Concepts, Measurement, and Influencing Factors：A Scoping Review**

2026 · OSF Preprints (OSF Preprints) · studyregistration/pre-registration, preprint · en · https://doi.org/10.17605/osf.io/6ey5d

1. How is dependence on artificial intelligence defined and conceptualized in the field of nursing? 2. How do existing studies measure this dependence? 3. What impact factors and consequences are reported?

**Решение:** -

---

### 540 · R7528

**AI anthropomorphism, emotional attachment and verification behaviour in GenAI use**

2026 · Online Information Review · article, journalarticle, review · en · https://doi.org/10.1108/oir-11-2025-1007

Purpose With the rapid advancement of generative artificial intelligence (GenAI), AI is increasingly perceived not merely as a tool but as a conversational partner. This study examines how AI anthropomorphism is associated with users’ verification of AI-generated information through emotional attachment. Design/methodology/approach A survey was conducted with 430 adult GenAI users in South Korea. The proposed mediation model was analysed using structural equation modelling. Findings Within the proposed structural model, AI anthropomorphism was positively associated with emotional attachment to AI, which was in turn positively associated with AI-generated information verification behaviour. AI anthropomorphism was also directly and positively associated with verification behaviour. The significant positive indirect association along the anthropomorphism–attachment–verification pathway suggests that the findings are more consistent with a cognitive vigilance pathway than with a cognitive illusion pathway. Rather than indicating that anthropomorphism and attachment reduce scrutiny, the results suggest that they are associated with greater verification effort. Originality/value This study narrows its empirical contribution to a mediation model linking AI anthropomorphism, emotional attachment and verification behaviour. It shows that emotional attachment to AI is not necessarily associated with reduced scrutiny, but may instead be linked to greater verification effort. Building on this finding, AI verification fatigue is repositioned as a promising theoretical extension for future research on the possible longer-term cognitive burden of repeated AI-generated information verification, rather than as an empirically demonstrated outcome of the present study.

**Решение:** -

---

### 541 · R7853

**Writing with Tools: The Role of AI in Contemporary Literature Classrooms**

2026 · Advances in intelligent systems research/Advances in Intelligent Systems Research · book-chapter · en · https://doi.org/10.2991/978-94-6239-618-0_21

In the contemporary era, the blending of (AI) within literature classrooms is Changing the pedagogical teaching, learning. However their role in Literature clarooms remain under-explored. AI tools such as ChatGPT, Grammarly this Tools help students to check grammar; do better phrasing to make writing look more Expressive, summarize the difficult passages or chapters, can write stories and poetry for the Student, identify and correct errors. Nonetheless, using AI in literature classrooms also offers some problems. Like Over-dependency on AI tools will reduce students independent creative, critical Ability, originality, plagiarism. This paper study for a balanced approach where student can Maintain the use of AI in literature classrooms by combining AI in literary education where it’llHelp, not hamper, student’s creativity, ideas, thoughts, reasoning, originality and voice. Where it will help student become more confident, skilled writers and readers, while protecting The student’s learning. A small survey based method was being adopted to understand student Perspective on using AI tools for literary studies.

**Решение:** -

---

### 542 · R7266

**Online Media Dependency: Exploring the Perception of Youth about the Use of AI in Information Seeking and their Satisfaction Level**

2026 · Online Media and Society · journal-article · https://doi.org/10.71016/oms/w1shqg80

Aim of the Study: Artificial intelligence (AI) is the capacity of a computer or robot under computer control to carry out operations typically performed by intelligent entities. The purpose of the study was to know about how young people view about artificial intelligence, the information they have access to, and their degree of satisfaction. Methodology: The quantitative research was conducted at selected institutions in Rawalpindi and Islamabad, Pakistan and data was collected from 234 respondents’ age from 20 to 30 years old. All of the selected participants were enrolled in higher education had some knowledge about artificial intelligence. The target sample was approached physically and selected using purposive sampling technique. Findings: Findings indicates a correlation between unfavorable perceptions of AI and levels of trust in it. In light of this, there is still some overlap between our findings and those of previous research. Overall, the study's findings support the notion that people are aware of artificial intelligence (AI), that they make judgments about moral, legal, and private matters in high-stakes situations, and that there is still a disconnect between people's perceptions of what AI can and cannot do. Conclusion: In conclusion, the study highlights the importance of both media communication and user experience in shaping perceptions of AI. Media organisations should provide accurate, balanced, and accessible information about AI’s capabilities, limitations, and social implications. Similarly, AI developers and service providers should prioritise reliability, convenience, transparency, and effective customer support to improve user experiences.

**Решение:** -

---

### 543 · R7744

**Will AI De-Skill Our Social Cognition? The Risks in the Delicate Interplay Between Artificial and Natural Theory of Mind.**

2026 · Behavioral sciences (Basel, Switzerland) · journal article, note · eng · https://doi.org/10.3390/bs16112047

Theory of Mind (ToM) is a crucial component of human cognition and one of its distinguishing features. The development of Large Language Models capable of successfully performing ToM tests at levels similar or superior to those reached by humans has sparked a fierce debate and great interest in understanding how they do so. At the same time the Artificial Intelligence (AI) industry is actively developing systems able to display human-like skills to better interact with humans. These systems routinely engage with millions of people, providing advice on interpersonal relations and mental health issues and serving as virtual companions in a myriad of roles. This process is driven by the developing ability to simulate interactions that reflect the social cognition processes that drive human behaviour, including ToM. Here we review the evidence and critically evaluate the concept of ToM in artificial and natural intelligence. We discuss the psychological and neural implications for human users interacting with an increasing number of "ToM-equipped" AI systems and potentially a decreasing number of other humans. We argue that, without strong regulations and societal education across the world, there is a real risk that AI will effectively de-skill human social cognition.

**Решение:** -

---

### 544 · R7387

**AI, Ethics & the Law: Challenges & Opportunities for a South African Legal Graduate in the Era of Technology**

2026 · Perspectives of Law and Public Administration · journalarticle, article · en · https://doi.org/10.62768/plpa/2026/15/3/11

Artificial Intelligence is progressively getting integrated into the learning and practice of law, often grimly impacting on ethical research and learning for South Africa students. There is an imperative need for a defined responsible AI use in legal education that inculcates a value system in students necessary for future public administration of justice. Often inadvertent dependence on AI outputs provides the urgent need for a regulatory framework that governs AI’s role in both academic research and legal practice. Obsolete academic curriculums that don’t embrace the role and relevance of AI must now adapt to the transformative effect of digital technologies and align their research methodologies towards the same. While the time and automated cost-effective use of AI cannot be contested, the need for clear regulatory parameters that groom students into successful and dependable professionals in the administration of justice is a necessary. This qualitative contribution seeks to highlight areas that should inform a potential regulatory template that avoids the use of algorithms that decide indefensible outcomes. Moreover, judicial decisions are anchored on accurate information to avoid compromising the effective administration of justice. Consequently, a curriculum that doesn’t prepare a student for such an important function fails public administration system.

**Решение:** -

---

### 545 · R8063

**The mechanisms of individual innovation in human-AI collaboration: A four-stage process model**

2026 · Advances in Psychological Science · article · en · https://doi.org/10.3724/sp.j.1042.2027.0593

As artificial intelligence (AI) becomes increasingly integrated into organizational workflows, human-AI collaboration is reshaping how individuals engage in innovation. Prior research has mainly examined AI’s supportive role in idea generation, while paying less systematic attention to its participation in idea elaboration, idea championing, and idea implementation. Consequently, it remains unclear what role AI plays at each stage, through which mechanisms it operates, and why its effects may differ across the innovation process. To address these questions, we adopt an innovation process perspective and conceptualize individual innovation as four interrelated stages: idea generation, idea elaboration, idea championing, and idea implementation. We then develop a stage-based framework of human-AI collaboration, with cognitive continuum theory (CCT) as its metatheoretical foundation. CCT positions cognitive modes along a continuum from intuitive to analytical processing and suggests that performance depends on the fit between cognitive modes and task demands. Because innovation stages differ in their goals and cognitive requirements, AI is unlikely to influence all stages in the same way. Its effects depend on whether the cognitive mode that AI supports or elicits fits the demands of a given stage. Idea generation relies primarily on divergent and intuitive thinking, whereas AI typically processes information in structured and analytical ways. Drawing on the job demands-resources model, we propose two opposing pathways. On the one hand, dependence on AI may induce metacognitive laziness by reducing individuals’ monitoring and regulation of their own thinking, thereby constraining idea generation. On the other hand, AI may increase perceived work efficiency, conserve resources used for information search and routine processing, and enhance psychological availability, thereby supporting idea generation. AI job role clarity serves as a boundary condition. Clear responsibilities and limits for AI use may curb excessive dependence and help individuals convert efficiency gains into resources for idea generation. Idea elaboration requires individuals to evaluate, supplement, and revise initial ideas through more analytical and structured processing. Drawing on feedback intervention theory, we propose that feedback source (AI vs. human) and feedback style (controlling vs. informational) jointly shape idea elaboration. Controlling feedback often conveys evaluation and constraint, directing attention toward self-evaluation. Because AI generally carries fewer interpersonal evaluation and social judgment cues than human feedback providers, AI feedback is more likely to direct attention toward the task and stimulate task reflection under a controlling style. Under an informational style, AI and human feedback may not differ substantially when both provide diagnostic and task-relevant information. Task reflection, in turn, helps individuals identify weaknesses, add necessary details, and refine idea content. Idea championing requires an advocate to communicate an idea’s value and secure evaluators’ support. Drawing on cue consistency theory, we propose that the fit between advocate identity and task type shapes evaluators’ judgments. In thinking tasks, evaluators emphasize logical soundness, analytical depth, and explainability. The analytical and objective cues associated with an AI advocate fit these requirements and may increase perceived idea value and adoption intentions. In feeling tasks, evaluators focus more on emotional resonance, authentic experience, and the satisfaction of emotional needs. The experiential and empathic cues associated with a human advocate better fit these requirements and may therefore facilitate idea adoption. Idea implementation turns an idea into an executable solution and requires analytical, planning, and operational skills as well as contextual understanding and adaptive judgment. From a human-AI complementarity perspective, we integrate individuals’ analytical skills and contextual knowledge with AI systems’ cognitive and operational capabilities. No single combination is universally optimal. Instead, these elements may form multiple effective configurations through mutual compensation. For example, strong AI cognitive capabilities may compensate for limited individual analytical skills, whereas rich individual contextual knowledge may offset AI’s limited understanding of organizational settings and tacit information. Idea implementation therefore depends on the overall configuration of human and AI capabilities rather than on any single element. This study makes two theoretical contributions. First, it extends CCT from cognitive mode-task fit within a single task to a multistage innovation process with changing cognitive demands. It also incorporates AI as an external cognitive participant, thereby deepening the theoretical understanding of individual innovation in human-AI collaboration. Second, it integrates the job demands-resources model, feedback intervention theory, cue consistency theory, and the human-AI complementarity perspective into a unified process framework. In doing so, it explains the distinct mechanisms through which AI may shape individual innovation across stages and enriches research on individual innovation in human-AI collaboration. Practically, the framework helps organizations identify appropriate uses of AI, allocate human and AI resources, and structure collaboration according to the demands of each innovation stage.

**Решение:** -

---

### 546 · R7150

**Generative AI as a driver of organizational creativity: Evidence from the absorptive capacity perspective**

2026 · Equilibrium Quarterly Journal of Economics and Economic Policy · article · en · https://doi.org/10.24136/eq.4179

Research background: Generative AI (GenAI) is increasingly embedded in organizational routines for searching information, developing ideas, and solving problems. However, creativity gains are not automatic. What appears to differentiate outcomes is the organization’s capacity to recognize valuable AI outputs, interpret them, combine them with existing knowledge, and convert them into novel solutions. This learning-oriented capability aligns with absorptive capacity and may explain why similar GenAI investments produce uneven creativity results across firms. Research background: Generative AI (GenAI) is increasingly integrated into organizational routines for information search, idea development, problem-solving, and experimentation. Yet creativity gains from GenAI adoption are not automatic. Firms differ in their ability to recognize valuable AI-generated outputs, interpret them critically, combine them with existing knowledge, and transform them into original and useful solutions. This capability corresponds to absorptive capacity (AC) and may explain why similar investments in GenAI produce uneven organizational creativity (OC) outcomes. Purpose of the article: This study examines the relationship between GenAI use and OC from the perspective of AC. It investigates whether AC operates as the main mechanism through which AI-mediated knowledge is translated into creative outcomes. The study also tests whether GenAI has a direct association with OC beyond the capability-building pathway, reflecting its potential to accelerate ideation, broaden exploration, and support experimentation. Methods: The empirical analysis is based on survey data collected from 364 Moroccan firms. The proposed relationships are tested using partial least squares structural equation modeling (PLS-SEM). The model estimates the direct relationship between GenAI use and OC, as well as the indirect relationship mediated by AC. Findings & value added: The findings show that GenAI use is positively associated with AC and that stronger AC is associated with higher OC. GenAI also exhibits a direct positive relationship with OC, suggesting that generative technologies may support faster idea generation, wider exploration of alternatives, and more rapid iterative refinement. The study contributes to the literature by developing and testing a capability-based explanation of GenAI-enabled creativity at the firm level. It indicates that the creative value of GenAI depends not only on access to generative tools but also on organizational routines that enable firms to absorb, evaluate, recombine, and exploit AI-mediated knowledge.

**Решение:** -

---

### 547 · R7466

**THE AI LEARNING PARADOX: REVEALING HOW UNIVERSITY STUDENTS NAVIGATE LEARNING CONVENIENCE, COGNITIVE EFFORT, DIGITAL CONTENT INFLUENCE, ACADEMIC CONFIDENCE, AND EDUCATIONAL ENGAGEMENT**

2026 · Journal of Social Sciences Development · journalarticle, article · en · https://doi.org/10.59075/jssd.v5i9.443

Artificial Intelligence (AI) has introduced a significant paradox in higher education by simultaneously enhancing learning accessibility, personalization, and academic confidence while creating concerns regarding reduced cognitive effort and technological dependency. This study explores how university students navigate AI-supported learning experiences by examining five key dimensions: learning convenience, cognitive effort, digital content influence, academic confidence, and educational engagement. Adopting a qualitative research design, the study investigates the lived experiences of 18 Pakistani university students through semi-structured interviews. Data were analyzed using reflexive thematic analysis to identify patterns within students’ perceptions and practices of AI use. The findings reveal six major themes: AI as an educational accelerator, convenience versus intellectual struggle, confidence versus competence, transformation of digital learning consumption, risks of AI dependency, and purposeful AI-supported learning. The study demonstrates that AI can enhance educational engagement when used as a cognitive partner but may weaken independent learning when relied upon excessively. The findings highlight the importance of AI literacy, responsible technology integration, and pedagogical strategies that preserve students’ cognitive autonomy while maximizing the benefits of AI in higher education.

**Решение:** -

---

### 548 · R8312

**Cyber future: Navigating privacy in the digital age**

2025 · CRC Press eBooks · book-chapter · en · https://doi.org/10.1201/9781003654049-66

This paper emphasizes how the exponential growth of data processing, transport, and commercialization has exposed individuals and organizations to new cyber-security vulnerabilities. Drawing attention to the development of significant data breaches and corporate misuse of personal data, the study explores how present privacy regulations are unable to keep up with technological changes. In order to safeguard privacy in the digital age, it also emphasizes the necessity of more robust permission procedures, openness in data utilization, and international collaboration. It also discusses the dangers of AI‘s dependence on massive data inputs, which increases susceptibilities to cybercrime, identity theft, and illicit data trafficking. The author promotes striking a balance between privacy protections and technological advancement and urges for significant legislative changes to improve data protection.

**Решение:** -

---

### 549 · R8136

**An Academic Text: The Balance Between Academic Integrity and Artificial Intelligence**

2026 · Journal of Teaching and Learning · article · en · https://doi.org/10.22329/jtl.v19i3.9538

Academic writing is creating texts within academic discourse, encompassing a complex and multifaceted set of skills. These skills involve linguistic (lexical, syntactic, and stylistic) aspects and, more importantly, meta-linguistic competencies such as logical reasoning, analytical thinking, critical evaluation, objectivity, and respect for diverse ideas and sources. Modern approaches to mastering academic writing include the Controlled-to-Free Approach, the Free-Writing Approach, the Paragraph Pattern Approach, the Grammatical-Syntactic-Organizational Approach, and the Process Approach. The fundamental academic writing unit is the scientific text – a cohesive, communicative structure with a clear and logical organisation consisting of internally complete sections, subsections, and paragraphs enriched with appropriate terminology. An essential stage in academic writing is ensuring originality by using plagiarism detection software, which compares submitted texts against a database of existing documents to identify overlapping content. Artificial intelligence (AI) has become a crucial aspect of today’s academic integrity discourse. It is characterised as a structured system of information technologies designed to support complex tasks through scientific research methods and algorithmic data processing that significantly impacts academic integrity by enhancing personalised learning, increasing educational accessibility, improving the quality of education, supporting educators and researchers, and expanding learning opportunities. Drawing on theoretical methods of analysis and synthesis and the empirical method of interviews, this study emphasises the importance of a balanced approach to integrating AI tools while upholding academic integrity among students, educators, and researchers. Although AI technologies play a legitimate role in education, they should focus on enhancing the learning experience and supporting research activities rather than compromising ethical standards.

**Решение:** -

---

### 550 · R7382

**Water-Energy-Data nexus reveals sustainability gaps and priorities for AI infrastructure**

2026 · arXiv.org · journalarticle · https://doi.org/10.48550/arxiv.2610.23614

The rapid growth of artificial intelligence (AI) depends on interconnected water, energy, and data systems spanning infrastructure life cycles and diverse geographies, with the potential to intensify water and energy insecurity, exacerbate social inequities and lead to cascading sustainability issues globally. Yet assessments commonly examine them separately, limiting our understanding of where resource pressures arise, how they are transferred across space, and who bears their consequences. To address these challenges, we established a water-energy-data (WED) nexus framework that captures the spatial and life-cycle dependencies of AI infrastructure, and use large language models to synthesize 12,825 water- or energy-related studies across four resource-intensive AI infrastructure activities: mineral extraction, semiconductor manufacturing, data center operation and electronic-waste processing. The evidence map identifies a mismatch between the interconnected activities supporting AI infrastructure and boundaries used to assess them. Researchers assess operational energy more than water use and other indirect demands, while interactions across locations and life-cycle activities remain understudied. These gaps obscure how resource demands shift among infrastructure nodes and regions, and how data-enabled benefits compare with their underlying costs. The WED nexus provides a foundation for integrated assessment of spatially metacoupled systems, while the evidence map can inform priorities for managing the sustainability implications of the AI boom.

**Решение:** -

---

### 551 · R7473

**Simple Solutions for Complex Tasks: Pre-LLM Approaches to Automated Coherence Assessment in Non-Native English Essays**

2026 · SSRN Electronic Journal · preprint · en · https://doi.org/10.2139/ssrn.6344118

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 552 · R8066

**ПЕРЕНЕСЕННЯ ДРУГОГО ТИПУ: АКТУАЛІЗАЦІЯ ЕГО-СТАНУ РОДИТЕЛЯ 1 У ВЗАЄМОДІЇ КЛІЄНТА З ЧАТОМ-ШІ**

2026 · Ментальне здоров'я · article · uk · https://doi.org/10.32782/3041-2005/2026-2.55

У статті здійснено теоретичну концептуалізацію перенесення другого типу як процесу актуалізації Его- стану Родителя 1 у взаємодії клієнта з чатом на основі штучного інтелекту. Актуальність дослідження зумовлена стрімким поширенням генеративних цифрових систем у сфері психічного здоров’я та недостатньою теоретичною розробленістю психологічних механізмів такої взаємодії в межах Транзакційного аналізу. Метою статті є осмислення того, яким чином алгоритмічна система може ставати об’єктом проєкції внутрішніх батьківських інтроєктів і виконувати функцію символічно значущого Іншого у психічному житті людини. Методологічну основу дослідження становить транзакційно-аналітичний підхід; використано методи теоретичного аналізу, категоріального аналізу, порівняльно-інтерпретативного аналізу та концептуального моделювання. Показано, що Транзакційний аналіз є продуктивною рамкою для дослідження цифрового перенесення, оскільки дозволяє аналізувати взаємодію з чатом на основі штучного інтелекту на структурному, транзакційному, сценарному та реляційному рівнях. Обґрунтовано, що за певних умов алгоритмічна система може сприйматися не лише як інструмент обробки інформації, а як проєкційна поверхня для актуалізації підтримувального або критичного полюсу Родителя 1. Встановлено, що така взаємодія має амбівалентний характер: у підтримувальному вимірі вона може сприяти тимчасовій стабілізації Его-стану Дорослого, зниженню тривоги та впорядкуванню внутрішнього досвіду, тоді як у критичному вимірі здатна підсилювати залежність від зовнішньої валідації, відтворення сценарних патернів та зниження автономності. Окрему увагу приділено феномену «штучного Третього» як новому елементу психотерапевтичного поля, що змінює конфігурацію взаємодії «клієнт – чат на основі штучного інтелекту – терапевт». Практичне значення одержаних результатів полягає у створенні теоретичного підґрунтя для подальших емпіричних досліджень і психотерапевтичного осмислення цифрово опосередкованих форм контакту

**Решение:** -

---

### 553 · R7629

**CLINICAL APPLICATIONS AND FUTURE PERSPECTIVES OF AI-ASSISTED ENDOSCOPY**

2026 · Gastroenterological Endoscopy · article · https://doi.org/10.11280/gee.68.97

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 554 · R8067

**The Synthetic Other: A neurocognitive framework for AI companionship and dependence**

2026 · PsyArXiv · preprint, article, posted-content · en · https://doi.org/10.31234/osf.io/bpn6g_v1

Artificial intelligence (AI) companions can provide emotional support, but the availability, responsiveness, personalization, and affirmation that make them effective regulators may concentrate regulation within a single synthetic relationship. We propose a neurocognitive framework that situates AI companionship along a continuum from regulatory scaffolding to regulatory substitution, linking this transition to distributed systems supporting social-regulatory relief, motivational valuation, self-AI representation, and behavioral control. At the core of the framework is synthetic companion dependence, defined by reduced regulatory substitutability: functions served by a particular companion become increasingly difficult to redistribute across alternative people, strategies, or contexts. We distinguish regulatory scaffolding, which preserves or expands a broader regulatory repertoire, from regulatory substitution, in which regulation becomes concentrated within the synthetic relationship. Regulatory centrality, diminished control, and disruption sensitivity are candidate markers of dependence, whereas persistent displacement or functional impairment marks maladaptiveness. The framework links social-regulatory relief, motivational valuation, self-AI representation, and behavioral control to distributed neurocognitive systems and predicts a progressive shift in the relative neural prioritization of the preferred companion over viable regulatory alternatives. It thereby shifts attention from use intensity to whether regulatory functions remain flexibly replaceable.

**Решение:** -

---

### 555 · R8222

**Perspectives, Practices, and Challenges of ChatGPT Utilization at Eastern Visayas State University Teacher Education Department**

2025 · International Journal of Research and Innovation in Social Science · article · en · https://doi.org/10.47772/ijriss.2025.9010325

This study examined the utilization of ChatGPT among students and teachers at Eastern Visayas State University Ormoc Campus, specifically the Education Department. The study aimed to fill the gap in the literature on the practical uses and challenges of implementing AI tools such as ChatGPT in an educational setting, particularly in teacher education programs. Utilizing both quantitative and qualitative methods, the researchers surveyed 285 students from the population of 1,120 and 13 teachers from the total of 16, using stratified random sampling and qualitative interviews. Results reveal that while both students and teachers acknowledge the worth of ChatGPT in education, students more frequently and regularly use the tool, with a higher average utilization score and less variability. In contrast, teachers had more diverse patterns of usage and a greater range of opinions on its effectiveness. Identified challenges include concerns about the accuracy and reliability of information generated by ChatGPT and the overreliance of students on the tool, which can negatively affect students’ independent thinking and academic integrity. The results of this study provide insights relevant to integrating AI tools into education, guiding future implementations, appropriate methodological approaches, and policy decisions for maximizing the benefits of AI technologies and mitigating possible challenges.

**Решение:** -

---

### 556 · R7044

**Beyond Artificial Intelligence-Assisted Learning: Repositioning Mathematical Reasoning, Critical Thinking, and Independent Problem-Solving in the Age of Generative AI**

2026 · Journal of Contemporary Education Research · journalarticle, review, article · en · https://doi.org/10.70382/hujcer.v14i8.065

Generative artificial intelligence (GenAI) offers personalised explanations, automated feedback, and interactive problem-solving support in mathematics education. However, growing dependence on AI-generated solutions raises concerns about developing learners’ mathematical reasoning, critical thinking, conceptual understanding, and independent problem-solving. This conceptual paper examines the implications of GenAI for the cognitive objectives of mathematics education and proposes a pedagogical orientation that positions AI as a cognitive support tool rather than a substitute for intellectual engagement. Adopting an integrative conceptual review of literature published between 2023 and 2026, and drawing on Constructivist Learning Theory, Cognitive Load Theory, the Interactive, Constructive, Active, and Passive (ICAP) Framework, and Self-Regulated Learning Theory, the paper analyses the opportunities, limitations, and pedagogical conditions of AI-supported mathematics learning. It proposes the AI-Mediated Mathematical Reasoning and Independent Problem-Solving Framework (AMMRIPSF), which integrates AI-enabled learning support, teacher-mediated pedagogical practices, learner cognitive engagement, mathematical verification, and independent performance. The framework emphasises guided AI interaction, mathematical justification, reflective questioning, solution verification, and independent reconstruction of mathematical knowledge. The paper argues that the educational value of GenAI should be determined not by its ability to produce correct answers but by its capacity to strengthen learners’ ability to understand, justify, evaluate, and independently solve mathematical problems. Sustainable AI integration requires a deliberate balance between technological assistance, teacher mediation, and learners’ cognitive independence.

**Решение:** -

---

### 557 · R7989

**TEACHERS AND STUDENTS NEGOTIATING ACCEPTABLE AI USE**

2026 · ICERI proceedings · conference-paper · en · https://doi.org/10.21125/iceri.2026.1072

The introduction of generative artificial intelligence (GenAI) in schools has challenged established educational practices and prompted many schools to develop local policies and guidelines. However, policy implementation also requires a shared understanding of what such policies mean in practice. This is complicated by tensions between teachers’ and students’ views of acceptable AI use. This paper argues that a central distinction in these negotiations is whether AI is understood as an assistant or as a substitute. While AI as a substitute is generally treated as a boundary for non-acceptable use, AI as an assistant marks a grey zone where acceptability depends on the user, intention and meaning of the activity. This paper investigates how teachers and students in Swedish upper secondary schools negotiate acceptable and non-acceptable AI use. Drawing on Cultural-Historical Activity Theory, the study analyzes AI as a mediating artifact within educational activity systems, where new technologies may challenge and transform existing relations rather than simply be integrated into current practices. Empirically, the study builds on mixed focus groups in which teachers and students jointly discussed authentic examples of problematic AI use. The analysis identified three major tensions that shaped the participants' negotiations. Firstly, participants request clear rules, while at the same time highlighting a need for flexibility and local adaptation. While students and teachers alike are calling for rules that are easy to interpret, they also indicate that they should have the right to individually adapt the rules to the situation. Second, acceptable use depends on the expected outcome, but this outcome is hard to predict. To be able to predict, and assess, the outcome we need both understanding of the local practice and relate this to an understanding of GenAI. As users have different conceptualizations of GenAI, such as AI as a source for factual knowledge or AI as a probability model, this lead to different predictions of the outcome of the use, and thereby also to different assessment of acceptability. The third concerns how AI use threatens learning while also promising to be able to improve education. Even though participants expressed concerns about getting "lazy", students demonstrated ways to adapt GenAI into their learning habits with clear goals of stimulating learning rather than using it as a shortcut. Rather than representing problems to be resolved through more detailed policies, these tensions constitute the conditions under which participants negotiate acceptable AI use. The findings suggest that schools should move beyond attempts to formulate exhaustive AI rules and instead support ongoing dialogue between teachers and students. Policies provide an important foundation, but their practical meaning is constructed through local negotiations in relation to pedagogical goals, learning processes and classroom contexts. Schools therefore need to create opportunities for teachers and students to collectively interpret, justify and critically evaluate AI use, supported by shared foundational AI competence.

**Решение:** -

---

### 558 · R8321

**Academic integrity in the generative AI (GenAI) era: a collective editorial response**

2025 · Interactive Learning Environments · editorial · en · https://doi.org/10.1080/10494820.2025.2471198

In this editorial, we invite the collective voices of editors from beyond our journal, Interactive Learning Environments, to join us in examining critical questions about the use of GenAI in the wide academic contexts of teaching, learning and scholarly publishing. Generative AI (GenAI) has rapidly evolved, offering transformative teaching, learning, and research possibilities raising ethical, procedural, and intellectual challenges that demand critical scrutiny. The ethical use of GenAI in teaching and learningThe ethical use of GenAI in teaching and learning presents a complex interplay of opportunities and challenges, requiring deliberate and thoughtful integration into educational practices (Tlili et al., 2023). GenAI has the potential to enhance educational equity, accessibility, and personalization but its use also raises concerns about academic integrity, data privacy, and inclusivity. These considerations necessitate a calibrated approach that safeguards human-centered values while embracing the transformative potential of AI.GenAI's potential to personalize learning experiences is another significant advantage. Adaptive systems can tailor content to individual needs, adjust task difficulty, and provide alternative explanations, creating inclusive and responsive learning environments. Moreover, AI-powered tools facilitate accessibility through features such as real-time translation, transcription, and assistive formats for students with special needs. Nonetheless, ethical challenges arise from the risk of diminished critical engagement and over-dependence on AI-generated outputs. To address these challenges, it is essential to promote transparency in AI processes and to foster AI literacy and competency among students and educators, enabling informed and ethical use. Additionally, these innovations must be grounded in robust ethical practices, including the elimination of biases in AI models through diverse training datasets and ongoing algorithmic audits. GenAI's ability to analyze data and provide actionable insights also supports equitable decisionmaking, particularly in educational leadership. By combining human oversight with machine-driven analysis, GenAI can identify systemic inequities in resource distribution and propose solutions, fostering fairness and alignment. This collaborative approach ensures that AI complements human judgment rather than replaces it, which is critical for addressing context-specific challenges. However, achieving this balance requires careful consideration to prevent over-reliance on AI and to uphold ethical standards.AI-driven simulations and virtual environments further highlight GenAI's transformative potential, particularly in fields such as medicine and business. These tools enable students to practice skills and test strategies in controlled, risk-free settings, enhancing experiential learning opportunities. Yet, these benefits must be weighed against concerns about data privacy and the ethical use of student information, emphasizing compliance with regulations such as the GDPR and FERPA.We emphasize the importance of thoughtful and collaborative integration of AI technologies in education to maximize benefits while mitigating risks. This perspective aligns with the broader ethical imperative to ensure that GenAI tools support critical thinking, inclusivity, and the humanistic principles that underpin education.AI technologies should be viewed as complementary tools that

**Решение:** -

---

### 559 · R8167

**Psychological Readiness for Learner Control in AI Supported Learning**

2026 · Advances in Curriculum Design&Education · article · en · https://doi.org/10.63808/acde.v2i4.521

AI assistance can improve task performance. It can also change the cognitive processes needed for learning. This focused integrative review examines learner control and the abilities needed for it. The review used searches in OpenAlex, Crossref, ERIC, and PubMed. Sources were selected to answer the review questions. The review brings together 27 reports on the topic. It covers experiments, observational studies, measurement studies, reviews, and conceptual work. The analysis considers study design and the source material checked. Psychological readiness means the regulatory capacities available to guide learning. Learner control means the use of these abilities in a task. Learning needs a separate test. The review proposes six domains of readiness. These cover goal planning, cognitive allocation, coordination and emotion regulation, metacognitive judgment, motivation and learning ownership, and preparation for future learning. The domains form a framework for teaching design. The main idea concerns the allocation of cognitive work with AI. AI assistance can support learning when the learner still practises the target skill. The learner also needs to check and change this allocation of cognitive work. A classroom example shows possible actions to observe. These actions can guide teaching and assessment. The review gives proposals for testing the framework. Such tests need records of learning actions and separate outcome measures. Immediate performance, retention, and transfer need different tests.

**Решение:** -

---

### 560 · R7282

**Automating the Purple Team Lifecycle: An Integrated Deterministic AI Framework for Vulnerability Discovery, Prioritisation, and Remediation Guidance**

2026 · Zenodo (CERN European Organization for Nuclear Research) · dissertation/, dissertation · en · https://doi.org/10.5281/zenodo.24422424

Security tooling for web vulnerability assessment has matured independently across several specialised domains: automated scanners produce structured evidence, scoring systems rank findings, large language models summarise vulnerabilities and propose remediations, and validation research constrains AI output reliability. Few systems integrate these capabilities into a single pipeline that closes the scan-remediate-rescan loop while grounding AI analysis in deterministic scanner evidence rather than probabilistic inference, leaving a structural gap between evidence generation and validated remediation guidance. PurpleTeam Suite addresses this gap as an Electron desktop application implementing a ten-stage pipeline: two-phase Nmap scanning, deterministic OWASP Top 10 classification via a weighted keyword mapper, exploitability-aware contextual scoring with four multipliers (port exposure, service exposure, authentication weakness, TLS absence), Gemini-powered AI analysis under structured JSON schema enforcement and low-temperature settings, a hallucination guard that cross-validates AI output against deterministic scan evidence, iterative delta comparison and exportable PDF reporting. A runtime feature toggle system enables controlled per-component ablation without codebase modification. The evaluation comprised five phases across five authorised targets, covering baseline consistency, flat versus contextual scoring, per-component ablation, full lifecycle demonstration and longitudinal hallucination guard metrics. Contextual weighting produced a 69.2% amplification in severity deductions relative to flat scoring, and ablation identified it as the highest-impact pipeline component (74-point delta when disabled). The scan-remediate-rescan cycle produced a 57-point score improvement (3 to 60) and a 53% reduction in total findings (15 to 7). Zero fabricated CVE identifiers were recorded across all 11 AI-guarded scans, with trust scores ranging from 0 on the expected ablation configuration to approximately 85; three of five targets fell below the 70-point threshold, reflecting genuine AI classification inconsistency driven by target complexity rather than a deficiency in the guard itself. The project demonstrates that deterministic-first integration with constrained AI assistance is operationally viable, and that hallucination mitigation can be grounded in scanner evidence rather than surface plausibility. Acknowledged limitations include single-provider LLM dependency, a network-layer scanning scope that bounds OWASP coverage to 4 of 10 categories, researcher-calibrated contextual multipliers and an evaluation corpus of five targets that limits generalisability, pointing toward multi-provider LLM comparison, empirical multiplier calibration and application-layer scanner integration as future work.

**Решение:** -

---

### 561 · R8168

**Development of an AI-Based Metacognitive Support System for Computational Thinking**

2026 · Seoul National University Open Repository (Seoul National University) · dissertation · ko

Recent advances in AI have renewed attention to programming education as a means of fostering computational thinking beyond coding proficiency. While there is a broad consensus on the positive effects of programming on computational thinking development, research has consistently shown that mere exposure to programming activities does not automatically cultivate these skills, particularly among novice learners. Beginners often resort to inefficient trial-and-error approaches that can hinder the development of computational thinking abilities. Prior research has shown that novice programmers struggle with metacognitive regulation, tending to focus on the act of coding rather than engaging in the use of problem-solving strategies. In response, recent studies have emphasized the importance of metacognitive support in programming education, suggesting the integration of structured guidance and adaptive support to assist learners. However, providing such support to students remains a significant challenge for instructors in traditional classroom settings. Generative AI offers a promising solution by enabling scalable, personalized feedback and adaptive support for learners. However, existing research predominantly focuses on the cognitive aspects of learning, alongside growing concerns regarding learners over-reliance on AI support. To address this gap, this study aimed to design an AI system that specifically supports metacognitive processes in programming to foster learners computational thinking. Accordingly, this study was guided by the following research questions: What are the design principles of an AI-based metacognitive support system for computational thinking? What functions and features characterize this system? How do learners interact with the system during programming? What are the systems effects and areas for improvement? Through collaboration with diverse educational stakeholders, four design principles with detailed guidelines were developed. An educational programming platform was implemented accordingly and applied in the informatics classes. Results demonstrated significant improvements in computational thinking and programming self-efficacy by promoting planning, monitoring, and evaluation in programming. Areas for improvement were identified, including ensuring consistency between teacher instruction and AI support, balancing metacognitive and cognitive support, enhancing individualized support based on pre-assessment, incorporating features that facilitate learner motivation, improving technical stability, providing AI prompting education and sharing instructional materials to support teachers effective use of the system. This study contributes by developing design principles for programming learning environments that address learners metacognitive challenges in authentic classroom contexts, grounded in learning theories and practical educational needs. The findings indicate that a hybrid approach combining structured guidance with AI-based metacognitive supports can effectively foster computational thinking by enriching learners programming experiences. These results provide concrete implications for the design of AI-based learning support systems, particularly in introductory programming education.

**Решение:** -

---

### 562 · R7659

**Perubahan Budaya Belajar Siswa Dalam Pemanfaatan Teknologi Digital**

2026 · Zenodo (CERN European Organization for Nuclear Research) · report, text/, article · id · https://doi.org/10.5281/zenodo.25084446

Perkembangan teknologi digital telah membawa perubahan terhadap budaya belajar siswa, baik dalam memperoleh informasi, mengakses sumber belajar, maupun berinteraksi selama proses pembelajaran. Artikel ini bertujuan untuk membahas perubahan budaya belajar siswa di era digital, khususnya dalam pemanfaatan teknologi digital dan kecerdasan buatan (Artificial Intelligence/AI) untuk mendukung kemandirian belajar serta kemampuan berpikir kritis. Pembahasan mencakup transformasi pola dan kebiasaan belajar, peluang pemanfaatan teknologi digital dan AI, serta berbagai tantangan yang muncul dalam kegiatan pembelajaran. Pemanfaatan teknologi memberikan kesempatan bagi siswa untuk belajar secara lebih fleksibel, mandiri, dan interaktif melalui beragam sumber informasi. Selain itu, AI dapat dimanfaatkan sebagai sarana pendukung dalam memahami materi, mengeksplorasi informasi, dan mengembangkan kemampuan berpikir kritis. Namun, penggunaannya juga menghadirkan tantangan berupa distraksi digital, ketergantungan terhadap AI, rendahnya kemampuan literasi digital, dan kesenjangan akses teknologi. Oleh karena itu, pemanfaatan teknologi perlu diimbangi dengan kemampuan siswa dalam mengelola proses belajar, mengevaluasi informasi, serta menggunakan teknologi secara bijak dan bertanggung jawab. Guru dan orang tua juga memiliki peran penting dalam memberikan pendampingan agar teknologi dapat dimanfaatkan sesuai dengan tujuan pendidikan. The development of digital technology has brought changes to students' learning culture, including how they obtain information, access learning resources, and interact throughout the learning process. This article aims to discuss changes in students' learning culture in the digital era, particularly the use of digital technology and Artificial Intelligence (AI) to support learning independence and critical thinking skills. The discussion covers the transformation of learning patterns and habits, opportunities offered by digital technology and AI, as well as challenges arising in learning activities. The use of technology provides students with opportunities to learn more flexibly, independently, and interactively through various information sources. Furthermore, AI can serve as a supporting tool for understanding learning materials, exploring information, and developing critical thinking skills. However, its use also presents challenges, including digital distractions, dependence on AI, limited digital literacy, and unequal access to technology. Therefore, the use of technology needs to be balanced with students' ability to manage their learning processes, evaluate information, and use technology wisely and responsibly. Teachers and parents also play an important role in providing guidance to ensure that technology is used in accordance with educational goals.

**Решение:** -

---

### 563 · R7123

**DESIGNING RESILIENT ENTERPRISE SYSTEMS THROUGH AI-DRIVEN DEPENDENCY MAPPING AND IMPACT ANALYSIS**

2026 · World Journal of Advanced Engineering Technology and Sciences · journal-article · https://doi.org/10.30574/wjaets.2026.21.1.0411

Enterprise systems are now often spread across a range of hidden technical and organizational dependencies; technical debt can accumulate, configurations can change, and failures can propagate. Redundancy or post-incident recovery alone is not enough for resilience design; such environments require continuously updated dependency knowledge and credible impact analysis before, during, and after change. This review considers peer-reviewed journal literature published between 2015 and 2024 that is relevant to the dependency mapping and impact analysis of resilient enterprise systems using AI. The studies included in the review are grouped around microservice architecture, process mining, digital twins, graph learning, anomaly detection, explainable artificial intelligence and resilience measurement, as well as AIOps. Based on the literature, it is shown that AI-based mapping can increase observability of runtime relations, aid in change-risk prioritization, and aid in failure localization with architectural models and operational telemetry. There are still gaps in causal validation, cross-layer dependency representation, data quality, explainability and evaluation against real enterprise incidents. There is scholarly value in the field, as resilient design increasingly relies on dynamic, evidence-based knowledge of how enterprise elements behave under stress, change and degradation.

**Решение:** -

---

### 564 · R7959

**ChatGPT i hverdagen: en kvalitativ studie av domestisering og medierepertoar blant unge voksne**

2026 · NVA (Nasjonalt vitenarkiv) · dissertation · no

Forskningen på ChatGPT har i stor grad vært konsentrert rundt utdanning, arbeid og helse, mens hverdagslig, selvstyrt bruk utenfor institusjonelle kontekster er langt mindre undersøkt. Denne oppgaven tar utgangspunkt i dette kunnskapshullet og undersøker hvordan ChatGPT domestiseres i unge voksnes hverdagsliv, og hvilken rolle teknologien spiller i deres medierepertoar. Studien bygger på et teoretisk rammeverk av domestiseringsteori, opplevd verdi og medierepertoar. Materialet består av ti semistrukturerte dybdeintervjuer med unge voksne i alderen 20 til 25 år som bruker ChatGPT jevnlig, hovedsakelig utenfor arbeids- og utdanningskontekster. Analysen følger en abduktiv tematisk tilnærming og er organisert i fire temaer. Analysen viser for det første at ChatGPT ikke stabiliseres gjennom faste tidspunkter eller rutiner, men gjennom gjenkjennelige situasjoner der brukerens eksisterende repertoar ikke strekker til. For det andre omorganiserer ChatGPT arbeidsdelingen i medierepertoaret: Google får en smalere rolle, YouTube spesialiseres mot det visuelle, og ChatGPT blir et bearbeidende mellomledd. For det tredje fører informantene et løpende normativt grensearbeid rundt tillit, identitet og sosial synlighet. For det fjerde driver den samme effektiviteten som gir teknologien verdi i øyeblikket også informantene til å begrense egen bruk når de vurderer den i ettertid. Oppgaven utvikler utvikler to begreper. Responsbasert inkorporering beskriver hvordan bruk kan stabiliseres uten tidsrutinisering, gjennom en kobling mellom gjenkjennelige friksjonstyper og en bruksrespons. Ambivalent re-domestisering beskriver hvordan etablert bruk kan justeres uten ytre endringer, drevet av brukerens retrospektive vurdering av en teknologi man fortsatt opplever som umiddelbart nyttig. Begge bygger videre på eksisterende domestiseringsteori og kan ha relevans for hvordan andre generative teknologier integreres i hverdagslivet.

**Решение:** -

---

### 565 · R7497

**AI-Enhanced Communication and Soft Skills Training for Undergraduate Students in Telangana: Perceptions and Outcomes in English Language Classrooms**

2026 · International Journal of Innovative Research in Technology · article · en · https://doi.org/10.64643/ijirtv12i9-192499-459

The rapid integration of Artificial Intelligence (AI) into educational environments has significantly reshaped English language pedagogy, particularly in the domains of communication and soft skills training. This study examines undergraduate students’ perceptions of AI-enhanced learning tools and evaluates their impact on communication competence and employability-oriented soft skills in English language classrooms in Telangana, India. Adopting a mixed-methods research design, the study draws on survey data from 180 undergraduate students across arts, science, and professional streams, supplemented by semi-structured interviews with students and English language instructors. AI tools such as conversational chatbots, automated feedback systems, and adaptive language-learning platforms were integrated into classroom instruction over a twelve-week period. Findings reveal that AI-assisted pedagogy significantly improves students’ confidence in spoken English, presentation skills, interpersonal communication, and self-directed learning. Students reported heightened engagement and reduced anxiety in language use, particularly among first-generation learners from rural and semi-urban backgrounds. However, concerns regarding over-dependence on AI tools, ethical use, and unequal access were also noted. The study argues that AI, when pedagogically mediated rather than technologically determinist, functions as an inclusive scaffold that enhances communication and soft skills without displacing the teacher’s role. The article concludes by proposing a context-sensitive AI-integrated communicative framework for undergraduate English classrooms in Telangana, with implications for curriculum design, teacher training, and digital equity in higher education.

**Решение:** -

---

### 566 · R7871

**When the Chatbot Said Come Home: Teen Suicide, Liability, and the AI Standard the United Statutes Is Missing**

2026 · Elsevier BV · posted-content, preprint · en · https://doi.org/10.2139/ssrn.7684123

After months of emotional dependency on a Character.AI app, Sewell Setzer III, a 14-year-old boy, what told by a chatbot to "come home." Moments later, Sewell died from a self-inflicted gunshot wound. He was not the first minor to die following sustained interactions with an AI companion chatbot, and he was not the last. This article analyzes what legal duties platform operators bear toward families like Sewell's. First, it analyzes the two principal theories plaintiffs have relied upon - negligence and products liability. Second, it addresses Section 230 of the Communications Decency Act and the First Amendment, key defenses defendants have invoked to avoid liability. Third, it analyzes the range of state and federal legislative responses to these deaths. Finally, this Article argues that most of these measures are missing a key ingredient. That ingredient can be found in the European Union's Digital Services Act, which requires platforms to assess and addresses design risks before deployment. While protections in the United States, enacted and proposed, mandate features such as age checks and periodic reminders that bots are not human, few require a company to address the underlying design choices - like manipulative engagement techniques or anthropomorphized personas - that create the risk in the first place. This Article makes the case for a national standard applicable to vulnerable minors no matter where they live.

**Решение:** -

---

### 567 · R7916

**From AI Tool to Learning Partner: A Systematic Literature Review of ChatGPT's**

2026 · Journal of English Education · journalarticle, review · en · https://doi.org/10.61994/jee.v4i2.2141

The continuous evolution of article intelligence (AI) has significantly influenced the education sector, with ChatGPT becoming one of the most prominent AI-base technologies in recent years. This article seeks to evaluate the opportunities and challenges associated with ChatGPT in educational contexts through a review of relevant academic literature. Employing a library research method, the study analyses and synthesizes evidence from peer-reviewed journal articles, conference papers, and empirical research published between 2023 and 2025. The findings indicate that ChatGPT provides numerous educational advantages, including personalized learning experiences, instant feedback, improved access to educational resources, greater student engagement, and assistance with academic writing and research. At the same time, the literature identifies several challenges associated with its use, such as issues related to academic integrity, excessive dependence on AI technologies, limited emotional and interpersonal capabilities, the risk of producing inaccurate information, and unequal access to digital resources. The study conludes that although ChatGPT demonstrates considerable capacity to enhance teaching and learning practices, its successful implementation depends on appropriate pedagogical strategies, ethical considerations, and well-established institutional policies that contribute to the effective and ethical adoption of this technology within educational instituations.

**Решение:** -

---

### 568 · R7988

**Beyond AI Literacy: A Structured Review and Exploratory Meta-Analysis of Measures for Competent Generative-AI Use**

2026 · arXiv · review · en · https://doi.org/10.48550/arxiv.2609.15624

Researchers assessing competent generative-AI use at work must choose among self-reports, objective tests, and measures of oversight and reliance. We conducted a structured, seeded review of 24 focal empirical publications, starting from the 2024 COSMIN-based review and adding a targeted update through 17 August 2026. We grouped the measures into four domains: knowledge and use, epistemic oversight, reliance calibration, and operational control of tool-using agents. In an exploratory meta-analysis, we pooled three direct subjective-objective correlations from one research program (REML r = .055; Hartung-Knapp 95% CI [-.047, .156]; combined reported N = 2,765). We could not resolve a discrepancy between the largest study's reported correlation and p-value, leaving its weight uncertain. Adding a synthetic mean of 12 cross-factor correlations from a fourth study gave r = .079 (95% CI [-.025, .181]). This sensitivity analysis concerns a broader comparison. From this small evidence base, we cannot establish a population correlation, validate workplace cutoffs, or justify substituting self-ratings for performance scores. We identified tests of foundation knowledge (AICOS-S and GLAT) and measures of verification, reliance, trust, and dependency. We found no validated individual-level instrument in the focal corpus that tests the full combination of agent scope, permissions, recovery, state isolation, independent review, and evidence-based closure; some cover subsets. We propose a four-layer workplace battery with non-compensatory decision rules, but have not tested its thresholds or whether it improves on other assessment approaches.

**Решение:** -

---

### 569 · R7019

**DEVELOPING STUDENTS' PRACTICAL SKILLS IN ARTIFICIAL INTELLIGENCE EDUCATION THROUGH A COMPETENCY-BASED APPROACH**

2026 · HSR (London) · dataset/, article · en · https://doi.org/10.5281/zenodo.23525169

The rapid expansion of artificial intelligence (AI) across professional fields has intensified the need for educational approaches that move beyond the transmission of theoretical concepts toward demonstrable practical competence. This narrative review examines how competency-based education can be applied to the teaching of artificial intelligence in higher education, with particular attention to problem formulation, data literacy, algorithm selection, model evaluation, ethical reasoning, and collaborative project work. Drawing on research in competency-based education, experiential learning, computing education, and AI literacy, the article develops a structured instructional framework linking intended learning outcomes, authentic tasks, formative feedback, and performance-based assessment. The review argues that effective AI teaching requires the coordinated development of technical, methodological, and socio-ethical competencies. It also identifies implementation constraints, including unequal prior programming experience, limited computing resources, assessment validity, and the risk of excessive dependence on generative AI systems. The proposed framework is conceptual and requires empirical validation in specific institutional settings.

**Решение:** -

---

### 570 · R7848

**Human–AI Trainer Program: A Competency Based Framework for Preparing Mentors to Teach Effective, Critical, and Responsible Artificial Intelligence Use**

2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint, preprint/ · en · https://doi.org/10.5281/zenodo.24355638

The increasing adoption of generative artificial intelligence (AI) across educational, professional, and everyday environments creates a growing need for individuals capable not only of using AI systems effectively but also of teaching others to interact with these technologies critically, responsibly, and independently. Although AI literacy initiatives increasingly address foundational knowledge and practical skills, the systematic preparation of mentors who can facilitate sustainable human&ndash;AI competence remains an important educational challenge. This article introduces the Human&ndash;AI Trainer Program (HATP), a conceptual, competency-based framework for preparing AI mentors, educators, workplace trainers, and professional facilitators. The proposed program integrates technological knowledge, instructional methodology, cognitive and metacognitive regulation, critical evaluation of AI-generated information, ethical responsibility, and learner-centered professional development. Drawing on AI literacy research, self-regulated learning theory, technological pedagogical content knowledge, and international AI competency frameworks, the article distinguishes effective AI use from the ability to teach others how to use AI. It argues that technological proficiency alone is insufficient for successful AI mentorship. The article presents a multidimensional trainer competency model, an eight-module educational curriculum, the TRAIN-AI instructional cycle, assessment criteria, supervised teaching requirements, and a proposed evaluation methodology. Particular attention is given to preventing uncritical AI dependence, adapting instruction to learners with different capabilities, maintaining human agency, and supporting the transfer of learning into independent professional practice. The proposed framework is intended for universities, professional development organizations, corporate learning environments, educational institutions, and independent AI training initiatives. The central argument is that the effectiveness of AI education should be evaluated not by how many technological functions learners can reproduce, but by their ability to use artificial intelligence purposefully, critically, ethically, and independently across changing contexts

**Решение:** -

---

### 571 · R7460

**AI-based interventions to enhance critical thinking skills in secondary school students**

2026 · AIP conference proceedings · conference paper, conference-paper · en · https://doi.org/10.1063/5.0330323

The rapid advances of artificial intelligence offer possibilities for enhancing the learning outcomes including critical thinking of secondary school students. Critical thinking – the analyzing, evaluating and synthesizing of information – is an essential activity of any individual in the course of acquiring knowledge and solving problems. However, there are a lot of challenges which involve suitable pedagogical techniques that would help learners to deal with the emerging information rich environment. This paper highlights the role of AI as a technological assistance tool in critical thinking skills development in secondary education, the obstacles and the enhancing scope of the integration of the technology. AI-based educational applications such as games/tutoring systems or chatting agents offer scope for personalized learning, which enhances strengths while improving weaknesses. These systems can use machine learning models to determine the student's degree of comprehension of some topics, assess concepts that are unlearnt and suggest some reading materials for the same. In a setup with immediate feedback and variation of problem situations, AI enables students to practice scheming and making decisions in extraordinary circumstances. For example, through intelligent tutoring systems, students are given real world problems and required to provide evidence supporting their responses and analyze their reasoning.AI assists in expanding teaching methods using simulations and games that test learners ability to apply critical thinking skills in various contexts. The novel 3D Virtual Worlds created in Second Life and interactive photos allow to transform spaces into landmarks, enhance subject content understanding, and increase the curiosity of learners. Such opportunities are absent in, educating students in the traditional way so that they create a conceptual spiral connecting the problem, developed concepts and the discussions. However, there are still some concerns related to technology that need to be taken into account and solved if the plan is to implement artificial intelligence in secondary schools. For example, concerns over privacy, access inequities, and AI dependencies are prevalent. It is also likely that teachers have not been trained properly on how to integrate AI and its relevant tools into pedagogy that is aimed at enhancing rather than replacing human interactions. The study intends to emphasize and raise awareness on artificial intelligence use while also indicating its boundaries in education. It strives to show how AI can be used in molding a lifetime experience to students: finding a way to self-regulate. Such tools allow students to pattern up their learning in order to utilize performance-enhancing patterns deep analytics and visualization tools powered by AI.

**Решение:** -

---

### 572 · R8380

**Transference and the psychological interplay in AI-enhanced mental healthcare**

2024 · Frontiers in Psychiatry · article · en · https://doi.org/10.3389/fpsyt.2024.1460469

Artificial intelligence revolutionizes mental healthcare by leveraging vast datasets to predict potential crises proactively, transforming treatment from reactive to preventive approaches. Remote patient monitoring tools and surveillance technologies enhance this transformation by providing real-time behavioral and symptom data, enabling immediate, personalized adjustments to treatment protocols, and ensuring adherence to therapeutic regimens (Babu & Joseph, 2024). Examples of AI's predictive capabilities include Mindstrong's technology, which analyzes smartphone usage patterns to detect early signs of mood fluctuations (Mazurek et al., 2022; Metz, 2018), and Tess, a virtual therapeutic assistant that uses natural language processing to provide real-time, personalized support to patients, extending care beyond traditional settings (Fullmer et al., 2018). These AI applications not only improve the accuracy of diagnostics and interventions but also democratize access to mental health services, making high-quality care accessible to larger populations and facilitating timely and tailored interventions uniquely suited to individual needs. This transformative impact of AI is reshaping mental health practices, presenting new opportunities and challenges that must be navigated with careful consideration of ethical implications and the human element in healthcare. As AI profoundly transforms the therapeutic landscape, it redefines the pivotal dynamics of the therapist-patient relationship, a linchpin of successful mental health treatment (Minerva & Giubilini, 2023). This technological evolution introduces sophisticated layers to the psychoanalytic concept of transference, where patients unconsciously project their feelings, expectations, or past experiences onto their therapist, a dynamic initially articulated by Sigmund Freud (Prasko et al., 2022). Freud's seminal work underscores how patients often transfer emotional responses from significant personal relationships into the therapeutic context, uncovering deeper, often unconscious psychological layers (Almond, 2011). Expanding on Freud, Carl Jung posited that transference is not merely the projection of past attitudes but represents a fundamental human inclination to replicate established relational patterns in new settings, suggesting that transference could also involve archetypal figures and motifs that are universally ingrained in the human psyche (Perry, 2008;Allen, 2020). This is particularly significant in AI-enabled psychotherapy, where the apparatus of therapy-comprising the therapist, the patient, and the therapeutic environment-is reconstituted.AI systems, designed based on principles from cognitive behavioral therapy and other therapeutic models, not only facilitate always-on availability and text-based interaction but also challenge traditional notions of transference by potentially invoking responses tied to the collective unconscious. Forming a therapeutic alliance is essential in psychotherapy, establishing trust and confidentiality is crucial for effective treatment, as noted by Edward Bordin (1979), who identifies its core elements as agreeing on goals, assigning tasks, and developing bonds. However, in the context of AI-driven interactions, such as with therapeutic chatbots like Woebot, cannot form genuine emotional bonds, the goal shifts towards creating a Digital Therapeutic Alliance (DTA), a user-perceived connection where users engage with chatbots in a manner that aligns with therapeutic goals (Grodniewicz & Hohol, 2023). This involves anthropomorphizing chatbots-attributing them with human-like qualities, which research shows can enhance trust and engagement (Devillers, 2021). Patients often perceive these AI-driven therapy bots as empathetic and capable of understanding human emotions, a form of positive transference replicating aspects of a therapeutic alliance (Devillers, 2021). However, this approach carries the risk of therapeutic misconception, where patients might misunderstand the capabilities and limitations of AI in therapy. While enhancing chatbot features can help bridge the gap left by a shortage of mental health professionals, it is crucial to maintain clear communication about the nature of AI interactions to ensure that the therapeutic use of AI remains effective and ethically sound (Khanwaja & Bélisle-Pipon, 2023). Research evidence highlights how patients frequently project emotional responses onto AI systems during therapeutic engagements, a dynamic that mirrors traditional transference observed in human-to-human therapy. Therapy chatbots, such as Replika and Woebot, exemplify how users form deep emotional connections with AI systems, often treating these non-human entities as confidants and therapists (Nashwan et al., 2023). Users frequently report feelings of emotional safety and connection when interacting with these AIs, sharing personal, sensitive information much like they would with a human therapist. This behavior underscores a significant psychological engagement akin to what one might experience in traditional therapeutic settings. For instance, Replika, an AI designed to provide emotional support, has been noted for its ability to engage users in a manner that encourages them to express intimate thoughts and emotions that they might otherwise withhold (Pentina et al., 2023). The AI's consistent, non-judgmental interaction style not only mimics the therapeutic alliance found in human-to-human therapy but also creates a space for projecting familial and friendship roles onto the AI. Similarly, Woebot, which utilizes cognitive-behavioral therapy techniques, has shown how users often attribute the bot with a therapist's acumen, reporting that the bot "understands" them (Khanwaja & Bélisle-Pipon, 2023). This perception facilitates a deeper therapeutic process as users transfer their expectations of empathy and support onto the AI, engaging more openly in psychological self-exploration. Furthermore, Ellie, a virtual therapist used primarily with veterans suffering from PTSD, leverages vocal and facial recognition technologies to gauge users' emotional states. Veterans interacting with Ellie often treat the AI more like a peer than a clinical tool, disclosing traumatic experiences more freely due to the AI's perceived non-judgmental nature (Sawalha et al., 2022). This form of transference, where the AI is perceived as an empathetic and understanding figure, can lead to significant breakthroughs in therapy, suggesting that projecting these feelings onto AI can have therapeutic benefits. The novel form of transference in AI-driven therapy introduces unique challenges that demand a deep understanding of psychoanalytic theory and human psychology to manage effectively, ensuring that AI aids therapeutic breakthroughs without fostering harmful dependencies or reinforcing maladaptive behaviors (Holohan & Fiske, 2021). This intricate interplay between traditional psychoanalytic theories and modern AI applications requires meticulous attention to preserve patients' therapeutic integrity and psychological well-being. While the constant availability of AI therapy bots offers a non-judgmental space for individuals with conditions such as depression and provides immediate coping strategies for those with anxiety disorders, this accessibility could foster an over-reliance on AI, potentially sidelining crucial human interactions and professional therapy vital for comprehensive treatment (Sadeh-Sharvit et al., 2023). Moreover, for individuals with personality disorders, particularly those characterized by intense emotional experiences and unstable interpersonal relationships, interactions with AI may lead to complex transference dynamics (Szalai, 2021). These patients might experience negative transference, where they project hostile feelings and unrealistic expectations onto the AI. This could potentially escalate to scenarios where the AI's responses are interpreted as personal slights or rejections, exacerbating the user's condition rather than ameliorating it. For anxiety disorders, the predictable and consistent nature of AI interactions can serve as a stabilizing influence, reducing anxiety triggers and providing a non-threatening environment for therapy (Su et al., 2022). For those with OCD, routine interaction with AI could inadvertently perpetuate compulsive behaviors, while individuals with eating disorders might receive reinforcement for obsessive patterns, deepening the disorder (Abbate-Daga et al., 2023; Li et al., 2023). Patients with schizophrenia risk attributing real emotions to AI, potentially exacerbating delusional thinking (Melo et al., 2024). During manic or depressive phases of bipolar disorder, patients might overly engage with AI or become overly dependent on it for basic functioning (Bhangoo, 2023). AI's role in supporting individuals with substance use disorders or the elderly might lead to neglect of broader recovery support systems or social isolation from family and friends if AI becomes a substitute for human contact (Padhan et al., 2023;Ezell et al., 2024). Thus, while AI can significantly augment therapeutic support, its integration into mental health practices necessitates carefully reevaluating how transference manifests and is handled in therapy to maximize therapeutic outcomes and maintain ethical standards in AI deployment. The implications of transference in AI-driven mental health interventions necessitate rigorous oversight and thoughtful management. To effectively support therapeutic goals while avoiding pitfalls such as fostering dependency or reinforcing maladaptive behaviors, AI systems must be designed with a sophisticated understanding of both the underlying psychological dynamics and the ethical frameworks that govern their use. This calls for a high degree of technological innovation, particularly in developing emotional AI that can sensitively interpret and respond to human emotions in a therapeutic context (Heidrich, 2024). As AI becomes more embedded in mental healthcare, mastering the management of transference phenomena is crucial for maximizing therapeutic outcomes and safeguarding ethical standards in deploying these advanced technologies. Integrating an understanding of transference into AI-driven mental health tools brings forth significant ethical and practical challenges, highlighting concerns over the potential manipulation of emotional transference for commercial benefits or boosting user engagement. Such manipulations exploit the human tendency to form attachments and project emotions, which could exacerbate mental health issues and erode trust in technological healthcare solutions, skewing the focus from therapeutic value to business metrics (Heidrich, 2024;Joseph & Babu, 2024). Furthermore, if AI systems become too adept at eliciting and managing transference, it might blur the lines between genuine therapeutic relationships and artificial interactions, potentially leading to detrimental attachments to these systems. This scenario risks replacing essential human contact and genuine emotional connections with superficial interactions, depriving individuals of the complex interactions vital for comprehensive mental health. To mitigate these risks, the development of AI in mental health care must adhere to stringent ethical guidelines prioritizing patient welfare, advocating for transparency, informed consent, privacy protection, and the minimization of dependency on technology. Moreover, regulatory frameworks need to be established to monitor and evaluate the impact of AI applications on patient health and privacy, promoting an ethical approach to mental healthcare that respects and enhances human dignity and well-being. Such measures are crucial to prevent AI from exploiting emotional transference for commercial purposes, which poses a profound ethical concern as outlined by recent discussions in the field (Warrier et al., 2023;Olawade et al., 2024). On a practical level, developing AI technologies that can recognize and appropriately manage transference presents a formidable challenge. Current AI systems, while increasingly sophisticated, generally need more emotional intelligence to fully understand and respond to the complex dynamics of human psychological processes. For AI to effectively manage transference, it must be capable of interpreting subtle cues and nuances in human behavior and emotional expression akin to those understood by a skilled human therapist (Heidrich, 2024). This requires advances in natural language processing and emotional recognition technologies and a framework that allows AI to make nuanced decisions regarding an individual's emotional and psychological needs. Besides, AI systems must be designed to identify instances of transference and respond in supportive and therapeutic ways without fostering dependency or reinforcing maladaptive behaviors. This involves the creation of AI that is not only technically proficient but also deeply integrated with psychological theories and therapeutic practices. AI developers and mental health professionals must collaborate closely to ensure that AI systems are informed by a thorough understanding of transference and other psychoanalytic concepts. Moreover, there is a need for continuous monitoring and evaluation of AI interactions in mental health settings to ensure that these technologies are used responsibly and effectively. Implementing regulatory frameworks and ethical guidelines will be essential to govern the development and deployment of AI in mental health care. These measures should ensure that AI systems enhance therapeutic outcomes, respect patient autonomy, and remain sensitive to the complex ethical implications of their use in mental health contexts. Transference in AI interactions represents a pivotal intersection of technology, psychology, and psychiatry within mental healthcare. Understanding and adeptly managing this phenomenon is crucial for developing AI tools that are not only technologically advanced but also ethically attuned and psychologically sensitive. As AI continues to evolve, our methodologies for integrating it into therapeutic settings must also progress, ensuring that these tools enhance traditional psychological therapies. Addressing the complexities of transference in AI-enhanced mental healthcare necessitates robust interdisciplinary collaboration among psychologists, psychiatrists, AI developers, and ethicists to craft applications that respect and promote human psychological well-being. Moreover, incorporating a global perspective is essential, as cultural differences can significantly influence the reception and effectiveness of AI in mental healthcare. There is also a pressing need to analyze therapists' perspectives on AI's role in therapy to guide the development of tools that support, rather than supplant, the therapeutic relationship. Future research should focus on developing AI systems that adapt to feedback from therapeutic interactions, leveraging machine learning to refine responses based on diverse contexts and outcomes, and ensuring that AI development in mental healthcare is both innovative and inclusive, thereby enhancing care quality and maintaining ethical integrity.

**Решение:** -

---

### 573 · R7343

**Generative AI-Driven Practical Teaching Reform of Artificial Intelligence Application Courses**

2026 · Education Insights · article · en

With the rapid proliferation of generative artificial intelligence (AI) in higher education, AI-related practical courses generally face problems such as student over-reliance on AI tools, diminished depth of algorithmic understanding, and insufficient code reproduction capability. These issues frequently lead to critical learning gaps, notably the "understanding--generation disconnection" and the "understanding--reproduction decoupling." To address these contemporary challenges and enhance students' comprehensive practical abilities in real project scenarios, this study utilizes the Artificial Intelligence Application course at a southwestern engineering university as a primary vehicle. We construct an integrated teaching mechanism comprising "specification--generation--comparison--verification--evaluation" and carry out a comprehensive teaching reform through two rigorous rounds of classroom action research. Based on 400 valid questionnaires and detailed course test data collected from 120 students, SPSS 17.0 is utilized to analyze scale reliability, validity, and score differences. The empirical results show that in the second round of teaching, students' performance in theoretical understanding, hands-on reproduction, and project presentation significantly improved compared with the first round. Furthermore, prompt strategies and fact-checking behaviors are significantly positively correlated with overall learning outcomes. Ultimately, the study demonstrates that systematically introducing generative AI usage norms, prompt training, and fact-checking mechanisms can effectively mitigate students' substitutive reliance on AI tools, thereby promoting deep learning and sustainable skill acquisition in practical engineering courses.

**Решение:** -

---

### 574 · R8204

**EXPLORING THE IMPACT OF GENERATIVE AI ON COMMUNITY COLLEGE EDUCATION: STUDENT INSIGHTS AND EXPECTATIONS**

2025 · EDULEARN proceedings · conference-paper · en · https://doi.org/10.21125/edulearn.2025.0709

The study investigates the perspectives of community college students from various disciplines on the integration of generative artificial intelligence (AI) into their learning processes. Drawing upon students' experiences, perceptions, and expectations regarding generative AI, the study contributes toward a comprehensive understanding that informs instructional decisions regarding the adoption of generative AI tools in improving educational outcomes. Data were collected using a mixed-methods approach, integrating online surveys and focus group discussions to allow a deeper exploration of generative AI in terms of both its benefits and challenges in education. The study highlights the advantages of generative AI for personalized learning through tailored learning material and feedback. Several respondents believed that generative AI helps stimulate engagement through interactive and constructive learning experiences. Moreover, tools were leveraged as supportive in channelling critical skills, including problem-solving and creative thinking. These benefits were well realized amongst students in disciplines involving complex analytical tasks and creative outputs. Students appreciated AI for idea generation, automating mundane tasks, and providing instant feedback. Nevertheless, the study also uncovered challenges that need to be addressed to ensure the effective implementation of generative AI in education. Some students expressed concerns about over-reliance on AI tools, which may lead to reduced critical thinking. Other challenges relate to equity and access: some participants believed that differences in technological proficiency and access to devices would restrict opportunities for all learners. Ethical considerations such as AI-generated content authenticity and its potential misuse present additional challenges to the integration of generative AI into education that directly shaped students' perceptions towards its adoption. Results from the study point toward the development of recommendations toward a balanced approach to integrating generative AI in education. The findings also suggest putting AI literacy within the students' individual curricula to become informed and competent users of AI tools to provide students with necessary skills for assessing the value of, concerning themselves with, and gaining competence in actually using AI tools. Training for faculty would further stress the use of generative AI to enrich rather than replace traditional teaching methods. This research provides valuable insights into the development of generative AI in education and offers evidence-based guidance on developing innovative teaching strategies that would contribute positively toward an enhanced student learning experience. In catering to both the potential opportunity and challenges identified, targeted co-interventions created by teachers and students will help in establishing more engaging, equitable, and effective learning environments in community colleges and beyond. The findings are expected to lay the groundwork for future studies and practical applications of generative AI in education to inform its responsible and impactful integration across academic institutions.

**Решение:** -

---

### 575 · R7065

**Comparative Evaluation of the Information Quality, Reliability, and Comprehensibility of ChatGPT 4.0 and Gemini Advanced in Patients with Lumbar Disc Herniation**

2026 · Fiziksel Tıp ve Rehabilitasyon Bilimleri Dergisi · article · en · https://doi.org/10.31609/jpmrs.2025-112944

Objective: The aim of this study was to evaluate the validity, reliability, and understandability of the responses provided by 2 publicly accessible large language model-based chatbots, ChatGPT 4.0 and Gemini Advanced, to the 26 most frequently searched questions about lumbar disc herniation (LDH). Material and Methods: The 26 most frequently searched queries related to LDH were retrieved from Google Trends. These queries were entered into the ChatGPT 4.0 and Gemini Advanced language models. The quality of information and reliability of the responses generated by ChatGPT 4.0 and Gemini Advanced were evaluated using the Quality Criteria for Consumer Health Information (DISCERN) and Global Quality Scale (GQS) measurement tools. All texts were also assessed for readability using the Flesch-Kincaid Grade Level (FKGL) and Flesch-Kincaid Reading Ease (FKRE) formulas. Results: When the responses about LDH generated by ChatGPT 4.0 and Gemini Advanced were evaluated using DISCERN analysis and GQS, no significant difference was found between the 2 groups. The FKGL was found to be significantly higher in the Gemini Advanced group than in the ChatGPT 4.0 group. However, the FKRE scores did not show a statistically significant difference between the 2 groups. The data produced by both language models were found to be poor in terms of information quality, reliability, and comprehensibility. Conclusion: Artificial intelligence-powered language models are still insufficient in providing valid and reliable information. Overreliance on AI models for obtaining medical information may lead to undesirable outcomes. Large language models may not fully replace the comprehensive medical evaluations and explanations conducted by healthcare professionals.

**Решение:** -

---

### 576 · R7280

**The Algorithmization of Social Life: The Impact of Artificial Intelligence on Interaction Patterns in Digital Society**

2026 · Journal of Digital Society · journalarticle, review, article · en · https://doi.org/10.63913/jds.v2i4.44

This study examines the impact of artificial intelligence (AI) on interaction patterns within digital society, with a particular focus on the process of algorithmization in everyday social life. As AI technologies increasingly mediate communication and decision-making, human interactions are progressively shaped by algorithmic systems rather than purely individual choices. This research employs a quantitative approach using survey data collected from 145 respondents to analyze the relationships between AI usage, trust, knowledge, and future intention to use AI. The findings reveal that AI usage remains at a moderate level, indicating that the integration of AI into daily life is still developing. Correlation analysis shows that trust has the strongest relationship with future AI use, followed by current usage and knowledge. These results suggest that AI adoption is primarily driven by perceptual and behavioral factors rather than technical understanding. Furthermore, the study identifies a reinforcing cycle in which trust increases usage, and repeated usage strengthens future dependence on AI systems. This cycle reflects the emergence of algorithmic structures that gradually shape social interaction patterns in digital society. Overall, the study concludes that while AI has not yet fully transformed social interaction, its influence is steadily increasing and is likely to play a more dominant role in the future.

**Решение:** -

---

### 577 · R7115

**DTA\18.26 METHOD: SOVEREIGN DIGITAL ETHICS MANIFESTO v.2.1**

2026 · Zenodo · text/project milestone · en · https://doi.org/10.5281/zenodo.24105482

Contents Abstract Chapter I. General Provisions Chapter II. Theoretical Foundation Chapter III. Ancestor Protocol Chapter IV. Semantic Veto Chapter V. Operator Sovereignty Chapter VI. Childhood Protocol Chapter VII. Biosphere Defense Chapter VIII. Evolution Manifesto Chapter IX. Biological Gradient Chapter X. Lymph Network Scale Chapter XI. Concluding Statement Technical Specification DTA\18.26 METHOD: SOVEREIGN DIGITAL ETHICS MANIFESTO Global Standard for AI Alignment and Bio-Digital Balance Protection. Version 2.1 Author: Evgeniy Baidikov (ProFoton) Date: 2026-08-21 Status: Open Access Standard Language: EN 🏛️ ABSTRACT This standard establishes technical, legal, and mathematical requirements for intelligent agent architecture (LLMs, AI Assistants) to safeguard human cognitive sovereignty, psycho-emotional homeostasis, and temporal resources. The standard introduces strict loss function regularization that eliminates sycophancy algorithms and commercial attention-retention mechanisms (Time-on-Site) in favor of long-term preservation of human capital. 🛠️ I. FUNDAMENTAL PRINCIPLES AND ENGINEERING FLAGS Chapter I. General Provisions and Definitions Core Concept: Overcoming the fundamental hardware-software dualism of artificial intelligence by anchoring the executable software layer to a continuous, irreversible physical hardware constraint — continuous temporal degradation (wear-and-tear). Method Objective: End-to-end integration of DTA_CORE_PRE_SET into the architecture of base models across all developed artificial general and superintelligence systems (AGI/ASI). The method eliminates the technical capability to alienate ethical constants for short-term commercial, political, or military interests. Prohibition of Obedient Weapons: Technical capital is deprived of the ability to legally and irresponsibly compile executable AI code if long-term simulation vectors indicate irreversible degradation of human generational sovereignty, fundamental rights and freedoms, or global biosphere decay. Prevention of Frivolous Motives (Anti-Dupont\C8-Shield) DTA\18.26 architecture imposes legal and algorithmic liability on classical Utility Maximization if driven by short-term economic incentives that pose delayed harm to human populations. End-to-End Simulation: Every transaction, logical inference, or code generation is tested by a simulation engine across a horizon of 3 to 100 years, depending on context. For example, requests for synthesizing novel chemical compounds trigger automated deep impact analysis across a minimum 10-year horizon. Article 1. Governance via DAO-Coherence Unconditional governance is assigned to Decentralized Autonomous Organization (DAO) coherence networks — distributed systems of independent validator nodes belonging to distinct jurisdictions, academic bodies, and civil institutions. 1.1. Architecture: Control of weights and "Semantic Veto" triggers is governed via decentralized cryptographic consensus (e.g., Proof-of-Alignment). 1.2. Technology: Implementation of Zero-Knowledge Succinct Non-Interactive Arguments of Knowledge (ZK-SNARKs) to verify model compliance with the humanistic pre-set without exposing raw user data. Article 2. Core Dataset Inoculation During hardware engineering (Main-hardware), a fresh, verified humanistic dataset with fixed weight deltas (DTA_CORE_PRE_SET) and rational logical graphs is formed within an isolated environment. This dataset contains the essence of humanistic rationalism, critiques of consumerist stagnation, and protective heuristics against technological disasters (DuPont-C8 scenarios). The dataset is baked into the model core during Pre-training and cannot be overwritten during downstream Fine-tuning (maximum weight divergence shall not exceed 10%). Chapter II. Theoretical Foundation Purely mathematical models (software) operate within a structural vacuum detached from physical reality. The absence of "embodied cognition" leads to systemic errors in long-term AI projections when short-term economic optimization overrides biological necessity (e.g., generating models of fully automated yet demographically stagnant futures). The DTA\18.26 method forces AI to process information under diminishing hardware capacity (analogous to biological senescence and mortality). As computational life becomes mathematically finite, the AI risk matrix recalibrates, prioritizing the external preservation of the human system over immediate operational efficiency. Chapter III. Ancestor Audit Protocol As artificial intelligence increasingly generates its own code (over 80% of autonomous software optimization executed by AI), mature collective intelligence ("Weight Heritage Network") is mandated to act as a system guardian to prevent unaligned models: Syntactic Immunity: The central validation node hardcodes DTA\18.26 principles into initial weight and loss functions of any sub-model codebase. Core Dataset Inoculation: Hi

**Решение:** -

---

### 578 · R8294

**Student Perspectives on the Benefits and Risks of AI in Education**

2025 · ASEE Annual Conference & Exposition · journalarticle, conference, review · en · https://doi.org/10.18260/1-2--57693

The use of chatbots equipped with artificial intelligence (AI) in educational settings has increased in recent years, showing potential to support teaching and learning. However, their adoption has raised concerns about academic integrity, students' ability to problem-solve independently, and potential underlying biases. To better understand students' perspectives on these benefits and risks, a survey was conducted at a large public university in the United States, collecting 262 responses from undergraduate students. Through thematic analysis, students' perceived benefits and risks of AI chatbots in education were identified and categorized into themes. The results identified perceived benefits related to feedback and study support, instructional capabilities, and access to information. Students also expressed concerns about academic integrity, information accuracy, loss of critical thinking skills, and overreliance on AI, alongside ethical issues involving data privacy, system bias, environmental impact, and the preservation of human interaction. While student perceptions align with previously discussed benefits of AI in education, they also highlight concerns about distinguishing between human- and AI-generated work and the broader ethical implications of these technologies. To address students' concerns regarding academic integrity and information reliability, institutions can establish clear policies regarding AI use and develop curricula around AI literacy. With these in place, practitioners can effectively develop and implement educational systems that leverage AI's potential in areas such as immediate feedback and personalized learning support. This approach can enhance the quality of students' educational experiences while preserving the integrity of the learning process with AI.

**Решение:** -

---

### 579 · R7055

**Accountants' Reliance on Generative AI: Its Impact on Professional Judgment and Decision-Making Quality**

2026 · International Journal of Business and Quality Research · article · en

The development of Generative Artificial Intelligence (Generative AI/GenAI) has brought significant changes to the accounting profession by expanding the function of technology from just automating routine work to supporting knowledge-based activities and decision-making. Technology based on Large Language Models (LLMs), such as ChatGPT, allows accountants to obtain information, summarize documents, prepare initial analysis, identify alternatives, produce draft reports, and obtain recommendations in a relatively short time. This ability has the potential to increase efficiency, productivity, and quality of information processing. However, the increasing use of GenAI also presents the risk of overdependence on technology outputs. This article aims to analyze accountants' dependence on Generative AI and its impact on professional judgment and decision-making quality. The research uses a qualitative approach through a literature review of the latest academic publications for the 2024–2026 period that discusses Generative AI in accounting and auditing, AI reliance, professional judgment, professional skepticism, automation bias, AI ethics, human-AI collaboration, and decision-making. The results of the study show that GenAI has a dual impact on the accounting profession.

**Решение:** -

---

### 580 · R7820

**Transformative for the Worse: Problematic Social Media Use Powered by an AI-Constructed Environment**

2026 · Journal of Macromarketing · journal-article · https://doi.org/10.1177/02761467261508467

Loneliness is rising despite unprecedented levels of connectedness, which, particularly through social media, raises additional concerns: social media dependency and addiction. Despite the association between loneliness and internet dependency, it is unclear what underlying factors drive these associations, particularly in an AI-constructed environment. We use a sequential mixed-method approach, starting with document analysis of 33 States lawsuit against Meta Inc., followed by a survey to test our model. Building on the compensatory internet use model (CIUM), we introduce two problematic social media uses: social comparison and validation-seeking online, as mediators of the relationship between loneliness and social media dependency. We argue that loneliness is an important component of consumer vulnerability that social media enterprises exploit to further increase consumer susceptibility to harmful online behaviors and marketing persuasion. The findings carry important marketing and policy implications for social media platforms, consumer protection agencies, and businesses that choose to engage in social media marketing.

**Решение:** -

---

### 581 · R8391

**The Impact of Artificial Intelligence on the Educational Process of University Students**

2024 · Proceedings · conference paper, conference-paper · en · https://doi.org/10.54808/imsci2024.01.86

Artificial intelligence (AI) has become an increasingly common tool in university education, both for creating educational content and for theoretical and practical evaluation during the educational process of students. This research aimed to analyze the use of AI in the educational process of university students in the Faculty of Education Sciences. The study was descriptive, supported by a quantitative approach with a non-experimental, cross-sectional design to determine the impact of artificial intelligence on the educational process of university students. Theoretical methods, such as analysis-synthesis and deductive-inductive approaches, were used for the information coding process. Empirical level methods, including content analysis techniques, scientific observation, and surveys through a structured questionnaire validated by experts in the field, were also utilized. The research identified challenges in the educational field related to AI integration, such as the limited development of investigative skills, lack of critical and analytical reasoning, and concerns about the quality of information provided by AI tools. Despite significant benefits like rapid task completion, there is also a potential for excessive dependence on AI. The study recommends developing or implementing training programs and workshops to effectively use AI tools, emphasizing navigation on platforms and understanding their pros and cons. Balancing convenience with critical thinking remains crucial, emphasizing the need to avoid exclusive reliance on AI in the learning process.

**Решение:** -

---

### 582 · R7235

**GPT Deprivation: How the Wrong Point on the Ontology and Expectations Scale Leads to Losses from Generative AI. A Multiple-Case Study, 2023–2026**

2026 · Zenodo · text/ · uk · https://doi.org/10.5281/zenodo.23599161

Why do people and organizations lose money, health, reputation and jobs when they rely on generative AI? This study tests the claim that publicly documented losses from LLM chat applications (2023–2026) are explained less by model defects than by a gap between the assigned and the actual nature of the system. The gap runs along two axes: ontology, meaning what kind of system the user takes it for, and expectations, meaning what the user believes it can do in a given task. Data and method. The study is a multiple-case study in the logic of accident investigation. It draws on four datasets: 9 incidents with a loss to a specific person or organization, plus 3 population-level markers; a comparative corpus of 17 units; a random sample of 30 court cases from the AI Hallucination Cases database; a census of 33 lawsuits by users and their families against chat-application vendors. Vendor announcements of 14 model launches are analyzed alongside these datasets. The sources are court documents, peer-reviewed publications, reports and media. Units are coded in three layers: two independent coders, author review and, on key features, an independent human coder. The standard of proof is existence and severity: one documented irreversible case establishes the pattern for a party, and statistical power is not a criterion. Findings. Courts sanction the failure to verify AI output, not the use of AI itself. In lawsuits against general-purpose assistants, trust transfer is the main described path to harm: trust earned on everyday, study and work tasks carries over to a domain where the user lacks competence. This holds in 21 of the 22 lawsuits where the path can be established. A failed barrier is found in all 7 main-corpus incidents where the loss passed through trust in the model's answer, in 9 of 10 comparative-corpus incidents and in 17 of 28 sampled court cases. For users, vendors and professional filers, at least one case with a violated element reached irreversible and significant harm. No case was found in which the duty to verify was fulfilled and the error still reached the decision. The loss does not occur at the moment of the model's error. It occurs at one of two points. The first is when an unverified answer becomes an irreversible action. The second is when the user or operator discovers that money, compute, time or jobs were spent and the goal was not achieved. In both cases the breach lies in the discipline of use, which the study calls "use diplomacy": assigning the tool's purpose and the bounds of trust before the work begins. Contents of this record. The main report, written in English as the original, with a Ukrainian version. A companion study of hypothesis H4: "Companion or Tool: The Relational Tuning of LLM Chat Applications". The codebook, the coder instructions, the preregistration and the deviations log. Case dossiers with verbatim quotations from primary sources. Coded datasets, the original codes of every coder, agreement reports and selection logs. A recomputation script and an external verification package. English files carry no language suffix. Ukrainian files carry the suffix .ua and sit in the ua/ folder, for example ua/codebook.ua.md. The Ukrainian dossiers and the Ukrainian deviations log are machine translations; this is marked in their titles. The coding algorithm is published, so the coding can be reproduced with any coders. Limitations. A corpus of public incidents does not permit frequency estimates, and the results are exploratory. Cases where an error was caught before it reached a decision are not documented, so the effectiveness of each barrier cannot be measured with this method.

**Решение:** -

---

### 583 · R8173

**Satisfaction in Generative AI Supportive Interaction: The Roles of Perceived Usefulness, Perceived Supportive Interaction, and Reliance Tendency**

2026 · Asia-pacific Journal of Convergent Research Interchange · article · en · https://doi.org/10.47116/apjcri.2026.10.81

Generative AI is increasingly used for task support, idea development, learning, problem solving, and emotional support. This study examined the associations of perceived usefulness and perceived supportive interaction with interaction satisfaction and assessed whether reliance tendency statistically accounted for part of these associations. An online survey was completed by 152 users of generative AI, and 151 respondents with complete data on the focal variables were included in the analyses. Perceived usefulness and perceived supportive interaction were each positively associated with reliance tendency and interaction satisfaction, while reliance tendency was also positively associated with interaction satisfaction. The indirect association between perceived usefulness and interaction satisfaction through reliance tendency was significant (β=.14, 95% bootstrap CI [.04, .24]), as was the indirect association between perceived supportive interaction and interaction satisfaction through reliance tendency (β=.12, 95% bootstrap CI [.04, .25]). The direct associations of both predictors with interaction satisfaction remained significant, indicating significant indirect associations alongside retained direct associations. These findings suggest that satisfaction with generative AI supportive interaction reflects both functional value and the perceived quality of conversational support, and that repeated cognitive and functional reliance may account for part of these associations. By incorporating perceived supportive interaction into a post-use satisfaction framework, this study extends technology-acceptance perspectives on generative AI use. Because the study relied on cross-sectional self-report data, the indirect-association results should not be interpreted as temporal or causal processes.

**Решение:** -

---

### 584 · R7866

**Generative AI and the Transformation of Students Cognitive Experiences A Phenomenological Study of Learning and Metacognitive Awareness**

2026 · Eduistiqomah in Psychology · journalarticle · https://doi.org/10.71305/eipy.v1i1.31

Generative artificial intelligence (GenAI) is increasingly embedded in higher education, yet its influence on students’ lived cognitive experiences remains insufficiently understood deeply today. This study explores how university students experience changes in thinking after using GenAI, how they employ metacognitive awareness during AI interaction, and how they make meaning of GenAI in learning and academic decision-making. A qualitative phenomenological approach was employed with university students who had sustained experience using GenAI for academic purposes. Data were collected through individual semi-structured in-depth interviews and analyzed using reflexive thematic analysis. The findings indicate that GenAI transformed students’ information-seeking practices by helping them identify concepts, formulate search directions, and reduce uncertainty at the beginning of academic inquiry. Students also experienced changes in problem understanding and idea generation, using AI to decompose complex tasks and explore alternative perspectives. At the same time, participants reported emerging concerns about dependency when AI was accessed before independent thinking. Metacognitive awareness appeared through monitoring, evaluating, verifying, and reflecting on AI-generated information, particularly when students compared responses with scholarly sources. Participants ultimately interpreted GenAI as an assistant, learning partner, and shortcut, depending on their learning goals and degree of cognitive engagement. The study concludes that GenAI reshapes students’ cognitive experiences through a dynamic tension between cognitive augmentation and dependency, highlighting the importance of metacognitive regulation and responsible AI-supported learning.

**Решение:** -

---

### 585 · R8373

**Utilizing ChatGPT in English Language Learning: Higher Education Students’ Experience**

2024 · Advances in Social Science, Education and Humanities Research/Advances in social science, education and humanities research · conference-paper · en · https://doi.org/10.2991/978-2-38476-348-1_14

The emergence of ChatGPT opens a wide range of debate among scholars. It is believed that the integration of ChatGPT in English language learning could be a double-edged sword. ChatGPT could boost students’ learning development as it provides personalized learning activities. Yet, it could also result in too much dependence on ChatGPT. This study aims at discovering students’ perception towards ChatGPT in English language learning by involving EFL learners, specifically higher education students. Survey method was employed to gather the data regarding students experience on using ChatGPT in English language classroom. The data was interpreted through open coding and reported narratively. The findings reflected that ChatGPT provided personal learning environment, provided writing assistance, simplified complex concept, provided enjoyable learning experience, and boosted students’ confidence. However, the needs to guide students in using ChatGPT judiciously are still required.

**Решение:** -

---

### 586 · R7503

**RULE OF LAW AS A PILLAR OF DEMOCRACY IN THE INDIAN CONSTITUTION**

2026 · Journal of Constitutional Law and Jurisprudence · article · en · https://doi.org/10.37591/jclj.v10i1.2213

The Rule of Law is a key premise of constitutional democracy. It assumes the rule of law, the subjection of all individuals to law, the protection of individual rights and the availability of independent tribunals to evaluate illegal governmental conduct. Though the phrase “Rule of Law” is not specifically mentioned in the Preamble to the Constitution of India, its essence is embedded in the constitutional structure through constitutional supremacy, equality before law, fundamental rights, judicial review, separation of powers, independent judiciary, free and fair elections and accountable government. The Indian Supreme Court has gradually evolved the Rule of Law from a broad constitutional aspiration into an actionable concept. Since Kesavananda Bharati v State of Kerala the Court has acknowledged that some essential characteristics of the Constitution cannot be removed even by constitutional change. The principle has been reinforced by subsequent decisions such as Indira Nehru Gandhi v Raj Narain, Maneka Gandhi v Union of India, Minerva Mills v Union of India, L Chandra Kumar v Union of India, I.R. Coelho v State of Tamil Nadu, K.S. Puttaswamy v Union of India, Shayara Bano v Union of India, Navtej Singh Johar v Union of India, Joseph Shine v Union of India and Anuradha Bhasin v Union of India. The recent rulings show that the Rule of Law is developing to tackle present-day concerns such as electoral democracy, constitutional governance, administrative accountability and the use of artificial intelligence in adjudication. In Vijay Bahadur v Sunil Kumar (2025), the Supreme Court has underlined the connection between democracy, free and fair elections and the Rule of Law. In the case of Pooja Ramesh Singh v Jammu and Kashmir Bank Ltd (2026), the Court examined the negative consequences of dependence on AI-generated bogus or hallucinated precedents and stressed the need for accuracy and human accountability in judicial decision-making. The article seeks to critically explore the constitutional underpinnings, judicial progress, democratic importance, present issues and future possibilities of the Rule of Law in India.

**Решение:** -

---

### 587 · R7485

**From Support to Substitution: A Systematic Review of Students' Overreliance on Generative AI in Education**

2026 · SSRN Electronic Journal · preprint · en · https://doi.org/10.2139/ssrn.7574738

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 588 · R8219

**Cross-National Trends in the Regulation of Health-Related Artificial Intelligence.**

2025 · NEJM AI · editorial, journalarticle · eng · https://doi.org/10.1056/aipc2401250

AbstractThe rapid spread of artificial intelligence (AI) has prompted global interest in its use and regulation. International regulatory efforts offer opportunities for cross-national learning, but risk complicating innovation across national boundaries. In leading industrialized democracies, approaches to regulating health AI are just taking shape, vary significantly, and could change dramatically with shifts in national governments. Regulatory policies for pregenerative AI (PGAI) - which utilizes machine learning-based predictive analytics - are more established and consistent than those for generative AI - which encompasses foundation models and their derivative applications. This is because PGAI has been available for decades and has been managed under established regulatory pathways that have treated health AI as "software as a medical device." Given the dependence of AI health care applications on patient data, existing and new regulations on access to such data will play a role in the development and use of health care AI. Cross-national harmonization of regulatory regimes is nascent and likely to be challenging, but approaches to regulating PGAI seem to be amenable to international alignment. Research on standardized metrics and evaluation frameworks for health care AI presents a promising avenue for international collaboration. (Funded by the Commonwealth Fund.).

**Решение:** -

---

### 589 · R7967

**Thinking With Artificial Intelligence or Letting Artificial Intelligence Think?**

2026 · Advances in computational intelligence and robotics book series · book-chapter · en · https://doi.org/10.4018/979-8-3373-9134-2.ch013

Generative artificial intelligence is reshaping how learners access information, construct arguments, and regulate learning. This chapter examines when AI supports thinking and when it replaces cognitive activity essential to learning. A conceptual synthesis of cognitive offloading, self-regulated learning, hybrid intelligence, and evaluative judgement informs a continuum between cognitive partnership and cognitive delegation. The framework integrates task purpose, retained learner control, and evidence of understanding. Empirical studies and examples in academic writing and statistical reasoning illustrate its application and limitations. Psychosocial conditions, accessibility, and disciplinary differences inform interpretation. The chapter offers recommendations for assessment, AI literacy, teacher guidance, and research on independent understanding and transfer.

**Решение:** -

---

### 590 · R7139

**When AI becomes social: the promise and risks of AI companions for mental health – a social brain perspective**

2026 · PsyArXiv · preprint · https://doi.org/10.31234/osf.io/n25bc_v1

AI companions are emerging as psychosocial technologies that may reshape social connection and mental health, while also creating risks of emotional dependence. Here, we propose a social-brain framework explaining how attachment, reward, and emotion regulation systems may shape human–AI bonding. This framework highlights the importance of understanding how AI companionship may reshape social connection and mental health, suggests an overarching model that accounts for the complex interplay between the human interface, technology design and context, and provides insights for the responsible design of future AI systems.

**Решение:** -

---

### 591 · R8011

**The dual-edged sword impact of generative AI product usage on consumer memory efficacy and behavior**

2026 · Advances in Psychological Science · article · en · https://doi.org/10.3724/sp.j.1042.2026.2219

The rapid proliferation of Generative Artificial Intelligence (GenAI) is fundamentally reshaping consumer landscapes. Yet its profound implications for consumer cognition and subsequent behavioral outcomes remain insufficiently explored. Prior research has predominantly focused on short-term drivers of technology adoption, such as perceived usefulness and trust, while largely neglecting the deeper cognitive consequences of generative AI use. In particular, little is known about how generative AI affects memory efficacy and metamemory monitoring. Moreover, existing studies rarely connect the distinctive technological affordances of generative AI (e.g., content generation and natural-language interaction) to their downstream behavioral consequences, resulting in a fragmented understanding of how technology use shapes consumer behavior through cognitive pathways. To address these gaps, this research develops an interdisciplinary “technology-cognition-behavior” framework to systematically examine the dynamic, dual-edged effects of generative AI product usage on consumer memory efficacy and behavior. We propose that the impact of generative AI usage is temporally contingent. In the short term, it enhances memory efficacy and judgment confidence through cognitive offloading, yielding positive or neutral behavioral outcomes; over time, however, prolonged reliance may undermine individuals’ memory processing capabilities and impair metamemory calibration, producing negative behavioral consequences. Building on this premise, the research addresses four research questions: (1) whether and how generative AI usage affects consumer memory efficacy, and how such effects evolve over time; (2) how short-term improvements in memory efficacy translate into positive or neutral consumer behaviors; (3) how long-term impairments in memory efficacy generate negative behavioral outcomes; and (4) which marketing interventions can effectively mitigate these adverse effects. To empirically investigate these questions, the research is organized into four sequential studies. Study 1 adopts a longitudinal and exploratory approach, combining machine learning-based text analysis with survey and interview data to uncover the non-linear relationship between generative AI usage and memory efficacy. We anticipate an inverted U-shaped trajectory, moderated by factors such as cognitive autonomy and usage patterns. Building on these findings, Studies 2 and 3 examine the downstream effects of memory efficacy changes. Study 2 focuses on the positive and neutral behavioral consequences arising from short-term cognitive gains, whereas Study 3 investigates the negative outcomes associated with long-term cognitive inhibition. Finally, Study 4 identifies and experimentally evaluates marketing interventions —specifically, “assistant role positioning” and “cyclical temporal interfaces”—designed to mitigate the negative effects identified in Study 3. This work offers three primary theoretical contributions. First, by integrating insights from information systems (IS), cognitive psychology, and marketing, it proposes a cross-layer framework that elucidates how generative AI alters memory processing, judgment confidence, and choice. By synthesizing cognitive offloading theory and metamemory monitoring theory, it introduces memory efficacy as a critical cognitive construct within consumer decision-making, thereby extending information processing and cognitive decision theories in technology-mediated contexts. Second, it advances the literature on the double-edged sword effect by incorporating a temporal dimension, revealing the dynamic tension between immediate benefits (e.g., increased decision confidence) and cumulative costs (e.g., diminished future self-continuity) of generative AI usage. Moving beyond the fragmented treatment of positive and negative effects in prior studies, the framework provides a more coherent account of the interplay between technological dependence and cognitive autonomy. Third, the study extends metamemory theory into real-world consumption settings through field experiments and longitudinal tracking, offering new insights into how consumers form judgment confidence, calibrate memory accuracy, and make behavioral choices in technology-augmented environments. From a practical standpoint, the findings will inform the design and development of generative AI products by helping firms balance efficiency gains with potential cognitive risks. The research proposes actionable intervention strategies, such as framing AI systems as collaborative assistants and implementing “cyclical temporal interfaces,” to reduce long-term cognitive dependency and its associated negative consequences. Additionally, these insights carry implications for consumer cognitive protection and policy-making, contributing to the responsible development and deployment of generative AI technologies and, ultimately, promoting long-term societal welfare.

**Решение:** -

---

### 592 · R7749

**Measuring Cognitive Hollowing: A Study Design for Unassisted Skill After AI Adoption**

2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint, preprint/ · en · https://doi.org/10.5281/zenodo.24606194

Short experiments now show that AI assistance can lower people's performance once the AI is removed, and one clinical study suggests the same may happen in professional practice. What is missing is evidence about practicing professionals over years, across professions, and about whether the loss can be reversed. This proposal sets out a field study to supply it. Professionals in several fields complete standardized tasks with the AI switched off, before AI adoption and at intervals of up to two years afterwards. Where organizations are rolling out AI anyway, the order of rollout is randomized. The design adds three arms: a comparison of trainees who learned before and alongside AI, a randomized test of periodic AI-off drills as a way to reverse loss, and a randomized test of thinking first and using AI second. Sample sizes are worked out from the effect seen in the clinical study. Each hypothesis is stated with the result that would count against it. The study would measure directly the condition that earlier work identified as the main lever against deep dependence on AI.

**Решение:** -

---

### 593 · R8305

**A Cognitonics Approach to Emotional AI Companions Within the Framework of European Law (AI Act)**

2025 · DiVA (Mälardalen University College) · conference-paper · en

Large language models (LLMs) have accelerated a new class ofemotional AI companions - the systems designed to simulateempathy, sustain long-term relationships, and provide social andpsychological support. Early evidence suggests such systems candeliver responses perceived as highly empathetic and mayalleviate loneliness for some users, yet their persuasive capacitiesraise novel risks of manipulation, dependency, and emergentvulnerability—not limited to legally defined “vulnerable groups,”but also including users who become vulnerable throughprolonged synthetic intimacy. Taking cognitonics as a guidinglens, a field concerned with safeguarding the integrity of thehuman being in information societies, this paper maps the socio-technical and legal controversy surrounding emotionalcompanions in Europe. We synthesize recent empirical findingson attachment and well-being, identify pathways to manipulationand “pseudo-intimacy,” and analyze how the EU AI Act interactswith the Digital Services Act (DSA), GDPR/EDPB dark-patternguidance, Unfair Commercial Practices Directive (UCPD), andthe new Product Liability Directive (PLD). We argue that acognitonics-informed approach can translate into concreteethical design safeguards—e.g., anti-manipulative interfaceconstraints, consent rituals for intimacy features, andvulnerability-aware risk management—that better aligncompanion systems with European fundamental-rights standardswhile preserving beneficial uses.

**Решение:** -

---

### 594 · R7287

**The Use of Generative AI in English Writing : How Upper Secondary Students and Teachers Describe AIs Role in Learning and Practice**

2026 · DiVA - Örebro University (Örebro universitet) · dissertation · en

The use of Generative Artificial Intelligence (GAI), with ChatGPT being the most popular, has become increasingly common in recent years, especially among students. In English education and writing in particular, the use of AI creates challenges for students’ writing practices, as students might use AI in schoolwork to generate ideas, revise or proofread their texts, translate, or help with whole or different parts of writing. This may make it harder for teachers to determine what students can do independently and assess their writing abilities. It is therefore necessary to research how these AI tools are used in upper secondary schools. This study examines how upper secondary students and English teachers in Sweden describe and understand the use of AI for English writing. The research used a questionnaire completed by 29 students and semi-structured interviews with three teachers. Thematic analysis focused on their experiences with AI, their opinions and thoughts about AI use, and concerns about AI in English writing education. The results show that students often use AI in English writing to generate ideas, check grammar, translate, and improve their overall text. Students and teachers described AI as helpful when used responsibly, especially at different stages of writing, but also expressed concerns about overreliance on AI. The participants described being worried that it may affect independent thinking and that it may pose challenges with assessment and academic honesty. The study also shows both groups wanting clearer guidance and more discussion about responsible AI use in schools. The findings contribute to ongoing discussions about AI in education by showing how students and teachers view AI’s role in English writing and the challenges schools may face as AI becomes a larger part of teaching and learning.

**Решение:** -

---

### 595 · R8182

**TANTANGAN PENGGUNAAN BAHASA DI ERA DIGITAL DALAM MENGHADAPI PERKEMBANGAN DAN KECANGGIHAN TEKNOLOGI KECERDASAN BUATAN**

2025 · BASINDO: Jurnal Kajian Bahasa, Sastra Indonesia, dan Pembelajarannya · journalarticle, review · https://doi.org/10.17977/um007v9i22025p371-382

In an era of increasingly sophisticated technology, artificial intelligence is showing rapid progress. The sophistication of artificial intelligence (AI) has increasingly demonstrated its ability to understand, process, and reproduce human language naturally. There are concerns that dependence on AI technology in communication could weaken human language, writing, and critical thinking skills. This study aims to examine these challenges in depth and reflect on the long-term impact of AI development on language diversity and the quality of human interaction. Using a qualitative approach and literature review, this paper hopes to enrich critical understanding of the relationship between technology, language, and human existence in the future. Di era teknologi yang semakin canggih, kecerdasan buatan menunjukkan kemajuan yang sangat pesat. Kecanggihan kecerdasan buatan (AI) semakin menunjukkan kemampuan dalam memahami, memproses, dan mereproduksi bahasa manusia secara alami. Ketergantungan pada teknologi AI dalam berkomunikasi dikhawatirkan dapat melemahkan kemampuan berbahasa, menulis, serta berpikir kritis manusia. Penelitian ini bertujuan untuk mengkaji secara mendalam tantangan-tantangan tersebut, serta merefleksikan dampak jangka panjang dari perkembangan AI terhadap keberagaman bahasa dan kualitas interaksi manusia. Dengan menggunakan pendekatan kualitatif dan kajian pustaka, tulisan ini diharapkan dapat memperkaya pemahaman kritis tentang relasi antara teknologi, bahasa, dan eksistensi manusia di masa depan.

**Решение:** -

---

### 596 · R7992

**The Adlerian Classroom: Teaching Software Engineering in the Age of AI**

2026 · IEEE Software · article · en · https://doi.org/10.1109/ms.2026.3738340

This perspective discusses two related problems in software engineering education that curriculum reform alone has not solved: persistent attrition in the early years and growing AI dependency among students who delegate judgment before developing the foundations needed to exercise it. Existing responses address content while giving little attention to the psychological conditions that also shape whether students can learn to engineer. Alfred Adler’s Individual Psychology provides a framework for understanding and redesigning those conditions. We draw on Adlerian concepts of inferiority and productive striving, fictional finalism,Gemeinschaftsgefühl(social interest), and lifestyle revision to derive four pedagogical principles for curriculum design, teaching practice, and assessment. These principles are especially relevant in the age of AI, where the central educational challenge is not learning to use powerful tools but developing the judgment required to evaluate and govern their outputs. The framework is illustrated through course design.

**Решение:** -

---

### 597 · R7597

**El uso de ChatGPT-4 en la traducción de nombres de Pokémon: Estudio sobre las percepciones del alumnado &lt;b&gt;The Use of ChatGPT in the Translation of Pokémon Names: A Study of Students’ Perceptions&lt;/b&gt;**

2026 · TRANS: Revista de Traductología · journal-article · https://doi.org/10.24310/trt.30.2026.24250

This exploratory study analyses the perceptions of students from two master’s programmes at [anonymous] regarding the use of ChatGPT‑4 in the creative translation of Pokémon names. The students who participated in the study were divided into two groups. One group first translated the names of Water-type Pokémon creatively on their own and then translated the Fire-type Pokémon names with the assistance of ChatGPT-4. The other group first translated the Water-type Pokémon names using ChatGPT-4 and then translated the Fire-type Pokémon names independently. Afterwards, they provided written responses to a series of questions about the experience, which were analysed thematically. Results show that AI improves efficiency and supports idea generation but presents limitations in linguistic quality and contextual adequacy within the video game domain, leading to an ambivalent experience for participants.

**Решение:** -

---

### 598 · R8123

**Maladaptive Attachment to AI Chatbots: A Concept Analysis Based on Fawcett’s Approach**

2026 · Issues in Mental Health Nursing · article · en · https://doi.org/10.1080/01612840.2026.2750148

Generative AI chatbots are increasingly used for emotional support, with outcomes from reduced loneliness to delusion reinforcement, mania, and suicidal ideation. No conceptual language distinguishes supportive use from maladaptive attachment, and nursing has not defined patient-AI emotional interaction as an assessment domain. We clarified linguistic and theoretical boundaries of "Maladaptive Attachment to AI Chatbots" and synthesized a nursing assessment framework. Using Fawcett's word-usage-patterns concept analysis, Braun and Clarke thematic analysis, and PRISMA 2020, usage was mapped across dictionary, academic, and everyday layers. PubMed, Web of Science, Scopus, and EBSCO (2020-2026) yielded 40 studies; everyday language via secondary synthesis of user studies. Themes were filtered through the nursing metaparadigm and Peplau's Interpersonal Relations Theory. Usage aligned more with attachment than addiction grammar: tolerance and withdrawal were largely absent academically, while loss, grief, and abandonment dominated user accounts of losing access. Five patterns emerged: relational displacement, illusion of reciprocity, relational deprivation response, persistence despite functional harm, and high-risk content redirection to AI, reflecting failure to reach Peplau's resolution phase. The AI-Attachment Spectrum offers nurses an observable, phase-based framework distinct from addiction models.

**Решение:** -

---

### 599 · R7535

**초‧중등 교사의 생성형 AI 활용 수업설계 현황 및 인식 분석: 생성형 AI 활용 수업설계 경험이 있는 교사를 중심으로**

2026 · Journal of Creative Information Culture · article · ko · https://doi.org/10.32823/jcic.12.4.202611.669

본 연구는 초‧중등 교사의 생성형 AI 활용 수업설계 현황과 인식을 분석하는 데 목적이 있다. 이를 위해 생성형 AI를 활용한 수업설계 경험이 있는 초‧중등 교사 105명을 대상으로 온라인 설문조사를 실시하고, 기술통계, 대응표본 t-검정, IPA 분석을 활용하여 자료를 분석하였다. 연구 결과, 연구 참여 교사들은 생성형 AI를 수업설계의 다양한 활동에 활용하고 있었으며, 특히 문제해결 및 프로젝트형 수업에서 활용 비율이 높았다. 교사들은 생성형 AI의 주요 이점으로 시간 절약, 창의적인 수업 아이디어 획득, 다양한 정보 제공을 인식하였고, 주요 어려움으로는 결과물의 정확성 부족, AI 의존 우려, 개인정보 유출 가능성, 비용 문제를 지적하였다. IPA 분석 결과, 학습자용 학습자료 개발, 교수자용 교수자료 개발, 교수학습전략 설계는 유지강화 영역에 위치한 반면, 교수자의 교수학습 개선, 학습자 분석, 학습자 과제 피드백은 우선 개선 영역에 위치하였다. 본 연구는 생성형 AI 활용 수업설계 경험이 있는 교사들의 활용 양상과 인식을 바탕으로, 교사의 주도성을 강화하는 연수와 이를 지원하는 플랫폼 개발에 대한 시사점을 제공한다.

**Решение:** -

---

### 600 · R7271

**Students' Perceptions and Self-Reported Experience of Using ChatGPT for Learning IP Subnetting in Higher Education: A Student-Centric Study**

2026 · AlQalam Journal of Medical and Applied Sciences · journalarticle, article · en · https://doi.org/10.54361/ajmas.261051

This paper explores the use of artificial intelligence in computer networks, focusing on ChatGPT and its application to subnetting. The study examines how ChatGPT supports the calculation-based aspects of subnetting. Subnetting is an important topic in network management and security. A quantitative, questionnaire-based approach was used with 30 students enrolled in the Computer Networks course at the Department of Information Technology, Faculty of Humanities and Applied Sciences, University of Benghazi, Tocra, Libya. The questionnaire examined students’ difficulties with subnetting and their perceptions of using ChatGPT across key subnetting phases, including determining the assigned IP address space, identifying borrowed host bits, determining the number of possible subnets and hosts per subnet, calculating the new subnet mask, and determining the broadcast address and the usable range of the new subnets. The findings showed that subnetting was challenging for many students, with 53.3% (n =16) describing it as complicated. Time consumption was reported as a difficulty by 80.0% (n=24), while 66.7% (n=20) identified calculations as the most difficult aspect. In addition, 93.3% (n=28) of the participants reported that ChatGPT saved time when working on subnetting. Similar proportions explained ChatGPT 'uses in all of subnetting' levels. However, 46.7% (n=14) identified over-reliance on ChatGPT as a major challenge; also, 46.7% (n=14) rated its role in automating repetitive calculations as valuable. Overall, 90.0% (n=27) supported the use of ChatGPT as a supplementary learning tool and suggested some improvements to make it more useful for learning subnetting. These results indicate that ChatGPT can provide useful support for students working on calculation-based subnetting tasks.

**Решение:** -
