# COGS 150 — Lecture 05: What LLMs Understand

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture and accompanying reading examine whether Large Language Models (LLMs) and Neural Language Models (NLMs) "understand" language, focusing on two foundational cognitive domains: **Grammar/Syntax** and **Semantic Meaning (Affordances, Situation Models, and Negation)**. 
> - **Grammar & Syntax:** Evaluated via subject-verb agreement (Linzen et al., 2016) and multi-task syntactic suites (Hu et al., 2020; Hu et al., 2024), comparing empiricist statistical learning accounts against Chomskyan nativist theories (poverty of the stimulus). Findings show that while Transformer architectures excel at tracking structural dependencies, debates persist over whether models achieve true grammatical competence or rely on sophisticated surface-form probability matching.
> - **Meaning & Grounding:** Evaluated via physical object affordances (Glenberg & Robertson, 2000; Jones et al., 2026), entity tracking in situation models (Kim & Schuster, 2023), and logical negation processing (Ettinger et al., 2020). Empirical re-analyses reveal that while modern models like GPT-3 show partial sensitivity to non-obvious object affordances through distributional statistics alone, they fail to account for the full magnitude of human sensibility ratings. This leaves residual variance supporting **embodied cognition** frameworks—the view that true semantic understanding requires sensorimotor grounding in the physical world rather than purely disembodied linguistic data (Slides 1–105; Jones et al., 2026).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Cognitive Science Motivation & Evaluating LLMs (Slides 1–5)
- **Role of LLMs in Cognitive Science:** Language models serve as computational testbeds to assess the **sufficiency of language statistics** for human language behavior `(Slides 1–5)`. Researchers ask whether complex cognitive behaviors can be accounted for by purely statistical language exposure without bodies, physical interaction, or real-world agency.
- **Key Questions:** Evaluating emergent convergence in artificial neural architectures helps address fundamental debates: *Are humans special?* and *Are human cognitive faculties shaped by the computational nature of the task?* `(Slide 5)`

### Grammar, Nativism, and Statistical Learning (Slides 6–17)
- **The Nativist vs. Empiricist Debate:** 
  - **Nativist View:** Humans are genetically endowed with domain-specific, language-learning abilities (Universal Grammar) `(Slides 7–8)`. Championed by Noam Chomsky via the **Poverty of the Stimulus** argument `(Slides 8–10)`.
  - **Anti-Nativist (Empiricist) View:** Children acquire language using domain-general learning mechanisms applied to rich linguistic input and grounded experience `(Slides 13–15)`.
- **Chomsky's Poverty of the Stimulus Argument:** Formalized as: (a) Children learn language via domain-general rules or innate structure; (b) If using only domain-general rules, children could never learn anything lacking direct evidence; (c) Children *do* learn things lacking direct evidence; (d) Therefore, learning occurs without domain-general rules; (e) Consequently, knowledge is acquired through innate linguistic structure `(Slides 9–10)`.
- **Perceived Data Deficiencies in Child Input:** 
  - *Lack of negative evidence:* Parents rarely correct children's explicit ungrammatical utterances `(Slides 11–12)`.
  - *Degeneracy of quality:* Exposure to speech errors, disfluencies, and performance slips `(Slides 11–12)`.
  - *Idiosyncrasies:* Every speaker utilizes idiosyncratic variants `(Slides 11–12)`.
- **The Empiricist Counter-Proposal:** Statistical learning operating over rich linguistic input and rich embodied/social experience can induce abstract grammatical rules without innate domain-specific modules `(Slides 14–15)`. Language models provide a direct empirical testbed for this hypothesis `(Slide 16)`.

### Evaluating Syntactic Knowledge in LMs (Slides 18–38)
- **Evaluation Methodology (Surprisal & Minimal Pairs):** Models are trained on corpora (e.g., Wikipedia, child-directed speech) and evaluated using **minimal pairs** (e.g., grammatical: *"The author laughs"*; ungrammatical: *"The author laugh\*"*) `(Slides 18–24)`. If a model has learned a syntactic rule, its **surprisal** ($-\log_2 p(\text{token}|\text{context})$) should be significantly higher for ungrammatical sentences `(Slide 24)`.
- **Case Study 1 — Linzen et al. (2016):** 
  - Tested Long Short-Term Memory (LSTM) networks on subject-verb agreement across varying distances and intervening distractor nouns (`(Slides 25–28)`, e.g., *"The keys (to the cabinets) are on the table"*).
  - *Agreement Attraction Errors:* When singular subjects are followed by plural intervening nouns (or vice versa), error rates increase because the model is "misled" by the attractor `(Slides 27, 31)`.
  - *Findings:* LSTMs trained explicitly on supervised verb number prediction achieve >99% accuracy `(Slides 28–29)`. However, LSTMs trained purely via standard language modeling (predicting the next word) perform well when attractors $< 1$, but performance deteriorates significantly when number of attractors $\ge 1$ `(Slides 34, 36)`. They struggle with noun-noun compounds, ambiguous verbs, and complex subject identification `(Slide 35)`.
  - *Human Comparison:* Humans also exhibit agreement attraction errors in production (~15–20% in Bock & Miller, 1991), comprehension (~3–6% in Nicol et al., 1997), and acceptability judgments (~10–20% in Tanner et al., 2014) `(Slides 36–37)`.

### Advanced Syntactic Generalization & Architecture Effects (Slides 39–60)
- **Case Study 2 — Hu et al. (2020):** Evaluated state-of-the-art models across a suite of syntactic rules: Agreement, Licensing, Garden-path effects, Center embedding, Long-distance dependencies, and Syntactic clefts `(Slides 39–45)`.
  - *Syntactic Generalization:* Defined as producing surprisal values conforming to patterns in human psycholinguistic data `(Slide 47)`.
  - *Findings:* Clear architectural hierarchy: **Transformers (GPT-2-XL) > LSTMs > N-gram models (5-gram at chance)** `(Slides 48–51)`. Certain syntactic structures (e.g., negative polarity item licensing) are systematically harder for models than others (e.g., center embedding) `(Slide 49)`.
- **Case Study 3 — GPT-3, GPT-4, and the Grammar Debate (Slides 52–57):**
  - Dentella et al. (2023) prompted GPT-3 with explicit "Is this sentence grammatically correct?" questions and found severe failures on ungrammatical items due to a pervasive "yes" bias `(Slides 52–53)`. They argued LMs conflate corpus frequency and meaningfulness with formal grammaticality, refuting their status as cognitive models `(Slide 54)`.
  - Hu et al. (2024) responded by measuring surprisal on minimal pairs rather than explicit yes/no prompts, revealing that GPT-4 matches or outperforms human baseline grammatical generalization across categories `(Slides 55–57)`.
- **Theoretical Controversy:** Piantadosi et al. (2023) argue that LM success refutes Chomsky's nativism `(Slide 59)`. Counter-arguments emphasize confounding variables: inductive biases from neural architectures, massive training data scales (data hunger), and reinforcement learning from human feedback (RLHF) `(Slide 60)`.

### Understanding Language: Semantics, Affordances, and Situation Models (Slides 61–105)
- **Dimensions of "Understanding":** Understanding encompasses word feature extraction (similarity/concreteness), novel situation response, situation model tracking (entities, space, time, causation), and logical truth determination (negation, quantification) `(Slides 62–66)`. Theories of meaning include *Distributional Semantics*, *Grounded Semantics*, and *Logic-Based Semantics* `(Slides 67–71)`.
- **Case Study 1 — Affordances (Jones et al., 2022 / Jones et al., 2026):**
  - *Affordances:* An object's opportunities for action co-determined by agent and environment (Gibson, 1979) `(Slide 72; Jones et al., 2026 p. 1)`.
  - *Glenberg & Robertson (2000) Paradigm:* Scenarios where characters use objects for actions (e.g., *"After wading in the lake, Erik used his [shirt / glasses / towel] to dry his feet"*). Shirts afford drying (Afforded), glasses do not (Non-afforded), towels are canonically related (Related) `(Slide 74; Jones et al., 2026 p. 2)`.
  - *Jones et al. (2026) NLM Re-Analysis:* Tested BERT, RoBERTa, and GPT-3. Only **GPT-3 surprisal** showed a significant difference between Afforded and Nonafforded conditions (higher surprisal for non-afforded items) `(Slide 80; Jones et al., 2026 p. 3)`.
  - *Human vs. NLM Comparison:* While GPT-3 exhibits partial sensitivity to non-obvious affordances via distributional context matching (explaining ~$R^2 = 0.13$ of human variance), explicit **Affordedness Condition** accounts for a much larger share of human sensibility judgment variance ($R^2 = 0.34$) `(Jones et al., 2026 pp. 4–5)`. Residual variance indicates that distributional statistics alone cannot fully explain human affordance processing, supporting embodied cognition accounts `(Jones et al., 2026 pp. 5–6)`.
- **Case Study 2 — Situation Models & Entity Tracking (Kim & Schuster, 2023):**
  - Situation models represent events across *Space, Time, Entity, Motivation, and Causation* `(Slide 84)`.
  - Tested LLMs (GPT-3 base, GPT-3 SFT, FLAN-T5) on tracking objects moved across containers (e.g., box manipulation tasks) `(Slide 93)`.
  - *Findings:* Most models fail as the number of container operations increases; only fine-tuned GPT-3.5 (SFT) performs above random baseline when final states diverge from initial states `(Slide 94)`. Performance degrades rapidly with increased operational complexity `(Slides 94, 96)`.
- **Case Study 3 — Negation Processing (Ettinger et al., 2020):**
  - Evaluated BERT on logical negation using psycholinguistic stimuli (e.g., *"A robin is a \_\_\_"* vs. *"A robin is not a \_\_\_"*) `(Slide 99)`.
  - *Findings:* BERT does not treat "not" logically; its token predictions rely on semantic pattern-matching to the subject (predicting "bird" for both affirmative and negative robin sentences) `(Slide 100)`. Humans show similar shallow online processing (e.g., N400 amplitude modulations in Fischler et al., 1983) but make correct reflective offline judgments, highlighting a divergence in deep logical inference `(Slides 101–102)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Poverty of the Stimulus** | Chomskyan nativist argument asserting that children acquire complex linguistic rules (like grammar) that vastly outstrip the imperfect, degenerate, and lacking negative evidence present in their direct linguistic input, necessitating innate Universal Grammar `(Slides 8–12)`. |
| **Surprisal** | Information-theoretic metric defined as $-\log_2 p(\text{token} \mid \text{context})$, quantifying how unexpected a specific linguistic token is given its preceding (or surrounding) context in a language model `(Slides 19, 24, 77)`. |
| **Agreement Attraction Errors** | Psycholinguistic processing error where subject-verb agreement breaks down due to an intervening distractor noun (attractor) of a conflicting grammatical number (e.g., *"The keys (to the cabinet) is on the table"\*) `(Slides 27, 31, 36–37)` |
| **Syntactic Generalization** | The capability of an artificial language model to produce surprisal profiles across diverse syntactic constructions (center-embedding, licensing, clefts) that match human psycholinguistic behavior `(Slides 47, 57)` |
| **Affordances** | Gibsonian ecological concept defining the action possibilities offered to an organism by an object's physical properties combined with the organism's physical capabilities (e.g., using a shirt vs. glasses to dry feet) `(Slide 72; Jones et al., 2026 p. 1)` |
| **Distributional Hypothesis** | Linguistic and computational principle stating that words derive their meaning from the statistical contexts in which they co-occur within a language corpus ("You shall know a word by the company it keeps", Firth, 1957; Harris, 1954) `(Jones et al., 2026 p. 1)` |
| **Situation Model** | A multidimensional mental representation of a described event tracking five core situational dimensions: Space, Time, Entity, Motivation, and Causation `(Slide 84)` |
| **Symbol Grounding Problem** | The philosophical and cognitive challenge that abstract symbols in a purely formal computational system lack direct causal contact with the physical world, being defined solely in terms of other meaningless symbols (Harnad, 1990; Searle, 1980) `(Jones et al., 2026 p. 1)` |
| **Reporting Bias** | Statistical skew in text corpora where perceptually obvious features and canonical physical actions of everyday objects are rarely discussed explicitly because speakers take them for granted (Gordon & Van Durme, 2013) `(Jones et al., 2026 p. 2)` |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Input Linguistic Corpus"] --> B["Language Model Architecture"]
    
    B --> C["N-gram / Count Models"]
    B --> D["Recurrent Neural Networks / LSTMs"]
    B --> E["Transformer Models (BERT / GPT-3 / GPT-4)"]
    
    C -->|"Chance Performance"| F["Syntactic & Semantic Failure"]
    D -->|"High Subject-Verb Accuracy, Attractor Vulnerability"| G["Partial Syntactic Generalization"]
    E -->|"Strong Minimal-Pair Surprisal Profiles"| H["High Syntactic & Weak Affordance Sensitivity"]
    
    H --> I["Residual Variance in Human Sensibility"]
    I --> J["Embodied Cognition & Sensorimotor Grounding"]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#bbf,stroke:#333,stroke-width:2px
    style J fill:#bfb,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

- **Surprisal Calculation:**
  $$\text{Surprisal}(w_t) = -\log_2 P(w_t \mid w_1, w_2, \dots, w_{t-1})$$
  *Quantifies the unexpectedness of token $w_t$ given left-context history in autoregressive models like GPT-3 `(Slide 77; Jones et al., 2026 p. 3)`.*

- **Linear Mixed-Effects Model Specification (Jones et al., 2026):**
  $$\text{Sensibility} \sim \text{Condition} + \text{LogFrequency} + (1 \mid \text{Item}) + (1 + \text{Condition} \mid \text{Participant})$$
  *Used in Likelihood Ratio Tests to determine whether experimental condition (Afforded vs. Nonafforded) explains residual variance in human sensibility ratings above and beyond NLM surprisal and cosine distance baseline measures `(Jones et al., 2026 pp. 3–6)`.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Syntactic Generalization & Agreement Attraction
> In the evaluation of LSTM language models by Linzen et al. (2016), under what specific conditions did LSTM performance on subject-verb agreement deteriorate significantly, and what cognitive implication does this carry?
>
> > [!faq]- Click to reveal solution
> > **Answer:** LSTMs trained purely on standard language modeling objectives maintained high accuracy when zero agreement attractors were present, but error rates escalated significantly as the number of distractor nouns (attractors) between the subject and verb increased ($\ge 1$). This demonstrates that unsupervised language modeling statistics alone are insufficient for capturing complex, long-distance syntactic dependencies without targeted supervision, mirroring human susceptibility to agreement attraction errors (Bock & Miller, 1991).

> [!question] Drill 2: Distributional Semantics and Object Affordances
> According to Jones et al. (2026), did modern neural language models (specifically GPT-3) completely resolve the symbol grounding problem regarding object affordances raised by Glenberg & Robertson (2000)? Explain using statistical findings.
>
> > [!faq]- Click to reveal solution
> > **Answer:** No, they did not completely resolve it. On a weak interpretation, GPT-3 showed partial sensitivity, exhibiting significantly higher surprisal for non-afforded actions (e.g., using glasses to dry feet) than afforded actions (using a shirt), outperforming BERT and RoBERTa. However, on a strong interpretation, hierarchical regression showed that GPT-3 surprisal explained only about one-third ($R^2 = 0.13$) of the variance in human sensibility ratings, whereas experimental condition explained a much larger share ($R^2 = 0.34$). This residual variance indicates that human comprehension draws on embodied sensorimotor experience not captured by distributional statistics alone.

> [!question] Drill 3: Situation Models and Entity Tracking
> Describe the empirical findings of Kim & Schuster (2023) regarding how LLMs track entities in discourse-based situation models, and identify which model architecture successfully navigated container manipulation operations.
>
> > [!faq]- Click to reveal solution
> > **Answer:** Kim & Schuster (2023) tested LLMs (base GPT-3, SFT GPT-3, and FLAN-T5) on tracking objects moved across containers (e.g., determining final box contents after multiple operations). They found that when the final entity state differed from the initial state, base models performed at random baseline levels. Only fine-tuned GPT-3.5 with Supervised Fine-Tuning (SFT) performed above chance, though even SFT models degraded rapidly as operational complexity and the number of tracking steps increased.

> [!question] Drill 4: Negation Processing in Neural Networks
> How do models like BERT process logical negation in phrases such as *"A robin is not a \_\_\_"* compared to human behavioral and electrophysiological data (Ettinger et al., 2020)?
>
> > [!faq]- Click to reveal solution
> > **Answer:** BERT fails to treat the word "not" logically; its masked token predictions rely primarily on semantic pattern-matching to the subject category (predicting "bird" for both affirmative and negative robin sentences). Conversely, while humans exhibit shallow online processing signatures (such as N400 amplitude modulations driven by immediate feature overlap in Fischler et al., 1983), they successfully execute logical inferences and correct evaluations in reflective offline judgments.