# COGS 14A — Lecture 07: Hypothesis Testing & the Research Process

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the formal methodological and statistical frameworks governing hypothesis testing within cognitive science and experimental psychology. Building upon scientific measurement standards (objectivity, reliability, validity, and sensitivity), the material bridges broad research topics to operationalized hypotheses. It details the structural requirements of statistical hypotheses—specifically the Null ($H_0$) and Alternate ($H_1$) hypotheses—emphasizing mutual exclusivity and collective exhaustiveness. Finally, the lecture outlines the decision matrix of inferential statistics, analyzing the trade-offs between Type I ($\alpha$) and Type II ($\beta$) errors, one-tailed versus two-tailed critical regions, and the epistemological asymmetry of retaining versus rejecting the null hypothesis `(Slides 1–31)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Scientific Measurement Standards & Sensitivity `(Slides 5–9)`
*   **Measurement Foundations:** Empirical evaluations of dependent variables depend upon rigorous measurement standards:
    *   *Objectivity:* Minimizing experimenter bias and subjective interpretation during data collection.
    *   *Reliability:* Consistency and repeatability of measurement instruments across identical conditions.
    *   *Validity:* Ensuring internal validity (ruling out confounding variables like order effects) and external validity (generalizability).
    *   *Sensitivity:* The capacity of an instrument or procedure to detect relevant distinctions matching the temporal or spatial scale of the research question `(Slides 5–6)`.
*   **Methodological Trade-offs in Sensitivity:**
    *   *Temporal vs. Spatial Resolution:* Working memory operates on a scale of seconds, while manual reaction times take hundreds of milliseconds. 
    *   *Neuroimaging Instruments:* Functional Magnetic Resonance Imaging (fMRI) provides high spatial resolution in brain localization but poor temporal resolution (seconds to detect hemodynamic effects). Electroencephalography (EEG) provides millisecond temporal resolution but poor spatial localization `(Slide 6)`.
*   **Experimental Control Violations:** Presenting conditions in an invariant, non-counterbalanced order (e.g., always testing Coke before Pepsi) violates *internal validity* due to potential confounding order or practice effects `(Slides 7–8)`.
*   **Comparison of Samples:** Measurements gather observations from distinct samples receiving different treatments (independent variable levels), such as comparing conjunction search reaction times against single-feature search reaction times `(Slide 9)`.

### From Research Topics to Statistical Hypotheses `(Slides 10–13)`
*   **The Hierarchical Research Process:**
    *   *Research Topic (Broad):* General area of inquiry (e.g., "How does complexity affect visual search?") `(Slide 10)`.
    *   *Research Question (Narrowed):* Specific inquiry into variables (e.g., "Do simple feature conjunctions of color and shape increase manual response time in a visual search task in healthy adults?") `(Slide 10)`.
    *   *Research Hypothesis (Operationalized):* A directional prediction specifying observable metrics (e.g., "During a visual search task, reaction time to the detection of feature conjunctions of color and shape will take longer than detecting a single feature alone in healthy adults") `(Slide 10)`.
*   **Forms of Hypotheses:**
    *   *Research Hypothesis:* Posed as a question or directional statement suggesting a specific relationship (e.g., "Consuming caffeine will increase the number of items recalled from a list") `(Slide 11)`.
    *   *Statistical Hypotheses:* Propose competing numerical values or parameter distributions, only one of which accurately expresses the population relationship `(Slide 11)`.
*   **Null and Alternate Hypotheses:**
    *   *Null Hypothesis ($H_0$):* Asserts that no special relationship or experimental effect exists (e.g., $\text{GPA}_{\text{more study}} \le \text{GPA}_{\text{less study}}$). It specifies a single exact value or boundary for testing `(Slides 12, 17)`.
    *   *Alternate Hypothesis ($H_1$):* Asserts the opposite of the null, aligning with the research prediction (e.g., $\text{GPA}_{\text{more study}} > \text{GPA}_{\text{less study}}$) `(Slide 12)`.
*   **Logical Constraints of Statistical Hypotheses:**
    *   *Mutually Exclusive:* Measured results cannot simultaneously support both $H_0$ and $H_1$ `(Slide 13)`.
    *   *Together Exhaustive:* The defined hypotheses must cover $100\%$ of all logically possible measured outcomes. Failing to account for equality (e.g., writing $<$ and $>$ without $\le$ or $\ge$) violates exhaustiveness `(Slides 13, 20–21)`.

### Epistemology of Hypothesis Testing & Critical Regions `(Slides 14–17)`
*   **Proving vs. Rejecting:** The null hypothesis can *never* be logically proven true because future observations could always falsify it. Studies conclude by either *rejecting* $H_0$ or *failing to reject (retaining)* $H_0$ `(Slides 12, 14)`.
*   **Critical Values and Tails:**
    *   *One-Tailed Test:* Establishes a single critical value ($\alpha$) in one tail of the distribution, testing for an effect in a specifically predicted direction `(Slide 15)`.
    *   *Two-Tailed Test:* Splits the critical region into two tails ($\alpha / 2$ in each), testing for an effect in either direction (increase or decrease) `(Slide 16)`.
*   **Asymmetry of Decision-Making:** Testing $H_0$ rather than $H_1$ is required because the null specifies a precise parameter value, allowing exact probability calculations. Rejecting $H_0$ is a strong decision based on observing unlikely (rare) data, whereas retaining $H_0$ is a weak decision reflecting insufficient evidence `(Slide 17)`.

### Decision Matrix & Error Analysis `(Slides 22–30)`
*   **The Four Outcomes of Statistical Decision-Making:**
    *   *True Positive (Correct Rejection of $H_0$):* Concluding an effect exists when $H_1$ is true in the population (Primary objective) `(Slides 23, 29)`.
    *   *True Negative (Correct Retention of $H_0$):* Concluding no effect exists when $H_0$ is true in the population `(Slide 23)`.
    *   *Type I Error ($\alpha$):* Rejecting $H_0$ when $H_0$ is actually true. Known as a "false alarm" or "false positive." Its probability is set directly by the experimenter via the significance level $p = \alpha$ (e.g., $0.05$ or $0.01$) `(Slides 23, 25)`.
    *   *Type II Error ($\beta$):* Retaining $H_0$ when $H_0$ is actually false ($H_1$ is true). Known as a "miss" or "false negative," occurring with probability $p = \beta$ `(Slides 23, 26)`.
*   **Epistemological Impact of Errors:**
    *   *Type I Errors* are particularly dangerous for science as a whole because false alarms mislead subsequent research trajectories and are frequently published `(Slides 25, 30)`.
    *   *Type II Errors* represent missed discoveries for an individual experimenter, but real effects are typically uncovered later through replication `(Slide 30)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Objectivity** | A standard of scientific measurement defined by the minimization of experimenter bias, subjective interpretation, and arbitrary data recording during observation. |
| **Reliability** | The standard of measurement consistency ensuring that an instrument or observational procedure yields identical outputs across repeated applications under identical conditions. |
| **Internal Validity** | The degree to which an experimental design successfully rules out confounding variables (such as order or practice effects) to establish a causal link between independent and dependent variables. |
| **Sensitivity** | The capacity of a measurement instrument or experimental procedure to detect subtle distinctions matching the exact temporal or spatial scale required by the research question. |
| **Operationalization** | The methodological process of translating an abstract theoretical construct (e.g., memory, anxiety) into concrete, observable, and measurable dependent variables. |
| **Null Hypothesis ($H_0$)** | A statistical hypothesis asserting that no experimental effect or special relationship exists between variables (e.g., treatment group performance $\le$ control group performance). |
| **Alternate Hypothesis ($H_1$)** | A statistical hypothesis asserting the presence of an experimental effect, serving as the logical complement to the null hypothesis (e.g., treatment group performance $>$ control group performance). |
| **Mutually Exclusive** | A formal requirement of statistical hypotheses dictating that experimental results cannot simultaneously support or falsify both the null and alternate hypotheses. |
| **Together Exhaustive** | A formal requirement mandating that the set of statistical hypotheses encompasses $100\%$ of all mathematically possible measured values of the dependent variable. |
| **Type I Error ($\alpha$)** | An inferential error where an experimenter decides to reject the null hypothesis when it is actually true in the population (a "false positive" governed by significance level $\alpha$). |
| **Type II Error ($\beta$)** | An inferential error where an experimenter decides to retain the null hypothesis when it is actually false in the population (a "false negative" occurring with probability $\beta$). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["True State of Population"] --> B["H0 is True (No Effect)"]
    A --> C["H1 is True (Effect Exists)"]
    
    B --> D["Experimenter Decides: Retain H0"]
    B --> E["Experimenter Decides: Reject H0"]
    
    C --> F["Experimenter Decides: Retain H0"]
    C --> G["Experimenter Decides: Reject H0"]
    
    D -->|"Correct Decision"| H["True Negative"]
    E -->|"Type I Error p = alpha"| I["False Positive / False Alarm"]
    F -->|"Type II Error p = beta"| J["False Negative / Miss"]
    G -->|"Correct Decision"| K["True Positive / Power"]

    style I fill:#ffcccc,stroke:#333,stroke-width:2px
    style J fill:#ffcccc,stroke:#333,stroke-width:2px
    style H fill:#d4edda,stroke:#333,stroke-width:2px
    style K fill:#d4edda,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

*No complex mathematical or statistical equation derivations are introduced in this lecture slide set beyond foundational probability notation ($p = \alpha$, $p = \beta$) and inequality constraints for hypotheses (e.g., $H_0: \mu_1 \le \mu_2$, $H_1: \mu_1 > \mu_2$).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Internal Validity Violations
> In an experiment testing consumer preferences between two unmarked brands of soda, the two sodas are always presented in the same order (e.g., Coke first, Pepsi second). Which standard of scientific measurement does this experimental design violate?
> A. Objectivity
> B. Reliability
> C. Internal validity
> D. External validity
> E. Sensitivity
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. Internal validity**
> > **Explanation:** Presenting items in a fixed, non-counterbalanced order introduces a confounding variable known as an order effect (e.g., participants might systematically prefer the first item tasted due to thirst or fatigue). This compromises internal validity because any observed preference difference cannot be unambiguously attributed to the independent variable (brand identity) `(Slides 7–8)`.

---

> [!question] Drill 2: Operationalization of Constructs
> An experimenter is studying the effects of a new drug on memory improvement in Alzheimer's patients. The null hypothesis states that standardized memory scores for patients on the new drug are less than or equal to memory scores of patients on a placebo. In this experimental context, what is 'memory'?
> A. The independent variable
> B. The dependent variable
> C. A theoretical construct
> D. An operationalization
> E. None of these
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. A theoretical construct**
> > **Explanation:** 'Memory' is an unobservable, abstract psychological concept, making it a theoretical construct. It cannot be measured directly; it requires operationalization into a concrete observable metric (such as a standardized memory score) to function as a dependent variable `(Slides 18–19)`.

---

> [!question] Drill 3: Exhaustiveness of Statistical Hypotheses
> An experimenter formulates the following statistical hypotheses for a drug trial: $H_0$ states that memory scores on the new drug are less than placebo scores; $H_1$ states that memory scores on the new drug are greater than placebo scores. What is methodologically wrong with these hypotheses?
> A. They lack precision.
> B. They are not mutually exclusive.
> C. They are not together exhaustive.
> D. They don't make testable predictions.
> E. Nothing is wrong with the hypotheses.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. They are not together exhaustive**
> > **Explanation:** Statistical hypotheses must cover $100\%$ of all possible measured outcomes. By omitting the condition where drug scores equal placebo scores ($\text{score}_{\text{drug}} = \text{score}_{\text{placebo}}$), the hypotheses fail to be together exhaustive `(Slides 20–21)`.

---

> [!question] Drill 4: Error Identification in Hypothesis Testing
> If an experimenter decides to retain the null hypothesis ($H_0$), which type of inferential error could they possibly have committed?
> A. Type I Error
> B. Type II Error
> C. Either Type I or Type II Error
> D. Neither Type I nor Type II Error
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B. Type II Error**
> > **Explanation:** When an experimenter retains the null hypothesis, they conclude that no real effect is present. If that conclusion is correct, no error occurred. If that conclusion is false because a real effect actually exists in the population, the experimenter has missed a real effect, which constitutes a Type II error ($\beta$) `(Slides 27–28)`.