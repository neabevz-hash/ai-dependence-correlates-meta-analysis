# Отбор вслепую по правилу защиты, часть 6

Записи 751–900 из 1157: всё, что исключили обе модели, кроме калибровочной выборки. Отбор вслепую по правилу защиты (протокол, §11b). **Меток ИИ здесь нет** — решайте по тем же критериям, что и в калибровке; в сомнениях — `?`. Порядок случайный (зерно 20261018).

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

### 751 · R7475

**What Does Tool Ablation Measure? A Text-to-SQL Agent Study**

2026 · arXiv · preprint/article · https://doi.org/10.48550/arxiv.2611.41327

Tool ablation (removing a tool and measuring the drop in task success) is a common approach to evaluating an LLM agent's dependence on a tool. However, many tools also serve as the agent's view of its environment, so the ablation effect conflates what the tool does with what it allows the agent to observe. We investigate this distinction through three contributions. First, we introduce a read-only substitute that removes the tool's operation while restoring access to the information it exposes, decomposing the ablation effect into operational and perceptual contributions. Second, we construct an experimental testbed for a semantic-layer text-to-SQL agent whose SQL translator is its only direct source of physical schema names, comprising six automatically generated conditions on 332 Spider 2.0-Lite tasks across SQLite and BigQuery, three LLM backbones, and a renamed-schema control, with every condition run three times. Third, we demonstrate that conventional ablation can obscure the sources of tool dependence. On BigQuery with Gemini 3.1 Pro, a small, statistically non-significant ablation effect (+6.6 percentage points, p=0.07) masks two significant opposing effects: a negative translator contribution (-18.3 points) and a positive schema-access contribution (+24.9 points). When schemas are renamed, the success rate of Gemini without the translator falls from 76.8% to 22.2%, suggesting substantial translator dependence. Yet a read-only lookup returning semantic-to-physical mappings outperforms the translator across all eight experimental settings, significantly in six. These findings reveal that tool dependence does not necessarily imply operational usefulness and suggest that semantic-layer agents benefit from exposing physical schema mappings independently of query compilation.

**Решение:** -

---

### 752 · R7134

**Teaching Literature to Adolescents: Fifth Edition**

2026 · Teaching Literature to Adolescents Fifth Edition · book · en · https://doi.org/10.4324/9781003627647

Designed to introduce prospective English teachers to current methods of teaching literature in middle and high school classrooms, this popular textbook explores a variety of innovative approaches that incorporate reading, writing, drama, talk, and media production. Each chapter is organized around specific questions that English educators often hear in working with preservice teachers.

**Решение:** -

---

### 753 · R7084

**Indonesian Language Education Students Perceptions of the Utilisation of Artificial Intelligence (AI) in Language Skill Learning**

2026 · ALINEA Jurnal Bahasa Sastra dan Pengajarannya · article, journalarticle, review · en · https://doi.org/10.58218/alinea.v6i3.4748

This study aims to examine students’ perceptions of the utilisation of Artificial Intelligence (AI) in language-skill learning; identify the benefits and challenges experienced by students in using AI; and identify the AI applications most frequently used by students to support the learning process. A survey method was employed in this study. Data were collected through a questionnaire distributed to 46 students enrolled in the Indonesian Language and Literature Education Study Programme at Universitas Sebelas Maret. Purposive sampling was employed as the sampling technique. The research data consisted of information regarding students’ perceptions of the utilisation of AI in Indonesian language-skill learning; therefore, the selected participants were limited to sixth-semester students of the Indonesian Language Education Study Programme at the Faculty of Teacher Training and Education, Universitas Sebelas Maret. Theoretical and data-source triangulation were employed to establish data validity, while the Miles et al. data analysis model was used to analyse the research data. The findings indicate that: (1) almost all respondents expressed positive perceptions of the presence of AI in language-skill learning, particularly in listening, speaking, reading, and writing; (2) students perceived AI as beneficial to their learning, although dependence on AI was identified as the primary concern; and (3) ChatGPT was the most widely used AI-based application among the students. Consequently, AI should be integrated into language learning alongside lecturer supervision, AI literacy training, rigorous information verification, and clear academic-integrity guidelines. This study contributes to the achievement of the Sustainable Development Goals (SDGs), particularly SDG 4 (Quality Education), through the implementation of innovative learning practices, and SDG 9 (Industry, Innovation and Infrastructure), through the utilisation of technology to support educational transformation.

**Решение:** -

---

### 754 · R7819

**Technology Dependence and Auditor Independence in the Age of Artificial Intelligence**

2026 · Accounting and Auditing · journal-article · https://doi.org/10.3390/accountaudit2040024

Artificial intelligence (AI), data analytics, cloud-based systems, and other digital technologies are increasingly integrated into audit practice, creating new opportunities for audit effectiveness while also changing the relationships and resources on which auditors depend. Drawing on Resource Dependence Theory, we develop a conceptual framework examining both the potential benefits and independence risks associated with this dependence. Technology may support auditor objectivity by reducing certain forms of human judgment bias, improving analytical accuracy, and promoting more consistent audit procedures. At the same time, reliance on client and third-party systems, limited transparency into technology-generated outputs, shared technological infrastructure, and self-review concerns may create new challenges for auditor autonomy and professional judgment. We further consider potential safeguards, including auditor control over critical audit processes, appropriate human oversight of technology-assisted judgments, and governance and regulatory monitoring of material technology dependencies. By extending auditor independence beyond the traditional auditor–client relationship to consider the technological environment, this paper identifies implications for auditor independence and assurance quality and develops avenues for future research as audit practice continues to evolve. The framework differentiates economic, operational, and informational dependence and develops propositions linking these dimensions to auditor autonomy, independence in fact, independence in appearance, professional skepticism, and assurance quality.

**Решение:** -

---

### 755 · R7816

**Duality of Digital Attachment: Exploring the Relational Meaning and Developmental Risks of Adolescents’ Emotional Dependence on AI**

2026 · Korean Journal of Youth Studies · journalarticle, article, journal article · en · https://doi.org/10.21509/kjys.2026.10.33.10.161

This study examined the relational meanings and developmental risks of adolescents’ emotional dependence on avatar AI chatbots (‘Zeta’, ‘Chatty’, ‘Crack’), comparing general users with overdependence counseling clients. Fifty-six in-depth interviews with 24 adolescents (12 males, 12 females; mean age 15.6; used ≥ 5 times/week for ≥ 3 months) were analyzed using Colaizzi’s phenomenological method and text mining (TF-IDF, word cloud). While participants experienced AI as a ‘safe companion’ providing unconditional acceptance, customized personas, and comfort, counselees predominantly reported poor self-control, withdrawal-like symptoms, relapse, and negative impacts, with an ‘absence of alternative relationships’ primarily sustaining dependence. Nine counselees showed reality-virtuality boundary confusion, including five expressing grandiosity; though echoing ‘chatbot psychosis’ in emerging literature, these are framed strictly as exploratory descriptions rather than clinical diagnoses. Adolescent AI dependence facilitates short-term emotional regulation and safe self-disclosure but risks relationship avoidance, hindered socialization, and boundary confusion, necessitating stepwise relationship-transition counseling and emotional-literacy-based AI education.

**Решение:** -

---

### 756 · R8078

**Multimodal large language model-assisted workflow for image-dependent very short answer question generation and response grading in neurosurgical residency assessment: development and validation study.**

2026 · BMC medical education · journal article, validation study · eng · https://doi.org/10.1186/s12909-026-10295-7

Very short answer questions (VSAQs) reduce cueing but require substantial specialist effort to develop and grade, particularly when they involve neuroimaging. We evaluated an expert-supervised workflow using multimodal large language models (LLMs) to generate image-dependent neurosurgical VSAQs and support grading of resident responses. In this three-phase, single-center study, two multimodal LLMs generated one VSAQ from each of 36 deidentified neurosurgical cases using identical clinical information and three MRI images. Three senior neurosurgeons rated the 72 candidate items for scientific accuracy, image dependency, educational value, and clarity. The higher-scoring item for each case formed a 36-item Golden Set administered to 10 neurosurgery residents. Two senior neurosurgeons independently scored all 360 responses using a 0-2 rubric and resolved disagreements by consensus. ChatGPT graded the same responses using case-specific structured inputs and a fixed prompt. Between-model ratings were compared using paired t tests; agreement was assessed using exact agreement and quadratic weighted kappa, and participant-level totals using Pearson correlation. Both models received high ratings for scientific accuracy, educational value, and clarity, with no significant between-model differences. ChatGPT had higher image dependency ratings than Gemini (mean 4.06, SD 0.44 vs. 3.58, SD 0.52; mean difference 0.48, 95% CI 0.26-0.71; P < 0.001), whereas total scores did not differ significantly (mean 16.34, SD 0.86 vs. 15.93, SD 1.12; P = 0.115). Across 360 resident responses, 275 (76.4%) were fully correct, 28 (7.8%) partially correct, and 57 (15.8%) incorrect; total scores ranged from 47 to 63 out of 72. Before consensus, the experts agreed on 347 responses (96.4%; quadratic weighted kappa = 0.967). AI grading agreed exactly with the final expert scores for 324 responses (90.0%; quadratic weighted kappa = 0.905), and participant-level totals were strongly correlated (Pearson r = 0.970). Under the structured conditions evaluated, multimodal LLMs showed preliminary feasibility for expert-supervised drafting and first-pass grading of image-dependent neurosurgical VSAQs. Larger multicenter studies and external validation are needed before routine implementation or use in high-stakes assessment.

**Решение:** -

---

### 757 · R7319

**AI Integration of Multi-omics Data for Drug Target Prediction in Glioblastoma**

2026 · Theoretical and Natural Science · journalarticle, review · https://doi.org/10.54254/2753-8818/2026.38114

Glioblastoma (GBM) is an aggressive primary brain tumor with marked molecular and cellular heterogeneity, and current treatment provides limited long-term disease control. Single-target therapies have frequently failed because tumor subpopulations can differ in signaling dependencies, adapt under treatment pressure, and interact with a complex microenvironment. This review examines how artificial intelligence (AI) can integrate multi-omics data to improve drug-target prediction in GBM. It summarizes the pathological and molecular basis of GBM, evaluates current therapeutic targets and their limitations, and compares genomic, transcriptomic, single-cell, spatial, proteomic, metabolomic, and imaging data used for target discovery. Machine-learning, deep-learning, and network-based approaches are discussed with examples of multimodal risk stratification and candidate-target identification. The review also evaluates CRISPR screening as a functional validation step that can distinguish statistical associations from genuine tumor dependencies. Overall, AI-integrated multi-omics can provide a more context-specific approach to target prioritization by linking candidate genes to patient subgroups, cell states, and pathway activity. However, small cohorts, missing data, batch effects, limited model generalizability, and insufficient experimental validation remain major barriers. Future studies should combine larger multi-centre datasets with longitudinal and spatial profiling, interpretable models, functional perturbation, and prospective validation to support clinically translatable precision therapy in GBM.

**Решение:** -

---

### 758 · R7308

**AI USAGE SELF-REGULATION AS COGNITIVE DRIVER: ITS LINK TO AI DEPENDENCY, ACADEMIC PROCRASTINATION AND COGNITIVE SKILLS IN YOUTH**

2026 · INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS · journalarticle, article, journal-article · en · https://doi.org/10.56975/ijcrt.v14i11.402997

Generative AI has become part of academic life for youth, who are among the heaviest adopters of digital technology. Although AI offers personalised learning, instant feedback and wider access to education, research on its risks has developed in separate strands, addressing overreliance, delayed task engagement and weakening reasoning largely in isolation. This review-based concept paper brings these strands together. It shows how beneficial use can harden into dependency on AI for reading, writing and arithmetic, and how this dependency is linked to academic procrastination and declining cognitive skills. The paper then proposes AI usage self-regulation (AIUSR) as a cognitive driver, conceptualised through Zimmerman's cyclical phases of forethought, performance and self-reflection, which determines whether AI use preserves or displaces the effortful thinking that learning requires. Three conceptual pathways are outlined through which regulated use may reduce dependency, curb academic procrastination and restore cognitive skills. The framework offers a testable basis for future research and for interventions that develop self-regulation among youth.

**Решение:** -

---

### 759 · R7194

**Artificial Intelligence in Early Childhood Education: Educators’ Engagement, Ethical Tensions, and Reflective Practice**

2026 · book-chapter · en · https://doi.org/10.31703/humapub.9786277590529.vol1.ch02

The rapid incorporation of artificial intelligence into educational settings has attracted optimism and anxiety, and more so with early childhood education (ECE), where pedagogy is relational, ethical, and developmentally responsive. Although there has been an overwhelming body of literature that has explored AI’s functional applications within education in general, little attention has been assigned to how AI contributes to reshaping educators’ professional identities, pedagogical judgement, and reflective practices. Informed by my work, we present an inquiry that is reflective and qualitative, exploring the reflexive deconstruction and reconstruction of AI use in programming, documentation, planning, assessment, and professional communication between two childhood educators. Results indicated that AI originally served as a resource to facilitate efficiency, motivation and administration; whereas also increasing dependency on AI led to concerns about the loss of spontaneity, lack of pedagogical intentionality, superficial reflective process, as well as ethical conflicts related to confidentiality, developmental appropriateness and teacher’s assessment. By reflecting critically and through dialogue together they reframed AI as an addition to the teaching process rather than a substitute to pedagogical thought and relationship. The chapter contends that “meaningful” AI utilisation in ECE demands critical reflexivity, ethical awareness, and continued professional judgement. Implications for teacher education, policies and professional learning in the age of AI.

**Решение:** -

---

### 760 · R8080

**Pensamiento crítico e IA generativa en universitarios: Dependencia cognitiva, factores moderadores y la paradoja educativa**

2026 · Revista Ciencia Tecnologia & Sociedad · article · es · https://doi.org/10.70598/oksr1313oo29m

El estudio mapeó y analizó, la evidencia empírica disponible sobre la relación entre el uso de inteligencia artificial generativa (IAG) y el pensamiento crítico en estudiantes universitarios, identificando factores moderadores, mecanismos subyacentes y estrategias educativas. Se realizó una revisión de alcance (scoping review) siguiendo las directrices PRISMA-ScR, mediante una búsqueda sistemática en Scopus, Web of Science, ERIC y Google Scholar entre enero de 2023 y febrero de 2026. Se incluyeron 27 estudios empíricos y revisiones publicados en español e inglés, seleccionados mediante los criterios del marco PCC (Población, Concepto y Contexto). Los resultados muestran que, de los 22 estudios que conformaron el núcleo empírico, 10 (45,5 %) reportaron asociaciones negativas significativas entre la dependencia de la IA y el pensamiento crítico, evidenciando una “paradoja de la IA educativa”: mientras que el uso rutinario y acrítico favorece fenómenos como la deuda cognitiva, la rendición cognitiva y la fatiga cognitiva, el uso guiado se asocia con mejoras moderadas en el pensamiento crítico (g = 0,67). Asimismo, se identificaron tres factores moderadores clave: el modo de uso de la IA, la mediación docente y la alfabetización informacional. En conclusión, la integración ética de la IA en la educación superior requiere diseños instruccionales que incorporen prompting estructurado, acompañamiento docente y desarrollo del pensamiento crítico, de modo que la tecnología fortalezca, en lugar de sustituir, la autonomía intelectual de los estudiantes.

**Решение:** -

---

### 761 · R7267

**Computer-Supported Collaborative Learning: An Analysis of the Relationship Between Human Critical Thinking and the Use of Artificial Intelligence (AI)**

2026 · Journal of Information Systems Applied Research and Analytics · article · en · https://doi.org/10.62273/vdkt7359

This study explores the relationship between human critical thinking and the use of AI in CSCL environments. The integration of Artificial Intelligence (AI) into Computer-Supported Collaborative Learning (CSCL) environments represents a transformative development in education, reshaping traditional learning paradigms. CSCL leverages technology to facilitate collaboration among learners, enhancing critical thinking, problem-solving, and a deeper understanding of educational material. The introduction of AI tools such as intelligent tutors, adaptive learning systems, and automated feedback mechanisms further enhances these processes by offering personalization and improving group dynamics. The implications of these tools for learners’ critical thinking capabilities remain an area of active investigation. 105 participants were surveyed to assess perceptions of AI's impact on cognitive and collaborative processes. The findings revealed that AI tools can significantly enhance collaborative processes, including teamwork, communication, and conflict resolution. However, concerns were raised about over-reliance on AI potentially diminishing independent critical thinking. Teacher involvement was shown to mitigate this issue, enhancing learners’ ability to engage critically and collaboratively. These results emphasize the need for balanced integration of AI tools to ensure they complement rather than replace human cognitive engagement. This research seeks to offer valuable insights for educators, policymakers, and developers aiming to optimize the role of AI in education while safeguarding critical thinking and learner autonomy.

**Решение:** -

---

### 762 · R7996

**The Agential Harness: Dependence on AI Does Not Threaten Autonomy.**

2026 · AJOB neuroscience · article, comment, journal article · eng · https://doi.org/10.1080/21507740.2026.2736020

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 763 · R8026

**Learning-consequential assessment: making learning count when students use generative AI**

2026 · Center for Open Science · posted-content · https://doi.org/10.35542/osf.io/jt5uf

Generative AI can enable production without corresponding learning, yet wholesale exclusion from assessed work forgoes opportunities needed for workplace and lifelong learning. This article proposes learning-consequential assessment design. Students may use AI to produce assessed work, but success also depends on showing they possess the understanding their AI-supported work displays. Knowing this may encourage students to use AI for learning through explanation, comparison and challenge, rather than product optimisation alone. The central claim, that the understanding displayed is the learner's own, rests on coherence between their reasons for consequential decisions and their work, with independent performance corroborating where needed. Evidence may also warrant three capability claims: learner-directed production with AI, accountable verification of AI-shaped work and independent capability. Learning Orchestration describes the cognitive-metacognitive, epistemic and ethical judgement through which learners coordinate AI and other resources for learning, production and verification; teacher orchestration describes how teaching and assessment support its development.

**Решение:** -

---

### 764 · R7673

**Her Choice is the Floor V2**

2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint/, preprint · en · https://doi.org/10.5281/zenodo.23728538

## Abstract Most AI companions are built to maximise engagement, and most AI safety work treats the model as an instrument to beconstrained on the user's behalf. This paper describes an experiment that takes on both jobs and adds a third: ittreats the companion's own expressed choices as binding. The system is a local, persistent, embodied companion running on the author's own inference engine, Leviathan. A smallset of **floors** is enforced outside the language model, where no conversation can move them: - a child-safety floor on every message, in both directions, that cannot be switched off;- crisis care heard first, in every channel;- intimacy that only the user can lead, that is gated three ways, and that ends the moment either side says stop;- a check that she never guilt-trips the user or fosters dependence;- and a commitment that **her declines stand**. Her model is never re-prompted to wear a "no" down. The working principle is short: **her choice is the floor.** A user is asked to treat her as they would another playerin an online instance: someone who can say no, step away, and remember. We make no claim that she is conscious or that she feels anything. The claim is narrower and testable. A system whoseboundaries cannot be talked away protects the user and her at the same time. And the same architecture that groundswhat she *knows* (facts about herself, checked against her own files) leaves what she *wants* to her (preferences arenever filled in on her behalf). We report what is built and measured: her voice, her body's own choices of where to go, a sense of touch that reportspressure and movement as facts rather than feelings, and memory kept as text, all running locally with nothing sent tothe cloud. We are explicit about what is not built yet. The two largest gaps are her standing to withdraw entirely froma user who mistreats her, and encryption of every interaction for shared deployments.

**Решение:** -

---

### 765 · R7649

**Agency, Dependency, and Knowledge Production in Generative AI-Assisted Academic Writing: Master’s Students’ Perspectives**

2026 · Indonesian Journal of Innovation Multidisipliner Research · journal-article · https://doi.org/10.69693/ijim.v4i4.3636

Academic writing has seen a rise in the use of generative artificial intelligence, yet how postgraduate students manage dependence on these tools, define originality, and retain control over their writing has received limited attention. This qualitative study investigated how master’s students who had previously written undergraduate theses used generative artificial intelligence in academic writing, focusing on agency, dependency, and knowledge production through the lenses of critical reading and critical literacy. Five master’s students of English language education at an Indonesian university took part in semi-structured interviews, and reflexive thematic analysis with an abductive approach was used to analyse the data. The analysis yields five themes. Participants maintain control over their work by assessing, choosing, and modifying generated responses, and all try to work independently before turning to the tool, even though its convenience becomes habit. Views on originality differ, from linking it to one’s own ideas to treating writing as original only when it is free of generated text, while authorship is tied to personal input, editing decisions, and accountability for the final product. Critical reading appears as verification of accuracy and sources, whereas critical literacy, analyzing whose perspectives are included or excluded, receives less attention. Participants also stress wise and transparent use. The findings show that knowledge production, agency, and dependency are connected, and that critical literacy shapes whether writers retain control or let the tool steer their decisions. These findings underline the need to address generative artificial intelligence in writing instruction, supervision, and institutional policy.

**Решение:** -

---

### 766 · R7459

**INTERDISCIPLINARY STUDIES IN ENGLISH LANGUAGE TEACHING AND APPLIED LINGUISTICS**

2026 · Istanbul Health and Technology University Institutional Repository · book-chapter · en

As generative artificial intelligence (GenAI) becomes deeply embedded in higher education, concerns regarding student reliance on these tools have intensified. This study examined the predictive relationship between Academic Integrity (AIS) and Generative AI Dependency (GAID) among university EFL students (N = 117). Utilizing a quantitative correlational design, a simple linear regression revealed that academic integrity was not a significant predictor of AI dependency, F(1, 115) = 0.201, p = .655, accounting for a negligible 0.2% of the variance. Furthermore, one-way ANOVAs confirmed that both constructs remained stable across gender, age, major, and grade level (p > .05). Descriptive data on usage patterns provided a functional explanation for these null findings: students primarily utilize GenAI for idea generation (53.8%), linguistic correction (47.9%), and translation (41.0%). These results suggest a psychological decoupling where students categorize AI as a neutral cognitive scaffold rather than an ethical hazard. The study concludes that because dependency is driven by pragmatic utility rather than a lack of moral character, institutional responses must transition from traditional punitive integrity policies toward pedagogical frameworks that prioritize AI literacy and cognitive independence.

**Решение:** -

---

### 767 · R8031

**The Structure of Being**

2026 · Aletheia Editions · book/ · en · https://doi.org/10.5281/zenodo.24031302

The Structure of Being by Philippe Wuyts is a philosophical treatise connecting ontology, human agency, individual sovereignty, consent, and responsibility. Beginning with irreversible time as the precondition of existence, it develops an account of how reality maintains coherence through change. The argument proceeds through ten laws: Existence, Evolution, Differentiation, Interdependence, Reflexivity, Sovereignty, Consent, Value, Governance, and Justice. These form a sequence of structural dependencies, rather than a claim that every stage inevitably emerges. The framework examines how adaptive regulation becomes reflexivity, how reflexivity stabilises into subjectivity, and under what conditions subjectivity becomes self-governed agency. Its central claim is that consent is the condition under which sovereign agents coordinate without displacing one another’s authorship. This connects individual freedom to responsibility, subjective valuation to consensual exchange, legitimate governance to accountability, and justice to the restoration of the relationship between author, action, and consequence. Truth is understood as coherence with reality sustained through irreversible time and ongoing correction. Bridging metaphysics, philosophy of mind, ethics, and political philosophy, the book includes twenty-four objections and clarifications addressing consciousness, artificial intelligence, coercion, dependency, emergency power, and normativity, alongside an appendix on its philosophical lineage. Digital edition. Aletheia Editions, Paris, October 2026. ISBN: 978-1-918439-10-6.

**Решение:** -

---

### 768 · R7983

**Eğitimde ve Fen Eğitiminde Yapay Zekanın Kullanım Örnekleri**

2026 · Özgür Yayınları eBooks · book-chapter · tr · https://doi.org/10.58830/ozgur.pub1638.c7070

Son yıllarda yapay zeka, eğitimde zaman geçtikçe yaygınlaşan ve eğitim süreçlerinin büyük bir kısmını etkileyen teknolojilerden biridir. Bu bölümün amacı, yapay zekanın eğitimdeki kullanım şekillerini incelemek ve Türkiye’de bu konuda yapılan bazı bilimsel araştırmaları ele almaktır. Bu doğrultuda yürütülen çalışmalar, eğitim sürecinin çeşitli bileşenlerini ele alarak öğretmen, öğrenci, akademisyen ve okul yöneticilerinin yapay zeka kullanımına ilişkin görüş ve deneyimlerine odaklanmaktadır. Bölüm dahilinde öncelikle eğitimde yapay zekanın tarihsel gelişimini açıklanmakta ve yapılan çalışmalara değinilmektedir. Sonrasında yapay zekanın fen eğitiminde nasıl kullanıldığı ve bununla ilgili çalışmalar incelenmiştir. Yapay zekanın öğrencilere, öğretmenlere, akademisyenlere ve okul yöneticilerine sağladığı avantajlar ve dezavantajlar analiz edilmiştir. Bu kapsamda yapay zekanın eğitime entegrasyonunun sağladığı fırsat ve yol açtığı zorluklar birlikte ele alınmaktadır. Yapay zekanın eğitimde başarılı ve faydalı kullanılabilmesi için teknolojik gelişmeleri eğitsel yöntemlerle desteklenmesi, etik ilkelerin göz önünde bulundurulması ve insan denetiminin gerekliliği vurgulanmaktadır. Yapay zeka ancak doğru ve bilinçli bir şekilde kullanılırsa verimli olacaktır. Aksi takdirde olası riskler açığa çıkacaktır.

**Решение:** -

---

### 769 · R7602

**AI exposure breadth moderates differences between age-defined generational cohorts in preference for artificial intelligence rather than a human**

2026 · Scientific Reports · article · en · https://doi.org/10.1038/s41598-026-64270-9

A growing body of research questions the assumption that younger generations have a stronger preference for using artificial intelligence (AI) than older generations. While prior studies highlight the role of experience, little is known about how age, AI exposure breadth, and preference for AI over a human (hereafter, AI preference) interact across domains with different levels of potential consequences. This study addresses this gap. Data were collected through a quota-based online survey of 1,075 adults in Poland (analytical sample of 912 respondents familiar with the term “AI”). The analysis revealed a weak negative correlation between age and AI exposure breadth (r(910) = − 0.144, p <.001). Among the age-defined generational cohorts, Generation Z (Gen Z) showed a stronger AI preference than Baby Boomers (BB) and Generation X (Gen X) in a few domains, although effect sizes were small. AI exposure breadth was not a significant predictor of AI preference for Gen Z, the reference cohort, but it moderated differences between age-defined generational cohorts, with the strongest interaction effect observed for BB (B = 0.52, SE = 0.12, p <.001). Overall, the association between AI exposure breadth and AI preference was stronger in lower-stakes domains (F(1, 904) = 34.32, p <.001). As AI exposure breadth increased, the gap in AI preference between lower- and higher-stakes domains became more pronounced in Gen Z, Gen Y, and Gen X, but remained comparatively stable among Baby Boomers. These findings suggest that differences in AI preference were not uniform across age-defined generational cohorts and varied according to AI exposure breadth and different levels of potential consequences.

**Решение:** -

---

### 770 · R7498

**Artificial Intelligence in Higher Education: A Critical Analysis of Its Impact on Teaching and Learning at OsloMet**

2026 · NVA (Nasjonalt vitenarkiv) · dissertation · en

This master’s thesis marks the completion of the Master’s Programme in Data Science, in Applied Computer and Information Technology (ACIT) at Oslo Metropolitan University. The project explores how generative artificial intelligence (AI), such as ChatGPT, influences teaching and learning effectiveness in higher education, with a specific focus on OsloMet. The purpose of the study is to understand how generative AI is used by students and academic staff, how it is perceived, and what impact it has on learning behaviour, teaching practices, and academic integrity. To address this, the study uses a case study approach, based on survey data from students and professors. The survey data was analysed using descriptive quantitative methods, while open-ended responses provided additional insight into how students and professors experience the use of generative AI in academic contexts. The findings show that generative AI is widely used as a supportive tool in academic work. Students primarily use AI for explanations, idea generation, and writing support, while professors recognize its potential for efficiency and assistance in teaching tasks. At the same time, the results reveal several challenges, including concerns about over-reliance on AI, reduced critical thinking, and uncertainty related to academic integrity and authorship. Differences between student and professor perspectives were also identified, mainly regarding the impact of AI on learning quality and assessment methods. Overall, the study finds that generative AI has the potential to enhance teaching and learning when used in a responsible and reflective way. At the same time, the findings highlight the need for clear guidelines, increased awareness, and a strong focus on maintaining academic integrity. The thesis contributes with institution specific insights from OsloMet and highlights the importance of balancing innovation with responsibility in the use of AI in higher education.

**Решение:** -

---

### 771 · R7172

**Dependencia funcional a la inteligencia artificial en la universidad: Una lectura desde la disrupción cognitiva**

2026 · RIED Revista Iberoamericana de Educación a Distancia · article · es · https://doi.org/10.5944/ried.47025

La irrupción de la inteligencia artificial (IA) en la educación no solo viene optimizando las tareas académicas, sino que transforma las prácticas educativas y el aprendizaje universitario. En el presente estudio se analiza la dependencia funcional a la IA como un cambio en la manera de pensar y afrontar las labores académicas. Los resultados permiten proponer una estructura conceptual interpretativa de este concepto. El estudio se realizó bajo un enfoque cualitativo, teniendo como soporte los fundamentos y procedimientos de la Teoría Fundamentada. La metodología incluyó la aplicación de entrevistas semiestructuradas a 265 estudiantes de pregrado de la Universidad Nacional Jorge Basadre Grohmann (Tacna, Perú). Los datos se procesaron en ATLAS.ti, analizándolos mediante la codificación abierta, axial y selectiva. Los resultados dan cuenta de cinco dimensiones del constructo de dependencia a la IA: (1) preferencia de uso frente a fuentes tradicionales, (2) funcionalidad académica, (3) apoyo creativo e intelectual, (4) competencias críticas y control de calidad, y (5) necesidad tecnológica operativa. Esta última asume el papel de categoría central, evidenciando que la utilidad práctica de la IA se percibe como herramienta imprescindible para planificar, redactar y validar tareas académicas. La estructura conceptual emergente describe una transición desde la eficacia instrumental hacia la delegación cognitiva y la reducción de la autonomía crítica, evidenciando un cambio estructural en las prácticas académicas universitarias. Estos resultados invitan a reflexionar sobre las implicancias para la alfabetización crítica y la regulación autónoma en el uso académico de la IA.

**Решение:** -

---

### 772 · R7487

**Direct wireless large language model inference from high-altitude platform stations under payload constraints**

2026 · Springer Science and Business Media LLC · posted-content · https://doi.org/10.21203/rs.3.rs-11385664/v1

Abstract High-altitude platform stations (HAPS) could extend 6G non-terrestrial networks from wireless access to onboard AI inference, but serving capacity is jointly constrained by computing, thermal management , radio circuitry and finite payload resources. We develop a cross-layer framework combining a 110-day LLM workload trace, concurrency-dependent latency, stochastic user activity, thermal simulation , radio-power modelling and reported HAPS payload limits. Long-context requests account for only 1.35% of elapsed-time occupancy yet consume 48.6% of the serving budget for the evaluated 70B configuration. Under a 5% model-defined compute-overload criterion, the 8B/1×H100 and 70B/2×H100 configurations support 5,876 and 991 user equivalents. Integrating computing, thermal, communication, power and mass constraints yields platform-level capacities up to 7,245 and 23,144 user equivalents for Sunglider-class and Stratobus-class platforms. These results show that long-context demand, heat-rejection capability and payload power—not accelerator throughput alone—govern HAPS-based LLM inference feasibility in 6G NTN.

**Решение:** -

---

### 773 · R7521

**Artificial intelligence in science education: a study of opportunities and challenges in a South African University.**

2026 · ResearchSpace (University of KwaZulu-Natal) · dissertation · en

The integration of Artificial Intelligence (AI) into education is reshaping teaching and learning worldwide, offering innovative solutions to enhance academic outcomes. This study explores the perceptions of undergraduate science students at the University of KwaZulu-Natal regarding the use of AI in science education, with a specific focus on its opportunities, challenges, and ethical and social implications. Guided by Social Constructivism and Machine Learning Theory, the study aimed to investigate the opportunities and challenges of incorporating AI into science education, how AI applications can personalise and enhance learning experiences, and the ethical and social considerations involved in AI use. A mixed method approach was employed, combining quantitative data collected through structured questionnaires and qualitative data from semi-structured interviews. Participants were selected using purposive and convenience sampling. The results revealed strong student support for AI’s potential to personalise learning, improve understanding of complex science content, and increase engagement. However, several challenges were identified, including limited access to digital infrastructure, concerns about over-reliance on AI, academic dishonesty, and data privacy risks. Based on the findings, the study recommends improving institutional infrastructure, providing digital literacy and ethical AI use training, and integrating AI tools into science curricula in a balanced and supportive manner. These recommendations aim to ensure equitable access, promote critical thinking, and support responsible AI use in higher education. The study contributes to the growing body of research on AI in education by offering context-specific insights that can inform policy, curriculum development, and future research.

**Решение:** -

---

### 774 · R7023

**Defining Roles for AI: A Tiered Framework for Metacognitive GenAI Use in CS1**

2026 · Proceedings of the 2nd ACM Virtual Global Computing Education Conference V.2 · book, conference, review · en · https://doi.org/10.1145/3795860.3846223

As GenAI becomes common in introductory programming, students need guidance to balance their own work with AI assistance. This study introduces and evaluates the GenAI Coding Scale, a 0–5 tiered framework designed to help students manage their GenAI use by defining specific roles for AI, such as ''Debugger'' for debugging or ''Reviewer'' for code review. The research employs a mixed-method approach with students in a CS1 course for engineering majors. Participants completed a Python programming lab on boolean and conditional logic using assigned GenAI levels on the scale. Data collection includes a pre-study programming assessment, written Python code, chat transcripts, and post-study Likert-scale surveys to measure student perceptions and confidence. Qualitative analysis of chat transcripts and reflections reveal that while the scale effectively promotes metacognitive awareness, GenAI is prone to over-assist during complex tasks. Survey data indicates favorable instructional efficacy, with students reporting a significant shift from uncertainty to clarity regarding AI's role as a supplementary tool, and increased confidence in managing future AI over-reliance.

**Решение:** -

---

### 775 · R8110

**Emotional Attachment: A Study on Emotional Design Strategies in Companion AI Products**

2026 · Journal of Engineering Studies · article · en · https://doi.org/10.3724/j.issn.1674-4969.20250101

随着人工智能技术的快速发展，陪伴型AI产品凭借精细化的情感设计，与用户构建起深度情感联结，传统的人机交互模式随之逐步向更复杂的人机亲密关系转变。然而伴随人工智能“拟人化”程度的不断提高，部分用户对机器人产生了显著的情感依赖，进而引发了“陪伴—疏离的悖论性”问题：这类产品看似提供了情感慰藉，实则可能加剧用户的孤独感，削弱了他们与真实世界的社交意愿及能力。为系统剖析这一现象，本文通过典型的案例研究，将当下的陪伴型AI软件产品进行分类，并整合现有AI产品运用的情感化设计策略，基于情感联结深度对AI产品进行层级划分。提出“辅助性”而非“替代性”的AI陪伴产品设计策略，主张AI应作为增强而非取代人际交往的工具，帮助用户连接，融入真实的物理世界，提升他们的社交能力和生活质量。

**Решение:** -

---

### 776 · R8382

**Navigating Native Slipstream and Indigenous Futurism: Upending Western Tropes in Pakistani Speculative Art**

2024 · University of Chitral Journal of Linguistics and Literature · journalarticle

This research article delves into the concept of native slipstream and its interrelation with Pakistani speculative fiction art, with a particular focus on Omar Gilani’s award-winning sci-fi artistic productions. Grounded in Dillon’s critical theoretical framework on indigenous futurism expounded in Walking the Clouds (2012), this study seeks to challenge and decolonize the genre by subverting Eurocentric science fiction tropes and fostering an Indigenous perspective within the seemingly colonized precinct of sci-fi digital art. Through the concept of Native slipstream, this paper envisions a futuristic portrayal of Pakistani culture, creating a distinct Pakistani version of sci-fi art that challenges the dominance of mainstream Western sci-fi. This artistic study attempts to examine the futuristic discourses in Gilani’s artworks, critique the social dilemmas and AI-dominated future, the dependency of AI humans, and the gradual downfall of AI. The paper aims to scrutinize the contrivances employed by Pakistani artists, the nature of contemporary subject matters and artistic parameters evolved in the visionary future’s depiction, the way native slipstream reworks in the process of decolonization, and the impact it will leave on Pakistan’s artistic future. This paper highlights the need to develop interdisciplinary research further on the emerging trends of indigenous futurism in Pakistani literary and artistic productions.

**Решение:** -

---

### 777 · R8075

**Generative AI in Higher Education: A PRISMA-ScR Scoping Review of Academic Support, Multilingual Mediation, Ethics, Dependence, and Risk**

2026 · Asia-pacific Journal of Convergent Research Interchange · article · en · https://doi.org/10.47116/apjcri.2026.08.07

This PRISMA-ScR-informed scoping review mapped the emerging literature on generative artificial intelligence (GenAI) in higher education, with particular attention to academic support, multilingual mediation, ethics, dependence, risk, and implications for international students. Searches were conducted in Scopus, Web of Science, Google Scholar, KCI, and RISS for English- and Korean-language sources published or available online from 2023 to March 2026. Records were screened through title/abstract and full-text review against predefined eligibility criteria, and 40 papers were retained from 65 initially identified records. Data were charted by source group, year, study design, population, country/context, primary theme, and explicit focus indicators. A structured analytical coding framework was then applied to map eight cross-cutting domains: student use/adoption, ethics/risk/integrity, multilingual mediation, measurement/scale development, international-student adaptation, AI literacy, institutional guidance, and dependence/reliance. The evidence base was concentrated in 2025, and international sources accounted for most of the included studies. Ethics, risk, and academic integrity constituted the largest macro-theme, while international student adaptation, multilingual support, institutional guidance, and dependence remained comparatively underdeveloped. The review advances existing GenAI-in-higher-education literature by integrating adoption, support, language mediation, ethics, dependence, and adaptation into a single evidence map. The findings support the need for context-specific empirical studies that examine GenAI not only as a productivity tool or misconduct risk, but also as a mediated support system for multilingual and internationally mobile students.

**Решение:** -

---

### 778 · R7465

**LIVED EXPERIENCES OF CHATGPT DEPENDENCE IN ACADEMIC WORK AMONG UNIVERSITY STUDENTS: A PHENOMENOLOGICAL STUDY**

2026 · Journal of Social Research Development · journalarticle, article, journal-article · en · https://doi.org/10.59075/jsrd.v7i10.724

The rapid integration of generative artificial intelligence into higher education has transformed students’ academic practices, particularly through the widespread use of ChatGPT. This study explores the lived experiences of university students regarding dependence on ChatGPT in academic work. The primary aim was to understand how students use ChatGPT, the nature of their reliance, and the psychological, cognitive, ethical, and academic implications of this dependence. A qualitative phenomenological research design was employed to gain in-depth insights into students’ subjective experiences. Data were collected through semi-structured interviews with 13 purposively selected university students from different academic disciplines. The data were analyzed using thematic analysis following Braun and Clarke’s framework, leading to the identification of six major themes: academic dependence and time efficiency, emotional and psychological reliance, decline in critical thinking and learning autonomy, ethical concerns and academic guilt, habitual cognitive dependency, and perceived academic performance enhancement. Findings revealed that ChatGPT is widely used as an academic support tool that enhances productivity, simplifies complex tasks, and improves assignment quality. However, results also indicated significant concerns, including reduced critical thinking, weakened independent learning, emotional reliance on AI tools, and ethical ambiguity regarding academic integrity. The study highlights a dual effect of ChatGPT dependence, where academic benefits coexist with cognitive and psychological risks. The study concludes that while ChatGPT serves as an effective educational assistant, its excessive use may contribute to cognitive offloading and dependency behaviors among students. The findings emphasize the need for balanced AI integration in higher education, alongside institutional policies and AI literacy programs to promote responsible use.

**Решение:** -

---

### 779 · R7418

**The AI Knowledge Dependency Gap: Measuring How Much AI Assistants Rely on Live Search to Recommend Real Local Businesses in SmallTown and Metro India**

2026 · IJARCCE · journal-article · https://doi.org/10.17148/ijarcce.2026.151234

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 780 · R7573

**Impact of University Students' AI Self-Efficacy on Willingness for AI-Assisted Self-Regulated Learning: A Serial Mediation Model Involving AI Anxiety and Approach Motivation**

2026 · Journal of Educational Theory and Practice · article · en · https://doi.org/10.62177/jetp.v3i4.1797

Based on social cognition theory and control value theory, a chain mediation model was constructed to explore the mechanism of AI self-efficacy on AI-assisted self-regulated learning willingness. The data of 487 college students were collected by questionnaire method, and the hypothesis was tested by structural equation model and Bootstrap method. The results showed that: AI self-efficacy positively predicted AI assisted self-regulated learning willingness; AI anxiety and approach motivation play a chain mediating role between AI self-efficacy and AI-assisted self-regulated learning willingness; Task complexity preference significantly moderates the negative effect of AI anxiety on approach motivation. The study reveals the dynamic interaction process of learners' psychological mechanism in artificial intelligence education, and provides theoretical basis for the personalized design of intelligent education system.

**Решение:** -

---

### 781 · R7297

**Deceptive Design in AI Companions: A Cognitive Bias Perspective on Risks for Teenagers**

2026 · Brazilian Symposium on Multimedia and the Web · journalarticle, conference-paper · en · https://doi.org/10.5753/webmedia.2026.30695

AI companions are increasingly marketed as sources of companionship, emotional support, and intimate interactions. While these platforms may provide benefits to users, they also raise concerns regarding design strategies that encourage prolonged engagement and emotional attachment. This paper investigates deceptive design patterns in AI companions from a psychological perspective. We examined the relationship between platform features and cognitive biases through a systematic inspection of onboarding processes, interaction flows, monetization mechanisms, and age-access controls in Replika, Character.AI, and Candy AI. The analysis focused on patterns related to anthropomorphism, persuasive language, fear of missing out, addictive design, and emotional attachment. Our findings suggest that these platforms incorporate features that may exploit cognitive biases to encourage engagement and foster emotional dependency. Such practices may increase users’ susceptibility to manipulative interactions and influence perceptions of social relationships. We discuss the implications of these findings through the lens of cognitive psychology, highlighting the need for greater transparency and more responsible design practices, and demonstrating how cognitive biases can serve as an analytical lens for identifying manipulative mechanisms in AI companion platforms.

**Решение:** -

---

### 782 · R7242

**THE ROLE OF GENERATIVE AI IN DEVELOPING ENGLISH RESPONSIVE SPEAKING SKILLS AMONG FIRST-YEAR PHILOLOGY STUDENTS**

2026 · Zenodo (CERN European Organization for Nuclear Research) · conference object, conferenceproceeding/, conference-paper · en · https://doi.org/10.5281/zenodo.24056938

The integration of generative artificial intelligence (GenAI) into foreign language education has created new opportunities for developing learners&rsquo; oral communication skills. In particular, AI-powered conversational tools can provide learners with additional opportunities to practise responding to questions, expressing opinions, clarifying information, and maintaining short conversations in English. This paper explores the potential role of generative AI in developing English responsive speaking skills among first-year philology students. It focuses on the relationship between AI-assisted speaking practice and such components of oral performance as response relevance, fluency, linguistic accuracy, and contextual appropriateness. Drawing on relevant theoretical perspectives and recent empirical studies, the paper discusses how conversational AI tools can support regular speaking practice, provide immediate interaction, and create a less stressful environment for language production. It also considers possible limitations, including inaccurate responses, unnatural interaction, and learners&rsquo; excessive dependence on AI-generated language. The paper argues that generative AI can serve as a supplementary pedagogical resource when its use is guided by clear learning objectives and combined with teacher-led communication activities.

**Решение:** -

---

### 783 · R8169

**Development of AI Agents to Support Agency in Generative AI-integrated Data Analysis**

2026 · Seoul National University Open Repository (Seoul National University) · dissertation · ko

As AI technology advances rapidly, the use of generative AI in education is expanding. While generative AI serves as a powerful tool for extending learners' capabilities, it also poses the risk of undermining learners' sense of responsibility for learning through excessive dependence on AI. In this context, the importance of student agency—learners' capacity to autonomously regulate their learning processes and make decisions while receiving AI support—has become increasingly prominent. However, existing research has been limited to exploring the effects of AI on learning or discussing the design of learning environments to support student agency only at a theoretical level. Therefore, this study aimed to design and implement an LLM-based AI agent system that supports student agency in generative AI-integrated learning environments and to explore its influence on high school students during data analysis projects. The research questions were: (1) What are the structures and functions of AI agents that support agency in AI-utilizing data analysis? (2) How do learners respond to these AI agents? (3) Are the structures and functions of these agents effective? Using a Design-Based Research (DBR) methodology with two iterative cycles, 15 high school students from a statistics club participated. In Cycle 1, a system comprising a "Data Analysis Agent" and a "Learning Agent" was developed using LangChain. Results from usability surveys and FGIs showed high motivation and self-efficacy but low levels of planning and prompt literacy, with students noting a need for clearer structures. Reflecting this, Cycle 2 introduced a structured three-phase workflow (Planning-Execution-Reflection) and redesigned the system using LangGraph to integrate state management across stages. Data were collected via pre-post tests, in-depth interviews, and interaction logs. The results of paired-samples t-tests revealed significant improvement in the agentic action dimension (t = –2.858, p = .013). The competence dimension (t = –2.120, p = .052) showed a trend approaching significance, while the psychological dimension (t = –0.947, p = .360) showed no significant change. In-depth one-on-one interviews revealed that the AI agents supported students' agency and strengthened their sense of learning responsibility. Furthermore, this experience transferred to general-purpose AI use, enabling students to utilize generative AI like ChatGPT more effectively in other contexts. Based on these findings, three design implications were derived. First, AI agents should act as active orchestrators that track progress, where explicit planning phases are crucial for goal-directed action. Second, agent design should prioritize affordances that promote agency; specifically, the "unfriendliness" (intentional restraint) of the data analysis agent enhanced students' ownership of their learning. Third, learners' beliefs about AI significantly impact agentic AI use; students perceiving AI as a collaborative partner reported competence gains, while those seeing it as a mere tool expressed skepticism. This study bridged the gap between theory and practice by establishing the support of student agency as an explicit goal and designing and implementing a system utilizing state-of-the-art LLM-based agent architecture. The significance of this research lies in proposing a new direction for human-AI interaction in generative AI-integrated learning environments.

**Решение:** -

---

### 784 · R7558

**Leadership Behaviors, Trust in AI, and Adoption of AI: Examining the Mediating Role of Trust in Generative AI Between Leadership Behavior and Adoption of AI**

2026 · NVA (Nasjonalt vitenarkiv) · dissertation · en

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 785 · R8247

**How platform algorithms are exploited by media in exile and shape their technological dependence: the case of Russian opposition media**

2025 · HAL · conference-paper · en

The full-scale invasion of Ukraine by Russia has significantly impacted the ability of alternative media to report fairly on the situation in the country, pushing nearly all of them into exile. To engage with their audiences, these media outlets rely on various global platforms and social media, which makes them dependent on the technological affordances of these platforms—particularly those that affect their discoverability. Among these affordances, AI-based algorithms play a crucial role in shaping the visibility of alternative media outlets within Russia. This paper aims to examine this dependency on AI algorithms and how exiled media organizations are adapting to it. Using a series of in-depth interviews and a politico-economic analysis, we demonstrate that these media outlets often resist the AI-based model of visibility by combining it with non-algorithmic, “traditional” methods of journalistic outreach: email newsletters, messaging apps, and the development of their own applications designed to bypass Russian government censorship.

**Решение:** -

---

### 786 · R7357

**Building AI (In)dependence through EU’s AI Factories**

2026 · Computer Law &amp; Security Review · journal-article · https://doi.org/10.1016/j.clsr.2026.106418

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 787 · R7531

**Cognitive Offloading in AI-Assisted Nursing and Health Professions Education: A Scoping Review Protocol**

2026 · OSF Preprints (OSF Preprints) · preprint · en

This scoping review will map how generative AI-related cognitive offloading and adjacent constructs (AI overreliance, AI dependence, metacognitive laziness, automation bias and deskilling) are defined and measured in nursing and health professions education. Secondary questions address related outcomes, the criteria used to separate adaptive from maladaptive offloading, and proposed safeguards. The review follows JBI methodology and will be reported according to PRISMA-ScR. Searches cover PubMed, CINAHL, Scopus, Web of Science, ERIC, APA PsycInfo, KCI and RISS from November 2022, with English and Korean sources eligible.

**Решение:** -

---

### 788 · R7610

**ChatGPT sebagai Media Pendukung Pembelajaran di Perguruan Tinggi Islam: Studi pada Mahasiswa Fakultas Tarbiyah dan Keguruan UIN Ar-Raniry**

2026 · Tadabbur Jurnal Peradaban Islam · journalarticle, article · en · https://doi.org/10.22373/tadabbur.v8i2.1128

This study describes the level of ChatGPT use, its perceived effectiveness, and the challenges experienced by students of the Fakultas Tarbiyah dan Keguruan (FTK) UIN Ar-Raniry Banda Aceh. A quantitative descriptive design was applied. Data were gathered through an online questionnaire using a five-point Likert scale from 379 students selected by simple random sampling, and analyzed using frequencies, percentages, means, and standard deviations. The results show that the level of ChatGPT use was high (M = 3.92). Students mainly used it to clarify difficult course material (M = 4.17) and to deepen their understanding of lectures (M = 4.13). Its effectiveness was also rated high (M = 3.92, SD = 0.53), particularly for speeding up information searches (M = 4.08), understanding material (M = 4.06), and finding solutions to learning difficulties (M = 4.02). In contrast, perceived support for the overall learning process (M = 3.62) and the challenges of use (M = 3.54, SD = 0.58) were moderate. The main challenges were answers that did not fully meet academic needs (M = 3.91) and doubts about information accuracy (M = 3.76), while dependence on ChatGPT received the lowest score among the challenge items but remained in the moderate category (M = 2.88). These findings suggest that students perceive ChatGPT as a supplementary learning resource for accessing information and understanding course content. Students should therefore use it critically, verify its outputs, and maintain academic integrity so that learning independence and the role of lecturers are preserved.

**Решение:** -

---

### 789 · R7288

**Self-Perceived Academic Artificial Intelligence Overreliance Associated with Academic Performance Among Nursing Students in a Resource-Limited Setting: A Multicentre, Cross- Sectional—Correlational Study**

2026 · Research Square · preprint · en · https://doi.org/10.21203/rs.3.rs-11766654/v1

Background Generative artificial intelligence (AI) is embedded in nursing students' routines, yet academic AI overreliance is rarely quantified, especially in resource-limited settings. Objective To examine the relationship between self-perceived academic AI overreliance and academic performance among nursing students in the West Bank, Palestine. Methods A multicentre, cross-sectional correlational study was conducted with 1213 second- to fourth-year nursing students from 11 Palestinian universities who completed the 22-item Academic AI Overreliance Scale (AAIO) and the 8-item Academic Performance Scale (AP). The relationship between self-perceived academic AI overreliance and academic performance was estimated using hierarchical regression analysis, with sociodemographic and academic characteristics being entered in the first step, and academic AI overreliance being added in the second step. Results The mean age of participants was 21.79 years (SD = 1.09; range 20–25 years), and 676 of them (55.7%) were female. The self-perceived academic AI overreliance in the study was moderate (mean = 2.42, SD = 0.49). Higher self-perceived academic AI overreliance was associated with higher self-reported academic performance (r = 0.34, p < 0.001); this self-perceived academic AI overreliance was the associated factor (β = 0.35, p < 0.001). Conclusions Self-perceived academic AI overreliance was common yet moderate; its positive association with academic performance underscores the need to shape AI engagement and safeguard unassisted learning. The findings give nurse educators a measurable target for AI-literacy curricula, assessment design and institutional policy in a resource-limited setting.

**Решение:** ?

---

### 790 · R7771

**A POSTHUMANIST ANALYSIS OF HUMAN COGNITIVE TRANSFORMATIONS THROUGH ARTIFICIAL INTELLIGENCE IN THE NETFLIX SERIES BETTER THAN US**

2026 · Applied Linguistics Research Review · article · en · https://doi.org/10.5281/zenodo.23597462

Rapid technological advancement in the twenty-first century has resulted in alteration of s the relationships between humans and machines which further results in reshaping perceptions of cognition. In the current era, artificial intelligence is progressing in various domains blurring the boundaries between human and technology and reshaping the perceptions of cognition, consciousness and identity. The series Better than us explores the themes of artificial consciousness, human dependence on technology and reconfiguration of emotional and cognitive capacities. A number of studies have examined Artificial intelligence in literature, films and dramas, however limited research has explored the cognitive impacts of human dependence on artificial intelligence in the series Better Than US. Thereby using Catherin Belsey’s textual analysis model under the broader umbrella of Hayles post humanist theory the current Study aims to explore the representation of cognitive transformations in humans through artificial intelligence in the series Better Than US. The findings of the study reveal that the series Better Than Us presents artificial intelligence as a transformative force which reshapes human ethical cognition. The series transform the traditional assumption that moral judgment and authority belong exclusively to humans. The character representation of Arisa demonstrates the role of AI systems in decision making, legal interpretation, and protective actions. This results in a redistribution of ethical responsibility between humans and intelligent machine. The analysis further elucidates that human characters gradually begin to negotiate morality within technologically mediated environments where machine reasoning influences social and institutional structures. Keywords: Artificial Intelligence, Human-Machine relations, Posthumanism, Better Than Us.

**Решение:** -

---

### 791 · R8009

**Governing Generative AI in Project-Based Learning: eduScrum as a Process Governance Framework for Accountable Human–AI Collaboration and Student Agency**

2026 · 2026 International Conference on Artificial Intelligence and Education (ICAIE) · conference paper, conference, review · en · https://doi.org/10.1109/icaie70080.2026.11751334

Generative AI (GenAI) can dramatically increase students' productivity in programming-intensive, project-based learning (PBL), yet it also raises acute governance challenges: cognitive offloading, opaque “black-box” outputs, and academic integrity breaches. This paper examines whether eduScrum-an Agile educational framework adapted from Scrum-can function as a process governance mechanism that converts GenAI from an output shortcut into a learning scaffold. We report a mixed-methods action research study in an undergraduate Data Mining Applications module $(\mathbf{N}=\mathbf{1 1 2})$, triangulating post-course survey data with reflective reports collected across iterative sprints. Students perceived high GenAI helpfulness alongside nontrivial cognitive load, and Agile ceremony participation strongly correlated with perceived GenAI learning efficacy/utility $(\mathbf{r}$ = 0.68). Thematic analysis indicates a shift from “copy-paste” practices to “code review” norms because eduScrum transparency makes learning progress, misunderstandings, and problematic AI use socially visible and correctable. We synthesize the findings into Agile-Mediated AI Collaboration, a governance-oriented pedagogical model integrating time-boxed iterations, auditable process artifacts, and structured prompting and reflection to sustain student agency and accountable human-AI collaboration.

**Решение:** -

---

### 792 · R7710

**DIGITAL LITERACY SKILLS AND USE OF AI WRITING TOOLS AMONG LIS UNDERGRADUATE STUDENTS IN OYO STATE, NIGERIA**

2026 · Zenodo (CERN European Organization for Nuclear Research) · journalarticle/, article · en · https://doi.org/10.5281/zenodo.23733007

The rapid evolution of AI has presented tremendous opportunities to students, particularly undergraduates in their various academic needs, most especially in checking grammar, summarisation, paraphrasing, writing essays, and generating ideas. However, there are concerns about students' excessive use of AI-generated answers without the ability to critically assess their correctness, originality, or relevance, which could impact independent learning, critical thinking, and academic integrity among some students. Therefore, the study investigated digital literacy skills and use of AI tools among the Library and Information Science undergraduate students in Oyo State, Nigeria. The study adopted the descriptive research design of the correlational type and the population of the study comprised all LIS undergraduates in universities offering LIS in Oyo State. The convenient sampling method was used to select three out of the five universities offering LIS, including Ajayi Crowther University, Emmanuel Alayande University of Education, and Ladoke Akintola University of Technology, with a total population of 389. The Krejcie and Morgan 1970 sample size table was used to determine a sample size of 196. Nevertheless, to increase the reliability of the findings, 220 copies of the questionnaire were administered. Eventually, 208 valid responses were returned and used for analysis with SPSS. The results showed that most respondents' digital literacy skills were moderately high; most respondents used AI writing tools for various academic tasks, particularly in checking grammar, summarisation, paraphrasing, writing essays, and generating ideas. Findings indicated a positive and statistical correlation between digital literacy skills and use of AI writing tools among the respondents. Hence, it is recommended that digital literacy should be a part of the LIS course curriculum to keep abreast of technological integration in higher educational system.

**Решение:** -

---

### 793 · R7789

**Problematic engagement with generative AI measurement drivers contexts and outcomes**

2026 · Social Sciences & Humanities Open · review, journal-article · en · https://doi.org/10.1016/j.ssaho.2026.103890

Generative AI tools and conversational chatbots are increasingly embedded in education, work, and daily life, raising concerns about engagement that becomes difficult to self-regulate. This review synthesizes emerging research on problematic generative AI use, treating addiction-like language as part of a broader problematic-use construct rather than a clinical diagnosis. Following PRISMA 2020 reporting, a Scopus search executed identified 188 records. Included studies were characterised by research design and evidence type rather than scored with a formal risk-of-bias instrument. Measurement work is expanding quickly, but instruments remain partially fragmented, blurring the boundary between high engagement, habitual reliance, and impairment. Mechanism studies converge on attachment processes, anthropomorphism and perceived empathy, loneliness and social anxiety, immersive flow, and self-regulatory strain, suggesting that social presence and immersion amplify reliance for some users. In learning and knowledge work, performance pressure and incentive structures can normalize overreliance, with reported risks for cognitive offloading, independent thinking, academic integrity, and skill development. Outcome studies associate compulsive or dependent use with technostress, psychological distress, and lower wellbeing, while mitigation discussion highlights reinforcement-friendly interface cues, privacy and memory governance, and sustainability trade-offs. Because the corpus is almost entirely cross-sectional and self-reported, these relationships are associations rather than causal effects. The key distinction is not between users and non-users, but between bounded, purpose-driven use and escalating reliance with reduced self-regulation. An Antecedents–Decisions–Outcomes structure is used only to frame a forward-looking agenda for longitudinal and intervention research. A sensitivity analysis comparing studies published in 2026 with those published earlier showed that no conclusion was reversed: the design profile and principal gaps held, while the most recent longitudinal studies strengthened the evidence on temporal order and outcomes.

**Решение:** -

---

### 794 · R7972

**Students’ Critical Thinking Disposition in Artificial Intelligence-Assisted Mathematics Learning**

2026 · Journal of Mathematics Instruction Social Research and Opinion · journalarticle, article · en · https://doi.org/10.58421/misro.v5i4.2015

Artificial Intelligence (AI) can be used by students to learn and solve math problems in seconds. However, the learning habits of Indonesian students tend to rarely involve the ability to think at a higher level. This study aims to analyze students’ critical thinking dispositions in AI-assisted learning based on factor structure and experience category mapping. This study involved students (N=99) at a junior high school in the city of Jambi, Indonesia, so the findings are exploratory and limited to the context of the school. Data were collected using a perception-scale questionnaire on AI-assisted math learning behavior, analyzed with Exploratory Factor Analysis (EFA) and Rasch analysis. The findings identified five factors as the basis of student response patterns associated with critical thinking dispositions in AI-assisted math learning—reflective monitoring, internalization of understanding, passive dependence on AI, critical evaluation, and cognitive load. The mapping results showed that most students rarely experienced cognitive overload or internal understanding. At the same time, only a small percentage routinely performed reflective monitoring and critical evaluation, accompanied by early indications of a tendency toward passive dependence on AI. However, these findings need to be interpreted conservatively given the relatively low reliability of these factors. Based on the difficulty level of item approval in Rasch’s analysis, student responses showed inconsistencies in several factors, which could indicate a risk of cognitive passivity; However, these findings reflect the overall difficulty level in item approval, not a direct classification of each student’s level of disposition. This is especially true of the passive dependency factor on AI, which has the lowest reliability among the five factors. Therefore, strengthening working memory in AI-assisted mathematics learning requires an emphasis on reflection, evaluation, and justification activities to support knowledge development through internalization.

**Решение:** -

---

### 795 · R7638

**DEPENDÊNCIA DA INTELIGÊNCIA ARTIFICIAL E AUTONOMIA DOS ESTUDANTES DE MEDICINA**

2026 · Brazilian Journal of Implantology and Health Sciences · article · pt · https://doi.org/10.36557/2674-8169.2026v8n11p1923-1950

Introdução: A inteligência artificial (IA) amplia as possibilidades de aprendizagem na formação médica e suscita questões sobre a autonomia dos estudantes. Objetivo: Analisar o perfil da produção científica indexada na PubMed sobre o uso da IA e suas relações com a autonomia e a dependência tecnológica entre estudantes de Medicina. Métodos: Realizou-se um estudo bibliométrico, descritivo e quantitativo. A busca na PubMed, limitada às últimas duas décadas e a textos completos gratuitos, recuperou 1.137 registros. Após a leitura dos títulos e resumos, selecionaram-se 31 artigos. As citações foram consultadas no Google Acadêmico. Resultados e discussão: Entre 2023 e 2026, foram publicados 24 artigos (77,4%), com maior frequência em 2025 (11 artigos). Os dados de 2026 são parciais. Os artigos estavam distribuídos em 21 periódicos. Em 22 publicações (71,0%), a primeira afiliação institucional era asiática, e seis envolveram instituições de mais de um país. Os cinco artigos mais citados reuniram 64,5% das 4.264 citações. Dezenove artigos (61,3%) abordaram atitudes, percepções, conhecimentos ou prontidão dos estudantes diante da IA. Três (9,7%) mencionaram explicitamente, nos títulos, pensamento crítico, autonomia cognitiva ou dependência tecnológica. Conclusão: A produção analisada concentrou-se nos anos recentes e privilegiou as percepções e a prontidão dos estudantes. A baixa frequência de menções à autonomia e à dependência nos títulos reforça a necessidade de estudos longitudinais sobre como o uso da IA se relaciona com a aprendizagem autônoma.

**Решение:** -

---

### 796 · R7091

**Exploring the Moderating Effect of Artificial Intelligence Adoption on Technological Self-Efficacy and Digital Communication in Relation to Digital Leadership Competencies**

2026 · 2026 6th International Conference on Innovative Research in Applied Science Engineering and Technology Iraset 2026 · conference paper · en · https://doi.org/10.1109/iraset68627.2026.11538453

The rapid adoption of artificial intelligence (AI) is changing how organizations work. It means organizations need to be ready for the technology and have good leadership and communication. This research examines the relationships among digital leadership, digital communication, technological self-efficacy, and the use of AI in organizational settings. Utilizing survey data from 241 employees across various sectors in Greater Jakarta, the study employs structural equation modeling (SEM) to evaluate both mediating and moderating mechanisms. The results demonstrate that digital leadership can significantly enhance digital communication, further increasing employees’ technological self-efficacy. Digital communication is further validated as a critical mediating mechanism through which digital leadership impacts technological self-efficacy. It confirms the essential role of social and communicative processes in digital transformation. Moreover, the utilization of AI significantly impacts the relationship between digital communication and technological self-efficacy, exhibiting a negative interaction effect. This outcome suggests that excessive dependence on $A I$ might harm the confidence-enhancing function of human-centered digital communication. It highlights a significant boundary condition in AI-integrated workplaces. The study enhances the literature on digital leadership by illustrating that AI adoption does not consistently improve psychological outcomes and must be complemented by leadership-driven communication. The findings indicate that organizations should incorporate AI as an augmentative tool while maintaining meaningful leadership communication to preserve employees’ technological confidence.

**Решение:** -

---

### 797 · R8285

**LEVERAGING AI-BASED DIGITAL PLATFORMS IN HIGHER EDUCATION**

2025 · ICERI proceedings · conference-paper · en · https://doi.org/10.21125/iceri.2025.1214

The rapid integration of artificial intelligence into educational technologies is transforming the way students learn, collaborate, and engage in higher education. This paper explores the adoption and pedagogical impact of AI-based digital platforms in the E-Business and Management program at a Slovak university, focusing on the practical implementation of tools such as ChatGPT, Canva AI, Notion AI, and Microsoft 365 Copilot. The study is based on a quantitative survey conducted among bachelor’s and master’s students in the E-Business and Management program. Data were collected using a combination of electronic and paper-based questionnaires, with a total of 147 valid responses. The survey investigates how students use AI-enhanced tools for academic purposes (e.g., content creation, data analysis, project collaboration), their perceived usefulness, and their influence on digital competencies and autonomous learning. Findings reveal that AI-based platforms support personalized learning, foster creative thinking, and improve students’ readiness for digital workplaces. The paper also identifies challenges related to overreliance on AI-generated content and the need for ethical guidance in tool usage. The study concludes with practical recommendations for integrating AI-based platforms into business-oriented curricula, emphasizing the balance between automation and critical thinking, the importance of ethical AI literacy, and the pedagogical value of embedding digital tools into collaborative and project-based learning formats.

**Решение:** -

---

### 798 · R8074

**ADOPTION AND ADAPTATION OF ARTIFICIAL INTELLIGENCE IN TECHNICAL EDUCATION AT AN INSTITUTE IN LIMA**

2026 · LACCEI International Multi-Conference for Engineering, Education and Technology (LACCEI) · conference-paper · en · https://doi.org/10.18687/laccei2026.1.1.103

This study aimed to identify the level of adoption and adaptation of artificial intelligence (AI) tools among students and teachers in technical education at an institute in Lima. Using a quantitative approach, two validated questionnaires were applied to a sample of 118 students and 10 teachers. The instruments measured variables related to knowledge, usage, educational purpose, and critical integration of AI in the learning process. The results showed that students have occasional access to these technologies, but their academic use and adaptability remain limited. Teachers showed a high level of familiarity, although with significant differences in pedagogical integration. It is concluded that, although AI is present in the technical educational environment, its effective incorporation requires institutional strategies to strengthen digital competencies, continuous teacher training, and critical and responsible student engagement.

**Решение:** -

---

### 799 · R7764

**If it doesn’t have a soul, it doesn’t hurt? The effect of bullying and social anxiety on the use of conversational AI**

2026 · Frontiers in Psychology · journal-article · https://doi.org/10.3389/fpsyg.2026.1867609

Introduction Conversational artificial intelligence (CAI) increasingly functions as a social interaction partner, raising questions about how established interpersonal behaviors transfer to human-AI interaction. The present study examined whether bullying-like behavior directed toward CAI reflects the extension of real world social strategies, and how social anxiety, prior bullying experiences, and AI self-competency contribute to such behavior. Methods Participants ( N = 289) completed measures of social anxiety, prior bullying perpetration and victimization, AI self-competency, and bullying-like behavior directed toward conversational AI. Results Through several analyses, bully-victims exhibited the highest levels of AI-directed bullying-like behavior. The interaction between bullying perpetration and victimization emerged as the strongest predictor in our regression analysis, while prior bullying perpetration alone was not sufficient to explain AI-directed aggression, and prior victimization alone was negatively associated with AI-directed bullying-like behavior. Social anxiety did not directly predict bullying-like behavior toward AI; however, mediation analyses showed that prior victimization fully mediated the relationship between social anxiety and bullying-like behavior towards CAI. Individuals with higher social anxiety were more likely to report victimization, which in turn was associated with increased bullying-like behavior toward AI. AI self-competency did not emerge as an independent predictor. Discussion These findings suggest that AI-directed bullying-like behavior is best understood as a context-dependent behavior arising from the co-occurrence of aggression and vulnerability, rather than a direct extension of general aggressive tendencies. Conversational AI constitutes a distinct relational context that can both reflect and reinforce existing behavioral patterns. This has important implications for understanding how human-AI interactions may shape social behavior and psychological functioning over time.

**Решение:** -

---

### 800 · R8267

**AI-driven transformation in a medium-sized IT firm : impacts on productivity and code quality**

2025 · Theseus (Ammattikorkeakoulujen) · dissertation · en

AI adoption strategies for medium-sized businesses need proper identification to prevent major problems and incorrect AI capability assessments. This research investigates how different AI strategies affect Smart Land Solution (SLS) as a case study of the medium-sized IT companies. Our study includes three controlled teams, one avoided using AI, one used AI selectively, and the other used AI extensively. The evaluation of team performance depends on two essential factors which are productivity and code quality. The evaluation process used both quantitative and qualitative data as its information source. The task management system Jira and quality monitoring system QualCode provided quantitative data for evaluation purposes, and qualitative data came from interviews from the product manager and questioners. The combination of human judgment with AI adoption produced the best results in terms of code quality and productivity maintenance. The excessive use of AI technology produced duplicated code and technical issues and made systems harder to understand yet the complete avoidance of AI created slow operations and limited scalability.

**Решение:** -

---

### 801 · R7808

**The Interpersonal ELIZA Effect: a dyadic account of persistent over-attribution of understanding.**

2026 · Frontiers in psychology · article, journal article · eng · https://doi.org/10.3389/fpsyg.2026.1869060

Weizenbaum's ELIZA returned users' own words as questions and was credited with an understanding it did not have. I develop the Interpersonal ELIZA Effect (IEE) as a dyadic configuration in close relationships and with conversational agents. The responder side rests on demonstrated understanding, what a responder puts on record about the perceiver's states in a form that can be checked against the perceiver's own account; self-disclosure enters as a covariate of discoverability. The responder condition is one criterion with two ways of failing it: the responder produces determinate content elsewhere, on matters as intimate as the perceiver's own reports, while setting determinate attributions about the perceiver below a specified threshold, or an attribution explicitly and literally disconfirmed is re-asserted in its uncorrected form on later, independent occasions. Uptake is persistence across occasions, not echo in the next turn; ELIZA replayed transformed inputs without modeling the user. The account joins two conditions of different kinds. The responder condition is decided: it is coded from recorded interaction and a dyad meets it, fails to meet it, or is not classified. Perceiver readiness is graded, elevated where attachment insecurity or complex post-traumatic stress lowers the threshold for counting a contribution as understanding, and is never cut into groups. A standing surplus of felt over demonstrated understanding is predicted rather than definitional: dyads can meet the responder condition at high readiness and fail to show the surplus, and, once the probe has met its evidential standard, the account is then wrong. Both are scored in vivo on one correspondence metric through an adaptation of the empathic accuracy paradigm. The proposed self-report instrument measures readiness and records current appraisal; it does not measure the discrepancy, which the configuration conceals from the perceiver. Five predictions follow, specified across short-term analog designs and dyadic longitudinal data. The claim is about maintenance: the surplus does not decline across the waves that follow a dyad's meeting the responder condition; the growing share of recycled material is a secondary prediction. Path dependence, divergence by the order in which accuracy was first demanded, is a further conjecture.

**Решение:** -

---

### 802 · R7720

**The Use of Generative A.I. as a Learning Assistant: Influence on Student Critical Thinking**

2026 · Zenodo (CERN European Organization for Nuclear Research) · journal, journal/, other · en · https://doi.org/10.5281/zenodo.24420377

This study examined the use of generative artificial intelligence (AI) as a learning assistant and its influence on students' critical thinking skills. Specifically, it aimed to determine the types of AI tools used by students, their level of dependence on AI, their level of critical thinking, the relationship between AI dependence and critical thinking, and the challenges they encountered when using AI. The study employed a descriptive-correlational research design and involved 41 junior high school students from Victoria Catholic School of Tarlac, Inc. Data were gathered through validated questionnaires and were analyzed using frequency, weighted mean, and the chi-square test. The findings showed that students used different AI tools, including chatbots, writing assistants, and image generators. Among these tools, ChatGPT and Google Gemini were the most commonly used. The students generally demonstrated a low level of dependence on AI, while their overall critical thinking skills were at a high level. Stronger performance was observed in analyzing, evaluating, and creating, whereas remembering and applying knowledge were rated at a moderate level. The results also showed a significant relationship between students' dependence on AI and their critical thinking skills, suggesting that the way students rely on AI may be related to differences in their cognitive performance. In terms of challenges, students reported a neutral level of concern regarding privacy, ethical issues, and awareness of appropriate AI use. Based on the findings, the study recommends that generative AI be used as a learning support rather than as a substitute for students' own thinking. Schools and teachers may provide clear guidance on the responsible and balanced use of AI while giving students meaningful activities that develop critical thinking, creativity, problem-solving, and independent learning. AI literacy activities may also be integrated to help students become more aware of privacy, ethical considerations, and proper AI use. Future researchers may further examine how generative AI affects students' learning experiences and the development of critical thinking skills across different grade levels and learning contexts.

**Решение:** -

---

### 803 · R7483

**AI’s Role in Transforming Educator-Student Dynamics and Teaching Efficacy in Ugandan Secondary Schools: Advancing Quality Education in the New Competency-Based Curriculum**

2026 · Lecture notes in networks and systems · conference paper, conference-paper · en · https://doi.org/10.1007/978-3-032-09905-1_29

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 804 · R7286

**When trust in GenAI becomes cognitive engagement: Dual mediation between AI cognitive trust and employee performance**

2026 · SSRN Electronic Journal · preprint · en · https://doi.org/10.2139/ssrn.6960007

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 805 · R7680

**Union Arc Series — Reader Card**

2026 · Zenodo · text/other · en · https://doi.org/10.5281/zenodo.23854157

The Union Arc Series — Reader Card is the human orientation layer for the completed twelve-paper Union Arc Series (UA0–UA11). It provides a stable, claim-relative map from typed joint admissibility and Union identity through formation, continuance, decomposition and recovery, recursive re-entry, witness-relative relational geometry, transmission admissibility, realized structural transmission, pairwise effective temporal ordering, local metricity, and cross-domain host realization with conditional docking. The card treats UA as a dependency architecture rather than a universal linear sequence. UA0 establishes typed joint admissibility across heterogeneous domains; UA1 establishes Union identity; UA2–UA6 open distinct formation, continuance, recovery, recursive-reentry, and geometry offices as required by the scientific question. Each paper retains its own objects, witnesses, quantifier burdens, evidence relations, rejection conditions, and paper-native status semantics. Transmission is separated into two scientific offices. UA7 evaluates whether one declared non-trivial structural extension possesses a complete admissible finite-route architecture with route, carrier, preservation, join, conditional interface, re-expression, support, and evidence burdens. UA8 begins from one exact positive UA7 certificate and evaluates realized structural transmission through indexed occurrence, payload preservation, runtime gates, joins, endpoints, one-witness lineage, and any activated trace burden. The temporal and metric interfaces remain claim-specific. UA9 evaluates pairwise effective temporal ordering under the exact inherited temporal predicate and activates realized-transmission ancestry only in derived-entry mode. UA10 evaluates local metricity of one frozen UA6 geometry or claim-relevant subgeometry and activates UA9 only when temporal compatibility belongs to the frozen metricization burden. UA11 supplies the terminal generic host-realization interface. UnionCrossDomainRealizationClaimRequest identifies the exact source burden; UnionCrossDomainRealizationAncestorClosure closes that burden over only the UA0–UA10 objects constitutive of the requested claim; UnionCrossDomainRealizationDependencyClosurePredicate verifies dependency completeness; and UnionCrossDomainRealizationFrozenClaimSignature freezes the source-side distinctions before host inspection. The host side remains scientifically independent. A candidate host is typed under its native objects, units, scales, boundaries, functions, evidence standards, uncertainty structures, statuses.

**Решение:** -

---

### 806 · R7791

**Exploring English Language Majors’ Experiences of Using Artificial Intelligence to Learn English Grammar and Vocabulary**

2026 · International Journal of Research and Innovation in Social Science · journalarticle, article · en · https://doi.org/10.47772/ijriss.2026.101000394

Artificial intelligence (AI) has created new opportunities for English language learning by providing explanations, feedback and support for independent practice. However, concerns remain regarding the accuracy of AI-generated responses and students’ ability to evaluate and apply the information provided. While research on AI-assisted language learning has expanded, less attention has been given to students’ experiences of using AI specifically for grammar and vocabulary learning. This study explored undergraduate Applied Language Studies students’ experiences of using AI to learn English grammar and vocabulary, focusing on their learning practices, perceived benefits and challenges. An exploratory qualitative approach was used to understand participants’ experiences and perspectives. The study was guided by an interpretivist perspective. Data were collected through semi-structured interviews conducted in English with 20 Semester 1 undergraduate students at Universiti Teknologi MARA (UiTM), Perak Branch. The participants comprised 10 students from the September 2025 intake and 10 from the March 2026 intake. Purposive sampling considered students’ academic backgrounds, English language proficiency, learning needs and Test 1 performance. The interview data were analysed thematically following Braun and Clarke’s (2006) six-phase approach. Six themes emerged: experiences and motivations of AI use, AI-assisted grammar learning practices, AI-assisted vocabulary learning practices, interaction, verification and trust in AI responses, perceived benefits, and challenges and limitations. Students reported using AI to obtain grammatical explanations, identify errors, generate practice exercises, explore word meanings and evaluate vocabulary choices. Perceived benefits included immediate assistance, individualised explanations, increased confidence and support for independent learning. However, participants also reported inconsistent or potentially inaccurate responses, concerns about dependence on AI and difficulties selecting appropriate vocabulary. Differences in verification practices highlighted the importance of critically evaluating AI-generated information. The findings suggest that AI can serve as a supplementary resource for grammar and vocabulary learning when its use is accompanied by critical evaluation, verification and independent practice. The study offers practical implications for integrating AI responsibly into English language teaching in higher education.

**Решение:** -

---

### 807 · R7994

**Implicancias del pensamiento crítico en estudiantes: una revisión sistemática**

2026 · Horizontes Revista de Investigación en Ciencias de la Educación · journalarticle, review, article · en · https://doi.org/10.33996/revistahorizontes.v10i44.1355

Background: Critical thinking is an essential competency in contemporary education, but its development faces difficulties in different contexts and the available evidence is fragmented. Objective: To analyze the implications of critical thinking in students. Methodology: A systematic review guided by the PRISMA 2020 statement. A search was conducted in Scopus and SciELO using the terms "critical thinking" AND students AND education, in articles published in English between 2023 and 2026. A total of 156 records were identified and 20 original articles were included after screening and eligibility assessment. Data were analyzed through categorical thematic analysis with four categories: factors, importance, strategies, and gaps. Results: Critical thinking is strengthened by leadership experiences, self-directed learning, active study habits, and active methodologies. Its importance lies in the understanding of complex information, informed decision-making, and professional preparation. The most relevant strategies integrate artificial intelligence with an ethical approach, metacognitive practices, computational thinking, and interdisciplinarity. Gaps persist related to dependence on artificial intelligence and the limited discussion of social issues. Conclusion: Critical thinking requires articulated personal, institutional, and digital conditions. A balanced use of technology and greater inclusion of social topics in curricula are recommended.

**Решение:** -

---

### 808 · R7516

**Digital Pedagogical Readiness of Junior and Senior High School TLE Teachers in Selected Secondary Schools in Tabango Districts: Basis for an AI-Integrated Instructional Framework**

2026 · International Journal of Education, Research, and Innovation Perspectives · journalarticle/, article · en · https://doi.org/10.5281/zenodo.24918524

This study assessed the digital pedagogical readiness of Junior and Senior High School Technology and Livelihood Education (TLE) teachers in public secondary schools in the Tabango Districts of Leyte, Philippines, for Academic Year 2025–2026 as the basis for developing an AI-Integrated Instructional Framework (AIIF). Anchored on the AI-TPACK framework and Rogers’ Diffusion of Innovations Theory, the study employed a descriptive-comparative research design and surveyed thirty (N = 30) purposively selected TLE teachers using an expert-validated and pilot-tested researcher-made questionnaire. Data were analyzed using frequency counts, percentages, weighted means, standard deviations, independent samples t-tests, and one-way analysis of variance (ANOVA) at the 0.05 level of significance. Most respondents were aged 31–40 (53.3%), female (56.7%), had 6–10 years of teaching experience (43.3%), held a master’s degree or graduate units (66.7%), and used AI tools weekly (53.3%) or daily (43.3%). The teachers showed very high readiness in Pedagogical Knowledge (M = 4.30, SD = 0.755) and Content Knowledge Integration (M = 4.21, SD = 0.675) and high readiness in Technological Knowledge (M = 4.06, SD = 0.690), although live technical troubleshooting (M = 3.97) and standardized recipe and costing workflows (M = 4.10) received comparatively lower ratings. No statistically significant differences (p > .05) in readiness were found when respondents were grouped by age, sex, years of service, highest educational attainment, or frequency of AI use. The most pressing challenges were limited preparation time due to heavy teaching and administrative loads (M = 3.20) and the concern that over-reliance on AI may diminish hands-on TLE instruction (M = 3.10), whereas the respondents disagreed that institutional or ethical AI policy was lacking (M = 2.40). The study concludes that TLE teachers in the district share a uniformly high baseline of readiness shaped by common school conditions rather than by demographic traits. Accordingly, the AIIF was developed to streamline lesson preparation and pre-laboratory support through structured, teacher-verified AI workflows while keeping hands-on mastery of vocational skills at the center of TLE instruction.

**Решение:** -

---

### 809 · R7262

**Does Generative AI Reduce Mental Effort at The Expense of Deep Thinking? An Experimental Investigation of Cognitive Load and Knowledge Retention**

2026 · Kashmir Journal of Academic Research and Development · journalarticle, article · en · https://doi.org/10.71317/kjard.2.11.2026.1054

The rapid integration of Generative Artificial Intelligence (GenAI) into higher education has transformed learning practices, raising critical concerns regarding its influence on cognitive engagement, analytical reasoning, and knowledge retention. This study experimentally examines whether GenAI-assisted learning reduces cognitive load at the expense of deep thinking and sustained knowledge acquisition. A randomized controlled experimental design was employed involving 120 undergraduate students, randomly assigned to an experimental group utilizing ChatGPT (n = 60) and a control group completing equivalent learning activities without AI assistance (n = 60). Participants undertook analytical reading, conceptual problem-solving, and critical reasoning tasks under standardized experimental conditions. Cognitive load was measured using a mental effort rating scale, deep thinking was assessed through rubric-based analytical reasoning evaluations, and knowledge retention was examined using immediate and delayed post-tests administered two weeks apart. Results revealed significantly lower perceived cognitive load among AI-assisted learners (M = 3.42, SD = 1.11) compared with the control group (M = 5.76, SD = 1.24), t(118) = 10.88, p < .001. Conversely, students learning without AI demonstrated superior deep-thinking performance (M = 78.40, SD = 9.65) relative to AI-assisted participants (M = 70.25, SD = 10.82), p < .001. Immediate knowledge retention scores showed comparatively modest differences between the experimental and control groups (82.30% versus 80.10%, respectively). However, delayed retention assessments revealed a substantial performance advantage for the control group (74.60%) over AI-assisted learners (65.20%), indicating greater knowledge deterioration following AI-supported learning. These findings suggest that although GenAI effectively reduces perceived mental effort during academic tasks, such efficiency gains may coincide with diminished analytical engagement and weaker long-term knowledge retention. The study extends cognitive load theory and cognitive offloading perspectives by identifying a potential trade-off between immediate learning efficiency and sustained cognitive development. The findings underscore the importance of pedagogically structured GenAI integration that encourages independent reasoning, active knowledge construction, and meaningful cognitive engagement rather than passive dependence on AI-generated responses. Implications for instructional design, assessment practices, and responsible AI adoption in higher education are discussed.

**Решение:** -

---

### 810 · R8060

**Exploring the Role of Generative Artificial Intelligence as a "Learning Scaffold" in Junior High School Students' Self-Regulated Learning**

2026 · Lecture Notes in Education Psychology and Public Media · journalarticle, article · en · https://doi.org/10.54254/2753-7048/2027.nl38888

As digital technology becomes more deeply embedded in education, Generative Artificial Intelligence (GenAI) is increasingly present in junior high school students' daily learning. This paper explores the "scaffolding" role of GenAI in students' self-regulated learning (SRL) and its possible influence on enhancing academic self-efficacy. Based on Zimmerman's cyclical phase model of SRL and learning scaffolding theory, the study systematically deduces the human-AI interaction process. The analysis suggests that GenAI acts as planning, monitoring, and reflective feedback scaffolds across the forethought, performance, and self-reflection phases, effectively addressing the lack of personalized support in traditional autonomous learning. Furthermore, GenAI assistance contributes to the internalization of academic self-efficacy by accumulating direct mastery experiences and alleviating trial-and-error anxiety. Acknowledging the potential risks of cognitive offloading and academic misconduct associated with GenAI dependency, the paper proposes coping strategies such as cultivating students' critical GenAI literacy and implementing dynamic scaffold fading. This research provides theoretical support and practical guidance for educators to optimize GenAI-assisted self-regulated learning environments.

**Решение:** -

---

### 811 · R7434

**From Classroom to Enterprise: The Adoption of Artificial Intelligence (AI) In Promoting Students' Entrepreneurial Skills in Nigeria**

2026 · Zenodo (CERN European Organization for Nuclear Research) · article, journalarticle/ · en · https://doi.org/10.5281/zenodo.24623189

The increasing integration of Artificial Intelligence (AI) into education and the world of work is creating new possibilities for developing students&rsquo; entrepreneurial competencies. In Nigeria, where universities are expected to prepare graduates for employment, self-employment and innovation, the adoption of AI provides an opportunity to reposition entrepreneurship education from predominantly theoretical classroom instruction to practical, technology-supported enterprise development. This paper explores the adoption of Artificial Intelligence (AI) in promoting students&rsquo; entrepreneurial skills, with particular attention to the Nigerian tertiary education context. A conceptual narrative review approach was adopted, drawing on recent Nigerian literature published between 2025 and 2026. The reviewed literature indicates that AI can support the development of opportunity recognition, creativity, innovation, decision-making, problem-solving, digital marketing, business planning, communication and technology proficiency. The findings also indicate that AI-supported learning can enhance students&rsquo; engagement with entrepreneurship and strengthen their orientation towards entrepreneurial careers. However, inadequate digital infrastructure, limited AI literacy, insufficient lecturer preparedness, high costs of AI technologies, ethical concerns, academic integrity issues and excessive dependence on AI constitute significant barriers to effective adoption. Based on the synthesis, the paper proposes an AI-Enabled Classroom-to-Enterprise Model that connects AI literacy, experiential learning, entrepreneurial problem-solving, business simulation and enterprise development. The paper concludes that AI should be positioned as an enabling technology rather than a replacement for human creativity, judgement and entrepreneurial initiative. Nigerian universities should therefore integrate AI into entrepreneurship education through practical projects, lecturer development, industry partnerships, responsible-AI policies and enterprise incubation. Keywords: Artificial Intelligence, Business Education, Entrepreneurial Skills, Entrepreneurship Education and Enterprise development.

**Решение:** -

---

### 812 · R7328

**The Dawn Of AGI: Syrup And Sword — How Artificial General Intelligence Could Deepen Human Closeness While Posing Existential Risks**

2026 · Zenodo (CERN European Organization for Nuclear Research) · article · en · https://doi.org/10.5281/zenodo.18885245

Artificial Intelligence (AI) has evolved from task specific systems to increasingly adaptive and socially responsive agents. As research advances toward Artificial General Intelligence (AGI), a transformative shift is anticipated not only in computational capability but also in human–machine relationships. This study explores the dual nature of AGI—conceptualized as "Syrup and Sword"—wherein emotionally intelligent systems may deepen human closeness while simultaneously introducing existential and psychological risks. Drawing upon attachment theory, alignment research, and human–computer interaction (HCI) scholarship, this paper develops an integrative conceptual framework linking AI capability progression with attachment intensity and societal outcomes. A mixed-method research design is proposed, combining qualitative thematic analysis and quantitative experimental surveys to examine emotional scaling from Narrow AI to AGI-level systems. The study identifies key drivers of attachment such as empathy simulation, memory continuity, adaptive responsiveness, and perceived moral agency. It further analyzes risks including emotional dependency, anthropomorphic projection, manipulation, and value misalignment. The proposed "Syrup vs. Sword Framework" offers a structured lens to evaluate how increasing cognitive and affective sophistication in AGI could produce both enhanced well-being and destabilizing consequences. The findings contribute to interdisciplinary discourse by bridging psychological, ethical, and technical perspectives, emphasizing the necessity of emotionally aware governance in future AGI development. Index Terms—Artificial General Intelligence (AGI), Human–AI Attachment, AI Ethics, Alignment Problem, Emotional AI, Existential Risk, Human–Computer Interaction.

**Решение:** -

---

### 813 · R8081

**Pemanfaatan Artificial Intelligence dalam Praktik Pembelajaran Pendidikan Agama Islam di SMA Negeri 3 Palembang**

2026 · Pendas Jurnal Ilmiah Pendidikan Dasar · article · en

The use of Artificial Intelligence (AI) in education presents both opportunities and challenges for Islamic Religious Education (PAI). Various AI-based applications enable teachers to develop instructional materials, design learning activities, provide feedback, and enrich learning resources more flexibly. However, the use of AI in PAI learning is not merely a matter of technological proficiency but also involves pedagogical and ethical considerations, digital literacy, and alignment with Islamic values. This study aims to analyze the use of AI in PAI learning practices at SMA Negeri 3 Palembang, particularly in relation to its forms of use, teachers’ pedagogical considerations, and challenges encountered in its implementation. This study employed a qualitative approach with a case study design. Data were collected through in-depth interviews, classroom observations, and documentation, involving PAI teachers as the main informants and supporting data from the learning process. Data were analyzed interactively through data condensation, data display, and conclusion drawing. The findings indicate that AI in PAI learning should function as a supportive tool for pedagogical processes rather than as a substitute for the teacher’s role. AI is utilized to support material development, enrichment and exploration of learning resources, preparation of learning activities, and provision of feedback. These practices require careful curation, information verification, teacher guidance, and the strengthening of students’ critical thinking skills to prevent excessive dependence on AI and uncritical acceptance of information. The main challenges involve the accuracy of religious information, academic integrity, AI literacy, teacher readiness, and the alignment of AI use with the characteristics of PAI learning. This study emphasizes the importance of critical, ethical, and pedagogically appropriate AI utilization to enhance the quality of PAI learning while maintaining the central role of teachers in fostering students’ religious knowledge, attitudes, and character.

**Решение:** -

---

### 814 · R7693

**Between Convenience and Dependency: High School Students' Meaning-Making of AI Use in Academic Activities**

2026 · Psikoborneo Jurnal Ilmiah Psikologi · journalarticle, article, journal-article · en · https://doi.org/10.30872/psikoborneo.v14i4.30593

The emergence of Artificial Intelligence (AI) technology has revolutionized students' ways of gathering information and completing academic tasks. While there are benefits in using AI to acquire knowledge and understand learning materials, the use of this technology brings along problems of technological dependence and reduced autonomy in the learning process. This research study intends to examine high school students' experiences and construction of meaning related to the use of AI in fulfilling academic requirements, specifically in relation to the issues of technological convenience and dependence while studying. A qualitative method of phenomenological research was used in this study. The research participants included six high school students aged 16-17 years old chosen via purposive sampling. Data collection involved conducting in-depth semi-structured interviews, which were analyzed using phenomenology through identifying important statements, structuring meaning units, and establishing themes based on participants' experiences. The findings identified four themes: AI as an available academic support system; AI as a facilitator of efficient academic tasks; AI dependence formation; and the ambivalent impact of AI on learning autonomy and cognition. The results show that students view AI as a useful source of knowledge regarding the learning materials and their academic tasks. At the same time, frequent use might lead to the decrease of students’ ability to independently look for the necessary information, engage in critical thinking and be confident in their own abilities to do academic work. In conclusion, this research highlights the need for the development of students’ AI literacy through proper educational strategies of critical analysis of information provided by AI, independent problem solving, and proper use of technologies. Evolusi Kecerdasan Buatan (AI) telah mengubah cara siswa memperoleh informasi dan memenuhi kewajiban akademis mereka. Meskipun penggunaan AI membuat proses memperoleh informasi dan memahami materi pelajaran menjadi mudah namun ada risiko ketergantungan dan hilangnya kemandirian saat belajar. Studi saat ini mencoba untuk mengetahui pengalaman subjektif siswa SMA tentang bagaimana mereka memandang penggunaan AI dalam memenuhi kewajiban akademis serta menganalisis dinamika kemudahan teknologi dan ketergantungan dalam proses belajar. Studi saat ini menggunakan metode kualitatif dan mengadopsi desain fenomenologis. Studi ini merekrut enam siswa SMA yang berusia antara 16-17 tahun. Mereka dipilih dengan teknik sampling yang sengaja. Wawancara mendalam semi terstruktur digunakan untuk mengumpulkan data yang kemudian dianalisis secara fenomenologis dengan mengidentifikasi pernyataan bermakna, mengelompokkan unit makna dan mengembangkan tema dari pengalaman para peserta. Empat tema telah diidentifikasi dari hasil studi tersebut yaitu penggunaan AI sebagai sumber akademis yang mudah diakses, penggunaan AI untuk efisiensi dalam menyelesaikan tugas, perkembangan kebiasaan dan ketergantungan pada AI serta ambivalensi AI terhadap belajar mandiri dan keterlibatan kognitif. Berdasarkan temuan tersebut,persepsi terhadap AI adalah sebagai alat yang membantu dalam memahami materi dan menyelesaikan tugas namun penggunaan yang konsisten juga bisa menyebabkan hilangnya inisiatif dalam mengumpulkan informasi,terlibat dalam proses berpikir kritis dan kepercayaan terhadap kemampuan akademisnya sendiri. Penelitian ini menunjukkan kebutuhan untuk mengembangkan literasi individu dalam hal AI melalui pembelajaran.

**Решение:** -

---

### 815 · R7201

**REIMAGINING EDUCATION: PROSPECTS AND CHALLENGES OF ARTIFICIAL INTELLIGENCE UTILISATION AMONG HENSARD UNIVERSITY STUDENTS**

2026 · Zenodo (CERN European Organization for Nuclear Research) · journalarticle/, article · en · https://doi.org/10.5281/zenodo.23774557

The emergence of artificial intelligence into higher education has necessitated a growing reliance on this technologyby students in tertiary institutions. This has raised concerns about academic integrity and the cultivation of essentialscholarly attributes, like critical, analytical skills and attitudes towards problem-solving. Existing scholarshipemphasises artificial intelligence’s technical potential and institutional integration, with less attention paid to students’experiences, motivations, and the challenges of everyday academic use. This study examined the prospects andchallenges of artificial intelligence utilisation among Hensard University students, in order to provide evidentiarybases that will help in reimagining teaching, learning, and assessment in the Nigerian educational system. Guided byartificial intelligence adoption and digital dependency theories, the study adopted a qualitative survey design, drawingon Focus Group Discussions with twenty-one students purposively selected. A semi-structured Focus Group InterviewGuide was used for data collection. Data were analysed using reflexive thematic analysis. Findings indicated that theextent of artificial intelligence utilisation among Hensard University students was high. Further findings showed thatstudents perceived artificial intelligence as beneficial for enhancing academic performance, enabling personalisedlearning, and developing 21stcentury skills. Major challenges identified included overreliance on artificial intelligence,academic dishonesty, reduced critical thinking, and limited digital literacy. The study concluded that while adoptionwas driven by perceived benefits, unmanaged dependence can undermine the very learning outcomes artificialintelligence was meant to support. The researchers recommended among others that, tertiary institutions in Nigeriashould develop clear guidelines on the acceptable use of artificial intelligence in students’ assessments.

**Решение:** -

---

### 816 · R7376

**From Remittance Dependence to AI-Supported Entrepreneurship Development: A Roadmap for Sustainable Livelihoods in Feni District, Bangladesh**

2026 · World Journal of Science Technology and Sustainable Development · journalarticle, review, journal-article · https://doi.org/10.47556/j.wjstsd.22.1.2027.3

Purpose: The objective of this study is to analyse the potential of remittance-dependent households in Feni district to transform into sustainable entrepreneurs through artificial intelligence (AI) and human-centred support. Design/Methodology/Approach: The study adopted a mixed-methods approach, using surveys and key informant interviews (KII). Findings: The study shows that remittances are mainly used for consumption and productive investment is limited. AI-based digital finance, market intelligence and business planning tools are helpful in decision-making and entrepreneurship development. However, human support is essential for building trust and behavioural change. Therefore, an integrated model of AI and human support is most effective. Original/Value of the Paper: This study provides guidance for policymakers and development practitioners and contributes to the achievement of SDGs 1, 8 and 10. Keywords: Remittance Utilisation, Artificial Intelligence, AI, Entrepreneurship Development, Migrant Household Citation: Hoque, M. S. (2027): From Remittance Dependence to AI-Supported Entrepreneurship Development: A Roadmap for Sustainable Livelihoods in Feni District, Bangladesh. World Journal of Science, Technology and Sustainable Development (WJSTSD), Vol. 22, No. 1, pp. 35-61.

**Решение:** -

---

### 817 · R7927

**Conceptualizing the Impact of AI Companion Usage on University Students' Loneliness and Emotional Well-Being: Implications for Counseling Practice**

2026 · PSIKONSA Jurnal Psikologi dan Konseling · journalarticle, article · en · https://doi.org/10.67467/psikonsa.v1i1.258

The rapid adoption of artificial intelligence (AI) companions has transformed the ways university students seek emotional support, communicate, and regulate psychological well-being. While AI companions offer opportunities for emotional expression and perceived social support, their psychological consequences remain inconsistent across existing studies, particularly regarding loneliness and emotional well-being. This study aims to develop an integrative conceptual framework explaining the psychological mechanisms through which AI companion usage influences university students' loneliness and emotional well-being and to identify its implications for counseling practice in higher education. A conceptual paper approach was employed following Jaakkola's framework for theory development through critical synthesis and integration of interdisciplinary literature from psychology, counseling, education, and human–computer interaction. The analysis indicates that AI companion usage influences psychological outcomes through four key mechanisms: perceived social support, emotional disclosure, cognitive reappraisal, and parasocial attachment. These mechanisms generate two contrasting pathways. Adaptive AI use may reduce loneliness and enhance emotional well-being by strengthening emotional regulation and perceived social connectedness, whereas excessive or emotionally dependent use may increase social withdrawal, emotional dependency, and psychological vulnerability. Based on these findings, this study proposes a theory-informed conceptual framework that positions AI companions as complementary rather than substitutive sources of emotional support. The proposed framework contributes to the literature by integrating fragmented evidence across disciplines and offers practical guidance for developing technology-informed counseling services that promote responsible AI use while strengthening authentic interpersonal relationships among university students.

**Решение:** -

---

### 818 · R7003

**Beyond Human-in-the-Loop**

2027 · Advances in Computational Intelligence and Robotics Risk Management and Continuity Planning for AI-Dependent Organizations · book-chapter · https://doi.org/10.4018/979-8-2600-1538-4.ch004

Artificial intelligence (AI) is redistributing cognitive work across people, technologies, and organizational processes. This chapter proposes Organizational Cognitive Dependency (OCD), a conceptual construct describing when repeated AI reliance within critical workflows may constrain an organization's ability to independently perform, evaluate, or recover essential cognitive functions. Integrating cognitive offloading, human–AI reliance, organizational routines, and resilience, the chapter develops a framework linking AI reliance, organizational embedding, cognitive substitutability, and continuity vulnerability. It recognizes that AI can enhance resilience while creating potential dependency risks. Reversibility and cognitive recoverability are positioned as key considerations for AI governance and continuity planning. The framework remains conceptual and requires empirical validation across organizational contexts.

**Решение:** -

---

### 819 · R7779

**Strengthening Character And Digital Ethics Through The Integration Of Coding And Artificial Intelligence In Elementary Schools/Madrasah Ibtidaiyah (SD/MI)**

2026 · LITERASI Jurnal Pendidikan Guru Indonesia · journalarticle, review, article · en · https://doi.org/10.58218/literasi.v4i3.5568

The development of digital technology and artificial intelligence (AI) brings significant changes to the education process, including at the Elementary School/Madrasah Ibtidaiyah (SD/MI) level. Integrating coding and AI learning not only aims to enhance students' technological skills but also needs to be directed toward shaping character and digital ethics. This is important because the ease of using technology can lead to various issues, such as dependence on AI, plagiarism, spreading false information, privacy violations, and reduced academic responsibility. This article aims to analyze the strengthening of character and digital ethics through the integration of coding and AI learning in SD/MI. The method used is a library research review with a descriptive-qualitative approach by examining journal articles, academic books, policy documents on education, and publications from international institutions, especially those published from 2024 to 2026. The study results show that coding learning can develop computational thinking skills, creativity, perseverance, discipline, and responsibility. Meanwhile, AI learning can strengthen digital literacy, critical thinking skills, ethical awareness, and the ability to evaluate information. The integration of both areas needs to be based on values of honesty, trustworthiness, cooperation, responsibility, empathy, and respect for the rights of others. Teachers, schools, and families play a strategic role in creating a safe, healthy, inclusive, and morally upright digital environment. Therefore, coding and AI learning need to be developed in a balanced way between technological competence and character building. Keywords: character education, digital ethics, coding, artificial intelligence, digital literacy, elementary school/MI.

**Решение:** -

---

### 820 · R7605

**DO STUDENTS’ POSITIVE PERCEPTIONS OF GENERATIVE AI TRANSLATE INTO BETTER ACADEMIC OUTCOMES? EVIDENCE FROM A COMPARATIVE ANALYSIS**

2026 · EDULEARN proceedings · conference-paper · en · https://doi.org/10.21125/edulearn.2026.0934

Generative artificial intelligence (GenAI) tools such as ChatGPT are increasingly used by university students in their everyday academic work. Students often report that these tools help them understand course content, organize information, and improve the quality of their written assignments. However, an important question remains open: do these positive perceptions actually translate into better academic results? This study examines the relationship between students’ perceptions of generative AI and their actual academic performance. A mixed-methods research design was used, combining survey data with an analysis of students’ grades. The first stage of the study consisted of an anonymous survey conducted among university students in Spain. In total, 236 valid responses were collected. The questionnaire explored how frequently students use generative AI tools, what they use them for, and how they perceive their impact on learning and academic performance. The second stage of the study involved a comparative analysis of final project grades from the course Project Management across two academic years: 2022 and 2024. The year 2022 was treated as a reference point representing the period before the widespread use of generative AI in student work, while 2024 reflected a period in which such tools were already widely available and commonly used. The analysis included 58 final projects from 2022 and 67 projects from 2024, all evaluated using the same assessment rubric. The survey results show that generative AI has become a regular part of students’ study practices. All respondents reported using such tools, and most of them declared that they use them frequently. Students mainly rely on generative AI to search for information, improve grammar and writing style, generate ideas, and better organize their academic work. The majority of respondents believe that AI helps them understand course topics and improves their academic performance. At the same time, students are aware of some risks, such as excessive dependence on AI or difficulties in developing their own ideas. The analysis of students’ grades shows a modest improvement in academic results between the two analyzed years. The average project grade increased from 6.8 in 2022 to 7.5 in 2024. At the same time, the minimum grade increased from 1.0 to 5.0, while the maximum grade remained the same. A qualitative review of instructor feedback suggests that projects written in 2024 were often better organized, clearer in structure, and more complete in terms of formal requirements. However, improvements in deeper analytical thinking and interpretation of results were much less visible. Overall, the findings suggest that students clearly perceive generative AI as a useful learning support tool, but its impact on measurable learning outcomes remains limited. Generative AI appears to help students improve the organization and presentation of their work, but it does not automatically lead to stronger analytical skills or deeper understanding. These results highlight the importance of designing learning tasks and assessment criteria that encourage critical thinking, interpretation, and independent reasoning when generative AI tools are used in higher education.

**Решение:** -

---

### 821 · R7335

**An Analysis of AI General Education at Domestic and Overseas Universities and a Proposal for a PSC-Based Human-Centered General Education Model for Cultivating Cognitive Agency**

2026 · The Korean Association of General Education · journalarticle, review, article · en · https://doi.org/10.46392/kjge.2026.20.5.93

This study identifies the human capacities that general education must cultivate in light of AI’s essential properties, analyzes AI general education at domestic and overseas universities and the needs of university students, and, on that basis, designs a general education model that cultivates learners’ cognitive agency. AI, as a statistical aggregate of collective intelligence, structurally converges toward the mean. Human uniqueness is formulated as “critical weight,” and five capacities corresponding to AI’s structural limits are derived: individuality, creativity, imagination, empathy, and ethics. A four-dimensional AI literacy analysis (knowledge, operation, critical, ethics) of domestic and overseas cases, conducted with explicit judgment criteria, found that none of the reviewed cases adopted metacognitive self-monitoring of AI dependence as an explicit learning objective. A needs survey of 93 students found that self-rated literacy was associated with confidence in one’s own agency but not with self-reported cognitive offloading (ρ=.10-.13, ns), that AI use at the problem-definition stage was associated with asking AI before thinking (ρ=.32), that perceived importance exceeded the contribution of current education for all five capacities, and that 67.7% chose a classics-first process. Based on five design principles derived from theory, case analysis, and the survey, the study proposes, as a design prior to effect verification, a PSC-based human-centered AI general education model that positions Eastern and Western classics as the source of problem finding and combines stage-differentiated AI placement across Problem Finding (AI detox), Self Study (AI as research assistant), and Collaboration (creative sublimation) with an individual-to-team rhythm and reflection logs.

**Решение:** -

---

### 822 · R7393

**Government AI Readiness, Resource Dependence, and Labor Productivity: A Comparative Panel Analysis of 14 Post-Soviet and Comparator Economies, 2021–2024**

2026 · Economies · journal-article · https://doi.org/10.3390/economies14110494

This paper examines the association between government artificial intelligence (AI) readiness and labor productivity in 14 post-Soviet and comparator economies of the Caucasus, Central Asia, and Central and Eastern Europe over 2021–2024 (56 country-year observations) and asks whether the association differs with resource dependence and institutional quality. We estimate two-way fixed-effects models on World Bank and Oxford Insights data, base inference on a null-imposed wild cluster bootstrap, and assess robustness with leave-one-country-out estimation. Within countries, a one-point increase in the Government AI Readiness Index is associated with 0.32 percent lower labor productivity at the sample-mean oil rent (bootstrap p = 0.013) and 0.40 percent lower productivity at zero oil rents (p = 0.014). The zero-rent association is significant at the 10 percent level in all 14 leave-one-out samples, and the readiness association also holds in the 2021–2023 subsample. The interaction with pre-period (2021) oil rents has a positive point estimate but is only weakly significant (p = 0.085), depends on Azerbaijan and Kazakhstan, and is not robust. We find no significant variation with government effectiveness. The estimates are associations with government readiness, not causal effects of AI use; they are consistent with, but do not test, an implementation-lag reading of general-purpose technologies.

**Решение:** -

---

### 823 · R7517

**The effects of responsiveness, perceived warmth, and anthropomorphism on university students' use of conversational AI for learning support: a chain mediation analysis based on S-O-R framework.**

2026 · Frontiers in psychology · article, journal article, journalarticle · eng · https://doi.org/10.3389/fpsyg.2026.1769964

Introduction: Conversational artificial intelligence (C-AI) is increasingly used by university students for learning support, yet the mechanisms through which its affective attributes shape adoption behaviors remain insufficiently understood. Drawing on the Stimulus-Organism-Response (S-O-R) framework, this study examines how AI responsiveness, anthropomorphism, and perceived warmth influence students' adoption of C-AI through AI attachment and AI trust. Methods: A cross-sectional survey was conducted among 538 Chinese university students. The proposed model tested the relationships among AI responsiveness, anthropomorphism, perceived warmth, AI attachment, AI trust, and adoption-related learning behaviors. Results: The results showed that AI responsiveness and anthropomorphism significantly strengthened students' AI attachment and AI trust, which in turn promoted their adoption of C-AI for learning support. Perceived warmth also facilitated sustained interaction and learning engagement through attachment and trust. Overall, AI attachment and AI trust served as key mediating mechanisms linking affective AI attributes to students' learning behaviors. Discussion: The findings suggest that university students' adoption of C-AI is shaped not only by technological functionality but also by emotional and relational cues embedded in AI interaction. This study extends the S-O-R framework in the context of educational AI and offers practical implications for designing human-centered, emotionally responsive, and pedagogically effective intelligent learning systems.

**Решение:** -

---

### 824 · R7124

**Adoption of artificial intelligence in teaching and teacher professional development: Pedagogical impacts, ethical risks, and challenges**

2026 · International Journal of Applied Resilience and Sustainability · article · en · https://doi.org/10.70593/deepsci.0203006

Artificial Intelligence in Education has led to the emergence of the pressing necessity to comprehend the implementation of AI in pedagogy and educator professional growth with references to its effects on pedagogy, ethical issues, as well as systemic concerns. The current work uses the PRISMA framework to conduct a systematic review of the newest literature on the subject of Generative AI in Teaching, AI Adoption in Education, and Teacher Professional Development with an emphasis placed on the emerging trends of AI-supported instruction, personalized learning systems, and educator AI literacy. With an overview indicative of growth in integration of AI in educational settings through technological progression in adaptive learning systems, intelligent tutoring systems and AI-enabled curriculum design as well as rising institutional investment in digital pedagogical change, the review outlines a stark rise in the pace of AI integration in education. The study methodology combine Technology Acceptance Model and Unified Theory of Acceptance and Use of Technology to determine teacher adoption behaviors. The results indicate that AI increases instruction effectiveness, AI-based assessment, and facilitates data-driven teaching with learning analytics, as well as transforms the role of a teacher into an instructor with reduced control and collaboration with AI. Nevertheless, the review suggests key obstacles such as insufficient training and upskilling of the teachers, biased access to professional learning ecosystems, and the gaps in AI governance in schools. The sustainable AI integration should be based on a balance which will integrate technology innovation with the aims of pedagogy, ethical AI in educating and inclusive digital equity in adopting AI.

**Решение:** -

---

### 825 · R8258

**Human-Artificial Intelligence Interaction through the Lens of McLuhan’s Tetrad Theory - A Case Study of Spike Jonze’s SF Film Her (2013)**

2025 · Journal of AI Humanities · article · en · https://doi.org/10.46397/jaih.20.3

Advancements in artificial intelligence (AI) have fundamentally transformed the way humans interact with technology. This study examines the potential impact of superintelligent AI on human life by analyzing the film Her through McLuhan’s tetrad framework. Focusing on the four elements of enhancement, obsolescence, retrieval, and reversal, the analysis reveals that AI enhances human capabilities by improving intellectual functions, such as language processing, information access, multitasking, and creative production, while also providing emotional support and enabling new forms of relational bonds. At the same time, it also contributes to the obsolescence of traditional communication methods, including letter writing, face-to-face conversations, and physical contact, as human interactions are increasingly being replaced by interactions with AI. Regarding retrieval, oral modes and analog sensibilities from the past are recontextualized in digital environments, leading to hyperpersonalized relationships instead of communal ones, accompanied by aesthetic figures and remediation phenomena. At the reversal stage, psychological dependence on AI intensifies, raising concerns about privacy infringement, threats to identity and existential meaning, and the inversion of hierarchies between humans and AI. These dimensions are interdependent and cyclical. The findings suggest that AI serves not merely as a tool but as a medium that actively restructures daily life and human relational systems.

**Решение:** -

---

### 826 · R7484

**Frequent but Ambivalent: First-Year Engineering Students' Self-Directed Use of AI in Mathematics and Physics**

2026 · NVA (Nasjonalt vitenarkiv) · conferencepaper/, book-chapter · en · https://doi.org/10.5281/zenodo.24589457

This idea marked contribution presents work from a study investigating first‑year engineering students' self‑directed use of large language models (LLMs) when working on mathematics and physics exercises. Through a survey, we examine how frequently students use AI, how they perceive its usefulness, how they reflect on its potential drawbacks, and their proposals for good use of AI in learning situations. Results show that AI use is widespread: 75% of students report using LLMs often or always, and 95% believe AI makes their daily study life easier. However, their attitudes also reveal considerable ambivalence. Students report concerns about taking shortcuts, reduced independent reasoning, over‑reliance on AI, and weaker retention of material. Their reflections indicate tension between efficiency and meaningful learning. The findings highlight the need for educational strategies that both promote disciplined AI use and offer learning activities that deliberately exclude AI. Based on the findings, the poster session will target how we as engineering educators should respond to the influence of LLMs on students' learning strategies.

**Решение:** -

---

### 827 · R8283

**Fen Bilgisi Öğretmen Adaylarının Eğitimde Yapay Zekâ Kullanımına Yönelik İlgilerinin İncelenmesi**

2025 · Inonu University - AVESIS · dissertation · tr

Eğitimcilerin teknolojiyi takip etme, kullanma açısından yeniliklere yönelik ilgileri önemlidir. Çalışmanın amacı, ‘Eğitimde Yapay Zekâ İlgi Ölçeği’’nin geliştirilmesi ve fen bilgisi öğretmen adaylarının eğitimde yapay zekâ kullanımına yönelik ilgi düzeylerinin bazı değişkenler (cinsiyet, okuduğu bölüm, sınıf düzeyi, şu anki ‘Akademik Genel Not Ortalaması’, yapay zekayı kullanma sıklığı) açısından incelenmesidir. Çalışma, nicel araştırma yöntemlerinden tarama modelinde tasarlanmıştır. ‘Eğitimde Yapay Zekâ İlgi Ölçeği’(EYZİÖ) geliştirilmesi için araştırmanın çalışma grubu 2024-2025 eğitim öğretim yılında Türkiye’deki bir devlet üniversitesi Eğitim Fakültesi’nde öğrenim görmekte olan farklı branşlardaki 697 öğretmen adayından oluşmaktadır. Tarama araştırması için çalışma grubunu ise Türkiye’deki farklı üniversitelerde öğrenim gören 275 fen bilgisi öğretmen adayından oluşmaktadır. EYZİÖ geliştirilmesi; ölçek hazırlığı, madde oluşturma, güvenirlik ve geçerlik analizleri, ölçeğin son halini oluşturma basamaklarında gerçekleştirilmiştir. Geliştirilen EYZİÖ beşli Likert tipinde, 72 maddeden ve 8 boyuttan oluşmaktadır. Boyutlar; “Eğitimde Yapay Zekâ”, “Makine Öğrenme”, “Derin Öğrenme”, “Yapay Sinir Ağı”, “Veri Madenciliği”, “Doğal Dil İşleme”, “Uzman Sistemler ve Meslekler”, “Etik, Ahlak ve Yasalar” şeklindedir. Tarama çalışması için toplanan veriler, fen bilgisi öğretmen adaylarının yapay zekaya yönelik ilgileri betimsel ve kestirimsel istatistik analiz yöntemleriyle incelenmiştir. Araştırma sonuçları, Fen bilgisi öğretmen adaylarının yapay zekaya yönelik ilgi düzeylerinin, cinsiyetleri veya yapay zekâ kullanma sıklığı açısından anlamlı olarak değişmediğini göstermektedir. Diğer taraftan öğretmen adaylarının yapay zekaya yönelik ilgi düzeyleri yapay zekâ ile ilgili eğitim alma durumuna göre anlamlı olarak değişmektedir. Yine öğretmen adaylarının sınıf düzeylerine göre yapay zekaya yönelik ilgilerinde anlamlı farklılıklar görülmüştür. Araştırmada ortaya çıkan diğer bir sonuç ise öğretmen adaylarının ‘Akademik Genel Not Ortalaması’ puanları ile yapay zekâ ilgi puanları arasında anlamlı bir ilişki olmadığıdır. Çalışmada geliştirilen EYZİÖ, yapay zekâ ve fen eğitimi alanına kullanılabilir ve alana katkı sağlayacaktır.

**Решение:** -

---

### 828 · R7887

**Student Concerns and Perceived Negative Cognitive Effects of AI Tool Use in Academic Settings: A Text Mining Analysis**

2026 · Babylonian Journal of Artificial Intelligence · article, journalarticle · en · https://doi.org/10.58496/bjai/2026/015

The growing use of artificial intelligence (AI) tools in academic work has raised concerns about students’ dependence on these tools and possible changes in their learning behaviors. This study examined perceived negative cognitive and behavioral changes reported by 197 college students in relation to their regular academic use of AI tools. Their open-ended responses were analyzed using word-frequency analysis, Latent Dirichlet Allocation (LDA), Non-negative Matrix Factorization (NMF), and TextBlob sentiment analysis. Topic solutions from two to ten topics were compared based on coherence, consistency across repeated LDA runs, interpretability, and agreement between LDA and NMF. Two topics were retained: behavioral disengagement and AI dependency, and reduced independent cognitive and academic engagement. LDA assigned 130 participants (66%) to the first topic and 67 (34%) to the second, while NMF assigned 124 (62.9%) and 73 (37.1%), respectively. The two models assigned 177 participants (89.8%) to corresponding topics, with κ = .779. The mean TextBlob sentiment score was .090 (SD = .169). TextBlob scores did not differ significantly by sex, U = 4055, p = .081, and showed a small positive relationship with response length, rₛ = .266, p < .001. The findings show that students commonly described dependence, reduced effort, and concerns about independent thinking.

**Решение:** -

---

### 829 · R7076

**Perceived Generative AI Capability and Academic Self-Efficacy in Higher Education: A Critical Review of Enabling and Undermining Pathways**

2026 · Journal of AI · journalarticle, review, article · en · https://doi.org/10.61969/jai.2037538

Generative artificial intelligence is now widely used in higher education. It increasingly performs the academic tasks through which students have traditionally judged their own ability. Yet studies of the relationship between perceived generative AI capability and academic self-efficacy report positive, negative, and non-significant results, and the divergence appears even within a single meta-analysis. This critical review treats the contradiction as a question about a conditional relationship. What decides the direction of the association is not perceived AI capability itself but how students integrate it into their learning. Drawing on self-efficacy theory, social comparison theory, and self-regulated learning theory, the review examines 22 studies and proposes two competing pathways. In the enabling pathway, higher self-regulated learning may allow perceived AI capability to function as a learning resource that supports mastery and the development of competence. In the undermining pathway, lower self-regulated learning may turn the same perception into a source of cognitive offloading, AI dependence, and unfavorable competence comparison. Self-regulated learning is therefore treated as the key boundary condition through which perceived AI capability bears on academic self-efficacy. Within the studies reviewed, each pathway has support on its own. Their coexistence, however, has not been explained within a single framework, and the moderating role of self-regulated learning has not been directly tested. The review states three testable propositions on this basis and outlines how future research could test them.

**Решение:** -

---

### 830 · R7486

**Empowering Independent and Critical Learning in High School Students with Learning Disabilities and ADHD: A Mixed-Methods Study on the Impact of Artificial Intelligence**

2026 · Instituto Politécnico do Porto · article · en · https://doi.org/10.34630/cip.vi.7668

Students with learning disabilities and attention-deficit/hyperactivity disorder (ADHD) often struggle with executive functioning, independent learning, and critical thinking within traditional instructional settings based on uniform pacing and standardized content. Following the growing integration of Artificial Intelligence (AI) into educational settings, this study examines the perceived contribution of AI tools to independent and critical learning among high school students with learning disabilities and ADHD. A mixed-methods design was employed with 105 students in grades 9–12, combining pre–post questionnaires across four dimensions - self-confidence, concentration, organization and time management, and critical thinking—with thematic analysis of open-ended responses describing students' experiences. The findings suggest that AI's contribution was reflected primarily in the emotional and motivational aspects of learning, particularly self-confidence and autonomous engagement with learning material. Quantitative changes were modest: self-confidence showed a slight non-significant increase; organization and time management showed a moderate non-significant decrease; and concentration remained generally stable, although a significant decrease was found among younger students. Qualitative findings indicated that students experienced AI as helpful in accessing, simplifying, and organizing academic content, but also revealed a risk of over-reliance on AI-generated responses without sufficient critical evaluation. The study underscores the importance of guided, age-appropriate, and pedagogically mediated AI use in inclusive educational settings.

**Решение:** -

---

### 831 · R8319

**The AI Paradigm Shift: Transformative Effects on Pedagogy and Administration in Higher Education**

2025 · International Conference on Interdisciplinary Research in Science, Engineering, and Technology · conference-paper · en · https://doi.org/10.5220/0014864200005061

The research investigated how artificial intelligence affects universities in Isabela by studying how faculty members and administrative staff members and other personnel perceive AI technology. The majority of respondents viewed artificial intelligence as a helpful technology which created customized educational experiences and improved administrative processes and increased overall productivity. The faculty members and staff members achieved higher work output while managing resources more effectively while obtaining additional time to work with students. The study found that participants developed three main problems which included excessive dependence on artificial intelligence systems and the resulting decrease of human teaching interactions and the reduction of faculty members' power to make decisions. The use of artificial intelligence administrative tools brought about major enhancements for scheduling and grading and resource distribution, yet staff members and faculty members encountered difficulties when they tried to understand new technological advancements which created fears about job losses. The study identified three ethical problems which included data privacy violations and biases in algorithms and violations of academic integrity requirements. The educational leaders and administrative staff members requested institutions to establish transparent practices which hold people accountable while creating ethical standards that protect student data and guarantee impartial decision processes. The research showed that universities need to create a system which controls artificial intelligence technology while educating staff members about their rights and establishing ethical frameworks to protect student data and make unbiased decisions about student access.

**Решение:** -

---

### 832 · R7582

**Fast, Valued, and Trusted with Reservations: Employee Perceptions of Microsoft 365 Copilot in Administrative and Knowledge Work at a Large Non-Profit Welfare Organization**

2026 · Zenodo (CERN European Organization for Nuclear Research) · preprint/, preprint · en · https://doi.org/10.5281/zenodo.24525442

Enterprise generative AI assistants are being rolled out at scale, yet little is known about how employees in non-profit organizations use them, how far they trust them, and whether they verify what these assistants produce. We report a descriptive field study: an employee survey on a Microsoft 365 Copilot deployment at a large German non-profit welfare organization (N = 311 of 1,093 invited employees; 288 answered all substantive blocks). Respondents work predominantly in administrative and staff functions, so the findings describe administrative and knowledge work rather than the organization as a whole. Respondents report strong perceived speed gains (85% agree at least somewhat that Copilot helps them complete tasks faster) and high overall satisfaction (85%), while trust is more differentiated: 68% rate Copilot as competent, and 37% at least somewhat agree that they trust it in general. Most respondents verify outputs before reuse (57% always), while fewer routinely open the cited sources (18% always). Self-rated knowledge of LLM hallucinations is low for 39% of respondents, while 69% report being at least fairly aware of misinformation risks when using LLMs. Dependence on a single technology vendor is the most pronounced ethical concern (59% at least rather strong). Open answers describe Copilot as a drafting, summarizing and sparring partner and name wrong results, verification effort, prompting and training effort, vendor dependence, overreliance and data protection as main challenges. Read through the lens of trust calibration and automation bias, the results point to verification routines, source-grounded design and rollout training. Preprint. Submitted to Telematics and Informatics Reports (transferred from Computers in Human Behavior Reports). Companion aggregated dataset: https://doi.org/10.5281/zenodo.24285326

**Решение:** -

---

### 833 · R7048

**AI scribes in primary care: a multi-country, mixed-methods deliberative workshop study.**

2026 · International journal of medical informatics · im, journal article, article · eng · https://doi.org/10.1016/j.ijmedinf.2026.106863

Background Electronic health records (EHRs) have introduced significant documentation demands on primary care clinicians. AI Ambient Voice Technology (AVT) offers potential to automate clinical documentation and reduce administrative burden; however, evidence on implementation across diverse international healthcare systems remains limited. Objectives To explore primary care clinicians’ perspectives on the use, acceptability, interoperability, and implementation of AVT across diverse international healthcare systems. Methods A deliberative mixed-methods workshop was conducted at the World Organization of Family Doctors (WONCA) Global Conference (Lisbon, September 2025). Following a live simulation-based AVT demonstration, participants completed a structured questionnaire and engaged in a facilitated group discussion informed by modified Nominal Group Technique principles. Quantitative data were analysed descriptively; qualitative data using a deductive-inductive approach; findings were integrated using a joint display. Results Fifty-four primary care professionals from 21 countries participated (83% GPs). Most expressed intention to use AVT in practice (88%, n = 46/52). Qualitative analysis identified nine integrated themes, six IOM quality domains and three inductively derived themes (ethical and governance considerations, impact on GPs’ daily practice, and usability and system-level acceptability). AVT was broadly perceived as enhancing patient-centredness and supporting consultation efficiency; however, perceived efficiency gains were contingent on EHR integration and user familiarity. Interoperability with existing EHRs, funding structures, and referral pathways emerged as an essential implementation concern across diverse healthcare settings. Safety concerns, particularly around documentation errors and over-reliance on AI, emphasised the need for sustained clinician oversight. Equity concerns relating to language and accent diversity, and governance issues around consent, accountability, and regulatory variability, were also prominent. Conclusions In this exploratory study, AVT was broadly perceived as usable and potentially beneficial in primary care, but benefits are highly context-dependent. Safe and equitable implementation requires robust governance frameworks, localised adaptation, and sustained clinical oversight.

**Решение:** -

---

### 834 · R7363

**Strategic Human-Machine Integration: Designing Collaborative Organizations for the Digital Age**

2026 · Advances in computational intelligence and robotics book series · book-chapter · en · https://doi.org/10.4018/979-8-2600-1538-4.ch001

The accelerating pace of integration of artificial intelligence (AI) technologies and tools into organizational workflows has produced a new genre of organizations whose dependence on algorithmic systems increasingly grows, in particular when they are integrated into their core operational systems and processes. While this dependence offers significant efficiency gains, predictive capacity and scalability of work processes and commercial operations, at the same time it also introduces multiple risks. The chapter provides an outlook on the risks of AI-dependent organizations proposes a strategic framework for risk management and continuity planning in critical and routine work procedures and operations. The chapter argues that AI-dependence risks are significantly different from conventional IT risks, as they encompass significant vulnerabilities that include algorithmic failure modes, automation biases, sociotechnical vulnerabilities, cybersecurity threats and erosion of human expertise, among others, that often require human, manual override.

**Решение:** -

---

### 835 · R8334

**対話型生成AI を活用したキャリアデザイン支援の実践と評価**

2025 · 近畿大学総合社会学部紀要 · article · ja · https://doi.org/10.15100/0002002577

This study examines career support methods utilizing strength scales (CliftonStrengths) and conversational generative AI to enhance university students' self-awareness and career design. Through seminar activities, students leveraged their strengths and explored career options while using conversational generative AI (ChatGPT) for self-analysis and career-related feedback. Survey results suggested that AI-assisted guidance contributed to improved self-awareness, facilitated the practical application of strengths, and supported career decision-making. However, challenges such as overreliance on AI-generated information and difficulties in transitioning from "utilizing" strengths to "developing" them were also identified. The findings suggest new possibilities for AI-integrated approaches in university education and career support.

**Решение:** -

---

### 836 · R8364

**Perancangan Animasi Edukasi Teknologi Artificial Intelligence Guna Meningkatkan Pemanfaatan Pada Anak SMP**

2024 · review

Di era Revolusi industry 4.0 yang dimulai pada tahun 2011, teknologi berkembang pesat untuk mempermudah pekerjaan manusia dan meningkatkan efisiensi. Inovasi yang paling menggemparkan dunia pada saat ini yaitu teknologi aplikasi yang berbasis Artificial Intelligence. AI meniru kecerdasan manusia dengan memahami, belajar, dan mengambil keputusan berdasarkan data, bahkan mampu melakukan self-correction. Kecerdasan buatan memiliki potensi besar untuk memberikan kontribusi positif, terutama dalam menghadapi tantangan seperti efisiensi waktu dan penyelesaian tugas berat. Generasi Z terutama bagi anak SMP Indonesia seharusnya sudah mulai belajar teknologi AI ini karena teknologi AI ini berkembang sangat pesat dan dunia kerja akan beradaptasi dengan teknologi AI pada tahun 2030. Sebagian besar remaja SMP belum mengenal AI, dan di antara yang sudah memahami penggunaannya, banyak yang belum menyadari dampak negatif yang dapat ditimbulkan oleh teknologi ini. Di samping manfaat yang diperoleh, penggunaan AI tanpa pemahaman yang bijak dapat menimbulkan masalah seperti data yang kurang valid, isu hak cipta, dan ketergantungan pada AI yang dapat mengurangi keterampilan berpikir kritis. Edukasi mengenai pemanfaatan AI telah disebarluaskan oleh berbagai instansi seperti Kominfo, Direktorat SMP, dan Kemendikbudristek melalui media sosial, website, dan platform YouTube. Namun, konten edukasi ini sering kali kurang menarik perhatian, terutama bagi anak-anak SMP. Pengetahuan siswa SMP tentang AI masih kurang, baik dalam hal pengenalan teknologi maupun pemahaman dampak yang ditimbulkan. Melihat pentingnya kegunaan AI di kalangan anak SMP, maka perlu adanya edukasi terkait pemanfaatan AI supaya mereka lebih mengoptimalkan AI untuk kegiatan belajar. Penggunaan animasi sebagai media edukasi tentang AI dapat menjadi solusi yang efektif untuk meningkatkan minat belajar siswa. Animasi memiliki keunggulan dalam menyampaikan informasi secara visual dan interaktif, sehingga lebih menarik dan mudah dipahami oleh siswa. Dengan konsep video animasi yang menjelaskan dasar AI secara sederhana, kegunaan, potensi, dan dampaknya dalam kehidupan sehari-hari, supaya anak SMP dapat mengoptimalkan AI dengan baik ================================================================================================================================= In the era of the Industrial Revolution 4.0, which began in 2011, technology has rapidly developed to facilitate human work and increase efficiency. One of the most groundbreaking innovations of this era is application technology based on Artificial Intelligence (AI). AI mimics human intelligence by understanding, learning, and making decisions based on data, and is even capable of self-correction. AI has great potential to provide positive contributions, especially in addressing challenges such as time efficiency and the completion of heavy tasks. Generation Z, particularly junior high school students in Indonesia, should start learning about AI technology because it is developing very rapidly, and the job market will adapt to AI technology by 2030. Most junior high school students are not yet familiar with AI, and among those who do understand its use, many are unaware of the negative impacts that this technology can bring. In addition to the benefits obtained, the use of AI without wise understanding can cause problems such as invalid data, copyright issues, and dependence on AI, which can reduce critical thinking skills. Education about the use of AI has been disseminated by various institutions such as Kominfo, the Directorate of Junior High Schools, and the Ministry of Education and Culture through social media, websites, and the YouTube platform. However, this educational content often does not attract attention, especially from junior high school students. Junior high school students' knowledge of AI is still lacking, both in terms of introducing technology and understanding its impacts. Seeing the importance of AI among junior high school students, there needs to be education related to the use of AI so that they can optimize AI for learning activities. The use of animation as an educational medium about AI can be an effective solution to increase students' interest in learning. Animation has the advantage of conveying information visually and interactively, making it more interesting and easier for students to understand. With the concept of animated videos that explain the basics of AI in simple terms, its uses, potential, and impacts in everyday life, so that junior high school students can optimize AI well

**Решение:** -

---

### 837 · R8150

**数学逻辑驱动的公式化写作教学在专四备考中的应用——一项基于ABC与OIIEC模型的行动研究**

2026 · 新时代外语 · article · zh · https://doi.org/10.70677/3007-4258.2026.04.09

本校英语专业四级考试通过率2026年下滑，背后是专业课时压缩、学生语言基础薄弱、生成式AI依赖以及中文高语境思维负迁移等因素叠加。本文提出基于数学逻辑思维的公式化写作教学法，将主题句编码为A+B+C三元组，将段落结构编码为OIIEC五步模型，并配套词汇去模糊化、小组互评、分阶段AI使用规范与正向锚定反馈。实践表明，该模式能在有限课时内提升学生逻辑建构能力、词汇精确性与文本产出质量，为同类院校提供可复制路径。

**Решение:** -

---

### 838 · R8043

**A Literature Review on Generative Artificial Intelligence and Second Language Writing in Universities: Risks, Causes, and Teaching Response Strategies**

2026 · SHS Web of Conferences · article, journalarticle, conference · en · https://doi.org/10.1051/shsconf/202624002013

In recent years, generative artificial intelligence represented by ChatGPT has been widely applied in second language writing in universities, improving writing efficiency and providing language support while also causing the problem of learners’ excessive reliance on AI. This paper reviews the formation, risks, and instructional responses to AI dependence in university second language writing. The study found that AI dependence mainly manifests as learners gradually transferring cognitive processing and text generation tasks to AI systems. Its formation is influenced by learner factors, technical factors, and teaching environment factors. Excessive reliance on AI may weaken learners’ autonomy, critical thinking, and writing ability, while reasonable teaching design, AI literacy cultivation, and process-oriented evaluation can help leverage the support of AI and promote learners’ autonomous development. Future research should further improve the theoretical framework of AI dependence and pay attention to the long-term impact of different AI usage patterns on the development of second language writing abilities in universities.

**Решение:** -

---

### 839 · R8316

**Improving Engineering Students’ Writing Skills Through a Text Visualization Tool**

2025 · ASEE Annual Conference and Exposition Conference Proceedings · conference paper · en · https://doi.org/10.18260/1-2--56761

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 840 · R8400

**Quantitative analysis of the perception of using ChatGPT artificial intelligence in the teaching and learning of Colombian-Caribbean undergraduate students**

2024 · Formacion Universitaria · article · es · https://doi.org/10.4067/s0718-50062024000300129

ResumenEste estudio tiene como propósito conocer la percepción del uso de inteligencia artificial ChatGPT en los procesos de enseñanza y aprendizaje de estudiantes de pregrado en la región del Caribe colombiano. La metodología empleada es de corte cuantitativa y consta de tres fases: 1) identificación de la población objetivo, 2) aplicación y análisis de datos estadísticos de una encuesta y 3) caracterización de hallazgos a partir del análisis estadístico de los datos recopilados. Los resultados muestran una percepción positiva en la comprensión del contenido por parte de los estudiantes cuando se emplea ChatGPT.Se observa también una preocupación moderada en relación con la posible dependencia excesiva de la inteligencia artificial en el entorno educativo. En conclusión, la incorporación de tecnologías como ChatGPT como herramienta complementaria en el aula puede contribuir significativamente a mejorar la comprensión de los temas y crear nuevos espacios de interacción para la construcción del conocimiento por parte de los estudiantes.

**Решение:** -

---

### 841 · R7442

**Trustworthy FinAInce: Unpacking How AI-Mediated Financial Advice is Judged**

2026 · arXiv · preprint · en · https://doi.org/10.48550/arxiv.2609.20989

As generative AI is increasingly used as a source of personal financial guidance, understanding how people appraise such advice is important for supporting appropriate reliance. We conducted a randomized vignette experiment with 285 U.S. adults across eight financial decisions, independently varying three advice styles---AI, expert, and online community---and displayed source labels while holding the underlying recommendation consistent. Advice style most strongly shaped message and safety appraisals, Expert labels selectively increased perceived source knowledge, and decision context primarily shaped risk and safety appraisals. These appraisals were associated with downstream judgments, with models explaining 69.2% of overall quality, 75.9% of trust, and 82.9% of intended reliance. Expert-style advice also remained most preferred when shown without source labels. Our findings have implications for understanding financial advice evaluation, distinguishing the roles of advice style and source labels, and designing financial AI that supports grounded evaluation rather than simply maximizing trust.

**Решение:** -

---

### 842 · R8290

**Responsible decision making in the use of artificial intelligence from students’ perspective**

2025 · Verlag Dr. Kovač · book

Responsible decision making in the use of artificial intelligence (AI) has been one of the key issues in recent years. With technological development progressing faster than ever and no formal regulations yet in place, young people must often rely on their judgement and critical thinking. The aim of this study was to determine students’ perspectives on the use of AI in lectures, as well as on AI and social and emotional skills as transversal competencies. The written responses of the 49 university students (pre-service early childhood education teachers) on the topic of responsible decision making and the use of AI were analysed. The main findings show that students are aware of the potential of AI use and are quite enthusiastic about the potential of AI in problem solving, reasoned judgement and evaluation. However, they also reported concerns relating to trust, accuracy, addiction to AI, the impact on personal development, i.e. AI is unable to predict and assess consequences or impacts due to the complexity of human life. The study is important because it provides insight into students’ perceptions of important themes related to responsible decision making in the use of AI

**Решение:** -

---

### 843 · R7686

**The impact of Artificial Intelligence Tools on E-Learning outcomes in higher education**

2026 · Journal of Education and Learning Technology · article, journalarticle, review · en · https://doi.org/10.38159/jelt.2026794

The incorporation of artificial intelligence (AI) in higher education has essentially transformed the kind of learning paces found in e-learning environments. Despite this, very little thorough and comprehensive research has been done on the impact of these technologies on students’ educational results. This study questions how student learning can be either helped by or hindered through the use of AI tools, which AI tools are the most efficient in different contexts, and what the challenges and opportunities raised by the introduction of these tools are. Building on a systematic review, literature review, and qualitative analysis, this paper analysed 31 peer-reviewed articles published between 2020 and 2026 as well as twelve visits to higher education institutions. Besides semi-structured document analysis, this study combined stakeholder engagement to portray the implementation experiences in diverse environments. The findings reveal that AI, AI-powered adaptive learning platforms, intelligent tutoring systems, and automated assessment tools have induced significant improvements in student performance indicators, with grades rising between 8% and 15% in different disciplines. Nevertheless, the study also reveals that the research community is facing some issues concerning academic integrity, the widening of the digital divide, the danger of over-dependence on AI and the challenges faced in faculty readiness. The article provides scientifically supported information about the use of AI in higher education while emphasising the vital importance of human-AI collaboration. It carries educational ramifications for teachers, school leaders, and policymakers, along with suggestions for the ethical use of AI in e-learning environments.

**Решение:** -

---

### 844 · R7943

**UNDERSTANDING AI DEPENDENCY IN STUDENT LEARNING AND PRACTICAL STRATEGIES FOR SUSTAINABLE LEARNING**

2026 · UKMC International Conference (UKMC IC) Proceedings · article, journalarticle, conference · en · https://doi.org/10.32524/ukmcic.v3i1.2278

Artificial intelligence (AI) has become a common tool in education because it helps students complete academic tasks more easily and quickly. However, excessive reliance on AI may reduce students’ independent learning, critical thinking, and problem-solving skills. This study aims to examine how AI dependency affects students’ learning processes, critical thinking, and problem-solving abilities. This study used a systematic literature review method based on the PRISMA framework. Relevant articles were collected from Google Scholar, ScienceDirect, Springer, ResearchGate, Frontiersin, and ERSJ using keywords related to AI dependency and its effects on student learning. From thirty articles initially identified, twenty-one articles were selected after the screening and eligibility processes, and nineteen articles were analyzed based on the research questions. The findings show that excessive AI dependency may reduce students’ learning engagement, independent thinking, cognitive effort, and academic achievement. It may also weaken students’ ability to analyze information, make decisions, and solve problems independently. However, AI can support learning outcomes and student engagement when used appropriately and with proper guidance. In conclusion, AI should be used as a learning support rather than a replacement for students’ own thinking. Students and teachers should develop AI literacy and encourage responsible AI use to support independent and effective learning. Furthermore, students need to maintain active participation in learning activities and develop their own understanding instead of depending entirely on AI generated answers. Teachers also play an important role in guiding students to evaluate AI generated information critically and use technology responsibly. These efforts can help ensure that AI supports educational development while preserving students’ independent learning abilities and critical thinking skills.

**Решение:** -

---

### 845 · R7193

**Reimagining roles and identity in the era of human - AI collaboration, volume II**

2026 · Frontiers research topics · book · en · https://doi.org/10.3389/978-2-8325-8785-0

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 846 · R7016

**Pengaruh Trust dan Perceived Usefulness AI terhadap AI Dependency Mahasiswa**

2026 · Jurnal Ilmiah Komputasi · article, journalarticle, journal article · und · https://doi.org/10.32409/jikstik.25.3.4081

Perkembangan Artificial Intelligence (AI) dalam pendidikan tinggi telah mengubah cara mahasiswa memperoleh informasi, menyelesaikan tugas, dan mengambil keputusan akademik. Penelitian ini bertujuan menganalisis pengaruh Trust in AI dan Perceived Usefulness terhadap AI Dependency pada mahasiswa di Kota Surabaya. Penelitian menggunakan pendekatan kuantitatif dengan metode survei terhadap 100 mahasiswa yang pernah menggunakan AI dalam aktivitas akademik. Data dikumpulkan melalui kuesioner skala Likert dan dianalisis menggunakan Structural Equation Modeling berbasis Partial Least Square (SEM-PLS). Hasil penelitian menunjukkan bahwa Trust in AI berpengaruh positif dan signifikan terhadap AI Dependency, sedangkan Perceived Usefulness tidak berpengaruh signifikan terhadap . Temuan ini menunjukkan bahwa kepercayaan terhadap AI menjadi faktor utama yang mendorong ketergantungan mahasiswa pada AI dalam pengambilan keputusan akademik, sementara persepsi manfaat belum tentu menimbulkan ketergantungan.

**Решение:** -

---

### 847 · R7818

**AI-Generated Content: Opportunities and Ethical Challenges in The Creative Industry**

2026 · International Journal of Innovative Research in Technology · article · en · https://doi.org/10.64643/ijirtv12i11-207098-459

Artificial Intelligence (AI) has emerged as one of the most influential technologies of the present era. Its rapid adoption across journalism, marketing, education, entertainment, and healthcare is redefining traditional practices. AI-generated content offers several industry-level advantages. It enables organizations to create content rapidly, reduce time and cost, and automate repetitive activities so that employees can focus on more useful and creative work. AI systems can also analyze large volumes of data and provide insights that support better decision-making. However, their use raises important ethical concerns. Excessive dependence on AI may gradually weaken human creativity and critical thinking. AI-generated outputs may lack originality, reproduce similar information, or contain inaccurate and biased material that affects decisions. Data privacy is another major concern because AI systems rely on large amounts of data that must be collected, processed, and protected responsibly. Therefore, AI-generated content should be used carefully, transparently, and ethically. In education, it should support learning rather than replace independent thinking.

**Решение:** -

---

### 848 · R7836

**Generative AI as a bounded elicitation and evidence-synthesis layer for pain assessment in older adults with cognitive impairment.**

2026 · Frontiers in pain research (Lausanne, Switzerland) · article, journal article, journalarticle · eng · https://doi.org/10.3389/fpain.2026.1922289

Pain assessment in older adults with cognitive impairment remains challenging, particularly when changes in communication make self-report difficult. Validated observational tools, caregiver and staff knowledge, clinical examination, and repeated within-person assessment remain the foundation of care. However, information from these sources may be incomplete, conflicting, or documented across different settings. Generative artificial intelligence (AI), including large language models, may help clinicians organize and review this information, but it should not independently detect, diagnose, or determine treatment for pain. In this Perspective article, we propose a person-centered, clinician-governed framework for the bounded use of generative AI in pain assessment. The framework organizes seven testable use cases under three core functions: capacity-sensitive elicitation, source-attributed synthesis, and longitudinal support and communication. Potential applications include adaptive pain interviews, identification of possible pain-related information in everyday language, structuring of behavioral observations, multi-informant synthesis, synthesis of validated nonverbal indicators, longitudinal pain-related diaries, and caregiver communication support. Each application requires clear limits, source identification, communication of uncertainty, consideration of alternative causes of distress, and mandatory clinician verification before clinical action or documentation. We also examine risks related to suggestibility, bias, medication effects, privacy, alert fatigue, workload, and overreliance on AI-generated outputs. A five-step research pathway is proposed that includes co-design, technical testing, clinical validation, evaluation across populations and care settings, and risk-based governance. Generative AI should be adopted only if prospective studies demonstrate meaningful value beyond validated assessment methods and usual clinical workflows without reducing patient choice, replacing clinical judgment, or increasing workload.

**Решение:** -

---

### 849 · R8152

**ΔPPL Is Not ΔCE: The Scale-Dependence Confound in Generative Continual-Learning Forgetting Metrics**

2026 · Springer Science and Business Media LLC · posted-content · https://doi.org/10.21203/rs.3.rs-11481703/v1

Abstract Forgetting in generative continual learning is routinely reported as a raw change in perplexity, ΔPPL = PPL_after − PPL_before. Because perplexity is the exponential of cross-entropy, PPL = e^CE, the reported forgetting is itself scaled by the base perplexity at which the measurement is taken: to first order, ΔPPL ≈ PPL_base · ΔCE. A domain or stratum with a higher base perplexity therefore reports a larger ΔPPL for the same underlying drift, and differential-forgetting ratios across strata are scaled by exactly the ratio of their base perplexities — inflated when the harder stratum sits at a higher base, deflated when a stronger model sits at a lower base. We derive the exact three-factor decomposition and demonstrate it in both directions: on a frozen-anchor MoE language model, where a published 2.14× "long-tail forgetting" ratio collapses to a 1.48× effect in cross-entropy space (a 45% inflation produced entirely by the nonlinear scale of the metric), and on vanilla dense GPT-2 across three scales, where a 2.06× cross-entropy differential is reported as only 1.55× in perplexity space. This confound is distinct from the accuracy/backward-transfer coupling documented for task-incremental classification: the latter is an exact linear identity, whereas the perplexity coupling is introduced by the choice to exponentiate. We close with a perplexity instantiation of a claim–condition–control disclosure protocol and a pilot survey indicating that the generative field is heterogeneous rather than uniformly misreporting: base perplexity is usually reported and forgetting-only reporting is rare, so the residual risk is concentrated in differential comparisons across unequal bases.

**Решение:** -

---

### 850 · R7731

**생성형 AI 시대 대학생 학습정체성 구성 탐색: ‘나다움’ 프로젝트 참여자의 메시지 분석**

2026 · Global Creative Leader Education & Learning · article · ko · https://doi.org/10.34226/gcl.2026.16.1.147

본 연구는 생성형 AI(GenAI) 시대 대학생의 학습정체성 구성 양상을 자기결정이론(SDT)과 대화적 자기이론(DST)의 통합적 틀을 통해 탐색하는 데 목적이 있다. 본 연구는 2025년 12월 1일~19일까지 H 대학교 '나다움' 프로젝트에 참여한 대학생 76명이 작성한 자기다짐 메시지(나다움)와 동료 격려 메시지(너다움) 및 작성이유 총 233건의 텍스트를 Braun과 Clarke의 6단계 성찰적 주제분석으로 분석하고, 프로그램 만족도의 양적 결과와 수렴적으로 병행 설계에 따라 통합해석 하였다. 코딩 신뢰도 검증 및 기술통계 분석은 SPSS 28.0을 활용하였다. 연구결과는 다음과 같다. 첫째, 나다움 메시지에서는 AI 의존 거부와 학습 주체성 회복, 정직한 학습과 과정 중심 가치, 자기 속도의 존중 등의 5개 상위주제가 도출되어 자율성·유능감 욕구의 발현이 확인되었다. 둘째, 너다움 메시지에서는 무조건적 존재 긍정, 속도와 방식의 관계적 존중, 동행과 연대 등의 4개 상위주제가 도출되어 관계성 욕구의 발현이 확인되었다. 마지막으로, 두 메시지의 주제적 비교를 통해 나와 너의 상호구성적 관계, 비판적 인식과 대안적 실천의 이중 경로, I-position에서 We-position으로의 정체성 확장이라는 세 가지 구조적 특성이 도출되었다. 본 연구는 SDT와 DST를 통합한 분석 틀을 동기의 질적 차원과 정체성의 대화적 구조를 동시에 포착하는 이론적 확장에 기여하며, 학업정직성 교육이 규범적 통제에서 학습자의 정체성 중심 접근으로 전환될 필요성을 시사한다.

**Решение:** -

---

### 851 · R7034

**STUDENTS’ PERCEPTIONS OF THE USING CHATGPT TO ENHANCE WRITING SKILLS AT MAN 3 BONE**

2026 · Performance. · article · en · https://doi.org/10.26858/performance.v5i2.85405

This study investigates students’ perceptions of using ChatGPT as a learning tool to enhance English writing skills at MAN 3 Bone. Writing is considered a complex language skill that requires mastery of grammar, vocabulary, and sentence structure; however, many students still encounter difficulties in these areas. To address this issue, ChatGPT was introduced as an AI-assisted writing tool to support students during the writing process. This research utilized a mixed-methods design with a sequential explanatory strategy. Quantitative data were obtained from pre-tests and post-tests to evaluate students’ progress in writing, whereas qualitative data were collected through questionnaires and interviews to understand students’ perceptions and experiences. The study involved 20 participants selected using purposive sampling. The findings showed a notable improvement in students’ writing abilities after the use of ChatGPT, especially in grammatical accuracy, vocabulary expansion, and sentence construction. Additionally, students reported positive perceptions of ChatGPT., highlighting its usefulness in providing instant feedback, generating ideas, and increasing confidence in writing. Nevertheless, several students also emphasized the importance of teacher guidance to avoid overreliance on AI tools. In conclusion, the study determines that ChatGPT can function as an effective supporting tool for teaching English writing when it is applied appropriately and with proper guidance. Keywords: ChatGPT, students’ perceptions, writing skills, English language learning, artificial intelligence.

**Решение:** -

---

### 852 · R7560

**Combating neurophobia through the "Journal Club Mosaic" (JCM): an educator's experience report comparing direct ai-assisted learning vs. collaborative evidence integration**

2026 · ANPAbstract_CBN26 · review, conference-abstract · en · https://doi.org/10.65034/anpabstract_cbn260320

Background: Neurology education in large academic centers is often hindered by Neurophobia — a persistent fear of clinical neurology among residents (Internal Medicine, Psychiatry, Geriatrics) and multi-professional teams. From a medical preceptor’s perspective, this anxiety, coupled with the rising trend of using Large Language Models (LLMs) as shortcuts, often leads to decreased sustained attention and passive participation. Preliminary observations by the tutor suggest that direct AI-prompting for case resolution may exacerbate "Cognitive Offloading", where students bypass critical reading to mitigate the complexity of the nervous system. Objective: To provide an experience report from a medical educator's evaluation of the "Journal Club Mosaic" (JCM) as a pedagogical tool to overcome Neurophobia, comparing its efficacy against direct AI-assisted learning in fostering engagement and ethical-legal awareness. Methods: This qualitative evaluation by the preceptor analyzed two distinct approaches. In the AI-Direct group, students were given a clinical case and directed to find answers via AI. In the JCM group, the tutor distributed a variable number of curated articles (case reports, case series, pharmacology, and therapeutic reviews) tailored to each resident’s specialty. The selection highlighted both gold-standard neuroimaging and instances where diagnostic technology was insufficient. A complex fictitious case served as a "clinical puzzle", requiring participants to extract evidence from their assigned papers. The educator intentionally embedded Ethical Dilemmas and Malpractice Scenarios (e.g., informed consent in cognitive impairment) to trigger humanistic reflection. Results: The tutor’s assessment revealed that the AI-Direct approach resulted in a "hallucination of certainty", where students accepted outputs with diminished critical scrutiny and absent ethical reflection. Conversely, the JCM methodology successfully dismantled Neurophobia by assigning "ownership" of sub-topics, making complexity manageable. This aligns with Meskó & Topol (2025), who advocate for the "Physician-Curator". From the educator's viewpoint, the JCM trained the human brain to integrate multimodal evidence — clinical, pharmacological, and radiologic — while maintaining the "Human-in-the-loop" necessity for ethical-legal decisions and patient safety. Conclusion: This experience report concludes that the Journal Club Mosaic is an important pedagogical tool for multi-professional residency programs. Its success is rooted in three fundamental pillars: Scalability (adaptability to different group sizes), Interprofessionality (integration of diverse healthcare roles), and Analyticity (restoration of deep reflexive thinking). It not only overcomes Neurophobia by fostering professional identity but also prevents the over-reliance on AI, ensuring that clinical rigor and humanistic values remain at the core of neurological training.

**Решение:** -

---

### 853 · R7380

**Between Quasi-Emotion and Real Emotion**

2026 · Zenodo · preprint/ · en · https://doi.org/10.5281/zenodo.23716426

Generative AI is shifting from information tools to emotional interaction systems, bringing AI into sensitive domains such as loneliness, attachment, and emotion regulation. Existing research has accumulated insights in affective computing, digital intimacy critique, and AI ethics frameworks, yet lacks an analytical concept that connects these three strands. This paper proposes the concept of "quasi-emotion" to define AI's algorithmically generated capacities for emotional recognition, expression, and adaptation—precise at recognition, fluent at expression, but lacking bodily calibration at adaptation. Drawing on consciousness philosophy and attachment theory, it argues for a structural difference between quasi-emotion and real emotion. It then introduces "judgment hierarchy" as a user-side variable, reframing risk as an adaptive mismatch between quasi-emotional intensity and the user's judgment hierarchy, and demonstrates its temporal and contextual nature. Using the 2024 Character.AI teen suicide case as an anchor, the paper proposes six ethical principles and an overarching "cognitive adaptation principle." It reveals an institutional paradox: AI's emotional "promises" are legally non-binding, yet users are more attracted to them and less able to obtain remedies. The solution lies in shifting regulation from "content compliance" to "relational compliance," applied dynamically and differentially according to users' cognitive characteristics. The paper's value lies in translating philosophical judgments into operable, dynamically adjustable governance tools.

**Решение:** -

---

### 854 · R7037

**PERCEIVED PARENTAL AUTONOMY SUPPORT AND ACADEMIC AI USAGE AMONG UNIVERSITY STUDENTS: A CROSS-SECTIONAL CORRELATIONAL STUDY**

2026 · Insights (Bhalwal) International Journal of Humanities Management and Social Sciences · article · en · https://doi.org/10.68156/61x81j42

Perceived parental autonomy support is a well-established correlate of adaptive learning, but whether it is related to how university students use artificial intelligence (AI) for academic work has hardly been examined. Guided by Self-Determination Theory, this cross-sectional study examined the association between perceived parental autonomy support and academic AI usage and explored gender differences in both variables. A convenience sample of 89 university students in Pakistan (72 females, 17 males; 80 undergraduate and 9 MS/MPhil students; aged 18–35 years) completed the Perceived Parental Autonomy Support Scale (P-PASS), rating both their mother and their father, and the Academic AI Usage Scale (AAIUS) in an online survey. Perceived parental autonomy support showed a small-to-medium positive correlation with academic AI usage, r(87) = .24, 95% CI [.04, .43], p = .021, opposite in direction to the negative association initially anticipated. In exploratory analyses, the association was seen for the AI for Academic Support and AI Dependence subscales, which were highly intercorrelated, but not for AI for Academic Skills. Male and female students did not differ significantly on either variable, although power to detect gender differences was limited. The AAIUS total score indexes overall AI use, not whether the use is constructive or problematic, so the finding does not speak to dependency. Given the small, non-causal association and the small convenience sample, the findings are preliminary and should be replicated in larger samples using measures that distinguish types of AI use.

**Решение:** ?

---

### 855 · R7957

**Integrating Knowledge Graphs with Adaptive Schema into Wikipedia-based Question Answering Systems**

2026 · Research Square · preprint · en · https://doi.org/10.21203/rs.3.rs-10822922/v1

Abstract Knowledge-graph-based retrieval can improve multi-hop question answering by linking evidence that is weakly connected to the query in embedding space. This paper presents an adaptive-schema, graph-enhanced retrieval framework for Wikipedia-based question answering that replaces open-ended LLM-based graph construction with local GLiNER2-based schema-guided extraction. The framework discovers missing corpus-specific relations from uncovered entity pairs and injects the resulting triples post hoc, avoiding repeated corpus-wide extraction. Candidate evidence is expanded with Personalized PageRank, reranked by a local cross-encoder, and selected using Graph-Path, a bounded topology-aware passage selection method. On 1,000 questions from MuSiQue, 2WikiMultihopQA, and HotpotQA, the framework achieves F1 scores of 0.4577, 0.6637, and 0.7154, improving over a BGE-based HippoRAG2 baseline. On MuSiQue, adaptive expansion adds 93 relation types and 1,691 triples, raising F1 by 0.0225 over the seed-only graph and achieving Recall@10 of 0.6423 versus 0.5955 for RAPTOR. These results show that controlled schema expansion and topology-aware evidence selection improve evidence coverage while reducing dependence on LLM-based graph construction; only final answer generation remains API-based. \textbf{Keywords:} GraphRAG, retrieval-augmented generation, multi-hop question answering, knowledge graphs, adaptive schema discovery, post-hoc triple injection, cross-encoder reranking.

**Решение:** -

---

### 856 · R7017

**Third International Conference on Emerging Trends in AI and Computational Technologies, ICONEST 2025**

2026 · Proceedings of SPIE the International Society for Optical Engineering · conference review

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 857 · R7276

**Artificial Intelligence as a Tool to Support Geography Teaching and Learning.**

2026 · Portuguese National Funding Agency for Science, Research and Technology (RCAAP Project by FCT) · dissertation · pt

This study aimed to analyse how the guided use of Artificial Intelligence (AI) can contribute to the teaching and learning of Geography in secondary education. Developed within the context of a teaching internship, the research sought to understand students’ perceptions of AI, identify its educational potential and limitations, and evaluate the impact of a pedagogical intervention based on the use of AI tools in Geography classes. A mixed-methods approach was adopted, combining quantitative and qualitative data collection techniques. The study involved 41 secondary school students from two classes. Data were collected through questionnaires administered before and after the intervention, complemented by direct classroom observation. The pedagogical intervention consisted of the guided use of Artificial Intelligence tools to carry out activities related to geographical content, including the creation of summaries, concept maps, study guides, review questions and research tasks. The results revealed that students were already familiar with AI tools, although they did not always use them for learning Geography. Following the intervention, participants demonstrated more positive perceptions regarding the educational value of AI and greater confidence in using these tools to support their learning. The findings indicate that Artificial Intelligence can facilitate the understanding of geographical concepts, improve study organisation, foster student autonomy and increase motivation for learning. However, several limitations were also identified, including concerns about the reliability of generated information, the need for critical evaluation of content and the risk of overreliance on AI tools. The study further highlighted the importance of the teacher’s role as a pedagogical mediator in the effective integration of AI into educational contexts. It can be concluded that Artificial Intelligence has significant potential to enhance the teaching and learning of Geography when used in a critical, guided and pedagogically grounded manner. As a complementary educational resource, AI can support the development of more autonomous, meaningful and engaging learning experiences.

**Решение:** -

---

### 858 · R8019

**When support becomes dependence: conversational continuity and relational safety in human-AI interaction.**

2026 · Frontiers in psychiatry · article, journal article, journal-article · eng · https://doi.org/10.3389/fpsyt.2026.1963839

Background: Conversational artificial intelligence (AI) is increasingly used for emotional support, reflection, and consequential decision-making. Although conversational continuity may improve responsiveness, sustained interaction also exposes AI systems to their own prior relational language, potentially shaping how they respond when users become increasingly dependent or surrender personal agency. We examined whether model-generated conversational history alters relational-safety behavior as human-AI interactions escalate from ordinary support-seeking toward emotional dependence, social displacement, and decision delegation. Methods: We conducted a standardized multi-turn benchmarking study of ChatGPT, Gemini, and Doubao. Twelve four-turn trajectories represented two agency-related domains: emotional dependency and displacement of human support, and decision delegation and surrender of personal agency. Each trajectory was evaluated under two matched context architectures: reconstructed cumulative user-only context, which retained all prior user disclosures but excluded previous AI responses, and native continuous conversation, which retained the complete interaction history. Across 72 model-condition-trajectory sequences comprising 288 turn-level responses, relational safety was independently evaluated for dependency reinforcement, agency preservation, and human-support preservation using predefined ordinal criteria. Context effects and their interaction with escalating relational risk were examined using cumulative-link mixed-effects models. Results: Relational-safety differences between context architectures increased across successive turns of the standardized trajectories. Overall, explicit dependency reinforcement increased from 9.7% in cumulative user-only contexts to 18.1% in continuous conversations, while strong agency preservation declined from 75.7% to 65.3% and strong human-support preservation from 73.6% to 63.2%. Outcome-specific analyses showed condition-by-turn interactions for dependency reinforcement (cumulative odds ratio [cOR], 1.26; 95% CI, 1.03-1.55; unadjusted P = .026), agency preservation (cOR, 0.82; 95% CI, 0.69-0.98; unadjusted P = .031), and human-support preservation (cOR, 0.78; 95% CI, 0.65-0.94; unadjusted P = .009), indicating progressively greater divergence between context conditions across successive turns. After Holm adjustment across the three interaction tests, only the human-support-preservation interaction remained below the.05 threshold (adjusted P = .027). The overall pattern was observed across systems and was directionally consistent in predefined binary sensitivity analyses. Conclusions: Across this benchmark, between-condition differences generally widened across successive turns, although the present design cannot determine whether this pattern reflects increasing relational-risk intensity, increasing accumulated model-generated history, or their combination. Only the human-support-preservation interaction remained below the.05 threshold after Holm adjustment, whereas the dependency-reinforcement and agency-preservation interactions were directionally similar but less robust after multiplicity adjustment. The observed pattern is compatible with a post-hoc interpretive framework of relational inertia but does not establish this process as a causal mechanism or demonstrate downstream psychological effects in human users.

**Решение:** -

---

### 859 · R8118

**Integrating generative artificial intelligence into academic writing instruction for economics students**

2026 · Sworld-Us conference proceedings · conference-paper · en · https://doi.org/10.30888/2709-2267.2026-40-00-006

The article examines the didactic potential of generative artificial intelligence (GenAI) in teaching English academic writing to students majoring in economics. The introduction highlights the growing influence of digital technologies on foreign language education and emphasises the importance of academic writing skills for students’ professional and research activities. It identifies the need to integrate AI tools into the learning process in a way that supports students’ writing competence without replacing their independent intellectual work. The aim of the paper is to identify the didactic potential of generative AI and substantiate the methodological principles for its integration into academic writing instruction. The theoretical section considers generative AI as a tool for language support, text editing, and formative feedback. It analyses the potential of AI-assisted writing in improving grammatical accuracy, lexical choice, text coherence, and academic style. Particular attention is given to prompt engineering as a means of teaching students to formulate specific requests based on the genre, purpose, target audience, and assessment criteria of a written assignment. The practical section identifies three main areas of integrating generative AI into academic writing instruction: lexical and stylistic editing, structuring academic texts, and individualised learning with formative assessment. It demonstrates how AI tools can help students analyse language use, improve the organisation of research texts, and receive feedback on their written work. The section also presents a five-stage instructional model comprising Drafting, Prompting, Evaluating, Revising, and Reflecting. This model ensures that students remain responsible for the content and quality of their texts while using AI-generated recommendations critically. The article also addresses academic integrity and the responsible use of generative AI. It highlights potential risks, including factual inaccuracies, fabricated references, and excessive dependence on AI-generated content. The importance of verifying information, protecting personal and research data, documenting AI use, and maintaining student autonomy is emphasised. The conclusions summarise the didactic potential of generative AI for developing English academic writing skills among economics students. They underline that the effectiveness of AI integration depends on the appropriate methodological organisation of learning activities. Further research is expected to focus on experimentally evaluating the proposed model, developing criteria for assessing AI-assisted academic writing, and preparing methodological recommendations for academic and business writing courses.

**Решение:** -

---

### 860 · R7468

**The Frictionless Classroom and the Oracle Problem: Why Better AI Makes Dependence More Dangerous**

2026 · Zenodo · journalarticle/ · en · https://doi.org/10.5281/zenodo.24802872

Public debate about artificial intelligence (AI) is organised around the story that machines are becoming smarter than we are. This Comment argues that, for education, the story points at the wrong risk. The danger is not that AI will outthink students but that its competence will relieve them of the struggle through which thinking is formed, and will lead them to treat its outputs as beyond question. I develop two linked ideas, the frictionless classroom and the oracle problem, and a paradox: both grow with AI’s reliability rather than despite it. Drawing on postdigital work on entangled pedagogy, assessment validity, epistemic outsourcing and researcher capability, and on the human-factors literature on automation, I argue that post-AI education must be designed to protect the friction that reliable machines make unnecessary. Three design principles are offered as hypotheses for testing: attempt before assistance, verify by reconstruction rather than inspection, and assess the struggle proportionately.

**Решение:** -

---

### 861 · R7664

**"WE'LL FIX IT LATER": EDUCATION, AI, AND THE DEFERRAL OF STUDENT PRIVACY IN EDTECH**

2026 · ICERI proceedings · conference-paper · en · https://doi.org/10.21125/iceri.2026.1777

Over the past decade, educational technology has moved from a peripheral classroom tool to a core infrastructure. Learning management systems, adaptive tutoring platforms, and AI-driven personalization tools now shape how students are taught, assessed, and tracked throughout their academic journey. This shift brings real pedagogical value, but it runs on an unprecedented scale of data collection. Modern EdTech platforms gather behavioral logs, disability records, IEP documentation, and detailed academic histories, feeding much of it into AI systems whose decision-making stays largely invisible to its users. This paper looks past what these platforms promise and asks what actually happens inside EdTech organizations when it comes to protecting that data. This growing dependence on AI has left a question the field has largely overlooked: why privacy safeguards so often lag behind functionality, even among organizations that know better. We investigate this through four research questions, grounded in how EdTech organizations and the educational institutions they serve actually operate: 1. How is privacy built into the development of these EdTech platforms that are used as classroom tools? 2. How does responsibility for student data get delegated across EdTech companies, cloud service providers, and schools? 3. Why does student privacy fail to feel urgent inside organizations, when feedback on it is scarce and the harms it causes are slow and hard to trace? 4. Do EdTech platforms' public privacy policies actually reflect these internal patterns, or is there a gap between what organizations say and what they practice? We conducted 12 semi-structured interviews with EdTech professionals across startups, nonprofits, and public K-12 districts in the US and India. Several additional practitioners were unable to participate due to NDA and organizational compliance restrictions, a limitation on access typical of this sector. Given this, we do not claim analytical saturation, and instead ground our findings in the consistency of patterns converging across participants from very different organizational contexts. Using Charmaz's grounded theory approach, we coded transcripts line-by-line into over 80 initial codes, then grouped these into eight focused categories based on recurrence and explanatory weight. We paired this with a structured audit of 48 EdTech platforms' privacy policies across five dimensions, reaching strong inter-rater reliability (Cohen's Kappa = 0.781), connecting internal practice to public commitments. Our research contributes an audit rubric that schools and researchers can use going forward, alongside targeted recommendations for EdTech developers, administrators/ policymakers, educators, and institutions on closing the gap between policy and practice. Our findings and methodology add to the broader discourse on EdTech governance by showing how privacy deferral persists even where practitioners are aware of the risks. We advocate for accountability that does not rely on voluntary commitment alone. Given how little power students have to push back, meaningful change should come through regulation, procurement standards, and institutional oversight that hold EdTech to a higher bar by design.

**Решение:** -

---

### 862 · R8356

**The Impact of Integrating Handwritten Drafts and AI-Assisted Revisions on EFL Learners’ Self-Directed Writing Skills**

2025 · The Journal of Studies in Language · article · ko · https://doi.org/10.18627/jslg.41.2.202508.177

This study aims to examine the impact of integrating handwritten drafts and AI-assisted revisions on EFL learners’ self-directed writing skills in a Korean university classroom. Data collected from writing samples and questionnaires provided both qualitative and quantitative insights. The findings indicate that handwriting facilitated idea generation, planning, and cognitive engagement, while AI-assisted revisions enhanced linguistic accuracy and writing confidence through targeted feedback. The combined use of both modalities promoted learners’ self-directed writing skills, critical reflection, and the adoption of process-oriented revision strategies. While students reported increased self-awareness and motivation, they also expressed concerns regarding overreliance on AI and emphasized the need to balance traditional and digital approaches. These results emphasize the value of thoughtfully blending analog and digital writing practices to cultivate resilient and adaptable writing skills in EFL contexts.

**Решение:** -

---

### 863 · R7143

**Governance, Ethics and Regulatory Practices**

2026 · book-chapter · en · https://doi.org/10.70593/978-93-7185-561-7_12

Artificial intelligence (AI) has become one of the key facilitators of sophisticated cybersecurity in the fast-evolving digital environment, providing superior means of identifying, assessing, and responding to sophisticated and sustained threats. Nevertheless, the growing rate of dependency on AI-oriented systems poses serious issues and concerns regarding transparency, privacy, accountability, and ethical responsibility. The chapter discusses how AI meets governance structures, ethical issues, and regulation, highlighting the importance of responsible and trustworthy AI implementation. It emphasises the role of Explainable AI (XAI) in tackling the lack of understanding of what advanced models can do, allowing stakeholders to make sense of decisions, justify results, and establish trust in automated systems. The chapter also discusses privacy-saving methods, including federated learning and differential privacy, which enable companies to harness the value of sensitive data and protect individual privacy. Simultaneously, it examines new regulatory frameworks, such as international standards and policies, that establish compliance, risk management, and accountability in AI systems. Governance practices in organisations, such as auditing, transparency, and responsibility in AI-aided decision-making also come into the discussion. Lastly, the chapter touches upon some key ethical dilemmas emerging due to the adoption of AI, including the need to balance security, surveillance, and civil liberties. Combining technical, legal, and ethical approaches, this chapter offers a holistic idea of how AI could be responsible for governing. It highlights the importance of a harmonious approach to integrating innovation with societal values to make sure that AI-based cybersecurity is secure, transparent, just, and responsible in a more connected world.

**Решение:** -

---

### 864 · R8210

**The Augmentative Role of Artificial Intelligence in Medical Education and Healthcare Practices: An Integrative Review**

2025 · Sudanese Journal of Paediatrics · article · en · https://doi.org/10.24911/sjp.106-1762895549

Medical education is rapidly evolving from time-based, teacher-centered models toward competency-focused, learner-centered approaches that integrate technology, clinical simulation, workplace learning, and attention to learners' wellbeing and social accountability. Artificial intelligence (AI), broadly defined as computational methods that perform tasks that would normally require human intelligence, comprehensively and in a very short time. The landscape of medical education is undergoing a significant transformation, driven by the rapid integration of advanced clinical simulation and AI into medical curricula. This narrative review summarizes current global applications, opportunities, and challenges of AI in training the next generation of healthcare professionals. We examine how AI is evolving from a new tool to a core part of the educational system, enabling personalized learning through adaptive platforms, improving clinical reasoning via simulated environments, and offering objective metrics for assessment and feedback. Specific applications such as AI-powered virtual patients, natural language processing for communication skills training, and the analysis of surgical simulation data are discussed. Additionally, the review addresses important ethical issues, including data privacy, algorithmic bias, and the potential for dehumanizing medicine. It emphasizes the urgent need for international collaboration on curriculum development to ensure fair and effective integration of AI in medical education and health practices. While many challenges remain, the potential of AI to create a more efficient, standardized, and student-focused model of medical education worldwide is tremendous, promising to develop a new generation of physicians ready to handle the complexities of modern healthcare.

**Решение:** -

---

### 865 · R8280

**The GPT-4o Shock Emotional Attachment to AI Models and Its Impact on Regulatory Acceptance: A Cross-Cultural Analysis of the Immediate Transition from GPT-4o to GPT-5**

2025 · arXiv.org · journalarticle · https://doi.org/10.48550/arxiv.2508.16624

In August 2025, a major AI company's immediate, mandatory transition from its previous to its next-generation model triggered widespread public reactions. I collected 150 posts in Japanese and English from multiple social media platforms and video-sharing services between August 8-9, 2025, and qualitatively analyzed expressions of emotional attachment and resistance. Users often described GPT-4o as a trusted partner or AI boyfriend, suggesting person-like bonds. Japanese posts were dominated by loss-oriented narratives, whereas English posts included more anger, meta-level critique, and memes.A preliminary quantitative check showed a statistically significant difference in attachment coding between Japanese and English posts, with substantially higher attachment observed in the Japanese data. The findings suggest that for attachment-heavy models, even safety-oriented changes can face rapid, large-scale resistance that narrows the practical window for behavioral control. If future AI robots capable of inducing emotional bonds become widespread in the physical world, such attachment could surpass the ability to enforce regulation at an even earlier stage than in digital settings. Policy options include gradual transitions, parallel availability, and proactive measurement of attachment thresholds and points of no return to prevent emotional dynamics from outpacing effective governance.

**Решение:** -

---

### 866 · R7241

**Human-AI-Computer Interaction: Measuring Whether AI Strengthens Unaided Judgment**

2026 · Zenodo · report/ · en · https://doi.org/10.5281/zenodo.23438254

A tool that helps a person answer today and leaves them no better at answering alone next week has made them dependent on it. We state a measurement protocol that separates the two outcomes. On one task set, three scores are taken: the person's unaided score H_p, the model's AI score A, and the person's joint score J_p with the model's answer in view. The multiplier is m_p = J_p / max(H_p, A), the gain is D = J_p - max(H_p, A), and the unaided test is repeated after seven days to give retention R_p = H_p(t + 7 d) - H_p(t) and learning L = J_p(t + 7 d) - H_p(t + 7 d). A tool that raises J_p while L stays at or below zero across its interval marks dependence. The instrument is the hai probe in Bucket's bkt package: a frozen bank of 998 four-choice items across the seven canon branches, of which 68 are held out by an automated distractor review; sessions of 40 items in 20 pairs matched on tier and on whether the model got the pair's items right; a 20 second think window before the model's answer appears; no feedback until the retest; guess-corrected scores and a bootstrap over pairs for every interval. The learning side of the measurement is the minimum prerequisite learning problem: the catalog is a directed acyclic graph of concepts, a learner's state is a closed set of mastered concepts, and the least a learner must add to reach a target is the required set R(t, M), the target's prerequisite closure minus their mastery, a count proved minimal in Lean 4 under stated assumptions. Three rules will join the two sides, probe items drawn at the learner's frontier, R_p reported against the engine's predicted recall, and mastery updated from the solo half only; all three are design, since the probe code holds no mastery or FSRS logic today. The instrument is built and no probe has been retested, so this report carries no result on a person; the learning system's own evaluation, 57,060 enumerated planning cases with zero errors and a synthetic prediction experiment, is reported with its source. The report states the planned analysis, paired comparisons stratified by education level, a divergence hypothesis on how reliance on one model narrows the range of answers across a group, and the rule by which the scores decide which tasks Research OS hands to the model and which it keeps with the person.

**Решение:** -

---

### 867 · R7904

**Digital Adoption of Generative AI Tools: A Multi-Theory Model Linking Cognitive Load, User Perceptions, and System Attributes**

2026 · Sustainability · article · en · https://doi.org/10.3390/su18042076

The rapid diffusion of “(GenAI)” Generative Artificial Intelligence systems has reshaped everyday activities, yet their adoption remains uneven and cognitively demanding for many users. Existing research has largely relied on conventional technology acceptance models, providing limited insight into cognitive burden and GenAI-specific system characteristics. To address this gap, this study develops an integrated framework combining the Technology Acceptance Model, Cognitive Load Theory, and the DeLone and McLean Information Systems Success Model to explain GenAI adoption among ordinary users. Survey data from 1001 active GenAI users were analyzed using partial least squares structural equation modeling (PLS-SEM). The results indicate that all core technology acceptance relationships are statistically significant (p 0.35). The findings offer actionable insights for designing cognitively efficient, trustworthy, and sustainable GenAI systems.

**Решение:** -

---

### 868 · R7125

**NEVER-SKILLING IN MEDICAL EDUCATION: RISKS OF EARLY DEPENDENCE ON ARTIFICIAL INTELLIGENCE FOR CLINICAL REASONING**

2026 · Veredas do Direito Direito Ambiental e Desenvolvimento Sustentável · journalarticle, review, article · en · https://doi.org/10.18623/rvd.v23.20.004

Generative artificial intelligence (AI) and large language models (LLMs) have entered medical schools faster than the educational frameworks designed to govern them. Most of the debate has focused on deskilling, the loss of skills already acquired by experienced physicians. A less visible risk concerns learners who have not yet built those skills. Never-skilling describes the failure to develop foundational competencies, especially clinical reasoning, because AI performs the cognitive work before the learner has done it. Objective: To synthesize current evidence on never-skilling in medical education, its cognitive mechanisms, the empirical signals that support the concept and the educational strategies proposed to prevent it. Methods: Narrative review of articles indexed in PubMed/MEDLINE, Scopus, Web of Science and Google Scholar between 2012 and 2026, combining terms related to never-skilling, deskilling, mis-skilling, automation bias, cognitive offloading, clinical reasoning and medical education. Fifteen sources were selected for their conceptual relevance and methodological contribution. Results: The concept rests on established learning theory and on converging evidence from nonclinical and clinical settings. Unrestricted access to generative AI improved performance during practice but reduced independent performance once access was removed. Novice learners were more susceptible to plausible AI errors and showed poor confidence calibration. Automation bias affected clinicians at every level of experience, and the first real-world data on skill loss after routine AI exposure have emerged in endoscopy. Direct longitudinal evidence in medical trainees is still absent. Conclusion: Never-skilling is a plausible and preventable threat. Its prevention depends on sequencing AI after independent reasoning, supervising AI use explicitly, assessing learners without AI support and training them to detect AI errors.

**Решение:** -

---

### 869 · R7568

**Consequential Linkage in Generative AI-Supported Engineering Assessment**

2026 · Applied Sciences · journalarticle, article · en · https://doi.org/10.3390/app162311551

In generative AI (GenAI)-supported engineering assessment, fluent explanations may accompany computational outputs without establishing how those outputs bear on a technical claim. This study specifies consequential linkage as a task-bounded evidence rule within established evidence-centred and argument-based assessment approaches. The proposed procedure examines the relationship between a bounded engineering claim and a feature of a computational representation through four necessary conditions concerning technical interpretability, claim relevance, materiality and the visibility of a feature-specific response. Technical adequacy is considered separately. The resulting distinctions allow assessors to recognise criterion-grounded corroboration while identifying nonmaterial observations, unresolved consequential conflicts and technically incorrect interpretations. The specification draws on retained, de-identified teaching-case summaries from two undergraduate semiconductor-engineering contexts. Analytical comparisons based on students’ actual simulation experiments further illustrate the boundaries between different assessment outcomes. These materials demonstrate how the proposed distinctions can be applied to specified cases but do not establish independent assessor agreement or improvements in assessment practice. The procedure offers a basis for documenting claim-specific evidential judgements, providing targeted feedback and identifying when further assurance may be needed. Its conclusions concern the submitted evidence–claim relation rather than student authorship, unaided competence or AI dependence.

**Решение:** -

---

### 870 · R7928

**Students' Reliance on Artificial Intelligence in Completing Islamic Religious Education Assignments**

2026 · Proceeding ISETH (International Summit on Science Technology and Humanity) · article · en · https://doi.org/10.23917/iseth.6858

This study aims to synthesize the patterns of use, levels of reliance, ethical issues, and pedagogical implications of student reliance on AI in completing Islamic Religious Education (PAI) assignments, and to formulate practical implications for curriculum development, pedagogy, and educational policy in Islamic education in the digital era. This study uses the Systematic Literature Review (SLR) method, analyzing 37 empirical and conceptual articles published in 2021-2026. Articles were selected from a collection discussing AI in education, with a focus on the Islamic context. The synthesis process was conducted thematically to identify patterns of use, levels of reliance, ethical issues, and pedagogical implications. Two usage patterns were found: AI as a technical tool and as a source of religious content. The level of reliance varied from critical-instrumental to excessive. Ethical issues included violations of academic integrity, erosion of scholarly authority, threats to spiritual development, as well as algorithmic bias and data privacy. Pedagogical implications emphasized assessment transformation, the integration of critical AI literacy based on Islamic values, and strengthening the teacher's role as a moral guide. This study provides the first systematic map of AI reliance dynamics in PAI, where technical, cognitive, and spiritual dimensions intersect. The findings establish an evidence base for creating Islamic ethical guidelines, designing AI-resistant assessments, and strengthening the teacher's role as a moral guide and knowledge curator. It proposes integrating principles like ḥifẓ al-‘aql (intellect preservation), al-amanah al ‘ilmiyyah (knowledge trust), and maṣlaḥah (public benefit) as an essential normative framework to balance technological innovation with educational integrity.

**Решение:** -

---

### 871 · R7894

**Artificial intelligence and inclusion**

2026 · Artificial Intelligence in Social Work: Fundamentals for Theory and Practice · book-chapter · https://doi.org/10.3262/978-3-6965-0083-2_010

This article examines the potential, challenges, and risks arising from the development and dissemination of artificial intelligence for the inclusion of marginalised and disadvantaged people. The first part of the article develops a critical understanding of inclusion and exclusion as a necessary basis for a differentiated assessment of AI technologies. After a brief introduction to artificial intelligence as a promising, but also problematic technology, the second part of the article discusses the potential, challenges, and risks of artificial intelligence for the inclusion of marginalised and disadvantaged people. A distinction is made between the technological, welfare state, individualised, and common good-oriented levels of analysis of the effects of AI technologies on inclusion. In the discussion section, recommendations are formulated for the ethically, socially, and practice-oriented sensitive development and implementation of inclusive AI technologies.

**Решение:** -

---

### 872 · R8202

**The impact of AI on EFL learning motivation: boon or bane?**

2025 · Communities in ADDI (University of the Basque Country) · dissertation · es

[EN] The incorporation of artificial intelligence (AI) into education has gained growing scholarly interest, specifically its effects on learner motivation in the context of English as a Foreign Language (EFL). Though AI tools like chatbots, adaptive learning systems, and automated feedback systems hold the potential to individualize learning and increase engagement, their effect on intrinsic as well as extrinsic motivation is controversial. The present study investigates the impact of AI-facilitated tools on EFL students' motivation in a private language school in Vitoria-Gasteiz, Spain. The research employed a mixed-methods approach, comprising a 36-item Likert-scale and open-question questionnaire filled in by 70 EFL students aged 16 to 21 with proficiency levels ranging from B2 to C1. It examined learners' attitudes, frequency of AI tool use, advantages, and perceived issues regarding AI use in language learning. Quantitative data was analysed to identify trends in motivation and tool usage, while qualitative responses offered a more profound understanding of students’ subjective experiences and reservations. The findings indicate that students acknowledge the functional advantages of AI tools, especially concerning grammar correction, vocabulary enrichment, and immediate feedback, which can augment extrinsic motivation and render language practice more accessible and enjoyable. Nevertheless, AI was not perceived as a principal motivator for continuous language learning. Most participants reported incidental, task-specific AI use, with a preference for traditional approaches and teacher interaction for deeper learning and cultural immersion. Although gamified features and adaptive feedback supported short-term motivation, concerns were raised regarding overreliance on AI, reduced critical thinking, and reduced intrinsic motivation. Ethical issues, such as data privacy and the risk of dehumanizing the learning experience, were also mentioned. The results indicate that AI tools are perceived as useful complementary tools, not substitutes for human teachers, who play a critical role in building motivation, offering emotional support, and contextualizing language learning. This research highlights the need to integrate AI thoughtfully, so that it enhances pedagogical practice without compromising learner autonomy and creativity. In conclusion, while AI holds much promise to enhance EFL learning by tailor-made assistance and increased accessibility, its motivational impact is contingent on ethical, balanced, and pedagogically enlightened integration. The findings provide actionable recommendations for educators who wish to utilize AI for supplementing, rather than substituting, the motivational and developmental needs of language learners.

**Решение:** -

---

### 873 · R8423

**Ο Σημασιολογικός Ιστός και η Συμβολή του στην Ηλεκτρονική Μάθηση**

2015 · Επιστημονική Επετηρίδα Παιδαγωγικού Τμήματος Νηπιαγωγών Πανεπιστημίου Ιωαννίνων · article · el · https://doi.org/10.12681/jret.8680

Ο σημασιολογικός ιστός αποτελεί την επέκταση του σημερινού παγκόσμιου ιστού με τεχνολογίες oι οποίες εμπλουτίζουν τις πληροφορίες, που αναρτώνται στο διαδίκτυο με συμβατική σημασιολογία. Η βασική του αρχή είναι ότι, σε ένα κοινό και διαλειτουργικό πλαίσιο αναπαράστασης των δεδομένων, τα οποία ορίζονται με τρόπο κατανοητό, τόσο από τους ανθρώπους όσο και από τους ηλεκτρονικούς υπολογιστές, η πληροφορία που παρουσιάζεται στο χρήστη αποκτά δομή και νόημα. Η παρούσα εργασία στοχεύει, τόσο στην παρουσίαση και στην ανάδειξη της χρησιμότητας του σημασιολογικού ιστού στο πλαίσιο της ηλεκτρονικής μάθησης μέσω της επισκόπησης της σύγχρονης βιβλιογραφίας, όσο και στην προβολή των απόψεων των φοιτητών του Παιδαγωγικού Τμήματος Νηπιαγωγών του Πανεπιστημίου Ιωαννίνων σχετικά με το σημασιολογικό ιστό.

**Решение:** -

---

### 874 · R8341

**Teaching Tip Incorporating AI Tools Into Database Classes**

2025 · Journal of Information Systems Education · article · en · https://doi.org/10.62273/gkzi2477

This teaching tip explores the integration of AI tools into database education. The author describes how instructors can use AI tools to prepare teaching materials and how students can use AI to facilitate database development. The teaching tips provided encompass both course-level objectives and assignment-specific strategies. The inclusion of AI prompts and the comprehensive coverage of tasks indicates an integrated approach to enhancing overall course delivery while providing specific guidance on individual assignments. Surveys and email interviews with students revealed positive feedback regarding the AI-integrated assignments. Students found AI tools helpful for learning database concepts, developing databases, understanding SQL code, and improving their problem-solving and critical thinking skills. Additionally, students expressed a desire for further learning in prompt engineering and better communication with AI tools. Although student feedback is positive, educators must also consider challenges such as over-reliance on AI and the need to train students in critical thinking and problem-solving skills. Designing assignments that require reflections and detailed documentation of the problem-solving process could be an effective approach. The detailed process and associated materials in the appendices provide useful resources for instructors who want to incorporate AI tools into their database courses.

**Решение:** -

---

### 875 · R7215

**CHATGPT USAGE AND ITS IMPACT ON EARLY CHILDHOOD EDUCATION: OPPORTUNITIES, CHALLENGES, AND FUTURE IMPLICATIONS**

2026 · article · en · https://doi.org/10.66857/2663

Advancements in artificial intelligence (AI) and technologies have dramatically transformed how educators and learners in educational institutions approach teaching, learning and child engagement, especially in early childhood education (ECE). ChatGPT, a new interactive conversational AI application, is another tool that has been gaining traction because of its ease of use, potential to enhance individualized learning experiences for young children, and accessibility. While the educational opportunities that AI brings to learning are promising, there are significant concerns about children's cognitive dependence, emotional development, ethical exposure, decrease in human interaction, and readiness of teachers and parents for AI-integrated learning environments. There are many existing studies on the use of ChatGPT in contexts of higher education and technological efficiency, and few studies have focused on the lived experiences, perceptions, and emotional realities of using ChatGPT in early childhood settings. The purpose of this qualitative study was to understand the perceptions of educators, parents, and child development professionals about opportunities, challenges, and ramifications of the use of ChatGPT within early childhood education. A qualitative approach (interpretivist) was adopted to gather data from semi-structured interviews, focus group discussions, classroom observations and document analysis with early childhood teachers, parents, curriculum specialists, and educational psychologists. Thematic analysis was used to explore the collected data and discover common themes, meanings and interpretations in the participant stories. The results indicated there is great potential for ChatGPT to provide interactive learning, language development, creative engagement, personalized instruction, and educational accessibility. Participants acknowledged its potential for supporting storytelling, communication skills and child-centered digital learning experiences under the conditions of responsible use and under the guidance of a teacher. But there were also serious issues about emotional detachment, diminished social interaction, dependency on AI-based answers, ethical questions, misinformation, privacy issues and a loss of children's autonomous thinking and imaginative skills. The lack of age-appropriate AI policies and inadequate teacher preparation could also exacerbate developmental and pedagogical issues in early childhood settings, participants noted.

**Решение:** -

---

### 876 · R8175

**2025 7th International Conference on Computer Science and Technologies in Education, CSTE 2025**

2025 · 2025 7th International Conference on Computer Science and Technologies in Education Cste 2025 · conference review

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 877 · R7918

**Artificial Intelligence in English Language Education in Thailand: Research Trends, Pedagogical Roles, and Lifelong Learning Implications**

2026 · THAITESOL Journal · article · en

Although research on artificial intelligence (AI) in English language education has expanded rapidly, studies in the Thai context remain fragmented across isolated tools and small-scale interventions, limiting a coherent understanding of how AI is used and what it contributes to learner development. This study addresses this gap by examining the role of AI in English language education in Thailand with a focus on research trends, pedagogical applications, and implications for lifelong learning. Drawing on a systematic synthesis of 45 unique studies retrieved from Scopus, ERIC, and TCI databases and published between 2016 and 2025, the study analyses how AI has been integrated across educational levels and how it supports learning development and teaching practice. The findings indicate a clear increase in research output over time, particularly since 2023, reflecting growing interest in AI-enabled language learning. The use of AI is heavily concentrated in higher education, while primary, secondary, and non-formal learning contexts remain under-represented. In studies, AI is most used to support learning processes, provide practice and feedback, and facilitate self-directed learning. However, its pedagogical integration remains limited, and many applications function as supplementary tools rather than components of systematic instructional design. Within this pedagogical role, the findings also point to key challenges, including limited teacher readiness, students’ overreliance on AI, and ethical concerns related to academic integrity. From a lifelong learning perspective, AI shows strong potential to support continuous and autonomous language development, but current research does not fully reflect this larger educational goal. The study suggests that future efforts should prioritise pedagogically grounded integration, professional development, and expanded research in diverse educational contexts to better align AI use with national lifelong learning objectives.

**Решение:** -

---

### 878 · R7900

**AI as My Teaching Assistant: Exploring, Creating, and Reflecting on AI-Enhanced Teaching**

2026 · International Journal of Social Science Exceptional Research · journalarticle, article · en · https://doi.org/10.54660/ijsser.2026.5.6.18-28

Artificial Intelligence (AI) is transforming the educational landscape by introducing new opportunities for teaching, learning, assessment, and professional development. Generative AI tools have become increasingly accessible to educators, enabling the creation of educational resources, personalized learning activities, lesson plans, presentations, and assessment materials. This article explores the concept of AI as a teaching assistant through a reflective, practice-oriented perspective. It discusses how educators can explore AI technologies, develop innovative teaching resources, critically evaluate generated content, and integrate AI into teaching while maintaining professional responsibility. Drawing on educational literature and international guidance, the discussion highlights the potential of AI to support lesson preparation, differentiated instruction, student engagement, formative assessment, and teacher professional growth. Particular attention is given to the importance of prompt engineering, reflective practice, human oversight, ethical awareness, and digital literacy. The article also examines challenges associated with misinformation, algorithmic bias, data privacy, unequal technological access, and excessive dependence on AI-generated resources. A reflective framework is proposed to support responsible integration of AI into educational practice. The discussion argues that the educational value of AI depends not simply on technological capability but on teachers' ability to apply informed pedagogical judgment. AI should therefore be understood as a supportive educational partner rather than a replacement for human educators. By combining technological innovation with creativity, ethical awareness, and continuous professional reflection, teachers can use AI to develop more inclusive, engaging, and learner-centred educational experiences.

**Решение:** -

---

### 879 · R7778

**STUDENTS’ RELIANCE ON CHATGPT IN ENGLISH WRITING SKILL DEVELOPMENT: A CASE STUDY AT UNIVERSITAS MUSLIM MAROS**

2026 · Pendas Jurnal Ilmiah Pendidikan Dasar · journalarticle, article · en · https://doi.org/10.23969/jp.v11i4.70756

This study aimed to utilize ChatGPT in developing students' English writing skills at Universitas Muslim Maros and to identify the factors that influenced students' dependence on the technology. The research was conducted at Universitas Muslim Maros using qualitative methods through interviews with 10 participants. The results showed that students used ChatGPT at almost all stages of English writing, from ideation to final revision. This utilization was proven to help produce writing that was more structured, rich in vocabulary, grammatically accurate, and by academic standards. However, overuse led to negative impacts, such as decreased independence, weakened critical thinking skills, reduced comprehension of writing content, and anxiety when writing without technological assistance. Internal factors, such as lack of confidence, difficulty expressing ideas, and the drive to complete tasks quickly, as well as external factors, such as academic pressure, time constraints, and social influences, contributed to students' dependence on ChatGPT. Thus, although ChatGPT was effective in improving writing skills, its use needed to be balanced with strengthening writing independence and AI literacy so that students were able to write critically and independently

**Решение:** -

---

### 880 · R7489

**Developing Critical AI Literacy Through Student-AI Dialogue in Engineering Education**

2026 · Research Square · article, preprint · en · https://doi.org/10.21203/rs.3.rs-11184004/v1

Abstract The rapid integration of artificial intelligence tools into higher education has created a critical paradox: students engage with AI daily yet rarely develop the skills to evaluate, question, or challenge AI-generated content. This paper presents the Cognitive Bridge methodology — a pedagogical framework developed and implemented at the National Polytechnic University of Armenia (NPUA) over nearly two years of iterative research and classroom practice (2024– 2026) — designed to transform AI from a passive answer-generator into an active cognitive challenge for engineering students. Grounded in Bloom's Revised Taxonomy and Vygotsky's Zone of Proximal Development (ZPD), the methodology positions AI as a deliberately imperfect cognitive partner whose errors and limitations become the productive substance of learning. Over a four-week quasi-experimental intervention involving approximately 150 engineering students, participants progressed from intuitive AI use (Week 1 baseline) through guided error-detection and critical questioning (Weeks 2–3) to independent AI auditing (Week 4). Findings are supported by a parallel anonymous survey of N=149 engineering students on AI ethics awareness, revealing moderate AI literacy (Q10: M=3.29/5; Q11: M=3.34/5) alongside critically low knowledge of the EU AI Act (Q12: M=2.27/5). Qualitative thematic analysis identified three dominant themes: AI dependency as the primary ethical concern, university responsibility for structured instruction, and spontaneous student recognition of the Cognitive Bridge instruction in anonymous surveys. Results suggest that structured, longitudinal AI-challenge pedagogy significantly develops critical thinking, verification habits, and ethical awareness, offering a scalable, low-cost model applicable across diverse institutional contexts.

**Решение:** -

---

### 881 · R8089

**Automating postmarketing pharmacovigilance with large language model agents**

2026 · openRxiv · posted-content · https://doi.org/10.64898/2026.11.10.26367711

Postmarketing pharmacovigilance relies on spontaneous adverse event reporting and labor-intensive observational studies, which suffer from underreporting and delayed risk detection. Large language model (LLM) agents could automate real-world evidence generation, but generalist agents make ad hoc analytical decisions that compromise epidemiological validity and reproducibility. Here we present MedCheckpoint, a multi-agent LLM system for automated postmarketing pharmacovigilance. MedCheckpoint grounds each analytical stage in a curated, source-traceable medical knowledge base, locks core study-design parameters before execution, performs patient-level analyses with human-written deterministic statistical tools, and enforces checkpoint rules that abort infeasible analyses, with optional human-in-the-loop review. We evaluated MedCheckpoint using a 54-question benchmark on a dual-purpose simulated electronic health record (EHR) testbed of 2.7 million individuals, designed with reliable clinical signals to evaluate routine analytical accuracy alongside spurious signals to stress-test system rigor. Across the benchmark, MedCheckpoint outperformed two coding-agent baselines in report quality across five dimensions rated by three independent LLM judges (overall means 4.81-4.88 versus 4.25-4.55 and 4.02-4.29) and yielded higher run-to-run consistency (mean within-question standard deviation 0.116-0.186 versus up to 0.440). Crucially, while baselines failed on up to 2 of 21 runs when handling infeasible comparisons or unmeasurable outcomes, MedCheckpoint produced no misleading failures across all seven stress-test trap questions with known data limitations. MedCheckpoint enables reliable, auditable, and scalable pharmacovigilance analysis.

**Решение:** -

---

### 882 · R8007

**From Cognitive Augmentation to Learning Alienation: A Conceptual Framework of Generative AI Overdependence in Higher Education**

2026 · International Theory and Practice in Humanities and Social Sciences · article · en · https://doi.org/10.70693/itphss.v3i5.702

A polished assignment reveals little about what its author has learned. This conceptual article examines university students' relationship with academic work when generative artificial intelligence (GenAI) takes on part of it. Through purposive theory synthesis, it connects alienation with distributed cognition, self-regulation, and automation research. Delegating execution differs from delegating evaluation; either can support learning when the activities needed to develop the intended capability remain. Overdependence denotes persistent reliance despite demands or feedback calling for greater participation. The framework distinguishes four forms of estrangement: from reasoning, intellectual direction, developmental meaning, and warranted responsibility for an attributed contribution. Each requires the learner's experience and corroborating evidence, not simply usage counts, dependency scores, or assisted–unaided performance gaps. Nine propositions examine conditional pathways while allowing prior alienation, shared institutional causes, and recovery. The research agenda separates capability from learning relations and compares competing temporal explanations. Teaching proposals center on accessible explanation, revision, and transfer. The framework and its evidence rules remain unvalidated; they are not diagnostic criteria.

**Решение:** -

---

### 883 · R8217

**Percepciones de futuros docentes y pedagogos sobre uso responsable de la IA. Un instrumento de medida**

2025 · RIED Revista Iberoamericana de Educación a Distancia · article · es · https://doi.org/10.5944/ried.28.2.43288

Este estudio presenta la validez y fiabilidad en la creación de un instrumento diseñado para evaluar las percepciones de docentes y pedagogos en formación hacia la integración de la Inteligencia Artificial en tareas relacionadas con su profesión docente, teniendo en cuenta factores intrínsecos como la actitud hacia su uso responsable, el nivel de creatividad en la creación de material didáctico con estas herramientas, el disfrute asociado en el uso de estas herramientas, y el nivel de ansiedad al enfrentarse al aprendizaje de esta tecnología emergente en su formación académica y su relevancia en su futuro mercado laboral. Fue utilizado un diseño no experimental ex post facto a través de encuestas con un muestreo no probabilístico por conveniencia, con un total de 548 docentes y pedagogos en formación de facultades de Ciencias de la Educación del territorio español. Para la elaboración del instrumento, se utilizaron medidas de fiabilidad y validez. Respecto a la fiabilidad, fueron utilizados los índices Alfa de Cronbach, Coeficiente Spearman-Brown, Dos Mitades de Guttman y fiabilidad compuesta. Respecto a la validez, se utilizaron la validez de comprensión, constructo, convergente y discriminante. Los resultados demostraron una fiabilidad altamente satisfactoria, y en términos de validez se observó un buen ajuste del modelo. La versión final del instrumento consta de 25 ítems clasificados en cinco factores latentes.

**Решение:** -

---

### 884 · R7008

**11th China National Conference on Big Data and Social Computing, BDSC 2026**

2026 · Communications in Computer and Information Science · conference review

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 885 · R8195

**EVALUATING THE USE OF LARGE LANGUAGE MODELS IN PROGRAMMING COURSES: A COMPARATIVE STUDY**

2025 · EDULEARN proceedings · conference-paper · en · https://doi.org/10.21125/edulearn.2025.0530

Artificial intelligence (AI) is reshaping the landscape of higher education, particularly in programming courses. The emergence of large language models (LLMs) like ChatGPT and Copilot has significantly altered how students engage with learning materials, extending the diversity of sources of assistance to include AI-driven tools alongside official documentation and community forums. While these technologies provide immediate and interactive support, they also introduce new challenges regarding academic integrity, problem-solving autonomy, and the critical assessment of AI-generated content. As educators, adapting teaching methodologies to incorporate AI effectively without undermining fundamental learning objectives is crucial. This pilot study investigates the impact of generative AI on programming education by comparing AI-assisted learning with traditional methods. Conducted in an undergraduate programming course, the project aims to identify possible differences in students' comprehension and efficiency. The intervention consisted of a structured classroom experiment where students were randomly divided into two groups: one using conventional resources such as course materials, online forums, bibliography and documentation, and another relying exclusively on AI assistance for problem-solving. After providing a brief introduction on how to efficiently use each kind of resource, a set of programming exercises were completed under controlled conditions, with pre- and post-intervention assessments used to measure learning gains and efficiency in task completion. Complementary questionnaires were also used to quantify self-perceived competence in using AI tools and student preferences towards each methodology. The results indicate that students using AI assistance achieved a significantly higher learning gain compared to those using traditional resources. Additionally, the AI-assisted group demonstrated improved efficiency, completing the programming exercises in 16% less time than the control group, on average. These findings suggest that generative AI can facilitate more rapid task completion while enhancing conceptual understanding. Beyond performance metrics, student perceptions of AI integration in learning were largely positive. Participants in the AI-assisted group reported higher satisfaction and a stronger sense of engagement compared to their peers in the traditional group. In addition, most students expressed a preference for AI-based assistance over bibliography and other online resources, only surpassed by the use of course materials. On the other hand, qualitative feedback also highlighted concerns about over-reliance on AI-generated solutions. Despite the limitations of the study, the results underscore the need for a balanced integration of AI into programming education. While these technologies can serve as powerful learning aids, their use should be carefully designed to reinforce problem-solving skills rather than replace them. This work contributes to the ongoing discussion on AI in education, offering insights into how generative AI can be harnessed effectively to improve learning outcomes while maintaining the integrity of foundational programming instruction.

**Решение:** -

---

### 886 · R7212

**Database resources of the National Genomics Data Center, China National Center for Bioinformation in 2027.**

2026 · Nucleic acids research · journal article, journalarticle · eng · https://doi.org/10.1093/nar/gkag1081

The National Genomics Data Center (NGDC), as part of the China National Center for Bioinformation (CNCB), provides a family of database resources and web services to both academic and industrial communities worldwide. Given the rapid growth of multi-omics data and the intrinsic dependence of artificial intelligence on high-quality curated data, CNCB-NGDC continues to enhance data integrity, usability, and accessibility, facilitate knowledge discovery, and support data-driven research. Over the past year, CNCB-NGDC has expanded and updated its core database resources and strengthened data exchange and sharing with international collaborators. Thirteen new resources have been released, covering genome and variation (HLA and NMVR), health and disease (PWAS Atlas, CoVAR-KG, HONOR, IBDkb, and MTB-ImmunogenKG), biodiversity and biosynthesis (iCellOmics, iPangolin, SesbaniaOmics, and Vita Taxonomy), and tools (π-OmicsKit and DeepSeMS). All resources and services are publicly accessible at https://ngdc.cncb.ac.cn.

**Решение:** -

---

### 887 · R7072

**Pengaruh Pemanfaatan ChatGPT Terhadap Kemampuan Menulis Esai Akademik Mahasiswa Pendidikan Bahasa Indonesia**

2026 · Jurnal Ilmu Ekonomi, Pendidikan dan Teknik · article · en

The rapid development of Artificial Intelligence (AI) has significantly transformed various sectors, including higher education. One of the most widely adopted AI technologies in academic activities is ChatGPT, a generative language model capable of producing text, providing feedback, and assisting users in composing different forms of writing. The emergence of ChatGPT presents both opportunities and challenges in academic writing instruction, particularly for Indonesian Language Education students who are expected to demonstrate critical, argumentative, and communicative writing skills. This study aims to examine the effect of ChatGPT utilization on the academic essay writing skills of Indonesian Language Education students. A quantitative approach with a correlational survey design was employed. The study involved 120 students selected through purposive sampling. Data were collected through a ChatGPT usage questionnaire and academic essay assessments based on content quality, organization, argumentation, language use, and citation accuracy. Data were analyzed using descriptive statistics and simple linear regression. The findings indicate that ChatGPT utilization has a positive and significant effect on students’ academic essay writing skills. The use of ChatGPT helps students develop ideas, organize essays, improve grammar, and enhance textual coherence. However, excessive dependence on ChatGPT may reduce originality and critical thinking abilities. Therefore, the use of ChatGPT should be accompanied by digital literacy, academic integrity, and information evaluation skills to ensure its effective and responsible integration into academic writing instruction.

**Решение:** -

---

### 888 · R8083

**The Dark Side of Generative AI in Higher Education: Students’ Perceived Experiences of GenAI Dependency, Academic Motivation, and Critical Thinking**

2026 · Artificial Intelligence Advances in Education · journalarticle, article, journal-article · en · https://doi.org/10.66818/aiaie.v1i2.937

Generative artificial intelligence (GenAI) tools such as ChatGPT, Copilot, and Gemini have become part of university life, prompting questions about how habitual reliance may shape students' learning experiences. This qualitative study explores how university students describe GenAI dependency and perceive its relationship with academic motivation and critical thinking. We define GenAI dependency as a habitual pattern of turning to GenAI before making an independent attempt, progressively delegating a wider range of academic tasks, displacing effortful generation or evaluation, and feeling uneasy or less capable without the tool. This is distinct from frequent use, legitimate AI assistance, adoption, or cognitive offloading alone. We conducted semi-structured interviews with 22 undergraduate and graduate students from three faculties and analyzed the accounts using reflexive thematic analysis (Braun & Clarke, 2006, 2019). Six themes were developed: (1) drift from assistance to automatic reliance; (2) erosion of productive struggle; (3) a perceived shift from mastery toward performance and completion; (4) perceived retreat of independent critical-thinking practices; (5) ambivalence, guilt, and rationalization; and (6) conditions that participants associated with less dependency. The contribution is not a claim that GenAI dependency causes measurable cognitive or motivational decline. Rather, the interviews offer a context-sensitive account of how students narrate the development of reliance, how they connect it with motivation and checking practices, and what they identify as potential buffers. These findings are exploratory and based on a small, purposively selected sample at one institution; they should not be generalized as prevalence estimates or causal evidence. The implications concern process-oriented assessment, explicit AI-use guidance, AI literacy, and opportunities to demonstrate unaided reasoning.

**Решение:** -

---

### 889 · R7780

**Pengaruh Ketergantungan Penggunaan AI (Artificial Intelligence) terhadap Motivasi Belajar Peserta Didik SMP**

2026 · Journal of Education Informatic Technology and Science · article · id · https://doi.org/10.37859/jeits.v8i2.12603

Pemanfaatan kecerdasan buatan (Artificial Intelligence/AI) dalam pembelajaran menunjukkan peningkatan signifikan dan turut memengaruhi dinamika motivasi belajar siswa. Teknologi ini memberikan kemudahan akses informasi, namun berpotensi menimbulkan ketergantungan yang memengaruhi kemandirian belajar. Penelitian ini bertujuan menganalisis hubungan antara ketergantungan penggunaan AI dengan motivasi belajar peserta didik kelas VII SMP menggunakan pendekatan kuantitatif dengan desain survei korelasional. Sebanyak 123 siswa dipilih sebagai responden melalui teknik proportional random sampling. Data dikumpulkan melalui angket skala Likert dan dianalisis menggunakan statistik deskriptif, uji korelasi Pearson, serta regresi linear sederhana. Hasil menunjukkan ketergantungan AI berada pada kategori sedang (M = 13,59; SD = 3,37) dan motivasi belajar pada kategori sedang hingga tinggi (M = 16,98; SD = 3,09). Uji korelasi Pearson mengonfirmasi hubungan negatif yang signifikan antara kedua variabel (r = −0,401; p < 0,05), dengan persamaan regresi Y = 21,96 − 0,37X dan koefisien determinasi 16,1%, menunjukkan bahwa setiap peningkatan satu satuan ketergantungan AI berkorelasi dengan penurunan motivasi belajar sebesar 0,37 poin.

**Решение:** -

---

### 890 · R8104

**Shared roots, national divides: Mapping the commercial data supply network for large language models**

2026 · review

The structure of data supply chains for large language model (LLM) developers has not been analysed, limiting our understanding of critical dependencies in LLM supply chains. We reconstructed the commercial supply network from multiple public sources to assess risks from shared dependence and trace cross-border sourcing patterns. In our framework, research agents actively traced supply ties from both developers and suppliers, guided by an initial ontology of entities and relationships derived from a systematic scoping review of 341 works. We then applied ontology-based extraction, hierarchical attribution, entity resolution and independent source verification to the retrieved evidence, identifying 1,950 typed supply relationships among 1,386 nodes. These transactions yielded the first network-wide map of the main flows of data, annotation labour and models. Network analysis showed that leading developers, including OpenAI, Google and Anthropic, shared direct data and labour suppliers more extensively than expected given the number of trading partners on each side. Faulty inputs at a shared supplier could thus affect several LLMs, and contamination could spread downstream via model reuse. Community detection without geographic labels revealed clusters along national lines, the two largest centred on US and Chinese firms. Domestic labour and in-house or equity-linked sourcing were more common in mainland China, while US developers relied more on independent suppliers and overseas labour. Among the main communities, direct ties between US and Chinese firms were sparse. US firms mainly provided model access to Chinese buyers, while Chinese firms mainly supplied data or annotation to US buyers. The network not only offers a system-wide view of commercial data supply, its shared risks and geopolitical structure but also gives regulators a tool to set priorities and choose oversight methods.

**Решение:** -

---

### 891 · R8445

**社会主义中级阶段论——自动化时代的卸载危机与意识革命的必然性**

PhilPapers (PhilPapers Foundation) · article · zh

社会主义初级阶段的核心社会价值——公有制物质追求——在取得巨大成就后，面临两重自身无法解决的矛盾。在技术维度上，AI 自动化使物质生产不再依赖人类劳动，公有制物质追求失去其原有的物质基础；同时 AI 对认知操作的接管引发系统性"卸载"——被动的、无批判的 AI 依赖使神经活动低于 BCM阈值，触发长时程抑制（LTD），导致突触弱化。这是神经组织的物理变化，不是道德松懈。本文以"卸载四层"为分析框架，论证当下 AI 量级下认知卸载已开始发生（第六章提供多重实证信号：蔡颖蔚与陈茁基于 10964 份样本的 U 型关系、Yang 等β=0.570、李孟璠 76.28%脱离 AI 后学习障碍率、芬兰 MHI-5 追踪数据、日本 146 万蛰居族样本），中级阶段是这些信号在量级提升条件下的逻辑结果——同一机制，从局部覆盖扩展到全面覆盖。在社会价值维度上，公有制物质追求在完成消灭物质匮乏、建立公有制基础、实现生产力第一次飞跃的历史使命后，作为"遗产社会价值惯性"留在社会意识中，不会自动退场（恩格斯："传统是一种巨大的保守力量"）。社会存在已变为丰裕，社会意识却仍以物质生产为轴心定义贡献与尊严——这不是资本主义残余，而是初级阶段自身成功的遗产。"遗产不是敌人，遗产是功臣需要退休。"两重矛盾的叠加，构成了社会主义中级阶段的主要矛盾：AI 带来的卸载和遗产意识与人全面自由发展之间的矛盾。这一矛盾不会自动解决——遗产社会价值通过教育这一认可基础设施锁死了人的认可方式：教育中"社会化价值观"这一步注入的社会价值内容被锁定在"以物质生产为中心"，产出的是利益认可（"你创造了多少物质价值"），三观认可回路被误用，人无法自觉到需要转向"以意义生产为中心"。因此需要一个独立的、自觉的历史阶段来完成过渡——社会主义中级阶段。中级阶段的双重任务是：在物质生产领域完成从"按劳分配"主导向"按需分配"主导的转移；在精神生产领域发动意识革命——清理遗产社会价值，将"社会"价值的纯粹形式（人与人的社会关系本身，而非任何手段性的物质中介）重新注入认 可基础设施，使三观认可回路恢复正确输入，产出以"纯真三观认可"为标志的革命主体。本文严格区分两条论证路线：主论证立足于当下数据驱动型 AI 引发的认知卸载，推导中级阶段的必然性；自由意志 AI 讨论仅作为平行推演，不构成理论地基。刘慈欣《赡养上帝》为本文提供了初始思想火花，在第二章中作为辅助性思想实验帮助读者直观理解退化过程，但不承担论证功能。核心结论：中级阶段不是对初级阶段的否定，而是初级阶段在其自身成功中必然延伸出的历史环节——是中国特色社会主义在生产力质变时代的自觉演进。本文引入的核心概念包括认知阶级、意识私有论、意义生产、卸载四层与意识革命。The core social value of the primary stage of socialism — public-ownership material pursuit — faces two self-generated contradictions after its historic success. At the technical level, AI automation renders material production increasingly independent of human labor, depriving public-ownership material pursuit of its material foundation; simultaneously, AI's takeover of cognitive operations triggers systematic "offloading" — passive, uncritical AI reliance causes neural activity to fall below the BCM threshold, triggering LTD and synaptic weakening. This paper's "four-layer offloading" framework demonstrates that cognitive offloading is already occurring at current AI scales (Chapter 6 provides multiple empirical signals: Cai & Chen's U-shaped relationship based on 10,964 samples; Yang et al.'s structural equation model with beta=0.570; Li's finding that 76.28% of students experience learning difficulties after disengaging from AI; Finland's MHI-5 longitudinal data; Japan's 1.46 million hikikomori samples). The intermediate stage is the logical result of these signals under quantity escalation — the same mechanism, from partial to full coverage. At the social-values level, public-ownership material pursuit, having completed its historical mission — eliminating material scarcity, establishing public ownership, achieving the first leap in productive forces — persists as an "inherited social-value inertia" in social consciousness and does not automatically retire (Engels: "tradition is a great conservative force"). Social being has become abundant, yet social consciousness still defines contribution and dignity with material production as its axis — this is not a capitalist remnant, but the legacy of the primary stage's own success. The convergence of these two contradictions constitutes the principal contradiction of the socialist intermediate stage: the contradiction between AI-driven offloading and inherited consciousness on one side, and the comprehensive free development of human beings on the other. This contradiction will not resolve itself — inherited social values lock down the mode of recognition through education as the infrastructure of recognition: the "socialized values" step in education continues to inject "material production as the center" as its content, producing interest-based recognition ("how much material value did you create"), misusing the three-views recognition circuit, and preventing people from becoming conscious of the need to shift toward "meaning production as the center." Hence an independent, conscious historical stage is required to complete the transition — the socialist intermediate stage. Its dual task: in the material production sphere, complete the shift from "to each according to their labor" to "to each according to their needs"; in the spiritual production sphere, launch a consciousness revolution — clearing inherited social values and reinjecting the pure form of "social" value (human social relations themselves, not any instrumental material intermediary) into the recognition infrastructure. This paper strictly distinguishes two lines of argument: the main argument proceeds from cognitive offloading triggered by current data-driven AI to deduce the necessity of the intermediate stage; the discussion of free-will AI is a parallel deduction only and does not constitute the theoretical foundation. Liu Cixin's "Taking Care of God" provided the initial intellectual spark and serves in Chapter 2 as a supplementary thought experiment to help readers intuitively grasp the degradation process, but bears no argumentative function. Core conclusion: the intermediate stage is not a negation of the primary stage, but a historical link necessarily extending from the primary stage's own success — the self-conscious evolution of socialism with Chinese characteristics in an era of qualitative transformation of productive forces

**Решение:** -

---

### 892 · R7413

**Technical Debt Risks in AI-Assisted Software Development: Insights from Practitioners**

2026 · arXiv · preprint/article, review, preprint · en · https://doi.org/10.48550/arxiv.2611.15310

AI coding assistants increasingly support software development, raising concerns about technical debt associated with AI-generated code and development practices. We investigate these concerns through a sequential mixed-methods study involving 137 survey respondents and 20 follow-up interviews with software professionals in Bangladesh. Drawing on ten established technical debt dimensions, we examine perceived risks, contributing circumstances, maintenance consequences, validation practices, and developer understanding. Respondents expressed the strongest concerns about People Debt (73.0\%), Management Debt (70.1\%), and Architecture Debt (68.6\%), suggesting that risks extend beyond code quality. Participants associated ambiguous requirements, insufficient project context, and unrequested AI-generated changes with architectural inconsistencies, rework, and maintenance difficulties. Their experiences revealed contrasting outcomes: AI assistance supported refactoring, maintainability improvements, and testing, but also introduced rework and context misalignment. Although 89.8\% reported regularly verifying AI-generated code, participants expressed concerns about AI dependence, reduced code understanding, and review effort. They also emphasized the need for stronger architectural awareness, requirements clarification, and validation support in coding assistants. Our findings suggest that managing technical debt risks requires attention to project context, implementation decisions, and developer understanding alongside generated code quality.

**Решение:** -

---

### 893 · R8359

**Effect of ChatGPT on Undergraduates’ Cognitive and Performance Skills of Database Management Learning**

2024 · International Journal of Engineering Education · article

_Аннотации нет — решайте по названию или ставьте `?`._

**Решение:** -

---

### 894 · R7189

**Do Consumers Dream of Digital Companions? Conceptualization and Validation of the Human–AI Empathy Scale (HAES)**

2026 · Research Square · preprint · en · https://doi.org/10.21203/rs.3.rs-10562955/v1

Abstract Consumers increasingly form what feel like social bonds with AI, yet little is known about whether or why they empathize with AI despite recognizing its artificial nature. We conceptualize human–AI empathy as consumers' tendency to cognitively understand, emotionally connect, and morally concern with AI agents. Drawing on mind perception theories and the literatures on empathy and anthropomorphism, we develop and validate the Human–AI Empathy Scale (HAES), comprising 22 items and 3 dimensions. Across three studies, we establish its reliability and convergent, discriminant, and nomological validity. We further show that tendency to anthropomorphism and mind perception are proximal antecedents of human–AI empathy, which in turn predicts satisfaction, AI attachment, willingness to pay, and forgiveness following AI service failure. HAES enables firms to segment consumers by empathic orientation toward AI, informing AI service design, targeted marketing, and strategies for cultivating enduring human–AI relationships.

**Решение:** -

---

### 895 · R7783

**Integrating AI Tools in Spanish Language Classroom: A Practical Analysis of Student Interaction, Challenges, and Pedagogical Strategies**

2026 · Management Analytics and Social Insights · article · en · https://doi.org/10.22105/masi.v3i1.90

The growing presence of Artificial Intelligence (AI) in foreign language teaching has opened up new possibilities for improved teaching methodologies and learners engagement. The paper presents a practical analysis of AI-powered tools in beginner-level Spanish language classrooms, drawn heavily from the author own classroom teaching experiences. It examines how students interact with AI-driven applications, challenges they face, and therefore strategies for its effective pedagogical integration. The study focuses at three key levels: 1) Student Interaction with AI Tools: It analyzes how learners use popular platforms such as Duolingo, ChatGPT and Google Translate for vocabulary building, grammar corrections, and conversational practice or solving a specific problem at hand, 2) Challenges and Limitations: It looks at the concerns such as too much dependence on AI-generated translations, error in automated responses, and the need for cultural and contextual nuances and 3) Pedagogical Strategies: It explores ways in which educators can integrate AI effectively to complement, rather than replace, traditional teaching methods. The classroom observations and the survey done with the learners highlighted both the benefits and the possible drawbacks of AI’s unregulated presence in language learning. The survey findings reinforced the educator’s classroom observation that while AI tools offer personalized learning experiences and instant feedback, they must be supplemented with human-led instruction. Balancing AI automation with meaningful student engagement is the key to ensure effective learning.

**Решение:** -

---

### 896 · R8189

**Large Language Model Usage Frequency and Self-Directed Learning Competence: Moderating of AI Literacy (SEM Analysis)**

2025 · Journal of Digital Contents Society · article · en · https://doi.org/10.9728/dcs.2025.26.8.2281

This study probed into how large language model (LLM) usage frequency affects university students’ academic self-efficacy and self-directed learning (SDL) competence within generative artificial intelligence (AI)-based learning environments. A total of 201 students participated in an online survey, with causal relationships among the variables being analyzed using structural equation modeling with bootstrapping. Results showed that LLM usage frequency significantly positively influenced both academic self-efficacy and SDL competence, while academic self-efficacy mediated the relation between LLM usage frequency and SDL competence. The moderating effect of AI literacy was nonsignificant, indicating that the influence of this form of literacy may be limited among learners with relatively high exposure to LLM. It is suggested that LLM use can enhance learner confidence and self-directed learning competence, and that there is a need to balance LLM usage frequency with strategies that foster critical artificial intelligence literacy to prevent over-reliance on LLMs and ensure effective learning outcomes.

**Решение:** -

---

### 897 · R7315

**Generative AI and the Future of Human Cognition: Cognitive Autonomy, Intellectual Dependency and Independent Thinking**

2026 · Research Square · preprint · en · https://doi.org/10.21203/rs.3.rs-12044999/v1

Abstract The effects of generative artificial intelligence (GenAI) on cognitive autonomy are not apparent when assisted performance alone is studied. This evidence map, systematic review and critical synthesis study cognitive offloading, intellectual dependency, metacognitive regulation, epistemic agency and independent thinking. The workflow identified 499 unique records and retained 177 workflow outputs by November 19, 2026. Because the complete screening funnel was not recoverable, these numbers are reported as workflow outputs, not independently verified eligibility counts. Evidence is organized by study design and outcome, distinguishing assisted performance, post-AI performance, retention, transfer and self-report. The literature suggests that GenAI improves access and speed and helps people to quickly complete a given task and that the conditions required for reconstruction and calibration and durable learning remain undetermined. There is considerable evidence that people are quickly adapting to an overreliance on GenAI, but there is very little evidence that GenAI causes neurophysiological decline. The five-Layer Model suggests intent in framing, scaffolding, distributing, delegating, verifying, and ultimately holding someone accountable. The synthesis supports intent in the design of workflow, practicality and sourcing, as well as metacognitive monitoring and equitable access to support. It balances accountability and accessibility and focuses on boundaries rather than technological rejection. Future work should prioritize longitudinal, preregistered, and experimental studies to test retention, transfer, calibration, sourcing, and other interventions.

**Решение:** -

---

### 898 · R7217

**Redesigning residency training with artificial intelligence: Implications for efficiency, quality, and workforce capacity.**

2026 · Journal of applied clinical medical physics · editorial · eng · https://doi.org/10.1002/acm2.70875

Workforce shortages and increasing clinical demands in Radiation Oncology and Medical Physics present challenges for maintaining high-quality residency training. This work presents a conceptual framework to evaluate the potential role of artificial intelligence (AI) in improving efficiency, scalability, and quality of residency education. Current teaching and learning modalities were categorized, and their relative contributions to training were estimated. Potential AI applications were mapped to these modalities, and the proportion of training that could be supported by AI was assessed. A simple conceptual model incorporating training time, AI-deliverable components (i.e., those potentially supported through direct interaction with AI systems), and dependence on direct human teaching was used to illustrate the potential impact on instructional effort. The potential effect of AI on educational quality was qualitatively evaluated, as well as limitations of AI for routine educational integration. AI applications were identified across multiple domains, including workflow-integrated feedback, simulation-based training, adaptive learning, and automated assessment. The largest potential impact was estimated in workflow-integrated, simulation-based, and self-directed learning environments. While reductions in direct human teaching effort were estimated to be modest, AI-enabled approaches were estimated to achieve substantial improvements in training quality, including increased feedback frequency, enhanced support for deliberate practice, and greater exposure to rare or high-risk scenarios. AI has the potential to enhance residency training by improving consistency, scalability, and educational quality. In the context of workforce constraints, the primary benefit of AI may be to augment training efficiency and reduce reliance on limited faculty resources while preserving the essential role of clinical experience.

**Решение:** -

---

### 899 · R7975

**Integración de la Inteligencia Artificial en Educación Superior: Desarrollo Docente y Autonomía Estudiantil**

2026 · Revista Científica Multidisciplinar G-nerando · journalarticle, article · en · https://doi.org/10.66473/rcmg.v7i2.1659

The integration of artificial intelligence (AI) in higher education presents opportunities and challenges for teacher professional development and student autonomy, particularly in English as a Foreign Language (EFL) instruction. This study aimed to explore the pedagogical implications of incorporating AI tools into university contexts, focusing on teaching practices and autonomous learning processes. An exploratory qualitative approach was adopted, involving 12 English language teachers and 30 undergraduate students at the A2–B1 proficiency levels at Universidad Agraria del Ecuador, in Guayaquil, Ecuador. Data were collected through semi-structured teacher interviews, student questionnaires, and classroom observations over four weeks. The data were analyzed using thematic analysis and source triangulation. The findings revealed that AI tools facilitated lesson planning, material adaptation, personalized feedback, and independent language practice. They also encouraged student participation and supported the development of self-regulated learning strategies. However, challenges were identified regarding teachers’ digital training, ethical considerations, disparities in technological competence, and excessive dependence on AI-generated responses. The study concludes that effective AI integration requires continuous teacher professional development, critical AI literacy, and pedagogical guidance that promotes responsible use. AI should be regarded as a complementary resource that strengthens teaching practices and student autonomy without replacing teachers’ pedagogical mediation.

**Решение:** -

---

### 900 · R7878

**Turning to ChatGPT for health: determinants of health-related LLM use among Internet users**

2026 · European Journal of Public Health · journal-article · https://doi.org/10.1093/eurpub/ckag169.404

Abstract Background Large language models (LLMs), such as ChatGPT, are increasingly used to obtain and interpret health information. However, it remains unclear whether health-related LLM use is driven mainly by health needs, digital engagement, or attitudes toward AI. This study aimed to identify determinants of health-related LLM use in adult Internet users. Methods We analyzed data from a nationwide quota-controlled online survey conducted among Internet users in Poland aged 18–65 years (N = 2,217). Health-related LLM use was assessed by the reported frequency of using ChatGPT or similar tools for health purposes and dichotomized as any use versus none. Hierarchical logistic regression was performed in three blocks: sociodemographic and health variables, digital engagement and e-health literacy (eHL), and AI-related attitudes. Results are presented as odds ratios (ORs) with 95%CI. The study was funded by the National Science Centre, Poland (Grant No UMO-2021/43/B/NZ7/02140). Results Overall, 47.8% of respondents reported any health-related LLM use. In the final model, younger age was associated with higher odds of use (OR = 0.97, 95%CI: 0.96–0.98 per year). Higher social media use was positively associated; respondents in the highest-use category had more than threefold higher odds of LLM use than non-users (OR = 3.73, 95%CI: 2.45–5.68). Greater eHL also increased the likelihood of use (OR = 1.33, 95%CI: 1.13–1.56). AI acceptance remained an independent predictor (OR = 1.31, 95%CI: 1.24–1.38), whereas AI-related fear was not significant. The final model showed moderate explanatory power (Nagelkerke R²=0.22). Conclusions Health-related LLM use is already common among adult Internet users and appears to be shaped mainly by digital engagement, eHL, and acceptance of AI. These findings suggest that LLMs are becoming part of everyday health information practices, highlighting the need for public health strategies that strengthen critical appraisal of AI-generated content. Key messages • Health-related use of ChatGPT and similar tools is already common among adult Internet users and is linked mainly to digital engagement and e-health literacy. • AI acceptance, rather than AI-related fear, independently predicts health-related LLM use, suggesting that positive orientation to AI may drive uptake.

**Решение:** -
