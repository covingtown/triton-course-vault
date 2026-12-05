# COGS 14B Lecture 08: Distribution of Sample Means; Z-Test Logic

## What this lecture is about

A sample mean never lands exactly on the population mean, so every treatment study faces two possible explanations for a difference: sampling error alone, or a real effect ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=8|S1.8]]). The distribution of sample means lets you measure how likely a given amount of sampling error is ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=6|S1.6]]). The Central Limit Theorem and the standard error describe the shape and spread of that distribution ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=77|S1.77]]). The Z-test then turns this into a decision procedure: assume no effect, find which sample means would be very unlikely under that assumption, and reject the null hypothesis if the observed mean is one of them ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=69|S2.69]]).

## Why sampling error needs a distribution

A population has parameters (μ and σ). A sample gives statistics (X̄ and s) that estimate them ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=3|S1.3]]). **Sampling error** is the discrepancy between a sample statistic and the corresponding population parameter ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=4|S1.4]]).

Sampling error is the first of two possible explanations for any observed difference. In the caffeine example, a 79 average against a 75 average is a 4-point difference: either there is no effect of caffeine and the difference is sampling error, or there is a real effect ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=5|S1.5]]). The ginseng example sets the pattern for the whole lecture: the USA population has μ = 100 and σ = 15, and a treated sample of n = 25 has X̄ = 106 and s = 15.2 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=7|S1.7]]). Either ginseng does nothing and the 6-point increase is sampling error, or ginseng has a real effect ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=8|S1.8]]).

To weigh those two explanations, you need to know how big sampling error usually is. Sampling error is very often normally distributed, centered on 0. If you know how spread out that distribution is (its standard deviation), you can find proportions of it, and so quantify the likelihood of different amounts of sampling error ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=6|S1.6]]).
> [!figure] Curve: distribution of sampling error with a spot marked
> A bell curve centered on 0, labeled "Sampling Error", with shaded tails. An unlabeled arrow points to a spot on the axis to the right of 0. ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=12|S1.12]])
> A bell curve centered on 0, labeled "Sampling Error", with shaded tails. An arrow marks where a 6-point error falls on the axis, so you can judge whether 6 is far out in the tail. ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=12|S1.12]])

Shift the same curve so it is centered on the population mean, 100, and the axis becomes sample means; the observed mean of 106 sits at the arrow. This is the **distribution of sample means** ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=14|S1.14]]).

> [!figure] Curve: distribution of sample means centered on 100 with 106 marked
> The same bell curve with the population mean, 100, at the center and 106 marked in the right tail. ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=14|S1.14]])

## The distribution of sample means

> [!definition] Distribution of sample means
> The collection of sample means for all the possible random samples of a particular size (n) ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=16|S1.16]]).

> [!definition] Sampling distribution
> A distribution of statistics obtained by computing a statistic for every possible random sample of size n from a population ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=17|S1.17]]). The distribution of sample means is the sampling distribution of X̄ ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=18|S1.18]]).

### Building one for a tiny population

The construction has four steps ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=20|S1.20]]):

1. Choose a SMALL population.
2. Enumerate every possible sample of size n.
3. Calculate a statistic for each sample of size n.
4. Plot a histogram of the statistics calculated.

The example population is four scores: 2, 4, 6 and 8, each with frequency 1 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=21|S1.21]]).

```mermaid
xychart-beta
    title "Population scores (frequency)"
    x-axis [2, 4, 6, 8]
    y-axis "Frequency" 0 --> 2
    bar [1, 1, 1, 1]
```
([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=21|S1.21]])

Every sample of n = 2 (scores drawn one after another, so 4 × 4 = 16 samples) gives a sample mean ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=22|S1.22]]):

| Sample | First | Second | Sample Mean (M) |
| --- | --- | --- | --- |
| 1 | 2 | 2 | 2 |
| 2 | 2 | 4 | 3 |
| 3 | 2 | 6 | 4 |
| 4 | 2 | 8 | 5 |
| 5 | 4 | 2 | 3 |
| 6 | 4 | 4 | 4 |
| 7 | 4 | 6 | 5 |
| 8 | 4 | 8 | 6 |
| 9 | 6 | 2 | 4 |
| 10 | 6 | 4 | 5 |
| 11 | 6 | 6 | 6 |
| 12 | 6 | 8 | 7 |
| 13 | 8 | 2 | 5 |
| 14 | 8 | 4 | 6 |
| 15 | 8 | 6 | 7 |
| 16 | 8 | 8 | 8 |

([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=22|S1.22]])

Plotted, the 16 sample means pile up in the middle and thin out toward both ends ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=23|S1.23]]):

```mermaid
xychart-beta
    title "Sample means (frequency)"
    x-axis [2, 3, 4, 5, 6, 7, 8]
    y-axis "Frequency" 0 --> 4
    bar [1, 2, 3, 4, 3, 2, 1]
```
([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=23|S1.23]])

The population is four flat bars, but the distribution of sample means is mound-shaped ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=24|S1.24]]).

> [!example] Worked example: probabilities from the table
> Count samples in the table of means ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=22|S1.22]]).
> - A sample mean of 2 occurs once (sample 1) ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=22|S1.22]]).
> - A sample mean greater than 6 means a mean of 7 or 8, which occurs 3 times (samples 12, 15, 16) ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=22|S1.22]]).
>
> These are the two questions posed in class: "What is the probability we will get a sample with a mean of 2?" and "...with a mean greater than 6?" ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=22|S1.22]], [[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=26|S1.26]], [[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=27|S1.27]])

### Building one for a big population

For a large population the same recipe is impractical: there are 1,739,366,431,045,825,933,612,800 different samples of size 10 from a class of 270 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=32|S1.32]]). So the sampling distribution is built by simulation instead ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=34|S1.34]]):

1. Choose a population.
2. Take a random sample of size n.
3. Calculate the mean for that particular sample.
4. Record the mean to a histogram.
5. Go back to step 2 and repeat 5000 times.

```mermaid
flowchart TD
    A["Choose a population"] --> B["Take a random sample of size n"]
    B --> C["Calculate the mean for that particular sample"]
    C --> D["Record the mean to a histogram"]
    D --> E["Go back to step 2 and repeat 5000 times"]
```
([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=34|S1.34]])

Three levels are always in play, and the notation keeps them apart: the population (μ, σ), each sample (X̄, s), and the sampling distribution of X̄, whose own mean and standard deviation are μ_X̄ and σ_X̄ ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=137|S1.137]]).

| Level | Mean | Standard deviation |
| --- | --- | --- |
| Population | μ | σ |
| Each sample | X̄ | s |
| Sampling distribution of X̄ | μ_X̄ | σ_X̄ |

([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=137|S1.137]])

## Three facts about the sampling distribution of X̄

Three characteristics describe the sampling distribution of X̄ ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=81|S1.81]]):

1. The sampling distribution has a mean = μ.
2. As sample size (n) increases, the standard deviation of the sampling distribution decreases by the square root of n ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=81|S1.81]]).
3. The sampling distribution is normally distributed when the population is normal or samples are large (n > ~30) ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=81|S1.81]]).

### Fact 1 and 2: center stays put, spread shrinks

Start with a normal population with N = 1000000, μ = 100, σ = 15 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=40|S1.40]]). The sampling distributions for each size that all center on 100, but get narrower as n goes from 2 to 4, 20, 60 and 120 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=43|S1.43]]).

> [!figure] Histograms: sampling distribution of X̄ for n = 2, 4, 20, 60, 120
> A normal population (μ = 100, σ = 15) on top, then five sampling distributions stacked below it. All are centered at 100; the bars narrow steadily from n = 2 down to n = 120. ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=43|S1.43]])

A bigger sample means a sample mean that is more likely to land near μ: the histograms narrow as n grows from 2 to 120 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=43|S1.43]]).

> [!warning] Common confusion
> The mean of the sampling distribution never moves with n; only its spread does. μ_X̄ = μ always ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=112|S1.112]]).

### Fact 3: is it always normal?

With a normal population, every sampling distribution is normal ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=64|S1.64]]). Whether it is normal "Always??" is the open question ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=50|S1.50]]) and test it with a very non-normal population (a beta distribution, μ = 0.33, σ = 0.30, N = 1000000) that has a tall spike at 0 and a long right tail ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=57|S1.57]]). The sampling distributions of its mean are lopsided at n = 2, but by n = 20 and beyond they look like bell curves centered near 0.33 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=60|S1.60]]).

> [!figure] Histograms: sampling distribution of the mean from a skewed population
> A skewed population (μ = 0.33, σ = 0.30) on top, then sampling distributions for n = 2, 5, 20, 60 and 120. The n = 2 distribution is ragged and skewed; n = 5 is already mound-shaped; n = 20, 60 and 120 are bell-shaped and narrower each time. ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=60|S1.60]])

The normal population stays normal, while the "weirdo" population becomes normal as n increases ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=65|S1.65]]).

### The Central Limit Theorem

The general statement: the distribution of the sum of a large number of independent random variables approaches a normal distribution ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=68|S1.68]]). The version used for sample means:

> [!definition] Central Limit Theorem
> For any population with mean μ and standard deviation σ, the distribution of sample means for sample size n will have a mean μ, and standard deviation of $\frac{\sigma}{\sqrt{n}}$, and will approach a normal distribution as n approaches infinity ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=77|S1.77]]).

Here μ is the population mean, σ the population standard deviation, and n the sample size ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=77|S1.77]]). In practice, "large" means n > ~30 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=79|S1.79]]).

The history is short. De Moivre studied binomial probabilities from dice games and coin flips but had no explanation for the pattern ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=70|S1.70]]). Laplace formally proved that sums or averages of independent, identically distributed (i.i.d.) random variables tend toward a normal distribution as the sample size increases ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=73|S1.73]]). Lyapunov was first to write a formal general proof of the Central Limit Theorem, in 1901 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=74|S1.74]]).

## Standard error

> [!definition] Standard error (standard sampling error)
> The standard deviation of the sampling distribution of sample means ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=85|S1.85]]).

It is computed from the population σ and the sample size ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=88|S1.88]]):

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$
σ_X̄ is the standard deviation of the sampling distribution (the standard error, ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=85|S1.85]])), σ the population standard deviation and n the sample size ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=81|S1.81]]).

> [!example] Worked example: standard error for n = 2
> Population σ = 15, n = 2:
> $\sigma_{\bar{X}} = \frac{15}{\sqrt{2}} = 10.61$ ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=88|S1.88]])

The same formula reproduces the spread of every distribution in the normal-population stack ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=97|S1.97]]):

| n | σ_X̄ |
| --- | --- |
| 2 | 10.61 |
| 4 | 7.5 |
| 20 | 3.35 |
| 60 | 1.94 |
| 120 | 1.37 |

([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=97|S1.97]])

```mermaid
xychart-beta
    title "Standard error by sample size (population sigma = 15)"
    x-axis ["n=2", "n=4", "n=20", "n=60", "n=120"]
    y-axis "Standard error" 0 --> 12
    bar [10.61, 7.5, 3.35, 1.94, 1.37]
```
([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=97|S1.97]])

The skewed population (σ = 0.30) obeys the same formula. For n = 2, $\sigma_{\bar{X}} = \frac{0.30}{\sqrt{2}} = 0.212$ ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=99|S1.99]]). The full set ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=100|S1.100]]):

| n | σ_X̄ |
| --- | --- |
| 2 | 0.212 |
| 5 | 0.134 |
| 20 | 0.067 |
| 60 | 0.039 |
| 120 | 0.027 |

([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=100|S1.100]])

The standard error shrinks with the square root of n, not with n itself: going from n = 4 to n = 20 (five times the data) takes the standard error from 7.5 only down to 3.35 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=97|S1.97]]).

## Z-score for a sample mean

An ordinary z-score locates a single score on a distribution of scores. To locate a sample mean on the distribution of sample means, use the standard error as the unit ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=112|S1.112]]):

$$z_{\bar{X}} = \frac{\bar{X} - \mu}{\sigma_{\bar{X}}}$$
z_X̄ is the z-score of the sample mean, X̄ the sample mean, μ the population mean, and σ_X̄ the standard error. The mean of the sampling distribution, μ_X̄, can be replaced by μ because μ_X̄ = μ always ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=112|S1.112]]).

> [!example] Worked example: the ginseng sample
> The ginseng sample has n = 25 from a population with σ = 15 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=106|S1.106]]). The standard error is σ_X̄ = 3. With μ = 100 and X̄ = 106 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=114|S1.114]]):
>
> $z_{\bar{X}} = \frac{106 - 100}{3} = 2$
>
> The sample mean is 2 standard errors above the population mean ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=114|S1.114]]).

Reading the curve: the proportions between and beyond whole z values are 0.34 (between 0 and 1 on each side), 0.14 (between 1 and 2 on each side) and .02 (beyond 2 on each side) ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=116|S1.116]]). On the sample-mean axis, the same positions are 92.5 to 107.5 in steps of 1.5, so z = 2 sits at X̄ = 106 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=122|S1.122]]).

> [!figure] Curve: distribution of sample means for the ginseng sample (n = 25)
> A bell curve with μ_X̄ = 100 and σ_X̄ = 3. The z axis runs from -2.5 to 2.5 and is labeled below with sample means (94 at z = -2, 97 at z = -1, 100, 103 at z = 1, 106 at z = 2). Areas: 0.34 and 0.34 in the middle, 0.14 and 0.14 beside them, .02 and .02 in the tails. The observed X̄ = 106 sits at the edge of the right tail. ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=122|S1.122]])

A z of 2 is far into the tail, so the no-effect explanation is "Unlikely" ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=119|S1.119]]).

### A smaller sample changes the verdict

Keep the same population (μ = 100, σ = 15) and the same observed X̄ = 106, but suppose it came from n = 4. Then the standard error is 7.5 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=129|S1.129]]). On the n = 4 axis, the z = 1 position is 107.5, so 106 falls inside the first standard error ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=128|S1.128]]). That explanation is now "Relatively Likely" ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=133|S1.133]]).

The check question asks how the probability of a mean of 106 or greater with n = 4 compares to n = 25 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=124|S1.124]]). On the n = 4 axis, 106 sits inside the first standard error, whereas with n = 25 it sits at z = 2 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=128|S1.128]]).

> [!warning] Common confusion
> The standard error depends on n, so the same X̄ = 106 sits at z = 2 when n = 25 and inside the first standard error when n = 4 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=128|S1.128]]).

## The logic of hypothesis testing

> [!definition] Hypothesis test
> A statistical method that uses sample data to evaluate a hypothesis about a population ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=3|S2.3]]).

The test follows four steps ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=4|S2.4]]):

1. State a statistical hypothesis about a population, usually about a population parameter.
2. Use the hypothesis to predict the characteristics samples from that population should have; pick criteria to decide when samples do not support that hypothesis. ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=4|S2.4]])
3. Obtain a random sample of size n from the population and compute a test statistic ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=4|S2.4]]).
4. Compare the obtained sample with the prediction made by the statistical hypothesis. If the sample is consistent, conclude the hypothesis is reasonable; if it is very inconsistent, conclude the hypothesis is unreasonable. ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=4|S2.4]])

The condensed version of the same steps ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=69|S2.69]]):

```mermaid
flowchart TD
    A["1. State H0 and H1"] --> B["2. Determine criteria for rejecting the null hypothesis"]
    B --> C["3. Obtain a random sample of size n from the population and compute a test statistic"]
    C --> D["4. Make Decision"]
    D --> E["Test statistic more extreme than the critical values: reject H0"]
    D --> F["Otherwise: fail to reject H0"]
```
([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=69|S2.69]])

The running example: a population of all individuals in the USA using Facebook has μ = 15 hours and σ = 5 hours of Facebook time. A random sample of n = 100 receives a treatment, "$", and each person's time on Facebook during the sixth month is recorded ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=6|S2.6]]).

### Step 1: the hypotheses

> [!definition] Null hypothesis (H0)
> In the population there is no change, no difference, or no relationship. For an experiment, this means no effect of treatment. The difference observed is due to sampling error only ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=10|S2.10]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=11|S2.11]]).

> [!definition] Alternative hypothesis (H1)
> In the population there is a change, a difference, or a relationship. For an experiment, this means an effect of treatment. The difference observed is due to sampling error AND a real effect ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=12|S2.12]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=13|S2.13]]).

H0 and H1 are mutually exclusive and exhaustive: exactly one of them is true ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=15|S2.15]]). In symbols ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=17|S2.17]]):

- H0: μ_treatment = μ_without treatment
- H1: μ_treatment ≠ μ_without treatment

The hypothesis is about a hypothetical population, the population as it would be if everyone got the treatment. Its mean is unknown, written "μ = ? hours", while σ stays 5 hours ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=18|S2.18]]).

```mermaid
flowchart LR
    P["Population: All Individuals in the USA using Facebook, μ = 15 hours, σ = 5 hours"] -->|"Random Sample n = 100, Treatment $"| S["Sample: Time on Facebook during sixth month for each person"]
    P -->|"Treatment $ (Hypothetical)"| H["Population: All Individuals in the USA using Facebook, μ = ? hours, σ = 5 hours"]
    H -->|"Random Sample n = 100"| S2["Sample: Time on Facebook during sixth month for each person"]
```
([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=18|S2.18]])

Because μ_without treatment is known (15), the hypotheses can be written with a number ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=20|S2.20]]):

- H0: μ_treatment = 15
- H1: μ_treatment ≠ 15

> [!example] Check your understanding
> If H0 is true, the population mean with treatment equals the population mean without treatment: μ_treatment = μ_without treatment ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=17|S2.17]]). The sample mean can still differ, because the observed difference is due to sampling error only ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=11|S2.11]]).

### Step 2: predict samples and choose criteria

If H0 is true, the hypothetical population is the same as the original: μ = 15, σ = 5 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=25|S2.25]]). The distribution of sample means for n = 100 is therefore centered at μ_X̄ = 15 with σ_X̄ = 0.5 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=26|S2.26]]).

This distribution splits the possible sample means into two groups: samples that are likely if H0 is true (the middle) and low-probability samples if H0 is true (the two tails). The low-probability samples are the ones that do not support H0 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=33|S2.33]]).

> [!figure] Curve: which samples do not support H0
> A bell curve with μ_X̄ = 15 and σ_X̄ = 0.5. The middle is labeled "High Probability Samples if H0 is True". The shaded tails, one on each side, are labeled "Low Probability Samples if H0 is True". The x-axis runs from 13.75 to 16.25. ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=33|S2.33]])

**How unlikely is unlikely enough?** Candidate cutoffs include 10%, 5%, 1% and 0.00001% ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=34|S2.34]]).

> [!definition] Alpha level, α
> The probability value that is used to define which sample outcomes are considered very unlikely if the null hypothesis is true ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=35|S2.35]]).

The most common choice is α = 0.05 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=38|S2.38]]). With a two-sided H1 (≠), that 5% is split between the tails: 2.5% in each ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=39|S2.39]]).

> [!definition] Critical region
> The region of the sampling distribution that contains the sample outcomes that are considered very unlikely if H0 is true ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=40|S2.40]]).

To mark where the critical region starts, use the Unit Normal Table ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=42|S2.42]]). Its columns are z, Proportion in Body, Proportion in Tail and Proportion Between Mean and z ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=43|S2.43]]). The row for z = 1.96 has a proportion in tail of .0250, which is the 2.5% needed in one tail ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=44|S2.44]]). So the critical values are ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=45|S2.45]]):

$$z_{critical} = -1.96 \qquad z_{critical} = +1.96$$
Samples with z beyond these values fall in the critical region ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=40|S2.40]]).

### Step 3: sample and test statistic

The sample of n = 100 gives X̄ = 16 and s = 5.1 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=50|S2.50]]).

> [!definition] Test statistic
> A numerical summary of the degree to which a sample is unlike the samples predicted by the null hypothesis ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=53|S2.53]]).

For the Z-test the test statistic is ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=54|S2.54]]):

$$z_{\bar{X}} = \frac{\bar{X} - \mu}{\sigma_{\bar{X}}}$$
Here μ is the value for μ assuming H0 is true, X̄ the sample mean and σ_X̄ the standard error ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=54|S2.54]]). The only difference from the earlier z-score is where μ comes from: under H0 it is the null value (15).

> [!example] Worked example: the Facebook sample
> μ = 15, σ_X̄ = 0.5, X̄ = 16:
> $z_{\bar{X}} = \frac{16 - 15}{0.5} = 2$ ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=55|S2.55]])

### Step 4: decide

Compare the observed z with the critical values. X̄_observed = 16 gives z_X̄ = +2, which is beyond +1.96 and so inside the critical region ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=59|S2.59]]). Decision: **reject H0** ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=61|S2.61]]).

The decision goes the other way for a sample mean in the opposite tail: X̄_observed = 14 gives z_X̄ = -2, also beyond the critical value, so also in the critical region ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=63|S2.63]]).

| If the test statistic is... | Decision |
| --- | --- |
| More extreme than the critical values | Reject H0 |
| Not more extreme than the critical values | Retain H0, or fail to reject H0 |

([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=64|S2.64]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=69|S2.69]])

> [!warning] Common confusion
> The two outcomes are "reject H0" and "retain H0 or fail to reject H0" ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=64|S2.64]]). The decision is only ever to reject or to fail to reject H0.

> [!definition] Statistically significant
> A result is statistically significant if the result is very unlikely to occur when the null hypothesis is true; akin to saying the effect is real ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=65|S2.65]]).

### Reporting the result

A model results sentence: "The effect of money on individuals' usage of Facebook was investigated. Money was found to statistically significantly increase time spent on Facebook, z = 2.0, p < 0.05." Its parts ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=66|S2.66]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=67|S2.67]]):

| Piece | Meaning |
| --- | --- |
| z = 2.0 | Observed value of the test statistic |
| p | Likelihood of this outcome or more extreme |
| 0.05 | Alpha value |
| p < 0.05 | Outcome was in the "Critical Region" |

([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=66|S2.66]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=67|S2.67]])

### What the Z-test requires

The Z-test is a one-sample test. It requires knowing the population μ (the mean before treatment) and the population σ ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=70|S2.70]]).

## Know for the exam

- [ ] Midterm #1 logistics: in-person, one sheet of notes (typed or handwritten), a calculator that cannot connect to the internet; any table you need is provided for all exams, so it does not have to go on your note sheet ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=1|S1.1]]).
- [ ] Define sampling error, and state the two possible explanations for a difference between a sample statistic and a population value ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=4|S1.4]], [[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=8|S1.8]]).
- [ ] Define the distribution of sample means and the sampling distribution, and build one by enumeration (small population) or simulation (large) ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=16|S1.16]], [[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=17|S1.17]], [[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=34|S1.34]]).
- [ ] State the three characteristics of the sampling distribution of X̄: mean = μ, standard deviation $\frac{\sigma}{\sqrt{n}}$, normal when the population is normal or n > ~30 ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=81|S1.81]]).
- [ ] State the Central Limit Theorem ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=77|S1.77]]).
- [ ] Compute a standard error and a z-score for a sample mean ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=88|S1.88]], [[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=114|S1.114]]).
- [ ] Compare where X̄ = 106 falls on the n = 25 and n = 4 distributions of sample means ([[COGS 14B Lecture 08 Slides - Distribution of Sample Means.pdf#page=128|S1.128]]).
- [ ] State H0 and H1 in words and symbols ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=17|S2.17]]).
- [ ] Define alpha, the critical region, test statistic and statistically significant, and find z_critical = ±1.96 for α = 0.05 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=35|S2.35]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=40|S2.40]], [[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=45|S2.45]]).
- [ ] Run the four steps of the Z-test and decide reject H0 or fail to reject H0 ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=69|S2.69]]).
- [ ] Report a result in the format "z = 2.0, p < 0.05" ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=66|S2.66]]).
- [ ] State what the Z-test requires: one sample, the population μ and the population σ ([[COGS 14B Lecture 08 Slides - Z-Test Logic.pdf#page=70|S2.70]]).
