# COGS 108 — Lecture 15: Measurement Errors and Bias

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture examines the systematic vulnerabilities, conceptual pitfalls, and methodological errors encountered in data science and empirical research. We analyze how flawed proxy measurements, cognitive biases, survivorship errors, and improper statistical modeling distort scientific conclusions. Core topics include the distinction between accuracy and precision, structural data distortions (Survivorship Bias, The Lamppost Problem, Goodhart’s Law), analytical confounds (Simpson's Paradox, Confounders, Colliders, Mediators), and inferential malpractices like the Texas Sharpshooter Fallacy and HARKing (Hypothesizing After the Results are Known).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Taxonomy of Research Errors
* **Overview of Error Categories `(Slides 1–2)`:** Data science pipelines are vulnerable to failures across five distinct domains:
  1. *Errors of measurement:* Flawed instruments, invalid proxies, and lack of construct validity.
  2. *Errors of analysis:* Inappropriate statistical models, failure to control for confounding variables, and causal misinterpretations.
  3. *Errors of broken tools:* Software bugs, hardware failures, and algorithmic corruption.
  4. *Errors of human cognition:* Confirmation bias, heuristics, and psychological blind spots.
  5. *Errors of communication:* Misleading visualizations, data misinterpretation, and reporting bias.

### Measurement Errors & Construct Validity
* **Accuracy vs. Precision `(Slides 4–5)`:** 
  * *Accurate:* The mean of the measurements converges on the true population parameter (low systematic error / bias).
  * *Precise:* Repeated measurements yield tightly clustered values with low variance (high reliability), regardless of whether they center on the true value.
  * A measurement system can be accurate without being precise (high variance, unbiased), precise without being accurate (low variance, biased), or both/neither.
* **Proxy Measurements `(Slides 7–8)`:** 
  * Occurs when the direct variable of interest is unobservable or unmeasurable, requiring researchers to measure a correlated surrogate metric.
  * *Examples:* Using unemployment rate as a proxy for general economic health; Gross Domestic Product (GDP) for standard of living; Body Mass Index (BMI) for individual health; grades for actual cognitive learning.
* **Construct Alignment & Relevance `(Slides 9–11)`:** 
  * Fundamental question: *Do we understand what we are measuring?*
  * Illustrated by institutional metrics like *US News & World Report* rankings, which often measure prestige and wealth rather than educational quality.
  * *UCSD Class Size Paradox (`Slide 12`):* Demonstrates the discrepancy between faculty experience and student experience. While a university might report a low *median class size as experienced by faculty* (because there are many small upper-division classes taught by individual professors), the *median class size as experienced by students* is disproportionately high because the vast majority of students are concentrated in massive lower-division lecture halls (e.g., over 20% of classes contain >100 students, capturing 55.96% of total student enrollments).

### Structural Data Distortions
* **Survivorship Bias & Abraham Wald `(Slide 10)`:** 
  * Analyzing only the surviving subset of a dataset while ignoring those that dropped out or failed. 
  * Abraham Wald's classic WWII aircraft armor optimization: analyzing returning bombers showed bullet holes concentrated on the wings and fuselage, leading military officials to propose armoring those areas. Wald correctly deduced that they should armor the *engines and cockpit* because planes hit in those locations did not survive to be sampled.
* **The Lamppost Problem (Streetlight Effect / Drunkard's Search) `(Slides 13–15)`:** 
  * The observational bias of searching for data where it is easiest to look rather than where the truth actually resides (analogous to the drunk man searching for his keys under a lamppost not because he lost them there, but because that is where the light is).
* **Goodhart's Law `(Slide 16)`:** 
  * *"When a measure becomes a target, it ceases to be a good measure."* 
  * Optimization pressure corrupts the integrity of the proxy metric as agents game the system to maximize the target score rather than the underlying objective.

### Errors of Analysis & Causal DAGs
* **Simpson's Paradox `(Slides 17–19)`:** 
  * A phenomenon where a trend appears in different groups of data but reverses or disappears when these groups are aggregated. Caused by failing to account for critical confounding subgroups.
* **Causal Graph Topology (Confounders, Colliders, and Mediators) `(Slides 20–21)`:**
  * **Confounders ($X \leftarrow Z \to Y$):** Common causes of both the independent variable ($X$) and the dependent variable ($Y$). *Action:* **DO adjust** for confounders to isolate the true causal effect of $X$ on $Y$.
  * **Colliders ($X \to Z \leftarrow Y$):** Common effects of both $X$ and $Y$. Conditioning on a collider introduces selection bias and opens spurious backdoor paths. *Action:* **DO NOT adjust** for colliders; avoid them in study design.
  * **Mediators ($X \to Z \to Y$):** Intermediate variables on the causal pathway from $X$ to $Y$. *Action:* **DO NOT adjust** for mediators if estimating the *total* effect of $X$ on $Y$, as controlling for them blocks the causal mechanism.
* **Adjusting for Confounders `(Slide 22)`:** Stratifying or including the confounder in regression models blocks the spurious correlation path between $X$ and $Y$.

### Methodological Malpractices
* **The Texas Sharpshooter Fallacy `(Slide 24)`:** 
  * Firing shots at the side of a barn at random and then painting a bullseye around the tightest cluster of bullet holes. Characterized by a lack of a specific a-priori hypothesis before gathering data, or formulating the hypothesis *after* data inspection.
* **Avoiding HARKing (Hypothesizing After the Results are Known) `(Slide 25)`:** 
  * Presenting post-hoc exploratory findings as if they were confirmatory a-priori hypotheses.
  * *Mitigation strategies:* Perform Exploratory Data Analysis (EDA) on a completely separate dataset from your Confirmatory Null Hypothesis Significance Testing (NHST); replicate findings across multiple independent studies. In exploratory data science, transparently report $p$-values as suggestive heuristics rather than definitive proofs.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Accuracy** | The degree to which the mean of a set of measurement values converges on the true population parameter, indicating low systematic bias `(Slides 4–5)`. |
| **Precision** | The degree of mutual agreement or clustering among repeated measurements of the same sample, reflecting low random error and high instrument reliability `(Slides 4–5)`. |
| **Proxy Measurement** | An indirect metric utilized when the true variable of interest is unobservable; vulnerable to misalignment with the core construct `(Slides 7–8)`. |
| **Survivorship Bias** | A logical error of concentrating on the entities that passed a selection process while ignoring those that did not, due to their lack of visibility `(Slide 10)`. |
| **The Lamppost Problem** | The methodological error of investigating phenomena where data collection is most convenient rather than where empirical truth resides `(Slides 13–15)`. |
| **Goodhart's Law** | The sociological and economic principle stating that when a quantitative measure is elevated to a strict target, it ceases to function as an accurate measure `(Slide 16)`. |
| **Simpson's Paradox** | A statistical anomaly wherein an association observed in aggregated populations reverses or disappears when data are disaggregated into subgroups `(Slides 17–19)`. |
| **Confounder ($X \leftarrow Z \to Y$)** | A common exogenous cause of both exposure $X$ and outcome $Y$ that creates spurious correlation; must be statistically controlled `(Slides 20–21)`. |
| **Collider ($X \to Z \leftarrow Y$)** | A common downstream effect of both $X$ and $Y$; conditioning on a collider artificially induces non-causal associations (selection bias) `(Slides 20–21)`. |
| **Mediator ($X \to Z \to Y$)** | An intervening variable situated cleanly on the causal pathway between $X$ and $Y$; adjusting for it blocks the active causal transmission `(Slides 20–21)`. |
| **Texas Sharpshooter Fallacy** | The logical fallacy of extracting patterns from random noise by framing hypotheses *post-hoc* after inspecting the collected data `(Slide 24)`. |
| **HARKing** | The questionable research practice of *Hypothesizing After the Results are Known*, presenting exploratory discoveries as confirmed predictions `(Slide 25)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Causal Variable X"] -->|"Total Causal Effect"| B["Outcome Variable Y"]
    
    C["Confounder Z"] -->|"Common Cause"| A
    C -->|"Common Cause"| B
    
    A -->|"Causal Mechanism"| D["Mediator Z_med"]
    D -->|"Causal Mechanism"| B
    
    A -->|"Causal Effect"| E["Collider Z_col"]
    F["Outcome Y"] -->|"Causal Effect"| E

    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style B fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style C fill:#ffebee,stroke:#b71c1c,stroke-width:2px
    style D fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style E fill:#fff3e0,stroke:#e65100,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 15 focuses primarily on conceptual validity, causal DAG topology, and qualitative methodological errors rather than explicit mathematical derivations, formal statistical modeling in these contexts relies on conditional probability adjustments.)*

To estimate the total causal effect of an exposure $X$ on an outcome $Y$ in the presence of a confounder set $Z$, regression models must condition on $Z$ via the backdoor adjustment criterion:

$$P(Y \mid do(X = x)) = \sum_{z} P(Y \mid X = x, Z = z) P(Z = z)$$

Where:
* $P(Y \mid do(X = x))$ represents the interventional probability distribution under causal manipulation.
* $Z$ blocks all backdoor paths (confounding paths) between $X$ and $Y$ without blocking active causal pathways or conditioning on colliders.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Accuracy vs. Precision in Data Collection
> A researcher measures a stable physical constant 50 times with a faulty sensor. All 50 measurements yield identical values of $10.01\text{V}$, but the true physical value is $12.50\text{V}$. How would you categorize this measurement apparatus in terms of accuracy and precision?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The measurement apparatus is **highly precise** but **not accurate**. 
> > *Explanation:* Precision refers to repeatability and low variance across repeated trials (which is perfect here since all values are identical at $10.01\text{V}$). Accuracy refers to proximity to the true population value ($12.50\text{V}$). Because the measurements cluster tightly around an incorrect value due to systematic calibration bias, the system has high precision and low accuracy `(Slides 4–5)`.

> [!question] Drill 2: Causal Graphs and Collider Stratification
> In a study investigating the relationship between physical exercise ($X$) and cardiovascular health ($Y$), a researcher decides to control for whether a participant is admitted to a specialized cardiac rehabilitation clinic ($Z$). Both high exercise habits and good baseline health independently increase the likelihood of being admitted to this elite clinic ($X \to Z \leftarrow Y$). What analytical error has the researcher committed?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The researcher has conditioned on a **collider** ($X \to Z \leftarrow Y$).
> > *Explanation:* Variable $Z$ is a common effect (collider) of both $X$ and $Y$. Adjusting for a collider opens a non-causal backdoor path between the independent and dependent variables, introducing severe **selection bias** and distorting the true relationship between exercise and cardiovascular health `(Slides 20–21)`.

> [!question] Drill 3: Institutional Metrics and Goodhart's Law
> A university administration implements a strict policy rewarding departments financial bonuses exclusively based on raising their average student grade point average (GPA) by 5% each year. Within three years, average GPAs skyrocket, yet employers report that graduates possess lower foundational technical skills than prior cohorts. Which principle best explains this administrative failure?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Goodhart’s Law**.
> > *Explanation:* Goodhart's Law states that once a metric becomes a strict target, it ceases to be a good measure. By tying financial incentives directly to GPA targets, the administration induced grade inflation and strategic optimization, corrupting the integrity of GPA as a proxy measure for actual student learning and competence `(Slide 16)`.