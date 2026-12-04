# COGS 109 Lecture 04: Simple linear regression

## What this lecture is about

Simple linear regression (SLR) is the first real model of the course: it describes the relationship between two variables with a straight line [[COGS 109 Lecture 04 Slides.pdf#page=5|S5]]. It is a basic model, but it teaches core ideas that set up more complex models later, such as logistic regression and neural networks, which are built on linear regression [[COGS 109 Lecture 04 Slides.pdf#page=5|S5]] %%T 6:16%%. You will learn the model equation and how to read its coefficients, the assumptions behind it, how the line is fit by least squares, and how to judge the fit with RSE and R² [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]]. The running example is exam score predicted from hours studied [[COGS 109 Lecture 04 Slides.pdf#page=10|S10]].

Every model in the course follows the same order: context, model definition, assumptions, fitting, interpretation, evaluation, applications, strengths and limitations [[COGS 109 Lecture 04 Slides.pdf#page=4|S4]]. Expect most of these elements each time a model is introduced %%T 5:10%%.

## The model

SLR is a special case of the statistical learning framework for regression, $Y = f(X) + \epsilon$ [[COGS 109 Lecture 04 Slides.pdf#page=7|S7]]:

- $Y$: output, response. [[COGS 109 Lecture 04 Slides.pdf#page=7|S7]]
- $X$: predictors, features. [[COGS 109 Lecture 04 Slides.pdf#page=7|S7]]
- $f$: the unknown function we are trying to estimate.
- $\epsilon$: irreducible error [[COGS 109 Lecture 04 Slides.pdf#page=7|S7]].

In SLR the unknown function $f$ is a line [[COGS 109 Lecture 04 Slides.pdf#page=8|S8]], which shrinks the problem to estimating two numbers %%T 7:12%%:

$$Y = \beta_0 + \beta_1 X + \epsilon$$
[[COGS 109 Lecture 04 Slides.pdf#page=8|S8]]

- $\beta_0$: the "y-intercept," or expected $Y$ when $X = 0$. [[COGS 109 Lecture 04 Slides.pdf#page=8|S8]]
- $\beta_1$: the "slope," or expected change in $Y$ for a 1-unit increase in $X$.
- $\beta_0$ and $\beta_1$ are the unknown coefficients/parameters we are trying to estimate; $\epsilon$ is the irreducible error [[COGS 109 Lecture 04 Slides.pdf#page=8|S8]].

> [!definition]
> This is the line $Y = mx + b$ "but rearranged": $\beta_1$ plays the role of $m$ (the slope) and $\beta_0$ the role of $b$ (the y-intercept) [[COGS 109 Lecture 04 Slides.pdf#page=8|S8]]. Written with an approximation sign, the same idea is $Y \approx \beta_0 + \beta_1 X$, which assumes an approximately linear relationship between $X$ and $Y$ [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=79&selection=104,2,113,1|ISLP p. 70]] %%q: It assumes that there is approximately a linear relationship between X and Y .%%

To make the slope concrete: if $\beta_1 = 1$, then raising $X$ by 1 raises $Y$ by 1; if $\beta_1 = 2$, raising $X$ by 1 raises $Y$ by 2 %%T 8:50%%. In this class, stating that $\beta_1$ is the slope and $\beta_0$ the intercept is not enough: you also interpret what each means in terms of the problem %%T 10:36%% **(instructor emphasis)** [[COGS 109 Lecture 04 Slides.pdf#page=8|S8]].

The error term is a catch-all: the true relationship is probably not linear, other variables may cause variation in the response, and there may be measurement error [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=81&selection=281,2,282,12|ISLP p. 72]] %%q: The error term is a catch-all for what we miss with this simple model%%

### Hypotheses about the slope

Fitting the model amounts to testing a hypothesis about the coefficients %%T 10:50%%.

- $H_0$: the null hypothesis is that $\beta_1 = 0$; there is no relationship between $X$ and $Y$. If $\beta_1 = 0$, then $X$ does not matter and $Y$ is just $\beta_0$ %%T 11:22%%.
- $H_A$: the alternative hypothesis is that $\beta_1 \neq 0$; there is a relationship between $X$ and $Y$ [[COGS 109 Lecture 04 Slides.pdf#page=9|S9]].

> [!warning] Common confusion
> The alternative hypothesis says there is a relationship, not which direction it runs: $\beta_1 \neq 0$ covers both positive and negative slopes. Claiming a positive (or negative) relationship is a separate, more specific hypothesis %%T 18:26%% [[COGS 109 Lecture 04 Slides.pdf#page=9|S9]].

> [!example] Worked example
> Model exam score from hours studied: $\text{ExamScore} = \beta_0 + \beta_1 \text{HoursStudied} + \epsilon$. You fit it and get $\hat\beta_0 = 3.4$ and $\hat\beta_1 = 1.5$. What are $H_0$ and $H_A$, and what do the coefficients mean? [[COGS 109 Lecture 04 Slides.pdf#page=10|S10]]
> $H_0$ is $\beta_1 = 0$ (no relationship between hours studied and exam score) and $H_A$ is $\beta_1 \neq 0$ [[COGS 109 Lecture 04 Slides.pdf#page=9|S9]]. The intercept 3.4 is the expected exam score at 0 hours studied, a baseline: someone who studies 0 hours gets 3.4 on average. The slope 1.5 is the expected change in exam score for each additional hour studied [[COGS 109 Lecture 04 Slides.pdf#page=8|S8]] [[COGS 109 Lecture 04 Slides.pdf#page=10|S10]] %%T 15:54%%.
> Expect this kind of interpretation question on an exam %%T 16:43%%.

### Goal and attributes of the model

For every model you should be able to recall its goal and attributes (the table from week one) %%T 19:02%% **(instructor emphasis)**. For SLR, the highlighted cells are Prediction and Inference, Supervised: Regression, Parametric, Flexibility LOW and Interpretability HIGH [[COGS 109 Lecture 04 Slides.pdf#page=11|S11]].

Why these? SLR serves both prediction (predicting something accurately) and inference (learning about the relationship between $X$ and $Y$). It is supervised because it predicts an outcome, and regression because that outcome is quantitative. It is parametric because it has a rigid, fixed shape, a line, and that rigidity is why flexibility is low and interpretability is high %%T 19:09%% [[COGS 109 Lecture 04 Slides.pdf#page=11|S11]].

### Terminology

These terms recur all quarter [[COGS 109 Lecture 04 Slides.pdf#page=12|S12]]:

- $x_i$: the predictor (hours studied). [[COGS 109 Lecture 04 Slides.pdf#page=12|S12]]
- $y_i$: the actual outcome (the actual exam scores). [[COGS 109 Lecture 04 Slides.pdf#page=12|S12]]
- $\hat f(x_i)$ or $\hat y_i$: the predicted outcome, or fitted value. The two notations mean the same thing, and any hat marks a model prediction %%T 21:07%%. Every point on the fitted line is a $\hat y_i$; the individual data points are the $y_i$.
- Residual or error: how the prediction deviates from the actual outcome, $y_i - \hat f(x_i)$ [[COGS 109 Lecture 04 Slides.pdf#page=12|S12]].

## Assumptions: when to use the model

SLR is only trustworthy when four assumptions hold. Each of slides S13 to S16 pairs a good case (green check) with a violating case (red X), with the data above and the residuals $y - \hat y$ below [[COGS 109 Lecture 04 Slides.pdf#page=13|S13]]. The residual plots are the diagnostic plots: the violations are often hard to see in the raw data but easy to see in the residuals, and you will make them in your homework %%T 22:42%%.

| Assumption | Meaning | What the violating example shows |
| --- | --- | --- |
| 1. Linearity | Linear relationship between $X$ and $Y$ [[COGS 109 Lecture 04 Slides.pdf#page=13\|S13]] | The data curve (rise then fall) while the fitted line is nearly flat, and the residuals plotted against predicted score form an arch [[COGS 109 Lecture 04 Slides.pdf#page=13\|S13]] |
| 2. Independent errors | Errors/residuals are uncorrelated [[COGS 109 Lecture 04 Slides.pdf#page=14\|S14]] | Residuals are plotted against the order in which data was collected; the bad case drifts up and down in long swings instead of bouncing around zero [[COGS 109 Lecture 04 Slides.pdf#page=14\|S14]] |
| 3. Homoscedasticity | Errors/residuals have constant variance [[COGS 109 Lecture 04 Slides.pdf#page=15\|S15]] | The residuals are tightly clustered at low predicted scores and spread out much more at high predicted scores (a funnel) [[COGS 109 Lecture 04 Slides.pdf#page=15\|S15]] |
| 4. Normality of errors | Errors/residuals are normally distributed [[COGS 109 Lecture 04 Slides.pdf#page=16\|S16]] | A histogram of residuals is compared to a normal curve; the two red cases are two-humped (bimodal) and strongly lopsided (skewed), unlike the bell-shaped good case [[COGS 109 Lecture 04 Slides.pdf#page=16\|S16]] |

Some intuition for each:

- Linearity: if the true relationship is a curve, such as a medium amount of studying earning the highest grade while more studying lowers it, a line misses the pattern, and the residuals are not scattered evenly around the zero line %%T 23:20%% [[COGS 109 Lecture 04 Slides.pdf#page=13|S13]].
- Independence: errors that are correlated in time, like daily temperature (hot yesterday means probably hot today), show up as a pattern when you plot residuals against collection order %%T 25:04%% [[COGS 109 Lecture 04 Slides.pdf#page=14|S14]]. Residuals can also be correlated with hours studied rather than time, so ideally plot both %%T 30:05%%.
- Normality is the only assumption about the shape of the residuals, which is why it is the one checked with a histogram (a density plot also works) %%T 27:52%% [[COGS 109 Lecture 04 Slides.pdf#page=16|S16]].

The figures do not explain further how to test each assumption [[COGS 109 Lecture 04 Slides.pdf#page=13|S13]].

> [!warning] Common confusion
> A violation is not always fatal. Residuals that are only slightly skewed can be acceptable if you just want a rough approximation, but strongly skewed or bimodal residuals mean you should use a different model. Deciding which residuals to plot takes experience and depends on the context of how the data were collected; how to handle problems comes later in the course %%T 31:56%% [[COGS 109 Lecture 04 Slides.pdf#page=16|S16]].

The standard error formulas are strictly valid only if the errors have common variance and are uncorrelated, but the formula "still turns out to be a good approximation" when that is not exactly true [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=84&selection=279,18,280,37|ISLP p. 75]] %%q: This is clearly not true in Figure 3.1, but the formula still turns out to be a good approximation.%%

## Fitting the model

### Cost and RSS

Fitting needs a way to say how wrong the model is.

- Cost/loss of a model: how wrong a model's predictions are, summarized as a single number. (Statistics and machine learning use different names for the same idea %%T 33:39%%.)
- Cost/loss function: the formula that measures the cost/loss. The mean squared error is one example %%T 34:06%%.
- Fitting a model means choosing the parameter values that make the cost/loss as small as possible, that is, minimizing the cost/loss function.
- For SLR, the cost/loss function is the residual sum of squares (RSS) [[COGS 109 Lecture 04 Slides.pdf#page=17|S17]]:

$$\text{RSS} = \sum_{i=1}^{n} \left(y_i - \hat f(x_i)\right)^2$$
[[COGS 109 Lecture 04 Slides.pdf#page=17|S17]]

Here $y_i$ is the actual outcome, $\hat f(x_i)$ is the prediction for $x_i$, and $n$ is the number of observations (the sum runs from $i=1$ to $n$) [[COGS 109 Lecture 04 Slides.pdf#page=17|S17]] [[COGS 109 Lecture 04 Slides.pdf#page=18|S18]]. RSS is the mean squared error without the $\frac{1}{n}$ term; the reason for dropping it is that it makes the math nicer %%T 35:50%% [[COGS 109 Lecture 04 Slides.pdf#page=17|S17]].

> [!definition]
> Ordinary least squares (OLS): fitting a simple linear regression model by finding the values of $\hat\beta_0, \hat\beta_1$ that minimize the RSS [[COGS 109 Lecture 04 Slides.pdf#page=18|S18]]. In plain terms, you are finding the line that best describes all the data points %%T 36:58%%. It is called the least squares criterion, by far the most common approach [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=80&selection=314,4,318,9|ISLP p. 71]] %%q: by far the most common approach involves minimizing the least squares criterion%%

### Finding the minimum

The RSS can be pictured as a bowl-shaped function of $\hat\beta_0$ and $\hat\beta_1$, with the minimum marked at the bottom. To find that minimum, set the partial derivative with respect to each parameter to zero and solve the resulting equations together (the calculus is from Math 20C) [[COGS 109 Lecture 04 Slides.pdf#page=19|S19]]:

$$\frac{\partial \text{RSS}}{\partial \beta_j} = \frac{\partial \sum_{i=1}^{n} (y_i - \hat y_i)^2}{\partial \beta_j} = 0$$
[[COGS 109 Lecture 04 Slides.pdf#page=19|S19]]

Here $\beta_j$ stands for each parameter in turn ($\beta_0$ and $\beta_1$), and $\hat y_i$ is the predicted value for $x_i$ [[COGS 109 Lecture 04 Slides.pdf#page=19|S19]]. You will not do this by hand in this class %%T 40:02%%. Setting the derivative to zero works here because the minimum is where the function stops changing; a more complicated function can have many such points and needs other optimization methods, which come up with neural networks %%T 40:45%% [[COGS 109 Lecture 04 Slides.pdf#page=19|S19]].

### Closed-form solution

Solving gives a closed-form solution [[COGS 109 Lecture 04 Slides.pdf#page=20|S20]]:

$$\hat\beta_1 = \frac{\sum_{i=1}^{n} (x_i - \bar x)(y_i - \bar y)}{\sum_{i=1}^{n} (x_i - \bar x)^2} \qquad \hat\beta_0 = \bar y - \hat\beta_1 \bar x$$
[[COGS 109 Lecture 04 Slides.pdf#page=20|S20]]

where $\bar x = \frac{1}{n}\sum_{i=1}^{n} x_i$ and $\bar y = \frac{1}{n}\sum_{i=1}^{n} y_i$. Here $\hat\beta_1$ is the slope estimate, $\hat\beta_0$ is the y-intercept estimate, $x_i$ and $y_i$ are the $i$th predictor and outcome values, $n$ is the number of observations, and $\bar x$, $\bar y$ are their means [[COGS 109 Lecture 04 Slides.pdf#page=20|S20]].

You will not be asked to derive this, but it is "an elegant mathematical solution to be aware of" [[COGS 109 Lecture 04 Slides.pdf#page=20|S20]] %%T 40:02%%. "Linear regression has a closed-form solution" refers to formulas like these, which say the same thing you already know, the slope and the intercept, in math %%T 40:36%%. These same two formulas are equation (3.4) in ISLP [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=80&selection=520,0,520,34|ISLP p. 71]] %%q: The least squares approach chooses%%

### Fitting in Python

Software does the fitting for you, with the statsmodels package [[COGS 109 Lecture 04 Slides.pdf#page=21|S21]] %%T 41:44%%:

1. `import statsmodels.api as sm`
2. `X = sm.add_constant(x)` adds a column of 1s.
3. `model = sm.OLS(y, X).fit()` fits the model.
4. `model.summary()` shows the fitted parameter values (beta).

Homework 2 walks through fitting linear regression models [[COGS 109 Lecture 04 Slides.pdf#page=21|S21]]. Note what step 3 does: `sm.OLS()` only specifies the model, and `.fit()` does the actual fitting [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=127&selection=113,24,117,23|ISLP p. 118]] %%q: it specifies the model, and then model.fit() does the actual fitting%%

### Population line versus least-squares line

- Population line (unknown): $Y = \beta_0 + \beta_1 X + \epsilon$.
- Least-squares line (estimated from a sample of data): $\hat y = \hat\beta_0 + \hat\beta_1 x + \epsilon$ [[COGS 109 Lecture 04 Slides.pdf#page=22|S22]].

Your data are a sample, not the whole population. The population line is what you would get if you had all the data from the population; it is the true answer, and you never see it %%T 42:28%%. Each sample gives a slightly different least-squares line scattered around the population line, and the average of many different least-squares lines is the population line [[COGS 109 Lecture 04 Slides.pdf#page=22|S22]].

> [!warning] Common confusion
> The difference between the two lines "may seem subtle and confusing." Different data sets generated from the same true model give slightly different least squares lines, but the population line does not change [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=82&selection=136,27,137,54|ISLP p. 73]] %%q: different data sets generated from the same true model result in slightly different least squares lines%%

Compare this to estimating a population mean with a sample mean: the least squares estimates are unbiased, so averaged over a huge number of data sets, the estimates would be "spot on" [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=83&selection=286,56,287,35|ISLP p. 74]] %%q: then the average of these estimates would be spot on%%

## Interpreting the coefficients

### Standard error and confidence intervals

Because you only have estimates, you need to say how uncertain they are. Standard error quantifies the sampling variability of a parameter: the average amount that $\hat\beta_0$ and $\hat\beta_1$ differ from the true $\beta_0$ and $\beta_1$ [[COGS 109 Lecture 04 Slides.pdf#page=23|S23]].

$$\text{SE}(\hat\beta_1) = \sqrt{\frac{\hat\sigma^2}{\sum_{i=1}^{n}(x_i - \bar x)^2}}, \qquad \text{SE}(\hat\beta_0) = \sqrt{\hat\sigma^2\left(\frac{1}{n} + \frac{\bar x^2}{\sum_{i=1}^{n}(x_i - \bar x)^2}\right)}$$
[[COGS 109 Lecture 04 Slides.pdf#page=23|S23]]

You will never be asked to reproduce these equations; they are there because standard error matters for confidence intervals %%T 44:00%% **(instructor emphasis)** [[COGS 109 Lecture 04 Slides.pdf#page=23|S23]]. Here $\hat\sigma^2$ is not defined in S23 (in ISLP, $\sigma^2 = \text{Var}(\epsilon)$ and that it is estimated from the data); $n$, $x_i$ and $\bar x$ are as above [[COGS 109 Lecture 04 Slides.pdf#page=23|S23]] [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=84&selection=334,3,341,49|ISLP p. 75]] %%q: In general, σ 2 is not known, but can be estimated from the data.%%

A confidence interval (CI) is a range of values computed from a single sample that tells you about the uncertainty of the estimate %%T 44:13%%:

$$\hat\beta \pm 2 \cdot \text{SE}(\hat\beta)$$
[[COGS 109 Lecture 04 Slides.pdf#page=23|S23]]

where $\hat\beta$ is a coefficient estimate and $\text{SE}(\hat\beta)$ its standard error [[COGS 109 Lecture 04 Slides.pdf#page=23|S23]].

$\text{SE}(\hat\beta_1)$ is smaller when the $x_i$ are more spread out, because "intuitively we have more leverage to estimate a slope" then [[COGS 109 Lecture 04 Slides.pdf#page=23|S23]] [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=84&selection=297,21,301,41|ISLP p. 75]] %%q: intuitively we have more leverage to estimate a slope when this is the case%%

> [!definition]
> A 95% CI means: if you take 100 samples (datasets) from the population and calculate a 95% CI for each, 95 of those 100 CIs would contain the true value of $\beta$ and 5 would not [[COGS 109 Lecture 04 Slides.pdf#page=24|S24]]. In the figure, each sample's interval is one line, and a few miss the true value purely through sampling variability %%T 45:11%%. Put another way: if we take repeated samples, 95% of the intervals will contain the true unknown value of the parameter [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=84&selection=398,13,399,13|ISLP p. 75]] %%q: 95% of the intervals will contain the true unknown value of the parameter%%

> [!warning] Common confusion
> A confidence level is not a probability. It describes how the procedure behaves across repeated samples, not the chance that this one interval contains $\beta$. The poll below tests this because it is a very common misconception %%T 48:10%% **(instructor emphasis)** [[COGS 109 Lecture 04 Slides.pdf#page=24|S24]].

### Reading Python output

The example OLS output on S25 shows the `coef` column holding $\hat\beta_0$ (intercept) and $\hat\beta_1$ (hours), a column of p-values for the parameters, and the 95% confidence intervals for each [[COGS 109 Lecture 04 Slides.pdf#page=25|S25]]. A coefficient is significant when its p-value is below .05; in this example both coefficients are %%T 45:49%% [[COGS 109 Lecture 04 Slides.pdf#page=25|S25]].

To report the hours interval, say: "We are 95% confident that for each additional hour of studying ($X$) is associated with an increase of between 3.99 and 5.18 points in exam score ($Y$) on average" [[COGS 109 Lecture 04 Slides.pdf#page=25|S25]]. This is the wording to use for a confidence interval, and you will practice it %%T 46:11%%.

### p-values and the null hypothesis

The p-value column tells you whether a coefficient is significant [[COGS 109 Lecture 04 Slides.pdf#page=25|S25]] %%T 17:23%%. A small p-value indicates it is unlikely to observe such a substantial association between the predictor and the response due to chance, in the absence of any real association, so we can infer there is an association [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=86&selection=149,0,150,78|ISLP p. 77]] %%q: a small p-value indicates that it is unlikely to observe such a substantial association%% We reject the null hypothesis when the p-value is small enough [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=86&selection=161,32,172,1|ISLP p. 77]] %%q: We reject the null hypothesis—that is, we declare a relationship to exist between X and Y%%

With a lot of data, p-values come out very small almost automatically. p-values are still used in regression, but with large samples people sometimes turn to another measure such as effect size, which this course does not cover %%T 17:48%% [[COGS 109 Lecture 04 Slides.pdf#page=25|S25]].

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> You fit the model predicting exam score from study hours and find that the 95% confidence interval for β₁ is [2.4, 4.3]. Which of the following are true? Select all that apply. (A) There is a 95% probability β₁ lies in this specific interval. (B) 95% of students will gain between 2.4 and 4.3 points for each extra hour they study. (C) We are 95% confident that each additional hour of studying is associated with an average increase of 2.4 to 4.3 points in exam score. (D) Across repeated samples, 95% of CIs will contain the true β₁.

> [!note]- Answer
> (C) and (D), confirmed aloud after the vote. Confidence intervals are not probabilities, and mixing the two up is a very common misconception %%T 48:07%%. A 95% CI means that if you took 100 samples and computed a CI for each, 95 of those CIs would contain the true value of β ([[COGS 109 Lecture 04 Slides.pdf#page=24|S24]]); that is (D), and it is why (A) is wrong, since the statement is about the procedure across samples rather than a probability for this one interval. S25's own report wording is "We are 95% confident that for each additional hour of studying … is associated with an increase of between … points in exam score … on average" ([[COGS 109 Lecture 04 Slides.pdf#page=25|S25]]); that is (C). (B) is wrong because the interval is about the average change per hour (the slope), not about 95% of individual students ([[COGS 109 Lecture 04 Slides.pdf#page=25|S25]]).
<!-- /poll -->

## Evaluating the model

### MSE and RSE

For regression the evaluation metric is mean squared error (MSE), but MSE is in squared units rather than the original units of $Y$. The residual standard error (RSE) fixes this: it is in units of $Y$, is easier to interpret, and takes into account degrees of freedom. It measures how far on average the observed values deviate from the fitted line [[COGS 109 Lecture 04 Slides.pdf#page=27|S27]].

$$\text{MSE} = \frac{1}{n}\sum_{i=1}^{n}\left(y_i - \hat f(x_i)\right)^2 \qquad \text{RSE} = \sqrt{\frac{\text{RSS}}{n-2}}, \quad \text{where } \text{RSS} = \sum_{i=1}^{n}(y_i - \hat y_i)^2$$
[[COGS 109 Lecture 04 Slides.pdf#page=27|S27]]

Here $n$ is the number of observations, $y_i$ the actual value, $\hat f(x_i)$ and $\hat y_i$ the fitted value, and RSS the residual sum of squares [[COGS 109 Lecture 04 Slides.pdf#page=27|S27]]. The reason for the $n-2$ denominator is not explained in lecture.

Example from the Advertising data: the RSE is 3.26, meaning actual sales in each market deviate from the true regression line by approximately 3,260 units on average [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=87&selection=79,2,80,43|ISLP p. 78]] %%q: Roughly speaking, it is the average amount that the response will deviate from the true regression line.%% Whether that is acceptable depends on the problem context [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=87&selection=196,0,203,15|ISLP p. 78]] %%q: whether or not 3,260 units is an acceptable prediction error depends on the problem context%%

### R²

$R^2 \in [0,1]$ is the proportion of variance in $Y$ explained by $X$. For simple linear regression, $R^2 = r^2$ (the squared Pearson correlation) [[COGS 109 Lecture 04 Slides.pdf#page=28|S28]].

$$R^2 = 1 - \frac{RSS}{TSS}, \qquad TSS = \sum_{i=1}^{n}(y_i - \bar y)^2$$
[[COGS 109 Lecture 04 Slides.pdf#page=28|S28]]

Here RSS is as on S27, TSS is the total sum of squares, $y_i$ the actual value and $\bar y$ the mean of the $y_i$ [[COGS 109 Lecture 04 Slides.pdf#page=28|S28]] (S28 does not name TSS in words; ISLP does).

<!-- poll -->
> [!question] Practice: lecture poll (S29)
> You fit the model predicting exam score from study hours and find that RSE = 5.2. What is the best interpretation? (A) 95% of students' exam scores fall within 5.2 points of the regression line. (B) The model explains 5.2% of the variance in exam scores. (C) Each additional hour of studying is associated with a 5.2-point increase in exam score. (D) Students' actual exam scores typically differ from the regression line's predictions by about 5.2 points.

> [!note]- Answer
> (D). RSE is in units of Y and measures how far on average the observed values deviate from the fitted line ([[COGS 109 Lecture 04 Slides.pdf#page=27|S27]]). Explained variance is R², not RSE ([[COGS 109 Lecture 04 Slides.pdf#page=28|S28]]), and the effect of an extra hour is the slope. The poll slide marks no answer, and it was not reached in class; this follows from S27 and S28.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S30)
> You fit the model predicting exam score from study hours and find that R² = .88. What is the best interpretation? (A) 88% of the variability in exam scores is explained by the linear relationship with study hours. (B) The correlation between study hours and exam score is 0.88. (C) Studying causes 88% of a student's exam score. (D) The model correctly predicts exam scores for 88% of students.

> [!note]- Answer
> (A). R² is the proportion of variance in Y explained by X ([[COGS 109 Lecture 04 Slides.pdf#page=28|S28]]). (B) is wrong: in simple linear regression R² = r², so .88 is the squared correlation, not the correlation ([[COGS 109 Lecture 04 Slides.pdf#page=28|S28]]). (C) and (D) are not what R² says. The poll slide marks no answer, and it was not reached in class; this follows from S28.
<!-- /poll -->

Both sums of squares have a plain meaning: TSS measures the total variance in the response [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=88&selection=81,11,81,58|ISLP p. 79]] %%q: TSS measures the total variance in the response%% and RSS measures the variability left unexplained after the regression [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=88&selection=87,38,88,56|ISLP p. 79]] %%q: RSS measures the amount of variability that is left unexplained after performing the regression%%

> [!warning] Common confusion
> RSE and $R^2$ answer different questions. RSE is in the units of $Y$, so it is hard to say what counts as a good value; $R^2$ always lies between 0 and 1 but it is still hard to say what is a good value, and this depends on the application [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=88&selection=165,71,168,4|ISLP p. 79]] %%q: it can still be challenging to determine what is a good R2 value%%

### Lab note: confidence versus prediction intervals

In the Boston lab from ISLP, at an lstat value of 10 the predicted medv is 25.05, with a 95% confidence interval of (24.47, 25.63) and a 95% prediction interval of (12.82, 37.28). The two intervals are centered at the same point, but the prediction interval is substantially wider [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=129&selection=189,10,191,10|ISLP p. 120]] %%q: the confidence and prediction intervals are centered around the same point%% No slide covers prediction intervals.

## Know for the exam

Learning goals "tell you exactly what you will be tested on" [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]]; they are the skills Prof. Lai wants you to have for exams %%T 4:16%%.

- [ ] Write the equation for a simple linear regression and describe its goal and attributes [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]] [[COGS 109 Lecture 04 Slides.pdf#page=11|S11]]. **(instructor emphasis)** %%T 19:02%%
- [ ] Interpret the coefficients of an SLR model in terms of the problem, and their confidence intervals, and state the null and alternative hypotheses for the slope [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]]. **(instructor emphasis)** %%T 16:43%%
- [ ] Identify whether a dataset satisfies or violates the assumptions of an SLR model: linearity, independent errors, homoscedasticity, normality of errors [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]] [[COGS 109 Lecture 04 Slides.pdf#page=13|S13]]–[[COGS 109 Lecture 04 Slides.pdf#page=16|S16]]. **(exam scope)** Expect plots like those on S13 to S16 and the question of which dataset violates the assumptions, including on this week's quiz %%T 28:43%%.
- [ ] Explain how the least squares line is fit, and how it differs from the population regression line [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]].
- [ ] Evaluate an SLR model using RSE and $R^2$ to judge how well the model fits [[COGS 109 Lecture 04 Slides.pdf#page=3|S3]].
- [ ] Know the closed-form slope and intercept formulas exist and what they say, but there is no need to derive them [[COGS 109 Lecture 04 Slides.pdf#page=20|S20]] %%T 40:02%%. You also do not need to reproduce the standard error equations [[COGS 109 Lecture 04 Slides.pdf#page=23|S23]] %%T 44:00%%.
- [ ] Know the terminology (cost/loss, residual, fitted value, and so on) [[COGS 109 Lecture 04 Slides.pdf#page=12|S12]] [[COGS 109 Lecture 04 Slides.pdf#page=17|S17]]. **(instructor emphasis)** %%T 33:27%%
- [ ] Remember that a 95% confidence interval is not a probability [[COGS 109 Lecture 04 Slides.pdf#page=24|S24]]. **(instructor emphasis)** %%T 48:10%%
