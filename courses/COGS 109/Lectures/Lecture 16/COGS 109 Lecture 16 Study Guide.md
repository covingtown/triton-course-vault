# COGS 109 Lecture 16: Regularization

## What this lecture is about

Ordinary least squares (OLS) is not the only way to fit a linear model. When predictors outnumber observations, or nearly do, OLS is unstable, and shrinking the coefficients trades a little bias for a large drop in variance ([[COGS 109 Lecture 16 Slides.pdf#page=4|S4]]). Regularization does this shrinking while the model is being fit. Three methods do it: ridge regression shrinks every coefficient toward zero, lasso sets some exactly to zero, and elastic net mixes the two ([[COGS 109 Lecture 16 Slides.pdf#page=6|S6]]). You also need to know how to choose between them, why predictors must be standardized first, and why the tuning parameter is chosen by cross-validation ([[COGS 109 Lecture 16 Slides.pdf#page=3|S3]]).

## Why shrink coefficients?

OLS fits $Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + ... + \beta_p X_p + \epsilon$ by minimizing the residual sum of squares ([[COGS 109 Lecture 16 Slides.pdf#page=4|S4]]):

$$\text{RSS} = \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$ ([[COGS 109 Lecture 16 Slides.pdf#page=4|S4]])

Here $y_i$ is the observed outcome, $\hat{y}_i$ is the prediction for observation $i$, and $n$ is the number of observations ([[COGS 109 Lecture 16 Slides.pdf#page=4|S4]]).

When $n > p$, OLS fits well. When $p > n$, it is unstable and cannot find a unique solution for the coefficients ([[COGS 109 Lecture 16 Slides.pdf#page=4|S4]]). The remedy is to constrain or shrink the coefficient estimates. That makes the model less flexible, which means more bias, but it reduces variance ([[COGS 109 Lecture 16 Slides.pdf#page=4|S4]]). %%T 6:00%%

Recall what variance means here: a small change in the training data causes a large change in the model, that is, in the estimated $\hat{\beta}$ values ([[COGS 109 Lecture 16 Slides.pdf#page=5|S5]]). %%T 6:22%% Regularization (also called shrinkage) shrinks those estimates to reduce variance and prevent overfitting ([[COGS 109 Lecture 16 Slides.pdf#page=5|S5]]).

Regularization is not a separate step after fitting. The coefficients are found under the constraint while the model is being fit: you ask for the best betas subject to their being as small as possible. %%T 9:37%%

## The three methods in one view

| Method | What it does to the coefficients $\beta_j$ ([[COGS 109 Lecture 16 Slides.pdf#page=6\|S6]]) | Source |
| --- | --- | --- |
| Ridge regression | shrinks $\beta_j \to 0$ | [[COGS 109 Lecture 16 Slides.pdf#page=6\|S6]] |
| Lasso | sets some $\beta_j = 0$ | [[COGS 109 Lecture 16 Slides.pdf#page=6\|S6]] |
| Elastic net | a combination of ridge and lasso | [[COGS 109 Lecture 16 Slides.pdf#page=6\|S6]] |

In every case the coefficients are more constrained, so the model is less flexible with higher bias but less variance ([[COGS 109 Lecture 16 Slides.pdf#page=6|S6]]).

## Ridge regression

Ridge regression minimizes the RSS plus a penalty on the coefficients ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]):

$$\text{minimize RSS} + \lambda \sum_{j=1}^{p} \beta_j^2$$ ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]])

The sum is the L2 shrinkage penalty. $\lambda \ge 0$ is the tuning parameter that indexes how harsh the penalty is, and the fitted $\beta$s depend on the choice of $\lambda$ ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]).

Because you are minimizing the error and the penalty together, large coefficients are costly, and that is what pulls them toward zero. %%T 11:09%%

How $\lambda$ behaves ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]):

- When $\lambda = 0$, ridge regression equals OLS. ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]])
- As $\lambda \to \infty$, $\beta_j \to 0$ for every $j$. With every coefficient at zero there is no model left. %%T 12:44%% ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]])
- The value of $\lambda$ is selected by cross-validation. ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]])

Ridge has a closed-form solution, set against the OLS one ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]):

$$\hat{\beta}_{OLS} = (X^T X)^{-1}(X^T Y) \qquad \hat{\beta}_{Ridge} = (X^T X + \lambda I)^{-1}(X^T Y)$$ ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]])

The only change is $+\lambda I$ inside the inverse, which is "adding a ridge to the matrix" and gives the method its name ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]). $X$ is the predictor matrix, $Y$ the outcome, and $I$ the identity matrix, with ones along the diagonal ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]). %%T 14:37%% 

### How the coefficients behave as $\lambda$ grows

Plotted against $\lambda$ on the Credit data, the coefficients are widely spread when $\lambda$ is small and shrink toward zero as it increases ([[COGS 109 Lecture 16 Slides.pdf#page=8|S8]]). %%T 15:46%% The penalty is the same for every coefficient, but each coefficient does not shrink by the same amount: the shrinkage depends on how much that predictor explains the outcome. %%T 16:35%% %%T 16:40%%

> [!warning] Common confusion
> Ridge coefficients do not all fall steadily. One coefficient can rise a little as $\lambda$ increases while others fall. Only in the limit are they all forced to zero. [[COGS 109 Lecture 16 Slides.pdf#page=8|S8]] %%T 17:27%% [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=249&selection=294,11,301,30|ISLP p. 241]] %%q: individual coefficients, such as rating and income, may occasionally increase as%%

### Geometric picture (know this one)

Take a model with two predictors, with $\beta_1$ on the horizontal axis and $\beta_2$ on the vertical ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]). %%T 19:09%%

- The **RSS contours** are the blue ellipses. The center is the OLS solution $\beta$ (unconstrained). [[COGS 109 Lecture 16 Slides.pdf#page=9|S9]] %%T 19:35%%
- The **ridge constraint** is written
$$\min \text{RSS} \ \text{subject to} \ \sum_{j=1}^{p} \beta_j^2 \le s$$
and, for two predictors, $\sqrt{\beta_1^2 + \beta_2^2} \le s$ is a **circle** around zero ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]). Here $\|\hat{\beta}\|_2$ is the $\ell_2$ norm, how far $\hat{\beta}$ is from 0 ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]).
- A larger $\lambda$ means a smaller circle, so the coefficients are shrunk further ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]).
- The **ridge solution** $\beta_R$ is the point where the RSS contours meet the circle, so $\beta_1$ and $\beta_2$ are both shrunk relative to OLS ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]).

The two forms of the problem express the same idea: a constraint of size $s$, or a penalty weighted by $\lambda$ ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]). %%T 18:56%% With three predictors the constraint is a sphere. %%T 26:08%%

Where the circle meets the contours decides what happens to each coefficient, so one coefficient can go down while another goes up. %%T 23:37%%

### Why ridge beats OLS: bias and variance

As $\lambda \to \infty$, the ridge fit becomes less flexible, with bias up and variance down ([[COGS 109 Lecture 16 Slides.pdf#page=10|S10]]). The test MSE (or CV error) curve dips at an intermediate $\lambda$, where variance has fallen but bias has not yet grown much ([[COGS 109 Lecture 16 Slides.pdf#page=10|S10]]). [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=251&selection=120,2,120,43|ISLP p. 243]] %%q: the variance is high but there is no bias%%

Use ridge instead of OLS when $n \approx p$ or $p > n$, where the OLS fit is unstable or indeterminate with no unique solution for $\beta$. Ridge purposely adds a bit of bias to constrain the estimates ([[COGS 109 Lecture 16 Slides.pdf#page=10|S10]]). Forward selection is the other solution from the previous lecture, because it never fits the full model with all predictors. %%T 28:25%%

## Lasso

Ridge has one clear disadvantage: all $p$ predictors stay in the model. It shrinks coefficients but drops no predictor, which hurts when interpretability matters ([[COGS 109 Lecture 16 Slides.pdf#page=11|S11]]). Lasso (Least Absolute Shrinkage and Selection Operator) fixes this ([[COGS 109 Lecture 16 Slides.pdf#page=11|S11]]).

Lasso minimizes the RSS plus an L1 penalty on the coefficients ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]]):

$$\text{minimize RSS} + \lambda \sum_{j=1}^{p} |\beta_j|$$ ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]])

Compare this with ridge's $\beta_j^2$: lasso penalizes the absolute value ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]]). %%T 30:03%%

What lasso does ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]]):

- The L1 penalty forces some coefficient estimates to be exactly zero: as $\lambda \to \infty$, some $\beta_j = 0$. ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]])
- It yields **sparse models**, which contain only a subset of the predictors. That is automatic feature selection. ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]])
- When $\lambda = 0$, lasso equals OLS. ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]])
- $\lambda$ is selected by cross-validation. ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]])

Automatic selection replaces the tedious route of adding predictors one at a time and cross-validating. %%T 30:39%%

On the Credit data, lasso coefficients move toward zero like ridge ones, but some hit zero and are removed at various values of $\lambda$, while ridge coefficients keep shrinking without reaching zero ([[COGS 109 Lecture 16 Slides.pdf#page=13|S13]]). %%T 31:50%% The lasso paths look choppier than the smooth ridge paths. %%T 35:21%%

> [!definition]
> **Sparse model**: a model that contains only a subset of the predictors ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]]).

### Why the diamond zeroes out coefficients

The lasso constraint is
$$\min \text{RSS} \ \text{subject to} \ \sum_{j=1}^{p} |\beta_j| \le s$$
and $\|\beta\|_1 = \ell_1 \text{ norm} = \sum_{j=1}^{p} |\beta_j|$, which for two predictors is $|\beta_1| + |\beta_2| \le s$, a **diamond** ([[COGS 109 Lecture 16 Slides.pdf#page=16|S16]]). A larger $\lambda$ means a smaller diamond ([[COGS 109 Lecture 16 Slides.pdf#page=16|S16]]). The constraint is labeled "L2 shrinkage penalty" in the diagram, but the expression is the L1 penalty ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]]).

The diamond has sharp corners on the axes, so the RSS contours can touch it at a corner where one coefficient is exactly zero (here $\beta_1 = 0$); the lasso solution is $\beta_L$ ([[COGS 109 Lecture 16 Slides.pdf#page=16|S16]]). %%T 38:25%% The contours can still touch a flat side, in which case no coefficient is zero, but a corner gives more chances of zeroing coefficients out than a circle's smooth edge does. %%T 39:05%% With more predictors the constraint becomes a polytope, and the sharp corners are what produce feature selection ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=255&selection=102,35,102,76|ISLP p. 247]] %%q: the lasso leads to feature selection when%%).

Lasso can also leave nothing zeroed: that happens when $\lambda$ is small. A big $\lambda$ always zeroes some. %%T 39:57%% %%T 40:01%% ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]])

## When to use which

| Ridge regression | Lasso |
| --- | --- |
| Many predictors each contribute a little to predicting $Y$ | Only a few predictors actually matter for predicting $Y$ (sparsity) | ([[COGS 109 Lecture 16 Slides.pdf#page=17\|S17]])
| Highly correlated predictors | Automatic feature selection (some $\beta$ set to 0) | ([[COGS 109 Lecture 16 Slides.pdf#page=17\|S17]])
| Stabilize coefficient estimates without removing any predictors | A simpler, more interpretable model |
| | Less stable parameter estimates than ridge when predictors are correlated |

([[COGS 109 Lecture 16 Slides.pdf#page=17\|S17]])

Neither method wins everywhere: [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=256&selection=130,35,131,35|ISLP p. 248]] %%q: neither ridge regression nor the lasso will universally dominate the other%% Which one is better on a given data set is settled by cross-validation ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=256&selection=142,0,142,75|ISLP p. 248]] %%q: cross-validation can be used in order to determine which approach is better%%).

> [!warning] Common confusion
> Regularization is not normalization or standardization. Regularization shrinks coefficients while fitting the model; standardization rescales the predictors beforehand. %%T 34:25%% [[COGS 109 Lecture 16 Slides.pdf#page=20|S20]]

## Elastic net

Elastic net is for wanting the best of both worlds ([[COGS 109 Lecture 16 Slides.pdf#page=18|S18]]). Its constraint combines the L2 and L1 penalties ([[COGS 109 Lecture 16 Slides.pdf#page=19|S19]]):

$$\min \text{RSS} \ \text{subject to} \ (1 - \alpha)\sum_{j=1}^{p} \beta_j^2 + \alpha \sum_{j=1}^{p} |\beta_j| \le s$$ ([[COGS 109 Lecture 16 Slides.pdf#page=19|S19]])

$\alpha$ determines whether you lean toward ridge (L2) or lasso (L1) behavior, and a larger $\lambda$ means a smaller region ([[COGS 109 Lecture 16 Slides.pdf#page=19|S19]]). The first sum is the L2 penalty and the second is the L1 penalty ([[COGS 109 Lecture 16 Slides.pdf#page=19|S19]]). A larger $\alpha$ makes elastic net behave more like lasso and zero out more coefficients. %%T 42:37%% %%T 42:57%% $\beta_E$ is the elastic net solution, where the RSS meets the constraint, which is a rounded diamond ([[COGS 109 Lecture 16 Slides.pdf#page=19|S19]]). Its shape has no sharp corners but is not a circle either. %%T 43:26%%

## Choosing lambda and standardizing

$\lambda$ is chosen by cross-validation ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]). Try many values, predict a held-out validation set with each, and keep the $\lambda$ with the smallest error. %%T 13:06%% [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=260&selection=90,32,90,51|ISLP p. 252]] %%q: We choose a grid of%% Then the model is re-fit on all the data with the chosen $\lambda$ ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=260&selection=100,13,100,81|ISLP p. 252]] %%q: Finally, the model is re-fit using all of the available observations%%).

Standardize the predictors first, for every regularization technique ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]]):

$$\text{standardized } x_j = \frac{x_j - \mu_j}{\sigma_j}$$ ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]])

This gives each predictor mean = 0 and std = 1 ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]]). $\mu_j$ and $\sigma_j$ are not defined separately; given the mean = 0, std = 1 statement they are predictor $j$'s mean and standard deviation.

Why: predictor scale significantly affects regularized coefficient estimates ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]]).

> [!example] Worked example
> Predict house prices ($Y$) from $X_1$, square footage in $[500,5000]$, and $X_2$, number of bedrooms in $[0,6]$ ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]]).
> 1. Unstandardized, $\beta_1$ is very small (because $X_1$ has large values) and $\beta_2$ is much larger (because $X_2$ has small values). ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]])
> 2. The penalty $\lambda(\beta_1^2 + \beta_2^2)$ treats both coefficients equally, regardless of scale. ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]])
> 3. So $\beta_1$ is penalized less (square footage is overweighted) and $\beta_2$ more (bedrooms is underweighted). ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]])

<!-- poll -->
> [!question] Practice: lecture poll (S21)
> Which situation is most appropriate for using ridge regression instead of lasso? (A) When you expect only a small subset of predictors to have nonzero effects. (B) When interpretability is more important than prediction accuracy. (C) When you need automatic variable selection for sparsity. (D) When predictors are highly correlated and you want stable coefficient estimates.

> [!note]- Answer
> (D). Ridge suits highly correlated predictors and stabilizing estimates without removing any; the other options describe lasso ([[COGS 109 Lecture 16 Slides.pdf#page=17|S17]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S22)
> Both Ridge and Lasso impose penalties on coefficient size, but they behave differently. Which statement correctly distinguishes them? (A) Ridge can set some coefficients exactly to zero, while Lasso cannot. (B) Lasso and Ridge both perform subset selection by removing irrelevant predictors. (C) Ridge performs better than Lasso when only a few predictors are truly related to the response. (D) Lasso can set coefficients exactly to 0, while Ridge only shrinks them continuously toward 0.

> [!note]- Answer
> (D) ([[COGS 109 Lecture 16 Slides.pdf#page=12|S12]], [[COGS 109 Lecture 16 Slides.pdf#page=11|S11]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> Ridge regression shrinks $\beta \to 0$. Which of the following best describes the resulting bias-variance tradeoff as you increase the weight on the penalty term $\lambda$? (A) Bias decreases, variance increases (B) Both bias and variance decrease (C) Bias increases, variance decreases (D) Ridge regression eliminates bias entirely while maintaining low variance

> [!note]- Answer
> (C). A larger $\lambda$ makes the fit less flexible: bias up, variance down ([[COGS 109 Lecture 16 Slides.pdf#page=10|S10]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> If my OLS (unconstrained) coefficients are $\beta_1 = 5.2$ and $\beta_2 = 3.1$, then a reasonable estimate for my ridge regression coefficients are... Select all that apply. (A) $\beta_1 = 5.2, \beta_2 = 3.1$ (B) $\beta_1 = 4.1, \beta_2 = 2$ (C) $\beta_1 = 7.2, \beta_2 = 2.7$ (D) $\beta_1 = 0, \beta_2 = 0$ (E) All of the above

> [!note]- Answer
> The materials do not give the intended answer. What they establish: at $\lambda = 0$ ridge equals OLS, which is (A); a moderate $\lambda$ shrinks both coefficients toward zero, as in (B); and as $\lambda \to \infty$ all coefficients go to zero, as in (D) ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]]). Whether (C) counts as reasonable is not settled. Coefficients mostly shrink, though one can occasionally increase ([[COGS 109 Lecture 16 Slides.pdf#page=8|S8]]). %%T 34:01%% [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=249&selection=294,11,301,30|ISLP p. 241]] %%q: individual coefficients, such as rating and income, may occasionally increase as%%
<!-- /poll -->

Ridge coefficients can change a lot when a predictor is multiplied by a constant, unlike OLS coefficients, so standardizing makes the final fit independent of the measurement scale ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=250&selection=272,23,274,28|ISLP p. 242]] %%q: it is best to apply ridge regression after standardizing the predictors%%).

## Use in the project

Ridge, lasso and elastic net apply to logistic regression too, because they do the same thing there: shrink the coefficients. %%T 49:36%% Project Checkpoint 2 fits a logistic regression to a binarized outcome, with each student choosing a different method from best subset, forward, backward, ridge, lasso and elastic net ([[COGS 109 Lecture 16 Slides.pdf#page=25|S25]]).

## Know for the exam

- [ ] Explain how regularization affects the bias-variance tradeoff and when to apply it to a dataset ([[COGS 109 Lecture 16 Slides.pdf#page=3|S3]]).
- [ ] Understand and explain the ridge (L2) and lasso (L1) objective functions, and how $\lambda$ controls the amount of shrinkage ([[COGS 109 Lecture 16 Slides.pdf#page=3|S3]]).
- [ ] Interpret the geometric depiction of the lasso and ridge constraints ([[COGS 109 Lecture 16 Slides.pdf#page=3|S3]]). **(instructor emphasis)**: be able to explain the ridge picture ([[COGS 109 Lecture 16 Slides.pdf#page=9|S9]]). %%T 24:53%%
- [ ] Determine when to use ridge, lasso and elastic net from the dataset and modeling goals ([[COGS 109 Lecture 16 Slides.pdf#page=3|S3]]).
- [ ] Explain why predictors must be standardized before regularization, and why $\lambda$ is chosen by cross-validation ([[COGS 109 Lecture 16 Slides.pdf#page=3|S3]]). **(instructor emphasis)** on standardizing ([[COGS 109 Lecture 16 Slides.pdf#page=20|S20]]). %%T 45:58%%
- [ ] State what $\lambda = 0$ and $\lambda \to \infty$ do for ridge and for lasso ([[COGS 109 Lecture 16 Slides.pdf#page=7|S7]], [[COGS 109 Lecture 16 Slides.pdf#page=12|S12]]).
- [ ] Say why lasso gives exact zeros and ridge does not ([[COGS 109 Lecture 16 Slides.pdf#page=16|S16]]).
- [ ] **(exam scope)** Exam 2 is Monday, November 9th, 18 multiple-choice and 2 free-response questions, exactly 2x the quiz; no phones, no notes ([[COGS 109 Lecture 16 Slides.pdf#page=26|S26]]).
