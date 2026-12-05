# COGS 14B Lecture 09: Hypothesis Testing Framework

## What this lecture is about

A hypothesis test always ends in one of two decisions, retain H0 or reject H0, and the truth behind it is either "no effect" or "an effect." That gives four outcomes, two of them errors, and the probabilities of those outcomes (α, β and power) are what the whole lecture is built around ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=44|S44]]). You learn what controls power, how to report an effect's size and a p-value, and what changes when σ is unknown and you must switch from the z statistic to the t statistic ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=212|S212]]). The t statistic needs its own critical values because the sample variance is only an estimate of the population variance, and degrees of freedom measure how good that estimate is ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=330|S330]]).

## The setup: two truths, one decision

The running example asks whether giving people money changes the time they spend on Facebook. The untreated population of Facebook users has μ = 15 hours and σ = 5 hours. A random sample of n = 100 receives the treatment, and each person's Facebook time in the sixth month is recorded. If money changes behaviour, the treated people come from a hypothetical population whose μ is unknown (shown as "? hours") but whose σ is still 5 hours ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=4|S4]]).

```mermaid
flowchart TD
    P1["Population: all individuals in the USA using Facebook<br/>μ = 15 hours, σ = 5 hours"] -->|"Random Sample, n = 100"| S0["Random sample (n = 100)"]
    S0 -->|"Treatment $"| S1["Sample: time on Facebook during sixth month for each person"]
    P1 -.->|"Treatment $"| P2["Hypothetical population: all individuals in the USA using Facebook<br/>μ = ? hours, σ = 5 hours"]
    P2 -->|"Random Sample, n = 100"| S2["Sample: time on Facebook during sixth month for each person"]
```
Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=4|S4]]. The right-hand population and sample are marked *Hypothetical*, and the treatment is drawn both as an arrow from the untreated population to the hypothetical one and as a step between the left random sample and the left sample.

There are two possible truths: there is no effect (H0 is true) or there is an effect (H1 is true) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=3|S3]]). The statistical hypotheses for a treatment study are

- Null hypothesis (H0): $\mu_{treatment} = \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=51|S51]])
- Alternative hypothesis (H1): $\mu_{treatment} \neq \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=51|S51]])

Here μ_treatment and μ_without treatment are the population means with and without the treatment ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=51|S51]]).

The test itself works on the distribution of sample means, drawn in z units. If H0 is true, most samples land in the middle, and only 2.5% fall in each tail beyond $z_{critical} = -1.96$ and $z_{critical} = +1.96$. Those middle samples are the "high probability samples if H0 is true" ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=2|S2]]). A sample with $z_{\bar{X}} = 0.4$ falls inside the high-probability region, so H0 is retained ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=26|S26]]).

The decision rule is: reject H0 when $|z_{\bar{X}}| > |z_{critical}|$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=96|S96]]). The z statistic is

$$z_{\bar{X}} = \frac{\bar{X} - \mu}{\sigma_{\bar{X}}}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=74|S74]])

where $z_{\bar{X}}$ is the sample mean's z score, $\bar{X}$ the sample mean, $\mu$ the population mean, and $\sigma_{\bar{X}}$ the standard error ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=74|S74]]). The standard error is

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=84|S84]])

where $\sigma$ is the population standard deviation and $n$ the sample size ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=84|S84]]).

## The four outcomes and the two errors

Crossing the truth with the decision gives the table below. Two cells are correct decisions and two are errors ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=14|S14]]).

| Decision | H0 is true (no effect) | H1 is true (there is an effect) |
| --- | --- | --- |
| Retain H0 | CORRECT | TYPE II ERROR, p = β |
| Reject H0 | TYPE I ERROR, p = α | POWER, p = 1-β |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=44|S44]].

> [!definition] Type I error
> No effect is present, but the researcher rejects the null hypothesis. Also called a "false alarm" or "alpha error" ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=11|S11]]).

> [!definition] Type II error
> A real effect is present, but the researcher fails to reject the null hypothesis. Also called a "miss" or "beta error" ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=13|S13]]).

The smoke detector makes the labels easy to remember. H0 is "there is no fire," H1 is "there is a fire," ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=19|S19]]). Rejecting H0 is the row with the lit detector, retaining H0 the row with the silent one ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=24|S24]]). An alarm with no fire is the Type I error (false alarm). Silence during a real fire is the Type II error (miss). An alarm during a real fire and silence with no fire are the correct decisions ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=24|S24]]).

A decision to reject H0 can only be wrong in one way. If you rejected H0, the error you could have made is a Type I error, because Type II errors happen only when you retained H0 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=17|S17]]).

### Probabilities of the errors

Each error has a probability that holds only under a particular truth, so the probabilities are conditional ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=39|S39]]):

$$p(\text{Type I Error} \mid H_0 \text{ True}) = \alpha \qquad p(\text{Type I Error} \mid H_1 \text{ True}) = 0$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=39|S39]])

The vertical bar marks a conditional probability ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=39|S39]]). Likewise

$$p(\text{Type II Error} \mid H_0 \text{ True}) = 0 \qquad p(\text{Type II Error} \mid H_1 \text{ True}) = \beta$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=42|S42]])

([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=42|S42]]). Here α is the significance level you choose, and β is the probability of retaining H0 when H1 is true. The remaining cell, rejecting H0 when H1 is true, has probability 1-β and is called power ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=44|S44]]).

So α is the probability of a false alarm *given that H0 is true*. If H0 is false, a Type I error is impossible ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=38|S38]]). The truth itself is not random in this table: H0 is either true or not, so the probability that it is true is 1 or 0 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=182|S182]]).

## Never "accept" the null

A hypothesis test can reject H0 or fail to reject it, and nothing in between. You never "accept" or "prove" the null hypothesis on the basis of sample data. The correct wording is "Retain H0" or "Fail to Reject H0" ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=32|S32]]).

Three ways to see why:

- Failing to reject H0 does not prove H0 is true ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=31|S31]]).
- Absence of evidence is not evidence of absence. Failing to observe something does not mean it does not exist, because you may not have looked in the right way ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=31|S31]]).
- Black swan problem: no number of white swans proves that all swans are white, but a single black swan disproves it ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=31|S31]]).

A lack of evidence for an effect in a sample is not good evidence for the lack of an effect in the population ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=33|S33]]).

## Statistical power

> [!definition] Statistical power
> The probability that the test will reject a false null hypothesis. Equivalently, the probability of detecting a real effect ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=46|S46]]).

Power is the bottom-right cell of the decision table, p = 1-β ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=47|S47]]). Power comes in three parts: seeing it, what affects it, and calculating it ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=45|S45]]). Calculating power is marked with an asterisk, and an optional tutorial is assigned for it. How the calculation works is not explained in lecture ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=45|S45]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=415|S415]]).

### Seeing power

Start with the distribution of $z_{\bar{X}}$ if H0 is true, centered at 0 with critical values $\pm 1.96$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=49|S49]]). Then add a second distribution, the distribution of $z_{\bar{X}}$ if H1 is true ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=50|S50]]).

> [!figure] Overlapping curves: z distribution if H0 is true and if H1 is true
> Two bell curves on one axis. The left curve is the distribution of $z_{\bar{X}}$ if H0 is true, centered at 0, which on the sample-mean axis is μ = 100 words. The right curve is the distribution if H1 is true, centered at μ = 120 words. Vertical arrows at $z_{critical} = -1.96$ and $z_{critical} = +1.96$ mark the rejection boundaries, and the gap between the two centers is labeled "Effect Size." ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=58|S58]])

The part of the H1 curve that lies beyond $z_{critical}$ is the proportion of $z_{\bar{X}}$ under H1 where $z_{\bar{X}} > z_{critical}$, and that region is the power ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=60|S60]]). The part of the H1 curve that falls short of the critical value is β, and the shaded area beyond it is 1-β ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=67|S67]]).

> [!figure] Overlapping curves: power shaded blue, β shaded yellow
> The same two curves with the H1 curve's area beyond $z_{critical} = +1.96$ shaded blue and labeled 1-β, and the small slice of the H1 curve to the left of that boundary shaded yellow and labeled β. ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=67|S67]])

When the real mean is below the null mean (the H1 curve is centered at μ = 80 words against the null's 100 words), the same logic applies in the other tail: power is the proportion of $z_{\bar{X}}$ under H1 where $z_{\bar{X}} < z_{critical}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=70|S70]]).

The example's means are measured in words (100 versus 120), but the study behind them is not described ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=58|S58]]).

> [!figure] Photos: a girl reading a book in a library and a girl using a tablet
> Two photographs. No text explains them; they come just before the power picture ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=58|S58]]). ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=52|S52]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=53|S53]])

### What affects power

Five things change how much of the H1 curve falls beyond the critical values ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=144|S144]]).

| Factor | What changes | Effect on the picture |
| --- | --- | --- |
| Size of the effect in the population | μ under H1 moves from 120 words to 140 words | The H1 curve moves farther from the null curve, and more of it lies beyond the critical value ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=73\|S73]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=79\|S79]]) |
| Variability in the populations | σ in the standard error | See below ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=81\|S81]]) |
| Sample size | n in the standard error | See below ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=88\|S88]]) |
| Alpha level | α and the critical values | See below ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=95\|S95]]) |
| Directional hypotheses | one tail instead of two | See below ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=105\|S105]]) |

**Effect size.** With the null at μ = 100 words, an H1 mean of 140 words puts the H1 curve farther right than 120 words does, and the blue power region grows ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=79|S79]]). Estimating the effect means estimating $\mu_{alternative} - \mu_{null}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=77|S77]]).

**Variability and sample size.** Both enter through the standard error. Variability is σ in the numerator of $\sigma_{\bar{X}} = \sigma / \sqrt{n}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=85|S85]]), and sample size is the $\sqrt{n}$ in its denominator ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=92|S92]]). In the z statistic, the standard error is the denominator ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=83|S83]]). So less variability or a larger sample gives a smaller standard error and a larger $z_{\bar{X}}$ for the same difference $\bar{X} - \mu$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=90|S90]]).

**Alpha level.** Changing α changes the critical values, so it moves the boundary that decides how much of the H1 curve counts as power ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=95|S95]]).

| α | Tail area under H0 | Critical z |
| --- | --- | --- |
| 0.05 | 2.5% in each tail | -1.96 and +1.96 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=97\|S97]]) |
| 0.10 | 5% in each tail | -1.64 and +1.64 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=98\|S98]]) |
| 0.01 | 0.5% in each tail | -2.575 and +2.575 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=102\|S102]]) |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=97|S97]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=98|S98]] and [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=102|S102]]. With α = 0.10 the boundary moves toward the center, and more of the H1 curve is shaded as power ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=100|S100]]). With α = 0.01 the boundary moves out, and less of the H1 curve is shaded ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=104|S104]]). So *decreasing* the alpha level lowers power, which is why it is the one change that does not help ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=136|S136]]).

**Directional hypotheses.** A one-tailed test puts the whole 5% in a single tail, so the critical value is +1.64 instead of ±1.96 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=118|S118]]). Details follow in the next section.

## Directional (one-tailed) tests

A non-directional test uses $H_1: \mu_{treatment} \neq \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=106|S106]]). A directional test names a direction in advance. For a predicted decrease:

- $H_0: \mu_{treatment} \geq \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=107|S107]])
- $H_1: \mu_{treatment} < \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=107|S107]])

For a predicted increase:

- $H_0: \mu_{treatment} \leq \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=112|S112]])
- $H_1: \mu_{treatment} > \mu_{without\ treatment}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=112|S112]])

In both pairs, H0 and H1 are mutually exclusive and exhaustive: together they cover every possible outcome, and no outcome belongs to both ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=108|S108]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=113|S113]]).

Compare the rejection regions at α = 0.05. The two-tailed test has 2.5% in each tail with $z_{critical} = \pm 1.96$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=109|S109]]). The one-tailed test has the full 5% in one tail, at $z_{critical} = -1.64$ for a predicted decrease ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=110|S110]]) or $+1.64$ for a predicted increase ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=115|S115]]).

### Rules for directional tests

- Specify the direction before running the study ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=119|S119]]).
- The effect in the other direction must be unimportant, uninteresting or conceptually unlikely ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=119|S119]]).
- Because of the potential for abuse, many researchers are suspicious of directional tests ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=119|S119]]).

### Why you cannot switch after seeing the data

The "specify first" rule exists because choosing the tail after you see the result inflates the real Type I error rate ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=124|S124]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=132|S132]]).

> [!example] Worked example: a one-tailed test switched to two-tailed
> A directional test at α = 0.05 puts 5% in the right tail, at $z_{critical} = +1.64$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=121|S121]]). The sample comes out at $z_{\bar{X}} = -2.4$, in the wrong direction ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=122|S122]]). If the researcher then changes to a two-tailed test with $z_{critical} = -1.96$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=123|S123]]), the left tail now adds 2.5% to the original 5%. The nominal α is 0.05 but the true α is 0.075 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=124|S124]]).

> [!example] Worked example: a two-tailed test switched to one-tailed
> A two-tailed test at α = 0.05 has $z_{critical} = \pm 1.96$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=126|S126]]). If the sample lands at $z_{\bar{X}} = 1.7$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=127|S127]]), it misses the two-tailed boundary but would pass a one-tailed boundary of +1.64 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=128|S128]]). Picking whichever tail suits the data amounts to using 5% in both tails, so the nominal α of 0.05 becomes a true α of 0.10 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=132|S132]]).

## Statistical significance and practical significance

Statistical significance asks whether the observed effect is likely or unlikely to occur when the null hypothesis is true ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=148|S148]]). Practical significance asks whether the observed effect is meaningful or valuable ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=149|S149]]). A result can be statistically significant without being practically meaningful, so you also report how big the effect is.

### Cohen's d

> [!definition] Cohen's d
> A measure of effect size that describes the effect in terms of how much variability scores have in general ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=151|S151]]).

$$\text{Cohen's } d = \frac{\mu_{treated} - \mu_{untreated}}{\sigma}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=152|S152]])

where $\mu_{treated}$ and $\mu_{untreated}$ are the population means with and without treatment and $\sigma$ is the population standard deviation ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=152|S152]]). When you only have a sample, the treated mean is estimated by the sample mean:

$$\text{Estimated Cohen's } d = \frac{\bar{X} - \mu_{untreated}}{\sigma}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=154|S154]])

where $\bar{X}$ is the treated sample mean ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=154|S154]]).

> [!warning] Common confusion
> The denominator is the population standard deviation, NOT the standard error ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=154|S154]]).

Rules of thumb for interpreting d:

| d | Interpretation |
| --- | --- |
| 0.2 | Small effect |
| 0.5 | Medium effect |
| 0.8 | Large effect |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=161|S161]].

> [!example] Worked example: Facebook study
> The untreated population has μ = 15 and σ = 5, and the treated sample has $\bar{X}$ = 16 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=158|S158]]).
> 1. Substitute: estimated $d = \frac{16 - 15}{5}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=159|S159]]).
> 2. Simplify: estimated $d = \frac{1}{5} = 0.20$, a small effect ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=160|S160]]).
>
> The sample standard deviation, s = 5.1, is on the same slide as the sample statistics but is not what goes in the denominator; σ = 5 is ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=157|S157]]).

## p-values

> [!definition] p-value
> A way of describing how extreme a score is in a distribution: the proportion of a distribution more extreme than a given score. A one-tailed p-value is the proportion more extreme in one tail, and a two-tailed p-value is the proportion more extreme in both tails ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=165|S165]]).

For a hypothesis test, the p-value is the probability of obtaining a random sample with the observed effect, or an effect more extreme, if the null hypothesis is true ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=166|S166]]).

> [!warning] Common confusion
> The p-value is NOT the probability that H0 is true ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=180|S180]]).

### Worked example: finding p for z = 2

In the Facebook study the standard error is $\sigma_{\bar{X}} = 0.5$ around a null mean of 15, so $\bar{X}_{observed} = 16$ gives $z_{\bar{X}} = +2$ and $\bar{X}_{observed} = 14$ gives $z_{\bar{X}} = -2$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=171|S171]]). The question mark in each tail is the p-value to find.

1. Look up z = 2.00 in the unit normal table. Column C (*Proportion in Tail*) reads .0228 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=173|S173]]).
2. Each tail therefore holds 0.023 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=176|S176]]).
3. For a two-tailed p-value, count both tails: 0.023 + 0.023 gives p = 0.046 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=178|S178]]).

Report the exact p-value rather than only p < 0.05. The results sentence ends with z = 2.0, p = 0.046, with p marked as the exact two-tailed p-value ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=169|S169]]). The vaguer version ends with z = 2.0, p < 0.05 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=167|S167]]).

## From z to t

### When the z-test cannot be used

The z-test is a one-sample test. It requires knowing the population μ (the mean before treatment) and the population σ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=188|S188]]). In practice σ is often unknown, so a sample statistic has to stand in for it. The parameters of a population are estimated by statistics from a sample: μ by $\bar{X}$ and σ by s ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=198|S198]]).

> [!figure] Diagram: unknown parameters σ and μ_null replaced by estimates
> Two rounded boxes, σ and $\mu_{null}$, are greyed out. An arrow runs up into the σ box from a box labeled s. A second arrow runs up into the $\mu_{null}$ box from $\bar{X}_{untreated}$; a further build stacks $\bar{X}_{treated}$ beneath it and brackets the two. ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=195|S195]])

### Estimating the spread

The sample standard deviation is corrected for the purpose of estimation, to correct for underestimation ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=199|S199]]). Population and sample use the same sum of squares idea, with different divisors:

| | Sum of squares | Standard deviation | Variance | Slide |
| --- | --- | --- | --- | --- |
| Population | $SS = \Sigma(X_i - \mu)^2$ | $\sigma = \sqrt{\frac{SS}{N}}$ | $\sigma^2 = \frac{SS}{N}$ | [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=200\|S200]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=204\|S204]] |
| Sample | $SS = \Sigma(X_i - \bar{X})^2$ | $s = \sqrt{\frac{SS}{n-1}}$ | $s^2 = \frac{SS}{n-1}$ | [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=200\|S200]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=204\|S204]] |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=200|S200]] and [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=204|S204]]. The sample divides by n-1 where the population divides by N, which is the correction for underestimation ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=201|S201]]). Standard deviation is the square root of variance, and the square of the standard deviation is the variance ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=202|S202]]).

Because $s^2$ is computed from a sample, the sample variance is not identical to the population variance (s² ≠ σ²), but it is an unbiased estimator of it ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=207|S207]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=208|S208]]).

The standard error follows the same pattern. The population has a true standard error and the sample has an estimated standard error ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=209|S209]]):

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}} = \sqrt{\frac{\sigma^2}{n}} \qquad s_{\bar{X}} = \frac{s}{\sqrt{n}} = \sqrt{\frac{s^2}{n}}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=210|S210]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=211|S211]])

where $\sigma_{\bar{X}}$ is the true standard error and $s_{\bar{X}}$ is the estimated standard error ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=210|S210]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=211|S211]]).

### The t statistic

Replacing σ_X̄ with s_X̄ in the z statistic gives the t statistic ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=212|S212]]):

$$t_{\bar{X}} = \frac{\bar{X} - \mu}{s_{\bar{X}}} \qquad s_{\bar{X}} = \sqrt{\frac{s^2}{n}}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=212|S212]])

where $t_{\bar{X}}$ is the t statistic, $\bar{X}$ the sample mean, $\mu$ the population mean, $s_{\bar{X}}$ the estimated standard error, $s^2$ the sample variance and $n$ the sample size ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=212|S212]]).

So t differs from z in using the sample variance in place of the population variance, which means the standard error can only be estimated ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).

> [!example] Worked example: one sample of two scores
> The population has μ = 100 and σ² = 225. A sample of n = 2 contains the scores 87 and 91, so $\bar{X}$ = 89 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=233|S233]]).
> 1. Sum of squares: $SS = \Sigma(X_i - \bar{X})^2$ gives SS = 8 with n = 2 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=233|S233]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=237|S237]]).
> 2. Sample variance: $s^2 = \frac{SS}{n-1}$ = 8 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=237|S237]]).
> 3. Substitute into t: $t_{\bar{X}} = \frac{89 - 100}{\sqrt{s^2/2}} = \frac{89 - 100}{\sqrt{8/2}} = \frac{89 - 100}{\sqrt{4}}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=242|S242]]).
> 4. Simplify: $t_{\bar{X}} = \frac{89 - 100}{2} = \frac{-11}{2} = -5.5$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=245|S245]]).

## Why t needs its own critical values

A simulation checks what happens if you use z's critical values on t: draw 5000 random samples of each size from the population (μ = 100, σ² = 225), and for each sample compute both $z_{\bar{X}}$ and $t_{\bar{X}}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=218|S218]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=259|S259]]).

### The spread of sample means shrinks with n

Population σ = 15. The distribution of sample means gets narrower as n grows, and the standard error follows $\sigma / \sqrt{n}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=84|S84]]); the values below are the standard errors printed for each n ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=251|S251]]).

| n | σ_X̄ |
| --- | --- |
| 2 | 10.61 |
| 4 | 7.5 |
| 20 | 3.35 |
| 60 | 1.94 |
| 120 | 1.37 |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=251|S251]].

```mermaid
xychart-beta
    title "Standard error of the mean by sample size (population σ = 15)"
    x-axis "n" [2, 4, 20, 60, 120]
    y-axis "σ of sample means" 0 --> 12
    bar [10.61, 7.5, 3.35, 1.94, 1.37]
```
Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=251|S251]].

The same $z_{\bar{X}}$ scale therefore maps onto different sample-mean values for different n. For example, $z = 2$ is a sample mean of 121.2 when n = 2, 106.7 when n = 20 and 102.7 when n = 120 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=256|S256]]).

| z | -2.5 | -2 | -1.5 | -1 | -0.5 | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X̄ for n = 2 | 73.5 | 78.8 | 84.1 | 89.4 | 94.7 | 100 | 105.3 | 110.6 | 115.9 | 121.2 | 126.5 |
| X̄ for n = 20 | 91.6 | 93.3 | 95.0 | 96.6 | 98.3 | 100 | 101.7 | 103.4 | 105.0 | 106.7 | 108.4 |
| X̄ for n = 120 | 96.6 | 97.3 | 97.9 | 98.6 | 99.3 | 100 | 100.7 | 101.4 | 102.1 | 102.7 | 103.4 |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=256|S256]].

### Extreme z is equally likely at any n, extreme t is not

For z, the probability of landing beyond ±1.96 is 0.05 whatever the sample size, p($|z_{\bar{X}}| > 1.96$) = 0.05 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=294|S294]]). For t, the same cutoff gives a larger probability, and the smaller the sample, the larger it is ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=298|S298]]).

| Statistic | n | Probability of exceeding 1.96 in absolute value |
| --- | --- | --- |
| z statistic | any n | 0.05 |
| t statistic | 60 | 0.0548 |
| t statistic | 10 | 0.0816 |
| t statistic | 4 | 0.1448 |
| t statistic | 2 | 0.3004 |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=298|S298]].

```mermaid
xychart-beta
    title "Probability of |statistic| > 1.96"
    x-axis ["z (any n)", "t, n = 60", "t, n = 10", "t, n = 4", "t, n = 2"]
    y-axis "probability" 0 --> 0.35
    bar [0.05, 0.0548, 0.0816, 0.1448, 0.3004]
```
Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=298|S298]].

> [!figure] Histograms: sampling distribution of t for n = 2, 4, 10, 60 and of z
> Five stacked histograms, all centered near 0. The n = 2 histogram has the longest, thickest tails. The tails get thinner at n = 4, 10 and 60, and the z histogram's tails are the thinnest. Boxes around the right tails highlight the portion beyond 2. ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=289|S289]])

> [!figure] Curves: t distribution at n = 2 against the z distribution
> Two bell curves overlaid, one labeled with the t formula (distribution of t when n = 2) and one with the z formula. The t curve is lower in the middle and has more area in the tails. ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=302|S302]])

With n = 2, a t beyond ±1.96 turns up 30% of the time. Using ±1.96 as the cutoff for t would therefore reject a true H0 about 30% of the time, instead of the 5% that α = 0.05 promises. That is the Type I error rate from the decision table, pushed far above α ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=312|S312]]).

> [!warning] Common confusion
> The z cutoffs cannot simply be reused. Comparing $|t_{\bar{X}}|$ against $|z_{critical}|$ to decide between "Reject H0" and "Fail to Reject H0" is the wrong procedure ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=308|S308]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=313|S313]]). The question to answer is which cutoffs give p($|t_{\bar{X}}| > ?$) = 0.05 at each n ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=316|S316]]).

### The shape of the t distribution

- With small sample sizes, the distribution of t has more extreme values than the distribution of z ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=307|S307]]).
- As n increases, the distribution of t looks more like the distribution of z ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=307|S307]]).
- When sample size approaches ∞, the distribution of t is identical to the distribution of z (asymptotically unit-normal) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=307|S307]]).

The t distribution, also called Student's t-distribution, has this density:

$$\frac{\Gamma\left(\frac{\nu+1}{2}\right)}{\sqrt{\nu\pi} \times \Gamma\left(\frac{\nu}{2}\right)} \times \left(1 + \frac{\chi^2}{\nu}\right)^{-\left(\frac{\nu+1}{2}\right)}$$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=327|S327]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=328|S328]])

where $\nu$ ("nu") is the degrees of freedom ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=327|S327]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=328|S328]]). The symbols Γ and χ are not defined in lecture, and the formula is not used to compute anything.

> [!figure] Photos: William Sealy Gosset, Karl Pearson and Sir Ronald Fisher
> Portraits labeled William Sealy Gosset (1878 - 1937), Karl Pearson (1857 - 1936) and Sir Ronald Fisher (1880 - 1962), plus a photo of a field with barrels labeled Production Method A and Production Method B ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=320|S320]]). Only names and dates are given; no story is explained in text. ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=325|S325]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=321|S321]])

## Degrees of freedom

> [!definition] Degrees of freedom
> The number of "degrees of freedom" for a statistic is the number of statistically independent values going into the final calculation ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=329|S329]]). For $s^2$, it indicates how much information $s^2$ contains about $\sigma^2$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=330|S330]]).

The example uses heights, with a known population mean μ = 65″ for the first pass. Each score's deviation from μ is free to be anything, so every score counts as an independent value ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=335|S335]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=337|S337]]):

| n | Reference point | df |
| --- | --- | --- |
| 0 | μ = 65″ | 0 |
| 1 (X1 = 62″, deviation -3″) | μ = 65″ | 1 |
| 2 (X1 = 62″, X2 = 68″, deviations -3″ and 3″) | μ = 65″ | 2 |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=332|S332]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=335|S335]] and [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=337|S337]]. Changing X2 to 69″ changes its deviation to 4″ and leaves X1's untouched ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=338|S338]]).

Now use the sample mean instead of μ. With one score, X1 = 62″ and $\bar{X}$ = 62″, so the deviation is 0″ and df = 0 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=345|S345]]). With two scores, X1 = 62″ and X2 = 68″ give $\bar{X}$ = 65″ and deviations -3″ and 3″. Only one of those is free, so df = 1 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=349|S349]]). The reason is that deviations from the sample mean must sum to zero ($\sum deviation_i = 0$). If X2 is 68″ and X1 is unknown, X1 MUST be 62″ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=351|S351]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=353|S353]]). Change X2 to 70″ and $\bar{X}$ becomes 66″ with a deviation of 4″; change it to 64″ and $\bar{X}$ becomes 63″ with a deviation of 1″ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=355|S355]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=356|S356]]). Either way the other deviation is forced.

The same thing happens with three scores. X1 = 62″, X2 = 68″ and X3 = 68″ give $\bar{X}$ = 66″ and deviations -4″, 2″ and 2″. Two are free, so df = 2, and the third MUST be -4″ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=361|S361]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=365|S365]]).

| n | Reference point | df |
| --- | --- | --- |
| 1 | X̄ | 0 |
| 2 | X̄ | 1 |
| 3 | X̄ | 2 |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=345|S345]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=349|S349]] and [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=361|S361]]. Once you estimate the mean from the sample, you lose one degree of freedom: df = n - 1. That is why the sample variance divides SS by df, $s^2 = \frac{SS}{df}$ ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=369|S369]]).

Everything built on s² shares its degrees of freedom ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=372|S372]]):

- df for s² = (n-1) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=372|S372]])
- df for s_X̄ = (n-1) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=372|S372]])
- df for t_X̄ = (n-1) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=373|S373]])

## Using the t table

The t distribution is not one curve but a family, one for each df. So the cutoff for a given α depends on df, and you read it from a t table. The table has columns for the proportion in one tail and for the proportion in two tails combined ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=384|S384]]).

For a two-tailed test at α = 0.05 (the 0.05 column under *Proportion in Two Tails Combined*) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=384|S384]]), the critical t values for several df are:

| df | Critical t, two-tailed α = 0.05 |
| --- | --- |
| 1 | 12.706 |
| 2 | 4.303 |
| 3 | 3.182 |
| 9 | 2.262 |
| 40 | 2.021 |
| 60 | 2.000 |
| 120 | 1.980 |
| ∞ | 1.960 |

Rebuilt from [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=384|S384]] and [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=400|S400]]. The ∞ row matches z's 1.96, as expected since t approaches z as n grows ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=307|S307]]).

Matching these critical values to the simulation: with n = 2, 4, 10, 60 the df are 1, 3, 9, 59, and the cutoffs that put 0.05 in the two tails are 12.7, 3.182, 2.262 and 2.021 ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=402|S402]]).

> [!warning] Common confusion
> The table jumps from df = 40 to df = 60, so df = 59 is not listed. Always choose the *smaller* df, which gives the *larger* critical t ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=400|S400]]). That is why df = 59 uses the df = 40 row, 2.021, in the simulation summary ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=402|S402]]).

### Summary

- When σ is unknown, you must use t rather than z ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).
- s² is only an estimate of σ². Degrees of freedom index the information in s², with df = (n-1) ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).
- When using an estimate of σ², you can only calculate the estimated standard error ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).
- Critical values of t are more extreme than those of z, because the test statistic's values are more variable when using an estimate of σ² ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).
- The variability of t approaches that of z as n increases, so the critical values of t approach those of z as n increases ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).

## Know for the exam

- [ ] Explain the logic of hypothesis testing: its process, the statistical errors, and statistical power ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=415|S415]]).
- [ ] Fill in the decision table: truth (H0 or H1) against decision (retain or reject), naming Type I error, Type II error and power, with their probabilities α, β and 1-β ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=44|S44]]).
- [ ] Define Type I error ("false alarm," "alpha error") and Type II error ("miss," "beta error"), and apply them to a scenario such as the smoke detector ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=11|S11]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=13|S13]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=19|S19]]).
- [ ] State p(Type I error | H0 true) = α and p(Type I error | H1 true) = 0, and the matching pair for Type II error ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=39|S39]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=42|S42]]).
- [ ] Explain why H0 is never "accepted" or "proven," and use the correct wording "Retain H0" or "Fail to Reject H0" ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=32|S32]]).
- [ ] Define statistical power and draw or read the two-distribution picture with effect size, β and 1-β ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=46|S46]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=67|S67]]).
- [ ] List the factors that affect power (effect size, variability, sample size, alpha level, directional hypotheses) and say which direction each moves it ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=144|S144]]).
- [ ] Write directional and non-directional hypotheses, state the rules for directional tests, and explain how switching tails after seeing the data inflates α ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=107|S107]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=119|S119]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=124|S124]]).
- [ ] Distinguish statistical from practical significance ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=149|S149]]).
- [ ] Compute estimated Cohen's d with σ (not the standard error) in the denominator, and classify it as small, medium or large ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=154|S154]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=161|S161]]).
- [ ] Define a p-value, find one- and two-tailed p-values from the unit normal table, and state what a p-value is not ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=166|S166]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=173|S173]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=180|S180]]).
- [ ] Compute s², the estimated standard error and t from a sample, and explain why σ unknown forces t ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=212|S212]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=245|S245]]).
- [ ] Explain why t has more extreme values than z at small n, and why critical t values approach z's as n grows ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=298|S298]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=307|S307]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=410|S410]]).
- [ ] Explain degrees of freedom, why df = n-1 for $s^2$ and $t_{\bar{X}}$, and look up a critical t from the table, choosing the smaller df when the exact one is missing ([[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=329|S329]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=372|S372]], [[COGS 14B Lecture 09 Slides - Hypothesis Testing Framework.pdf#page=400|S400]]).
