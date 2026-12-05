# COGS 14B Lecture 04: Central Tendency

## What this lecture is about

Central tendency answers the question of where the middle of a distribution is ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=2|S2]]). Three measures answer it in different ways: the mean, the median and the mode ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=4|S4]]). You learn how to calculate each one, including the summation notation behind the mean, and how to choose among them depending on the scale of measurement and the shape of the data ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=37|S37]]).

## Where is the middle?

A distribution can be summarized by a single value near its center, and different distributions make "the middle" harder or easier to pin down. A skewed histogram and a two-peaked histogram each raise the question of which score deserves to be called the middle ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=2|S2]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=3|S3]]). The three typical measures of central tendency are the mean, the median and the mode ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=4|S4]]).

## The mean

The mean has its own symbol depending on whether you describe a population or a sample ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=5|S5]]).

| | Symbol | Read as |
| --- | --- | --- |
| Population | $\mu$ | "mu", pronounced "mew" ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=5\|S5]]) |
| Sample | $M$ or $\overline{X}$ | "M" or "X bar" ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=5\|S5]]) |

In words, the mean is the sum of scores divided by the number of scores ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=6|S6]]). In symbols, the population version is:

$$\mu = \frac{\Sigma X}{N}$$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=7|S7]])

$\mu$ is the population mean, $\Sigma X$ is the sum of the scores, and $N$ is the number of scores ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=7|S7]]). The sample version uses the same recipe with different symbols ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=19|S19]]):

$$\overline{X} = \frac{\Sigma X_i}{n}$$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=19|S19]])

Here $\overline{X}$ is the sample mean, $\Sigma X_i$ is the sum of the scores, and $n$ is the number of scores in the sample. The population formula on the same slide is $\mu = \frac{\Sigma X_i}{N}$, with a capital $N$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=19|S19]]).

### Summation notation

The symbol $\Sigma$ means "take the sum of" ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=8|S8]]). To work with it, you need an index. Each score in a list is labeled with an index number $i$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=10|S10]]).

| Index (i) | X |
| --- | --- |
| 1 | 8 |
| 2 | 6 |
| 3 | 7 |
| 4 | 9 |

([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=10\|S10]])

With these scores, $\Sigma X_i = X_1 + X_2 + X_3 + X_4$, so $\Sigma X = 30$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=10|S10]]).

The order of operations matters when squares are involved. Two expressions look alike but differ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=14|S14]]):

- **Sum of squares:** square each score first, then add. $\Sigma(X_i^2) = X_1^2 + X_2^2 + X_3^2 + X_4^2 = 8^2 + 6^2 + 7^2 + 9^2 = 230$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=11|S11]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=12|S12]]).
- **Square of the sum:** add first, then square. $(\Sigma X_i)^2 = (8 + 6 + 7 + 9)^2 = 900$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=13|S13]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=14|S14]]).

> [!warning] Common confusion
> $\Sigma(X_i^2) = 230$ and $(\Sigma X_i)^2 = 900$ are different numbers for the same four scores. Parentheses tell you whether to square before or after summing ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=14|S14]]).

A more precise form also exists, $\Sigma X_i \equiv \sum_{i=1}^{4} X_i$, with the starting and ending index written above and below the sigma. It is flagged as "mathematically more precise, not what we will do," so the shorter $\Sigma X_i$ is the notation you use ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=15|S15]]).

> [!example] Worked example
> Find $\Sigma(X_i + 2)$ for the scores 0, 3, 8, 3 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=16|S16]]). Add 2 to each score, then sum ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=17|S17]]):
>
> 1. $(X_1 + 2) + (X_2 + 2) + (X_3 + 2) + (X_4 + 2)$
> 2. $(0 + 2) + (3 + 2) + (8 + 2) + (3 + 2)$
> 3. $(2) + (5) + (10) + (5)$
> 4. $22$
>
> The answer is 22 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=17|S17]]).

### Visualizing the mean

Take the scores 2, 2, 6 and 10. Their sum is 2 + 2 + 6 + 10 = 20, and 20 / 4 = 5, so the mean is 5 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=21|S21]]).

Picture the distribution as weights on a balance board. Each score sits at its position and the mean is the balance point. Its distance from each score, with sign, is: -3 and -3 for the two 2s, +1 for the 6 and +5 for the 10 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]]).

```mermaid
flowchart LR
  A["Score 2: -3"] --- B["Score 2: -3"] --- M["mean (balance point)"] --- C["Score 6: +1"] --- D["Score 10: +5"]
```

([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]])

Those signed distances sum to zero: $(-3) + (-3) + (1) + (5) = 0$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]]). Two facts follow:

- The mean is the center of mass ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]]).
- It is the only place in the distribution where the sum of the signed distances is 0 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]]).

> [!figure] Diagram: balance board with scores 2, 2, 6 and 10
> A board numbered 1 to 10 rests on a pivot at the mean, $\mu$. The two scores at 2 are stacked and marked -3 each, the score at 6 is marked +1 and the score at 10 is marked +5. The board balances because the signed distances cancel. ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]])

## The median

The median is the score that divides a distribution so that 50% of individuals are at or below that value ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=24|S24]]). It counts observations, not mass: it depends on how many scores lie on each side, not on how far away they are ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=24|S24]]). It is appropriate for ordinal, interval or ratio scale data and is not valid for nominal data ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=24|S24]]).

### Odd number of scores

1. Order scores from lowest to highest ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=27|S27]]).
2. $Median = X_i$, where $i = (N+1)/2$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=27|S27]]).


> [!example] Worked example
> For the ordered scores 1, 5, 6, 8, 8, there are $N = 5$ scores, so $i = (N+1)/2 = (5+1)/2 = 6/2 = 3$. The third score is 6, so the median is 6 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=26|S26]]).

### Even number of scores

1. Order scores from lowest to highest ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=28|S28]]).
2. $Median$ = mean of the two middle numbers, found at $i = N/2$ and $i = (N/2)+1$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=28|S28]]).

> [!example] Worked example
> For the ordered scores 1, 5, 6, 8, 8, 11, there are $N = 6$ scores. The two middle positions are $N/2 = 6/2 = 3$ and $(N/2)+1 = (6/2)+1 = 3+1 = 4$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=29|S29]]). The third score is 6 and the fourth is 8. The median is their mean: $\frac{6+8}{2} = 7$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=30|S30]]).

## The mode

The mode is the score or category that has the greatest frequency ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=32|S32]]). It is appropriate for all scales ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=32|S32]]). In the scores 1, 5, 6, 8, 8, 11, the score 8 appears twice and every other score once, so the mode is 8 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=33|S33]]).

> [!figure] Histogram: frequencies of the scores 0 to 4
> The tallest bar sits over the score 2, which is the mode of that distribution ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=34|S34]]).

A distribution can have more than one peak. A distribution with two peaks, here at 2 and 8, is called bimodal ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=35|S35]]).

> [!figure] Histogram: a bimodal distribution
> Two equally tall stacks of blocks sit over 2 and 8, with a gap of empty scores (4, 5 and 6) between them. Both 2 and 8 are boxed. ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=35|S35]])

The mode is the measure to use when data are nominal ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=37|S37]]). A bar chart of the kinds of pets a person's friends have is an example of a category count ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=36|S36]]).

> [!figure] Bar chart: pets my friends have
> Bars for Dogs, Cats, Goldfish, Birds and Hamsters. Dogs has the tallest bar and is marked as the category with the greatest frequency, so Dogs is the mode ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=36|S36]]).

## When to use each measure

| Mean | Median | Mode |
| --- | --- | --- |
| 1. When data are interval/ratio scale. 2. Use unless there is a substantial reason *not* to. | 1. When data are ordinal. 2. When interval/ratio data is highly skewed or there are extreme scores (outliers). | 1. When data are nominal. 2. When the most common score is the most meaningful way to describe the data. |

([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=37\|S37]])

### Why extreme scores favor the median

The mean is calculated using the value of every observation, so extreme observations influence it heavily and pull it in the direction of the skew ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=39|S39]]). The median counts observations rather than mass ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=24|S24]]).

> [!figure] Histogram: a right-skewed distribution with mode, median and mean marked
> The tallest bar holds the mode. The median lies to its right and the mean lies further right still, pulled toward the long tail. The order from left to right is mode, median, mean. ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=39|S39]])

> [!figure] Histogram: a cluster of low scores plus one score near 100
> The mode and median sit near the cluster of low scores. The mean sits further right, at a place where there are no observations at all. A mean that lands where no data exist does not describe the dataset very well ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=40|S40]]).

> [!warning] Common confusion
> The mean is the default measure for interval/ratio data, but it is not always the best summary. With a highly skewed distribution or outliers, the median describes the data better ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=37|S37]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=40|S40]]).

## Know for the exam

- [ ] Name the three measures of central tendency: mean, median and mode ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=4|S4]]).
- [ ] Use the right symbols: $\mu$ for a population mean, $\overline{X}$ or $M$ for a sample mean, $N$ for a population size and $n$ for a sample size ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=5|S5]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=19|S19]]).
- [ ] Calculate a mean from $\Sigma X$ and the number of scores ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=7|S7]]).
- [ ] Evaluate summation expressions, including $\Sigma(X_i^2)$, $(\Sigma X_i)^2$ and $\Sigma(X_i + 2)$ ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=14|S14]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=17|S17]]).
- [ ] Explain why the mean is the center of mass, with signed distances summing to 0 ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=22|S22]]).
- [ ] Find the median for an odd and an even number of scores ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=27|S27]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=28|S28]]).
- [ ] Find the mode, and recognize a bimodal distribution ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=32|S32]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=35|S35]]).
- [ ] State which measures are valid for which scales: median for ordinal, interval or ratio, not nominal; mode for all scales ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=24|S24]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=32|S32]]).
- [ ] Choose a measure using the "When to Use Each Measure" rules, and explain why skew and outliers pull the mean ([[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=37|S37]], [[COGS 14B Lecture 04 Slides - Central Tendency.pdf#page=39|S39]]).
