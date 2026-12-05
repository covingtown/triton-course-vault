# COGS 14B Lecture 05: Measures of Variability

## What this lecture is about

A mean alone does not describe a distribution; you also need to know how spread out the scores are around it. Variability is the degree to which scores are spread out or clustered together, and it tells you how much difference to expect from score to score, how well the mean represents the scores on the whole, and how well an individual score would represent the whole ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=2|S2]]). Two measures are built here: the range, which is quick but crude, and the standard deviation (with its square, the variance), which is the workhorse. The second half explains why the formula for a *sample* standard deviation divides by something different from the formula for a *population* standard deviation.

## Why the mean is not enough

Two distributions can have nearly the same mean and still be very different to live with. Two driving routes to campus have means of 15.2 minutes (Gilman Drive) and 14.6 minutes (La Jolla Village Drive) ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=5|S5]]). Two drugs lowering blood pressure in 200 patients each have means of -6.1 (Drug A) and -5.8 (Drug B) ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=7|S7]]).

> [!figure] Histograms: time to campus by two routes
> Two histograms on the same 8-to-24 minute axis. The Gilman Drive times (mean 15.2) are bunched tightly around 13 to 17 minutes; the La Jolla Village Drive times (mean 14.6) are scattered widely, from about 8 to 22 minutes. The means are close, but the spread is very different. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=5|S5]])

> [!figure] Histograms: effect of Drug A and Drug B on blood pressure
> Two histograms for 200 patients each, on the same axis from -14 to 2. Drug A (mean -6.1) forms a wide, low hill; Drug B (mean -5.8) forms a narrow, tall hill around the same center. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=7|S7]])

Later slides put a number on each spread (below; [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=106|S106]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=108|S108]]).

## The range

The range is the difference between the highest and the lowest value in the data set ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=9|S9]]).

| Data set | Values (X) | Range |
| --- | --- | --- |
| First | 9, 3, 2, 1, 0 | 9 - 0 = 9 |
| Second | 4, 13, 22, 6, 2 | 22 - 2 = 20 |

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=10|S10]])

For the blood-pressure example, Drug A's range is 0.7 - -13.2 = 13.9 and Drug B's is -2.3 - -9.5 = 7.2 ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=11|S11]]).

The range uses only two scores, so it ignores everything in between ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=9|S9]]). Two data sets can share the same range and look completely different:

> [!figure] Histograms: two distributions with the same range of 13.9
> Both histograms span 0.7 - -13.2 = 13.9. The top one has scores spread fairly evenly across the whole interval. The bottom one has almost all of its scores in a middle block, with two small bars (circled) at each far end that stretch the range. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=13|S13]])

Two better measures are standard deviation and variance ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=14|S14]]).

## Standard deviation: the idea

The standard deviation is the standard (typical) amount scores deviate from the mean ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=15|S15]]). It has two symbols: $\sigma$ ("sigma") for a population and $s$ for a sample ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=16|S16]]). The population version comes first, then the sample version.

## Population standard deviation, step by step

The running example is cups of coffee consumed each day by N = 10 individuals: 2, 4, 3, 2, 2, 3, 1, 0, 2, 1 ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=19|S19]]).

### Step 1: deviations

A deviation is the signed distance a particular score is from the mean ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=20|S20]]):

$$deviation_i = X_i - \mu$$ [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=21|S21]]

where $X_i$ is the $i$-th score and $\mu$ is the population mean ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=21|S21]]). Here $\mu = 20 / 10 = 2$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=22|S22]]).

The signs matter: a score below the mean has a negative deviation. This creates a problem. The signed deviations always add up to zero, by definition ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=23|S23]]), so you cannot average them to measure spread.

### Step 2: square the deviations

Squaring the deviations removes the signs. The squared deviation is the base unit of variability in statistics ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=25|S25]]).

> [!definition] Absolute versus squared deviation
> Taking absolute values (associated with Sir Arthur Eddington) and squaring (associated with Sir Ronald Fisher) are both ways to remove the sign. There is no simple answer why one is better; both work in theory. The math ends up simpler with squared deviations, and squaring is the more efficient estimator when data are normally distributed, though efficiency can reverse if the data have heavy tails. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=24|S24]])

### Step 3: sum the squared deviations

| i | X | X_i - μ | (X_i - μ)^2 | 
| --- | --- | --- | --- |
| 1 | 2 | 0 | 0 |
| 2 | 4 | 2 | 4 |
| 3 | 3 | 1 | 1 |
| 4 | 2 | 0 | 0 |
| 5 | 2 | 0 | 0 |
| 6 | 3 | 1 | 1 |
| 7 | 1 | -1 | 1 |
| 8 | 0 | -2 | 4 |
| 9 | 2 | 0 | 0 |
| 10 | 1 | -1 | 1 |
| Total | 20 | 0 | 12 |

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=26|S26]])

The total of the last column is the sum of the squared deviations, also called the sum of squares, "SS" ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=28|S28]]). SS by itself is not a great measure of variability, because sums get larger as you add more observations ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=29|S29]]).

### Step 4: divide by N

Dividing SS by the number of scores gives the mean squared deviation, which is the population variance $\sigma^2$: $\frac{SS}{N} = \frac{12}{10} = 1.2$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=30|S30]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=35|S35]]). The population variance is the mean squared distance of scores to the mean ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=32|S32]]).

### Step 5: take the square root

$$\sigma = \sqrt{\sigma^2} = \sqrt{1.2} = 1.10 \text{ cups of coffee}$$ [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=35|S35]]

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=35|S35]])

The square root returns the answer to the original units (cups of coffee). The population standard deviation is the typical, though not technically the average, distance of scores to the mean ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=34|S34]]).

### The whole recipe

```mermaid
flowchart TD
    A["Find each deviation score"] --> B["Square each deviation score"]
    B --> C["Sum the squared deviations"]
    C --> D["Divide SS by the number of scores"]
    D --> E["Take the square root of the result"]
```

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=37|S37]])

In symbols:

$$SS = \Sigma(X_i - \mu)^2 \qquad \sigma = \sqrt{\frac{SS}{N}}$$ [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=39|S39]]

$X_i$ is each score, $\mu$ is the population mean, $SS$ is the sum of squares, $N$ is the number of scores in the population, and $\sigma$ is the population standard deviation ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=39|S39]]).

> [!warning] Common confusion
> The standard deviation is the typical distance of scores from the mean, but it is not technically the average distance ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=34|S34]]). Do not skip the squaring: the plain signed deviations always sum to zero ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=23|S23]]).

### Check your understanding: SS for a small sample

The data are X = 4, 8, 3, 1, with a mean of 4 ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=41|S41]]).

> [!example] Worked example
> | i | X | deviation | deviation squared |
> | --- | --- | --- | --- |
> | 1 | 4 | 0 | 0 |
> | 2 | 8 | 4 | 16 |
> | 3 | 3 | -1 | 1 |
> | 4 | 1 | -3 | 9 |
>
> SS = 26 ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=42|S42]]). The same calculation written as $d_i$: $4-4 = 0$ gives $0^2 = 0$; $8-4 = 4$ gives $4^2 = 16$; $3-4 = -1$ gives $-1^2 = 1$; $1-4 = -3$ gives $-3^2 = 9$; so $\sum(X_i - \bar{X})^2 = 26$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=43|S43]]).

## Sample standard deviation

A sample standard deviation is an estimate, based on sample data, of the standard deviation of the population from which the sample was drawn ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=47|S47]]). It is still the standard (typical) amount scores deviate from the mean ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=46|S46]]); what changes is the formula.

### Parameters, statistics and estimation

> [!definition] Parameters and statistics
> Population values are **parameters** ($\mu$ and $\sigma$). Sample values are **statistics** ($\bar{X}$ and $s$). ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=48|S48]])

You usually do not know $\mu$ and $\sigma$; the sample statistics $\bar{X}$ and $s$ are used to estimate them, so they are called estimates ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=53|S53]]).

> [!definition] Estimation
> Estimation is the process of estimating the values of parameters based on measured/empirical data that has a random component. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=54|S54]])

> [!definition] Sampling error
> Sampling error is the discrepancy (or amount of error) that exists between a sample statistic and the corresponding population parameter. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=55|S55]])

### What makes an estimator good

Four questions are used to judge an estimator ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=59|S59]]):

| Property | The question it asks |
| --- | --- |
| Consistency | "Does it get better with more data?" |
| (Relative) Efficiency | "Does it err less than other estimators?" |
| Sufficiency | "Does it use all the data?" |
| Bias | "Does it over- or under-estimate the true value on average?" |

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=59|S59]])

An estimator is biased if on average it overestimates or underestimates its corresponding population parameter ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=60|S60]]). It is unbiased if on average it is expected to equal its corresponding population parameter ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=61|S61]]).

### The demonstration: the $\sigma$ formula underestimates

The population is N = 20,000 with $\mu = 100$ and $\sigma = 15$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=62|S62]]).

> [!figure] Histogram: the population of 20,000 scores
> A bell-shaped histogram on an axis running to about 130, centered at 100, labeled N = 20,000, $\mu$ = 100, $\sigma$ = 15. ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=62|S62]])

Ten samples are drawn, and the standard deviation of each is computed using the population formula (the formula for $\sigma$): [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=69|S69]]

| Sample | σ (population formula) |
| --- | --- |
| 01 | 13.43 |
| 02 | 11.86 |
| 03 | 11.87 |
| 04 | 13.12 |
| 05 | 13.96 |
| 06 | 11.97 |
| 07 | 13.05 |
| 08 | 9.65 |
| 09 | 15.25 |
| 10 | 12.34 |

The average is 126.5 / 10 = 12.65 ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=69|S69]]). That is below the true $\sigma$ of 15, so this is a biased estimator: on average the sample estimate does not equal the population parameter ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=71|S71]]).

> [!warning] Common confusion
> If you calculate the standard deviation of a sample using the formula for $\sigma$ and then use it to infer the standard deviation of the population the sample is from, you will tend to underestimate the true value of $\sigma$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=72|S72]]).

### The correction

The sample standard deviation is corrected for the purpose of estimation, to correct for underestimation ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=77|S77]]). The only change is in the denominator:

$$SS = \Sigma(X_i - \bar{X})^2 \qquad s = \sqrt{\frac{SS}{n-1}}$$ [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=81|S81]]

$X_i$ is each score, $\bar{X}$ is the sample mean, $SS$ is the sum of squares, $n$ is the sample size, and $s$ is the sample standard deviation. The population formula is $SS = \Sigma(X_i - \mu)^2$ and $\sigma = \sqrt{\frac{SS}{N}}$, so the boxed difference is $N$ versus $n - 1$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=81|S81]]).

The denominator is $n - 1$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=81|S81]]). Running the same ten samples through the corrected formula: [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=89|S89]]

| Sample | σ (population formula) | s (corrected formula) |
| --- | --- | --- |
| 01 | 13.43 | 16.12 |
| 02 | 11.86 | 14.23 |
| 03 | 11.87 | 14.24 |
| 04 | 13.12 | 15.75 |
| 05 | 13.96 | 16.75 |
| 06 | 11.97 | 14.39 |
| 07 | 13.05 | 15.66 |
| 08 | 9.65 | 11.58 |
| 09 | 15.25 | 18.30 |
| 10 | 12.34 | 14.81 |
| Average | 126.5 / 10 = 12.65 | 151.83 / 10 = 15.18 |

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=89|S89]])

The corrected average, 15.18, sits close to the true $\sigma$ of 15 ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=89|S89]]).

$s^2$ is an unbiased estimator of $\sigma^2$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=91|S91]]); the final slide also pairs $\bar{X}$ with $\mu$ and $s^2$ with $\sigma^2$ using a hat over the equals sign ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=92|S92]]).

### Worked sample example

The four-score data set (4, 8, 3, 1) is now treated as a sample ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=94|S94]]). The sum of squares is the same as before: $\sum(X_i - \bar{X})^2 = 26$, with $\bar{X} = 16/4 = 4$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=97|S97]]). Using the sample formula gives $s = 2.94$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=100|S100]]).

That value is an estimate of the population $\sigma$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=101|S101]]).

## Back to the examples: how variability separates them

Adding $s$ to the earlier examples shows what the means hid ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=106|S106]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=108|S108]]):

| Example | Mean | s |
| --- | --- | --- |
| Time to campus via Gilman Drive | X̄ = 15.2 | 0.9 |
| Time to campus via La Jolla Village Drive | X̄ = 14.6 | 2.9 |
| Drug A, blood pressure effect | X̄ = -6.1 | 2.0 |
| Drug B, blood pressure effect | X̄ = -5.8 | 1.2 |

([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=106|S106]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=108|S108]])

The route with the slightly longer average (Gilman Drive) has the much smaller standard deviation, and variability is how much difference to expect from score to score ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=2|S2]]). For the drugs, Drug B's smaller $s$ matches its narrower histogram. [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=106|S106]]

## Know for the exam

- [ ] Define variability and say what it tells you about a distribution ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=2|S2]]).
- [ ] Compute the range and explain why it is a weak measure ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=9|S9]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=13|S13]]).
- [ ] Define a deviation, and explain why signed deviations sum to zero ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=20|S20]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=23|S23]]).
- [ ] Compute SS, the population variance and the population standard deviation, in the five steps ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=37|S37]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=39|S39]]).
- [ ] State the symbols for population and sample ($\mu$, $\sigma$, $\bar{X}$, $s$) and which are parameters and which are statistics ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=48|S48]]).
- [ ] Define estimation, sampling error, biased and unbiased estimators ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=54|S54]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=55|S55]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=60|S60]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=61|S61]]).
- [ ] Name the four properties of estimators: consistency, efficiency, sufficiency, bias ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=59|S59]]).
- [ ] Explain why the $\sigma$ formula underestimates when applied to a sample, and how dividing by $n - 1$ corrects it ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=72|S72]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=81|S81]]).
- [ ] Compute $s$ for a small sample and interpret it as an estimate of $\sigma$ ([[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=100|S100]], [[COGS 14B Lecture 05 Slides - Measures of Variability.pdf#page=101|S101]]).
