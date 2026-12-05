# COGS 118B Lecture 07: MLE and EM Algorithm

## What this lecture is about

Often you have data and want to know which distribution produced it. Maximum likelihood estimation (MLE) picks the parameter values that make the observed data most likely under an assumed distribution type ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=1|S1]]). When the data actually come from several groups, a single distribution fits badly, the EM algorithm handles this case, a soft-clustering method for a mixture of Gaussians ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]).

## From data to a distribution

The problem: you observe data and want the distribution behind it ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=1|S1]]). Given measurements such as 17, 18, 31, 23, 25, you "guess" the parameter values so that the likelihood of observing the data you observed is maximal ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=1|S1]]).

For measurements like these, a natural assumption is a Gaussian (Normal) distribution with parameters $\mu$ and $\sigma$. The mean and spread can be computed directly from the data, with $\sum (x_i-\mu)^2 / (n-1)$ for the variance ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=1|S1]]). Here $x_i$ is the $i$-th observation, $\mu$ the mean and $n$ the number of observations.

Two kinds of algorithm are contrasted. Algorithm 1 gives a good assumption about which distribution the data follow. Algorithm 2 (EM, MLE) takes the distribution type as given and estimates its parameters ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=1|S1]]).

## MLE

> [!definition]
> **MLE**: given data and a distribution type, choose the parameters that maximize the likelihood of the observed data ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).

For independent observations the likelihood is a product over the points:

$P(\mathbf{x}) = \prod_i P(x_i)$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]])

maximized over $\theta$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]). Here $x_i$ are the data points and $\theta$ is the set of parameters of the distribution. For a Gaussian, $\theta = \{\mu, \sigma^2\}$; for another distribution, $\theta = \{\lambda\}$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]). The general maximizing formulas are not derived.

If the data are assumed to come from one Gaussian, the estimate of the mean is simply $\mu = \sum x_i / n$, the average ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).

### Worked example: the soda recipe

> [!example] Worked example: how much sugar in the soda
> A company is deciding how much sugar to put in a soda. Survey respondents give their preferred amounts (40, 35, 28, 43, 49, 39, 19, 27, 35, 15, 11, 8, 42, 38, 9, 50, 35, 20, 11, ...). The average is 28, so the company produces the soda with 28 grams of sugar, and no one likes it ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).

Why did it fail? The data are not one bell curve. Two humps are sketched, one with lower preferred sugar and one with higher, and the single-Gaussian fit places its mean at 28, in the valley between them ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).

> [!figure] Curve sketch: one wide Gaussian over two groups
> Two narrower curves (a blue one on the left, a pink one on the right) overlap a single wide red curve centred at 28, the average. The point is that $\mu = \sum x_i / n$ is the right answer only if the data really are one Gaussian. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]])
> *Schematic sketch, not real data.*

> [!warning] Common confusion
> The mean of all the data is the MLE only under a one-Gaussian assumption. If the data come from several groups, the overall mean can describe nobody. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]])

## Stepping back: two clusters

A smaller data set with two obvious groups makes the point ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=3|S3]]):

| Group | Data |
| --- | --- |
| Group 1 (Cluster 1) | 5, 3, 7, 9, 11, 5, 6, 7 |
| Group 2 (Cluster 2) | 11, 9, 17, 11, 15, 8, 7, 21 |

Pooled together, these values give a misleading single mean. The pooled data show sensitivity to a dose: we observe people behaving differently ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=3|S3]]). Once the groups are separated, each gets its own mean and standard deviation. Roughly $7 \pm 2$ for group 1 and $13 \pm 2$ for group 2 ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=3|S3]]).

### Which group does a new person belong to?

A new patient has a reaction of 8.1. How probable is 8.1 under group 2, which has $\mu = 13$ and $\sigma^2 = 4$, using the Gaussian (Normal) distribution ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=3|S3]]).

A sharper question: if 35% of the population belongs to the first group and 65% to the second, what is the probability of observing 8.1 at all? The law of total probability gives it, $P(B) = P(B|A)P(A) + P(B|\neg A)P(\neg A)$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=3|S3]]). Applied here:

$P(8.1) = P(8.1 \mid \text{group 1})\,P(\text{group 1}) + P(8.1 \mid \text{group 2})\,P(\text{group 2})$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]])

Each conditional term is a Gaussian density (group 1's and group 2's), and the weights are the group shares, 35% and 65% ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]).

## Two directions of dependence

Two facts about the groups are connected in both directions ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]):

- Given the group assignments, computing $\mu_1, \mu_2, \sigma_1, \sigma_2$ is easy. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]])
- Given $\mu_1, \sigma_1, \mu_2, \sigma_2$ and the share of points in each group, you can compute each point's probability of having come from each group. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]])

This chicken-and-egg structure is what EM alternates between.

## The mixture formula

For a point $x_i$ and two components ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]):

$P(x_i) = P(x_i \mid \theta_1)P(\theta_1) + P(x_i \mid \theta_2)P(\theta_2)$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]])

and for $k$ components ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]):

$P(x_i) = \sum_{j=1}^{k} P(x_i \mid \theta_j)\,P(\theta_j)$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]])

([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]). Here $x_i$ is the $i$-th data point, $\theta_j$ the parameters of the $j$-th group, $P(x_i \mid \theta_j)$ the probability of the point under that group's distribution, and $P(\theta_j)$ the share of the population in that group. $k$ is the number of groups.

The probability that a point belongs to a cluster is then given by Bayes' rule ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]):

$P(C_1 \mid x_i) = \frac{P(x_i \mid C_1)\,P(C_1)}{P(x_i)}$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]])

([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]), with $C_1$ the first cluster. The sketch below it shows one-dimensional points that fall in three clumps ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]).

## k-means versus EM

Two clustering approaches are set side by side ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]], [[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]):

| | k-means | EM algorithm |
| --- | --- | --- |
| Start | Random centers ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6\|S6]]) | Random parameters of the mixture distribution ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6\|S6]]) |
| Assignment | Each point goes to the closest center, so $P(C_1 \mid x_i)$ is either 0 or 1 ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6\|S6]]) | Each point gets a probability of belonging to each cluster (soft clustering) ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6\|S6]]) |
| Model | Not stated | A mixture of Gaussians ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5\|S5]]) |

EM stands for Expectation Maximization, applied here to a mixture of Gaussians ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]). The parameters are $\mu_1, \mu_2$ (means), $\sigma_1, \sigma_2$ (spreads) and $\pi_1, \pi_2$ (mixture weights) ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]).

> [!figure] Scatter sketch: k-means and an EM mixture on the same kind of data
> On the left, k-means shows points with two centers $C_1$ and $C_2$. On the right, EM shows two Gaussian blobs with means $\mu_1$, $\mu_2$ and spreads $\sigma_1$, $\sigma_2$, where the mixture weights are $P(C_1) = \pi_1 = 1/4$ and $P(C_2) = \pi_2 = 3/4$. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]])

> [!definition]
> **Mixture weight** $\pi_j = P(C_j)$: the overall probability that a randomly chosen point comes from cluster $j$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]).

### Two probabilities not to mix up

Two different quantities appear, and both are labeled ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]):

1. $P(C_1 \mid x_i)$ is the probability that $x_i$ belongs to cluster $C_1$, equivalently that $x_i$ was generated by $C_1$. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]])
2. $P(x_i \mid C_1)$ is the probability density that $x_i$ will be generated by $C_1$, given $C_1$, that is, that $x_i$ will come out of that Gaussian. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]])

> [!warning] Common confusion
> $P(C_1 \mid x_i)$ and $P(x_i \mid C_1)$ are not the same. The first goes from a point to a cluster; the second goes from a cluster to a point. Bayes' rule converts one to the other ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]).

The share of the population in a cluster is the sum of the memberships ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]):

$P(C_1) = \frac{P(C_1 \mid x_1) + P(C_1 \mid x_2) + \dots + P(C_1 \mid x_n)}{n}$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]])

The memberships are added and divided by $n$ to give this share ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]).

## The EM loop

### Step 1: random start

Start with random parameters and mixture weights ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]).

### Step 2: compute each point's membership (Expectation)

For each point, compute how likely it is to belong to cluster 1 ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]):

$P(C_1 \mid x_i) = \frac{P(x_i \mid C_1)\,P(C_1)}{P(x_i \mid C_1)\,P(C_1) + P(x_i \mid C_2)\,P(C_2)}$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]])

([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]). Here $P(C_1) = \pi_1$ is the mixture weight. To compute $P(x_i \mid C_1)$ you need $\mu_1, \sigma_1$: it is a guess made with the Normal distribution formula, a measure of how far the point is from the mean in standard deviations ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]). Example values are $P(x_i \mid C_1) = 0.3$ and $P(x_i \mid C_2) = 0.45$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]).

### Step 3: update the parameters from the memberships (Maximization)

Each point has a "blue part" and a "red part": the blue part of the $i$-th point is $P(C_2 \mid x_i)$ and the red part is $P(C_1 \mid x_i)$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]). The new mean of cluster 2 adds up the blue part of all points, weighting each point by its blue weight, over the total blue mass:

$\mu_2 = \frac{\sum_{i=1}^{n} P(C_2 \mid x_i)\, x_i}{\sum_{i=1}^{n} P(C_2 \mid x_i)}$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]])

The denominator is the collected "mass" of blue, since each $P(C_2 \mid x_i)$ is the tiny blue part in each point ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]). The spread and weight follow the same pattern ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]):

$\sigma_2 = \frac{\sum P(C_2 \mid x_i)(x_i - \mu_2)^2}{\sum P(C_2 \mid x_i)} \qquad \pi_2 = \sum_{i=1}^{n} P(C_2 \mid x_i)$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]])

The $\pi_2$ here is a bare sum over $i = 1$ to $n$ (([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]])), not normalized by $n$. Elsewhere $P(C_1)$ is the sum divided by $n$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]]), so the weight is written two ways, and the difference is not reconciled.

Compare with plain k-means, where each cluster's mean is the average of the points in it ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]):

$\mu = \frac{\sum_{i=1}^{n} (x_i \in C_1)\, x_i}{\sum_{i=1}^{n} (x_i \in C_1)}$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]])

([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]). In k-means the indicator is 0 or 1. In EM, the indicator is replaced by the fractional membership $P(C_2 \mid x_i)$.

> [!example] Worked example: reading the update
> A point that is mostly blue contributes most of its value to $\mu_2$ and adds most of a unit to the blue mass in the denominator; a point that is mostly red barely moves $\mu_2$. The mean of the cluster is therefore a weighted average of all points, not an average of a hard subset ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]).

### Step 4: repeat

With new parameters, recompute the memberships, then the parameters again. The memberships come first in each round and the parameter updates second, which is the E and M of the algorithm's name ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]], [[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]). How many rounds to run, and when to stop, is not stated.

```mermaid
flowchart LR
    A["Random parameters and mixture"] --> B["P(C1 | x_i) for every point"]
    B --> C["Update mu, sigma, pi from the weighted points"]
    C --> B
```

The loop is drawn from the steps on [[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]] and [[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]].

The $P(x_i \mid C_1)$ term is the pdf of the cluster's Gaussian evaluated at $x_i$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]), and the full Bayes expression is $P(C_1 \mid x_i) = \frac{P(x_i \mid C_1)P(C_1)}{P(x_i)}$ with the denominator expanded as the sum over both clusters.

## Clusters of different shape

The final slide has no text, only a tight cluster of red points and a larger, stretched ellipse of blue points, overlapping the ellipse's upper end ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=8|S8]]).

> [!figure] Scatterplot: a small round cluster inside a large elongated one
> A small circular group of red points sits at one end of a large, tilted elliptical group of blue points. The slide carries no explanation. ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=8|S8]])

## Know for the exam

- [ ] State what MLE does: choose the parameters that maximize the likelihood of the observed data, given the distribution type ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).
- [ ] Write the likelihood as a product over data points, and name the parameters $\theta$ for a Gaussian ($\mu, \sigma^2$) ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).
- [ ] Explain why one overall mean fails for two-group data (the soda example) ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=2|S2]]).
- [ ] Use the law of total probability to get $P(x)$ for a two-group mixture, and write the $k$-group sum ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=4|S4]]).
- [ ] Distinguish $P(C_1 \mid x_i)$ from $P(x_i \mid C_1)$ and apply Bayes' rule to get the first ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=5|S5]], [[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]).
- [ ] Describe the EM loop: random start, membership step, weighted update of $\mu$, $\sigma$, $\pi$ ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]], [[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=7|S7]]).
- [ ] Compare k-means (hard 0 or 1 assignment) with EM (soft clustering) ([[COGS 118B Lecture 07 Slides - MLE and EM Algorithm.pdf#page=6|S6]]).
