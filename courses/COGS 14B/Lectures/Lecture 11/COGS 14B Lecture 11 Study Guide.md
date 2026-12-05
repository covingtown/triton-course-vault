# COGS 14B Lecture 11: Independent Samples t-test

## What this lecture is about

The independent samples t-test compares the means of two separate groups to decide whether a treatment had an effect ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=3|S1.3]]). It extends the one-sample t-test: the same structure of an effect divided by an estimated standard error applies, but now the effect is a difference between two sample means ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=10|S1.10]]). The test statistic is built piece by piece, shows why the standard error needs a pooled variance, and finishes with a full blood pressure example run through the four steps of hypothesis testing ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=4|S3.4]]).

## Which t-test: independent or dependent

Two versions of the t-test are in the toolbox: the independent samples t-test and the dependent samples t-test ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=3|S1.3]]). The independent version is the focus here, where two separate samples receive different treatments.

## The two-sample experiment

A population is randomly assigned into two samples, of sizes n₁ and n₂. Each sample gets its own treatment, and each yields a sample mean and a sample variance ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=4|S1.4]]).

```mermaid
flowchart LR
    P[Population] --> R[Random Assignment]
    R --> S1["Sample 1 (n1)"]
    R --> S2["Sample 2 (n2)"]
    S1 --> T1[Treatment 1]
    S2 --> T2[Treatment 2]
    T1 --> D1["X̄1, s1²"]
    T2 --> D2["X̄2, s2²"]
    D1 --- D2
```

([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=4|S1.4]])

The running example is a blood pressure study. The independent variable is the drug given to participants, and the dependent variable is blood pressure after two weeks. Sample 1 is the treatment group, Sample 2 is the placebo group, and each has n = 100 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=6|S1.6]]).

Because the two groups are compared directly, the **measure of effect** is the difference between the sample means, (X̄₁ − X̄₂) ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=12|S1.12]]).

## Building the test statistic

### Start from the one-sample t

The structure of a t statistic is always the same: the sample mean minus the population mean (the value expected if H₀ is true, that is, if there is no effect), divided by the estimated standard error of the mean ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=8|S1.8]]). For one mean:

$$t_{\bar X} = \frac{\bar X - \mu}{s_{\bar X}}$$
Here X̄ is the sample mean, μ the population mean if H₀ is true, and s_X̄ the estimated standard error of the mean ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=9|S1.9]]).

### Move to two means

For two means, every piece becomes a "difference": the sample mean difference minus the population mean difference (if H₀ is true), divided by the estimated standard error of the mean difference ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=10|S1.10]]). The sample mean difference is the effect, (X̄₁ − X̄₂) ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=13|S1.13]]).

### What goes in the population mean difference

To state the population difference, picture a hypothetical world. The same population is given Treatment 1, giving a population with mean μ₁, and given Treatment 2, giving a population with mean μ₂. Sample 1 is drawn from the first and Sample 2 from the second ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=15|S1.15]]).

```mermaid
flowchart LR
    P[Population] --> A[Treatment 1]
    P --> B[Treatment 2]
    A --> PA["Population with Treatment 1 (μ1)"]
    B --> PB["Population with Treatment 2 (μ2)"]
    PA --> S1["Sample 1 (n1): X̄1, s1²"]
    PB --> S2["Sample 2 (n2): X̄2, s2²"]
```

A dashed box labelled Hypothetical encloses the two treatments, the two treated populations and the two samples. ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=15|S1.15]])

The statistic with the population difference written out is:

$$t = \frac{(\bar X_1 - \bar X_2) - (\mu_1 - \mu_2)}{\text{estimated standard error of the mean difference}}$$
([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=16|S1.16]])

If H₀ is true, the treatment has no effect, so (μ₁ − μ₂) = 0 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=18|S1.18]]). The numerator then reduces to the raw difference (X̄₁ − X̄₂) − (0) ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=19|S1.19]]).

### The finished formula

$$t_{(\bar X_1 - \bar X_2)} = \frac{(\bar X_1 - \bar X_2)}{s_{(\bar X_1 - \bar X_2)}}$$
([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=20|S1.20]])

- t₍X̄₁−X̄₂₎ is the independent samples t statistic.
- (X̄₁ − X̄₂) is the difference between the two sample means.
- s₍X̄₁−X̄₂₎ is the estimate of the standard deviation of the sampling distribution of the sample mean difference.

([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=20|S1.20]])

> [!definition]
> The denominator, s₍X̄₁−X̄₂₎, is the **estimated standard error of the mean difference**: an estimate of the standard deviation of the sampling distribution of the sample mean difference ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=20|S1.20]]).

## The sampling distribution of the mean difference

The denominator estimates the spread of a sampling distribution, so it helps to see that distribution form. Take a population with μ = 100 and σ² = 225, and draw two samples of n = 2 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=4|S2.4]]).

- Draw 1 gives sample means whose difference is (X̄₁ − X̄₂) = (70 − 107) = −37 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=4|S2.4]]).
- Draw 2 gives (X̄₁ − X̄₂) = (108 − 88) = +20 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=5|S2.5]]).

Each draw adds one bar to the sampling distribution of the mean difference.

> [!figure] Histograms: building the sampling distribution of (X̄₁ − X̄₂)
> A population histogram (N = 100000, μ = 100, σ² = 225) sits above two tiny sample histograms of two values each and a sampling-distribution histogram that gains one bar per draw. Draw 1 lands near −37 and draw 2 near +20. ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=4|S2.4]], [[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=5|S2.5]])

Repeating the draw many times, with sample sizes of 2, 20 and 120, shows how sample size matters ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=6|S2.6]]).

> [!figure] Histograms: sampling distribution of the mean difference at three sample sizes
> Three stacked panels on the same x-range (−40 to 40), labelled sample sizes = 2, 20 and 120. All are centered near 0, and the spread narrows as sample size grows: wide for 2, narrower for 20, narrowest for 120. ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=6|S2.6]])

This is why the standard error shrinks with larger samples: the denominator of t is built from s²/n terms.

## Estimating the standard error

### One sample mean

Each sample mean has its own estimated standard error:

$$s_{\bar X_1} = \sqrt{\frac{s_1^2}{n_1}} \qquad s_{\bar X_2} = \sqrt{\frac{s_2^2}{n_2}}$$
Each is an estimate of the standard deviation of the sampling distribution of that sample mean ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=8|S2.8]]).

### First attempt for the difference

Combining the two gives:

$$s_{(\bar X_1 - \bar X_2)} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$$
This is correct only when the sample sizes are equal, n₁ = n₂ ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=9|S2.9]]).

> [!warning] Common confusion
> The formula with s₁² and s₂² separately under each n is valid only for equal sample sizes. For unequal sizes the pooled version below is needed ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=9|S2.9]]).

### The fix: pool the variances

Both samples come from one population with variance σ² ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=11|S2.11]]). So instead of using s₁² and s₂² separately, use one pooled estimate of that population variance, s_p²:

$$s_{(\bar X_1 - \bar X_2)} = \sqrt{\frac{s_p^2}{n_1} + \frac{s_p^2}{n_2}}$$
s_p² is the pooled estimate of the population variance ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=12|S2.12]]).

The pooled variance is computed from each sample's sum of squares and degrees of freedom:

$$s_p^2 = \frac{SS_1 + SS_2}{df_1 + df_2}, \qquad df_1 = (n_1 - 1),\; df_2 = (n_2 - 1)$$
SS₁ and SS₂ are the sums of squares of the two samples, and df₁ and df₂ their degrees of freedom ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=14|S2.14]]). The two formulas together give the full standard error ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=15|S2.15]]).

## Worked example: the blood pressure study

### Step 1: state the hypotheses

H₀: μ₁ = μ₂. H₁: μ₁ ≠ μ₂ ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=5|S3.5]]). Equivalently, H₀: (μ₁ − μ₂) = 0 and H₁: (μ₁ − μ₂) ≠ 0 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=6|S3.6]]).

### Step 2: define the critical regions

Degrees of freedom for the test:

df_total = (n₁ − 1) + (n₂ − 1) = 99 + 99 = 198 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=9|S3.9]])

The t table lists critical values by df, for one tail or two tails combined. A two-tailed test with 0.05 in the two tails combined uses the 0.05 column. The table has no row for df = 198, so the rows near it matter:

| df | One tail 0.25 | 0.10 | 0.05 | 0.025 | 0.01 | 0.005 |
| --- | --- | --- | --- | --- | --- | --- |
| *Two tails combined* | *0.50* | *0.20* | *0.10* | *0.05* | *0.02* | *0.01* |
| 60 | 0.679 | 1.296 | 1.671 | 2.000 | 2.390 | 2.660 |
| 120 | 0.677 | 1.289 | 1.658 | 1.980 | 2.358 | 2.617 |
| ∞ | 0.674 | 1.282 | 1.645 | 1.960 | 2.326 | 2.576 |

([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=9|S3.9]])

The rule: always choose the smaller df; the larger critical t ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=10|S3.10]]). With df = 198, the smaller listed df is 120, so the critical value is 1.980.

> [!figure] Curve: distribution of t if H₀ is true
> A bell-shaped t distribution with 2.5% shaded in each tail. The cutoffs are t_critical = −1.98 and t_critical = +1.98, and the central region holds the high-probability values of t if H₀ is true. ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=11|S3.11]])

### Step 3: collect data and compute the test statistic

Data ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=13|S3.13]]):

| | Treatment (Sample 1) | Placebo (Sample 2) |
| --- | --- | --- |
| Mean | X̄₁ = 122 mmHg | X̄₂ = 127 mmHg |
| s² | s₁² = 11 mmHg | s₂² = 12 mmHg |
| SS | SS₁ = 1089 | SS₂ = 1188 |
| n | n₁ = 100 | n₂ = 100 |

The procedure has three parts ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=15|S3.15]]):

```mermaid
flowchart TD
    A["1. Compute estimated standard error"] --> A1["a. Compute SS for each sample"]
    A1 --> A2["b. Compute pooled variance"]
    A2 --> A3["c. Compute estimated standard error"]
    A3 --> B["2. Compute raw effect (X̄1 – X̄2)"]
    B --> C["3. Compute test statistic"]
```

([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=15|S3.15]])

**1a. Sum of squares.** SS is computed from deviations: for a population SS = Σ(Xᵢ − μ) squared and σ² = SS/N; for a sample SS = Σ(Xᵢ − X̄) squared and s² = SS/(n − 1) ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=18|S3.18]]). Here the SS values are given: SS₁ = 1089 and SS₂ = 1188 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=13|S3.13]]).

**1b. Pooled variance.** df₁ = 100 − 1 = 99 and df₂ = 100 − 1 = 99:

$$s_p^2 = \frac{SS_1 + SS_2}{df_1 + df_2} = \frac{2277}{198} = 11.5$$
([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=19|S3.19]])

**1c. Estimated standard error.** With s_p² = 11.5, n₁ = 100 and n₂ = 100:

$$s_{(\bar X_1 - \bar X_2)} = \sqrt{\frac{s_p^2}{n_1} + \frac{s_p^2}{n_2}} = \sqrt{0.23} = 0.480$$
([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=21|S3.21]])

**2. Raw effect.** X̄₁ − X̄₂ = 122 − 127 = −5 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=23|S3.23]]).

**3. Test statistic.**

$$t_{(\bar X_1 - \bar X_2)} = \frac{(\bar X_1 - \bar X_2)}{s_{(\bar X_1 - \bar X_2)}} = \frac{-5}{0.480} = -10.42$$
([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=25|S3.25]])

### Step 4: make the decision

If the absolute value of the test statistic is greater than the absolute value of the critical value, reject H₀. If it is smaller, fail to reject H₀ ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=27|S3.27]]).

```mermaid
flowchart TD
    T["t = (X̄1 − X̄2) / s(X̄1−X̄2)"] --> R["|t| > |t critical|"]
    T --> F["|t| < |t critical|"]
    R --> RR["Reject H0"]
    F --> FF["Fail to Reject H0"]
```

([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=27|S3.27]])

In the example, |−10.42| = 10.42 > 1.980, so the null hypothesis is rejected ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=28|S3.28]]).

> [!example] Worked example
> Treatment mean 122 vs. placebo mean 127 gives a raw effect of −5. Dividing by the standard error 0.480 gives t = −10.42. The critical value for df = 198 (read at df = 120) is ±1.980. Since 10.42 > 1.980, reject H₀ ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=28|S3.28]]).

## Know for the exam

- [ ] State the four steps of hypothesis testing for an independent samples test: state H₀ and H₁; determine the criteria for rejecting H₀; obtain a random sample, randomly assign n₁ to group 1 and n₂ to group 2, and compute the test statistic; make the decision ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=4|S3.4]]).
- [ ] Write H₀ and H₁ as μ₁ = μ₂ vs. μ₁ ≠ μ₂, and as (μ₁ − μ₂) = 0 vs. (μ₁ − μ₂) ≠ 0 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=6|S3.6]]).
- [ ] Explain why the numerator is (X̄₁ − X̄₂) under H₀: the hypothesized population difference (μ₁ − μ₂) is 0 ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=19|S1.19]]).
- [ ] Write the independent samples t statistic and say what the denominator estimates ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 1.pdf#page=20|S1.20]]).
- [ ] Explain why the s₁²/n₁ + s₂²/n₂ form works only when n₁ = n₂, and use the pooled variance otherwise ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=9|S2.9]]).
- [ ] Compute s_p² = (SS₁ + SS₂)/(df₁ + df₂) and the standard error from it ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 2.pdf#page=15|S2.15]]).
- [ ] Compute df_total = (n₁ − 1) + (n₂ − 1) and look up the critical t, choosing the smaller df when the exact df is not listed ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=10|S3.10]]).
- [ ] Carry the blood pressure example through to the decision: s_p² = 11.5, standard error 0.480, t = −10.42, reject H₀ ([[COGS 14B Lecture 11 Slides - Independent t-Test Part 3.pdf#page=28|S3.28]]).
