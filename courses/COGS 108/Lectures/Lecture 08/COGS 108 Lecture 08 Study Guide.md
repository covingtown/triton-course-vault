# COGS 108 Lecture 08: Correlation and Regression

## What this lecture is about

Linear regression fits a straight line to data so you can ask whether a change in one variable goes with a change in another [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=3|S3]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=11|S11]]. The ideas build from the best-fitting line, to the effect size (slope), to its uncertainty (standard error, confidence interval, p-value), then to the assumptions that must hold before you trust a regression [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=23|S23]]. Poverty percentage and teen birth rate across US states is the running example [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=16|S16]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=34|S34]]. The last part covers what can go wrong: choosing too complicated a model [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=41|S41]] and ignoring confounders [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=52|S52]].

## Where regression sits among the tests

Four families of tests are laid out side by side, and regression is the one that answers whether a change in one variable means a change in another [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2|S2]]

| Family | Question it answers | Examples |
| --- | --- | --- |
| Correlation | Association between variables | Pearson correlation, Spearman correlation, chi-square test [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2\|S2]] |
| Comparison of means | Difference in means between variables | t-test, ANOVA [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2\|S2]] |
| Regression | Does change in one variable mean change in another? | Simple regression, multiple regression [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2\|S2]] |
| Non-parametric tests | For when the assumptions of the other three categories are not met | Wilcoxon rank-sum test, Wilcoxon sign-rank test, sign test [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2\|S2]] |

## The best-fitting line

Start with a scatterplot: an independent variable on the x-axis, a dependent variable on the y-axis. Linear regression describes the relationship between them with a line [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=3|S3]]. The goal is the best-fitting line through the points [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=4|S4]].

Not every line through the cloud qualifies. A line that sits systematically off to one side of the points, instead of running through the middle of the cloud, is not a best-fitting line [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=5|S5]].

> [!figure] Scatterplot: a best-fitting line and a poor one
> One line is labelled the best-fitting line; the other is explicitly labelled "NOT a best-fitting line". The second sits systematically below the upper points rather than running through the middle of the cloud. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=5|S5]]

That line is a **model**: a mathematical equation generated to represent the real-life situation [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=7|S7]].

> [!definition] Model
> A mathematical equation generated to represent the real-life situation. The regression line is a model of the data. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=7|S7]]

### How "best" is decided: ordinary least squares

Ordinary least squares (OLS) is one of several regression algorithms [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]. It picks the line that minimizes the residual sum of squares (RSS) [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]:

$$RSS = \sum_{k=1}^{n} (f(x_k) - y_k)^2$$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]

The $n$ points are $(x_1, y_1) \ldots (x_n, y_n)$, and each residual is the vertical gap between a point and the line, drawn in red in the figure [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]. $f$ is not defined in words; in the figure it is the line's value at $x_k$, so $y_k$ is the observed value and $f(x_k)$ the line's value at the same $x$.

Three details are stressed with double exclamation marks, so know them:

- **Residuals are vertical only.** This implies that x predicts y values [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]].
- **Residuals are squared.** Because the gaps are squared, outliers have large influence [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]].
- OLS has alternatives. Total least squares (TLS) regression uses perpendicular distance instead of vertical distance. Least absolute deviations (LAD, also called L1 loss) regression uses the absolute value instead of the square [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]].

> [!warning] Common confusion
> OLS squares the residuals and measures them vertically. TLS changes the direction of the distance (perpendicular); LAD changes the penalty (absolute value instead of square). Squaring is the reason outliers pull the OLS line so hard [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]].

## Two effect sizes: correlation and slope

There are two ways to measure how big a relationship is.

**Correlation.** A stronger relationship means a higher correlation, and correlation is a kind of effect size [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]].

> [!figure] Two scatterplots: weaker vs. stronger relationship
> Two scatterplots, one with a weaker and one with a stronger relationship. The points are packed more tightly in the stronger one. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]]

**Slope.** The magnitude of a relationship is also measured by the slope of the line, which is another kind of effect size [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=12|S12]].

> [!figure] Scatterplot: absences against grades
> A scatterplot of absences against grades, with a line that slopes down. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=12|S12]] The slope is written $\beta$, and the effect size ($\beta$) can be estimated using the slope of the line [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14|S14]].

How to read the sign and size of $\beta$ from the picture [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14|S14]]:

| Slope of line | Value of β |
| --- | --- |
| Flat (horizontal) line | $\beta = 0$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14\|S14]] |
| Line rising | Positive $\beta$; a steeper rise means larger $\beta$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14\|S14]] |
| Line falling | Negative $\beta$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14\|S14]] |

## The running example: poverty and teen births

The question is "Does Poverty Percentage affect Teen Birth Rate?" [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=31|S31]], drawn as an arrow from Poverty Percentage to Teen Birth Rate labelled with two question marks [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=32|S32]].

```mermaid
flowchart LR
    A[Poverty Percentage] -- "??" --> B[Teen Birth Rate]
```
[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=32|S32]]

### The data

Each row is a location with five measurements: PovPct, Brth15to17, Brth18to19, ViolCrime and TeenBrth. PovPct and TeenBrth are the two boxed columns, the predictor and the outcome [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=34|S34]]. The first 17 rows:

| | Location | PovPct | Brth15to17 | Brth18to19 | ViolCrime | TeenBrth |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Alabama | 20.1 | 31.5 | 88.7 | 11.2 | 54.5 |
| 2 | Alaska | 7.1 | 18.9 | 73.7 | 9.1 | 39.5 |
| 3 | Arizona | 16.1 | 35.0 | 102.5 | 10.4 | 61.2 |
| 4 | Arkansas | 14.9 | 31.6 | 101.7 | 10.4 | 59.9 |
| 5 | California | 16.7 | 22.6 | 69.1 | 11.2 | 41.1 |
| 6 | Colorado | 8.8 | 26.2 | 79.1 | 5.8 | 47.0 |
| 7 | Connecticut | 9.7 | 14.1 | 45.1 | 4.6 | 25.8 |
| 8 | Delaware | 10.3 | 24.7 | 77.8 | 3.5 | 46.3 |
| 9 | District_of_Columbia | 22.0 | 44.8 | 101.5 | 65.0 | 69.1 |
| 10 | Florida | 16.2 | 23.2 | 78.4 | 7.3 | 44.5 |
| 11 | Georgia | 12.1 | 31.4 | 92.8 | 9.5 | 55.7 |
| 12 | Hawaii | 10.3 | 17.7 | 66.4 | 4.7 | 38.2 |
| 13 | Idaho | 14.5 | 18.4 | 69.1 | 4.1 | 39.1 |
| 14 | Illinois | 12.4 | 23.4 | 70.5 | 10.3 | 42.2 |
| 15 | Indiana | 9.6 | 22.6 | 78.5 | 8.0 | 44.6 |
| 16 | Iowa | 12.2 | 16.4 | 55.4 | 1.8 | 32.5 |
| 17 | Kansas | 10.8 | 21.4 | 74.2 | 6.2 | 43.0 |

[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=34|S34]]

### Make a hypothesis first

A poll asks for a hypothesis about the relationship before showing any result: A, no relationship; B, positive relationship; C, negative relationship [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=33|S33]].

### Look at the variables

Both variables look roughly normal, and teen birth rate rises with poverty percentage, with wide spread around the line [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=26|S26]].

> [!figure] Density plots: poverty percentage and teen births
> Both are labelled "Normal(ish) distributions": roughly bell-shaped, with Poverty Percentage running from about 5 to 25 and Teen Births from 20 to 70 on the plotted axes. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=35|S35]]

> [!figure] Pairplot and scatterplot: the five state variables
> A grid of pairwise scatterplots with histograms on the diagonal compares PovPct, Brth15to17, Brth18to19, ViolCrime and TeenBrth, next to a scatterplot of TeenBrth against PovPct with a fitted line and shaded band. Teen birth rate rises with poverty percentage, with wide spread around the line. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=26|S26]]

The code that produced the residual plot and the fitted-line plot drops District_of_Columbia first, using `sns.jointplot(..., kind='resid')` and `sns.lmplot(...)` [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=27|S27]]. No reason for the drop is given.

## Reading the regression output

### The effect size

The fitted line is the model being used to explain the relationship between Poverty Percentage and Birth Rate. Its slope, the effect size $\beta$, is 2.03 [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=16|S16]].

**Interpretation rule:** for every 1% increase in Poverty Percentage, the birth rate is expected to increase by 2.03 [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=17|S17]].

> [!example] Worked example: interpreting a slope
> An advertising and sales dataset has $\beta = 23M$ between advertising (x-axis) and sales (y-axis) [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]]. Apply the same rule as for poverty: for every 1M Euro spent on advertising, the company sees 23M more in sales, which is option A. B and D swap the variables (sales as the cause), and C gets the sign and the number wrong (24M less) [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]].
>
> The data behind the line (both in million Euro) [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]]:
>
> | Sales | Advertising |
> | --- | --- |
> | 651 | 23 |
> | 762 | 26 |
> | 856 | 30 |
> | 1,063 | 34 |
> | 1,190 | 43 |
> | 1,298 | 48 |
> | 1,421 | 52 |
> | 1,440 | 57 |
> | 1,518 | 58 |

The advertising slide is posed as a poll with four options, A to D, and does not mark an answer; the reasoning above comes from applying the 2.03 interpretation rule [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=17|S17]]. The advertising question itself is framed as a question mark between Advertising and Sales [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=38|S38]].

### How confident are we? Standard error

An estimate of $\beta$ is not enough on its own: how confident are we in it? For that, look at the standard error (SE) on the estimate of the slope [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=18|S18]].

Standard error is standard deviation divided by the square root of the sample size [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]]:

$$SE = \frac{\text{standard deviation}}{\sqrt{n}}$$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]]

where $n$ is the number of observations [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]].

The closer the points are to the regression line, the less uncertain we are in our estimate [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]].

> [!figure] Scatterplot panels: rising SE, falling correlation
> Moving from one panel to the next, the standard error in the y-axis increases and the correlation coefficient decreases. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]]

### Reporting $\beta \pm SE$

The result is written as $\beta \pm SE$, here $2.03 \pm 0.3$. Both numbers are in the same units as the y-axis [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=19|S19]].

The grey band around the line is the 95% confidence interval, which is also 1.96 SE. The smaller the SE, the stronger the relationship [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=19|S19]].

> [!definition] Confidence interval
> A range of values calculated from a sample statistic, such that there is a specified probability that the true value of the population parameter lies within it. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=21|S21]]

> [!definition] p-value
> The probability of getting the observed results (or results more extreme) by chance alone. It takes into account the effect size ($\beta$) and the SE. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=20|S20]]

### Deciding whether the slope is real

Three checks all say the poverty effect is not zero [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]]:

1. $\beta \pm 1.96$ SE does not include 0 [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]].
2. Equivalently, the 95% CI does not include a horizontal line (a slope of zero) [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]].
3. The p-value is $p = 0.00074$, which is less than 0.05 [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]].

> [!warning] Common confusion
> Effect size and significance are different things. The effect size ($\beta$, or correlation) says how big the relationship is [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=12|S12]]. The p-value takes into account both the effect size and the SE [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=20|S20]].

## Assumptions of linear regression

Five assumptions must hold [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=23|S23]]:

1. Linear relationship
2. Multivariate normality
3. No multicollinearity
4. No autocorrelation
5. Homoscedasticity

| Assumption | What violating it looks like or means |
| --- | --- |
| 1. Linear relationship | Temperature against Time rises and then falls in an arch. It is not a linear relationship, so do not use linear regression [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=24\|S24]] |
| 2. Multivariate normality | The data follow a multivariate normal (joint normal) probability distribution [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=25\|S25]] |
| 3. No multicollinearity | Multicollinearity occurs when the independent variables (in multiple linear regression) are too highly correlated with each other [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28\|S28]] |
| 4. No autocorrelation | Autocorrelation occurs when the observations are not independent of one another (for example stock prices) [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29\|S29]] |
| 5. Homoscedasticity | Points at one end are much further from the line than at the other end; that is not homoscedastic, so do not use linear regression [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=30\|S30]] |

Details worth knowing:

- **Multivariate normality.** The figure shows a joint normal: a cloud of points in an ellipse, with a bell-shaped histogram of each variable along the two side walls [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=25|S25]]. The poverty example plots each variable's distribution and labels them "Normal(ish)" [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=35|S35]].
- **Autocorrelation.** The example pairs a time series of Apple stock prices with the series of daily returns, where daily returns are $\ln(\text{price}_{t} / \text{price}_{t-1})$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29|S29]]. Here $\text{price}_{t}$ is the price at time $t$ and $\text{price}_{t-1}$ the price one step earlier; no further explanation is given of how the two plots differ.
- **Homoscedasticity.** The failure is that the spread of the points around the line is not the same along the x-axis [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=30|S30]].

> [!warning] Common confusion
> Multicollinearity is about independent variables being correlated with each other, and it is defined for multiple linear regression [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28|S28]]. Autocorrelation is about observations not being independent of one another [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29|S29]]. They are different assumptions.

### Checking the assumptions on the poverty data

The five assumptions are checked against the poverty data, and "No multicollinearity" is crossed out. The strikethrough is not explained; the definition of multicollinearity refers to multiple independent variables [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28|S28]], and this example has one.

> [!figure] Scatterplot: teen births vs. poverty, with the assumptions listed
> Teen Birth Rate against Poverty Percentage, with the five assumptions listed on it and "No multicollinearity" crossed out. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=37|S37]]

The residuals are plotted beside the fitted line.

> [!figure] Residual plot: teen births vs. poverty
> A residual plot of TeenBrth against PovPct, with a dotted line at 0, next to the fitted-line plot. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=27|S27]]

The data source for these plots is *Mind On Statistics*, 3rd edition, Utts and Heckard [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=36|S36]].

## Model selection problems

All models are wrong. A quoted passage titled "Parsimony" begins from the premise that all models are wrong and says the scientist cannot obtain a correct model by excessive elaboration; it ends that overelaboration and overparameterization are often the mark of mediocrity [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=41|S41]]. It is attributed to George Box [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=41|S41]].

Now fit models to a small dataset. Fits of increasing complexity (M=0, M=1, M=3 and M=9) are compared on training and validation data [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]].

> [!figure] Scatterplot: training and validation points
> Ten blue points, labelled training data, are plotted first, then the same ten points with many more yellow points, labelled validation data. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=42|S42]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=44|S44]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]]

> [!figure] Curve-fit plots: four models of increasing complexity (M=0, 1, 3, 9)
> - M=0 is a flat red line.
> - M=1 is a straight sloping line.
> - M=3 is a smooth curve that follows the overall wave of the data.
> - M=9 is a wiggly curve that passes close to the blue training points, with sharp swings near the ends.
>
> [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]]

Which M is best is not explained in lecture. Read the four fits as a picture of what the Box quote warns about: a more elaborate model can match the training points closely without describing the validation points better [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]].

## Confounding

Shoe size and literacy: is there a relationship? An arrow is drawn with question marks from Shoe Size to Literacy [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=47|S47]].

```mermaid
flowchart LR
    A[Shoe Size] -- "??" --> B[Literacy]
```
[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=47|S47]]

The explanation is a third variable, Age, drawn as a dashed box with arrows to both Shoe Size and Literacy [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=49|S49]].

> [!figure] Photo: shoe size and literacy in two kids and an adult
> Small shoes, not literate, child; big shoes, literate, adult. [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=48|S48]]


```mermaid
flowchart BT
    C["Age"] --> A[Shoe Size]
    C --> B[Literacy]
    style C stroke-dasharray: 5 5
```
[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=49|S49]]

The general picture has the same structure: a dashed Confounder box with arrows to Variable1 and Variable2 [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=50|S50]]. No definition text is given, so the definition comes from the example: a variable behind both measures that makes them move together.

```mermaid
flowchart BT
    C["Confounder"] --> A[Variable1]
    C --> B[Variable2]
    style C stroke-dasharray: 5 5
```
[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=50|S50]]

A poll asks about popsicles and crime. "Your analysis sees an increase in crime rate whenever popsicle sales increase. What could confound this analysis?" The options are A popsicle preference, B new gun laws, C temperature, D changes in popsicle prices, E new law enforcement officers [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=51|S51]]. No answer is marked.

**Consequence and remedy:** ignoring confounders will lead you to draw incorrect conclusions. You can plan ahead to avoid confounding and/or include confounders in your models to account for their role on the outcome variable [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=52|S52]].

### Stratification changes results

A study sample of 400 patients with index vertebral fractures compares subsequent fractures after vertebroplasty versus conservative care [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]].

| Vertebroplasty | Conservative care | Relative risk (95% confidence interval) |
| --- | --- | --- |
| 30/200 (15%) | 15/200 (7.5%) | 2.0 (1.1–3.6) |

[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]]

On this table it looks like vertebroplasty was way worse for patients [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]]. But at the time of the initial fracture, age and weight are similar between groups while smoking status differs vastly [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=54|S54]]:

| | Vertebroplasty N = 200 | Conservative care N = 200 |
| --- | --- | --- |
| Age, y, mean ± SD | 78.2 ± 4.1 | 79.0 ± 5.2 |
| Weight, kg, mean ± SD | 54.4 ± 2.3 | 53.9 ± 2.1 |
| Smoking status, No. (%) | 110 (55) | 16 (8) |

[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=54|S54]]

Splitting the results by smoking status (stratifying) changes the conclusion [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]:

| | Vertebroplasty | Conservative | RR (95% confidence interval) |
| --- | --- | --- | --- |
| Smoke | 23/110 (21%) | 3/16 (19%) | 1.1 (0.4, 3.3) |
| No smoke | 7/90 (8%) | 12/184 (7%) | 1.2 (0.5, 2.9) |

[[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]

Risk of re-fracture is now similar within group [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]. Ignoring smoking status gave a misleading overall comparison; stratifying by it changed the result [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]].

## Know for the exam

- [ ] Describe what the best-fitting line is and why some lines through the same points are not best-fitting [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=5|S5]]
- [ ] State what OLS minimizes (RSS), why residuals are vertical, and why squaring makes outliers influential; contrast with TLS and LAD [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]
- [ ] Write the RSS formula and define its symbols [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]
- [ ] Explain that stronger relationship means higher correlation, and that correlation and slope are both effect sizes [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=12|S12]]
- [ ] Say what $\beta$ is, and what $\beta = 0$, positive $\beta$ and negative $\beta$ look like [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14|S14]]
- [ ] Interpret a slope in words: for every 1-unit increase in x, y is expected to change by $\beta$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=17|S17]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]]
- [ ] Explain what the standard error tells you, and state $SE$ = standard deviation / $\sqrt{n}$ [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=18|S18]]
- [ ] Read $\beta \pm SE$, the 95% CI as 1.96 SE, and decide significance from whether the interval includes 0 [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=19|S19]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]]
- [ ] Define confidence interval and p-value [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=20|S20]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=21|S21]]
- [ ] List the five assumptions of linear regression and recognize a violation of linearity and homoscedasticity from a plot [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=23|S23]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=24|S24]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=30|S30]]
- [ ] Define multicollinearity and autocorrelation [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28|S28]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29|S29]]
- [ ] Explain the Box parsimony idea and how the M=0, 1, 3, 9 fits illustrate it [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=41|S41]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]]
- [ ] Explain confounding with the shoe size, literacy and age example, and say how to handle confounders [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=49|S49]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=52|S52]]
- [ ] Explain how stratifying by smoking status changed the vertebroplasty result [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]] [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]
