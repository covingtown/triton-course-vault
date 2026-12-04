# COGS 109 Lecture 15: Model selection

## What this lecture is about

Ordinary least squares is not always the best way to fit a linear model. Two problems motivate alternatives: irrelevant predictors make a model harder to interpret, and when there are more predictors than observations OLS cannot find a unique answer ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]]). The first fix is subset selection: best subset, forward and backward selection, and the metrics (adjusted $R^2$, Mallows' $C_p$, AIC, BIC, cross-validation) used to pick the winning model. Shrinking coefficients (ridge, lasso, elastic net) comes next ([[COGS 109 Lecture 15 Slides.pdf#page=6|S6]]).

## Why replace OLS?

OLS fits $Y = \beta_0 + \beta_1 X_1 + \dots + \beta_p X_p + \epsilon$ by minimizing the residual sum of squares ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]]):

$$\text{RSS} = \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$ ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]])

Here $y_i$ is the observed outcome, $\hat{y}_i$ is the model's prediction for observation $i$, and $n$ is the number of observations ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]]).

There are two reasons to do something else ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]]):

1. **Interpretability.** Some predictors are not associated with the outcome. Removing them (setting $\beta_j = 0$) makes the model easier to interpret. The solution is feature selection, also called subset selection. ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]])
2. **Prediction accuracy.** When $n > p$, OLS fits well. When $p > n$ it is unstable and finds no unique solution for the coefficients. The solution is to constrain or shrink the coefficients, which makes the model less flexible: more bias, less variance. %%T 6:17%% ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]])

> [!warning] Common confusion
> You cannot simply drop every predictor with a high p-value and refit. Each coefficient is estimated in the presence of all the other predictors, so dropping several at once can throw away predictors that would have mattered had you kept some of the others. Principled selection methods avoid this. ([[COGS 109 Lecture 15 Slides.pdf#page=5|S5]]) %%T 8:10%%

## Best subset selection

Best subset selection fits every possible combination of predictors and keeps the best ([[COGS 109 Lecture 15 Slides.pdf#page=7|S7]]). The number of models that contain exactly $k$ predictors is

$$\binom{p}{k} = \frac{p!}{k!\,(p-k)!}$$ ([[COGS 109 Lecture 15 Slides.pdf#page=7|S7]])

where $p$ is the total number of predictors you have and $k$ is the number in the model ([[COGS 109 Lecture 15 Slides.pdf#page=7|S7]]). For $k = 1$ this is $p$ models. Across all sizes there are $2^p$ possible models, so the count blows up fast: $2^{10} = 1024$ ([[COGS 109 Lecture 15 Slides.pdf#page=7|S7]]).

With four predictors $X_1, \dots, X_4$ the procedure is ([[COGS 109 Lecture 15 Slides.pdf#page=8|S8]]):

1. Start with the null model $Y = \beta_0$ (the intercept-only model). ([[COGS 109 Lecture 15 Slides.pdf#page=8|S8]])
2. For $k = 1$, fit all models containing $k$ predictors with OLS (here four single-predictor models). ([[COGS 109 Lecture 15 Slides.pdf#page=8|S8]])
3. Choose the best of those models by the lowest error metric (for example RSS or CV MSE) ([[COGS 109 Lecture 15 Slides.pdf#page=8|S8]]).
4. Repeat steps 2 and 3 for $k = 2, 3, 4$. For $k = 2$ that is six models, one for each pair of predictors. ([[COGS 109 Lecture 15 Slides.pdf#page=8|S8]])
5. From the best model at each $k$, choose the overall winner (lowest error). ([[COGS 109 Lecture 15 Slides.pdf#page=8|S8]])

Step 5 is "choosing the best out of the best." Plotting RSS or $R^2$ against $k$, the best model at each $k$ traces a curve; the other models at that $k$ sit above or below it ([[COGS 109 Lecture 15 Slides.pdf#page=13|S13]]). Step 5 compares models of different sizes, which needs the metrics below.

Best subset is thorough but takes too long when $p$ is large ([[COGS 109 Lecture 15 Slides.pdf#page=9|S9]]). A huge search space also raises the chance of finding models that look good on the training data but do not predict new data ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=241&selection=129,10,130,42|ISLP p. 233]] %%q: The larger the search space, the higher the chance of finding models that look good on the training data%%).

## Forward and backward selection

Both are shortcuts that avoid fitting all $2^p$ models ([[COGS 109 Lecture 15 Slides.pdf#page=9|S9]]). Forward selection starts with the intercept-only model and adds predictors one at a time. Backward selection starts with all predictors and removes them one at a time.

### Forward selection

With four predictors ([[COGS 109 Lecture 15 Slides.pdf#page=10|S10]]):

1. Start with the intercept-only model $Y = \beta_0$. ([[COGS 109 Lecture 15 Slides.pdf#page=10|S10]])
2. Fit the single-predictor models (one per predictor).
3. Keep the best one (lowest error or p-value). Say it is $Y = \beta_0 + \beta_2 X_2 + \epsilon$. ([[COGS 109 Lecture 15 Slides.pdf#page=10|S10]])
4. Add each remaining predictor to the current model, one at a time, and keep the best. Say it is $Y = \beta_0 + \beta_2 X_2 + \beta_4 X_4 + \epsilon$. ([[COGS 109 Lecture 15 Slides.pdf#page=10|S10]])
5. Repeat step 4 until the error stops decreasing significantly.
6. From the best model at each $k$, pick the winner using cross-validation. ([[COGS 109 Lecture 15 Slides.pdf#page=10|S10]])

Each step builds on the previous winner, so the number of candidate models shrinks as you go. That is why forward selection is faster than best subset. %%T 20:37%% With 20 predictors, forward selection fits only 211 models, against 1,048,576 for best subset ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=242&selection=85,2,93,15|ISLP p. 234]] %%q: best subset selection requires fitting 1,048,576 models, whereas%%).

The price is that forward selection may miss the true best model. If $X_2$ is the best single predictor, every later model must contain $X_2$, even when the best pair would be $X_1$ and $X_3$ without it ([[COGS 109 Lecture 15 Slides.pdf#page=10|S10]]). Forward stepwise selection has the same limitation ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=242&selection=131,0,131,63|ISLP p. 234]] %%q: it is not guaranteed to find the best possible model out of all%%). This is unlikely in practice but possible, a trade-off between efficiency and exploring everything. %%T 31:27%%

> [!example] Worked example
> Predict house price from square footage, number of bedrooms and house age. Start with $Y = \beta_0 + \epsilon$ ([[COGS 109 Lecture 15 Slides.pdf#page=9|S9]]). Fit three single-predictor models (price on square footage, on bedrooms, on age). Suppose square footage wins. The next candidates are square footage plus bedrooms, and square footage plus age: two models. Pick the better, then choose the best model across sizes with cross-validation. Each model gets its own fitted betas, even when the notation reuses the same symbols. ([[COGS 109 Lecture 15 Slides.pdf#page=11|S11]]) %%T 28:43%%

### Backward selection

With four predictors ([[COGS 109 Lecture 15 Slides.pdf#page=12|S12]]):

1. Fit the full model with all predictors.
2. Fit all models with one predictor removed.
3. Keep the best (smallest error).
4. Remove another predictor from the current model and keep the best result ([[COGS 109 Lecture 15 Slides.pdf#page=12|S12]]).
5. Repeat step 4 until a model has only one predictor.
6. From the best model at each $k$, pick the winner using CV. ([[COGS 109 Lecture 15 Slides.pdf#page=12|S12]])

The idea is to see how many predictors can be removed before the error shoots up. %%T 33:41%%

### Reading the error curve

Plot error (RSS, CV MSE, or any error metric) or $R^2$ against the number of predictors, using the best model at each size. The curve drops and then levels off; the bend is called the elbow, and it marks where extra predictors stop helping. %%T 35:48%% ([[COGS 109 Lecture 15 Slides.pdf#page=13|S13]])

### Which one to use

| | Backward | Forward |
| --- | --- | --- |
| Sample size | Needs $n \gg p$ (roughly $n > 5p$) | Works when $n \le p$; also when $n$ and $p$ are close ([[COGS 109 Lecture 15 Slides.pdf#page=14\|S14]]) |
| Use when | You believe most predictors are potentially relevant | $p$ is very large and you need to find the relevant few ([[COGS 109 Lecture 15 Slides.pdf#page=14\|S14]]) |
| Other | Exposes multicollinearity, because all variables are considered together at the start | The only method possible when $n \le p$ ([[COGS 109 Lecture 15 Slides.pdf#page=14\|S14]]) |

Backward selection fails when $n < p$ because the full model cannot be fit. Then $X$ is not full rank (underdetermined), so infinitely many $\beta$ values predict $Y$ equally well. Recall $\hat{\beta} = (X^T X)^{-1} X^T Y$: here $X$ is the matrix of predictors, $Y$ the outcome vector, and $\hat\beta$ the estimated coefficients; the matrix $X^T X$ cannot be inverted in this case. ([[COGS 109 Lecture 15 Slides.pdf#page=14|S14]]) %%T 37:46%% Backward selection needs more samples than variables ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=243&selection=151,0,155,14|ISLP p. 235]] %%q: Backward selection requires that the number of samples n is larger than%%).

Backward selection wants roughly $n > 5p$; with $n$ around 80 and $p$ around 60 or 70, $n$ and $p$ are close, so use forward selection. %%T 39:06%% ([[COGS 109 Lecture 15 Slides.pdf#page=14|S14]])

> [!warning] Common confusion
> Backward selection needs the full model to be fit. That is why $n = 100$ with $p = 100$ rules it out: use forward selection. ([[COGS 109 Lecture 15 Slides.pdf#page=14|S14]], [[COGS 109 Lecture 15 Slides.pdf#page=24|S24]])

## Comparing models of different sizes

RSS and $R^2$ cannot choose among models with different numbers of predictors. The full model always has the smallest RSS and largest $R^2$, because these measure training error, not test error ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=244&selection=27,0,27,51|ISLP p. 236]] %%q: RSS and R2 are not suitable for selecting the best model among%%). Using them would always pick the model with every predictor ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=239&selection=202,69,203,57|ISLP p. 231]] %%q: we will always end up with a model involving all of the variables%%). ([[COGS 109 Lecture 15 Slides.pdf#page=23|S23]])

There are two routes to an estimate of test error:

- **Directly:** cross-validation, which works on all model types but can be expensive for large datasets ([[COGS 109 Lecture 15 Slides.pdf#page=15|S15]]).
- **Indirectly:** adjust the training error for the bias due to overfitting. Training error underestimates test error, so these metrics add a penalty to it. ([[COGS 109 Lecture 15 Slides.pdf#page=15|S15]]) %%T 40:56%%

The four indirect metrics are adjusted $R^2$, Mallows' $C_p$, AIC and BIC. They can all compare models with different numbers of predictors. $C_p$, AIC and BIC are better when lower; adjusted $R^2$ is better when higher. ([[COGS 109 Lecture 15 Slides.pdf#page=16|S16]])

### Adjusted $R^2$

$$R^2_{adj} = 1 - \frac{\text{RSS}/(n-p-1)}{\text{TSS}/(n-1)}$$ ([[COGS 109 Lecture 15 Slides.pdf#page=17|S17]])

$n$ is the sample size, $p$ the number of predictors, $\text{RSS} = \sum_{i=1}^{n}(y_i - \hat{y}_i)^2$ and $\text{TSS} = \sum_{i=1}^{n}(y_i - \bar{y})^2$, where $\bar{y}$ is the mean of the outcome ([[COGS 109 Lecture 15 Slides.pdf#page=17|S17]]).

It measures how much of the variation in $Y$ the predictors $X$ explain, adjusted for the number of predictors. A new predictor raises adjusted $R^2$ only if it improves the fit enough. It is used only for linear regression models. ([[COGS 109 Lecture 15 Slides.pdf#page=17|S17]])

### Mallows' $C_p$

$$C_p = \frac{\text{RSS}_p}{\text{MSE}_{\text{full}}} - n + 2p$$ ([[COGS 109 Lecture 15 Slides.pdf#page=18|S18]])

$\text{RSS}_p$ is the residual sum of squares of a model with $p$ predictors, $\text{MSE}_{\text{full}}$ is the MSE of the full model (all predictors), and $n$ is the sample size ([[COGS 109 Lecture 15 Slides.pdf#page=18|S18]]).

It compares the error of a subset model to the full model while penalizing the number of predictors through the $2p$ term. Smaller is better, and it is used only for linear regression. ([[COGS 109 Lecture 15 Slides.pdf#page=18|S18]]) %%T 44:27%% The poll slide writes the denominator as $\hat\sigma^2$ instead of $\text{MSE}_{\text{full}}$; how the two relate is not explained in lecture ([[COGS 109 Lecture 15 Slides.pdf#page=25|S25]]).

### AIC and BIC

$$\text{AIC} = -2\log(\hat{\mathcal{L}}) + 2p \qquad \text{BIC} = -2\log(\hat{\mathcal{L}}) + p\log(n)$$ ([[COGS 109 Lecture 15 Slides.pdf#page=19|S19]])

$\hat{\mathcal{L}}$ is the maximum likelihood estimate of the model, $p$ the number of predictors, and $n$ the sample size ([[COGS 109 Lecture 15 Slides.pdf#page=19|S19]]).

Both balance fit (through the likelihood) against complexity (through a penalty on $p$). Smaller is better. BIC penalizes predictors more heavily than AIC, so it prefers simpler models. ([[COGS 109 Lecture 15 Slides.pdf#page=19|S19]]) %%T 46:21%% BIC places a heavier penalty on models with many variables ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=246&selection=6,0,6,72|ISLP p. 238]] %%q: the BIC statistic generally places a heavier penalty on models with many%%).

They compare any models that predict the same outcome, fit to the same data by maximum likelihood estimation (MLE). That is why they work beyond linear regression, for example logistic regression, which is also fit by MLE. ([[COGS 109 Lecture 15 Slides.pdf#page=19|S19]]) %%T 45:05%%

### Summary table

| Metric | What it measures | Direction | When to use |
| --- | --- | --- | --- |
| Adjusted $R^2$ | Variance explained, penalizing unnecessary predictors | Higher is better | Linear regression models with different numbers of predictors ([[COGS 109 Lecture 15 Slides.pdf#page=20\|S20]]) |
| Mallows' $C_p$ | Linear regression fit relative to number of predictors | Lower is better | Linear regression models with different numbers of predictors ([[COGS 109 Lecture 15 Slides.pdf#page=20\|S20]]) |
| AIC | Fit penalized for complexity | Lower is better | Any models predicting the same outcome, fit with MLE ([[COGS 109 Lecture 15 Slides.pdf#page=20\|S20]]) |
| BIC | Like AIC, harsher complexity penalty | Lower is better | Same as AIC; also when $n$ is large and you want simpler models ([[COGS 109 Lecture 15 Slides.pdf#page=20\|S20]]) |

Cross-validation gives a direct estimate of test error and makes fewer assumptions than the four metrics ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=247&selection=143,0,143,76|ISLP p. 239]] %%q: it provides a direct estimate of the test error, and makes fewer assumptions%%).

## Reading the metrics in Python

In the OLS regression output, adjusted $R^2$ appears as "Adj. R-squared", and the log-likelihood, AIC and BIC appear together below it. The log-likelihood is what the AIC and BIC are computed from. For AIC and BIC, you want lower values. ([[COGS 109 Lecture 15 Slides.pdf#page=21|S21]]) %%T 47:43%% Plotting a metric against the number of predictors shows the best model size, again by the bend in the curve ([[COGS 109 Lecture 15 Slides.pdf#page=16|S16]]) %%T 42:10%%. Homework 6 applies subset selection to predict baseball players' salary and then compares models with these metrics ([[COGS 109 Lecture 15 Slides.pdf#page=22|S22]]).

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> What's the main drawback with using RSS or $R^2$ to select the best linear regression model? (A) RSS and $R^2$ only apply to models with many predictors. (B) RSS and $R^2$ don't adjust for the number of predictors, so the best model will always be the one with the most predictors. (C) RSS overestimates test error. (D) There's no problem, since $R^2$ adjusts for model complexity.

> [!note]- Answer
> No answer is marked. The material supports (B): RSS and $R^2$ are training-error measures, so the full model always wins. The metrics that adjust for training-error bias exist for exactly this reason ([[COGS 109 Lecture 15 Slides.pdf#page=15|S15]], [[COGS 109 Lecture 15 Slides.pdf#page=17|S17]]). Option (D) fails because ordinary $R^2$ does not adjust; adjusted $R^2$ does.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> You are fitting a dataset with n = 100 datapoints and p = 100 possible predictors. Which subset selection method should you use? (A) Use backward selection, since you can fit the full model with all predictors. (B) Use forward selection, because $p$ is large relative to $n$. (C) Use best subset selection, because it's the most thorough. (D) Either method works equally well as long as you use the same model selection criterion.

> [!note]- Answer
> (B). Backward selection needs $n \gg p$ to fit the full model; with $n \le p$ forward selection is the method to use ([[COGS 109 Lecture 15 Slides.pdf#page=14|S14]]). (B) was confirmed aloud after the vote. %%T 49:38%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> Which correctly ranks the model selection methods in order of how much they penalize model complexity (number of predictors)? (A) Adjusted $R^2$, Mallow's $C_p$, AIC, BIC. (B) Mallow's $C_p$, AIC, BIC, Adjusted $R^2$. (C) AIC, Adjusted $R^2$, Mallow's $C_p$, BIC. (D) They all penalize model complexity by the same amount.

> [!note]- Answer
> No answer is marked or given aloud. It is established that BIC penalizes more heavily than AIC ([[COGS 109 Lecture 15 Slides.pdf#page=19|S19]]) and that the options differ in how they penalize (D is wrong). Adjusted $R^2$ and $C_p$ are not ranked against the others, so the full order is not settled here.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> You have fit 3 different linear regression models that all predict house price and want to compare them to find the one with the best predictive performance. Which model selection metric or methods could you use? Select all: (A) Adjusted $R^2$ (B) Mallow's $C_p$ (C) AIC or BIC (D) Cross-validation.

> [!note]- Answer
> All four: (A), (B), (C) and (D). Adjusted $R^2$ and $C_p$ compare linear regression models, AIC and BIC compare any models of the same outcome fit by MLE (which includes linear regression), and cross-validation works on all model types ([[COGS 109 Lecture 15 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 15 Slides.pdf#page=15|S15]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S27)
> You have fit 3 different logistic regression models that all predict house price and want to compare them to find the one with the best predictive performance. Which model selection metric or methods could you use? Select all: (A) Adjusted $R^2$ (B) Mallow's $C_p$ (C) AIC or BIC (D) Cross-validation.

> [!note]- Answer
> (C) and (D). Adjusted $R^2$ and $C_p$ are for linear regression only; AIC and BIC apply to MLE-fit models, and cross-validation works on all model types ([[COGS 109 Lecture 15 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 15 Slides.pdf#page=15|S15]]).
<!-- /poll -->

## Know for the exam

- [ ] Explain why we might replace OLS with a model that uses fewer predictors ([[COGS 109 Lecture 15 Slides.pdf#page=3|S3]]).
- [ ] Decide whether forward or backward selection is appropriate for a dataset, given $n$ and $p$ ([[COGS 109 Lecture 15 Slides.pdf#page=3|S3]]). **(instructor emphasis)** %%T 36:50%%
- [ ] Implement best subset, forward and backward selection, and calculate how many models each one fits ([[COGS 109 Lecture 15 Slides.pdf#page=3|S3]]).
- [ ] Compare adjusted $R^2$, Mallows' $C_p$, AIC, BIC and cross-validation by what each measures and when to apply them ([[COGS 109 Lecture 15 Slides.pdf#page=3|S3]]). **(instructor emphasis)** %%T 47:00%%
- [ ] State which metrics are higher-is-better and which lower-is-better ([[COGS 109 Lecture 15 Slides.pdf#page=16|S16]]). **(instructor emphasis)** %%T 47:12%%
- [ ] Explain why RSS and $R^2$ cannot select among models of different sizes ([[COGS 109 Lecture 15 Slides.pdf#page=23|S23]]).
- [ ] Know that the formulas do not need to be memorized: if one is needed on the exam, it will be given. **(exam scope)** ([[COGS 109 Lecture 15 Slides.pdf#page=18|S18]]) %%T 44:18%%
- [ ] Know what is being penalized: the $2p$ term in $C_p$ and AIC, and $p\log(n)$ in BIC. ([[COGS 109 Lecture 15 Slides.pdf#page=18|S18]], [[COGS 109 Lecture 15 Slides.pdf#page=19|S19]]) %%T 44:27%%
