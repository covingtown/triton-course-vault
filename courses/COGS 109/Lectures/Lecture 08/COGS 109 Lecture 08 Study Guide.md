# COGS 109 Lecture 08: Diagnosing Problems in Linear Regression

## What this lecture is about

Linear regression only gives trustworthy answers when its assumptions hold, so you need to be able to spot violations and fix them. On Monday you saw fixes for violations of linearity and homoscedasticity. Today finishes the list: independence of errors, normality of residuals, and no multicollinearity ([[COGS 109 Lecture 08 Slides.pdf#page=4|S4]]). You also learn to check for outliers, and the session closes with the details of Group Project Checkpoint 1 and Exam 1.

## Where Monday left off

Three transformations were tied to three symptoms ([[COGS 109 Lecture 08 Slides.pdf#page=3|S3]]):

| Transformation | Fixes | Hint that you need it |
| --- | --- | --- |
| Polynomial, $b(X) = X^2$ | Violating linearity | Non-linear $y$ vs. $x$, curved residuals ([[COGS 109 Lecture 08 Slides.pdf#page=3\|S3]]) |
| $b(X) = \log(X)$ | Violating linearity | $X$ is right-skewed, $Y$ saturates as $X$ increases ([[COGS 109 Lecture 08 Slides.pdf#page=3\|S3]]) |
| $\log Y$ | Violating homoscedasticity | $Y$ is right-skewed, residuals fan out ([[COGS 109 Lecture 08 Slides.pdf#page=3\|S3]]) |

A residual plot shows non-constant variance as a funnel shape, and one remedy is to transform the response with a concave function such as log Y ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=112&selection=126,5,134,1|ISLP p. 103]] %%q: transform the response Y using a concave function such as log Y%%).

## Independence of errors

**Independent errors** means the errors (residuals) are uncorrelated ([[COGS 109 Lecture 08 Slides.pdf#page=5|S5]]). If one error is positive, that should tell you little or nothing about the sign of the next ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=110&selection=107,0,108,42|ISLP p. 101]] %%q: the fact that "i is positive provides little or no information about the sign of "i+1%%).

### How to see a violation

Plot the residuals ($y - \hat{y}$) against the order in which the data were collected. No clear pattern means independence holds. A fluctuating pattern means neighboring observations are related in time, so independence is violated ([[COGS 109 Lecture 08 Slides.pdf#page=5|S5]]). %%T 5:20%% %%T 5:36%%

With correlated errors you see "tracking", where adjacent residuals have similar values ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=111&selection=117,10,117,59|ISLP p. 102]] %%q: adjacent residuals tend to take on similar values%%).

A second quick check is the Durbin-Watson number in the regression summary. A value between 1 and 3 is usually OK, meaning no autocorrelation ([[COGS 109 Lecture 08 Slides.pdf#page=7|S7]]). It only catches data that are correlated sequentially. It does not catch one participant contributing many data points. %%T 10:57%% %%T 11:33%%

### Common ways to violate it

- Time series or seasonal data, where today's value builds on yesterday's: stock prices, daily temperatures, energy consumption, monthly sales ([[COGS 109 Lecture 08 Slides.pdf#page=6|S6]]).
- The same participant contributes multiple data points, so the rows are not independent ([[COGS 109 Lecture 08 Slides.pdf#page=6|S6]]). This is common in neuroscience and psychology experiments, where one person does many trials, and in sports data such as one player's many free throws. %%T 6:53%% %%T 7:45%% %%T 8:10%%

Errors can also be correlated outside time series too, for example when people in a height-from-weight study share a family or diet ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=111&selection=131,25,132,54|ISLP p. 102]] %%q: members of the same family, eat the same diet, or have been exposed to the same environmental factors%%).

### What a violation does

> [!warning] Common confusion
> A violation of independence does **not** change your coefficient estimates $\hat{\beta}$. It only distorts the standard errors and the 95% confidence intervals ([[COGS 109 Lecture 08 Slides.pdf#page=7|S7]]).

The standard errors come out too small, so the model claims less uncertainty than there really is ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=110&selection=134,23,135,44|ISLP p. 101]] %%q: if the error terms are correlated, we may have an unwarranted sense of confidence in our model%%). The reason: when one person contributes many trials, the model acts as if it has more data than it does, as if the sample size were the number of trials rather than the number of people. %%T 13:21%% %%T 13:32%% Doubled data make this vivid: the estimates stay the same but the model behaves as though the sample had size 2n when it has only n ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=110&selection=138,37,147,7|ISLP p. 101]] %%q: as if we had a sample of size 2n, when in fact we have only n samples%%).

Uncertainty matters in practice, for example when you want a range for where an investment will land, not only a single predicted growth number. %%T 9:43%%

You cannot detect the problem by staring at the standard errors; you have to think about how the data were collected, or look for correlated residuals. %%T 14:13%%

### The fix (not covered in this course)

Time series data call for a time-series or autoregressive model (ARIMA); a participant contributing multiple data points calls for a mixed-effects model ([[COGS 109 Lecture 08 Slides.pdf#page=7|S7]]). Neither is expected in your group project. If your project data violate independence, you note it and move on. %%T 12:03%% %%T 12:36%%

## Normality of errors (residuals)

The residuals should be roughly normally distributed ([[COGS 109 Lecture 08 Slides.pdf#page=8|S8]]). This is about the residuals, not about the predictors or the outcome. %%T 15:23%%

### How to diagnose

1. **Histogram of residuals.** A bimodal shape or a skewed shape (left- or right-skewed) is a violation. Checking the histogram matters because the $y$ vs. $x$ plot alone can hide the problem, for example two "bumps" that look like a line. ([[COGS 109 Lecture 08 Slides.pdf#page=8|S8]]) %%T 15:07%% %%T 15:29%%
2. **Q-Q plot** (quantile-quantile plot). It compares two probability distributions by plotting their quantiles against each other. To check normality it plots the sorted residuals (y-axis) against the normal distribution (x-axis) ([[COGS 109 Lecture 08 Slides.pdf#page=9|S9]]). Points on the diagonal line mean the residuals are normal; deviations mean non-normality ([[COGS 109 Lecture 08 Slides.pdf#page=9|S9]]).

In Python use `sm.qqplot(df, line='45')`. What you pass in must be the residuals (actual outcome minus predicted outcome after you fit the model), not your raw data. The diagonal is a 45-degree "unity" line, where 0 lines up with 0 and 1 with 1. %%T 18:56%% %%T 19:08%% %%T 19:41%%

A Q-Q plot is useful because a histogram is hard to judge by eye, especially with different bin counts. No real data fall perfectly on the line, so small wobbles at the tails are negligible. %%T 20:03%% %%T 18:25%%

### The fix

Take the log of the outcome. $\log(Y)$ fixes a right-skewed $Y$, fanned residuals (heteroscedasticity) and non-normality ([[COGS 109 Lecture 08 Slides.pdf#page=10|S10]]). After refitting, plot the histogram and the Q-Q plot again to confirm the violation is gone: the residuals should look more normal and the points should fall along the 45-degree line ([[COGS 109 Lecture 08 Slides.pdf#page=11|S11]]). %%T 22:36%% %%T 22:43%%

> [!warning] Common confusion
> Once you log the outcome, your coefficients mean something different. $\hat{\beta} \times 100$ is the % change in $Y$ per 1-unit change in $X$. Said another way, a 1-unit change in $X$ is associated with about a $\hat{\beta} \times 100\,\%$ change in $Y$ ([[COGS 109 Lecture 08 Slides.pdf#page=10|S10]]). Here $\hat{\beta}$ is the fitted coefficient on $X$ in the model for $\log(Y)$.

## No multicollinearity

**No multicollinearity** means the predictors are not highly correlated with each other ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). It matters because when two predictors rise and fall together, it is hard to tell how each one separately relates to the response ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=115&selection=203,39,204,65|ISLP p. 106]] %%q: it can be difficult to determine how each one separately is associated with the response%%).

### How to diagnose

**Correlation matrix.** Compute the correlation between all predictors (`print(df.corr())`) ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). With a huge number of predictors, a giant matrix is unreasonable to scan. %%T 24:09%% A correlation matrix can miss collinearity among three or more variables even when no single pair is highly correlated ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=117&selection=259,36,261,48|ISLP p. 108]] %%q: not all collinearity problems can be detected by inspection of the correlation matrix%%).

**Variance Inflation Factor (VIF).** One number per predictor:

$$\text{VIF}_j = \frac{1}{1 - R_j^2}$$
([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]])

A large VIF (> 5) shows high collinearity ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). In Python: `variance_inflation_factor(X.values, i) for i in range(X.shape[1])`.

Symbols: $j$ indexes a predictor, so you compute a VIF for each predictor ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). %%T 29:13%% $R_j^2$ is the $R^2$ from regressing predictor $X_j$ on all of the other predictors ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=117&selection=372,0,374,10|ISLP p. 108]] %%q: onto all of the other predictors%%). If $R_j^2$ is close to one, the VIF is large. The smallest possible VIF is 1, meaning no collinearity, and the rule of thumb is that a value above 5 or 10 is a problem ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=117&selection=310,7,320,12|ISLP p. 108]] %%q: a VIF value that exceeds 5 or 10 indicates a problematic amount of collinearity%%).

> [!example] Worked example
> In the Credit data, regressing balance on age, rating and limit gives VIFs of 1.01, 160.67 and 160.59, so rating and limit are heavily collinear ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=118&selection=22,0,22,73|ISLP p. 109]] %%q: indicates that the predictors have VIF values of 1.01, 160.67, and 160.59%%). With them both in the model, the standard error of the limit coefficient grew 12-fold and its p-value rose to 0.701, so limit's importance was masked ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=117&selection=241,18,247,60|ISLP p. 108]] %%q: the importance of the limit variable has been masked due to the presence of collinearity%%).

### The fixes

- **Remove** one of the covarying variables and refit, then recompute the VIFs to see whether anything is still high. Often one variable captures what both did. ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]) %%T 27:16%% %%T 27:30%% Dropping a collinear variable usually costs little fit, because its information is redundant ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=118&selection=25,7,25,69|ISLP p. 109]] %%q: The first is to drop one of the problematic variables from the regression.%%)
- **Combine** the variables into one ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). Example from lecture: applications to a school and acceptances are highly correlated, but dividing acceptances by applications gives one acceptance-rate variable. %%T 26:22%% %%T 26:42%% Homework 3 shows this.
- **Regularization** or **PCA** also fix it, but come later in the course ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). For now you only need to know how to *diagnose* multicollinearity (instructor emphasis). %%T 28:48%%

> [!warning] Common confusion
> Dummy variables for one categorical predictor (for example the regions East, West, Midwest, South) are not the target here: they are one predictor split into several columns. Multicollinearity is discussed for continuous quantitative predictors, and whether a VIF applies to two correlated categorical predictors was left unanswered in lecture. ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]) %%T 30:09%% %%T 30:36%%

## Outliers

Check every variable for outliers ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]]). You may remove them, but you must state your criteria. The rule uses the interquartile range (IQR):

1. $Q_1$ = the 25th percentile and $Q_3$ = the 75th percentile of the data; `iqr = q3 - q1` ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]]).
2. `lower_bound = q1 - 1.5 * iqr` and `upper_bound = q3 + 1.5 * iqr` ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]]).
3. Any point below the lower bound or above the upper bound is an outlier ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]]).

The IQR is the middle two quarters of the data, from the 25th to the 75th percentile ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]]). %%T 31:37%%

Removal needs judgment. A height of 510 inches is a typing error you can remove or correct, but an unusual but reasonable age in a class of mostly younger students is unusual yet valid, so it is not an outlier to delete. Explain why you remove anything. There is no hard rule, and with a large sample (for example 777 observations) one point may not ruin the fit. %%T 31:53%% %%T 32:10%% %%T 33:13%% %%T 34:41%%

Care is needed, since an outlier can instead signal a deficiency with the model, such as a missing predictor ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=113&selection=195,9,196,25|ISLP p. 104]] %%q: care should be taken, since an outlier may instead indicate a deficiency with the model%%). Studentized residuals, where values beyond 3 in absolute value are possible outliers ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=113&selection=168,2,168,36|ISLP p. 104]] %%q: computed by dividing each residual ei by its estimated standard%%). An unusual predictor value (high leverage) matters more for the fit: high leverage observations tend to have a sizable impact on the estimated regression line ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=114&selection=138,36,139,49|ISLP p. 105]] %%q: high leverage observations tend to have a sizable impact on the estimated regression line%%).

## Quick reference

| Assumption | Diagnose with | Fix |
| --- | --- | --- |
| Independence | Residuals vs. collection order; Durbin-Watson between 1 and 3 is usually OK ([[COGS 109 Lecture 08 Slides.pdf#page=7\|S7]]) | ARIMA or mixed-effects models, not covered ([[COGS 109 Lecture 08 Slides.pdf#page=7\|S7]]) |
| Normality of residuals | Histogram of residuals, Q-Q plot ([[COGS 109 Lecture 08 Slides.pdf#page=9\|S9]]) | $\log(Y)$ ([[COGS 109 Lecture 08 Slides.pdf#page=10\|S10]]) |
| No multicollinearity | Correlation matrix, VIF > 5 ([[COGS 109 Lecture 08 Slides.pdf#page=12\|S12]]) | Remove or combine variables ([[COGS 109 Lecture 08 Slides.pdf#page=12\|S12]]) |

## Review exercise: reading a regression table

A "Your turn" exercise uses $\text{sales} = \beta_0 + \beta_1\text{TV} + \beta_2\text{Radio} + \beta_3\text{Newspaper}$ and asks for the $H_0$ and $H_A$ of the $F$-test, which predictors are significant, how to interpret $\hat{\beta}_2$ for Radio, and what RSE = 1.69 and $R^2$ = 0.897 mean ([[COGS 109 Lecture 08 Slides.pdf#page=20|S20]]). The p-values for TV and Radio are 0.000 while Newspaper's is 0.860, so only TV and Radio are significant ([[COGS 109 Lecture 08 Slides.pdf#page=20|S20]]). In that fit the RSE of 1.69 against a mean response of 14.022 is a percentage error of roughly 12%, and the predictors explain almost 90% of the variance in sales ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=118&selection=180,2,181,30|ISLP p. 109]] %%q: indicating a percentage error of roughly 12%%). No answers are given for the $H_0$ and $\hat{\beta}_2$ questions. A follow-up activity (prediction vs. inference, and model type for four scenarios) also comes with no answers ([[COGS 109 Lecture 08 Slides.pdf#page=23|S23]]).

## Group project, Checkpoint 1

- The group shares one dataset, one overarching question, one predicted outcome ([[COGS 109 Lecture 08 Slides.pdf#page=14|S14]]). The outcome is a continuous quantitative variable, since this checkpoint is multiple linear regression. %%T 40:23%%
- Each student builds a model that differs from groupmates' in at least one way, with at least 1 quantitative and 1 qualitative predictor ([[COGS 109 Lecture 08 Slides.pdf#page=14|S14]]).
- Example question: "What factors influence student GPA?" One student predicts GPA from Study Hours and Student Year (3 levels): $\text{GPA} = \beta_0 + \beta_1(\text{StudyHours}) + \beta_2(\text{SecondYear}) + \beta_3(\text{ThirdYear}) + \epsilon$ ([[COGS 109 Lecture 08 Slides.pdf#page=14|S14]]). Here $\beta_1$ goes with study hours and $\beta_2$, $\beta_3$ with the second- and third-year dummy variables; first year is the baseline. %%T 38:25%%
- You then compare the models using MSE and $R^2$ ([[COGS 109 Lecture 08 Slides.pdf#page=14|S14]]). Due Monday of Week 5 ([[COGS 109 Lecture 08 Slides.pdf#page=14|S14]]).
- You identify at least one assumption problem in your project; there is no requirement to fix a set number. %%T 33:41%%

## Exam 1 logistics

- Monday, October 19th, 9-9:50am: 18 MC + 2 FR questions, exactly 2x the quiz. Bring a pen or pencil; a bubble sheet is provided for the MC questions. ([[COGS 109 Lecture 08 Slides.pdf#page=16|S16]])
- An overflow room (CSB 003) is available through a Canvas form that closes after 30 people ([[COGS 109 Lecture 08 Slides.pdf#page=16|S16]]). If you are sick or have an emergency on exam day, tell Prof. Lai as soon as possible ([[COGS 109 Lecture 08 Slides.pdf#page=16|S16]]).
- The exam covers everything through Friday's class, nine lectures from Weeks 1-3. %%T 49:10%%
- Exam questions are written from the learning objectives (Prof. Lai). %%T 49:21%%
- Handwritten cheatsheet on Gradescope: +1 course point, hard deadline 9am on exam day, at least one page, with "COGS 109", your name and TSN # at the top ([[COGS 109 Lecture 08 Slides.pdf#page=15|S15]]). You cannot use it during the exam; exams are closed-note ([[COGS 109 Lecture 08 Slides.pdf#page=15|S15]]). Handwriting is required because it helps you learn, and the point rewards that studying habit ([[COGS 109 Lecture 08 Slides.pdf#page=15|S15]]).

<!-- poll -->
> [!question] Practice: lecture poll (S18)
> You make a Q-Q plot of your residuals and you see that the data points are falling off the 45 degree diagonal line. What is the most likely conclusion? (A) violation of linearity (B) violation of independence (C) violation of homoscedasticity (D) violation of normality

> [!note]- Answer
> (D). Deviations from the diagonal indicate non-normality. ([[COGS 109 Lecture 08 Slides.pdf#page=9|S9]])
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S19)
> Which of the following are ways to properly diagnose multicollinearity? Select all that apply. (A) compute VIF (B) Q-Q plot (C) histogram of residuals (D) correlation matrix

> [!note]- Answer
> (A) and (D). Multicollinearity is diagnosed with correlation matrices and VIF; a Q-Q plot and a histogram of residuals diagnose normality. ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]], [[COGS 109 Lecture 08 Slides.pdf#page=9|S9]])
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S21)
> The average enrollment for colleges in the West is ____, and for colleges in the South is ____. (A) West = 1024.0, South = 1117.8 (B) West = −353.2, South = −259.4 (C) West = 1117.8, South = 1024.0 (D) West = 1730.3, South = 1636.5 (Regression table: Intercept 1377.1667, West −353.1744, Midwest −550.3750, South −259.3748.)

> [!note]- Answer
> (A). East has no row, so the intercept 1377.1667 is its average and the other coefficients are differences from it: 1377.1667 − 353.1744 = 1024.0 for the West and 1377.1667 − 259.3748 = 1117.8 for the South. ([[COGS 109 Lecture 08 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 08 Slides.pdf#page=22|S22]])
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S22)
> Is the difference in enrollment between colleges in the West and colleges in the East significant? (A) Yes (B) No (C) I'm not sure

> [!note]- Answer
> (A). The West coefficient is the difference from East, and its p-value in the table is 0.000. ([[COGS 109 Lecture 08 Slides.pdf#page=22|S22]])
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> You train a model that significantly overfits the training data. Which of the following are consistent with this observation? Select all. (A) train>test MSE (B) test>train MSE (C) low bias, high variance (D) high bias, low variance

> [!note]- Answer
> No answer key: overfitting is outside Lecture 08's slides and assigned reading, so no answer is given here.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> In this model of log(Salary) as a function of years of experience: $\log(\hat{Y}) = 10.80 + 0.04\,X$, 1 more year of experience is associated with… (A) About 0.04% higher salary (B) About \$0.04 higher salary (C) About 4% higher salary (D) About \$4 higher salary (E) I don't know / I'm not sure

> [!note]- Answer
> (C). With $\log(Y)$ as the outcome, $\hat{\beta} \times 100$ is the % change in $Y$ per 1-unit change in $X$, so $0.04 \times 100 = 4\%$. ([[COGS 109 Lecture 08 Slides.pdf#page=10|S10]])
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> In this model of exam score (points) as a function of hours studied: $Y = 40 + 12\log(X)$, a 5% decrease in hours studied is associated with… (A) Decrease of 0.12 points on exam (B) Decrease of 0.6 points on exam (C) Decrease of 60 points (D) Decrease of 0.6% in exam score (E) I don't know / I'm not sure

> [!note]- Answer
> No answer key: Lecture 08 gives the interpretation rule for a logged $Y$ ([[COGS 109 Lecture 08 Slides.pdf#page=10|S10]]), not for a logged $X$ (the $b(X) = \log(X)$ transformation is only named, [[COGS 109 Lecture 08 Slides.pdf#page=3|S3]]), so no answer is given here.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S27)
> Why is it important to do univariate analysis? Select all that apply. (A) It proves that one variable causes changes in another variable (B) It helps detect outliers or weird values (C) It reveals a variable's distribution/spread (D) It helps determine which models and statistical tests are appropriate

> [!note]- Answer
> No full answer key: Lecture 08 supports only that you check variables for outliers ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]]), which matches (B); the other options are not settled here.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S28)
> You find a strong, linear relationship between two quantitative variables (A and B). What can you conclude? (A) A causes B (B) B causes A (C) A is associated with B (D) They are independent (E) I don't know / I'm not sure

> [!note]- Answer
> No answer key: causation is outside Lecture 08's slides and assigned reading, so no answer is given here.
<!-- /poll -->

## Know for the exam

- [ ] Identify violations of independence, normality of residuals, and no multicollinearity from diagnostic residual plots and metrics ([[COGS 109 Lecture 08 Slides.pdf#page=4|S4]])
- [ ] Select and justify appropriate remedies for each violation ([[COGS 109 Lecture 08 Slides.pdf#page=4|S4]])
- [ ] Learning goals are exactly what you will be tested on (instructor emphasis) ([[COGS 109 Lecture 08 Slides.pdf#page=4|S4]]) %%T 49:21%%
- [ ] Spot an independence violation (residuals vs. collection order, time series, repeated participants) and state its consequence: unchanged $\hat{\beta}$, distorted standard errors and CIs ([[COGS 109 Lecture 08 Slides.pdf#page=7|S7]])
- [ ] Read a Durbin-Watson value (1 to 3 usually OK) ([[COGS 109 Lecture 08 Slides.pdf#page=7|S7]])
- [ ] Diagnose non-normality with a histogram of residuals and a Q-Q plot; fix with $\log(Y)$ ([[COGS 109 Lecture 08 Slides.pdf#page=10|S10]])
- [ ] Interpret a coefficient when $Y$ is logged: $\hat{\beta} \times 100$ is the % change in $Y$ per 1-unit change in $X$ ([[COGS 109 Lecture 08 Slides.pdf#page=10|S10]])
- [ ] Diagnose multicollinearity with a correlation matrix and VIF (> 5); know the remedies ([[COGS 109 Lecture 08 Slides.pdf#page=12|S12]]). Knowing how to diagnose it is what is expected now (instructor emphasis). %%T 28:48%%
- [ ] Apply the 1.5 x IQR outlier rule and state your criteria if you remove points ([[COGS 109 Lecture 08 Slides.pdf#page=13|S13]])
- [ ] Know the Exam 1 format and rules ([[COGS 109 Lecture 08 Slides.pdf#page=16|S16]])
