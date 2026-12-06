# COGS 14A Lecture 16: More measures & Correlational data

## What this lecture is about

Before groups can be compared, the data must be described with sample statistics, and three kinds of estimates are used: measures of central tendency, measures of dispersion and measures of relationships ([[COGS 14A Lecture 16 Slides.pdf#page=4|S4]]). Central tendency here covers the median and the mode ([[COGS 14A Lecture 16 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 16 Slides.pdf#page=10|S10]]); dispersion covers range and standard deviation ([[COGS 14A Lecture 16 Slides.pdf#page=15|S15]], [[COGS 14A Lecture 16 Slides.pdf#page=19|S19]]); relationships are measured with the correlation coefficient ([[COGS 14A Lecture 16 Slides.pdf#page=30|S30]]). Variability also decides whether a group difference is believable, and correlational data cannot support causal claims the way experiments can ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]], [[COGS 14A Lecture 16 Slides.pdf#page=41|S41]]).

## Median, skew and when to prefer the median

The median is the best measure of central tendency when the mean looks very different from it because extreme values skew the data; report the mean as well ([[COGS 14A Lecture 16 Slides.pdf#page=5|S5]]). US household income shows why: the median household income is $80,610 while the mean is $106,270. The census does not differentiate income over $200k ([[COGS 14A Lecture 16 Slides.pdf#page=6|S6]]).

> [!definition] Skew
> A distribution is skewed if extreme values elongate one tail. A tail pulled to the right is positively skewed (right-skewed); a tail pulled to the left is negatively skewed (left-skewed). A skewed distribution is not normal. ([[COGS 14A Lecture 16 Slides.pdf#page=7|S7]])

> [!figure] Bar chart: US household income distribution
> A histogram of household incomes in millions of households, with bars from "Under $5k" up to "Over $200k". The median household income ($80,610) sits well left of the mean ($106,270), and the last bar (over $200k, labeled 19.04) is a note on the chart says it rises 4 times as high as the next highest bar, and that the census does not differentiate income over $200k. ([[COGS 14A Lecture 16 Slides.pdf#page=6|S6]])

Exam scores show the practical meaning. Students would generally prefer scores that are negatively skewed: most people did well, and a few low scores pull the mean down ([[COGS 14A Lecture 16 Slides.pdf#page=9|S9]]).

## Mode

The mode is the value or category with the greatest frequency ([[COGS 14A Lecture 16 Slides.pdf#page=10|S10]]).

- It works for nominal, ordinal, interval and ratio data, and it is the only measure of central tendency usable with nominal data ([[COGS 14A Lecture 16 Slides.pdf#page=10|S10]]).
- Outliers do not affect it ([[COGS 14A Lecture 16 Slides.pdf#page=10|S10]]).
- A distribution can have more than one mode (unimodal, bimodal), which suggests more than one population is being sampled ([[COGS 14A Lecture 16 Slides.pdf#page=10|S10]]).

First-year lawyers' salaries are bimodal: two separate peaks. The mean ($116,398) and adjusted mean ($109,732) fall between the two peaks, in a region where few salaries sit ([[COGS 14A Lecture 16 Slides.pdf#page=12|S12]]).

> [!figure] Line chart: bimodal first-year lawyers' salaries
> The x-axis is annual salary ($20,000 to $240,000) and the y-axis is the percent of reported salaries. Two peaks appear, a broad one on the left and a sharp, high one on the right, with the printed mean = $116,398 and adjusted mean = $109,732 marked by vertical lines between them. ([[COGS 14A Lecture 16 Slides.pdf#page=12|S12]])

Of the three measures, the mean is the most sensitive, because it uses all the collected data in its calculation ([[COGS 14A Lecture 16 Slides.pdf#page=14|S14]]).

## Dispersion: how spread out the data are

Dispersion tells you the variability, or how "spread out" the data in a sample are. Three measures: range, variance and standard deviation ([[COGS 14A Lecture 16 Slides.pdf#page=15|S15]]).

### Range

The (exclusive) range is the maximum minus the minimum value observed. The inclusive range adds 1, which is not the typical calculation in statistics books ([[COGS 14A Lecture 16 Slides.pdf#page=16|S16]]). In the height example, the minimum is 64 and the maximum is 73, so Max. - Min. = 73 - 64 = 9 ([[COGS 14A Lecture 16 Slides.pdf#page=16|S16]]).

Range has three problems:

- It is derived from only two observations, so it ignores the majority of observations and may not replicate well in other groups ([[COGS 14A Lecture 16 Slides.pdf#page=17|S17]]).
- It depends on sample size: bigger samples tend to have bigger ranges because extreme values become more likely ([[COGS 14A Lecture 16 Slides.pdf#page=17|S17]]).
- It is sensitive to extreme values. Adding one very tall observation changes the range from 73 - 64 = 9 to 95 - 64 = 31 ([[COGS 14A Lecture 16 Slides.pdf#page=18|S18]]).

### Standard deviation

The standard deviation is the most critical measure of variability: the typical (standard) amount that scores differ (deviate) from the mean. Unlike range it uses all observations, and it matters for inferential statistics, because the sample standard deviation lets you estimate the unknown variance in a population ([[COGS 14A Lecture 16 Slides.pdf#page=19|S19]]).

> [!definition] Standard deviation
> Population: $\sigma$ ("sigma"). Sample: $s$ (also SD). To find either value, you first calculate the variance of the distribution. ([[COGS 14A Lecture 16 Slides.pdf#page=20|S20]])

Think of it as a rough measure of the average distance that scores in a population deviate from the mean $\mu$ ([[COGS 14A Lecture 16 Slides.pdf#page=21|S21]]). No computing formula is given for the variance or standard deviation.

## Using variability to compare groups

Group comparison uses central tendency to describe what most of the data are like and dispersion to describe how they vary; the two together let you compare samples ([[COGS 14A Lecture 16 Slides.pdf#page=22|S22]]).

The general question is whether the variability between the groups is larger than the variability within the groups. Sampling error ensures that groups will almost always differ ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]]).

$\frac{Difference\ between\ groups}{Difference\ within\ groups} = \frac{Effect\ of\ independent\ variable + Error}{Error}$ ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]])

The numerator is the between-group difference: the effect of the independent variable plus error. The denominator is the within-group difference, which is error alone. Error includes sampling error, measurement error, nuisance variables and other factors ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]]). Nuisance variables increase variability. In the figure, the curves with nuisance variables are wider ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]]). The question being asked is whether the difference found has a 0.05 probability of happening due to chance alone ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]]).

Which test to use depends on the scale of the data ([[COGS 14A Lecture 16 Slides.pdf#page=24|S24]]):

| Data | Test | Use |
| --- | --- | --- |
| Nominal | χ²  (chi-squared) test | qualitative data |
| Ordinal | Mann-Whitney U or Wilcoxon ranked sum test | two samples |
| Interval or ratio | Student's t-test | asks if the means of two samples are significantly different |
| Interval or ratio | Fisher's F test (ANOVA) | compares more than two samples |

Tests using quantitative data tend to be more powerful, making a Type II error (a miss) less likely ([[COGS 14A Lecture 16 Slides.pdf#page=24|S24]]).

## Measures of relationships

### Correlational data and scatter plots

Sometimes you want to know whether a relationship exists between two quantitative variables. This is usually observational, with no direct manipulation of an independent variable, and is called correlational data ([[COGS 14A Lecture 16 Slides.pdf#page=25|S25]]). Each point on a scatter plot represents two variables for one unit (bivariate data), for example a son's height and a father's height. The question is whether one variable is predictive of the other ([[COGS 14A Lecture 16 Slides.pdf#page=25|S25]]).

Scatter plots are best when both variables are interval or ratio scale, usually continuous, and they visually suggest whether a relationship may exist. Different axis scales may be used ([[COGS 14A Lecture 16 Slides.pdf#page=26|S26]]).

Bivariate data means each observation includes measurements of two quantitative variables, X and Y. Examples: hours slept per night and GPA; perceived stress and cortisol; happiness and income. In each case the interest is the direction and strength of the correlation ([[COGS 14A Lecture 16 Slides.pdf#page=27|S27]]).

> [!figure] Scatterplot: father's and son's height
> Each point is one father-son pair, with the father's height on one axis and the son's on the other, from Sir Francis Galton. ([[COGS 14A Lecture 16 Slides.pdf#page=25|S25]])

### Direction of a relationship

- Positive relationship: as one variable increases, the other tends to increase.
- Negative relationship: as one variable increases, the other tends to decrease.
- No relationship: no regularity exists among the variable values. ([[COGS 14A Lecture 16 Slides.pdf#page=29|S29]])

Try the sign on the example data ([[COGS 14A Lecture 16 Slides.pdf#page=28|S28]]):

| X | Y |
| --- | --- |
| 11 | 55 |
| 14 | 46 |
| 7 | 44 |
| 4 | 34 |
| 17 | 72 |
| 19 | 85 |

The question is the sign of the correlation (positive, negative, no correlation, or can't tell yet). No answer is printed.

### Pearson's correlation coefficient

> [!definition] Pearson's r
> Karl Pearson's correlation coefficient $r$ is a number between -1.00 and 1.00 that describes a linear relationship between pairs of quantitative variables (if it exists). It measures the direction and strength of the relationship: how much two variables vary together and whether that is positive or negative. It is only useful for linear relationships and is used for interval or ratio data. Spearman's rho is used for ordinal data. ([[COGS 14A Lecture 16 Slides.pdf#page=30|S30]])

$r = \frac{degree\ to\ which\ X\ and\ Y\ vary\ together}{degree\ to\ which\ X\ and\ Y\ vary\ separately} \approx \frac{relationship\ between\ X\ and\ Y}{random\ variability\ of\ X\ and\ Y}$ ([[COGS 14A Lecture 16 Slides.pdf#page=30|S30]])

Here $r$ is the correlation coefficient and $X$ and $Y$ are the two variables ([[COGS 14A Lecture 16 Slides.pdf#page=30|S30]]). No computational formula is given.

The sign gives the direction and the size gives the strength. Examples ([[COGS 14A Lecture 16 Slides.pdf#page=31|S31]]):

| Value | Interpretation |
| --- | --- |
| r = 1 | perfect and positive |
| r = .85 | very strong and positive |
| r = -0.4 | moderate and negative |
| r = .15 | weak and positive |

Benchmarks: .1 = weak, .3 = moderate, .5 = strong ([[COGS 14A Lecture 16 Slides.pdf#page=31|S31]]).

> [!warning] Common confusion
> A negative sign does not mean a weak relationship; it only gives direction. Of +0.67, -0.39, +0.25 and -0.76, the strongest is -0.76 ([[COGS 14A Lecture 16 Slides.pdf#page=34|S34]]).

> [!figure] Scatterplots: four values of r
> Four scatterplots with fitted lines: r = 1 (points fall exactly on a rising line), r = .85 (a tight rising cloud), r = -0.4 (a falling, loose cloud), r = .15 (a nearly flat cloud). ([[COGS 14A Lecture 16 Slides.pdf#page=31|S31]])

### Regression line

The regression line (simple linear regression, or "line of best fit") attempts to minimize the distance of all points from the line. It can predict new data points within the range of your data (interpolation) or outside it (extrapolation). Interpolation is generally safer than extrapolation ([[COGS 14A Lecture 16 Slides.pdf#page=32|S32]]).

### More than two variables

With multivariate data (more than two variables) you use multiple correlation. For example, predicting midterm scores from hours of studying, hours of sleep and current GPA gives a multiple correlation coefficient describing the relationship between the predictors and the predicted variable. It ranges from 0.0 to 1.00, where 1.00 is perfect prediction. It measures strength but not direction, since variables can have different effects. A multiple regression analysis gives the direction and relative contribution of each predictor ([[COGS 14A Lecture 16 Slides.pdf#page=35|S35]]).

## Correlation is not causation

Observational (correlational) studies have advantages and disadvantages ([[COGS 14A Lecture 16 Slides.pdf#page=36|S36]]):

| Advantages | Disadvantages |
| --- | --- |
| Often used to study subject variables (age, sex, ethnicity, history) that the experimenter can't manipulate | Cannot make causal claims (correlation does not imply causation) |
| Sometimes only observational studies are possible (e.g. correlations of gender and social attitudes) or ethical (e.g. early nutrition and academic success) | Very susceptible to confounding variables, including the third variable problem |
| Good for hypothesis generation | |

A confound is any extraneous variable that compromises the interpretation of a study ([[COGS 14A Lecture 16 Slides.pdf#page=36|S36]]).

A relationship may be spurious, purely a coincidence. A graph of imported lemons against highway fatalities shows an apparent relationship, but you can't say one change is causing the other ([[COGS 14A Lecture 16 Slides.pdf#page=37|S37]]).

> [!example] Worked example: third variable problem
> Murder rates and ice cream sales are positively correlated, but you can't make a causal claim (cum hoc ergo propter hoc, "with this, therefore because of this"). A third variable such as hot temperatures drives both. ([[COGS 14A Lecture 16 Slides.pdf#page=38|S38]])

### Simpson's paradox

Across all athletes, taller athletes tend to have less mass: r = -0.77 ([[COGS 14A Lecture 16 Slides.pdf#page=39|S39]]). That combines athletes from very different sports. Separated by sport, the trend reverses: sumo wrestlers r = 0.996, volleyball players r = 0.977 ([[COGS 14A Lecture 16 Slides.pdf#page=40|S40]]).

> [!definition] Simpson's paradox
> The apparent relationship in a set of data may reverse if the data is separated along some other variable. Combining different populations may show opposite trends in the aggregate. ([[COGS 14A Lecture 16 Slides.pdf#page=40|S40]])

> [!figure] Scatterplots: height and mass for athletes, combined and by sport
> The combined scatterplot of height (about 64 to 80) against mass has a downward regression line, r = -0.77. Split by sport, each group slopes upward: sumo wrestlers (r = 0.996) and volleyball players (r = 0.977). ([[COGS 14A Lecture 16 Slides.pdf#page=39|S39]], [[COGS 14A Lecture 16 Slides.pdf#page=40|S40]])

## Correlations vs. experiments

| | Correlational studies | Experimental studies |
| --- | --- | --- |
| Type | Observational/descriptive | Directly manipulate an independent variable |
| Participants | Sometimes the only study possible for subject variables (sex, height, ethnicity, IQ, age) | Can in principle use any participants in the target population |
| Ethics | Sometimes the only ethical study (tumors, illnesses) | |
| Use | Collecting data, finding relationships, generating hypotheses | Can infer a causal relationship if the dependent variable changes as a result |
| Limit | Can't justify causal inferences | Causal relationship only uncovered if tightly controlled |

([[COGS 14A Lecture 16 Slides.pdf#page=41\|S41]])

## Know for the exam

- [ ] Say when the median is preferred over the mean, and identify positive and negative skew ([[COGS 14A Lecture 16 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 16 Slides.pdf#page=7|S7]])
- [ ] State the properties of the mode and recognize a bimodal distribution ([[COGS 14A Lecture 16 Slides.pdf#page=10|S10]])
- [ ] Say which measure of central tendency is most sensitive (the mean) and why ([[COGS 14A Lecture 16 Slides.pdf#page=14|S14]])
- [ ] Compute a range and explain the three problems with it ([[COGS 14A Lecture 16 Slides.pdf#page=16|S16]], [[COGS 14A Lecture 16 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 16 Slides.pdf#page=18|S18]])
- [ ] Define the standard deviation, and give the symbols for population and sample ([[COGS 14A Lecture 16 Slides.pdf#page=19|S19]], [[COGS 14A Lecture 16 Slides.pdf#page=20|S20]])
- [ ] Explain the between-groups over within-groups logic and the role of nuisance variables ([[COGS 14A Lecture 16 Slides.pdf#page=23|S23]])
- [ ] Pick a test from the scale of the data ([[COGS 14A Lecture 16 Slides.pdf#page=24|S24]])
- [ ] Interpret the sign and size of $r$, and know it is for linear, interval or ratio data ([[COGS 14A Lecture 16 Slides.pdf#page=30|S30]], [[COGS 14A Lecture 16 Slides.pdf#page=31|S31]], [[COGS 14A Lecture 16 Slides.pdf#page=34|S34]])
- [ ] Distinguish interpolation from extrapolation ([[COGS 14A Lecture 16 Slides.pdf#page=32|S32]])
- [ ] Explain why correlational studies cannot support causal claims: spurious relationships, the third variable problem, Simpson's paradox ([[COGS 14A Lecture 16 Slides.pdf#page=37|S37]], [[COGS 14A Lecture 16 Slides.pdf#page=38|S38]], [[COGS 14A Lecture 16 Slides.pdf#page=40|S40]])
- [ ] Contrast correlational and experimental studies ([[COGS 14A Lecture 16 Slides.pdf#page=41|S41]])
