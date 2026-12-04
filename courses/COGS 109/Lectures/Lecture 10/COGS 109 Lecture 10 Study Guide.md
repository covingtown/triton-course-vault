# COGS 109 Lecture 10: Simple Logistic Regression

## What this lecture is about

Logistic regression is the simplest model for classification: predicting a qualitative (categorical) response rather than a quantitative one [[COGS 109 Lecture 10 Slides.pdf#page=6|S6]]. %%T 9:48%% Instead of predicting the category directly, it predicts the probability that the response is in a category, then turns that probability into a class with a threshold [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]] %%T 11:32%%. The topic breaks down into why linear regression fails for categories, the model's equation in probability, odds and log-odds form, its assumptions, and how to read the coefficients [[COGS 109 Lecture 10 Slides.pdf#page=5|S5]]. The running example predicts credit card default from balance [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]].

## Regression versus classification

Regression predicts a quantitative response, $Y = f(X)$. Classification predicts a qualitative response by modeling $P(Y = k \mid X)$, the probability that $Y$ is in category $k$ given $X$ [[COGS 109 Lecture 10 Slides.pdf#page=6|S6]]. Here $X$ is the predictor (feature, independent variable), $Y$ is the output (response, dependent variable), $f$ is the unknown function being estimated, and $k$ is a category or class [[COGS 109 Lecture 10 Slides.pdf#page=6|S6]].

> [!warning] Common confusion
> The word "regression" in the name misleads: logistic regression predicts a category (through a probability), not a number %%T 10:02%%. ([[COGS 109 Lecture 10 Slides.pdf#page=7|S7]])

Examples of categorical outcomes: an image category such as cat, dog, house or face predicted from RGB values, and cancer (yes or no) predicted from a protein response [[COGS 109 Lecture 10 Slides.pdf#page=7|S7]]. Classification in general is about assigning an observation to a class, and many classifiers first predict the probability of each class and then classify [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=144&selection=34,29,34,76|ISLP p. 135]] %%q: often the methods used for classification first%%.

## Why not just use linear regression?

Two reasons [[COGS 109 Lecture 10 Slides.pdf#page=9|S9]]:

1. Linear regression cannot meaningfully predict a categorical outcome with more than 2 classes [[COGS 109 Lecture 10 Slides.pdf#page=9|S9]].
2. Linear regression will give $P(Y|X) < 0$ or $> 1$, which is invalid [[COGS 109 Lecture 10 Slides.pdf#page=9|S9]].

**Reason 1: numeric coding invents an order.** Coding cat as 1, dog as 2 and house as 3 forces the model to treat the numbers as meaningful; a prediction of $Y = 1.5$ would have no sensible meaning [[COGS 109 Lecture 10 Slides.pdf#page=8|S8]]. The same problem appears in a stroke, drug overdose and epileptic seizure coding (1, 2, 3): the coding imposes an order on the outcomes [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=146&selection=162,0,162,47|ISLP p. 137]] %%q: this coding implies an ordering on the outcomes%% and a different, equally reasonable coding gives a fundamentally different linear model [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=146&selection=233,7,235,6|ISLP p. 137]] %%q: Each of these codings would produce fundamentally different linear models%%. The categories do not have numeric relationships with each other %%T 12:56%%.

**Reason 2: probabilities out of range.** With a 0/1 response, a straight line goes above 1 and below 0 for some values of $X$ [[COGS 109 Lecture 10 Slides.pdf#page=9|S9]]. In the credit default data, balances near zero get a negative predicted probability of default, and the problem is not special to that data set [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=148&selection=29905,32,29906,31|ISLP p. 139]] %%q: for balances close to zero we predict a negative probability of default%%. Negative or above-1 estimates are hard to read as probabilities [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=147&selection=98,27,99,35|ISLP p. 138]] %%q: making them hard to interpret as probabilities!%%

The fix is a function whose outputs stay between 0 and 1 for every $X$ [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=148&selection=29962,0,29973,1|ISLP p. 139]] %%q: using a function that gives outputs between 0 and 1 for all values of X%%. The logistic function does that, giving an S-shaped curve [[COGS 109 Lecture 10 Slides.pdf#page=9|S9]]. "Sigmoid" just names the S shape %%T 16:32%%. The curve is S-shaped whatever the value of $X$ [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=8,32,13,18|ISLP p. 140]] %%q: The logistic function will always produce an S-shaped curve of this form%%

## The simple logistic regression model

"Simple" means one predictor $X$; "binary classification" means the outcome is 0 or 1 [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]].

$$P(Y = 1|X) = p(X) = \frac{\exp(\beta_0 + \beta_1 X)}{1 + \exp(\beta_0 + \beta_1 X)}$$ [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]]

$P(Y=1|X)$ is the probability that $Y$ is in class 1 given $X$; $p(X)$ is its common abbreviation; $\beta_0$ and $\beta_1$ are the unknown parameters to estimate; $X$ is the predictor (feature) [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]]. This is the logistic function, the "S"-shaped curve [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]].

(An earlier slide prints the logistic function as $p(X) = \frac{1}{1 + e^{-\beta_0+\beta_1 X}}$ [[COGS 109 Lecture 10 Slides.pdf#page=9|S9]]. As printed, its exponent's sign does not match the form above, and the difference is not explained. Use the form above, which the worked example uses [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]].)

**Classification rule.** The model outputs a probability; the class comes from a threshold [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]]:

$$Y = \begin{cases} 1, & \text{if } P(Y = 1|X) > 0.5 \\ 0, & \text{otherwise} \end{cases}$$ [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]]

Here $Y$ is the predicted class and $0.5$ is the classification threshold [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]]. The threshold is a choice, typically 0.5 %%T 27:53%%. A more conservative lender could use a lower threshold [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=148&selection=29837,12,29844,1|ISLP p. 139]] %%q: they may choose to use a lower threshold, such as p(balance) >%%

**Model attributes.** Logistic regression is used for prediction and inference; it is supervised classification, parametric, with low flexibility and high interpretability [[COGS 109 Lecture 10 Slides.pdf#page=13|S13]]. It has a rigid shape despite being nonlinear %%T 29:55%%.

> [!warning] Common confusion
> Logistic regression predicts a probability, but it can only be fit when the data's outcome is a category (0 or 1). If the outcome column itself holds probabilities, logistic regression cannot be fit to it %%T 22:19%%. ([[COGS 109 Lecture 10 Slides.pdf#page=12|S12]])

Logistic regression with more than two categories (for example rain, snow or sunny) exists as a different form, multinomial logistic regression, and comes later; simple logistic regression is only the two-category case %%T 21:30%%. ([[COGS 109 Lecture 10 Slides.pdf#page=10|S10]])

<!-- poll -->
> [!question] Practice: lecture poll (S10)
> Which of these outcomes can you model with logistic regression? *Select all that apply.* (A) Whether someone will pass or fail a course. (B) Whether it's going to rain, snow, or be sunny tomorrow. (C) The probability that it will rain tomorrow. (D) The number of students enrolled in UCSD next year. (E) I'm not sure / I don't know.

> [!note]- Answer
> A. Pass or fail is a categorical outcome ([[COGS 109 Lecture 10 Slides.pdf#page=12|S12]]). B is a three-category outcome, which needs a different form (multinomial logistic regression), not the two-category model taught here %%T 21:30%%. C is a probability as the outcome, which cannot be fit %%T 22:19%%. D is a number %%T 19:58%%.
<!-- /poll -->

## Odds

Algebra on the model gives

$$\frac{p(X)}{1 - p(X)} = \exp(\beta_0 + \beta_1 X)$$ [[COGS 109 Lecture 10 Slides.pdf#page=13|S13]]

where $p(X)$ is the probability that $Y$ is in class 1 given $X$, and $\beta_0,\beta_1$ are the parameters [[COGS 109 Lecture 10 Slides.pdf#page=13|S13]]. The left side is the **odds**, the ratio of $Y = 1$ to $Y = 0$, and it lies in $[0,\infty]$ [[COGS 109 Lecture 10 Slides.pdf#page=14|S14]] [[COGS 109 Lecture 10 Slides.pdf#page=15|S15]].

> [!definition]
> Odds are $\frac{p(X)}{1-p(X)}$: the probability of $Y=1$ relative to the probability of $Y=0$ [[COGS 109 Lecture 10 Slides.pdf#page=15|S15]]. Odds are not probability %%T 30:45%%.

How odds read [[COGS 109 Lecture 10 Slides.pdf#page=15|S15]]:

| $p(X)$ | Odds | Meaning [[COGS 109 Lecture 10 Slides.pdf#page=15\|S15]] | 
| --- | --- | --- |
| 0.5 | 1 (1:1) | equal chance of $Y=1$ and $Y=0$ [[COGS 109 Lecture 10 Slides.pdf#page=15\|S15]] |
| 0.833 | 5 (5:1) | $Y=1$ is 5x more likely than $Y=0$ [[COGS 109 Lecture 10 Slides.pdf#page=15\|S15]] |
| 0.2 | 0.25 (1:4) | $Y=1$ is 4x less likely than $Y=0$ [[COGS 109 Lecture 10 Slides.pdf#page=15\|S15]] |

Odds of 9 mean that [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=131,12,136,12|ISLP p. 140]] %%q: on average nine out of every ten people with an odds of 9 will default%%

> [!warning] Common confusion
> An odds ratio is not a probability %%T 23:56%%. ([[COGS 109 Lecture 10 Slides.pdf#page=15|S15]])

## Log odds (the logit)

Taking the log of both sides gives the form used for interpretation [[COGS 109 Lecture 10 Slides.pdf#page=16|S16]]:

$$\log\left(\frac{p(X)}{1 - p(X)}\right) = \operatorname{logit}\, p(X) = \beta_0 + \beta_1 X$$ [[COGS 109 Lecture 10 Slides.pdf#page=16|S16]]

The left side is the log odds, or logit, and lies in $[-\infty,\infty]$; $\beta_0,\beta_1$ are the unknown parameters and $X$ the predictor [[COGS 109 Lecture 10 Slides.pdf#page=16|S16]]. The log removes the exponential, leaving a form that looks like linear regression and is easier to interpret %%T 34:02%%. ([[COGS 109 Lecture 10 Slides.pdf#page=16|S16]])

"The logit is linear in $X$" and "logistic regression is linear in the log odds / in the parameters" say the same thing [[COGS 109 Lecture 10 Slides.pdf#page=16|S16]]. The term $\beta_0 + \beta_1 X$ is the linear predictor %%T 38:24%%: its relationship to the log odds is linear, but its relationship to $p(X)$ is nonlinear [[COGS 109 Lecture 10 Slides.pdf#page=17|S17]]. The logit is linear in $X$ [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=208,0,210,1|ISLP p. 140]] %%q: the logistic regression model (4.2) has a logit that is linear in X%%

**Why model the log odds?** Taking the log odds lets $\beta_0 + \beta_1 X$ take any value in $[-\infty,\infty]$ while $p(X)$ stays in $[0,1]$. So probability changes are described with a linear relationship while probabilities stay between 0 and 1 [[COGS 109 Lecture 10 Slides.pdf#page=18|S18]].

## Assumptions

Logistic regression shares two assumptions with linear regression and differs on the rest [[COGS 109 Lecture 10 Slides.pdf#page=19|S19]]:

| | Logistic regression | Linear regression |
| --- | --- | --- |
| 1 | No multicollinearity: predictors are not highly correlated | No multicollinearity: predictors are not highly correlated [[COGS 109 Lecture 10 Slides.pdf#page=19\|S19]] |
| 2 | Independent errors/residuals | Independent errors/residuals |
| 3 | Linear in the log-odds/parameters $\beta$ | Linearity between $X$ and $Y$ [[COGS 109 Lecture 10 Slides.pdf#page=19\|S19]] |
| 4 | The outcome $Y$ is categorical | Normality of residuals [[COGS 109 Lecture 10 Slides.pdf#page=19\|S19]] |
| 5 | Large enough sample size (~10 to 20 observations per predictor) | Homoscedasticity (constant variance) |

([[COGS 109 Lecture 10 Slides.pdf#page=19\|S19]]) The sample-size rule scales with predictors: one predictor needs roughly 10 to 20 rows, two predictors roughly 20 to 40, and more is better %%T 42:11%%. ([[COGS 109 Lecture 10 Slides.pdf#page=19|S19]])

## Hypotheses and interpreting coefficients

**Hypotheses.** $H_0$: $\beta_1 = 0$; there is no relationship between $X$ and the log-odds of $p(X)$. $H_A$: $\beta_1 \neq 0$; there is a significant relationship between $X$ and the log-odds of $p(X)$ [[COGS 109 Lecture 10 Slides.pdf#page=20|S20]]. The z-statistic plays the role the t-statistic plays in linear regression; a large absolute z is evidence against $H_0$ [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=150&selection=208,13,214,10|ISLP p. 141]] %%q: The z-statistic in Table 4.1 plays the same role as the t-statistic%%

**Parameters** (model: $\log\left(\frac{p(X)}{1-p(X)}\right) = \operatorname{logit}\,p(X) = \beta_0 + \beta_1 X$) [[COGS 109 Lecture 10 Slides.pdf#page=21|S21]]:

- $\beta_0$ is the intercept: the log odds when $X = 0$ [[COGS 109 Lecture 10 Slides.pdf#page=21|S21]] %%T 44:15%%. (S21 words it as "expected change in the log odds"; the intended meaning is the log odds at $X=0$.)
- $\beta_1$ is the expected change in the logit, or log odds, of $P(Y=1|X)$ for a 1-unit increase in $X$ [[COGS 109 Lecture 10 Slides.pdf#page=21|S21]].
- $\exp(\beta_1)$ is the odds ratio: how much the odds multiply for a 1-unit increase in $X$ [[COGS 109 Lecture 10 Slides.pdf#page=21|S21]].

A one-unit increase in $X$ changes the log odds by $\beta_1$ [[COGS 109 Lecture 10 Slides.pdf#page=21|S21]]; [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=227,0,231,27|ISLP p. 140]] %%q: in a logistic regression model, increasing X by one unit changes the log%% Because $p(X)$ is not a straight line in $X$, $\beta_1$ is not the change in $p(X)$ [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=264,0,275,26|ISLP p. 140]] %%q: β1 does not correspond to the change in p(X) associated with a one-unit%% If $\beta_1$ is positive, increasing $X$ goes with increasing $p(X)$; if negative, decreasing [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=302,0,311,1|ISLP p. 140]] %%q: if β1 is positive then increasing X will be associated with increasing p(X)%%

The odds multiply (rather than add) because exponents are multiplicative %%T 46:19%%. ([[COGS 109 Lecture 10 Slides.pdf#page=21|S21]]) To get back to an interpretation without a log, exponentiate the coefficient %%T 45:27%%. ([[COGS 109 Lecture 10 Slides.pdf#page=21|S21]]) Example: if $X$ is temperature and the outcome is rain, one more degree multiplies the odds of rain by the odds ratio %%T 45:52%%. ([[COGS 109 Lecture 10 Slides.pdf#page=21|S21]])

**Why $\beta_1$ is the change in the logit** (derivation) [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]]:

1. Start with $\log\left(\frac{p}{1-p}\right) = \beta_0 + \beta_1 X$. [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]]
2. At $X = x$: $\log\left(\frac{p_x}{1-p_x}\right) = \beta_0 + \beta_1 x$. [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]]
3. At $X = x+1$: $\log\left(\frac{p_{x+1}}{1-p_{x+1}}\right) = \beta_0 + \beta_1(x+1) = \beta_0 + \beta_1 x + \beta_1$. [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]]
4. Difference: $\log\left(\frac{p_{x+1}}{1-p_{x+1}}\right) - \log\left(\frac{p_x}{1-p_x}\right) = (\beta_0 + \beta_1 x + \beta_1) - (\beta_0 + \beta_1 x) = \beta_1$. [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]]

Here $p_x$ and $p_{x+1}$ are $p$ at $X=x$ and $X=x+1$ [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]].

**Why $\exp(\beta_1)$ is the odds ratio** (derivation) [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]]:

1. Start with $\frac{p}{1-p} = \exp(\beta_0 + \beta_1 X)$. [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]]
2. At $X=x$: $\frac{p_x}{1-p_x} = \exp(\beta_0+\beta_1 x) = \exp(\beta_0)\cdot\exp(\beta_1 x)$. [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]]
3. At $X=x+1$: $\frac{p_{x+1}}{1-p_{x+1}} = \exp(\beta_0+\beta_1(x+1)) = \exp(\beta_0+\beta_1 x+\beta_1) = \exp(\beta_0)\cdot\exp(\beta_1 x)\cdot\exp(\beta_1)$. [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]]
4. Ratio: $\frac{\text{odds at }(x+1)}{\text{odds at }x} = \frac{\exp(\beta_0)\cdot\exp(\beta_1 x)\cdot\exp(\beta_1)}{\exp(\beta_0)\cdot\exp(\beta_1 x)} = \exp(\beta_1)$, so $\text{odds at }(x+1) = e^{\beta_1}\cdot\text{odds at }x$ [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]].

Both derivations are optional reading; the results are what to know [[COGS 109 Lecture 10 Slides.pdf#page=22|S22]] [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]].

## Worked example: credit card default

The model predicts whether someone defaults on credit card debt (here, default means making the minimum payment, e.g., $25) from balance [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]. It can be written in probability form or in log-odds form [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]:

$$P(\text{default} = \text{Yes} | \text{balance}) = \frac{\exp(\beta_0 + \beta_1 X)}{1 + \exp(\beta_0 + \beta_1 X)} \qquad\text{OR}\qquad \operatorname{logit}\, p(X) = \beta_0 + \beta_1 X$$ [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]

Fitted results [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]:

| | Coefficient | Std. Error | Z-statistic | P-value |
| --- | --- | --- | --- | --- |
| Intercept | -10.6513 | 0.3612 | -29.5 | < 0.0001 |
| balance | 0.0055 | 0.0002 | 24.9 | < 0.0001 |

The output table looks like linear regression output, but $\beta_0$ and $\beta_1$ are interpreted differently %%T 48:05%%. ([[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]) Both p-values are tiny, so reject $H_0$: there is an association between balance and probability of default [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=150&selection=285,0,292,20|ISLP p. 141]] %%q: Since the p-value associated with balance in Table 4.1 is tiny%%

> [!example] Worked example
> Probability of default for a balance of $1000: plug the coefficients into the probability form [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]].
>
> $$P(\text{default} = \text{Yes}) = \frac{\exp(-10.6513 + 0.0055(1000))}{1 + \exp(-10.6513 + 0.0055(1000))}$$
>
> S24 gives 0.0006, a very low chance [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]. ISLP computes the same quantity as 0.00576, below 1%, and gives 0.586 (58.6%) for a balance of $2,000 [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=151&selection=216,3,223,3|ISLP p. 142]] %%q: In contrast, the predicted probability of default for an individual with a balance of $2, 000%%. The two values for $1000 do not agree, and the difference is not explained. The conclusion, a very low chance, is the same.

Reading the estimate $\hat\beta_1 = 0.0055$ [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]: a one-unit increase in balance is associated with an increase in the log odds of default by 0.0055 units [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=150&selection=190,17,196,7|ISLP p. 141]] %%q: a one-unit increase in balance is associated with an increase in the log odds of default%%. The intercept is typically not of interest on its own [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=150&selection=307,0,307,28|ISLP p. 141]] %%q: is typically not of interest%%.

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> What is the correct interpretation of $\beta_1$ in the context of this model? (A) For each $1 increase in balance, the log-odds of defaulting increase by 0.0055. (B) For each $1 increase in balance, the probability of default increases by 0.55%. (C) For a $100 increase, the log-odds are multiplied by exp(0.0055). (D) For each $1 increase in balance, the log-odds decrease by 0.0055.

> [!note]- Answer
> A. $\beta_1$ is the expected change in the log odds for a 1-unit increase in $X$ ([[COGS 109 Lecture 10 Slides.pdf#page=21|S21]]), and here $\hat\beta_1 = 0.0055$ ([[COGS 109 Lecture 10 Slides.pdf#page=24|S24]]). B confuses log odds with probability, C confuses log odds with odds, and D has the wrong sign.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> For a $100 increase in balance, what happens to the odds of default? (A) The odds increase by 0.55%. (B) The odds are multiplied by 0.55. (C) The odds increase by 0.55. (D) The odds are multiplied by exp(0.55).

> [!note]- Answer
> D. The odds multiply by $\exp(\beta_1)$ for each 1-unit increase ([[COGS 109 Lecture 10 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 10 Slides.pdf#page=23|S23]]). Over 100 units the log odds change by $100 \times 0.0055 = 0.55$ (balance coefficient 0.0055, [[COGS 109 Lecture 10 Slides.pdf#page=26|S26]]), so the odds are multiplied by exp(0.55). The 100-unit step is not stated explicitly; it extends the per-unit result.
<!-- /poll -->

Fitting: the coefficients are estimated by maximum likelihood, not least squares [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=149&selection=375,64,380,12|ISLP p. 140]] %%q: the more general method of maximum likelihood is preferred%%. Software fits this; a dedicated function in Python comes in next week's homework, which is conceptual this week %%T 48:44%%.

## Know for the exam

- [ ] Explain why linear regression is inappropriate for a categorical response [[COGS 109 Lecture 10 Slides.pdf#page=5|S5]]. **(instructor emphasis)**: the learning goals show what will be tested [[COGS 109 Lecture 10 Slides.pdf#page=5|S5]].
- [ ] Write the equation for a simple logistic regression model and describe its assumptions, key attributes, and null and alternative hypotheses [[COGS 109 Lecture 10 Slides.pdf#page=5|S5]] [[COGS 109 Lecture 10 Slides.pdf#page=12|S12]] [[COGS 109 Lecture 10 Slides.pdf#page=19|S19]] [[COGS 109 Lecture 10 Slides.pdf#page=20|S20]].
- [ ] Interpret the coefficients, odds ratio, and confidence intervals (CIs) of a simple logistic regression model in context [[COGS 109 Lecture 10 Slides.pdf#page=5|S5]]. (Confidence intervals are not worked through.)
- [ ] Convert between probability, odds, and log-odds, and calculate a predicted probability $p(X)$ from fitted coefficients [[COGS 109 Lecture 10 Slides.pdf#page=5|S5]] [[COGS 109 Lecture 10 Slides.pdf#page=15|S15]] [[COGS 109 Lecture 10 Slides.pdf#page=24|S24]].
- [ ] State that the outcome must be categorical (0/1 data), even though the model outputs a probability [[COGS 109 Lecture 10 Slides.pdf#page=19|S19]] %%T 22:19%%.
- [ ] Say that $\exp(\beta_1)$ multiplies the odds, while $\beta_1$ changes the log odds, and that neither is a change in probability [[COGS 109 Lecture 10 Slides.pdf#page=21|S21]].
