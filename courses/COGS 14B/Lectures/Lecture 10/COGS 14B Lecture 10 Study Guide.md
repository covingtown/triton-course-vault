# COGS 14B Lecture 10: Hypothesis Testing using t

## What this lecture is about

The z-test needs the population standard deviation σ, and in real studies you almost never know it ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=3|S2.3]]). The fix is to estimate σ from the sample and build the **t statistic**. Because an estimate is noisy, t has more extreme values than z, especially for small samples, so its critical values are larger and depend on the **degrees of freedom**. The sections below build t step by step, shows where the t table comes from, runs the four-step hypothesis test with t on the Facebook study, and ends with p-values and the error table.

## When the z-test stops working

The z-test is a one-sample test. It requires the population mean before treatment (μ) and the population standard deviation σ ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=3|S2.3]]). In the Facebook study the null mean is known, μ = 15 hours, but σ is unknown ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=2|S1.2]]).

```mermaid
flowchart TD
    P0["Population: All Individuals in the USA using Facebook, μ = 15 hours, σ = ? hours"]
    T0["Sample: Time on Facebook during sixth month for each person. Sample Statistics X = 16, s = 5.1"]
    P1["Population: All Individuals in the USA using Facebook, μ = ? hours, σ = ? hours"]
    T1["Sample: Time on Facebook during sixth month for each person"]
    P0 -->|"Random Sample n = 100"| M0[ ]
    M0 -->|"Treatment $"| T0
    P0 -.->|"Treatment $"| P1
    P1 -.->|"Random Sample n = 100"| T1
```

([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=2|S1.2]])

The sample is treated and measured; the treated population is only hypothetical, so the question is whether the sample looks like it came from a population with the null mean. The same picture, with the variance unknown and the sample giving $\bar{X}$ and $s^2$, is the setup for every t-test below ([[COGS 14B Lecture 10 Slides - Master t-Distribution Deck.pdf#page=262|S6.262]]).

## Estimating σ from the sample

Parameters describe the population (μ, σ) and are unknown; statistics (X̄, s) are computed from the sample and serve as estimates ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=7|S2.7]]). The sample standard deviation is corrected for the purpose of estimation, to correct for underestimation ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=8|S2.8]]). The correction is dividing by n − 1 instead of N.

| | Population | Sample |
| --- | --- | --- |
| Sum of squares | $SS = \Sigma(X_i - \mu)^2$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=9\|S2.9]] | $SS = \Sigma(X_i - \bar{X})^2$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=9\|S2.9]] |
| Standard deviation | $\sigma = \sqrt{\frac{SS}{N}}$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=9\|S2.9]] | $s = \sqrt{\frac{SS}{n-1}}$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=9\|S2.9]] |
| Variance | $\sigma^2 = \frac{SS}{N}$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=11\|S2.11]] | $s^2 = \frac{SS}{n-1}$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=11\|S2.11]] |

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=9|S2.9]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=11|S2.11]])

In these formulas $X_i$ is an individual score, μ the population mean, $\bar{X}$ the sample mean, N the population size, n the sample size, σ and σ² the population standard deviation and variance, s and s² the sample standard deviation and variance. The standard deviation is the square root of the variance ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=9|S2.9]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=10|S2.10]]).

The sample variance is not identical to the population variance in any one sample, but it is an unbiased estimator of it ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=14|S2.14]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=15|S2.15]]).

### Standard error: true versus estimated

With σ known you get the **true standard error**; with only s you get the **estimated standard error** ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=16|S2.16]]).

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}} = \sqrt{\frac{\sigma^2}{n}} \qquad\qquad s_{\bar{X}} = \frac{s}{\sqrt{n}} = \sqrt{\frac{s^2}{n}}$$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=17|S2.17]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=18|S2.18]]

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=17|S2.17]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=18|S2.18]])

$\sigma_{\bar{X}}$ is the true standard error, $s_{\bar{X}}$ the estimated standard error. ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=16|S2.16]])

> [!warning] Common confusion
> Both z and t use the sample mean $\bar{X}$ in the numerator. The difference is in the denominator: t uses the sample variance in place of the population variance. The standard error is still divided by $\sqrt{n}$, not by n − 1; the n − 1 lives inside s ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=18|S2.18]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=19|S2.19]]).

## From z to t

$$z_{\bar{X}} = \frac{\bar{X} - \mu}{\sigma_{\bar{X}}} \qquad\qquad t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}}, \quad s_{\bar{X}} = \sqrt{\frac{s^2}{n}}$$ [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=7|S1.7]], [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=12|S1.12]]

([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=7|S1.7]], [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=12|S1.12]])

$\bar{X}$ is the sample mean, μ the mean under the null hypothesis, $\sigma_{\bar{X}}$ the true standard error, $s_{\bar{X}}$ the estimated standard error, $s^2$ the sample variance, n the sample size ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=7|S1.7]], [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=12|S1.12]], [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=13|S1.13]]).

The t-test keeps everything from the z-test and swaps the true standard error for the estimated one. In the diagram of what stands in for what, s stands in for σ ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=2|S5.2]]).

```mermaid
flowchart BT
    s["s"] --> sigma["σ"]
    xu["X̄ untreated"] --> mu["μ null"]
    xt["X̄ treated"] --> mu
```

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 1.pdf#page=4|S2.4]])

### Worked example: the same sample as z and as t

A sample of n = 2 has mean $\bar{X}$ = 89, drawn from a population with μ = 100 and σ² = 225 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=4|S3.4]]).

> [!example] Worked example
> **With z (σ² known).** $z_{\bar{X}} = \frac{89 - 100}{\sqrt{225/2}} = \frac{-11}{10.61} = -1.04$ ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=4|S3.4]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=5|S3.5]]).
>
> **With t (σ² unknown).** The two scores are 87 and 91, so $\bar{X}$ = 89 and
> $SS = (87 - 89)^2 + (91 - 89)^2 = (-2)^2 + (2)^2 = 8$ ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=8|S3.8]]).
> Then $s^2 = \frac{SS}{n-1} = \frac{8}{2-1} = 8$ ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=9|S3.9]]).
> Then $t_{\bar{X}} = \frac{89 - 100}{\sqrt{8/2}} = \frac{89 - 100}{\sqrt{4}} = \frac{-11}{2} = -5.5$ ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=10|S3.10]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=11|S3.11]]).

The same sample is unremarkable as a z (−1.04, well inside ±1.96) and extreme as a t (−5.5). A sample of two produced a wildly small s² of 8 against a true σ² of 225. With an estimate of σ² the test statistic is more variable ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=18|S5.18]]).

## Why t has more extreme values than z

With z, the critical values for a two-tailed test at 2.5% in each tail are −1.96 and +1.96 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=12|S3.12]]). The chance of an extreme z does not depend on sample size: larger samples shrink the spread of sample means ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=16|S3.16]]), but z rescales by the standard error, so the same ±1.96 cutoffs apply at every n ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4|S4.4]]).

| n | $\sigma_{\bar{X}}$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=16\|S3.16]] |
| --- | --- |
| 2 | 10.61 |
| 4 | 7.5 |
| 20 | 3.35 |
| 60 | 1.94 |
| 120 | 1.37 |

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=16|S3.16]])

> [!figure] Histograms: sampling distribution of the sample mean at five sample sizes
> A normal population (μ = 100, σ = 15) and the sampling distributions of $\bar{X}$ for n = 2, 4, 20, 60 and 120. The distributions get narrower as n grows; the printed standard errors are in the table above. ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=16|S3.16]])

For t this is no longer true. Simulating 5000 samples of each size and counting how often $\lvert t_{\bar{X}}\rvert$ exceeds 1.96 gives ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4|S4.4]]):

| Sample size | Proportion beyond ±1.96 |
| --- | --- |
| n = 2, t | $p(\lvert t_{\bar{X}}\rvert > 1.96) = 0.3004$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4\|S4.4]] |
| n = 4, t | $p(\lvert t_{\bar{X}}\rvert > 1.96) = 0.1448$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4\|S4.4]] |
| n = 10, t | $p(\lvert t_{\bar{X}}\rvert > 1.96) = 0.0816$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4\|S4.4]] |
| n = 60, t | $p(\lvert t_{\bar{X}}\rvert > 1.96) = 0.0548$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4\|S4.4]] |
| z, any n | $p(\lvert z_{\bar{X}}\rvert > 1.96) = 0.05$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4\|S4.4]] |

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4|S4.4]]; each simulation uses 5000 samples, [[COGS 14B Lecture 10 Slides - Master t-Distribution Deck.pdf#page=74|S6.74]])

> [!figure] Histograms: sampling distribution of t at four sample sizes, with z beneath
> Five stacked histograms of $t_{\bar{X}}$ for n = 2, 4, 10 and 60, then $z_{\bar{X}}$. The n = 2 histogram has long, heavy tails out to ±8; the tails thin out as n grows, and n = 60 looks like the z histogram. ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4|S4.4]])

So if you used ±1.96 with t at n = 2, the proportion beyond ±1.96 would be 30% rather than 5% ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4|S4.4]]). The cure is bigger critical values for small n. The summary of the distribution of t ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=10|S4.10]]):

- With small sample sizes, the distribution of t has more extreme values than the distribution of z.
- As n increases, the distribution of t looks more like the distribution of z.
- When sample size approaches ∞, the distribution of t is identical to the distribution of z (asymptotically unit-normal).

## Degrees of freedom

The number of degrees of freedom for a statistic is the number of statistically independent values going into the final calculation ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=14|S4.14]]). For s², it measures how much information s² contains about σ² ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=15|S4.15]]).

Why n − 1? Once you measure deviations from the sample mean, they must add up to zero ($\sum deviation_i = 0$, [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=19|S4.19]]), so the last score is forced.

1. **Deviations from a known μ = 65″.** With n = 2 and scores $X_1$ = 62″ and $X_2$ = 67″, the deviations are −3″ and 2″, and both are free to vary, so df = 2 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=16|S4.16]]).
2. **Deviations from the sample mean, n = 2.** If $\bar{X}$ = 65″ and $X_2$ = 68″ (deviation 3″), then $X_1$ must be 62″ (deviation −3″). One value is forced, so df = 1 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=17|S4.17]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=18|S4.18]]).
3. **Deviations from the sample mean, n = 3.** If $\bar{X}$ = 66″, $X_2$ = 68″ and $X_3$ = 68″ (deviations 2″ each), then $X_1$ must be 62″ (deviation −4″). df = 2 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=19|S4.19]]).

The pattern is $df = (n - 1)$ for $s^2$, and so the variance can be written with df in the denominator ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=20|S4.20]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=22|S4.22]]):

$$s^2 = \frac{SS}{df}, \qquad SS = \Sigma(X_i - \bar{X})^2$$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=22|S4.22]]

$$df \text{ for } s_{\bar{X}} = (n - 1), \qquad df \text{ for } s^2 = (n - 1), \qquad df \text{ for } t_{\bar{X}} = (n - 1)$$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=23|S4.23]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=24|S4.24]]

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=23|S4.23]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=24|S4.24]])

## The t distribution

The formula for Student's t-distribution has ν ("nu") as the degrees of freedom ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=13|S4.13]]):

$$\frac{\Gamma\left(\frac{\nu+1}{2}\right)}{\sqrt{\nu\pi} \times \Gamma\left(\frac{\nu}{2}\right)} \times \left(1 + \frac{\chi^2}{\nu}\right)^{-\left(\frac{\nu+1}{2}\right)}$$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=13|S4.13]]

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=13|S4.13]])

ν is the degrees of freedom. You do not compute with this formula; you use the table. Small df gives heavier tails and large df approaches the z distribution ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=10|S4.10]]).

## Using the t table

The t table lists critical values by df (rows) and by the proportion in one tail or in two tails combined (columns). The two-tailed 0.05 column is the one used for the examples below.

| df | One tail 0.25 / Two tails 0.50 | 0.10 / 0.20 | 0.05 / 0.10 | 0.025 / 0.05 | 0.01 / 0.02 | 0.005 / 0.01 |
| --- | --- | --- | --- | --- | --- | --- |
| 19 | 0.688 | 1.328 | 1.729 | 2.093 | 2.539 | 2.861 |
| 20 | 0.687 | 1.325 | 1.725 | 2.086 | 2.528 | 2.845 |
| 21 | 0.686 | 1.323 | 1.721 | 2.080 | 2.518 | 2.831 |
| 22 | 0.686 | 1.321 | 1.717 | 2.074 | 2.508 | 2.819 |
| 23 | 0.685 | 1.319 | 1.714 | 2.069 | 2.500 | 2.807 |
| 24 | 0.685 | 1.318 | 1.711 | 2.064 | 2.492 | 2.797 |
| 25 | 0.684 | 1.316 | 1.708 | 2.060 | 2.485 | 2.787 |
| 26 | 0.684 | 1.315 | 1.706 | 2.056 | 2.479 | 2.779 |
| 27 | 0.684 | 1.314 | 1.703 | 2.052 | 2.473 | 2.771 |
| 28 | 0.683 | 1.313 | 1.701 | 2.048 | 2.467 | 2.763 |
| 29 | 0.683 | 1.311 | 1.699 | 2.045 | 2.462 | 2.756 |
| 30 | 0.683 | 1.310 | 1.697 | 2.042 | 2.457 | 2.750 |
| 40 | 0.681 | 1.303 | 1.684 | 2.021 | 2.423 | 2.704 |
| 60 | 0.679 | 1.296 | 1.671 | 2.000 | 2.390 | 2.660 |
| 120 | 0.677 | 1.289 | 1.658 | 1.980 | 2.358 | 2.617 |
| ∞ | 0.674 | 1.282 | 1.645 | 1.960 | 2.326 | 2.576 |

The column headings pair the Proportion in One Tail values 0.25, 0.10, 0.05, 0.025, 0.01, 0.005 with the Proportion in Two Tails Combined values 0.50, 0.20, 0.10, 0.05, 0.02, 0.01 ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=8|S1.8]]). The bottom row (∞) is the z critical value, 1.960.

Reading the table for df = (n − 1) = (100 − 1) = 99: the table has no row for 99, so go to the nearest row below it, 60, and read 2.000 in the two-tailed 0.05 column ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=8|S1.8]]).

> [!warning] Common confusion
> When your df is not in the table, **always choose the smaller df; the larger critical t** ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=8|S1.8]]). With df = 29 (n = 30) you read the row for 29 directly and get 2.045 ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=22|S1.22]]). With df = 59 you use the row for 40, and get 2.021 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=12|S5.12]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15|S5.15]]).

Putting the simulation and the table together, the cutoff that leaves 5% in the two tails is:

| n ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4\|S4.4]]) | df | Cutoff for $p(\lvert t_{\bar{X}}\rvert > \text{cutoff}) = 0.05$ [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15\|S5.15]] |
| --- | --- | --- |
| 2 | 1 | 12.7 [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15\|S5.15]] |
| 4 | 3 | 3.182 [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15\|S5.15]] |
| 10 | 9 | 2.262 [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15\|S5.15]] |
| 60 | 59 | 2.021 [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15\|S5.15]] |
| z, any n | | 1.96 [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15\|S5.15]] |

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=15|S5.15]])

The cutoffs shrink toward 1.96 as df grows. So the boundaries of the critical region for a two-tailed t-test at α = 0.05 are never less extreme than ±1.96 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=18|S5.18]]). Likewise, if α = .05 and df = 8 gives t = ±2.306, raising df to 20 would move the critical values closer to zero ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=19|S5.19]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=18|S5.18]]).

## The four steps of a t hypothesis test

The steps are the same as for z; only the test statistic and the critical values change ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=4|S1.4]]).

1. State H0 and H1.
2. Determine the criteria for rejecting the null hypothesis.
3. Obtain a random sample of size n from the population and compute the test statistic.
4. Make a decision: if the value of the test statistic is more extreme than the critical values of the test statistic, reject H0; otherwise, fail to reject H0.

### Worked example: the Facebook study

The independent variable is money given to participants, and the dependent variable is hours on Facebook per week. Known if H0 is true: μ_treatment = 15. Data: $\bar{X}$ = 16, s = 5.1, s² = 26.01, n = 100, df = (n − 1) = (100 − 1) = 99 ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=3|S1.3]]).

> [!example] Worked example
> **Step 1.** H0: μ_treatment = 15. H1: μ_treatment ≠ 15 ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=5|S1.5]]).
>
> **Step 2.** Critical regions of t. With df = 99, use the table row for 60 and the two-tailed 0.05 column: $t_{critical}$ = −2.00 and +2.00, with 2.5% in each tail ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=8|S1.8]], [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=9|S1.9]]).
>
> **Step 3.** Estimated standard error: $s_{\bar{X}} = \sqrt{\frac{s^2}{n}} = \sqrt{\frac{26.01}{100}} = 0.51$ ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=13|S1.13]]). Then $t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}} = \frac{16 - 15}{0.51} = 1.961$ ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=15|S1.15]]).
>
> **Step 4.** 1.961 < 2.00, so the statistic is not in the critical region: **fail to reject H0** (retain H0) ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=18|S1.18]]).

> [!figure] Curve: distribution of the t statistic with the two critical regions
> A bell curve centered at 0, labelled "High Probability Values of t if H0 is True". The shaded tails, 2.5% each, begin at $t_{critical}$ = −2.00 and $t_{critical}$ = +2.00. ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=9|S1.9]])

### What changed from the z version

With the known σ, the same study gave z = 2.0 and rejected the null ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=4|S7.4]]), with σ of the sample mean equal to 0.5 ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=6|S7.6]]). With t the decision flips to fail to reject. Three things changed ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=19|S1.19]]):

- The critical values are more extreme (because more extreme t values are expected by chance).
- The estimate of σ² was larger than the true σ² (this won't always be the case).
- Consequence: the test was less powerful by not knowing σ².

The decision rule for t is the z rule with t in its place: $|t_{\bar{X}}| > |t_{critical}|$ gives reject H0 and $|t_{\bar{X}}| < |t_{critical}|$ gives fail to reject H0 ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=17|S1.17]]).

### The single-sample t-test, in one place

$$t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}}, \qquad s_{\bar{X}} = \sqrt{\frac{s^2}{n}}, \qquad df \text{ for } t_{\bar{X}} = (n - 1)$$ [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=20|S1.20]]

([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=20|S1.20]])

The symbols are as defined above.

## P-values

A p-value describes how extreme a score is in a distribution: it is the proportion of a distribution more extreme than a given score. A one-tailed p-value is the proportion more extreme in one tail; a two-tailed p-value is the proportion more extreme in both tails ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=2|S7.2]]).

For a hypothesis test, the p-value is the probability of obtaining a random sample with the observed effect, or an effect more extreme, if the null hypothesis is true ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=3|S7.3]]).

> [!warning] Common confusion
> The p-value is **NOT the probability that H0 is true** ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=9|S7.9]]).

### Reporting results

Two ways to convey the Facebook result (z version):

- With the cutoff: "Money was found to statistically significantly increase time spent on Facebook, z = 2.0, p < 0.05" ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=4|S7.4]]).
- With the exact two-tailed p-value: "…z = 2.0, p = 0.046" ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=5|S7.5]]).

Where 0.046 comes from: the sample means have μ = 15 and σ = 0.5, so $\bar{X}_{observed}$ = 16 gives $z_{\bar{X}}$ = +2 and $\bar{X}_{observed}$ = 14 gives $z_{\bar{X}}$ = −2. The proportion of the distribution beyond each is 0.023, and adding both tails gives 0.046 ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=8|S7.8]], [[COGS 14B Lecture 10 Slides - P-values.pdf#page=5|S7.5]]).

> [!figure] Curve: distribution of sample means with the p-value shaded
> A bell curve of sample means centered at 15 ($\sigma_{\bar{X}}$ = 0.5). Both tails beyond $\bar{X}_{observed}$ = 14 ($z_{\bar{X}}$ = −2) and $\bar{X}_{observed}$ = 16 ($z_{\bar{X}}$ = +2) are shaded, each labelled 0.023. ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=8|S7.8]])

## Decisions and errors

| | There is No Effect (H0 is True) | There is an Effect (H1 is True) |
| --- | --- | --- |
| **Retain H0** | CORRECT | TYPE II ERROR, p = β |
| **Reject H0** | TYPE I ERROR, p = α | POWER, p = 1 − β |

([[COGS 14B Lecture 10 Slides - P-values.pdf#page=10|S7.10]])

Retaining H0 when H0 is true and rejecting H0 when H1 is true are the correct outcomes; the other two cells are errors. A Type I error has probability α ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=10|S7.10]]); with n = 2, using ±1.96 on t gives 0.3004 beyond the cutoff instead of 0.05 ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=4|S4.4]]).

## Summary: distribution of t

- When σ is unknown, you must use t rather than z.
- s² is only an estimate of σ². The degrees of freedom index the information in s², df = (n − 1). With an estimate of σ² you can only calculate the estimated standard error.
- Critical values of t are more extreme than z. The test statistic values are more variable when using an estimate of σ². The variability of t approaches z as n increases, so the critical values of t approach those of z as n increases.

([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=18|S5.18]])

## Know for the exam

- [ ] Say when to use t instead of z: σ unknown ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=18|S5.18]]).
- [ ] Compute the sample variance $s^2 = \frac{SS}{n-1}$, the estimated standard error $s_{\bar{X}} = \sqrt{s^2/n}$, and $t_{\bar{X}} = \frac{\bar{X}-\mu}{s_{\bar{X}}}$ from raw scores ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=8|S3.8]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=9|S3.9]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 2.pdf#page=10|S3.10]]).
- [ ] Find df = (n − 1) and explain it: the number of statistically independent values, with deviations from the sample mean summing to zero ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=14|S4.14]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=19|S4.19]]).
- [ ] Read the t table, choosing the smaller df and the larger critical t when your df is missing ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=8|S1.8]]).
- [ ] Explain why t critical values are more extreme than z and approach z as n grows ([[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 3.pdf#page=10|S4.10]], [[COGS 14B Lecture 10 Slides - Intro to t-Statistic Part 4.pdf#page=18|S5.18]]).
- [ ] Run the four steps of a t-test and state the decision ([[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=4|S1.4]], [[COGS 14B Lecture 10 Slides - Hypothesis Testing using t.pdf#page=18|S1.18]]).
- [ ] Define a p-value (one-tailed and two-tailed) and say what it is not ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=3|S7.3]], [[COGS 14B Lecture 10 Slides - P-values.pdf#page=9|S7.9]]).
- [ ] Fill in the Type I error, Type II error and power table ([[COGS 14B Lecture 10 Slides - P-values.pdf#page=10|S7.10]]).
- [ ] **(exam scope)** Midterm #2 was announced for one week after this class. The exam allows 2 double-sided sheets of notes, a z-table and t-table are provided, and you should bring a calculator ([[COGS 14B Lecture 10 Slides - Master t-Distribution Deck.pdf#page=188|S6.188]]).
