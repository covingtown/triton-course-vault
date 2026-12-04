# COGS 14B — Lecture 12: Dependent Samples t-Test

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture introduces the **dependent samples t-test** (encompassing both repeated-measures and matched-pairs experimental designs) used to analyze data when measurements are correlated across conditions. The guide details the structural differences between independent and dependent designs, the four-step hypothesis testing framework, degrees of freedom calculations ($df = n - 1$), critical region determination via t-tables, test statistic computation, and decision rules for statistical inference.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Repeated-Measures and Matched-Pair Designs (Slides 1–3)
- **Repeated-Measures (Within-Subject) Design**:
  - Defined as a research design in which the dependent variable is measured two or more times for each individual in a single sample `(Slides 1–2)`.
  - The exact same group of subjects is utilized across all experimental treatment conditions `(Slides 1–2)`.
- **Matched-Pair Design**:
  - In a matched-pair design, each individual in one sample is paired/matched with a specific individual in the other sample `(Slides 1, 3)`.
  - Matching is executed so that the two paired individuals are equivalent (or nearly equivalent) with respect to a confounding variable that the researcher wishes to control `(Slides 1, 3)`.
  - **Statistical Equivalence**: Statistically, matched-pair designs are treated identically to repeated-measures designs `(Slides 1, 3)`.

### Experimental Paradigm: The Swearing Study (Slides 4–6)
- **Independent Variable**: Participants either swear or utter neutral words while holding their hand immersed in cold water `(Slides 4–6)`.
- **Dependent Variable**: Pain reported by participants on a numeric scale ranging from 1 to 10 `(Slides 4–6)`.
- **Experimental Structure**: Implements a repeated-measures design where two distinct scores (pain under swearing condition, pain under neutral condition) are obtained for each individual `(Slides 4–6)`.

### General Form of the t-Statistic (Slide 7)
- The fundamental structural logic of the t-statistic under the null hypothesis ($H_0$ is true / no effect):
  $$\text{t} = \frac{\text{sample statistic} - \text{population parameter}}{\text{estimated standard error of statistic}}$$ `(Slide 7)`

### The Four Steps of Hypothesis Testing (Slides 8–12)
1. **Step 1**: State the Null Hypothesis ($H_0$) and Alternative Hypothesis ($H_1$) `(Slides 8–9, 12)`.
2. **Step 2**: Determine the criteria and critical regions for rejecting the null hypothesis `(Slides 9, 12, 13)`.
3. **Step 3**: Obtain a random sample of size $n$ from the population, administer the treatment(s) across conditions, and collect data to compute the test statistic `(Slides 10, 12, 20)`.
4. **Step 4**: Make a statistical decision. If the value of the test statistic is more extreme than the critical values, reject $H_0$; otherwise, fail to reject $H_0$ `(Slides 12, 23–26)`.

### Step 2: Defining Critical Regions & Degrees of Freedom (Slides 13–19)
- **Degrees of Freedom**: For dependent measures designs with sample size $n$, degrees of freedom are calculated as:
  $$df = n - 1$$ `(Slides 11, 16, 18, 21, 22)`
- **Critical Region Determination**: Using the $t$ Table with $df = n - 1$ (e.g., for $n = 9$, $df = 9 - 1 = 8$), critical $t$ thresholds are established for a given $\alpha$-level (e.g., two-tailed $\alpha = 0.05$ splits into 2.5% in each tail: $t_{\text{critical}} = \pm 2.306$) `(Slides 13–19)`.

### Step 3 & Step 4: Computation and Decision Rules (Slides 20–27)
- **Step 3 Execution**: Collect data and compute the observed test statistic $t_{\text{observed}}$ `(Slides 20–22)`.
- **Step 4 Decision Criteria**:
  - If $|t_{\text{observed}}| > t_{\text{critical}}$, **Reject $H_0$** `(Slides 24–26)`.
  - If $|t_{\text{observed}}| < t_{\text{critical}}$, **Fail to Reject $H_0$** `(Slides 24–25)`.
- *Example from Swearing Study*: With $t_{\text{observed}} = -3.00$ and $t_{\text{critical}} = \pm 2.306$, since $|-3.00| > 2.306$, the researcher rejects the null hypothesis $H_0$ `(Slides 24–26)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Repeated-Measures Design** | A within-subject experimental design where the dependent variable is measured two or more times for every individual within a single sample, utilizing the exact same group of subjects across all treatment conditions `(Slides 1–2)`. |
| **Matched-Pair Design** | A design where each individual in one sample is paired with an equivalent individual in a second sample to control for specific confounding variables; treated statistically identical to a repeated-measures design `(Slides 1, 3)`. |
| **Null Hypothesis ($H_0$)** | The baseline statistical assumption stating that there is no treatment effect or difference between experimental conditions in the population `(Slides 7–9)`. |
| **Alternative Hypothesis ($H_1$)** | The hypothesis stating that there is a significant treatment effect or difference between conditions in the population `(Slides 8–9)`. |
| **Degrees of Freedom ($df$)** | The number of independent values that can vary in a statistical calculation; calculated for dependent t-tests as $df = n - 1$, where $n$ is the number of pairs or participants `(Slides 11, 16, 18, 21, 22)`. |
| **Critical Region ($t_{\text{critical}}$)** | The boundary region(s) in a sampling distribution representing extreme outcomes unlikely to occur by chance if $H_0$ is true; values falling here result in rejection of $H_0$ `(Slides 13, 19, 24)`. |
| **Observed t-Statistic ($t_{\text{observed}}$)** | The computed test statistic derived from sample data, representing the standardized distance between the sample statistic and hypothesized population parameter `(Slides 7, 20, 24)` |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Begin Hypothesis Testing"] --> B["Step 1: State H0 and H1"]
    B --> C["Step 2: Determine Criteria & Critical Regions (df = n - 1)"]
    C --> D["Step 3: Collect Data & Compute Test Statistic (t_observed)"]
    D --> E["Step 4: Compare t_observed with t_critical"]
    E --> F{"Is |t_observed| > t_critical?"}
    F -->|"Yes"| G["Reject Null Hypothesis (H0)"]
    F -->|"No"| H["Fail to Reject Null Hypothesis (H0)"]
```

---

## 4. Quantitative & Statistical Formalism

- **General Form of the t-Statistic**:
  $$\text{t} = \frac{\text{sample statistic} - \text{population parameter}}{\text{estimated standard error of statistic}}$$ `(Slide 7, 27)`

- **Degrees of Freedom Formula**:
  $$df = n - 1$$ `(Slides 11, 16, 18, 21, 22)`

- **Decision Rule**:
  $$\text{If } |t_{\text{observed}}| > t_{\text{critical}} \implies \text{Reject } H_0$$ `(Slides 24–26)`

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Experimental Design Identification
> > [!abstract] Question
> > A researcher compares anxiety scores between two separate groups of participants: Group A receives cognitive behavioral therapy, and Group B receives pharmacotherapy. Each participant is in only one group. Is this a repeated-measures design, a matched-pair design, or an independent-measures design?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** This is an independent-measures design (or between-subjects design), because different, un-matched participants are used in each treatment condition. In contrast, a repeated-measures design uses the *same* individuals across all conditions, and a matched-pair design pairs *different* individuals who are equivalent on a controlled variable `(Slides 1–3)`.

---

> [!question] Drill 2: Degrees of Freedom Calculation
> > [!abstract] Question
> > In a repeated-measures swearing study with $N = 10$ participants, each tested under both neutral and swearing conditions, what is the degrees of freedom ($df$) used to look up the critical $t$ value?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** $df = 9$. 
> > **Explanation:** For dependent measures designs, degrees of freedom are calculated as $df = n - 1$. With $n = 10$ participants, $df = 10 - 1 = 9$ `(Slides 11, 16, 18, 21, 22)`.

---

> [!question] Drill 3: Statistical Decision Making
> > [!abstract] Question
> > For a two-tailed dependent samples t-test at $\alpha = 0.05$ with $df = 8$, the critical $t$ values are $t_{\text{critical}} = \pm 2.306$. If a researcher calculates an observed test statistic of $t_{\text{observed}} = -3.00$, what statistical decision should be made regarding the null hypothesis ($H_0$)?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Reject the Null Hypothesis ($H_0$).
> > **Explanation:** The absolute value of the observed statistic ($|-3.00| = 3.00$) is greater than the critical threshold ($3.00 > 2.306$). Therefore, the test statistic falls into the critical rejection region, leading to the rejection of $H_0$ `(Slides 24–26)`.