# COGS 14B Lecture 12: Dependent t-Test

## What this lecture is about

The dependent-samples (repeated-measures) t-test compares two scores that come from the same people, or from matched pairs of people. The dependent-samples test has the same form as the single-sample test, with the mean difference D in place of the raw scores ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27|S27]]). The Swearing Study ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=5|S5]]) is the running example.

## Two designs, one test

In a **repeated-measures (within-subject) design**, the dependent variable is measured two or more times for each individual in a single sample, so the same group is used in every treatment condition ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=2|S2]]).

In a **matched-pair design**, each individual in one sample is matched with an individual in the other sample. The two are equivalent, or nearly so, on the variable the researcher wants to control ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=3|S3]]). Statistically, a matched-pair design is treated the same as a repeated-measures design ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=3|S3]]).

> [!definition] Dependent (repeated-measures) design
> Two scores are obtained for each individual. ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=5|S5]])

## The running example: the Swearing Study

- Independent variable: swearing or neutral words while holding a hand in cold water ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=5|S5]]).
- Dependent variable: pain reported on a 1-10 scale ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=5|S5]]).
- Design: repeated measures, so two scores are obtained for each individual ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=5|S5]]).

The data for the nine participants, with D as the difference for each person ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=6|S6]]). Every D equals the Swearing score minus the Neutral Word score:

| Participant | Neutral Word | Swearing | D |
| --- | --- | --- | --- |
| A | 9 | 7 | -2 |
| B | 8 | 7 | -1 |
| C | 7 | 3 | -4 |
| D | 7 | 8 | 1 |
| E | 8 | 6 | -2 |
| F | 9 | 4 | -5 |
| G | 7 | 6 | -1 |
| H | 7 | 7 | 0 |
| I | 8 | 4 | -4 |

Everything after this point uses the D column only, and the dependent row of the formula table has the single-sample form with D. ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27|S27]])

## The general form of a t statistic

Every t test has the same shape ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=7|S7]]):

$$t = \frac{\text{sample statistic} - \text{population parameter}}{\text{estimated standard error of statistic}}$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=7|S7]])

The population parameter is the value expected if H0 is true, that is, if there is no effect ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=7|S7]]). The table below places the dependent-samples test next to the other two tests ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27|S27]]):

| Test | Sample statistic | Population parameter | Estimated standard error | Sample variance |
| --- | --- | --- | --- | --- |
| Single sample t-test | $\bar{X}$ | $\mu$ | $\sqrt{\frac{s^2}{n}}$ | $s^2 = \frac{SS}{df}$  ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27\|S27]]) |
| Independent samples t-test | $(\bar{X}_1 - \bar{X}_2)$ | $(\mu_1 - \mu_2)$ | $\sqrt{\frac{s_p^2}{n_1}+\frac{s_p^2}{n_2}}$ | $s_p^2 = \frac{SS_1+SS_2}{df_1+df_2}$  ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27\|S27]]) |
| Dependent samples t-test | $\bar{X}_D$ | $\mu_D$ | $\sqrt{\frac{s_D^2}{n}}$ | $s_D^2 = \frac{SS_D}{df}$  ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27\|S27]]) |

([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=27|S27]]) The dependent row has the single-sample form, with D in place of the raw scores.

## The four steps

1. State H0 and H1.
2. Determine the criteria for rejecting the null hypothesis ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=12|S12]]).
3. Obtain a random sample of size n from the population and treat them once (or more) in each condition ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=12|S12]]).
4. Make a decision. If the test statistic is more extreme than the critical values, reject H0; otherwise, fail to reject H0 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=12|S12]]).

([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=12|S12]])

### Step 1: State the hypotheses

$$H_0: \mu_D = 0$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=8|S8]])
$$H_1: \mu_D \neq 0$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=8|S8]])

([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=8|S8]]) H0 is $\mu_D = 0$ and H1 is $\mu_D \neq 0$.

### The test statistic and its parts

$$t_{\bar{X}_D} = \frac{\bar{X}_D}{s_{\bar{X}_D}}$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=10|S10]])

([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=10|S10]]) $\bar{X}_D$ is the mean of the difference scores D and $s_{\bar{X}_D}$ is the estimated standard error. In the general form the numerator is the sample statistic minus the population parameter, which is the value expected if H0 is true ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=7|S7]]).

The standard error, the variance and the degrees of freedom are ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=11|S11]]):

$$s_{\bar{X}_D} = \sqrt{\frac{s_D^2}{n}}$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=11|S11]])
$$s_D^2 = \frac{SS_D}{df}$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=11|S11]])
$$df = (n-1)$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=11|S11]])

Here $s_D^2$ is the variance of the difference scores, $SS_D$ is their sum of squared deviations, $n$ is the sample size, and $df$ is the degrees of freedom. The example uses df = (n-1) = 9 - 1 = 8 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=16|S16]]). ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=11|S11]])

> [!warning] Common confusion
> There are nine participants with two scores each ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=5|S5]], [[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=6|S6]]), and df = 9 - 1 = 8 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=16|S16]]).

### Step 2: Define the critical regions

Look up the critical t in the t table using df and the two-tailed proportion ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=17|S17]]). With df = 9 - 1 = 8 and 0.05 in two tails combined (0.025 in one tail), the table gives 2.306 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=18|S18]]).

| df | One tail 0.05 | One tail 0.025 | One tail 0.01 |
| --- | --- | --- | --- |
| 8 | 1.860 | 2.306 | 2.896 |

The row for df = 8 and the 0.025 / 0.05 column are the two boxes highlighted ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=18|S18]]).

> [!figure] Curve: t distribution with two critical regions
> A bell-shaped t distribution labeled "High Probability Values of t if H0 is True", with 2.5% shaded in each tail, cut off at tcritical = -2.306 and tcritical = +2.306. ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=19|S19]])

So the rule is: reject H0 if t falls beyond -2.306 or +2.306 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=19|S19]]).

### Step 3: Collect data and compute the test statistic

Find the mean of D, deviations from it, squared deviations, and their sum ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=14|S14]], [[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=15|S15]]):

| Participant | Neutral Word | Swearing | D | Deviation | Squared Deviation |
| --- | --- | --- | --- | --- | --- |
| A | 9 | 7 | -2 | 0 | 0 |
| B | 8 | 7 | -1 | 1 | 1 |
| C | 7 | 3 | -4 | -2 | 4 |
| D | 7 | 8 | 1 | 3 | 9 |
| E | 8 | 6 | -2 | 0 | 0 |
| F | 9 | 4 | -5 | -3 | 9 |
| G | 7 | 6 | -1 | 1 | 1 |
| H | 7 | 7 | 0 | 2 | 4 |
| I | 8 | 4 | -4 | -2 | 4 |

mean of D = -2 and SS = 32 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=15|S15]]).

> [!example] Worked example
> 1. Mean of D: $\bar{X}_D = -2$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=15|S15]]).
> 2. Variance of D: $s_D^2 = \frac{SS_D}{df} = \frac{32}{8} = 4$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=15|S15]], [[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=16|S16]]) with the formula from ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=22|S22]]).
> 3. Standard error: $s_{\bar{X}_D} = \sqrt{\frac{s_D^2}{n}} = \sqrt{\frac{4}{9}}$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=16|S16]], [[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=22|S22]]).
> 4. t statistic: $t_{\bar{X}_D} = \frac{-2}{\sqrt{4/9}} = -3.0$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=26|S26]]).

### Step 4: Make the decision

The rule is to compare absolute values ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=25|S25]]):

$$|t_{\bar{X}_D}| > |t_{critical}| \Rightarrow \text{Reject } H_0$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=25|S25]])
$$|t_{\bar{X}_D}| < |t_{critical}| \Rightarrow \text{Fail to Reject } H_0$$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=25|S25]])

```mermaid
flowchart TD
    A["t = X̄_D / s_X̄_D"] --> B["|t| > |t critical|"]
    A --> C["|t| < |t critical|"]
    B --> D["Reject H0"]
    C --> E["Fail to Reject H0"]
```

([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=25|S25]])

For the Swearing Study, $t_{observed} = -3.00$ falls in the shaded rejection region below -2.306 ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=24|S24]]), and 3 > 2.306, so the decision is to reject the null hypothesis ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=26|S26]]).

> [!warning] Common confusion
> The decision compares |t| with |tcritical|, so 3 beats 2.306. ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=26|S26]])

## Know for the exam

- [ ] Distinguish a repeated-measures design from a matched-pair design, and explain why both are analyzed the same way ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=2|S2]], [[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=3|S3]]).
- [ ] State H0: $\mu_D = 0$ and H1: $\mu_D \neq 0$ ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=8|S8]]).
- [ ] Compute D for each pair, then the mean of D, SS, $s_D^2$, the standard error and t ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=11|S11]], [[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=15|S15]]).
- [ ] Find df = n - 1 and look up the critical t in the t table ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=18|S18]]).
- [ ] State the decision rule and reach a conclusion: reject H0 when |t| > |tcritical| ([[COGS 14B Lecture 12 Slides - Dependent t-Test.pdf#page=25|S25]]).
