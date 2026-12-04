# COGS 14A — Lecture 17: Correlations vs. Controlled Between-Groups Designs

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture bridges bivariate/multivariate correlational methods and controlled experimental between-groups designs. It formalizes Pearson’s $r$, multiple correlation, interpolation vs. extrapolation, and the perils of causal fallacies (*cum hoc ergo propter hoc* and Simpson's Paradox). Transitioning to experimental methodology, the lecture establishes the foundational requirements for controlled between-groups (independent measures) designs: ensuring baseline group equivalence, minimizing error variance, and deploying rigorous techniques like random selection, pre-screening, random assignment, and matched pairs assignment. Finally, it contrasts fundamental methodological artifacts, distinguishing between sampling error, sampling bias, selection bias, nuisance variables, and confounds.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Bivariate and Multivariate Measures of Relationships (Slides 4–9)
- **Karl Pearson’s Correlation Coefficient ($r$):** 
  - Defined as a quantitative metric bounded between $-1.00$ and $+1.00$ evaluating the linear relationship between pairs of quantitative variables measured on interval or ratio scales `(Slides 4–5)`.
  - Measures both direction (positive or negative) and strength: $|r| = 1$ (perfect), $\approx 0.85$ (very strong), $0.5$ (strong), $0.3$ (moderate), $0.1$ (weak) `(Slide 5)`.
  - Calculated as the ratio of shared variability to separate variability:
    $$r = \frac{\text{degree to which } X \text{ and } Y \text{ vary together}}{\text{degree to which } X \text{ and } Y \text{ vary separately}} \approx \frac{\text{relationship between } X \text{ and } Y}{\text{random variability of } X \text{ and } Y}$$
  - Note: Spearman’s $\rho$ (rho) is utilized when data are measured on an ordinal scale `(Slide 4)`.
- **Regression Line & Predictions:** 
  - Simple linear regression computes a "line of best fit" that minimizes the squared distances of all data points from the line `(Slide 6)`.
  - **Interpolation:** Predicting data points *within* the observed range of collected data. Generally safe and reliable `(Slide 6)`.
  - **Extrapolation:** Predicting data points *outside* the observed range of collected data. Highly susceptible to error and often nonsensical (e.g., calculating metric tons of lemons to achieve zero highway fatalities) `(Slides 6, 12–13)`.
- **Multivariate Correlation & Regression:** 
  - When analyzing more than two variables simultaneously (e.g., predicting midterm scores from study hours, sleep hours, and GPA), a **multiple correlation coefficient** is computed `(Slide 9)`.
  - Bounded between $0.0$ and $+1.00$, measuring overall predictive strength without directional sign (since predictor variables may exert opposing effects) `(Slide 9)`.
  - **Multiple regression analysis** is subsequently required to parse out the unique directional weights and relative contributions of each individual predictor `(Slide 9)`.

### Observational-Correlational Studies: Advantages and Fallacies (Slides 10–16)
- **Methodological Utility:** 
  - Essential for studying **subject variables** (attributes like age, sex, ethnicity, medical history) that cannot be experimentally manipulated `(Slide 10)`.
  - Indispensable when direct manipulation is physically impossible or ethically indefensible (e.g., studying the impact of early childhood malnutrition or brain tumors) `(Slide 10, 17)`.
  - Highly effective for early-stage hypothesis generation `(Slide 10)`.
- **Causal Limitations & Spurious Relationships:** 
  - Observational studies **cannot** establish causal claims; correlation strictly does not imply causation `(Slide 10)`.
  - **Spurious relationships:** Observed correlations that are purely coincidental (e.g., imported lemons vs. highway fatalities) `(Slide 11)`.
  - **Third Variable Problem (*Cum hoc ergo propter hoc* — "With this, therefore because of this"):** A hidden third variable (e.g., ambient temperature) drives both measured variables (e.g., ice cream sales and murder rates), creating a false bivariate link `(Slide 14)`.
- **Simpson’s Paradox:** 
  - The phenomenon where an apparent statistical relationship observed in aggregated population data completely reverses or disappears when the data are disaggregated along a secondary lurking variable `(Slide 16)`.
  - Example: Combining athletes from vastly different sports (e.g., Sumo wrestlers vs. Volleyball players) yields a misleading negative aggregate correlation ($r = -0.77$), masking the true positive correlations within each sport's subpopulation `(Slides 15–16)`.

### Experimental vs. Correlational Frameworks (Slide 17)
- **Correlational Studies:** Observational, descriptive, handles unmanipulated subject/ethical variables, generates hypotheses, but lacks causal validity `(Slide 17)`.
- **Experimental Studies:** Directly manipulates independent variables, allowing researchers to infer causal relationships on dependent variables *if and only if* the experimental environment is strictly controlled `(Slide 17)`.

### Controlled Experiments & Between-Groups Designs (Slides 18–25)
- **The General Experimental Ratio:** 
  - Experiments evaluate whether variability *between* treatment groups exceeds variability *within* groups, accounting for inherent sampling error `(Slide 18)`:
    $$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$
  - Controlled experiments aim to drive the error variance term as low as possible `(Slide 18)`.
- **Core Requirements of Between-Groups (Independent-Groups / Between-Subjects) Designs:** 
  1. The comparison groups (e.g., control vs. experimental treatment) **must be equivalent** prior to manipulating the independent variable `(Slide 19)`.
  2. The experimental design **must be free of confounds** to prevent alternative explanations for dependent variable shifts `(Slide 19)`.
- **Operationalization Example:** Investigating whether caffeine impacts typing performance (speed in words per minute, accuracy via discrete whole-number error counts) `(Slides 20–24)`. Note that error count represents a **ratio, discrete** scale of measurement because an absolute zero (zero errors) exists and values are whole integers `(Slide 23)`.

### Creating Equivalent Groups & Sampling Methodologies (Slides 26–37)
- **Population Variability & Central Tendency:** 
  - Complex systems exhibit massive natural dispersion around parameters ($\mu$) `(Slide 26)`. Experiments utilize controlled sampling to limit how population variability distorts dependent measures `(Slide 26)`. When distributions display positive skew, the **median** is preferred over the mean because the mean is artificially pulled toward extreme tail values `(Slide 28–29)`.
- **Participant Recruitment & Pre-Screening:** 
  - **Random Selection:** Every member of the target population has an equal probability of inclusion, ensuring population-level variability is evenly distributed `(Slide 27)`.
  - **Sampling Bias:** Systematic recruitment flaws that render the sample unrepresentative of the wider population (e.g., recruiting computer programmers for a typing study), threatening **external validity** `(Slide 27)`.
  - **Pre-Screening:** Restricting recruitment to specific parameter bounds (e.g., typing speed between 25–60 wpm, excluding medication users) to minimize nuisance variables, though this trade-off reduces **ecological validity** `(Slide 30)`.
- **Assignment Techniques (Post-Sampling):** 
  - **Random Assignment:** Each sampled participant is randomly allocated to experimental conditions, ensuring equivalent baseline variability (barring sampling error) and neutralizing selection bias `(Slide 32, 36–37)`. Large sample sizes smooth out imperfect randomization `(Slide 32)`.
  - **Matched Assignment:** Pre-testing participants on a critical variable (e.g., baseline typing speed) and pairing individuals with near-equal scores, assigning each member of a pair to opposing groups. Highly effective for guaranteeing equivalence in small sample sizes `(Slide 33)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Karl Pearson’s Correlation Coefficient ($r$)** | A quantitative metric bounded between $-1.00$ and $+1.00$ measuring the direction and linear strength of association between two interval/ratio variables by dividing shared variability by separate variability. |
| **Interpolation** | The methodological practice of predicting data points *within* the empirically observed range of collected data values; considered statistically safe and reliable. |
| **Extrapolation** | The methodological practice of predicting data points *outside* the observed range of collected data; highly vulnerable to error and frequently nonsensical. |
| **Third Variable Problem** | An unmeasured extraneous variable (lurking variable) that simultaneously drives two independent variables, producing a spurious correlation (*cum hoc ergo propter hoc*). |
| **Simpson’s Paradox** | A statistical phenomenon where an observed aggregate relationship between variables reverses or inverts when the dataset is dispartitioned by a lurking subpopulation variable. |
| **Between-Groups Design** | An experimental architecture where mutually exclusive groups of participants receive distinct levels of the independent variable, requiring baseline equivalence and confound control. |
| **Sampling Error** | The unavoidable statistical discrepancy between sample statistics and true population parameters driven by natural population variability. |
| **Sampling Bias** | A recruitment-stage methodological flaw where sample selection procedures yield an unrepresentative subset of the target population, impairing external validity. |
| **Selection Bias** | A procedural error during experimental assignment where non-random allocation (by experimenter or participant) creates systematic baseline differences between groups. |
| **Nuisance Variables** | Extraneous variables that inflate within-group error variance, thereby reducing statistical power and increasing the probability of Type II errors. |
| **Confound** | An unmonitored extraneous variable that provides an alternative causal explanation for observed dependent variable shifts, heavily associated with Type I errors. |

---

## 3. Structure & Reference Architecture

```mermaid
graph TD
    A["Target Population (e.g., 33,792 Undergrads)"] -->|"Random Selection"| B["Representative Sample"]
    B -->|"Pre-Screening Criteria"| C["Controlled Uniform Sample"]
    C -->|"Random Assignment"| D1["Experimental Group (Caffeine)"]
    C -->|"Random Assignment"| D2["Control Group (No Caffeine) / Matched Pairs"]
    
    subgraph "Threats to Validity & Design Artifacts"
        E1["Sampling Bias (External Validity Threat)"]
        E2["Selection Bias (Systematic Baseline Confound)"]
        E3["Sampling Error (Unavoidable Natural Variance)"]
        E4["Nuisance Variables (Inflates Within-Group Error)"]
    end
    
    B -.-> E1
    D1 -.-> E2
    D2 -.-> E2
    A -.-> E3
    D1 -.-> E4
```

---

## 4. Quantitative & Statistical Formalism

- **Pearson’s Correlation Coefficient ($r$):**
  $$r = \frac{\text{degree to which } X \text{ and } Y \text{ vary together}}{\text{degree to which } X \text{ and } Y \text{ vary separately}} \approx \frac{\text{relationship between } X \text{ and } Y}{\text{random variability of } X \text{ and } Y}$$

- **Between-Groups Variance Ratio:**
  $$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Correlation Interpretation & Strength
> A cognitive psychology researcher calculates four distinct Pearson correlation coefficients from different experimental datasets: $A = +0.67$, $B = -0.39$, $C = +0.25$, and $D = -0.76$. Which correlation coefficient indicates the strongest linear relationship between the tested variables?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **D. $-0.76$**
> > **Explanation:** The absolute value of the correlation coefficient determines the strength of the linear relationship, regardless of whether the sign is positive or negative. Comparing absolute magnitudes: $|+0.67| = 0.67$, $|-0.39| = 0.39$, $|+0.25| = 0.25$, and $|-0.76| = 0.76$. Because $0.76$ is the largest absolute value, option D represents the strongest relationship. The negative sign simply indicates an inverse directional relationship.

---

> [!question] Drill 2: Methodological Artifacts vs. Error
> During a controlled between-groups study examining memory retention, a researcher notices that participants in the experimental group were inadvertently permitted to self-select their preferred treatment condition, resulting in systematic baseline differences prior to any manipulation. What specific methodological issue has occurred?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Selection bias**
> > **Explanation:** Selection bias occurs specifically during the assignment phase when participants or experimenters non-randomly assign conditions, generating systematic baseline differences between groups before the independent variable is applied. By contrast, *sampling bias* refers to recruitment errors from the broader population, *sampling error* is the unavoidable natural variance between sample statistics and population parameters, and *nuisance variables* inflate within-group variance without necessarily creating a systematic baseline confound.

---

> [!question] Drill 3: Scale of Measurement Analysis
> In an experimental investigation tracking motor performance, a researcher records typing accuracy by counting the exact number of typing errors committed on a standard text passage (yielding integer values from $0$ up to $50$, where $0$ represents a completely flawless performance). What level of measurement is this dependent variable?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Ratio, discrete**
> > **Explanation:** The variable is classified as a *ratio* scale because it possesses a true, non-arbitrary zero point (zero errors indicates absolute absence of errors). It is classified as *discrete* because errors are counted in whole numbers (integers), where fractional or continuous intermediate values between whole error counts (e.g., $1.5$ errors) do not exist.

---

> [!question] Drill 4: Simpson's Paradox & Aggregated Data
> A public health researcher merges patient recovery data across two vastly different hospital departments and discovers an unexpected negative correlation between treatment dosage and recovery speed. However, when the data are separated by department, the correlation becomes strongly positive for both departments individually. What statistical artifact does this scenario illustrate?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Simpson’s Paradox**
> > **Explanation:** Simpson's paradox occurs when an apparent statistical relationship observed in aggregated population data completely reverses or inverts when the data are disaggregated along another lurking variable (in this case, hospital department). Combining heterogeneous subpopulations can mask true underlying trends and yield deceptive aggregate conclusions.