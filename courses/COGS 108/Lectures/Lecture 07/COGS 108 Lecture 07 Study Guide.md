# COGS 108 Lecture 07: Statistical Inference 1

## What this lecture is about

You almost never get to measure a whole population, so you measure a sample and use it to infer something about the population ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=2|S2]]). Because random samples differ from each other and from the population, every conclusion carries uncertainty ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=3|S3]]). Next comes one real study of air pollution and lifespan, then introduces four families of inference tools ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=14|S14]]). It develops two of them: correlation and the t-test. It ends on what a p-value does and does not tell you, and why effect size matters ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=57|S57]]).

## From a sample to a population

The population is everyone you want to learn about; the sample is the part you can actually collect ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=2|S2]]). Drawing a sample is a random process, so different samples give different results ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=3|S3]]).

> [!figure] Clip art: a population and three samples drawn from it
> A crowd of people in shades of green and grey sits above three smaller crowds, with arrows down (sampling) and up (inference). The three samples have different mixes of shades, so none matches the population exactly. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=3|S3]])

### Running example: air pollution and lifespan

The question is whether air pollution control is related to lifespan ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=5|S5]]). The sample is 545 US counties ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=7|S7]]), with PM2.5 data for 2000 and 2007 ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=10|S10]]). Its finding: a decrease of 10 µg/m3 in the concentration of PM2.5 was associated with an increase in mean life expectancy of 0.35 years (SD = 0.16 years, p = 0.033), and the association was stronger in more urban and densely populated counties ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=5|S5]]).

```mermaid
flowchart LR
    A["Air pollution control"] -- "??" --> B["Lifespan"]
```
([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=5|S5]])

Ideally the population would be every individual in the USA ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=6|S6]]). The sample is 545 of the 3143 counties in the US ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=7|S7]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=8|S8]]).

How were the 545 chosen? They are all counties with matching PM2.5 data for 2000 and 2007 from the EPA's Air Quality System, both metropolitan and non-metro ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=10|S10]]). That depends on where monitors sit: states typically place them in areas of relatively high population and/or areas believed to have relatively higher pollutant concentrations ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=11|S11]]).

> [!figure] Map: US counties in the sample, shaded by life expectancy
> A grayscale US map where only the sampled counties are shaded, in five bins from 71.23 (min) - 75.49 yrs up to 80.00 - 82.66 (max). Shaded counties cluster along the coasts, in California, and in the Northeast; much of the interior is blank. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=10|S10]])

> [!figure] Map: current AQS monitoring stations
> A US map of yellow pins, densest on the coasts and in the Northeast and Midwest. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=11|S11]])

> [!figure] Histograms: land area and population size among US counties
> Two histograms of count against value on log-scaled x-axes (area from about 10^0 to 10^5; population from about 10^0 to 10^7). Both are roughly bell-shaped on the log scale, so counties vary by orders of magnitude in size. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=12|S12]])

Ask how conclusions would change if the sample locations were instead completely spatially random across the USA, or if the sample came from the 1980s or the 2020s instead of the 2000s ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=13|S13]]). Not explained in lecture: the answers to those two questions.

## Four approaches to inference

Four families of tools ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=15|S15]]):

| Approach | What it asks | Examples |
| --- | --- | --- |
| Correlation | Association between variables | Pearson correlation, Spearman correlation, chi-square test |
| Comparison of means | Difference in means between conditions | t-test, ANOVA |
| Regression | Does change in one variable mean change in another? | simple regression, multiple regression ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=15\|S15]]) |
| Non-parametric tests | For when assumptions in the other three categories are not met | Wilcoxon rank-sum test, Wilcoxon sign-rank test, sign test ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=15\|S15]]) |

([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=15|S15]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=29|S29]])

Correlation and comparison of means come next.

## Correlation

In a scatterplot, the independent variable goes on the x-axis and the dependent variable on the y-axis ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=16|S16]]). The tighter the points hug a pattern, the stronger the relationship, and a stronger relationship means a higher correlation ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=17|S17]]).

> [!figure] Scatterplots: weaker vs. stronger relationship
> Two panels with the same axes (independent variable across, dependent variable up). In the left panel the points are widely scattered around an upward trend; in the right panel they lie close to a rising line. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=17|S17]])

**Direction.** In a positive correlation, the larger the independent variable value, the larger the dependent variable tends to be, and the smaller it is, the smaller the dependent variable tends to be ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=18|S18]]). Example: the taller the father, the taller his son tends to be ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=19|S19]]). In a negative correlation, the larger the independent variable value, the smaller the dependent variable tends to be ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=20|S20]]). Example: the more absences, the lower the students' grades ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=21|S21]]).

> [!definition]
> Pearson's $r$ is the linear correlation between two variables and takes values in [-1,1] ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=22|S22]]).

Correlation measures how close the data are to being in a line, but it has nothing to do with the slope ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=23|S23]]).

> [!figure] Scatterplots: correlation coefficients of -1, 0 and 1
> Three panels. With a coefficient of -1 the points lie almost on a downward line; with 0 they form a shapeless cloud; with 1 they lie almost on an upward line. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=23|S23]])

> [!figure] Scatterplots: r = 0.7, 0.3, 0 and their negatives
> Six panels, each with a gray line. Top row: r = 0.7, r = 0.3, r = 0 (flat line). Bottom row: r = -0.7, then r = 0.3 (as printed, though the line slopes downward), then r = 0. Points hug the line more at 0.7 than at 0.3, and show no linear trend at 0. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=24|S24]])

Practice reading $r$ from a scatterplot is the point of the "Correlation Champ" exercise ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=26|S26]]); a site at guessthecorrelation.com is also linked ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=25|S25]]).

> [!warning] Common confusion
> Correlation is not causation ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=27|S27]]). The example: the number of people who drowned by falling into a pool correlates with films Nicolas Cage appeared in, from 1999 to 2009. Two curves can rise and fall together with no causal link.

> [!figure] Line chart: pool drownings and Nicolas Cage films, 1999-2009
> Two lines on a shared year axis: swimming pool drownings (left axis, 80 to 140 drownings) and Nicolas Cage films (right axis, 0 to 6 films). Both lines rise to a high in 2007 (the Cage line ties it in 2009) and both are low in 2003. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=27|S27]])

**Categorical variables.** To correlate categorical variables, make a contingency table, then calculate phi (based on the chi-squared statistic); pandas/numpy and other libraries can do this ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=28|S28]]).

## Comparing means: the t-test

> [!definition]
> A t-test tests for a difference in means between groups ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=30|S30]]).

The t-test was developed by William Sealy Gosset, a Guinness brewer who published under the pen name Student ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=31|S31]]).

### Assumptions

1. Data are continuous.
2. Data are normally distributed.
3. Variance is equal between groups (but you can use Welch's test).
4. Data are not paired (paired data come later).

([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=33|S33]])

Unpaired (independent) samples compare two groups; paired samples compare a group at two points in time ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=55|S55]]).

> [!figure] Pictogram: independent-samples vs. paired-samples t-test
> Left: two separate groups of people, asking whether the two groups differ. Right (boxed): the same people linked by lines, with a clock, asking whether a group differs between two points in time. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=55|S55]])

### Worked example: heights of males and females

Question: do the heights between males and females differ? ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=32|S32]])

> [!figure] Overlaid bell curves: heights of women and men
> Two normal curves, women on the left (median 164.7 cm) and men on the right (median 175.4 cm), with marks at plus and minus 1 and 2 SD. They overlap in the middle but are clearly offset. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=32|S32]])

Check each assumption against the data: heights are continuous, normally distributed, and have equal(ish) variance between groups (57 vs 50 cm). The sample is N=10,000, and sample size affects the statistic ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=34|S34]]).

Result ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=35|S35]]):

| Quantity | Value |
| --- | --- |
| t-statistic | -95.6 |
| p-value | << 0.001 |
| 95% CI for true difference in means | [-5.43, -5.21] |

Conclusion: yes, they differ.

## What a p-value is: the coin-flip picture

> [!definition]
> The p-value is the probability, under the null hypothesis, of getting measurements as extreme as the observed results by chance alone ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=36|S36]]). In short form: the probability of getting the observed results (or results more extreme) by chance alone ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=40|S40]]).

Build it with coins. Flip a coin 16 times and record the number of heads. Repeat that 1M times. The histogram of head counts is what happens by chance alone ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=38|S38]]). It peaks at 8 heads: about 40% of the time you will see 8 heads and 8 tails ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=39|S39]]).

> [!figure] Histogram: number of heads in 16 flips, repeated 1M times
> Bars from 0 to 16 heads, tallest at 8 (a count a little under 4e+05, about 0.4 of the total), symmetric, with tiny bars below 5 and above 11. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=38|S38]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=39|S39]])

Suppose your trial gives 10 heads ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=41|S41]]). The p-value counts your result and all results more extreme, highlighted in both tails ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=42|S42]]). Counts printed above the bars ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=45|S45]]):

| Number of heads | 3 | 4 | 5 | 6 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Times out of 1x10^6 | 2 | 218 | 5,877 | 60,731 | 60,766 | 5,973 | 208 | 2 |

> [!example] Worked example
> The probability of getting 10 heads or something more extreme is (# of 10 or more extreme flips) / (total flips) ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=45|S45]]).
>
> ( 2 + 218 + 5,877 + 60,731 + 60,766 + 5,973 + 208 + 2 ) / 1x10^6 = 133,777 / 1x10^6 = 0.133 (13.3%) ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=46|S46]])
>
> So the p-value is 0.133 ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=47|S47]]).

Both tails are counted: the extreme results at the low end (fewer heads) are included along with those at the high end ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=42|S42]]).

If you observed 16 heads, the question is what the p-value would be ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=48|S48]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=49|S49]]).

## Interpreting p-values in NHST

Null hypothesis statistical testing (NHST) means you assume there is no difference ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=50|S50]]). The p-value is the likelihood of getting values this weird given an assumption that A and B come from the same distribution, called the null hypothesis, $H_0$. Formally, a p-value is $P(D|H_0)$ ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=50|S50]]). Here $H_0$ is the null hypothesis, and $D$ stands for your data ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=51|S51]]).

The threshold is p=0.05, a 1/20 chance of this data under the null assumption ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=50|S50]]). Not explained in lecture: the full punchline of asking 20 questions with NHST; the linked comic (xkcd 882) is the pointer.

> [!warning] Common confusion
> A very small p-value cannot tell you which of two things happened: the null is true but your sample is unusual from random sampling error, or the null is false. A high p-value likewise cannot tell you whether the null is false with an unusual sample, or true ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=51|S51]]).

> [!warning] Common confusion
> The p-value is NOT the chance of a Type I error ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=36|S36]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=52|S52]]). A Type 1 error is rejecting the null when it is really true, a false positive, and it is notated as $P(H_0|D)$. The Bayesian view asks what the prior probability of the null is: the first study on a topic leaves you knowing less than the 36th. The formula given is $P(H_0|D) = P(D|H_0)P(H_0)$, with $P(H_0)$ the prior. Empirically a p=0.05 is usually a much bigger Type 1 error rate; simulation and math studies suggest something like 23 to 50% ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=52|S52]]).

## When a t-test is the wrong tool

Two questions probe the assumptions. Why would a t-test not be appropriate for a pair of memory-strength curves, with options not normally distributed, unequal variances, small sample size, or data not continuous ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=53|S53]])? And would a t-test find a significant difference in means between per capita incomes in Congo and Denmark, with options t-test not appropriate, yes, no, need more information ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=54|S54]])? Not explained in lecture: the answers. Check the four assumptions in the t-test list before using one.

> [!figure] Density curves: memory strength for lures (innocent) and targets (guilty)
> Two overlapping bell-shaped curves on one memory-strength axis, a solid one for lures and a dashed, wider one for targets. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=53|S53]])

> [!figure] Density curves: per capita income in Congo and Denmark
> Two density curves on a log-scaled income axis (300 to 100000 PPP dollars). Congo's is a lower, wider peak near the low hundreds; Denmark's is a taller, narrower peak near 10000. ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=54|S54]])

## Effect size

With N=10,000 the sample size affects the statistic ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=56|S56]]), so a result can be statistically significant without being practically relevant ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=57|S57]]).

> [!definition]
> Cohen's $d$ is defined as the difference between two means divided by a standard deviation for the data ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=57|S57]]).

> [!figure] Chart: statistical significance against practical relevance
> A two-by-two arrow diagram. Bottom-right, "Whatever" (d=0.5, curves overlapping heavily, flagged with a red arrow reading you are here); top-right, "Yay!" (d=3, curves well separated); the left column is labeled "Huh?" (bottom) and "Really?" (top). ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=57|S57]])

## Know for the exam

- [ ] Explain why a sample is used to infer something about a population, and why random samples differ from each other and from the population ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=3|S3]])
- [ ] Judge how a sampling method (monitor locations, years) limits conclusions ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=11|S11]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=13|S13]])
- [ ] Name the four inference approaches and an example test for each ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=15|S15]])
- [ ] Read a scatterplot for strength and direction, and state the range of Pearson's $r$ ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=22|S22]])
- [ ] State that correlation is not causation and is unrelated to slope ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=23|S23]], [[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=27|S27]])
- [ ] List the t-test assumptions and check them on an example ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=33|S33]])
- [ ] Define the p-value and compute one from the coin-flip counts ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=46|S46]])
- [ ] Explain why a p-value is not the Type I error rate ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=52|S52]])
- [ ] Define Cohen's $d$ and explain why effect size matters beyond significance ([[COGS 108 Lecture 07 Slides - EDA and Cleaning.pdf#page=57|S57]])
