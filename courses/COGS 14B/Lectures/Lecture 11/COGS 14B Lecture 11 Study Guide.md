# COGS 14B — Lecture 11: Independent t-Test

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide covers the foundational mechanics, theoretical derivations, and computational steps of the **Independent Samples t-Test** across three sequential slide decks (Parts 1–3). The independent samples $t$-test is used to evaluate whether two separate populations—randomly assigned to two different treatment conditions—differ significantly on a dependent variable. 
> 
> Key conceptual pillars include:
> 1. Extending the single-sample $t$-statistic structure to two-sample mean differences `(Slides 1–20, Part 1)`.
> 2. Constructing the sampling distribution of the mean difference and calculating the pooled variance when sample sizes are equal or unequal `(Slides 1–15, Part 2)`.
> 3. Executing the four-step null hypothesis significance testing (NHST) procedure using empirical blood pressure data `(Slides 1–28, Part 3)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Part 1: Structural Foundations of the Independent Samples t-Test
- **Core Experimental Design:**
  - In a two-sample experiment, a single population is sampled, and participants are randomly assigned to either **Treatment 1** (sample size $n_1$, sample mean $\overline{X}_1$, sample variance $s_1^2$) or **Treatment 2** (sample size $n_2$, sample mean $\overline{X}_2$, sample variance $s_2^2$) `(Slides 4, 14–15, Part 1)`.
  - The independent variable is the experimental manipulation (e.g., drug administration vs. placebo), and the dependent variable is the measured outcome (e.g., blood pressure after two weeks) `(Slide 6, Part 1)`.
- **Evolution of the t-Statistic Structure:**
  - *Single-Sample t-Statistic (Null True):* Evaluates the distance between a sample mean and a population mean relative to the estimated standard error of the mean `(Slides 8–9, Part 1)`:
    $$t = \frac{\overline{X} - \mu}{s_{\overline{X}}}$$
  - *Two-Sample Mean Difference t-Statistic (Null True):* Compares the observed sample mean difference $(\overline{X}_1 - \overline{X}_2)$ against the hypothesized population mean difference $(\mu_1 - \mu_2)$, scaled by the estimated standard error of the mean difference `(Slides 10, 13, 16, Part 1)`:
    $$t = \frac{(\overline{X}_1 - \overline{X}_2) - (\mu_1 - \mu_2)}{s_{(\overline{X}_1 - \overline{X}_2)}}$$
  - Under the null hypothesis ($H_0$), there is no effect, meaning $(\mu_1 - \mu_2) = 0$. Thus, the numerator simplifies to raw observed effect $(\overline{X}_1 - \overline{X}_2)$ minus zero `(Slides 18–19, Part 1)`.
- **The Independent Samples t-Statistic Formula:**
  - Defined as the ratio of the sample mean difference to the estimate of the standard deviation of the sampling distribution of the sample mean difference `(Slide 20, Part 1)`:
    $$t_{(\overline{X}_1 - \overline{X}_2)} = \frac{(\overline{X}_1 - \overline{X}_2)}{s_{(\overline{X}_1 - \overline{X}_2)}}$$

### Part 2: Sampling Distributions & Pooled Variance Mechanics
- **Sampling Distribution of $(\overline{X}_1 - \overline{X}_2)$:**
  - Represents the distribution of differences between sample means drawn repeatedly from two populations `(Slide 3, Part 2)`.
  - The spread of this distribution is directly influenced by sample size: larger sample sizes (e.g., $N = 120$ vs. $N = 2$) yield narrower, less variable sampling distributions `(Slide 6, Part 2)`.
- **Standard Error Estimates:**
  - For individual sample means, the estimated variance of the sampling distribution is $s_{\overline{X}}^2 = \frac{s^2}{n}$ `(Slide 8, Part 2)`.
  - Adding variances yields the standard error of the difference:
    $$s_{(\overline{X}_1 - \overline{X}_2)} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$$
    *(Note: This additive formula is strictly correct only when sample sizes are equal, $n_1 = n_2$ `(Slide 9, Part 2)`).*
- **Pooled Variance ($s_p^2$):**
  - When sample sizes differ or to properly weight both samples' contributions to estimate the common population variance $\sigma^2$, we calculate the **pooled variance** `(Slides 12, 14–15, Part 2)`:
    $$s_p^2 = \frac{SS_1 + SS_2}{df_1 + df_2}$$
    where degrees of freedom for each sample are $df_1 = (n_1 - 1)$ and $df_2 = (n_2 - 1)$.
  - The estimated standard error of the mean difference using pooled variance is:
    $$s_{(\overline{X}_1 - \overline{X}_2)} = \sqrt{\frac{s_p^2}{n_1} + \frac{s_p^2}{n_2}}$$

### Part 3: Four-Step Hypothesis Testing & Blood Pressure Example Calculations
- **The Four Steps of Hypothesis Testing:**
  1. State $H_0$ and $H_1$ `(Slide 4, Part 3)`.
  2. Determine criteria for rejecting the null hypothesis (critical regions/alpha level) `(Slide 4, Part 3)`.
  3. Obtain random samples, assign to treatments, and compute the test statistic `(Slide 4, Part 3)`.
  4. Make a decision: Reject $H_0$ if the test statistic exceeds critical values; otherwise, fail to reject $H_0$ `(Slide 4, Part 3)`.
- **Step 1: Statistical Hypotheses:**
  - Null Hypothesis ($H_0$): $\mu_1 = \mu_2 \implies (\mu_1 - \mu_2) = 0$ `(Slides 5–6, Part 3)`.
  - Alternative Hypothesis ($H_1$): $\mu_1 \neq \mu_2 \implies (\mu_1 - \mu_2) \neq 0$ `(Slides 5–6, Part 3)`.
- **Step 2: Define Critical Regions of t:**
  - Calculate total degrees of freedom: $df_{total} = (n_1 - 1) + (n_2 - 1)$ `(Slides 9–10, Part 3)`. For $n_1 = 100$ and $n_2 = 100$, $df_{total} = 99 + 99 = 198$ `(Slide 9, Part 3)`.
  - If an exact $df$ is not in the $t$-table, always choose the smaller $df$ listed, which yields a more conservative, larger critical $t$ value `(Slide 10, Part 3)`.
  - For a two-tailed test with $\alpha = 0.05$, critical values are split across tails (2.5% in each tail), resulting in $t_{critical} = -1.98$ and $+1.98$ `(Slide 11, Part 3)`.
- **Step 3: Collect Data & Compute Test Statistic:**
  - *Empirical Data:* Treatment Group ($n_1 = 100, \overline{X}_1 = 122\text{ mmHg}, SS_1 = 1089, s_1^2 = 11$), Placebo Group ($n_2 = 100, \overline{X}_2 = 127\text{ mmHg}, SS_2 = 1188, s_2^2 = 12$) `(Slide 13, Part 3)`.
  - *Sub-step 1a (Sum of Squares):* $SS_1 = 1089$, $SS_2 = 1188$ `(Slide 19, Part 3)`.
  - *Sub-step 1b (Pooled Variance):* 
    $$s_p^2 = \frac{1089 + 1188}{(100 - 1) + (100 - 1)} = \frac{2277}{198} = 11.5$$ `(Slide 19, Part 3)`
  - *Sub-step 1c (Estimated Standard Error):*
    $$s_{(\overline{X}_1 - \overline{X}_2)} = \sqrt{\frac{11.5}{100} + \frac{11.5}{100}} = \sqrt{0.115 + 0.115} = \sqrt{0.23} = 0.480$$ `(Slide 21, Part 3)`
  - *Sub-step 2 (Raw Effect):*
    $$\overline{X}_1 - \overline{X}_2 = 122 - 127 = -5$$ `(Slide 23, Part 3)`
  - *Sub-step 3 (Test Statistic):*
    $$t_{(\overline{X}_1 - \overline{X}_2)} = \frac{-5}{0.480} = -10.42$$ `(Slide 25, Part 3)`
- **Step 4: Make Decision:**
  - Compare $|t_{observed}|$ to $t_{critical}$: $|-10.42| = 10.42 > 1.980$ `(Slide 28, Part 3)`.
  - **Decision:** Reject the Null Hypothesis ($H_0$) because the observed test statistic is more extreme than the critical value `(Slides 27–28, Part 3)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Independent Samples t-Test** | A parametric inferential statistical test used to determine whether two independent population means differ significantly from one another based on sample data `(Slides 3–4, Part 1)`. |
| **Pooled Variance ($s_p^2$)** | A weighted average of two sample variances used to estimate the common population variance $\sigma^2$ when calculating standard error: $s_p^2 = \frac{SS_1 + SS_2}{(n_1 - 1) + (n_2 - 1)}$ `(Slides 12, 14, Part 2)`. |
| **Sampling Distribution of $(\overline{X}_1 - \overline{X}_2)$** | The theoretical probability distribution of all possible differences between pairs of sample means drawn from two independent populations `(Slide 3, Part 2)`. |
| **Standard Error of the Mean Difference ($s_{(\overline{X}_1 - \overline{X}_2)}$)** | The estimated standard deviation of the sampling distribution of mean differences, calculated as $\sqrt{\frac{s_p^2}{n_1} + \frac{s_p^2}{n_2}}$ `(Slide 12, Part 2; Slide 21, Part 3)`. |
| **Null Hypothesis ($H_0$)** | The statistical assumption that there is no true difference between population means ($\mu_1 = \mu_2$ or $\mu_1 - \mu_2 = 0$) `(Slides 5–6, Part 3)`. |
| **Alternative Hypothesis ($H_1$)** | The statistical hypothesis that a true difference exists between population means ($\mu_1 \neq \mu_2$ or $\mu_1 - \mu_2 \neq 0$) `(Slides 5–6, Part 3)`. |
| **Total Degrees of Freedom ($df_{total}$)** | The sum of degrees of freedom across both independent samples, calculated as $df_{total} = (n_1 - 1) + (n_2 - 1)$ `(Slide 9, Part 3; Slide 14, Part 2)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Two-Sample Experiment Design"] --> B["Step 1: State Hypotheses"]
    B --> C["H0: mu1 = mu2 (Difference = 0)"]
    B --> D["H1: mu1 != mu2 (Difference != 0)"]
    A --> E["Step 2: Define Critical Regions"]
    E --> F["Calculate dftotal = (n1 - 1) + (n2 - 1)"]
    F --> G["Select Alpha Level (alpha = 0.05, Two-Tailed)"]
    G --> H["Determine t_critical (e.g., +/- 1.98)"]
    A --> I["Step 3: Compute Test Statistic"]
    I --> J["Sub-step 1a: Compute SS1 and SS2"]
    J --> K["Sub-step 1b: Compute Pooled Variance sp^2"]
    K --> L["Sub-step 1c: Compute Standard Error s_(X1 - X2)"]
    I --> M["Sub-step 2: Compute Raw Effect (X1 - X2)"]
    L & M --> N["Sub-step 3: Compute t = (X1 - X2) / s_(X1 - X2)"]
    A --> O["Step 4: Make Statistical Decision"]
    N & H --> O
    O --> P["If |t_observed| > t_critical: Reject H0"]
    O --> Q["If |t_observed| <= t_critical: Fail to Reject H0"]
```

---

## 4. Quantitative & Statistical Formalism

- **Estimated Variance of a Single Sample Mean:**
  $$s_{\overline{X}}^2 = \frac{s^2}{n}$$

- **Additive Standard Error of the Mean Difference (Equal Sample Sizes):**
  $$s_{(\overline{X}_1 - \overline{X}_2)} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$$

- **Pooled Variance Formula:**
  $$s_p^2 = \frac{SS_1 + SS_2}{df_1 + df_2} \quad \text{where} \quad df_1 = (n_1 - 1), \; df_2 = (n_2 - 1)$$

- **Standard Error Using Pooled Variance:**
  $$s_{(\overline{X}_1 - \overline{X}_2)} = \sqrt{\frac{s_p^2}{n_1} + \frac{s_p^2}{n_2}}$$

- **Independent Samples t-Statistic Formula:**
  $$t_{(\overline{X}_1 - \overline{X}_2)} = \frac{(\overline{X}_1 - \overline{X}_2) - (\mu_1 - \mu_2)}{s_{(\overline{X}_1 - \overline{X}_2)}} = \frac{\overline{X}_1 - \overline{X}_2}{s_{(\overline{X}_1 - \overline{X}_2)}} \quad (\text{when } H_0: \mu_1 - \mu_2 = 0)$$

- **Degrees of Freedom Total:**
  $$df_{total} = (n_1 - 1) + (n_2 - 1)$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Null Hypothesis Formulation
> In an independent samples t-test evaluating the impact of a new cognitive training regimen on memory scores, what are the correct null and alternative hypotheses expressed in terms of population means?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - Null Hypothesis ($H_0$): $\mu_1 = \mu_2$ (or $\mu_1 - \mu_2 = 0$), stating that the cognitive training has no effect on the population mean memory score.
> > - Alternative Hypothesis ($H_1$): $\mu_1 \neq \mu_2$ (or $\mu_1 - \mu_2 \neq 0$), stating that the training produces a difference in population mean memory scores `(Slides 5–6, Part 3)`.

> [!question] Drill 2: Degrees of Freedom Selection
> Suppose you conduct an independent samples t-test with $n_1 = 45$ participants in the treatment group and $n_2 = 60$ participants in the control group. If the exact $df_{total}$ is not listed in your statistical table, how should you select your critical $t$ value?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > First, calculate total degrees of freedom: $df_{total} = (n_1 - 1) + (n_2 - 1) = (45 - 1) + (60 - 1) = 44 + 59 = 103$ `(Slide 9, Part 3)`. If $df = 103$ is not in the $t$-table, you must **always choose the smaller $df$ listed** in the table, which results in a larger critical $t$ value and a more conservative test threshold `(Slide 10, Part 3)`.

> [!question] Drill 3: Pooled Variance Computation Mechanics
> Given two independent samples where $SS_1 = 400$, $SS_2 = 600$, $n_1 = 26$, and $n_2 = 26$, calculate the pooled variance ($s_p^2$).
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Calculate degrees of freedom for each sample: $df_1 = 26 - 1 = 25$, $df_2 = 26 - 1 = 25$ `(Slide 14, Part 2)`.
> > 2. Apply the pooled variance formula: 
> >    $$s_p^2 = \frac{SS_1 + SS_2}{df_1 + df_2} = \frac{400 + 600}{25 + 25} = \frac{1000}{50} = 20$$ `(Slide 14, Part 2; Slide 19, Part 3)`.

> [!question] Drill 4: Decision Making in NHST
> An independent samples $t$-test yields an observed test statistic of $t = -2.65$. For a two-tailed test with $\alpha = 0.05$ and $df = 198$, the critical $t$ values are $\pm 1.98$. What is your statistical decision regarding $H_0$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > **Reject the Null Hypothesis ($H_0$).** 
> > *Explanation:* You compare the absolute value of the observed test statistic to the critical threshold: $|-2.65| = 2.65$. Because $2.65 > 1.98$ ($t_{observed} > t_{critical}$), the result falls into the rejection region, indicating that the observed mean difference is statistically significant at the $\alpha = 0.05$ level `(Slides 27–28, Part 3)`.