# COGS 109 Lecture 11: Multiple Logistic Regression

## What this lecture is about

Multiple logistic regression is simple logistic regression with more than one predictor: you still predict a binary outcome (0 or 1), but now from several features at once ([[COGS 109 Lecture 11 Slides.pdf#page=4|S4]]). The linear predictor works just as in multiple linear regression, so quantitative and dummy-coded predictors can both go in ([[COGS 109 Lecture 11 Slides.pdf#page=5|S5]]). You learn to read the coefficients as log-odds changes and odds ratios, decide which predictors to keep, and see how the model is fit. Then you judge the fitted model with error rates from a confusion matrix, the choice of classification threshold, and the ROC curve and AUC.

## The model

With predictors $X$ and a binary outcome $Y$, the model gives the probability that $Y$ is in class 1 ([[COGS 109 Lecture 11 Slides.pdf#page=4|S4]]):

$$P(Y = 1|X) = p(X) = \frac{\exp(\beta_0 + \beta_1X_1+\cdots+\beta_pX_p)}{1 + \exp(\beta_0 + \beta_1X_1+\cdots+\beta_pX_p)}$$ ([[COGS 109 Lecture 11 Slides.pdf#page=4|S4]])

- $P(Y=1|X)$ or $p(X)$: probability that $Y$ is in class 1 given $X$; $Y$: the output (response); $X_1,\dots,X_p$: the predictors (features); $\beta_0,\dots,\beta_p$: the unknown parameters to estimate ([[COGS 109 Lecture 11 Slides.pdf#page=4|S4]]).

With several predictors you can no longer draw this as a single sigmoid curve, because it lives in several dimensions, but the logic is the same as in the simple case. %%T 3:50%%

The same model in logit form is linear in the predictors:

$$\text{logit}\ p(X) = \beta_0 + \beta_1X_1+\cdots+\beta_pX_p$$ ([[COGS 109 Lecture 11 Slides.pdf#page=5|S5]])

Here $\text{logit}\ p(X)$ is the log odds of $P(Y=1|X)$, and the other symbols are as above ([[COGS 109 Lecture 11 Slides.pdf#page=5|S5]]). The right-hand side is called the linear predictor, and you can treat it as you would in linear regression: predictors can be quantitative or qualitative, with qualitative ones dummy coded ([[COGS 109 Lecture 11 Slides.pdf#page=5|S5]]). %%T 4:24%%

ISLP writes the same model as the log odds equal to the linear combination of the predictors, and rewrites it as the exponential form above ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=151&selection=361,0,363,11|ISLP p. 142]] %%q: We now consider the problem of predicting a binary response using multiple predictors.%%).

## Interpreting the coefficients

| Quantity | Meaning | Source |
| --- | --- | --- |
| $\beta_0$ | the intercept: the log odds of $p(X)$ when $X_1,\dots,X_p = 0$ | [[COGS 109 Lecture 11 Slides.pdf#page=6\|S6]] |
| $\beta_j$ | expected change in the log odds for a 1-unit increase in $X_j$, holding all other predictors fixed | [[COGS 109 Lecture 11 Slides.pdf#page=6\|S6]] |
| $\exp(\beta_j)$ | the odds ratio: how much the odds multiply for a 1-unit increase in $X_j$, holding all other predictors fixed | [[COGS 109 Lecture 11 Slides.pdf#page=6\|S6]] |

Always say "holding all other predictors fixed" when you interpret one coefficient of any multiple regression model, linear or logistic ([[COGS 109 Lecture 11 Slides.pdf#page=6|S6]]). %%T 7:04%% The coefficient itself is a change in the log odds, because the betas are linearly related to the log odds. %%T 7:21%% To talk in units of the outcome's odds you exponentiate: if $\beta_j$ were 2, a 1-unit increase in $X_j$ would multiply the odds by $e^2$. %%T 8:08%%

> [!warning] Common confusion
> A coefficient of 0.003 on income does not mean the odds, or the probability, rise by 0.003 or by 0.3%. It means the log odds rise by 0.003 per $1 of income, holding the other predictors fixed. The odds are multiplied by $\exp(0.003)$ ([[COGS 109 Lecture 11 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 11 Slides.pdf#page=9|S9]]).

### Bigger changes in $X_j$

A $\Delta$-unit increase in $X_j$ multiplies the odds by ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]])

$$OR_{j,\Delta} = \exp(\beta_j\Delta)$$ ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]])

where $\beta_j$ is the coefficient on $X_j$ and $\Delta$ is the size of the increase, in the units of $X_j$ ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]]). You multiply first, then exponentiate. Any size of increase works: plug it into $\Delta$. %%T 15:04%%

> [!example] Worked example
> The credit card default model has a coefficient of 0.0030 on income. For a $1000 increase in income:
> $OR_{j,\Delta} = \exp(0.003(1000)) = \exp(3)$, so the odds of defaulting are multiplied by $\exp(3)$ ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]]). The odds are not "increased by 3%".

### Dummy variables

A dummy coefficient works the same way, as a comparison with the baseline group. In the fitted default model the student coefficient is -0.6468 on `student[Yes]` ([[COGS 109 Lecture 11 Slides.pdf#page=7|S7]]), which is the coefficient on a 0/1 dummy variable ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=152&selection=78,8,86,13|ISLP p. 143]] %%q: Student status is encoded as a dummy variable student[Yes], with a value of 1 for a student%%). Moving from 0 to 1 is a 1-unit increase, so the rules above apply.

<!-- poll -->
> [!question] Practice: lecture poll (S7)
> What is the correct interpretation of $\beta_2$ in the context of this model? (A) For a $1 increase in income, the odds of defaulting increase by 0.003, holding other predictors fixed. (B) For each $1 increase in income, the probability of default increases by 0.3%, holding other predictors fixed. (C) For each $1 increase in income, the log-odds of defaulting increase by 0.003, holding other predictors fixed.

> [!note]- Answer
> (C). The coefficient is the change in log odds per 1-unit increase ([[COGS 109 Lecture 11 Slides.pdf#page=6|S6]]) %%T 11:32%%.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S8)
> How do the odds of defaulting change for a $1000 increase in income? (A) the log-odds of defaulting increase by 0.0030 (B) for each $1000 increase in balance, the odds of defaulting increase by 3.0% (C) the odds are multiplied by exp(0.0030) (D) the odds are multiplied by exp(3)

> [!note]- Answer
> (D): $\exp(0.003(1000))=\exp(3)$ ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]]).
<!-- /poll -->

### Confidence intervals for the odds ratio

Exponentiate the ends of the confidence interval for $\beta_j$. If the 95% CI for $\beta_j$ is [-0.013, 0.019], then you are 95% confident the true odds ratio is between exp(-0.013) and exp(0.019) ([[COGS 109 Lecture 11 Slides.pdf#page=11|S11]]). The bounds are exponentiated; they are not read directly as the odds ratio, as a percent, or as probabilities.

A predictor is not significant if its exponentiated 95% CI includes 1, because an odds ratio of 1 means the odds do not change with the predictor ([[COGS 109 Lecture 11 Slides.pdf#page=11|S11]]). This is the same idea as a linear-regression CI that contains 0, since $e^0 = 1$. %%T 19:31%%

## Hypotheses and choosing predictors

The model-level hypotheses are:

- $H_0$: $\beta_1 = \beta_2 = \dots = \beta_p = 0$, so no predictor $X_{1:p}$ has a relationship with the log odds of $p(X)$.
- $H_A$: at least one $\beta_j \neq 0$, so there is at least one significant predictor $X_j$ ([[COGS 109 Lecture 11 Slides.pdf#page=13|S13]]).

To decide which predictors to keep, look at each predictor's p-value and drop the ones that are not significant. This is one simple method; the course returns to other methods later. %%T 21:45%% In the default model, balance (p < 0.0001) and student (p = 0.0062) are significant, while income (p = 0.7115) is not, so you keep balance and student ([[COGS 109 Lecture 11 Slides.pdf#page=12|S12]]). Income's CI for $\beta_2$ also includes 0 ([[COGS 109 Lecture 11 Slides.pdf#page=24|S24]]).

## Fitting the model

Multiple linear regression can be solved directly with ordinary least squares, using matrix multiplication. Fitting logistic regression is more complicated, and the course gives only the intuition. %%T 23:39%% %%T 23:55%%

You choose the $\beta$s that maximize the likelihood of the observed data ([[COGS 109 Lecture 11 Slides.pdf#page=14|S14]]). The fitted probability for observation $i$ is

$$p(x_i;\beta) = \frac{\exp(\beta_0 + \beta_1x_{i1}+\cdots+\beta_px_{ip})}{1 + \exp(\beta_0 + \beta_1x_{i1}+\cdots+\beta_px_{ip})}$$ ([[COGS 109 Lecture 11 Slides.pdf#page=14|S14]])

and the estimate and likelihood function are

$$\hat{\beta} = \arg\max_{\beta}\ L(\beta) \qquad L(\beta) = \prod_{i=1}^{n} p(x_i;\beta)^{y_i}\left(1 - p(x_i;\beta)\right)^{1-y_i}$$ ([[COGS 109 Lecture 11 Slides.pdf#page=14|S14]])

Here $x_{ij}$ is the value of predictor $j$ for observation $i$, $y_i$ is the observed outcome, $n$ is the number of observations, and $\hat\beta_0,\dots,\hat\beta_p$ are the estimates ([[COGS 109 Lecture 11 Slides.pdf#page=14|S14]]).

Likelihood is how probable the observed outcomes $y_i$ would be if the model's parameters were $\beta_0,\dots,\beta_p$. Parameters that make the observed data more probable fit the data better, which is why you maximize it ([[COGS 109 Lecture 11 Slides.pdf#page=14|S14]]). In plain terms: you want $\hat p(x_i)$ high when $y_i=1$ and low when $y_i=0$. %%T 28:07%% The likelihood returns later in the course, when models are compared by maximum likelihood. %%T 27:45%%

## Assessing a classifier

### Accuracy, error and the confusion matrix

Accuracy is the proportion of points where the prediction matches the actual class:

$$\text{acc. rate} = \frac{1}{n}\sum_{i=1}^{n} I\left(y_i = \hat{f}(x_i)\right)$$ ([[COGS 109 Lecture 11 Slides.pdf#page=15|S15]])

where $I = 1$ if $y_i = \hat f(x_i)$ (and 0 otherwise), $y_i$ is the actual category, $\hat f(x_i)$ the predicted category, and $n$ the number of points. The error rate is $1 - \text{acc. rate}$ ([[COGS 109 Lecture 11 Slides.pdf#page=15|S15]]).

The confusion matrix splits the results by actual $Y$ (columns) and predicted $Y$ (rows): true negative (TN), false negative (FN), false positive (FP), true positive (TP) ([[COGS 109 Lecture 11 Slides.pdf#page=15|S15]]).

- False positive (Type I error): predicting Yes (1) when the true class is No (0) ([[COGS 109 Lecture 11 Slides.pdf#page=17|S17]]).
- False negative (Type II error): predicting No (0) when the true class is Yes (1) ([[COGS 109 Lecture 11 Slides.pdf#page=17|S17]]).
- Total error rate: (FN + FP) / total number of observations ([[COGS 109 Lecture 11 Slides.pdf#page=17|S17]]).

### Compare to a naive baseline

The naive (null) baseline has no predictors and always predicts the most common outcome. If 90% of people do not have cancer, always predicting "no cancer" gives a 10% error rate and 90% accuracy ([[COGS 109 Lecture 11 Slides.pdf#page=16|S16]]). The lesson is to compare your model's error rate to the baseline, because the baseline can beat your model, and accuracy alone can mislead when classes are imbalanced ([[COGS 109 Lecture 11 Slides.pdf#page=16|S16]]). %%T 33:50%% ISLP's stock-market lab shows this: a model's 56% accuracy equals the 56% from predicting every day that the market rises ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=187&selection=156,20,158,31|ISLP p. 178]] %%q: predicting that the market will increase every day will also be correct 56% of the time%%).

### Rates from the confusion matrix

| Metric | Formula | In words |
| --- | --- | --- |
| False negative rate | $\frac{FN}{FN + TP}$ | of actual 1s, the fraction predicted 0 ("fraction of Yes predicted as No") [[COGS 109 Lecture 11 Slides.pdf#page=18\|S18]] |
| False positive rate | $\frac{FP}{FP + TN}$ | of actual 0s, the fraction wrongly flagged as 1 ("fraction of No predicted as Yes") [[COGS 109 Lecture 11 Slides.pdf#page=18\|S18]] |
| Recall (true positive rate) | $\frac{TP}{TP + FN}$ | of actual 1s, the fraction caught; equals 1 minus the FN rate [[COGS 109 Lecture 11 Slides.pdf#page=18\|S18]] |
| Precision | $\frac{TP}{TP + FP}$ | of predicted 1s, the fraction that are actually 1 [[COGS 109 Lecture 11 Slides.pdf#page=18\|S18]] |

All four are from [[COGS 109 Lecture 11 Slides.pdf#page=18|S18]]. These terms come up throughout classification, not only in logistic regression. %%T 38:12%%

> [!example] Worked example
> The default-prediction confusion matrix has TN = 9432, FN = 138, FP = 235, TP = 195, with 333 actual defaulters (Yes) and 9667 non-defaulters (No), out of 10000 ([[COGS 109 Lecture 11 Slides.pdf#page=25|S25]]).
> - FN rate = FN/(FN + TP) = 138/333.
> - FP rate = FP/(FP + TN) = 235/9667.
> - Total error rate = (235 + 138)/10000.

> [!warning] Common confusion
> The false negative rate divides by the actual Yes column (333), not by the predicted-No row total (9570) or all 10000 ([[COGS 109 Lecture 11 Slides.pdf#page=18|S18]], [[COGS 109 Lecture 11 Slides.pdf#page=25|S25]]).

Which error is worse depends on the context. Missing a cancer (FN) is usually worse than a false alarm in medical diagnosis. %%T 36:08%% In a spam filter where spam is class 0, false positives that let spam into the inbox could be the ones to reduce. %%T 40:36%% %%T 40:55%% Know your data and what you are predicting before deciding how to adjust the model.

### The threshold trade-off

A logistic model outputs a probability, and the classification rule applies a threshold to turn it into a class: $Y=1$ if $\hat P(Y=1|X) >$ threshold, and 0 otherwise. The total error rate depends on that threshold ([[COGS 109 Lecture 11 Slides.pdf#page=19|S19]]). The usual threshold is 0.5. %%T 41:58%%

In the default example, lowering the threshold from 0.5 to 0.2 cuts false negatives from 252 to 138 (the FP count rises from 23 to 235). A credit card company may prefer the lower threshold because it classifies more accurately the people who would default ([[COGS 109 Lecture 11 Slides.pdf#page=19|S19]]). The costs rise on the other side: more false positives. %%T 44:12%%

Plotting error rates against the threshold shows that lowering the threshold (moving left) lowers the false negative rate without raising the total error rate too much ([[COGS 109 Lecture 11 Slides.pdf#page=20|S20]]).

### ROC curve and AUC

The ROC (receiver operating characteristic) curve plots the true positive rate against the false positive rate over many threshold values; each point is the model at one threshold ([[COGS 109 Lecture 11 Slides.pdf#page=21|S21]]). %%T 46:32%%

The AUC (area under the ROC curve) is in [0, 1] and measures how well the model separates $Y=1$ from $Y=0$ across all thresholds: 1 is perfect separation, 0.5 is random guessing. The ROC of a perfect model hugs the top-left corner; a random model follows the diagonal; better quality is up and to the left ([[COGS 109 Lecture 11 Slides.pdf#page=22|S22]]). As a rule of thumb, an AUC above about 0.7 means the model predicts pretty well. %%T 47:57%%

## A subtlety: confounding

A predictor's coefficient can change sign once other predictors enter the model. In the default data, `student[Yes]` has a positive coefficient alone but a negative one in the multiple model ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=152&selection=165,38,174,7|ISLP p. 143]] %%q: The negative coefficient for student in the multiple logistic regression indicates that for a fixed value of balance%%). The reason is that student and balance are correlated: students tend to hold higher balances, which go with higher default rates ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=152&selection=202,10,210,15|ISLP p. 143]] %%q: The variables student and balance are correlated.%%). This is called confounding ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=153&selection=84,28,86,11|ISLP p. 144]] %%q: the phenomenon seen in Figure 4.3 is known as confounding%%). So a student with a given balance defaults less than a non-student with the same balance, even though students default more overall.

ISLP's predicted default probabilities make the point: with a balance of 1,500 dollars and an income of 40,000 dollars, a student has 0.058 and a non-student 0.105 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=153&selection=170,0,170,69|ISLP p. 144]] %%q: A non-student with the same balance and income has an estimated prob-%%).

Units matter too. ISLP's Table 4.3 fit income in thousands of dollars ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=152&selection=90,19,94,37|ISLP p. 143]] %%q: In fitting this model, income was measured in thousands of dollars.%%), whereas the credit card example applies the income coefficient to a $1 and a $1000 increase ([[COGS 109 Lecture 11 Slides.pdf#page=7|S7]], [[COGS 109 Lecture 11 Slides.pdf#page=9|S9]]). Not explained in lecture ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]]).

<!-- poll -->
> [!question] Practice: lecture poll (S10)
> You find the 95% CI for $\beta_2$ is [-0.013, 0.019]. Holding balance and student fixed, what is the interpretation of the 95% CI for the odds ratio? (A) 95% confident the probability of the event lies between -0.013% and 0.019%. (B) 95% confident the true odds increase by between -0.013% and 0.019%. (C) 95% confident the true odds ratio is between exp(-0.013) and exp(0.019). (D) 95% confident the true odds ratio is between -0.013 and 0.019.

> [!note]- Answer
> (C) ([[COGS 109 Lecture 11 Slides.pdf#page=11|S11]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S12)
> Which predictors should we keep in this logistic regression model? (A) balance, income, student (B) balance, income (C) student, income (D) balance, student

> [!note]- Answer
> (D): balance and student have significant p-values; income (0.7115) does not ([[COGS 109 Lecture 11 Slides.pdf#page=12|S12]]) %%T 21:26%%.
<!-- /poll -->

## Implementing it in Python

Use `smf.logit` or `sm.GLM` with a binomial family from statsmodels. Exponentiate the parameters to get odds ratios and exponentiate the confidence intervals to get the CIs for the odds ratios ([[COGS 109 Lecture 11 Slides.pdf#page=23|S23]]). The fitted default model is $\text{logit}\ \hat p(Y=\text{default}\mid X)=\beta_0+\beta_1\cdot\text{balance}+\beta_2\cdot\text{income}-\beta_3\cdot\text{student[Yes]}$ as printed ([[COGS 109 Lecture 11 Slides.pdf#page=23|S23]]). The output table labels the coefficients $\hat\beta_0,\dots,\hat\beta_3$, the p-value for each parameter, and 95% confidence intervals ([[COGS 109 Lecture 11 Slides.pdf#page=24|S24]]). This week's homework has no code; next week's homework has you implement logistic regression. %%T 48:44%%

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> What is the false negative (FN) rate of this model? (A) 138 (B) 138/333 (C) 138/9570 (D) 138/10000

> [!note]- Answer
> (B): FN/(FN + TP) with FN = 138 out of 333 actual Yes ([[COGS 109 Lecture 11 Slides.pdf#page=18|S18]], [[COGS 109 Lecture 11 Slides.pdf#page=25|S25]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> What is the total error rate of this model? (A) (235+138)/10000 (B) (9432+195)/10000 (C) 138/9570 (D) 235/430

> [!note]- Answer
> (A): (FN + FP)/total observations ([[COGS 109 Lecture 11 Slides.pdf#page=17|S17]], [[COGS 109 Lecture 11 Slides.pdf#page=26|S26]]).
<!-- /poll -->

## Know for the exam

- [ ] Write the equation for a multiple logistic regression model and describe its key attributes and null and alternative hypotheses ([[COGS 109 Lecture 11 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 11 Slides.pdf#page=13|S13]]).
- [ ] Interpret the coefficients, odds ratio and confidence intervals of a multiple logistic regression model in context, including coefficients on dummy variables ([[COGS 109 Lecture 11 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 11 Slides.pdf#page=6|S6]]).
- [ ] Evaluate which predictors to keep in a fitted model ([[COGS 109 Lecture 11 Slides.pdf#page=3|S3]]).
- [ ] Calculate the total error rate, false negative rate and false positive rate from a confusion matrix, and compare them to a naive baseline ([[COGS 109 Lecture 11 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 11 Slides.pdf#page=18|S18]]).
- [ ] Analyze how the classification threshold trades off false positives against false negatives, using the ROC curve and AUC ([[COGS 109 Lecture 11 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 11 Slides.pdf#page=22|S22]]).
- [ ] Compute a $\Delta$-unit odds ratio, $\exp(\beta_j\Delta)$, and exponentiate CI bounds ([[COGS 109 Lecture 11 Slides.pdf#page=9|S9]], [[COGS 109 Lecture 11 Slides.pdf#page=11|S11]]).
- [ ] **(exam scope)** Any equation to solve will be very simple, and the exponentials you need will be given, so no calculator is needed ([[COGS 109 Lecture 11 Slides.pdf#page=6|S6]]). %%T 5:12%% %%T 15:59%%
- [ ] **(instructor emphasis)** Read FP, FN and total error rate off a confusion matrix ([[COGS 109 Lecture 11 Slides.pdf#page=17|S17]]). %%T 36:59%%
- [ ] **(instructor emphasis)** Always say "holding all other predictors fixed" ([[COGS 109 Lecture 11 Slides.pdf#page=6|S6]]). %%T 7:04%%
