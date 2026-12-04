# COGS 108 — Lecture 04: Data Ethics

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational ethical frameworks, professional obligations, and methodological checkpoints required for ethical data science, AI, and statistical practice. Moving beyond legal compliance, the curriculum outlines four universal ethical principles—**Autonomy**, **Beneficence**, **Non-malfeasance**, and **Justice**—and details an 11-point practical framework designed to prevent data science projects from causing harm, perpetuating algorithmic bias, or violating human privacy. Key case studies examine the downstream dangers of biased training data, opaque black-box models, proxy variables, and a lack of continuous model monitoring. Finally, the lecture contrasts historical medical codes with the National Academies' *Data Science Oath* and introduces operational preflight checklists (such as DEON) to ensure human-centric accountability.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Ethics & Core Universal Principles
- **Definition of Ethics:** Moral principles governing human behavior or the conduct of specific activities `(Slides 1–2)`.
- **Universal vs. Contested Principles:** While absolute universal consensus is elusive, four modern ethical principles have withstood rigorous philosophical and practical scrutiny `(Slide 3)`:
  - **Autonomy:** Respecting other people's self-determination and right to make informed choices.
  - **Beneficence:** Actively doing good for others when possible.
  - **Non-malfeasance:** The absolute obligation not to harm others. *Note:* Intent is not required for malfeasance; harms, benefits, and equity are subjective, leading reasonable people to disagree `(Slide 3)`.
- **Professional Ethics Precedents:** Medical practitioners operate under the *Hippocratic Oath*, which demands doing no harm, preserving patient privacy, acknowledging limitations ("saying I don’t know"), and maintaining obligations to all human beings `(Slide 4)`. Data science faces analogous challenges regarding scale, opacity, and real-world societal impact `(Slides 5–44)`.

### Defining Ethical Data Science
- **Core Definition:** Data science pursued equitably, with strict respect for privacy and consent, designed specifically to avoid causing undue harm `(Slide 8)`.
- **Systemic Problems:** 
  - Commercial and organizational incentives often prioritize profit or metrics over ethical considerations.
  - Harms originate not only from malicious intent but from corrupted/biased data or flawed analysis.
  - Unintended consequences evolve dynamically over time as models interact with human feedback loops `(Slide 8)`.
- **Historical & Contemporary Case Studies:** Real-world failures include the Ashley Madison and Equifax hacks, Cambridge Analytica's voter manipulation, OKCupid data publishing, discriminatory facial recognition and AI recruiting tools, Pasco County algorithmic policing, and recent generative AI copyright and deepfake violations `(Slides 10–12)`.

### The 11-Point Data Ethics Framework
Thomas Donoghue’s 11 considerations provide a systematic checklist to prevent data science practices from negatively impacting human lives `(Slides 13–37)`:
1. **The Question:** Evaluating whether the research question is well-posed, whether the investigator understands the domain context/scope, and identifying what proxies or correlates are inadvertently tracked `(Slide 15)`.
   - *Case Study:* Facial analysis algorithms attempting to predict criminality or sexual orientation from facial features `(Slide 17)`.
2. **The Implications:** Identifying stakeholders, evaluating whether tools can be co-opted for nefarious purposes, and anticipating unintended consequences `(Slide 18)`.
   - *Case Study:* Social networks (e.g., Facebook) co-opted by military personnel to spread misinformation, hate speech, and incite ethnic cleansing `(Slide 19)`.
3. **The Data:** Assessing data availability, proximity to the core question (vs. reliance on proxies), sample size adequacy, and inherent data biases. If appropriate data is unobtainable, the project must be halted `(Slide 20)`.
   - *Case Study:* Biomedical research historically excluding female subjects under the faulty assumption of higher biological variability, reducing clinical generalizability `(Slide 21)`.
4. **Informed Consent:** Voluntary participation requiring clear understanding of research scope, procedures, and risks, with the absolute right to withdraw at any time `(Slide 22)`. Governed historically by the *Belmont Report* (Respect for Persons, Beneficence, and Justice) and enforced via Institutional Review Boards (IRBs) `(Slide 23)`.
   - *Case Study:* Facebook's emotional contagion study manipulated newsfeeds to induce negative affect in 700,000 users without prior IRB oversight `(Slide 24)`.
5. **Privacy:** Guaranteeing data privacy, assessing vulnerability levels, mitigating risks, and executing robust **anonymization** (removing personally identifiable information - PII) alongside secure, access-controlled data storage `(Slide 25)`.
   - *Case Study:* Strava's global running app inadvertently leaked sensitive military base locations via public GPS geotagging data `(Slide 26)`.
6. **Evaluation:** Establishing verifiable metrics of success while guarding against **Goodhart's Law**—the phenomenon where "when a measure becomes a target, it ceases to be a good measure" `(Slide 28)`.
   - *Case Study:* Washington D.C. school districts used algorithmically derived teacher performance ratings based on test scores to terminate "low performers" without independent validation that the metric correlated with actual teaching quality `(Slide 29)`.
7. **Analysis:** Distinguishing causation from spurious correlations, tracking confounding covariates, and validating latent variable inferences derived from proxies `(Slide 30)`.
   - *Case Study:* Spurious correlations in biomedical and data analytics platforms (e.g., Tyler Vigen's spurious correlations) `(Slides 31–32)`.
8. **Transparency & Appeal:** Mitigating black-box algorithmic opacity by ensuring decision pathways are interpretable and providing mechanisms for human appeal and evidentiary refutation `(Slide 33)`.
   - *Case Study:* Predictive policing algorithms utilizing input data highly correlated with race and socioeconomic status, leading to discriminatory, un-appealable recidivism predictions `(Slide 34)`.
9. **Continuous Monitoring:** Maintaining a dynamic feedback loop between models and the real world. Proactively tracking shifts in data distributions, assumptions, evaluation metrics, and unintended side effects with clear mechanisms for algorithmic patching `(Slide 35)`.
   - *Case Study:* YouTube recommendation algorithms optimizing for user engagement, inadvertently creating "rabbit holes" that radicalized users toward political extremism `(Slide 36)`.
10. **Reproducibility & Replicability:** Differentiating **reproducibility** (obtaining identical computational results using the original researcher's code and dataset) from **replicability** (obtaining consistent findings by conducting a new experiment with newly collected data). Both are mandatory to combat scientific replication crises `(Slide 37)`.
11. **AI Dangers & Environmental Impact:** Acknowledging large-scale environmental and societal hazards. Large language models (e.g., GPT-3 training consuming 1287 MWh, emitting ~500 metric tons of CO2, and consuming 700,000 liters of freshwater) impose massive externalities, alongside risks of synthetic media and social engineering `(Slides 38–40)`.

### Systems Dynamics & Incentive Structures
- **Incentive Conflicts:** Data and algorithms scale cheaply, creating structural incentives for corporations to enter conflicts of interest with consumers and the public `(Slide 41)`.
- **Propagation of Inequality:** Systems built by humans using historical human data inherently reflect human biases; they do not act as neutral equalizers and typically reinforce existing social inequalities `(Slide 41)`.

### Professional Oaths & Operational Checklists
- **Data Science Oath:** Modeled after the Hippocratic Oath (Lasagna version, 1964) and adapted in the National Academies' report (*Data Science for Undergraduates*, 2018). It binds practitioners to avoid data misrepresentation, prioritize candor and compassion over pure algorithmic precision, protect data subject privacy, and actively counteract algorithmic bias and societal inequality `(Slides 43–44)`.
- **Ethics Checklists:** Preflight operational tools (such as the **DEON checklist** at `deon.drivendata.org`) help practitioners systematically review projects for ethical blind spots, though checklists cannot cover every conceivable edge case `(Slide 45)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Autonomy** | An ethical principle requiring researchers to respect a subject's self-determination and independent capacity to make informed choices. Empirically operationalized through explicit, uncoerced consent protocols. |
| **Beneficence** | The ethical duty to actively do good for others and maximize the benefit-to-harm ratio for individual subjects and society. Empirically managed by weighing expected analytical benefits against potential societal or individual damages. |
| **Non-malfeasance** | The strict obligation not to cause harm to others. Crucially, intent is not required; harm can occur purely through flawed data, biased analysis, or downstream unintended consequences. |
| **Justice (Ethical)** | The ethical principle mandating that people be treated equitably, equally, and fairly, with a fair distribution of the burdens and benefits of research or algorithmic deployment. |
| **Anonymization** | The computational process of stripping personally identifiable information (PII) from datasets to protect subject privacy. However, high-dimensional datasets often remain vulnerable to re-identification via linkage attacks. |
| **Goodhart’s Law** | An empirical axiom stating that "when a measure becomes a target, it ceases to be a good measure." Occurs when optimizing an proxy metric degrades the underlying system construct. |
| **Reproducibility** | The methodological capacity to achieve identical computational results and conclusions using the exact same dataset, software, and analysis code provided by the original researchers. |
| **Replicability** | The methodological capacity to arrive at consistent scientific conclusions by conducting an independent experiment, collecting new data, and applying independent analyses. |
| **Proxy Variable** | An easily measurable secondary variable used to represent a latent, unobservable, or difficult-to-measure target construct (e.g., using ZIP code or credit history as a proxy for race or socioeconomic status). |
| **DEON Checklist** | An open-source preflight operational checklist (drivendata.org) used by data science teams to systematically audit projects for privacy, bias, transparency, and civil liberties concerns. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Data & Human Sources"] -->|"Data Collection & Feature Engineering"| B["Algorithmic Model / AI System"]
    B -->|"Optimization Loop (Engagement & Efficiency)"| C["Deployment & Scale"]
    C -->|"Feedback Loop & Self-Fulfilling Prophecy"| A
    
    subgraph "Ethical Checkpoints (Donoghue 11-Point Framework)"
        D1["1. The Question & Context"]
        D2["2. Implications & Stakeholders"]
        D3["3. Data Quality & Biases"]
        D4["4. Informed Consent & IRBs"]
        D5["5. Privacy & Anonymization"]
        D6["6. Evaluation & Goodharts Law"]
        D7["7. Analysis & Spurious Correlations"]
        D8["8. Transparency & Appeal"]
        D9["9. Continuous Monitoring"]
        D10["10. Reproducibility & Replicability"]
        D11["11. AI Dangers & Externalities"]
    end

    C -.->|"Requires Audit By"| D9
    B -.->|"Evaluated Against"| D6
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While Lecture 04 focuses primarily on qualitative ethical frameworks, quantitative data science ethics relies on mathematical formalisms for measuring disparate impact, statistical parity, and algorithmic bias. Representative formalism applied in ethical auditing includes the Four-Fifths Rule / Disparate Impact Ratio):*

$$\text{Disparate Impact Ratio} = \frac{P(\hat{Y} = 1 \mid D = \text{minority})}{P(\hat{Y} = 1 \mid D = \text{majority})}$$

- *Where:*
  - $\hat{Y} = 1$ represents a favorable algorithmic decision (e.g., loan approval, hiring interview).
  - $D$ represents the protected demographic group attribute.
  - *Ethical Threshold:* A ratio falling below $0.80$ (the 80% rule) empirically indicates severe adverse impact against protected classes, triggering mandatory model revision under ethical and legal review.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Principles of Data Ethics & Malfeasance
> A data science team builds an automated hiring filter using historical company application data. Without any explicit discriminatory intent, the model learns to penalize resumes containing names and organizations associated with a specific protected demographic, leading to systematic hiring disparities. According to data ethics principles, did the team commit malfeasance, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Yes, the team committed malfeasance. As established in lecture, **intent is not required for malfeasance**. Harms, benefits, and equity are evaluated based on real-world outcomes rather than programmer intent. Because the algorithmic system was built from biased historical data and caused undue harm and inequity to protected groups, it violates the ethical principles of non-malfeasance and justice.

---

> [!question] Drill 2: Goodhart's Law in Evaluation Metrics
> A municipal school district implements an algorithm that evaluates teacher effectiveness strictly based on students' standardized test score gains from Fall to Spring. Teachers are awarded bonuses if their score gains exceed a specific threshold, and low-scoring teachers face termination. Based on the 11-point ethics framework, what specific pitfall does this scenario illustrate?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This scenario illustrates **Goodhart's Law** under the *Evaluation* pillar. Goodhart's Law states that "when a measure becomes a target, it ceases to be a good measure." By tying high-stakes job security and financial bonuses directly to test score gains (the measure), the metric becomes the primary target of optimization (e.g., teaching to the test), corrupting its validity as a genuine indicator of pedagogical quality. Furthermore, it violates the evaluation requirement for an independent, verifiable metric of true success.

---

> [!question] Drill 3: Reproducibility vs. Replicability
> Researcher A publishes a machine learning paper predicting patient heart failure using electronic health records. Researcher B downloads Researcher A's exact Python scripts and CSV dataset, runs the code, and obtains the identical performance metrics. Researcher C collects an entirely new cohort of hospital patients using a separate clinical trial and attempts the same analysis script, but finds that the predictive model performs significantly worse. What do these two follow-up investigations demonstrate regarding scientific integrity?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **Researcher B demonstrates Reproducibility:** Reproducibility refers to getting the exact same computational answers when analyzing the same dataset using the original code.
> > 2. **Researcher C tests Replicability:** Replicability refers to obtaining consistent findings when conducting a new experiment and collecting independent data. The failure in Researcher C's trial indicates that Researcher A's original findings suffered from overfitting to the initial sample and lack external validity. Science demands both reproducibility and replicability to establish robust, genuine truths.