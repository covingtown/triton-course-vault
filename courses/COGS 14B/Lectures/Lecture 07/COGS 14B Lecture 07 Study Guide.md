# COGS 14B Lecture 07: The Normal Distribution and Z-Score Practice

## What this lecture is about

The normal distribution, also called the Gaussian distribution, is a bell-shaped curve with a formula involving $\mu$ and $\sigma$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=3|S1.3]]). The Z distribution is the version with $\mu = 0$ and $\sigma = 1$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=4|S1.4]]), and its areas are tabulated in the Unit Normal Table ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=16|S1.16]]). Those areas answer how large a proportion falls in a region ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=10|S1.10]]) and, in the backward direction, which score cuts off a given proportion ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=2|S2.2]]). The p-value is introduced here too ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=12|S2.12]]), and practice with the Unit Normal Table fills the last deck ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=29|S3.29]]).

## The normal distribution

The normal distribution, also called the Gaussian distribution, has the density

$$\frac{1}{\sqrt{2\pi\sigma^2}}\,e^{-\frac{(X-\mu)^2}{2\sigma^2}}$$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=3|S1.3]])

where $X$, $\mu$ and $\sigma$ appear in the density formula ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=3|S1.3]]). Not explained in lecture: what each symbol in the formula means.

> [!definition]
> The **Z distribution** (also called the **unit normal distribution**) is the normal distribution with $\mu = 0$ and $\sigma = 1$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=4|S1.4]]).

0.50 of the area under the curve lies on each side of the mean ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=5|S1.5]]).

### The area bands

Cut the Z distribution at whole standard deviations and the areas are the proportions shown; they are approximate ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=7|S1.7]]).

```mermaid
xychart-beta
    title "Area Under The Curve (bands left to right)"
    x-axis ["band 1", "band 2", "band 3", "band 4", "band 5", "band 6"]
    y-axis "Area" 0 --> 0.4
    bar [0.02, 0.14, 0.34, 0.34, 0.14, 0.02]
```

([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=7|S1.7]])

The same distribution can carry raw scores on a second axis. A raw-score axis (62.5, 70, 77.5, 85, 92.5, 107.5, 115, 122.5, 130, 137.5) lines up under z-values from -2.5 to 2.5 in steps of .5 ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=9|S1.9]]). The problems below use $\mu = 100$ and $\sigma = 15$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=12|S1.12]]).

> [!figure] Curve with two axes: raw scores X above, z-scores Z below
> One bell curve is labeled twice. The X axis runs 62.5 to 137.5 and the Z axis runs -2.5 to 2.5 with $\mu = 0$ and $\sigma = 1$; each raw-score tick sits under a z tick. ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=9|S1.9]])

## Finding the area under the curve

A raw-score question is the same question as a z-score question. $p(X > 100)$ with $\mu = 100$ is $p(z > 0)$, which is 0.50 ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=11|S1.11]]). $p(85 < X < 115)$ is $p(-1 < z < 1)$: two bands of 0.34 give 0.68 total ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=12|S1.12]]).

The procedure ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=15|S1.15]]):

1. Sketch the distribution.
2. Shade in the area to be found.
3. Restate the problem in terms of z.
4. Use known proportions to find the area.

On the practice deck, step 4 reads "Use proportions from Unit Normal Table to find area in shaded region" ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=13|S3.13]]).

### Worked example: $p(X < 115)$

With $\mu = 100$ and $\sigma = 15$, $X = 115$ is $z = 1$. The area below it is the half below the mean (0.50) plus the band from 0 to 1 (0.34), for a total of 0.84 ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=14|S1.14]]). The poll on this problem lists .16, .50, .34, .84 and .68, and the marked answer is .84 ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=13|S1.13]]).

> [!warning] Common confusion
> .34 is the area between the mean and z = 1, not the area below it. "Less than" includes the whole lower half, so add the 0.50 ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=14|S1.14]]).

### Worked example: $p(70 < X < 85)$

This is $p(-2 < z < -1)$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=17|S1.17]]). The area between the mean and z = -2 is .48 and between the mean and z = -1 is .34; the strip between them is .14 ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=19|S1.19]]), so $p(-2 < z < -1) = .14$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=20|S1.20]]).

## The Unit Normal Table

The table lists, for each z, three proportions: the **body** (the larger section), the **tail** (the smaller section), and the area between the mean and z. Negative z-scores use the same proportions as positive ones ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=27|S1.27]]). The three rows used so far:

| z | Proportion in Body | Proportion in Tail | Proportion between mean and Z |
| --- | --- | --- | --- |
| 0 | .50 | .50 | .00 |
| ± 1 | .84 | .16 | .34 |
| ± 2 | .98 | .02 | .48 |

([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=16|S1.16]])

The full printed table carries four decimals: z = 0.00 gives .5000, .5000, .0000; z = 1.00 gives .8413, .1587, .3413; z = 2.00 gives .9772, .0228, .4772 ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=7|S3.7]]).

> [!figure] Photo: pages of the Unit Normal Table (textbook Appendix B)
> A stack of table pages, each listing z in the left column with the proportion in the body, the proportion in the tail, and the proportion between the mean and z. ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=27|S1.27]])

## From a raw score to a z-score

To use the table, convert a raw score to z ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=24|S1.24]]):

$$z_i = \frac{X_i - \mu}{\sigma}$$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=24|S1.24]])

where $X_i$ is the raw score, $\mu$ the mean and $\sigma$ the standard deviation ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=24|S1.24]]).

> [!example] Worked example: $p(X > 110)$ with $\mu = 100$, $\sigma = 15$
> 1. Convert: $z_i = \frac{110-100}{15} = \frac{10}{15} = \frac{2}{3} = .667$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=24|S1.24]]).
> 2. Restate: $p(X > 110)$ becomes $p(z > .667)$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=25|S1.25]]).
> 3. Look up the tail for z = .667: $p(z > .667) = .253$, so $p(X > 110) = .253$ ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=11|S3.11]], [[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=12|S3.12]]).

The poll on this conversion offers z = 0.667, 1, 6.667, -0.667 and 1.5; the marked answer is $z = (10 \div 15) = 0.667$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=23|S1.23]]).

> [!warning] Common confusion
> Divide the distance from the mean by $\sigma$ (15). The poll's wrong options include 100 ÷ 15 and 15 ÷ 10, and one with the sign flipped (-10 ÷ 15) ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=23|S1.23]]).

### A range that straddles an off-grid boundary: $p(77.5 < X < 92.5)$

Convert each boundary. For $X = 92.5$: $z_i = \frac{92.5-100}{15} = \frac{-7.5}{15} = -0.5$ ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=15|S3.15]]). The other boundary, 77.5, gives -1.5, so the problem is $p(-1.5 < z < -.5)$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=1|S2.1]], [[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=16|S3.16]]).

The table gives:

| z | Proportion in Body | Proportion in Tail | Proportion between mean and Z |
| --- | --- | --- | --- |
| -0.5 | .6915 | .3085 | .1915 |
| -1.5 | .9332 | .0668 | .4332 |

([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=17|S3.17]])

The area between -1.5 and -.5 is a difference of two table entries, and there are three equivalent ways to take it. Each gives about .24 ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=20|S3.20]]):

| Route | Subtraction | What it removes |
| --- | --- | --- |
| Mean-to-z areas | .4332 - .1915 | the inner strip (mean to -.5) from the outer strip (mean to -1.5) ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=20\|S3.20]]) |
| Body areas | .9332 - .6915 | the smaller body from the larger body ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=20\|S3.20]]) |
| Tail areas | .3085 - .0668 | the smaller tail from the larger tail ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=20\|S3.20]]) |

In the poll on this problem, options B (0.4332 - 0.1915), C (0.9332 - 0.6915) and D (0.3085 - 0.0668) are marked ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=19|S3.19]]).

> [!figure] Shaded curves: three subtractions that give the same strip
> Three rows of curves, each a subtraction that ends in the same shaded strip labeled .24. Row 1 shows .43 minus .19; row 2 shows .93 minus .69; row 3 shows .31 minus .07. ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=20|S3.20]])

> [!warning] Common confusion
> Do not subtract entries from different columns. The poll's wrong options mix columns (for example .9332 - .0668 pairs a body with a tail), which does not isolate the strip ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=18|S3.18]]).

### Table-lookup practice

- The proportion between the mean and z = 0.67 is .2486, read from the column for the area between the mean and z; the marked answer among 0.7486, 0.2514 and 0.2486 is 0.2486 ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=23|S3.23]]). The other options are the body (.7486) and the tail (.2514) for the same row ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=22|S3.22]]).
- "Less than 0.65 standard deviations from the mean" means both sides of the mean. The mean-to-z area at 0.65 is .2422, and doubling it for both sides gives .4844 ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=29|S3.29]]). The marked answer is 0.4844, not .2422 ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=25|S3.25]]).

## From area back to a raw score

The same machinery runs backward. The question "$p(X > ?) = .20$" gives the area and asks for the boundary ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=2|S2.2]]). The procedure ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=10|S2.10]]):

1. Sketch the distribution.
2. Shade in the approximate area to be found.
3. Use proportions from the Unit Normal Table to find the z-boundaries.
4. Restate the problem in terms of X.

> [!example] Worked example: $p(X > ?) = .20$ with $\mu = 100$, $\sigma = 15$
> 1. Restate in z: $p(z > ?) = .20$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=4|S2.4]]).
> 2. The table gives $p(z > .84) = .20$, so $z = .84$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=6|S2.6]]).
> 3. Convert back with $X_i = \mu + z_i\sigma$: $X_i = 100 + .84(15)$, so $X_i = 100 + 12.6$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=8|S2.8]]).
> 4. Result: $p(X > 112.6) = .20$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=9|S2.9]]).

Here $X_i$ is the raw score, $\mu$ the mean, $z_i$ the z-score and $\sigma$ the standard deviation ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=8|S2.8]]).

## The p-value

> [!definition]
> A **p-value** describes how extreme a score is in a distribution: it is the proportion of the distribution more extreme than a given score ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=12|S2.12]]).

- A **one-tailed p-value** is the proportion of the distribution more extreme in one tail ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=12|S2.12]]).
- A **two-tailed p-value** is the proportion more extreme in both tails ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=14|S2.14]]).

For $X = 112.6$ (or $z = 0.84$) the one-tailed p-value is 0.20, matching $p(X > 112.6) = .20$ and $p(z > .84) = .20$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=13|S2.13]]). Adding the mirror-image tail, $p(z < -0.84)$, gives a two-tailed p-value of 0.40 ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=15|S2.15]]).

### Normal approximation to the binomial

The number of heads in 100 coin flips is approximated by a normal distribution with $\mu = 50$ heads and $\sigma = 5$ heads. Getting 60 heads is $z = 2$, so the one-tailed p-value is $p(\text{Heads} > 60) = p(Z > 2)$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=16|S2.16]]). Here the one-tailed p-value is 0.0228 and the two-tailed p-value is 0.0456 ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=18|S2.18]]).

> [!figure] Normal curve: number of heads out of 100 coin flips
> A bell curve centered on 50 heads, with X marked 40 to 60 and Z marked -2.5 to 2.5. The right tail beyond 60 heads (z = 2) is shaded, showing the one-tailed p-value. ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=16|S2.16]])

## The limit: the data must be normal

The proportions from the table are correct only for normally distributed data ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=19|S2.19]]). The closing slides compare two quiz-score histograms plotted on a numeric axis, each with a normal curve over it: Quiz 1 has $\mu = 10.5$ and $\sigma = 3$, Quiz 2 has $\mu = 13.5$ and $\sigma = 1.5$ ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=20|S2.20]]). The interpretation is not given.

> [!figure] Histograms: two quiz-score distributions with normal curves overlaid
> Quiz 1 (axis from -1.5 to 1.5, frequency axis up to 12) and Quiz 2 (axis from -5 to 1) each show gray bars with a curve drawn over them; the curves and bars do not line up closely in either. Not explained in lecture. ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=20|S2.20]])

## Know for the exam

- [ ] State the four steps for finding area under the normal curve: sketch, shade, restate in z, use the table ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=15|S1.15]]).
- [ ] State the four steps for finding a score from an area: sketch, shade, find z-boundaries from the table, restate in X ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=10|S2.10]]).
- [ ] Convert a raw score to z with $z_i = \frac{X_i-\mu}{\sigma}$ and back with $X_i = \mu + z_i\sigma$ ([[COGS 14B Lecture 07 Slides - Normal Distribution.pdf#page=24|S1.24]], [[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=8|S2.8]]).
- [ ] Read body, tail and mean-to-z proportions from the Unit Normal Table, including for negative z ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=17|S3.17]]).
- [ ] Find the area between two z-values by subtracting table entries from the same column ([[COGS 14B Lecture 07 Slides - Z-Scores Practice.pdf#page=20|S3.20]]).
- [ ] Define a p-value, and distinguish one-tailed from two-tailed ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=14|S2.14]]).
- [ ] Remember that the proportions apply only to normally distributed data ([[COGS 14B Lecture 07 Slides - Z-Score Exercises.pdf#page=19|S2.19]]).
