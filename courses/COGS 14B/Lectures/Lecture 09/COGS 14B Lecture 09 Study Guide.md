# COGS 14B — Lecture 09: Hypothesis Testing Framework, Errors, Power, & The t-Statistic

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide establishes the theoretical mechanics of hypothesis testing, decision errors ($\alpha$ and $\beta$), statistical power ($1-\beta$), standardized effect sizes (Cohen's $d$), $p$-values, and the transition from the $z$-test to Student's $t$-test. Grounded entirely in lecture slide decks `(Slides 1–415)`, the document details the four-fold contingency matrix of statistical decisions, the analytical determinants of statistical power, directional versus non-directional hypotheses, and the mathematical correction of sample variance ($s^2$) via degrees of freedom ($\nu = n - 1$) to account for estimation uncertainty.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Hypothesis Testing Decisions & Error Matrix
- **The Four-Fold Decision Matrix (`Slides 3–14`)**:
  - Statistical decision theory frames hypothesis testing as a binary decision process mapped against the binary state of population truth.
  - **Null Hypothesis ($H_0$)**: Assumes no treatment effect, no difference, or baseline population parameters ($\mu_{\text{treatment}} = \mu_{\text{without treatment}}$ or $\mu_0 = \mu_1$).
  - **Alternative Hypothesis ($H_1$)**: Assumes a real effect or difference exists in the population ($\mu_{\text{treatment}} \neq \mu_{\text{without treatment}}$).
  - **Correct Retention**: Retaining $H_0$ when $H_0$ is true ($p = 1 - \alpha$).
  - **Correct Rejection (Power)**: Rejecting $H_0$ when $H_1$ is true ($p = 1 - \beta$).
  - **Type I Error ($\alpha$ Error / "False Alarm")**: Rejecting $H_0$ when $H_0$ is actually true. The probability of a Type I error, given that $H_0$ is true, is defined by the significance level $\alpha$ `(Slides 37–39)`:
    $$\text{p}(\text{Type I Error} \mid H_0 \text{ True}) = \alpha$$
    $$\text{p}(\text{Type I Error} \mid H_1 \text{ True}) = 0$$
  - **Type II Error ($\beta$ Error / "Miss")**: Retaining $H_0$ when a real effect ($H_1$) is actually present in the population `(Slides 41–42)`:
    $$\text{p}(\text{Type II Error} \mid H_0 \text{ True}) = 0$$
    $$\text{p}(\text{Type II Error} \mid H_1 \text{ True}) = \beta$$

- **The Null Hypothesis Logic & The Black Swan Problem (`Slides 30–33`)**:
  - **Never "Accept" $H_0$**: Sample data can never prove or accept the null hypothesis. Researchers only **"Retain $H_0$"** or **"Fail to Reject $H_0$"**.
  - **Absence of Evidence $\neq$ Evidence of Absence**: Failing to observe an effect in a sample does not mean the effect is absent in the population; the experimental design may lack power or look in the wrong way.
  - **Black Swan Metaphor**: No amount of observed white swans can logically prove that *all* swans are white, but observing a single black swan immediately disproves the universal claim.

---

### Statistical Power & Its Determinants
- **Definition of Statistical Power (`Slides 46–47`)**:
  - Power is the probability that a statistical test will correctly reject a false null hypothesis:
    $$\text{Power} = 1 - \beta = \text{p}(\text{Reject } H_0 \mid H_1 \text{ True})$$
- **Graphical Visualization (`Slides 55–60`)**:
  - Visualized as the overlap between the distribution of sample means under $H_0$ ($\mu_0$) and the distribution of sample means under $H_1$ ($\mu_1$). Power represents the proportion of the $H_1$ sampling distribution that falls beyond the critical boundary established by $z_{\text{critical}}$ `(Slides 59–60)`.
- **Five Core Factors Affecting Statistical Power (`Slides 73–118`)**:
  1. **Size of the Effect in the Population (`Slides 77–80`)**: Larger effect sizes $(\mu_{\text{alternative}} - \mu_{\text{null}})$ increase the separation between the $H_0$ and $H_1$ distributions, decreasing $\beta$ and increasing power.
  2. **Variability in the Populations (`Slides 81–87`)**: Lower population variance $(\sigma^2)$ tightens the sampling distributions, reducing overlap and increasing power.
  3. **Sample Size ($n$) (`Slides 88–94`)**: Larger sample sizes reduce standard error ($\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}}$), narrowing sampling distributions and amplifying power.
  4. **Alpha Level ($\alpha$) (`Slides 95–104`)**: Increasing $\alpha$ (e.g., from $0.01$ to $0.05$) moves the critical boundary closer to the mean, increasing power but also increasing Type I error risk.
  5. **Directional vs. Non-Directional Hypotheses (`Slides 105–119`)**: One-tailed (directional) tests place the entire critical region in a single tail, lowering the critical threshold (e.g., $z_{\text{critical}} = 1.64$ vs. $1.96$ for $\alpha = 0.05$), thereby increasing power for effects in the predicted direction.

---

### Sundry Topics: Standardized Effect Sizes & $P$-Values
- **Statistical Significance vs. Practical Significance (`Slides 148–149`)**:
  - **Statistical Significance**: Evaluates whether an observed effect is unlikely to occur strictly by chance under $H_0$.
  - **Practical Significance**: Evaluates whether the magnitude of the observed effect is meaningful, valuable, or clinically relevant in the real world.
- **Cohen’s $d$ (`Slides 151–162`)**:
  - A standardized measure of effect size expressing the mean difference in terms of population standard deviation units:
    $$d = \frac{\mu_{\text{alternative}} - \mu_{\text{null}}}{\sigma}$$
  - *Crucial Methodological Distinction*: Cohen's $d$ utilizes the **population standard deviation ($\sigma$)**, *not* the standard error of the mean $(\sigma_{\bar{x}})$.
- **Definition of a $P$-Value (`Slides 165–183`)**:
  - The probability of obtaining a random sample with the observed test statistic (or a more extreme test statistic), assuming that the null hypothesis is true.
  - **Common Misconception**: The $p$-value is **NOT** the probability that the null hypothesis is true `(Slides 180–183)`. It is a conditional probability statement: $\text{p}(\text{Data} \mid H_0 \text{ True})$.

---

### Transition from $Z$-Test to Student’s $T$-Test
- **Limitations of the $Z$-Test (`Slides 188`)**:
  - Requires prior, exact knowledge of the population mean ($\mu$) and population standard deviation ($\sigma$). In actual behavioral research, population parameters are virtually never known.
- **Sample Variance Estimation & Degrees of Freedom (`Slides 198–211`)**:
  - When population variance $\sigma^2$ is unknown, researchers must estimate it using sample variance $s^2$.
  - Unbiased estimator formula divides sum of squares ($SS$) by $n - 1$ instead of $n$ to correct for downward bias in sample dispersion.
  - **Degrees of Freedom ($\nu = n - 1$)**: Represents the number of independent values available to estimate population variance after accounting for constraints (such as estimating the sample mean $\bar{X}$) `(Slides 329–366)`.
- **The $t$-Statistic Formula (`Slides 211–216`)**:
  - Replaces population parameters with sample statistics and estimated standard error ($s_{\bar{x}}$):
    $$t = \frac{\bar{X} - \mu}{s_{\bar{x}}} \quad \text{where} \quad s_{\bar{x}} = \frac{s}{\sqrt{n}} \quad \text{and} \quad s = \sqrt{\frac{SS}{n - 1}}$$
- **Student’s $t$-Distribution vs. Unit Normal ($Z$) Distribution (`Slides 302–310`, `410`)**:
  - Because $s^2$ fluctuates across random samples, the $t$-distribution possesses fatter tails than the standard normal distribution (more extreme values are more probable at small sample sizes).
  - As sample size $n$ (and thus $df$) approaches infinity $(\infty)$, the $t$-distribution converges asymptotically to the normal $z$-distribution `(Slides 307)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Type I Error ($\alpha$)** | Rejecting the null hypothesis ($H_0$) when $H_0$ is actually true in the population. Mechanics: Represents a "False Alarm" governed directly by the chosen significance threshold $\alpha$ (e.g., $0.05$). |
| **Type II Error ($\beta$)** | Retaining the null hypothesis ($H_0$) when the alternative hypothesis ($H_1$) is actually true in the population. Mechanics: Represents a "Miss," controlled by sample size, effect size, variance, and $\alpha$. |
| **Statistical Power** | The probability that a hypothesis test will successfully reject a false null hypothesis. Mechanics: Quantified as $1 - \beta$, representing the proportion of the $H_1$ sampling distribution exceeding $z_{\text{critical}}$ or $t_{\text{critical}}$. |
| **Cohen’s $d$** | A standardized effect size index expressing mean separation relative to population dispersion. Mechanics: Calculated as $d = \frac{\mu_{\text{alt}} - \mu_{\text{null}}}{\sigma}$, utilizing population standard deviation $\sigma$, not standard error. |
| **$P$-Value** | The conditional probability of observing sample data as extreme as (or more extreme than) the empirical result, given that $H_0$ is true. Mechanics: $\text{p}(\text{Sample Data} \mid H_0 \text{ True})$. Never represents $\text{p}(H_0 \text{ True})$. |
| **Degrees of Freedom ($df$)** | The count of independent values free to vary in estimating a population parameter. Mechanics: Defined for single-sample variance estimation as $df = n - 1$, indexing the information content of sample variance $s^2$. |
| **Estimated Standard Error ($s_{\bar{x}}$)**| The estimated standard deviation of the sampling distribution of sample means when population $\sigma$ is unknown. Mechanics: Calculated as $s_{\bar{x}} = \frac{s}{\sqrt{n}}$, substituting sample standard deviation $s$ for population $\sigma$. |
| **Directional Hypothesis** | A one-tailed statistical hypothesis predicting the specific direction of a treatment effect ($\mu_{\text{treatment}} > \mu_{\text{control}}$). Mechanics: Places the entire alpha rejection region into one tail, lowering critical thresholds and boosting power. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Population Parameter Status"] -->|"True State: H0 is True"| B["No Effect Present"]
    A -->|"True State: H1 is True"| C["Real Effect Present"]
    
    B -->|"Researcher Decision: Retain H0"| D["Correct Retention (Probability = 1 - α)"]
    B -->|"Researcher Decision: Reject H0"| E["Type I Error / False Alarm (Probability = α)"]
    
    C -->|"Researcher Decision: Retain H0"| F["Type II Error / Miss (Probability = β)"]
    C -->|"Researcher Decision: Reject H0"| G["Statistical Power / Correct Rejection (Probability = 1 - β)"]

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style D fill:#bbf,stroke:#333,stroke-width:2px
    style G fill:#bbf,stroke:#333,stroke-width:2px
    style E fill:#fbb,stroke:#333,stroke-width:2px
    style F fill:#fbb,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

- **Estimated Standard Deviation ($s$)**:
  $$s = \sqrt{\frac{SS}{n - 1}} \quad \text{where} \quad SS = \sum (X - \bar{X})^2$$

- **Estimated Standard Error of the Mean ($s_{\bar{x}}$)**:
  $$s_{\bar{x}} = \frac{s}{\sqrt{n}}$$

- **One-Sample $t$-Statistic**:
  $$t = \frac{\bar{X} - \mu_0}{s_{\bar{x}}}$$

- **Degrees of Freedom ($\nu$)**:
  $$\nu = n - 1$$

- **Standardized Effect Size (Cohen’s $d$)**:
  $$d = \frac{\mu_{\text{alternative}} - \mu_{\text{null}}}{\sigma}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Type I and Type II Error Mechanics
> A clinical researcher investigates a novel cognitive training program. Unknown to the researcher, the program has zero actual impact on cognitive performance ($\mu_{\text{treatment}} = \mu_{\text{control}}$). However, due to random sampling fluctuation, the researcher obtains an extreme sample mean, rejects $H_0$, and publishes that the program works. What specific statistical error has been committed?
>
> > [!faq]- Click to reveal solution
> > **Answer:** A **Type I Error** (Alpha Error or "False Alarm").
> > **Explanation:** A Type I error occurs strictly when the null hypothesis is true in the population ($H_0$ is true, meaning no effect exists), but the researcher's sample test statistic falls into the critical rejection region, leading to the incorrect rejection of $H_0$. The probability of this occurrence is bounded by $\alpha$.

---

> [!question] Drill 2: Statistical Power Determinants
> Which of the following experimental modifications is guaranteed to **decrease** statistical power, assuming all other parameters remain constant?
> A. Increasing the sample size ($n$) from 20 to 100.
> B. Increasing the population effect size $(\mu_1 - \mu_0)$.
> C. Decreasing the significance level ($\alpha$) from $0.05$ to $0.01$.
> D. Decreasing population variability ($\sigma^2$).
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. Decreasing the significance level ($\alpha$) from $0.05$ to $0.01$.**
> > **Explanation:** Power is the probability of rejecting a false null hypothesis ($1 - \beta$). Decreasing $\alpha$ (making the critical threshold more stringent, e.g., moving from $z = \pm 1.96$ to $z = \pm 2.575$) shrinks the rejection region in the $H_1$ distribution, which reduces statistical power. Conversely, increasing sample size ($A$), increasing effect size ($B$), and reducing population variability ($D$) all *increase* statistical power.

---

> [!question] Drill 3: $Z$-Test vs. $T$-Test Variance Estimation
> Why do critical values for a two-tailed $t$-test (with small sample sizes) have more extreme values than a standard $Z$-test at $\alpha = 0.05$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Because the $t$-test utilizes estimated sample variance ($s^2$) rather than the true population variance ($\sigma^2$).
> > **Explanation:** Because $s^2$ fluctuates across different random samples, estimating population variance introduces additional uncertainty. This added sampling variability causes the sampling distribution of $t$ to have fatter tails than the normal $z$-distribution, requiring more extreme critical values (e.g., $t_{\text{critical}} = 12.7$ at $df = 1$) to capture the same $\alpha = 0.05$ rejection area until $n$ approaches infinity.