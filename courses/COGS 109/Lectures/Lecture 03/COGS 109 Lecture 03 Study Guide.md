# COGS 109 Lecture 03: Data Exploration

## What this lecture is about

Before you model data, you explore it. Exploratory data analysis (EDA) sits inside the data science process, which runs from asking a question through getting, exploring and modeling the data to communicating the results [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4|S4]]. A good exploration starts with a specific, answerable question [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=5|S5]] and then moves through three steps: understand the dataset, analyze each variable alone (univariate), and analyze pairs of variables (bivariate) [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=7|S7]]. The running example throughout is the COGS 109 class survey [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=8|S8]]. Finally, a map connects the kinds of variables you have to the right plot [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28|S28]].

## The data science process

The process has five stages: ask an interesting question, get the data, explore the data, model the data, and communicate and visualize the results [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4|S4]]. The red boxes on the diagram mark the ask and explore stages as the ones that matter here [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4|S4]]. Each stage comes with guiding questions:

| Stage | Guiding questions |
| --- | --- |
| Ask | What is the scientific goal? What would you do if you had all the data? What do you want to predict or estimate? ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4\|S4]]) |
| Get | How were the data sampled? Which data are relevant? Are there privacy issues? ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4\|S4]]) |
| Explore | Plot the data. Are there anomalies? Are there patterns? ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4\|S4]]) |
| Model | Build a model. Fit the model. Validate the model. ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4\|S4]]) |
| Communicate | What did we learn? Do the results make sense? Can we tell a story? ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4\|S4]]) |

Arrows lead back up the stages, so the process is not a one-way line: what you learn at one stage can send you back to an earlier one [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=4|S4]].

## Generating good questions

Everything downstream depends on the question, so make it a good one. A good question is answerable with data that is possible to collect or obtain, unambiguous in meaning, and specific about what metrics or analyses are required to answer it [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=5|S5]].

> [!example] Worked example
> "What affects student success in college?" is too vague [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=6|S6]]. Sharpen it in steps: do extracurricular activities affect student success, do hours spent on athletics affect GPA, do varsity athletes have different average GPAs than non-athletes, and finally, is there a relationship between time spent on athletics and semester GPA [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=6|S6]]. Each version names something more measurable than the one before, until you know exactly which two quantities to collect.

## Exploratory data analysis (EDA)

EDA is how you understand your dataset before any further analysis or modeling [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=7|S7]]. It has three steps [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=7|S7]]:

1. Understand the dataset.
2. Univariate analysis: understand one variable.
3. Bivariate analysis: understand the relationship between two variables.

Each type of analysis has its own appropriate visualizations [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=7|S7]].

## Step 1: Understanding the dataset

Start by finding out what is in your data [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]]. Ask three questions, shown here with the answers for the class survey [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]]:

- How many observations? $n = 147$ [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]]
- How many variables? $p = 27$, of which $p = 11$ are quantitative and $p = 16$ are qualitative [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]]
- Are there missing data?

Here $n$ is the number of observations, and $p$ is the number of variables (in the two sub-bullets, the number of variables of each type) [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]]. These basics matter because dataset size and variable types determine which plots, analyses and modeling tools you can use [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]].

### Missing data

Ask how much is missing, and whether the missingness is random or a certain group tends to have more missing data. For example, 4th-years answer fewer survey questions [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=10|S10]]. Check this because missingness can bias your analysis [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=10|S10]]. For the survey, the missing share (as a percent of the dataset) is listed question by question; the most missing is "If money wasn't an object...what do you want to do?" at 28 [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=10|S10]]. Not explained in lecture: how to handle missing values.

One simple fix in pandas: when only five rows of the Auto data had missing observations, the authors removed those rows with the dropna() method [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=66&selection=78,0,78,49|ISLP p. 56]] %%q: There are various ways to deal with missing data.%%

## Step 2: Univariate EDA

Now look at each variable by itself [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=11|S11]]. Three checks:

- descriptive statistics such as mean, median and standard deviation
- impossible values and outliers
- the distribution and its skew [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=11|S11]]

Both matter. Outliers and weird values can bias your results, and a variable's distribution and spread greatly influence which models and analyses you can use [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=11|S11]].

### Quantitative variables: summaries and box plots

For a quantitative variable, summarize with the mean or median, standard deviation, inter-quartile range and min/max, and visualize with a box plot [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=12|S12]]. In pandas, the describe() method produces a numerical summary of each column of a data frame [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=72&selection=188,0,192,53|ISLP p. 62]] %%q: The describe() method produces a numerical summary of each column in%%

### Summary statistics alone are not enough

Anscombe's Quartet is four datasets with the same summary statistics (mean, standard deviation, correlation) that are nevertheless clearly different and visually distinct [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=13|S13]]. The lesson: summary statistics alone are NOT enough, so plot the data [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=13|S13]].

### Outliers and mistakes

Look for outliers or weird values (mistakes) with box plots and histograms [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=14|S14]]. The example is the survey question "What is your height in inches?", where the maximum is 510 and the mean is 70.147 with a std of 39.485979 [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=14|S14]]. A 510-inch maximum is "42ft 6in!", so something went wrong in the data [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=14|S14]]. A second table shows a maximum of 511 and a mean of 68.73, and the histogram and boxplot mark the offending points as "outliers!" [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=15|S15]].

After removing outliers (labeled "> ±1std"), the mean is 67.21875, the std is 4.284523, the min is 59.0 and the max is 77.0, which is a plausible "6ft 5in!" [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=16|S16]]. Notice how much the standard deviation dropped once the mistakes were gone. Not explained in lecture: how the outlier rule was applied beyond that label.

> [!warning] Common confusion
> An outlier is not always a mistake. For age (mean 20.855072, max 40.0), the question "Is there an error in the data this time?" gets the answer "NO!" [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=17|S17]]. So don't delete outliers automatically: it is important to justify why you are taking them out [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=17|S17]].

### Quantitative variables: distribution shape

Ask what the variable's distribution is, whether it is skewed, and whether it is multi-modal; histograms show this [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=18|S18]]. In pandas, the hist() method plots a histogram [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=72&selection=89,0,93,28|ISLP p. 62]] %%q: The hist() method can be used to plot a%%

On the "Your turn!" slide you name the distribution of sleep, followers and stressed from the options right-skewed, left-skewed, uniform or normal [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=19|S19]]. No answers are given. In the histograms, sleep peaks at 7 hours with lower bars on both sides, followers has the tallest bars at low counts and a long tail toward high values, and stressed has its tallest bar at 4 with the rest lower, more so on the low side [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=19|S19]].

### Qualitative variables

For nominal or ordinal data, the basic summary is categorical counts. Then ask whether the data are biased in any way, in particular whether there is **class imbalance**. Visualize with bar plots and pie charts [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=20|S20]].

> [!definition]
> Class imbalance: more samples of one category than another [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=20|S20]].

The survey has plenty of it: the bar plots (for example, "What year are you?") and pie charts (for example, favorite quarter, morning person or night owl) are all captioned "All are class imbalanced!" [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=21|S21]] [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=22|S22]]

## Step 3: Bivariate EDA

Now compare two variables. There are three combinations: quantitative-quantitative, qualitative-quantitative and qualitative-qualitative [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=23|S23]]. This step lets you compare groups (is Group A different than Group B), detect associations or trends, and anticipate modeling choices, because models may depend on linear relationships between variables, or one variable might influence the relationship between two others (an interaction effect) [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=23|S23]].

### Quantitative-quantitative: scatterplots

Use a scatterplot to detect associations or trends between quantitative variables [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]]. Ask: is there a relationship, is it linear or non-linear, and is it positive, negative or neither [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]]. In the example, Instagram followers plotted against number followed leads to the conclusion that students who follow more people on Instagram also have more followers [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]].

> [!warning] Common confusion
> Correlation $\neq$ causation [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]]. A trend in a scatterplot shows an association, not that one variable causes the other.

In matplotlib, the ax.scatter() function makes a scatterplot [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=59&selection=27,19,31,20|ISLP p. 49]] %%q: we could use the ax.scatter() function to create a%%

### Qualitative-quantitative: side-by-side box plots

To compare a quantitative variable across categories, use side-by-side box plots [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=25|S25]]. Examples [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=25|S25]] [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26|S26]]:

| Question | Categories | Conclusion |
| --- | --- | --- |
| Height vs. gender | gender identity ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=25\|S25]]) | men are taller on average than women ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=25\|S25]]) |
| Screen time vs. class day preference | 2 categories ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26\|S26]]) | students who like T/Th classes have more screen time ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26\|S26]]) |
| Screen time vs. morning/night person | 3 categories ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26\|S26]]) | night owls have more screen time ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26\|S26]]) |
| Commute time vs. year | 4 categories ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26\|S26]]) | commute time increases with year ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=26\|S26]]) |

### Qualitative-qualitative: contingency tables

To detect associations between categorical variables, use a contingency table, plus a heatmap [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=27|S27]]. The example asks whether gender is related to major. The heatmap's darkest cell, the highest count, is women in Cognitive Science, with columns for Cognitive Science, Data Science (incl. double) and Other [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=27|S27]]. The conclusion: more women than men in this class are COGS majors, and more men than women are DSC majors [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=27|S27]].

## Choosing the right plot

Match the plot to the variables you have:

| Variables | Plots | Stats listed |
| --- | --- | --- |
| 1 quantitative | box plots, histograms ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) | |
| 1 qualitative | bar plots, pie charts ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) | |
| Quantitative-quantitative | scatterplot ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) | Pearson's correlation ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) |
| Quantitative-qualitative | bar, side-by-side box plots ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) | t-test ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) |
| Qualitative-qualitative | contingency table / heatmap ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) | Chi-squared test ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28\|S28]]) |

The takeaway is to be able to choose the right plot for the variables you are investigating or the questions you are asking [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28|S28]]. The tests named here are not explained in lecture.

<!-- poll -->
> [!question] Practice: lecture poll (S29)
> Why is it important to do univariate analysis? Select all that apply. (A) It proves that one variable causes changes in another variable. (B) It helps detect outliers or weird values. (C) It reveals a variable’s distribution/spread. (D) It helps determine which models and statistical tests are appropriate.

> [!note]- Answer
> (B), (C) and (D). Univariate EDA checks for impossible values and outliers and looks at the distribution and skew; outliers can bias results, and a variable's distribution and spread greatly influence which models and analyses you can use ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=11|S11]]). (A) is wrong: causation is not something EDA proves, and even a trend in a scatterplot shows only an association ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]]). The poll slide itself marks no answer; this follows from S11 and S24.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S30)
> You find a strong, linear relationship between two quantitative variables (A and B). What can you conclude? (A) A causes B. (B) B causes A. (C) A is associated with B. (D) They are independent. (E) I don’t know / I’m not sure.

> [!note]- Answer
> (C). A scatterplot trend detects an association between quantitative variables, and correlation ≠ causation, so neither causal direction can be concluded ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]]). The poll slide itself marks no answer; this follows from S24.
<!-- /poll -->

## Know for the exam

- [ ] Describe the data science process and explain the purpose of exploratory data analysis (EDA) [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=3|S3]] **(learning goal)**
- [ ] Generate a specific, answerable question about a dataset [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=3|S3]]
- [ ] Apply a checklist of guiding questions to explore a new dataset [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=3|S3]]
- [ ] Choose an appropriate univariate or bivariate plot for each question [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=3|S3]]
- [ ] Remember that the learning goals tell you exactly what you will be tested on [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=3|S3]]
- [ ] Name the three EDA steps and the checks in each: dataset size and variable types and missing data, then outliers and distribution, then relationships ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=7|S7]], [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=9|S9]], [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=11|S11]], [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=23|S23]])
- [ ] Explain why summary statistics alone are not enough, with Anscombe's Quartet [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=13|S13]]
- [ ] Explain why you must justify removing outliers [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=17|S17]]
- [ ] Explain class imbalance and why correlation is not causation ([[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=20|S20]], [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=24|S24]])
- [ ] Reproduce the plot-choice map [[COGS 109 Lecture 03 Slides - Data Exploration and EDA.pdf#page=28|S28]]
