# COGS 14A Lecture 15: Measures for comparing groups

## What this lecture is about

Before two groups can be compared, you need to know what kind of measurement you have and how to summarize it. Four scales of measurement, the difference between discrete and continuous data, and descriptive statistics for central tendency (the mean and the median) make up the toolkit. The scale of a measurement decides which statistics and tests are valid ([[COGS 14A Lecture 15 Slides.pdf#page=10|S10]]).

## Where measurements come from

A population has parameters (for example, an average IQ of 100 and 48% male, 52% female). A sample drawn from it has statistics (for example, an average IQ of 103 and 43% male, 57% female). Because of random sampling error, sample statistics almost never match the population parameters exactly, and two samples almost never match each other ([[COGS 14A Lecture 15 Slides.pdf#page=4|S4]]).

### The normal curve

Many measurements in nature are symmetric, have a mean, median and mode of roughly equal value, and form a bell-shaped curve. Examples are heights and weights of people, physical characteristics of plants and animals, operationalized psychological constructs, and errors in measurement ([[COGS 14A Lecture 15 Slides.pdf#page=6|S6]]). IQ is the running example: the population average is 100 by definition, and about 95% of the population falls between 70 and 130 ([[COGS 14A Lecture 15 Slides.pdf#page=5|S5]]).

> [!definition]
> The **normal curve** is an idealized mathematical model that specifies the relative frequency of a set of scores in a population. Many different normal curves exist, but the bell shape and symmetry stay the same, and the mean, median and mode are equal within any one curve. Only the location of the mean and the dispersion (standard deviation) change. The curve helps determine how likely or unlikely a value is ([[COGS 14A Lecture 15 Slides.pdf#page=7|S7]]).

### Why a statistical test is needed

In many experiments two samples get different levels of an independent variable and are then compared on a dependent variable. In the running example, 100 students get a placebo (average IQ 103, 44% male, 56% female) and another 100 get a smart drug (average IQ 110, 49% male, 51% female). A difference between the groups could come from the independent variable, from random sampling error, or from a confounding variable ([[COGS 14A Lecture 15 Slides.pdf#page=8|S8]]). Deciding whether the difference is statistically significant (a real effect or a false alarm) requires a valid statistical test, and the comparison would use a different distribution from the one pictured ([[COGS 14A Lecture 15 Slides.pdf#page=9|S9]]).

## Scales of measurement

The scale of a measurement determines which statistical comparisons between samples are valid. The four levels are nominal, ordinal, interval and ratio. Nominal and ordinal are qualitative or categorical in nature; interval and ratio are quantitative, with values representing numerical counts ([[COGS 14A Lecture 15 Slides.pdf#page=10|S10]]).

> [!definition]
> **Nominal**: labels or categories that classify qualitative data, often names that express a difference in kind. Examples: place of birth, favorite food, political affiliation, blood type, eye color ([[COGS 14A Lecture 15 Slides.pdf#page=11|S11]]).

> [!definition]
> **Ordinal**: qualitative categories organized in a ranked sequence. Differences of magnitude or degree separate the values, but the differences between all values may not be directly comparable. Examples: clothing sizes, competition results, letter grades ([[COGS 14A Lecture 15 Slides.pdf#page=12|S12]]).

> [!definition]
> **Interval**: ordered categories that form intervals of equal size, which allows quantitative measures of comparable amounts. The zero point is arbitrary and does not indicate the absence of the thing being measured. Examples: time of day on a 12-hour clock, some standardized tests, temperature in degrees Fahrenheit or Celsius. GPA is listed with a question mark ([[COGS 14A Lecture 15 Slides.pdf#page=13|S13]]).

> [!definition]
> **Ratio**: like interval, with ordered categories of equal-size intervals and comparable amounts, but with a true zero, so it measures the total amount of something present. Examples: distance, weight, income, temperature in degrees Kelvin ([[COGS 14A Lecture 15 Slides.pdf#page=14|S14]]).

| Level | Properties | Observations reflect | Example | Type of data |
| --- | --- | --- | --- | --- |
| Nominal | Classification | Differences in kind | Favorite food | Qualitative |
| Ordinal | Ordered classification | Differences in degree or magnitude | Letter grade | Ranked, qualitative |
| Interval | Ordered classification; Equal intervals | Differences in amount | Temperature in Fahrenheit | Quantitative |
| Ratio | Interval, but with a true zero | Differences in total amount | Distance | Quantitative |

([[COGS 14A Lecture 15 Slides.pdf#page=15|S15]]) A blue downward arrow runs beside the table.

### Rating scales and the true zero

A rating scale, such as happiness from 1 to 10, is generally treated as ordinal. Preferences, depression indices and other measures of ability are often rankings compared to a mean. The extremes may not be the same interval value as the ratings in the middle, so the gap between 9 and 10 may be larger than the gap between 5 and 6. Check the relevant literature to see what researchers in that area use. Some standardized tests, such as IQ, may be treated as interval ([[COGS 14A Lecture 15 Slides.pdf#page=22|S22]]).

> [!warning] Common confusion
> Mood on a 1 to 10 happiness scale looks numeric, but B (ordinal) is the safest answer. Is the difference between 9 and 10 the same as between 5 and 6? Is your 7 the same as someone else's? Researchers disagree on this, but many cognitive science researchers would say ordinal unless it was a standardized scale ([[COGS 14A Lecture 15 Slides.pdf#page=21|S21]]).

A true zero (ratio) is more useful for physical quantities than for psychological constructs: can someone have zero intelligence? Most statistical tests do not need to distinguish between interval and ratio ([[COGS 14A Lecture 15 Slides.pdf#page=22|S22]]).

### Progress checks: stress and reaction time

An experiment measures reaction times in three stress conditions: high, medium and low.

- **Dependent variable (reaction time)**: ratio. Time is ratio ([[COGS 14A Lecture 15 Slides.pdf#page=17|S17]]).
- **Independent variable (high, medium, low stress)**: ordinal. These are ordered categories, but there is no way to know whether each includes the same amount (range) of stress. That matters when comparing with another experiment that also uses "high, medium, and low" stress, because the levels may not be the same ([[COGS 14A Lecture 15 Slides.pdf#page=19|S19]]).

### Sorting practice

A 15-item practice list is sorted by text formatting: bold marks nominal, underline marks ordinal, plain text marks interval and italic marks ratio ([[COGS 14A Lecture 15 Slides.pdf#page=24|S24]]).

| Level | Items |
| --- | --- |
| Nominal | Cultural Group; Academic Major; Political Preference; Favorite Sport; Gender |
| Ordinal | Olympic medals; Freshman, Sophomore, Junior, Senior; Position in line at a cashier |
| Interval | Temperature in Fahrenheit; Time of day on analog clock; Calendar date |
| Ratio | Age; Cooking Time for Pasta; Reaction time; Car speed |

([[COGS 14A Lecture 15 Slides.pdf#page=24|S24]])

## Discrete versus continuous data

> [!definition]
> **Discrete** data consist of isolated numbers or categories, with no values between neighboring categories (number of siblings, children, vocabulary size, political party). **Continuous** data have potentially infinite values between any two observed values, and finer measurement could yield more precise values (height, weight, reaction time, temperature, interest rates, batting averages) ([[COGS 14A Lecture 15 Slides.pdf#page=25|S25]]).

## Comparing groups with descriptive statistics

Statistical analyses compare different conditions or samples and generalize from sample data back to the larger population of interest. Central tendency tells what most of the data in a sample are like. Dispersion (variability) tells how the data vary. Together they let you compare samples. The question for a comparison of two sample means, $\bar{X}_1$ and $\bar{X}_2$, is whether a difference of the size found has a 0.05 probability of happening due to chance alone ([[COGS 14A Lecture 15 Slides.pdf#page=27|S27]]).

Small samples do not fit the idealized normal distribution. Histograms of two small IQ samples are ragged, unlike the smooth curve built from many observations ([[COGS 14A Lecture 15 Slides.pdf#page=28|S28]]).

> [!figure] Histograms: a smooth IQ curve beside two small-sample histograms
> A large smooth bell-shaped histogram of IQ scores points by arrows to two small bar histograms, "Sample 1 IQ scores" and "Sample 2 IQ scores", each plotted on an axis from 50 to 150. The small samples are bumpy, not bell-shaped. ([[COGS 14A Lecture 15 Slides.pdf#page=28|S28]])

An intuition check asks which sample seems to have the higher or better IQ scores (options Sample 1 or Sample 2); no answer is printed ([[COGS 14A Lecture 15 Slides.pdf#page=29|S29]]). Sample statistics are computed before the groups are compared ([[COGS 14A Lecture 15 Slides.pdf#page=30|S30]]).

Sample statistics are estimates of population parameters that describe the data. They include measures of central tendency, measures of dispersion and measures of relationships. Together they are called descriptive statistics ([[COGS 14A Lecture 15 Slides.pdf#page=30|S30]]).

### Mean

> [!definition]
> The **mean** is the sum of all score values divided by the number of scores, the arithmetic average. It uses all scores, so it is the most sensitive measure of central tendency, and most parametric statistical analyses use it. It is appropriate for interval and ratio data and should always be reported for them. It is not valid for nominal or ordinal data. It is affected by outliers: extreme values pull the mean in one direction ([[COGS 14A Lecture 15 Slides.pdf#page=31|S31]]).

Notation differs for populations and samples. The population mean, a parameter, is $\mu$ (mu). The sample mean, a statistic, is $\bar{X}$ ("x-bar"), often written M in publications. The sample mean estimates the population mean, which usually cannot be measured entirely ([[COGS 14A Lecture 15 Slides.pdf#page=32|S32]]).

### Median

> [!definition]
> The **median** is the middle value when observations are ordered from least to greatest, the score that divides the distribution so that 50% of observations are at or below it. It is appropriate for quantitative ordinal, interval or ratio data, is not valid for nominal data, and is not affected by outliers ([[COGS 14A Lecture 15 Slides.pdf#page=33|S33]]).

> [!example] Worked example
> Numbers of siblings, ordered: 0, 2, 2, 3, 5. The middle value is the third one, so the median is 2 ([[COGS 14A Lecture 15 Slides.pdf#page=33|S33]]).

### Mean versus median

When the mean is very different from the median because extreme values skew the data, the median is the best measure, and the mean should be reported as well ([[COGS 14A Lecture 15 Slides.pdf#page=34|S34]]).

> [!figure] Histogram: 2010 household income distribution, right-skewed
> Bars of the share of households (percent) by household income in $1,000s fall steadily from a tall peak near the low end to a long right tail, with the final bar marking $250k or more. Arrows show that the median sits to the left of the mean. ([[COGS 14A Lecture 15 Slides.pdf#page=34|S34]])

> [!figure] Histogram: US household income distribution, 2023
> A bar chart of millions of households by income bracket is skewed right, with a tall last bar for incomes over $200k. The median household income is marked at $80,610 and the mean at $106,270, so the mean sits well above the median. The chart notes that the Census Bureau does not differentiate income over $200k, and that each color category holds 20% (1 in 5) of all households. ([[COGS 14A Lecture 15 Slides.pdf#page=35|S35]])

Skewed data such as income pull the mean away from the median, so the median represents a typical household better ([[COGS 14A Lecture 15 Slides.pdf#page=34|S34]]).

## Know for the exam

- [ ] Define nominal, ordinal, interval and ratio data, and say what each reflects and give an example ([[COGS 14A Lecture 15 Slides.pdf#page=15|S15]]).
- [ ] Classify a variable's scale, for example reaction time as ratio and stress level (high, medium, low) as ordinal ([[COGS 14A Lecture 15 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 15 Slides.pdf#page=19|S19]]).
- [ ] Explain why rating scales are generally treated as ordinal, and why some standardized tests may be treated as interval ([[COGS 14A Lecture 15 Slides.pdf#page=22|S22]]).
- [ ] Explain interval versus ratio, and the role of a true zero ([[COGS 14A Lecture 15 Slides.pdf#page=22|S22]]).
- [ ] Distinguish discrete from continuous data ([[COGS 14A Lecture 15 Slides.pdf#page=25|S25]]).
- [ ] Describe the normal curve and which of its features change between curves ([[COGS 14A Lecture 15 Slides.pdf#page=7|S7]]).
- [ ] Define the mean and the median, say which scales each is valid for, and compute a median ([[COGS 14A Lecture 15 Slides.pdf#page=31|S31]], [[COGS 14A Lecture 15 Slides.pdf#page=33|S33]]).
- [ ] Use $\mu$ for a population mean and $\bar{X}$ (or M) for a sample mean ([[COGS 14A Lecture 15 Slides.pdf#page=32|S32]]).
- [ ] Explain when the median is preferred to the mean ([[COGS 14A Lecture 15 Slides.pdf#page=34|S34]]).
