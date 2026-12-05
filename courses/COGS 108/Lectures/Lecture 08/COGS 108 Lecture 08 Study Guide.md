# COGS 108 Lecture 08: Correlation and Regression

## What this lecture is about

Linear regression describes how a change in one variable goes with a change in another, and it gives you three numbers to judge that relationship: the slope (effect size), its standard error, and a p-value ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2|S2]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=16|S16]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=18|S18]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=20|S20]]). The running example is poverty percentage and teen birth rate across US states. From there you learn when a straight-line model is allowed, how to choose how complex a model should be, and how a confounder can reverse what a naive comparison seems to show ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=31|S31]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=41|S41]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]]).

## Where regression sits among the tests

Statistical tests fall into four families ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2|S2]]):

| Family | Question it answers | Examples |
| --- | --- | --- |
| Correlation | Is there an association between variables? | Pearson correlation, Spearman correlation, chi-square test |
| Comparison of means | Is there a difference in means between groups? | t-test, ANOVA |
| Regression | Does a change in one variable mean a change in another? | simple regression, multiple regression |
| Non-parametric tests | Comparison of means when the assumptions of the other three are not met | Wilcoxon rank-sum test, Wilcoxon sign-rank test, sign test |

Regression is the third family ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2|S2]]); correlation comes back later as a way to describe how strong a regression relationship is ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]]).

## The best-fitting line

When two variables are plotted against each other (independent variable on the x-axis, dependent variable on the y-axis), a straight line can describe the relationship ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=3|S3]]). Many lines can be drawn through a cloud of points, but only one is the best-fitting line; a line that sits systematically below the points at one end is not ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=5|S5]]).

The line is a **model**: a mathematical equation generated to represent the real-life situation ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=7|S7]]).

### How "best" is defined: ordinary least squares

Ordinary Least Squares (OLS) is one of several regression algorithms. It picks the line that minimizes the Residual Sum of Squares (RSS) ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]):

$$RSS = \sum_{k=1}^{n} (f(x_k) - y_k)^2$$ ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]])

- $n$: the number of data points, indexed by $k$, running from the first point $(x_1, y_1)$ to the last $(x_n, y_n)$. ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]])
- $f(x_k)$: the line's prediction at $x_k$. ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]])
- $y_k$: the observed value at $x_k$.
- $f(x_k) - y_k$: the residual, the gap between the line and the point ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]).

Three features of OLS are worth knowing ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]):

1. **Residuals are vertical only.** Each residual is measured straight up or down, which implies that x predicts y values. ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]) Total least squares (TLS) regression instead uses perpendicular distance. ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]])
2. **Residuals are squared.** Because of the squaring, outliers have large influence.
3. **An alternative loss exists.** Least absolute deviations (LAD, also called L1 loss) regression uses the absolute value instead of the square. ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]])

> [!warning] Common confusion
> Squaring the residuals goes hand in hand with outliers having large influence in OLS. LAD takes the absolute value instead of squaring ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]).

## Strength: how tightly the points hug the line

A stronger relationship means the points sit closer to the line, and a stronger relationship means a higher correlation. Correlation is therefore a kind of effect size ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]]).

The same picture shows up in uncertainty. The closer the points are to the regression line, the less uncertain you are in your estimate. As the standard error (SE) in the y-axis direction increases, the correlation coefficient decreases ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]]). Standard error is the standard deviation divided by $\sqrt{n}$ ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]]).

## Effect size: the slope $\beta$

Linear regression can also tell you whether a change in one variable is related to a change in another. In one example, students' grades are the outcome and the number of absences is the predictor ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=11|S11]]). The magnitude of the relationship is measured by the slope of the line, which is another kind of effect size ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=12|S12]]). It is written $\beta$ ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=13|S13]]).

| Slope | Line | Meaning |
| --- | --- | --- |
| $\beta = 0$ | flat | no relationship ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=13\|S13]]) |
| Positive $\beta$ | rises left to right | larger $\beta$ is a steeper rise ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14\|S14]]) |
| Negative $\beta$ | falls left to right | larger magnitude is a steeper fall ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=14\|S14]]) |

### Worked example: poverty and teen birth rate

Each point is a US state ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=34|S34]]): Poverty Percentage on the x-axis, Teen Birth Rate on the y-axis, with the regression line through them ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=15|S15]]). The regression line is the model used to explain the relationship, and its slope is the effect size, $\beta = 2.03$ ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=16|S16]]).

> [!example] Worked example
> **Interpreting the slope.** For every 1% increase in Poverty Percentage, the birth rate is expected to increase by 2.03 ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=17|S17]]).

The same reading applies to the advertising example. With sales as the outcome and advertising as the predictor, $\beta = 23$M means that for every 1M Euro spent on advertising, the company sees 23M more in sales. The answers that swap the roles of the variables, or flip the direction, are wrong ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]]).

> [!warning] Common confusion
> Which variable is x and which is y decides what the slope means. Sales on the y-axis and advertising on the x-axis gives per 1M Euro of advertising, not per 1M Euro of sales ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]]).

## Confidence in the slope: SE, confidence interval, p-value

A slope of 2.03 raises the next question: how confident are you in that estimate? For that you look at the standard error on the slope estimate ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=18|S18]]).

The estimate is reported as $\beta \pm SE$, here $2.03 \pm 0.3$. Both numbers are in the same units as the y-axis ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=19|S19]]).

The grey band around the line is the 95% confidence interval, which is 1.96 SE. The smaller the SE, the stronger the relationship ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=19|S19]]).

> [!definition]
> **Confidence interval**: a range of values calculated from a sample statistic, such that there is a specified probability that the true value of the population parameter lies within it ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=21|S21]]).
>
> **p-value**: the probability of getting the observed results (or results more extreme) by chance alone. It takes into account the effect size ($\beta$) and the SE ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=20|S20]]).

The CI and the p-value tell the same story. In the example, $\beta \pm 1.96\,SE$ does not include 0, and equivalently the 95% CI does not contain a horizontal line. The p-value is 0.00074, which is below 0.05 ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]]).

## Assumptions of linear regression

Linear regression is only appropriate when five assumptions hold ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=23|S23]]):

1. Linear relationship
2. Multivariate normality
3. No multicollinearity
4. No autocorrelation
5. Homoscedasticity

| Assumption | What breaks it | What it looks like |
| --- | --- | --- |
| Linear relationship | The data follow a curve | Temperature against time rises and then falls; this is not a linear relationship, so do not use linear regression ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=24\|S24]]) |
| Multivariate normality | Variables are not jointly normal | A multivariate normal (joint normal) distribution is a single elliptical cloud in x and y with a bell-shaped distribution along each axis ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=25\|S25]]) |
| No multicollinearity | Independent variables (in multiple linear regression) are too highly correlated with each other ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28\|S28]]) | |
| No autocorrelation | Observations are not independent of one another, for example stock prices ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29\|S29]]) | |
| Homoscedasticity | Spread around the line differs along x | Points at one end are much further from the line than at the other end; do not use linear regression ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=30\|S30]]) |

> [!example] Worked example
> **Autocorrelation in stock prices.** Apple stock prices plotted over time are not independent from one day to the next. Daily returns, $\ln(\text{price}_t / \text{price}_{t-1})$, plot as a series that bounces around 0 ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29|S29]]). Here $\text{price}_t$ is the price at time $t$ and $\text{price}_{t-1}$ the price one step earlier.

### Checking the assumptions in code

Plotting is how you check. In the example code, `sns.lmplot(...)` draws the scatter with the fitted line and its confidence band, and `sns.jointplot(..., kind='resid')` plots the residuals against `PovPct`. Both calls drop the row for `District_of_Columbia` first ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=27|S27]]). A pairplot of the data columns (PovPct, Brth15to17, Brth18to19, ViolCrime, TeenBrth) shows each variable's histogram and every pairwise scatter ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=26|S26]]). Why the District of Columbia row is dropped is not explained in lecture.

## Running the whole analysis: poverty and teen birth rate

The question: does Poverty Percentage affect Teen Birth Rate ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=31|S31]])? Three hypotheses are on the table: no relationship, a positive relationship, or a negative relationship ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=33|S33]]).

The data have one row per state, with the columns PovPct and TeenBrth in focus ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=34|S34]]). Then check the assumptions:

1. Both variables have normal(ish) distributions ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=35|S35]]).
2. The scatter plot looks roughly linear ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=36|S36]]).
3. The five-item checklist is applied to that scatter, with "no multicollinearity" struck out ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=37|S37]]). Multicollinearity is defined for multiple linear regression ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28|S28]]), and this model has one independent variable.

Then fit the line and read $\beta$, SE, the CI and the p-value as above ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]]).

## Model selection problems

> [!definition]
> George Box on parsimony: since all models are wrong, a scientist cannot obtain a correct one by excessive elaboration, and overparameterization is often the mark of mediocrity ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=41|S41]]).

One small dataset illustrates the problem, in four steps:

1. A set of ten points is plotted, with the y-values ranging between roughly $-1$ and $1.5$ ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=42|S42]]).
2. The same ten points are shown again, as training data ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=43|S43]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]]).
3. Many more points are added as validation data ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]]), and the full cloud follows a wave: up, then down, then up at the right edge ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=44|S44]]).
4. Four fitted curves are drawn over the same data, labelled M=0, M=1, M=3 and M=9. M=0 is a flat line, M=1 a sloped straight line, M=3 a smooth curve that follows the wave, and M=9 a wiggly curve that passes close to the training points ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=45|S45]]).

Not explained in lecture: what M stands for, and which fit is best. 

## Confounding

> [!example] Worked example
> **Shoe size and literacy.** Is there a relationship between shoe size and literacy ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=47|S47]])? Small shoes go with not being literate, which describes a child. Big shoes go with being literate, which describes an adult ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=48|S48]]). Age drives both shoe size and literacy ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=49|S49]]).

The general picture: a **confounder** sits above two variables, with an arrow to each, Variable1 and Variable2 ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=50|S50]]). In the shoe example, age plays that role ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=49|S49]]).

Ignoring confounders leads you to incorrect conclusions. You can plan ahead to avoid confounding, or include confounders in your models to account for their role on the outcome variable ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=52|S52]]).

A practice question: an analysis sees an increase in crime rate whenever popsicle sales increase, and the options for what could confound it are popsicle preference, new gun laws, temperature, changes in popsicle prices and new law enforcement officers. No answer is marked; look for something that could drive both popsicle sales and crime, the way age drives both shoe size and literacy ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=51|S51]]).

### Stratification changes results

A medical example shows how much a confounder can matter. In a sample of 400 patients with index vertebral fractures, subsequent fractures occurred in 30/200 (15%) of the vertebroplasty group and 15/200 (7.5%) of the conservative care group, a relative risk of 2.0 (95% CI 1.1 to 3.6). Taken at face value, vertebroplasty looks way worse for patients ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=53|S53]]).

But at the time of the initial fracture the two groups differ in smoking status: 110 (55%) smokers in the vertebroplasty group against 16 (8%) in the conservative group. Age and weight are similar between groups ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=54|S54]]).

Stratifying by smoking status gives the following ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]):

| Stratum | Vertebroplasty | Conservative | RR (95% CI) |
| --- | --- | --- | --- |
| Smoke | 23/110 (21%) | 3/16 (19%) | 1.1 (0.4, 3.3) |
| No smoke | 7/90 (8%) | 12/184 (7%) | 1.2 (0.5, 2.9) |

Risk of re-fracture is now similar within group ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]). Smoking was unevenly spread across the two treatments, and once you compare like with like, the apparent difference disappears.

## Know for the exam

- [ ] Name the four test families and give an example of each ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=2|S2]]).
- [ ] Explain what OLS minimizes, write the RSS formula and define its symbols, and state why residuals are vertical and squared ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]).
- [ ] Contrast OLS with TLS (perpendicular distance) and LAD / L1 loss (absolute value) ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=6|S6]]).
- [ ] Say how correlation and the slope are each a kind of effect size ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=9|S9]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=12|S12]]).
- [ ] Interpret $\beta$ in words, including sign and units (2.03 per 1% poverty; 23M per 1M Euro advertising) ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=17|S17]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=39|S39]]).
- [ ] Read $\beta \pm SE$, the 95% CI (1.96 SE) and the p-value, and say why a CI that excludes 0 matches $p<0.05$ ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=19|S19]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=22|S22]]).
- [ ] Define standard error, confidence interval and p-value ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=10|S10]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=20|S20]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=21|S21]]).
- [ ] List the five assumptions and recognize a violation of linearity and of homoscedasticity from a scatter plot ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=23|S23]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=24|S24]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=30|S30]]).
- [ ] Define multicollinearity and autocorrelation ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=28|S28]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=29|S29]]).
- [ ] Explain what a confounder is, give the shoe size / literacy / age example, and explain how stratifying by smoking changed the vertebroplasty result ([[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=49|S49]], [[COGS 108 Lecture 08 Slides - Correlation and Regression.pdf#page=55|S55]]).
