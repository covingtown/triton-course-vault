# COGS 14A Lecture 17: Correlations vs. Controlled between-groups designs

## What this lecture is about

Correlational studies can describe how variables go together, but they cannot justify causal claims. Controlled between-groups experiments can, provided the groups are equivalent before the manipulation and the design is free of confounds ([[COGS 14A Lecture 17 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 17 Slides.pdf#page=19|S19]]). The first part finishes the measures of relationships, then shows how to build equivalent groups using a caffeine and typing example. It ends with the vocabulary of sampling and selection that you need to keep apart ([[COGS 14A Lecture 17 Slides.pdf#page=3|S3]], [[COGS 14A Lecture 17 Slides.pdf#page=38|S38]]).

## Finishing measures of relationships

### Pearson's r

Pearson's correlation coefficient (r) is a number between -1.00 and 1.00 that describes a linear relationship between pairs of quantitative variables, if one exists ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]]). It gives both the direction (positive or negative) and the strength of the relationship, meaning how much two variables vary together ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]]). It is only useful for linear relationships and is used for interval or ratio data; Spearman's rho is used for ordinal data ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]]).

The idea behind r is a ratio of shared variation to separate variation:

$$r = \frac{degree\ to\ which\ X\ and\ Y\ vary\ together}{degree\ to\ which\ X\ and\ Y\ vary\ separately} \approx \frac{relationship\ between\ X\ and\ Y}{random\ variability\ of\ X\ and\ Y}$$ ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]])

Here X and Y are the two variables being correlated ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]]).

> [!figure] Scatterplot: a positive linear relationship
> Points rise from lower left to upper right and cluster near a straight line, illustrating a linear positive relationship. ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]])

### Interpreting strength and direction

Read the size of r for strength and the sign for direction ([[COGS 14A Lecture 17 Slides.pdf#page=5|S5]]). Examples and cut-offs:

| r | Interpretation |
| --- | --- |
| r = 1 | perfect and positive |
| r = -0.4 | moderate and negative |
| r = .85 | very strong and positive |
| r = .15 | weak and positive |

Cut-offs: .1 = weak, .3 = moderate, .5 = strong ([[COGS 14A Lecture 17 Slides.pdf#page=5\|S5]]).

> [!warning] Common confusion
> A negative sign does not mean a weaker relationship. Of +0.67, -0.39, +0.25 and -0.76, the strongest is -0.76; the sign only indicates direction ([[COGS 14A Lecture 17 Slides.pdf#page=8|S8]]).

### Regression line

A regression line (simple linear regression, or "line of best fit") tries to minimize the distance of all points from the line ([[COGS 14A Lecture 17 Slides.pdf#page=6|S6]]). It lets you predict new data points within your range of data (interpolation) or outside it (extrapolation), and interpolation is generally safer than extrapolation ([[COGS 14A Lecture 17 Slides.pdf#page=6|S6]]).

### Multiple correlation

With more than two variables you use a multiple correlation to relate several predictors to one predicted variable. For example, predicting midterm scores from hours of studying, hours of sleep and current GPA ([[COGS 14A Lecture 17 Slides.pdf#page=9|S9]]). Its range is 0.0 to 1.00, where 1.00 is a perfect prediction. It measures strength but not direction, because predictors can have different effects ([[COGS 14A Lecture 17 Slides.pdf#page=9|S9]]). A multiple regression analysis gives the direction and relative contribution of each predictor ([[COGS 14A Lecture 17 Slides.pdf#page=9|S9]]).

## What observational studies can and cannot do

Observational (correlational) studies are often used for subject variables, which are attributes such as age, sex, ethnicity or history that the experimenter cannot manipulate ([[COGS 14A Lecture 17 Slides.pdf#page=10|S10]]). Sometimes they are the only possible study (gender and social attitudes) or the only ethical one (early nutrition and academic success), and they are good for hypothesis generation ([[COGS 14A Lecture 17 Slides.pdf#page=10|S10]]).

Their weaknesses: they cannot support causal claims, and they are very susceptible to confounding variables, meaning any extraneous variable that compromises the interpretation of a study, such as the third variable problem ([[COGS 14A Lecture 17 Slides.pdf#page=10|S10]]).

### Spurious relationships

A graph of fresh lemons imported to the USA from Mexico (metric tons) against the total US highway fatality rate shows a relationship, yet one variable changing does not mean it is causing the other. Such a relationship may be spurious, a pure coincidence ([[COGS 14A Lecture 17 Slides.pdf#page=11|S11]]).

> [!figure] Scatterplot with line: imported lemons vs. highway fatality rate
> Labelled yearly points fall along a downward-sloping line; the horizontal axis is lemons imported from Mexico in metric tons and the vertical axis is the total US highway fatality rate. The point is that a fitted line does not make the relationship causal. ([[COGS 14A Lecture 17 Slides.pdf#page=11|S11]])

Extrapolating this line to find how many tons of lemons give zero fatalities would be extrapolation, because the predictor falls outside the range of known values; it is also ridiculous ([[COGS 14A Lecture 17 Slides.pdf#page=13|S13]]).

### The third variable problem

"Cum hoc ergo propter hoc" means "With this, therefore because of this." Murder rates and ice cream sales are positively correlated, but you cannot make a causal claim: a third variable (for example hot temperatures) drives both ([[COGS 14A Lecture 17 Slides.pdf#page=14|S14]]).

> [!figure] Scatterplot: murder rates and ice cream sales
> A positive trend between murder rates and ice cream sales, used to show a correlation with no causal link. ([[COGS 14A Lecture 17 Slides.pdf#page=14|S14]])

### Simpson's paradox

For athletes, taller height goes with a negative correlation to mass in the combined data (r = -0.77) ([[COGS 14A Lecture 17 Slides.pdf#page=15|S15]]). The combined data aggregate athletes from very different sports. Separated by sport, the trend reverses: sumo wrestlers show r = 0.996 and volleyball players r = 0.977 ([[COGS 14A Lecture 17 Slides.pdf#page=16|S16]]).

> [!definition] Simpson's paradox
> The apparent relationship in a set of data may reverse if the data is separated along some other variable. Combining different populations may show opposite trends in the aggregate ([[COGS 14A Lecture 17 Slides.pdf#page=16|S16]]).

> [!figure] Scatterplots: combined athletes vs. sumo wrestlers and volleyball players
> Two separate scatterplots, each with a rising line (sumo wrestlers, r = 0.996; volleyball players, r = 0.977), labelled against a combined-athletes value of r = -0.77. ([[COGS 14A Lecture 17 Slides.pdf#page=16|S16]])

## Correlations vs. experiments

| | Correlational studies | Experimental studies |
| --- | --- | --- |
| Nature | Observational/descriptive | Directly manipulate an independent variable |
| Participants | Sometimes the only study possible for subject variables (sex, height, ethnicity, IQ, age) | Can in principle use any participants in the target population [[COGS 14A Lecture 17 Slides.pdf#page=17\|S17]] |
| Strength | Useful for collecting data, finding relationships and generating hypotheses | Can infer a causal relationship if the dependent variable changes as a result [[COGS 14A Lecture 17 Slides.pdf#page=17\|S17]] |
| Limit | Can't justify causal inferences | The causal relationship can only be uncovered if the experiments are tightly controlled [[COGS 14A Lecture 17 Slides.pdf#page=17\|S17]] |

([[COGS 14A Lecture 17 Slides.pdf#page=17\|S17]])

## Controlled between-groups experiments

### Between versus within variability

Comparing groups asks whether the variability between the groups is larger than the variability within them. Sampling error ensures groups will almost always differ ([[COGS 14A Lecture 17 Slides.pdf#page=18|S18]]).

$$\frac{Difference\ between\ groups}{Difference\ within\ groups} = \frac{Effect\ of\ independent\ variable + Error}{Error}$$ ([[COGS 14A Lecture 17 Slides.pdf#page=18|S18]])

The numerator is the difference between group means; the denominator is the difference within groups. The Error term is called error variance ([[COGS 14A Lecture 17 Slides.pdf#page=18|S18]]). Controlled experiments keep the error term as low as possible ([[COGS 14A Lecture 17 Slides.pdf#page=18|S18]]).

### Two requirements

A controlled between-groups experiment (also called between-subjects or independent-groups) needs two things ([[COGS 14A Lecture 17 Slides.pdf#page=19|S19]]):

1. The groups being compared (control vs. experimental) must be equivalent before the independent variable is manipulated. ([[COGS 14A Lecture 17 Slides.pdf#page=19|S19]])
2. The design must be free of confounds as much as practically possible, since confounds may influence the dependent variable and interfere with interpretation. ([[COGS 14A Lecture 17 Slides.pdf#page=19|S19]])

If both requirements are not met, you cannot make a valid causal inference between the independent and dependent variables ([[COGS 14A Lecture 17 Slides.pdf#page=19|S19]]).

## Worked example: caffeine and typing

The research question is whether caffeine improves the rate at which participants read and type printed text ([[COGS 14A Lecture 17 Slides.pdf#page=20|S20]]). Performance is operationalized as the speed at which a task is completed without losing accuracy, measured as response time (words per minute) and accuracy (number of mistakes) ([[COGS 14A Lecture 17 Slides.pdf#page=20|S20]]). The task is typing a page of prepared text under different levels of caffeine ([[COGS 14A Lecture 17 Slides.pdf#page=20|S20]]).

The design is between-groups: the independent variable is caffeine or no caffeine, and the dependent measures are words per minute and number of errors ([[COGS 14A Lecture 17 Slides.pdf#page=21|S21]]). Two groups of participants get different treatments, and no one can be in both groups ([[COGS 14A Lecture 17 Slides.pdf#page=24|S24]]). The population of interest is young, working-age people ([[COGS 14A Lecture 17 Slides.pdf#page=24|S24]]).

> [!example] Worked example: scale of measurement
> Number of errors is a ratio, discrete measure: zero errors is possible (perfect accuracy) and errors come in whole numbers, with nothing between 1 and 2 ([[COGS 14A Lecture 17 Slides.pdf#page=23|S23]]).

The sampling picture: a population of 33,792 UCSD undergrads yields Sample 1 (30 students) and Sample 2 (30 students). Each sample gets a different level of the independent variable, and these are fairly small samples ([[COGS 14A Lecture 17 Slides.pdf#page=25|S25]]). The open question is whether anyone in the population can be used to form two equivalent groups ([[COGS 14A Lecture 17 Slides.pdf#page=25|S25]]).

> [!figure] Diagram: population and two samples
> A large circle labelled "Population 33,792 undergrads at UCSD" with arrows to "Sample 1, 30 students" and "Sample 2, 30 students". ([[COGS 14A Lecture 17 Slides.pdf#page=25|S25]])

## Creating equivalent groups

### Variability in populations

Complex systems have tremendous variability, and a central tendency comes with dispersion ([[COGS 14A Lecture 17 Slides.pdf#page=26|S26]]). Experiments try to limit how natural variability affects the dependent variables. Typing speed (wpm) varies in the population, and so can medications, sleep, experience and age ([[COGS 14A Lecture 17 Slides.pdf#page=26|S26]]).

### Random selection

Ideally, samples are drawn by random selection: every member of the population is equally likely to be in each condition or sample, so population variability is equally represented in both groups ([[COGS 14A Lecture 17 Slides.pdf#page=27|S27]]). A sampling bias occurs when participants are chosen so they do not represent the population as a whole (for example, computer programmers may be faster typists), which can affect external validity ([[COGS 14A Lecture 17 Slides.pdf#page=27|S27]]). Sampling error will always be present ([[COGS 14A Lecture 17 Slides.pdf#page=27|S27]]).

> [!figure] Histogram: distribution of all typing speed scores
> A histogram of words per minute in 5-minute timed writing, with header values n = 3475, Mean = 40, Median = 38, Mode = 31. The distribution has a long right tail. ([[COGS 14A Lecture 17 Slides.pdf#page=28|S28]])

Because the distribution has positive skew, the mean is pulled to the right by extreme values, so the median is the best measure of central tendency here ([[COGS 14A Lecture 17 Slides.pdf#page=29|S29]]).

### Pre-screening

Sometimes participants are pre-screened on an important characteristic, such as requiring that all can type between 25 and 60 wpm, or excluding people on medication that may affect motor skills ([[COGS 14A Lecture 17 Slides.pdf#page=30|S30]]). The goal is a more uniform sample with fewer extraneous variables. The cost: you limit ecological validity as you exclude more people or characteristics ([[COGS 14A Lecture 17 Slides.pdf#page=30|S30]]).

### Assigning participants to groups

After sampling, participants must be assigned to experimental and control groups in one of two main ways: random assignment, or matching on some important characteristic (for example typing speed and caffeine intake) ([[COGS 14A Lecture 17 Slides.pdf#page=31|S31]]). A third option is to sort by a subject variable (for example sex or age), done in an observational study where the subject variable is the predictor and can't be assigned. By definition these groups are not equivalent, but would be similar aside from the subject variable ([[COGS 14A Lecture 17 Slides.pdf#page=31|S31]]).

**Random assignment.** If done randomly, the variability of the population is equivalently represented in all groups, except for variability due to sampling error ([[COGS 14A Lecture 17 Slides.pdf#page=32|S32]]). A selection bias occurs when the researcher assigns non-randomly, leading to systematic differences, or when a participant selects the group they are in (for example drug vs. placebo) ([[COGS 14A Lecture 17 Slides.pdf#page=32|S32]]). Large sample sizes help smooth out the effects of some non-random assignment ([[COGS 14A Lecture 17 Slides.pdf#page=32|S32]]).

**Matching assignment.** To be certain two groups are equivalent on a variable (for example wpm), pre-test participants and assign matching pairs (near-equal typing speeds) to different groups ([[COGS 14A Lecture 17 Slides.pdf#page=33|S33]]). This ensures equivalence on the variable most important to the experiment and is especially useful with small samples ([[COGS 14A Lecture 17 Slides.pdf#page=33|S33]]).

> [!warning] Common confusion
> No matter how random or representative the sampling and group selection, samples will always have sampling error, due to natural variability in the population ([[COGS 14A Lecture 17 Slides.pdf#page=35|S35]]). Random assignment avoids selection bias, which is non-random assignment leading to systematic differences before the manipulation. Sampling bias refers to the original sampling from the target population ([[COGS 14A Lecture 17 Slides.pdf#page=37|S37]]).

### Key vocabulary

| Term | Meaning |
| --- | --- |
| Sampling error | The mismatch between sample statistics and the population parameters they estimate. It occurs due to inherent variability in the population and ensures sample statistics will not match each other exactly (except by chance). [[COGS 14A Lecture 17 Slides.pdf#page=38\|S38]] |
| Sampling bias | The degree to which recruitment causes the sample to be unrepresentative of the population of interest. [[COGS 14A Lecture 17 Slides.pdf#page=38\|S38]] |
| Selection bias | Occurs during assignment to conditions: either the experimenter or the participant selects their condition in a way that creates a confound. [[COGS 14A Lecture 17 Slides.pdf#page=38\|S38]] |
| Nuisance variables | Any extraneous variable that increases variability within your groups, increasing the chance of type II errors. [[COGS 14A Lecture 17 Slides.pdf#page=38\|S38]] |
| Confound | Any extraneous variable that provides an alternative explanation for the observed effect. Most associated with type I errors. [[COGS 14A Lecture 17 Slides.pdf#page=38\|S38]] |

([[COGS 14A Lecture 17 Slides.pdf#page=38\|S38]]) Sampling bias and selection bias are the two terms not to confuse ([[COGS 14A Lecture 17 Slides.pdf#page=38|S38]]).

## Know for the exam

- [ ] Describe Pearson's r: range, direction vs. strength, linear and interval/ratio data only, and Spearman's rho for ordinal data ([[COGS 14A Lecture 17 Slides.pdf#page=4|S4]]).
- [ ] Judge strength from |r| and not the sign, using the .1, .3 and .5 cut-offs ([[COGS 14A Lecture 17 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] Distinguish interpolation from extrapolation ([[COGS 14A Lecture 17 Slides.pdf#page=6|S6]], [[COGS 14A Lecture 17 Slides.pdf#page=13|S13]]).
- [ ] Explain what multiple correlation and multiple regression each tell you ([[COGS 14A Lecture 17 Slides.pdf#page=9|S9]]).
- [ ] Explain why observational studies cannot support causal claims: confounds, spurious relationships, the third variable problem ([[COGS 14A Lecture 17 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 17 Slides.pdf#page=11|S11]], [[COGS 14A Lecture 17 Slides.pdf#page=14|S14]]).
- [ ] Recognize Simpson's paradox ([[COGS 14A Lecture 17 Slides.pdf#page=16|S16]]).
- [ ] State the two requirements of a controlled between-groups experiment ([[COGS 14A Lecture 17 Slides.pdf#page=19|S19]]).
- [ ] Classify a measure's scale (for example number of errors is ratio, discrete) ([[COGS 14A Lecture 17 Slides.pdf#page=23|S23]]).
- [ ] Compare random selection, pre-screening, random assignment and matching ([[COGS 14A Lecture 17 Slides.pdf#page=27|S27]], [[COGS 14A Lecture 17 Slides.pdf#page=30|S30]], [[COGS 14A Lecture 17 Slides.pdf#page=32|S32]], [[COGS 14A Lecture 17 Slides.pdf#page=33|S33]]).
- [ ] Define and tell apart sampling error, sampling bias, selection bias, nuisance variables and confounds ([[COGS 14A Lecture 17 Slides.pdf#page=38|S38]]).
