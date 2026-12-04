# COGS 14B — Lecture 10: Introduction to the t-Statistic & Hypothesis Testing with Unknown Variance

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> Lecture 10 transitions inferential statistics from the z-test (which assumes known population variance $\sigma^2$) to the single-sample **t-test**, which is required when population variance is unknown and must be estimated from sample variance $s^2$. Because estimating variance introduces sampling error, the resulting **t-distribution** is flatter and more dispersed than the standard normal (z) distribution, possessing heavier tails that depend strictly on **degrees of freedom ($df = n - 1$)**. As sample size $n$ approaches infinity, the t-distribution converges asymptotically to the standard normal distribution. This lecture details the four-step hypothesis testing protocol using $t$, the mechanics of unbiased variance estimation, degrees of freedom, and the precise definition and interpretation of **p-values**.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### 1.1 From z-Test to t-Test: The Problem of Unknown Population Variance
- **Limitations of the z-Test:** The z-test requires complete knowledge of population parameters ($\mu$ and $\sigma$). In real-world cognitive science and psychological research, the true population standard deviation $\sigma$ is almost never known `(Intro to t-Statistic Part 1, Slides 2–3)` `(Master t-Distribution Deck, Slides 2–5)`.
- **Parameter Estimation:** Researchers must rely on sample statistics ($X$ and $s$) to estimate unknown population parameters ($\mu$ and $\sigma^2$) `(Intro to t-Statistic Part 1, Slides 6–7)` `(Master t-Distribution Deck, Slides 12–13)`.
- **Unbiased Variance Estimation:** To correct for underestimation inherent in samples, sample variance $s^2$ divides the Sum of Squares ($SS$) by $n - 1$ instead of $N$ `(Intro to t-Statistic Part 1, Slides 8–11)` `(Master t-Distribution Deck, Slides 14–19)`:
  $$\text{Population Variance: } \sigma^2 = \frac{\sum (X_i - \mu)^2}{N}$$
  $$\text{Sample Variance: } s^2 = \frac{\sum (X_i - \bar{X})^2}{n - 1} = \frac{SS}{df}$$

### 1.2 Estimated Standard Error and the t-Statistic Formula
- **True Standard Error vs. Estimated Standard Error:** When $\sigma$ is known, true standard error is $\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$. When $\sigma$ is unknown, we substitute $s$ for $\sigma$ to compute the **estimated standard error** `(Intro to t-Statistic Part 1, Slides 16–18)` `(Master t-Distribution Deck, Slides 23–25)`:
  $$s_{\bar{X}} = \frac{s}{\sqrt{n}} = \sqrt{\frac{s^2}{n}}$$
- **The Single-Sample t-Statistic:** Analogous to the z-score, the t-statistic measures how many estimated standard errors an observed sample mean is from the hypothesized population mean `(Intro to t-Statistic Part 1, Slides 19–20)` `(Master t-Distribution Deck, Slides 26–27)`:
  $$t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}}$$

### 1.3 Degrees of Freedom ($df$)
- **Definition:** The number of degrees of freedom ($df = \nu$, "nu") represents the number of statistically independent values entering into the final calculation of a statistic `(Intro to t-Statistic Part 3, Slides 13–14)` `(Master t-Distribution Deck, Tabs 141–143)`.
- **Empirical Mechanics:** For sample variance $s^2$, $df = n - 1$. Once $n-1$ deviations from the sample mean are known, the final deviation is mathematically constrained because the sum of deviations around the sample mean must equal zero ($\sum (X_i - \bar{X}) = 0$) `(Intro to t-Statistic Part 3, Slides 16–20)` `(Master t-Distribution Deck, Slides 160–180)`.
- **Information Index:** Degrees of freedom index how much information $s^2$ contains about $\sigma^2$ `(Intro to t-Statistic Part 3, Slide 15)` `(Master t-Distribution Deck, Slide 144)`.

### 1.4 Student’s t-Distribution vs. Standard Normal z-Distribution
- **Historical Context:** Developed by William Sealy Gosset (publishing under the pseudonym "Student" while working at the Guinness Brewery) in consultation with Karl Pearson and Ronald Fisher `(Master t-Distribution Deck, Slides 133–138)`.
- **Distributional Characteristics:** 
  - With small sample sizes ($n$ small, $df$ small), the t-distribution has more extreme values (heavier tails) than the z-distribution because $s^2$ is a variable estimate of $\sigma^2$ `(Intro to t-Statistic Part 3, Slides 10)` `(Master t-Distribution Deck, Slide 123)`.
  - Critical values of $t$ are more extreme (further from zero) than $z$ critical values for a given $\alpha$ level (e.g., for $\alpha = 0.05$ two-tailed, $z_{\text{crit}} = \pm 1.96$, whereas for $df = 3$, $t_{\text{crit}} = \pm 3.182$) `(Intro to t-Statistic Part 4, Slides 10–13)` `(Master t-Distribution Deck, Slides 202–215)`.
  - As $n$ and $df$ increase, the t-distribution approaches the standard normal distribution asymptotically `(Intro to t-Statistic Part 3, Slide 10)` `(Master t-Distribution Deck, Slide 123)`.

### 1.5 Four Steps to Hypothesis Testing Using the t-Statistic
1. **Step 1: State Hypotheses:** Establish Null ($H_0: \mu = \mu_0$) and Alternative ($H_1: \mu \neq \mu_0$) hypotheses `(Hypothesis Testing using t, Slides 4–5)` `(Master t-Distribution Deck, Slides 234–236)`.
2. **Step 2: Determine Critical Regions:** Select significance level $\alpha$ (e.g., $0.05$), calculate degrees of freedom ($df = n - 1$), and find the critical $t$-values from the t-table. *Rule of thumb for table lookup:* Always choose the smaller $df$ if exact $df$ is not listed, yielding a more conservative (larger) critical $t$ `(Hypothesis Testing using t, Slides 6–9)` `(Master t-Distribution Deck, Slides 237–243)`.
3. **Step 3: Collect Data and Compute Test Statistic:** Calculate sample mean $\bar{X}$, sample variance $s^2$, estimated standard error $s_{\bar{X}}$, and the observed $t$ statistic `(Hypothesis Testing using t, Slides 10–15)` `(Master t-Distribution Deck, Slides 247–256)`:
   $$t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}}, \quad s_{\bar{X}} = \frac{s}{\sqrt{n}}$$
4. **Step 4: Make Decision:** Compare $|t_{\text{observed}}|$ to $|t_{\text{critical}}|$. If $|t_{\text{obs}}| \ge |t_{\text{crit}}|$, reject $H_0$. Otherwise, fail to reject (retain) $H_0$ `(Hypothesis Testing using t, Slides 16–18)` `(Master t-Distribution Deck, Slides 257–259)`.

### 1.6 P-Values in Hypothesis Testing
- **Definition:** A p-value is the probability of obtaining a random sample with the observed effect, or an effect more extreme, *if the null hypothesis is true* `(P-values, Slide 3)` `(P-values, Slide 9)`.
- **Critical Distinction:** The p-value is **not** the probability that the null hypothesis ($H_0$) is true `(P-values, Slide 9)`.
- **One-Tailed vs. Two-Tailed:** One-tailed p-values evaluate extremity in a single specified tail; two-tailed p-values evaluate extremity across both tails of the distribution `(P-values, Slides 2–3)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Degrees of Freedom ($df$)** | The number of independent values in a sample calculation that can vary freely; calculated as $df = n - 1$ for single-sample variance and t-tests. Empirically indexes the amount of information sample variance $s^2$ contains about $\sigma^2$. |
| **Estimated Standard Error ($s_{\bar{X}}$)** | An estimate of the standard distance between a sample mean ($\bar{X}$) and the population mean ($\mu$), calculated as $s_{\bar{X}} = \frac{s}{\sqrt{n}}$ using sample standard deviation $s$ when population $\sigma$ is unknown. |
| **Sample Variance ($s^2$)** | An unbiased estimator of population variance $\sigma^2$, calculated by dividing Sum of Squares ($SS$) by $n - 1$ instead of $N$ to correct for underestimation: $s^2 = \frac{\sum(X_i - \bar{X})^2}{n - 1}$. |
| **t-Statistic ($t_{\bar{X}}$)** | A test statistic used when population variance is unknown, calculated as $t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}}$. Follows Student’s t-distribution with $df = n - 1$. |
| **Student’s t-Distribution** | A family of symmetric, bell-shaped probability distributions heavier-tailed than the normal distribution, parameterized entirely by degrees of freedom ($\nu$). Converges to the standard normal distribution as $n \to \infty$. |
| **P-Value** | The exact probability of observing a sample test statistic as extreme as (or more extreme than) the one computed from sample data, assuming the null hypothesis ($H_0$) is true. |
| **Type I Error ($\alpha$)** | Rejecting the null hypothesis when $H_0$ is actually true (a false positive), bounded by the significance level $\alpha$. |
| **Type II Error ($\beta$)** | Failing to reject the null hypothesis when the null is false and a true treatment effect exists (a false negative). |
| **Statistical Power ($1 - \beta$)** | The probability of correctly rejecting a false null hypothesis when a true effect exists in the population. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Begin Hypothesis Test"] --> B{"Is Population Variance (σ²) Known?"}
    B -->|"Yes"| C["Use z-Test Formula: z = (X̄ - μ) / σ_X̄"]
    B -->|"No"| D["Estimate Variance via Sample Variance: s² = SS / (n - 1)"]
    D --> E["Calculate Estimated Standard Error: s_X̄ = s / √n"]
    E --> F["Compute t-Statistic: t_X̄ = (X̄ - μ) / s_X̄"]
    F --> G["Determine Degrees of Freedom: df = n - 1"]
    G --> H["Look up Critical t in t-Table for Given α and df"]
    H --> I{"Is |t_observed| ≥ |t_critical|?"}
    I -->|"Yes"| J["Reject H₀ (Statistically Significant Effect)"]
    I -->|"No"| K["Fail to Reject / Retain H₀"]
```

---

## 4. Quantitative & Statistical Formalism

- **Sum of Squares (Sample):**
  $$SS = \sum (X_i - \bar{X})^2$$

- **Sample Variance (Unbiased Estimator):**
  $$s^2 = \frac{SS}{n - 1} = \frac{\sum (X_i - \bar{X})^2}{n - 1}$$

- **Sample Standard Deviation:**
  $$s = \sqrt{s^2} = \sqrt{\frac{\sum (X_i - \bar{X})^2}{n - 1}}$$

- **Estimated Standard Error of the Mean:**
  $$s_{\bar{X}} = \frac{s}{\sqrt{n}} = \sqrt{\frac{s^2}{n}}$$

- **Single-Sample t-Statistic:**
  $$t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}}$$

- **Degrees of Freedom:**
  $$df = n - 1$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Statistical Assumptions & Variance Estimation
> Why must we use the t-statistic instead of the z-statistic when conducting a single-sample hypothesis test in standard psychological experiments?
>
> > [!faq]- Click to reveal solution
> > **Answer:** We must use the t-statistic because the true population standard deviation ($\sigma$) is unknown in nearly all real-world research scenarios. When $\sigma$ is unknown, we must estimate population variance using sample variance ($s^2 = \frac{SS}{n-1}$), which introduces additional estimation variability. This necessitates using the t-distribution (which accounts for sample size via degrees of freedom) rather than the standard normal z-distribution `(Intro to t-Statistic Part 4, Slide 18)`.

---

<div></div>

> [!question] Drill 2: Degrees of Freedom Mechanics
> A researcher collects a random sample of $n = 10$ participants to test a cognitive enhancement drug using a single-sample t-test. What are the degrees of freedom associated with the t-statistic, and what do they represent?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The degrees of freedom are $df = n - 1 = 10 - 1 = 9$. Degrees of freedom represent the number of independent values in the final calculation that are free to vary. Specifically, when computing sample variance $s^2$, once $n-1$ deviations from the sample mean are known, the final deviation is mathematically locked because the sum of deviations around the sample mean must equal zero `(Intro to t-Statistic Part 3, Slides 14–20)`.

---

<div></div>

> [!question] Drill 3: Critical Value Adjustments
> With $\alpha = 0.05$ (two-tailed), the critical t-values for $df = 8$ are $t = \pm 2.306$. If the sample size is increased such that $df = 20$ (holding all else constant), what happens to the critical values of $t$, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **They would decrease (move closer to zero)** `(Intro to t-Statistic Part 4, Slide 19)`. As degrees of freedom and sample size increase, sample variance becomes a more precise and stable estimate of population variance. Consequently, the t-distribution becomes less spread out (narrower tails), approaching the standard normal z-distribution ($z_{\text{crit}} = \pm 1.96$ for $\alpha = 0.05$), so critical values move closer to zero.

---

<div></div>

> [!question] Drill 4: P-Value Interpretation
> A study investigating the effect of monetary incentives on Facebook usage reports a statistically significant result, $t(99) = 1.961, p = 0.046$. A student claims: "There is a $4.6\%$ probability that the null hypothesis is true." Is this statement correct?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **No, this statement is completely incorrect.** A p-value is **not** the probability that the null hypothesis is true `(P-values, Slide 9)`. The correct interpretation is that $p = 0.046$ represents the probability of obtaining a sample mean as extreme as (or more extreme than) the one observed, *assuming that the null hypothesis ($H_0$) is true* `(P-values, Slide 3)`.