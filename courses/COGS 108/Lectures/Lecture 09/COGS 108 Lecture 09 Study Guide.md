# COGS 108 Lecture 09: Inferential Stats and ANOVA

## What this lecture is about

The question is what to do when data are not normally distributed or when you have more than two groups: ANOVA for several groups at once ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=2|S2]]), rank-based tests for data that are ordinal or oddly shaped ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=5|S5]]), a transform that can rescue some skewed data ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=13|S13]]), and a test that compares whole distributions ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=15|S15]]). The second half moves to geospatial data, where the question is whether points on a map are clustered, and Monte Carlo simulation supplies the null distribution ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]], [[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=28|S28]]).

## ANOVA: more than two groups

A t-test compares two groups. ANOVA goes "beyond pairwise testing" and keeps the same assumptions as the t-test ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=2|S2]]).

The motivating picture is dog weight. Pooled together, the weights are "pretty clearly not a single normal distribution," but they may be "a bunch of normals slammed together," one per group (here, per breed) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=2|S2]]).

> [!figure] Curve diagram: a bumpy pooled distribution against two overlapping normals
> The left panel is a bumpy, multi-peaked distribution of dog weight with the labels V(Y), V[E(Y|X_i)], E[V(Y|X_i)] and V(Y|X_i). The right panel overlays two red and blue normal-looking curves. The point is that one lumpy distribution can be a bunch of normals slammed together. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=2|S2]])

Grouping by breed is the very good fit case: the pooled distribution is drawn beside one narrower distribution per breed ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=3|S3]]). Two weaker groupings are named for contrast: No fit is young vs old and short-haired vs long-haired, and Fair fit is pet vs working breed and less athletic vs more athletic ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=3|S3]]).

> [!figure] Distribution diagram: ANOVA fit by dog breed
> One tall pooled distribution of Y on the left, labelled with V(Y), V[E(Y|X_i)], E[V(Y|X_i)] and E(Y) = E(E(Y|X_i)), and a narrow distribution V(Y|X_1) to V(Y|X_4) for each group, with group means E(Y|X_1) to E(Y|X_4). The caption reads Figure 3, ANOVA, very good fit. Unlabeled hatched distributions at X5 and X6 and a "..." between X2 and X3 are also drawn. Two smaller inset diagrams are captioned "No fit" and "Fair fit". ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=3|S3]])

These symbols are only labels on the diagram. How they combine into the ANOVA test statistic is not explained in lecture. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=3|S3]])

## Non-parametric statistics and rank transforms

When a distribution is not normal, you can replace each value by its rank. The examples are Beta distributions with many different shapes (several values of alpha and beta); after ranking, every one of them becomes the same flat "rank distribution," with height 1/(b - a) between the lowest and highest rank ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=4|S4]], [[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=5|S5]]).

> [!figure] PDF plots: many Beta shapes become one flat rank distribution
> Left: five Beta probability density curves on 0 to 1 (alpha = beta = 0.5; alpha = 5, beta = 1; alpha = 1, beta = 3; alpha = 2, beta = 2; alpha = 2, beta = 5), marked Lowest, Middle, Highest. Right: a rectangle of height 1/(b - a) between a and b, labelled "Rank distribution". ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=5|S5]])

> [!definition] Rank transform
> Data are transformed from their quantitative value to their rank, for example 1, 4.5, 6.6, 9.2 becomes 1, 2, 3, 4. Quantitative data become ordinal data ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=6|S6]]).

> [!definition] Ordinal data
> Categorical data where the variables have a natural order ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=6|S6]]).

Ranking is especially helpful when the data have a ranking but no clear numerical interpretation, such as movie reviews ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=6|S6]]).

### Wilcoxon rank-sum test (Mann-Whitney U)

This test decides whether two independent samples were selected from the same population, with the same distribution. It resembles the t-test but does not require normal distributions, and it tests the median ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=8|S8]]).

- Assumptions: the observations in each group are independent of one another, and the responses are ordinal ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=8|S8]]).
- $H_o$: the distributions of both populations are equal. $H_a$: the distributions are not equal ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=8|S8]]).

The example is a clinical trial asking whether the number of shortness-of-breath episodes differs between placebo and treatment ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=9|S9]]). The procedure:

1. Participants record the number of episodes they have ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=9|S9]]).
2. Episodes from both groups are combined, sorted and ranked, then the ranks are re-sorted into separate samples (placebo vs. treatment) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=9|S9]]).
3. Carry out the statistical test ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=9|S9]]).

The episode counts for the five participants in each group are below ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=11|S11]]):

| Placebo | New Drug |
| --- | --- |
| 7 | 3 |
| 5 | 6 |
| 6 | 4 |
| 4 | 2 |
| 12 | 1 |

The sums of ranks are Placebo = 37 and New Drug = 18 ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=11|S11]]). The Total Sample and Ranks columns of this table are left blank.

> [!figure] Histogram: number of episodes in the combined trial sample
> Bars of height 1 at 1, 2, 3, 5, 7 and 12 episodes and height 2 at 4 and 6 episodes, with nothing at 8 to 11. It shows that one participant (12 episodes) sits far above the rest. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=10|S10]])

The test statistic for sample A is

$$U_A = n_a n_b + \frac{n_a(n_a+1)}{2} - T_A$$ ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]])

where $n_a$ is the number of elements in group A, $n_b$ is the number of elements in group B, $T_A$ is the observed sum of ranks for sample A, and the part $n_a n_b + \frac{n_a(n_a+1)}{2}$ is the maximum possible value of $T_A$ ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]]).

For the trial, $U_{Placebo} = 3$ and $U_{treatment} = 22$. U ranges from 0 up to $n_1 * n_2$, from complete separation to no separation of the groups ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]]).

> [!example] Worked example
> The sum of ranks for the placebo is 37 ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=11|S11]]). Put it in the formula as $T_A$ with both groups of size 5: $U_{Placebo} = 5 \cdot 5 + \frac{5(5+1)}{2} - 37 = 3$, which matches the $U_{Placebo} = 3$ given for the trial ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]]). The same arithmetic with the New Drug rank sum of 18 gives $25 + 15 - 18 = 22$, the given $U_{treatment}$ ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]]).

**Decision rule:** reject the null if U is small ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]]). Under $H_o$, low and high scores are approximately evenly distributed in the two groups; under $H_a$ they are not, with the cutoff written as U <= 2 ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]]).

## Why not rank everything?

Anything with ordinality can be rank-transformed, so why use Student's t at all? Because the rank transform loses statistical power, and so does the lack of strong distributional assumptions in the test ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=13|S13]]).

Other transforms instead force a non-normal variable toward normal, after which the usual normal-based tests apply. The log transform is the example, written `log_data = np.log(data+1)` ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=13|S13]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=14|S14]]). It has a limit: it works for right-skewed data but does not eliminate left skewness ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=14|S14]]).

> [!figure] Histograms: log transform on left-skewed and right-skewed data
> Top row: a left-skewed histogram and its log-transformed version, still left-skewed, marked with a red X and the caption that the log transform does not eliminate skewness. Bottom row: a right-skewed histogram that becomes roughly bell-shaped after the log, marked with a green check and the caption that the log transform works for right-skewed data. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=14|S14]])

## Kolmogorov-Smirnov (KS) test

The KS test compares cumulative distributions regardless of their form: find the maximum difference between the CDFs ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=15|S15]]). It tests whether a sample is drawn from a given distribution, and whether two samples are drawn from the same distribution ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=15|S15]]).

> [!figure] Step plot: two empirical CDFs with the maximum gap marked
> Two stepped cumulative-probability curves (red and blue) over X from -4 to 4, with a double-headed arrow at the point where they are farthest apart vertically. That arrow is the quantity the test looks for. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=15|S15]])

## Geospatial statistical inference

For point data on a map, the question is whether the observed pattern differs from one made by an independent random process (IRP), also called complete spatial randomness (CSR) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]]). CSR satisfies two conditions ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]]):

1. Any event has equal probability of being in any location (a 1st order effect). ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]])
2. The location of one event is independent of the location of another (a 2nd order effect). ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]])

The question of what a null distribution is is posed here ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]]) and answered through the Monte Carlo steps below ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=28|S28]], [[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=29|S29]]).

The running questions are whether countries with a high conflict index score are geographically clustered, and whether the Walmarts in Massachusetts are the result of CSR, with $H_o$: distributed randomly (yes CSR) and $H_a$: NOT distributed randomly (no CSR) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=27|S27]]). The map of conflict scores is on ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=18|S18]]). Which metrics the inference is done on is the framing question ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=17|S17]]); the next sections give them.

> [!figure] Choropleth map: conflict index score by African country
> A map of Africa shaded in five classes from the lightest class, under 500, through 501 to 1000, 1001 to 2000 and 2001 to 3000, to the darkest class, 3001 to 5300. The darkest countries (3001 - 5300) include Egypt, Sudan and Congo. It sets up the clustering question. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=18|S18]])

### Density metrics

Three ways to measure how points are distributed relative to the study space ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=19|S19]], [[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=20|S20]], [[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=21|S21]]):

- **Global point density** is the ratio of observed number of points to the study region's surface area ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=19|S19]]).
- **Quadrat density (local)**: the surface is divided and point density is calculated within each quadrat. Quadrat number and shape change the estimate, and it suffers from MAUP ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=20|S20]]).
- **Kernel density (local)**: point density is calculated within sliding windows (window size = kernel). The kernel changes the estimate, but this is less susceptible to MAUP ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=21|S21]]).

> [!figure] Scatterplot: 20-point study region used for the density examples
> Points scattered across a 0 to 10 by 0 to 10 square, with several close pairs on the right side. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=19|S19]])

> [!figure] Heat grid: basic kernel density on a 10 by 10 grid
> A grid over the same points where each cell is labelled with its local density, from 0.00 up to a peak of 0.56 near x = 5 to 6, y = 1 to 2, and 0.44 in the cells around it; the right edge near y = 7 to 9 is 0.33 to 0.44. The legend is "Basic Kernel", 0.0 to 0.5. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=22|S22]])

### Modeling with a Poisson point process

The density-based model describes how points are distributed relative to the study space ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]]):

$$\lambda(i) = e^{\alpha+\beta Z(i)}$$ ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]])

- $\lambda(i)$ is the modeled intensity at location $i$. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]])
- $e^{\alpha}$ is the base intensity when the covariate is zero. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]])
- $e^{\beta}$ is the multiplier by which the intensity increases (or decreases) for each 1 unit increase in the covariate. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]])
- $Z(i)$ stands for the covariate at location $i$, which is not separately defined in lecture ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]]).

The Poisson distribution models events in fixed intervals, given a known average rate and independent occurrences; the drive-through example is the number of visitors each minute ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=24|S24]]).

> [!example] Worked example: Starbucks and population density in Massachusetts
> The model is $\text{Starbucks density}(i) = e^{\alpha+\beta\, \text{population}(i)}$. The fitted values are $\alpha = -18.966$ (at a given population density of 0), so $e^{-18.966} = 5.80 \times 10^{-9}$ cafes per square meter, and $\beta = 0.00017$, so $e^{0.00017}$ or 1.00017 is the multiplier per 1 unit of population density ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=25|S25]]). The fitted curve stays near zero at low population and climbs steeply toward 50000 and beyond ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=26|S26]]).

> [!figure] Map and curve: Starbucks locations over population density
> A map of Massachusetts shaded by population density from $10^1$ to $10^5$ with Starbucks points that crowd into the dense cluster on the east side of the map ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=25|S25]]). A second slide plots the fitted intensity lambda(pop) against pop (ticks at 0, 10000, 30000 and 50000, with the curve continuing past 50000) as a curve that is flat at first and then rises sharply, with a shaded band that widens as pop grows ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=26|S26]]).

## Monte Carlo simulation: building a null distribution

A Monte Carlo simulation makes an empirical null distribution ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=28|S28]]):

```mermaid
flowchart TD
    A["1. Postulate a null hypothesis Ho"] --> B["2. Simulate many draws from the postulated process and compute a statistic on each one"]
    B --> C["3. Calculate the p-value of the real observed data in comparison to the simulated null distribution"]
```
([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=28|S28]])

For the Walmart question: the postulated process is CSR; the simulated realizations each get a statistic such as the mean distance to nearest neighbor; the observed pattern is then compared with the simulated ones to judge whether it is a likely realization of the hypothesized process ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=29|S29]]).

### Average nearest neighbor (ANN)

ANN is a distance-based method: how the points are distributed relative to one another ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=30|S30]]). For the 20-point example each point's nearest neighbor is listed, and ANN = 1.52 units ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=30|S30]]).

| From | To | Distance | From | To | Distance |
| --- | --- | --- | --- | --- | --- |
| 1 | 9 | 2.32 | 11 | 20 | 2.55 |
| 2 | 10 | 2.43 | 12 | 20 | 2.39 |
| 3 | 8 | 0.81 | 13 | 4 | 1.85 |
| 4 | 19 | 1.56 | 14 | 13 | 2.67 |
| 5 | 6 | 1.05 | 15 | 12 | 3.58 |
| 6 | 7 | 0.3 | 16 | 18 | 0.29 |
| 7 | 6 | 0.3 | 17 | 9 | 0.37 |
| 8 | 3 | 0.81 | 18 | 16 | 0.29 |
| 9 | 17 | 0.37 | 19 | 4 | 1.56 |
| 10 | 2 | 2.43 | 20 | 12 | 2.39 |

([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=30|S30]])

### Reading the p-value from the simulation

The p-value is p = # more extreme / # simulations. The Walmart result is p = (319 + 1) / (1000 + 1), which is p = 0.32 ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=31|S31]]).

> [!figure] Histogram: simulated average nearest-neighbor distances with the observed value marked
> A bell-shaped histogram of average distance to nearest neighbor (m) from 1000 simulations, with x-axis ticks at 10000, 12000, 14000 and 16000, and a red vertical line marking the observed value (no number is printed for it). ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=31|S31]])

> [!warning] Common confusion
> The histogram is the distribution of ANN generated under the null hypothesis, not under the alternative. The simulation draws many realizations of the postulated null process and computes the statistic on each, so its output is the null distribution of the statistic ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=28|S28]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=29|S29]]).

### Beyond one statistic: ANN by neighbor order

You can plot ANN for the first closest point, then the second closest, and so forth ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=33|S33]]). The resulting curve of ANN against neighbor order gives insight into the underlying spatial relationship, and the definition of the study space affects the measure ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=34|S34]]).

> [!figure] Line plot: ANN against neighbor order
> ANN is plotted against order (ticks at 5, 10 and 15) and rises steadily as the order increases; the order-1 value is the ANN = 1.52 units of the earlier slide. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=33|S33]])

> [!figure] Scatterplot and point patterns: ANN vs neighbor order for three patterns
> Three curves (black lowest, blue in the middle with a jump near order 10, red highest) sit above three boxes of points: one tight cluster, two separate clusters, and a widely spread pattern. Which curve belongs to which box is not labelled. ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=34|S34]])

## Know for the exam

- [ ] Explain when ANOVA is used instead of pairwise t-tests and what assumptions it shares with the t-test ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=2|S2]])
- [ ] Define rank transform and ordinal data, and say why ranking helps when there is no clear numerical meaning ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=6|S6]])
- [ ] State the Mann-Whitney U test's purpose, assumptions, $H_o$ and $H_a$ ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=8|S8]])
- [ ] Compute $U_A$ from group sizes and a rank sum, and say that a small U leads to rejecting the null ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=12|S12]])
- [ ] Say why rank-based tests are not used all the time (lost power) and which skew the log transform fixes ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=13|S13]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=14|S14]])
- [ ] Describe what the KS test measures and the two questions it answers ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=15|S15]])
- [ ] State the two CSR conditions and the null and alternative for the Walmart question ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=16|S16]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=27|S27]])
- [ ] Contrast global, quadrat and kernel density, including MAUP ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=19|S19]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=20|S20]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=21|S21]])
- [ ] Read the Poisson point process formula and interpret $e^{\alpha}$ and $e^{\beta}$ ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=23|S23]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=25|S25]])
- [ ] List the three Monte Carlo steps and compute a p-value as # more extreme / # simulations (the Walmart example adds 1 to each: (319 + 1) / (1000 + 1)) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=28|S28]]) ([[COGS 108 Lecture 09 Slides - Inferential Stats and ANOVA.pdf#page=31|S31]])
