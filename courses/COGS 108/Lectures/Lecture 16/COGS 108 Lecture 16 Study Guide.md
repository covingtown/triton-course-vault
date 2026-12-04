# COGS 108 — Lecture 16: P-Hacking and Reproducibility

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture examines the intersection of cognitive biases, methodological flaws, and computational errors that undermine data science and scientific reproducibility. It categorizes errors into bad tools, flawed scientific methods (e.g., Texas Sharpshooter fallacy, HARKing), and human cognitive biases (anchoring, overconfidence, availability, and confirmation bias). Kahneman and Tversky’s dual-process model (System 1 vs. System 2) is analyzed to explain the evolutionary origins of these biases. Finally, the lecture outlines mitigation strategies, including pre-registration, containerized software, open data, and institutional procedures that enforce critical self-questioning.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Errors from Tools, Methods, and Scientific Practice
- **Tool-Induced Errors & Spreadsheet Vulnerabilities:** 
  - Software tools can introduce catastrophic systemic failures `(Slides 2, 10)`.
  - Empirical audits of Microsoft Excel spreadsheets (analyzing 15,000 spreadsheets containing 97 million cells and 20 million formulas) revealed that **24% of spreadsheets with formulas contained errors** `(Slide 12)`.
  - Repository of spreadsheet horror stories documents how faulty spreadsheet design compromises institutional and scientific integrity `(Slide 10)`.
- **The Texas Sharpshooter Fallacy:**
  - Defined as a bad scientific method characterized by a lack of a specific hypothesis prior to data collection, or the formulation of a hypothesis *only after* data have already been gathered and examined `(Slide 3)`. The researcher shoots the bullet first and draws the target around the bullet hole.
- **Avoiding HARKing (Hypothesizing After Results are Known):**
  - *Best Practice:* Perform Exploratory Data Analysis (EDA) on a completely separate dataset from the one used for Null Hypothesis Significance Testing (NHST) `(Slide 4)`.
  - *Cumulative Knowledge:* Build up robust knowledge across multiple independent studies replicating the same paradigm `(Slide 4)`.
  - *Data Science Limitations:* In many complex data science contexts, complete separation is impossible. Analysts must transparently acknowledge that $p$-values are suggestive rather than definitive `(Slide 4)`.
- **Pre-Registration & Reproducibility Standards:**
  - *Pre-registration:* Decide what and how you will analyze *in advance* of data collection, and publicly timestamp/publish the analysis plan `(Slides 5, 8)`.
  - *Open Science:* Mandate open data, open-source code, and containerized software environments to guarantee computational reproducibility `(Slide 8)`.
- **Machine Learning Shortcuts:**
  - Neural networks and machine learning models frequently exploit superficial shortcuts or dataset artifacts rather than learning true underlying causal invariants `(Slide 14)`.

---

### Human Cognitive Biases & Decision-Making Errors
- **The Human Bottleneck:** Humans make errors because biological brains evolved without an "owner's manual" `(Slide 16)`.
- **Anchoring Bias:**
  - *Definition:* The tendency for decision-makers to start their decision process from a specific point of reference (the anchor) and subsequently make insufficient adjustments away from that anchored point `(Slide 21)`.
  - *Mitigation Techniques:* Document the rationale for decisions explicitly, learn to anticipate and correct the bias, and develop well-calibrated expectations through domain experience `(Slide 21)`.
- **Overconfidence Bias:**
  - *Definition:* The tendency for decision-makers to overestimate their own abilities and knowledge `(Slide 25)`.
  - *Sub-types:* Includes *overplacement* and the *illusion of explanatory depth* (believing you understand complex mechanisms far better than you actually do) `(Slide 25)`.
  - *Real-world Safety Failures:* Triggers catastrophic organizational failures when coupled with weak safety cultures, including the Chernobyl disaster, the sinking of the Titanic, the Space Shuttle Challenger and Columbia disasters, the Deepwater Horizon oil spill, and the Titan submersible implosion `(Slide 25)`.
- **Availability Bias:**
  - *Definition:* The tendency to consider information that is easily retrievable from memory as being more likely, more relevant, and more important for a judgment `(Slide 28)`.
  - *Core Mechanism:* Availability bias causes decision-makers to **mistake the ease of recall for true frequency** `(Slide 28)`.
  - *Historical & Social Examples:*
    - *The "Jaws" Effect:* Post-1975 movie release, fear of shark attacks skyrocketed, causing unnecessary shark hunts, despite drowning being statistically far more likely at the beach `(Slide 28)`.
    - *Terrorism Overestimation:* High-profile media coverage makes terrorist events readily available in memory, leading to severe overestimation of risk (e.g., the post-9/11 dip in air travel) `(Slide 28)`.
    - *Health Fears:* Rare disease panic and certain forms of vaccine hesitancy/avoidance `(Slide 28)`.
- **Confirmation Bias:**
  - *Definition:* The tendency to search for, interpret, favor, and recall information in a way that confirms or supports one's prior beliefs or hypotheses while ignoring disconfirming evidence `(Slide 30)`.
  - *Catastrophic Failure Example (Iran Air Flight 655, 1988):*
    - Occurred during active hostilities in the Iran-Iraq war, one year after an Iraqi aircraft struck the USS Stark `(Slide 32)`.
    - The USS Vincennes radar detected a commercial airliner at takeoff; a technical glitch briefly misidentified the aircraft's ID as an Iranian F-14 fighter `(Slide 32)`.
    - Despite having 7 minutes from radar detection to surface-to-air missile (SAM) launch—plenty of time to verify data and numerous signals contradicting the F-14 hypothesis—confirmation bias drove the crew to interpret ambiguous data as confirmation of an attack, resulting in 290 civilian deaths `(Slide 32)`.

---

### Dual-Process Theory & Impact on Data Analysis
- **Kahneman & Tversky's Dual-Process Model:**
  - *System 1:* Fast, effortless, and feels involuntary `(Slide 33)`.
  - *System 2:* Slower, effortful, attention-demanding, and feels like conscious agency `(Slide 33)`.
  - *Architectural Note:* These are descriptive functional modes, not literal anatomical brain regions or distinct physical systems `(Slide 33)`. Both evolved to serve specific adaptive needs; biases and cognitive illusions are often adaptive heuristics `(Slide 33)`.
- **How Biases Distort Data Analysis & Modeling:**
  - *Anchoring & Confirmation Biases:* Cause *false negatives* (rejecting a true finding because it deviates too far from expectations) and *false positives* (accepting an erroneous result because it matches expected outcomes) `(Slide 34)`.
  - *Illusion of Explanatory Depth:* Leads analysts to be confidently wrong in their feature engineering or model interpretation (akin to LLM hallucinations) `(Slide 34)`.
  - *Availability Bias:* Results in decisions driven by familiar, highly accessible results while novel or genuinely correct insights are dismissed `(Slide 34)`.
- **Strategies for Fighting Cognitive Biases:**
  - Instruction, feedback, deliberate practice, and learning formal hypothesis-testing protocols `(Slide 35)`.
  - Cultivating the habit of aggressively questioning your own ideas and hypotheses `(Slide 35)`.
  - Enforcing justification of judgments and institutional accountability procedures that force analysts to interrogate the baseline assumptions of their decisions `(Slide 35)`.
  - Involving independent thinkers while actively guarding against groupthink `(Slide 35)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Texas Sharpshooter Fallacy** | A bad scientific method characterized by formulating hypotheses *after* data collection or lacking a specific a priori hypothesis, analogous to shooting a target haphazardly and drawing bullseyes around the bullet clusters `(Slide 3)`. |
| **HARKing** | *Hypothesizing After Results are Known*. Presenting exploratory post-hoc analyses as if they were confirmatory a priori hypotheses, which inflates false positive rates. Mitigated by separating EDA datasets from NHST datasets `(Slides 3–4)`. |
| **Pre-registration** | The methodological practice of deciding what variables and analyses will be performed *in advance* and publishing/timestamping the analysis plan publicly before inspecting the data `(Slide 8)`. |
| **Anchoring Bias** | The cognitive tendency for decision-makers to start from a specific reference point (anchor) and make insufficient numerical or conceptual adjustments away from that point `(Slide 21)`. |
| **Overconfidence Bias** | The tendency for decision-makers to overestimate their own abilities, skills, and knowledge accuracy. Sub-types include overplacement and the illusion of explanatory depth `(Slide 25)`. |
| **Availability Bias** | The tendency to mistake the ease of information retrieval from memory for true objective frequency, leading decision-makers to treat easily recalled events as more likely or important `(Slide 28)`. |
| **Confirmation Bias** | The tendency to search for, interpret, and overweight evidence that supports pre-existing beliefs while ignoring, discounting, or misinterpreting disconfirming evidence `(Slide 30)`. |
| **System 1 vs. System 2** | Kahneman & Tversky’s dual-process framework where System 1 operates automatically, fast, and without conscious effort, while System 2 allocates attention to effortful, deliberate mental operations `(Slide 33)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Cognitive & Methodological Threat Landscape"] --> B["Methodological Flaws"]
    A --> C["Human Cognitive Biases"]
    A --> D["Tool & Computational Errors"]

    B --> B1["Texas Sharpshooter Fallacy<br>(Hypothesis after data inspection)"]
    B --> B2["HARKing<br>(Presenting exploratory findings as confirmatory)"]

    C --> C1["Anchoring Bias<br>(Insufficient adjustment from reference point)"]
    C --> C2["Overconfidence Bias<br>(Overestimation of abilities & explanatory depth)"]
    C --> C3["Availability Bias<br>(Ease of recall mistaken for true frequency)"]
    C --> C4["Confirmation Bias<br>(Favoring evidence matching prior expectations)"]

    D --> D1["Software & Spreadsheet Failures<br>(24% formula error rate in Excel)"]
    D --> D2["ML Shortcut Learning<br>(Exploiting dataset artifacts over invariants)"]

    C1 --> E["Analytical Distortions"]
    C2 --> E
    C3 --> E
    C4 --> E
    B1 --> E
    B2 --> E

    E --> E1["False Negatives<br>(Rejecting true results far from expectations)"]
    E --> E2["False Positives<br>(Accepting wrong results matching expectations)"]

    F["Mitigation & Defense Strategies"] --> F1["Pre-registration & Open Data"]
    F --> F2["EDA / NHST Dataset Separation"]
    F --> F3["System 2 Deliberate Interrogation"]
    F --> F4["Accountability & Independent Review"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While Lecture 16 focuses primarily on qualitative methodological pitfalls, cognitive biases, and reproducibility frameworks rather than explicit mathematical derivations, formal statistical considerations govern the core concepts below.)*

- **Type I Error Inflation via HARKing & P-Hacking:**
  When multiple uncorrected hypotheses ($k$) are tested post-hoc without pre-registration, the family-wise error rate ($\alpha_{FW}$) expands:
  $$\alpha_{FW} = 1 - (1 - \alpha)^k$$
  As the number of exploratory tests $k$ increases, the probability of encountering at least one false positive (Type I error) approaches 1, underscoring the necessity of dataset separation and pre-registration `(Slides 3–4, 8)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Methodological Integrity and HARKing
> A data scientist conducts exploratory data analysis across 50 different feature combinations in a large customer churn dataset. After noticing a statistically significant correlation ($p < 0.01$) between churn rate and a bizarre combination of account creation day and zip-code parity, the researcher writes up the paper framing this specific relationship as their primary a priori hypothesis. What specific methodological violation has occurred, and what is the recommended best practice to avoid it?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The researcher has committed **HARKing (Hypothesizing After Results are Known)** and the **Texas Sharpshooter fallacy** (formulating a hypothesis only after data have been gathered and examined without a prior theoretical constraint) `(Slides 3–4)`. 
> > 
> > *Recommended Best Practice:* The gold standard is to perform Exploratory Data Analysis (EDA) on a completely separate dataset from the one used for Null Hypothesis Significance Testing (NHST). If dataset splitting is impossible, researchers must pre-register their analysis pipelines and transparently report that $p$-values are purely exploratory and suggestive rather than definitive confirmatory metrics `(Slide 4)`.

---

Gardener AI