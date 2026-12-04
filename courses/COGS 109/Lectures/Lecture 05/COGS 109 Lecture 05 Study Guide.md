# COGS 109 Lecture 05: Multiple Linear Regression

## What this lecture is about

Multiple linear regression (MLR) predicts one outcome from more than one predictor in a single model ([[COGS 109 Lecture 05 Slides.pdf#page=5|S5]]). The running example is Advertising, with sales as the outcome and TV, radio and newspaper as predictors ([[COGS 109 Lecture 05 Slides.pdf#page=8|S8]]). You will learn the model in scalar and matrix form, how it is fitted by least squares, how to read the output, why a coefficient can change between a simple and a multiple regression, the assumptions, and how to judge fit with RSE and $R^2$ ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).

## Learning goals (from the slides)

By the end of today you should be able to ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]):

1. Write the equation for a multiple linear regression (MLR) model in scalar and matrix form, and explain why it is better than fitting separate SLR models. [[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]
2. Interpret the coefficients of an MLR model, and explain why it can differ from the SLR estimate for the same predictor. [[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]
3. State the null and alternative hypotheses for the overall F-test and for individual coefficients, and use them to decide which predictors are related to the response. [[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]
4. Identify whether a dataset satisfies or violates the assumptions of MLR.
5. Evaluate an MLR model using residual standard error (RSE) and $R^2$ to judge how well the model fits. [[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]

These learning goals tell you exactly what you will be tested on ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).

## Why not several simple regressions?

Suppose you fit three separate simple linear regressions (SLRs) to the Advertising data, one per predictor. Two problems follow ([[COGS 109 Lecture 05 Slides.pdf#page=4|S4]]):

1. With more than one SLR model, it is unclear how to make one prediction of sales ([[COGS 109 Lecture 05 Slides.pdf#page=4|S4]]). Each budget is tied to its own regression equation, so none of them gives a single prediction ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=90|ISLP p. 81]]).
2. Each model ignores the other two potential predictors ([[COGS 109 Lecture 05 Slides.pdf#page=4|S4]]).

The two settings differ in what they relate: SLR relates one predictor to one outcome, MLR relates more than one predictor to one outcome ([[COGS 109 Lecture 05 Slides.pdf#page=5|S5]]). One MLR is often better than three SLRs because each SLR ignores the excluded predictors, MLR takes each predictor's contribution into account given the others, and MLR makes one prediction from several predictors ([[COGS 109 Lecture 05 Slides.pdf#page=8|S8]]).

## The model

### Scalar form

$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \ldots + \beta_p X_p + \epsilon$$
([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]])

- $Y$ is the output or response. [[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]
- $X_1, \ldots, X_p$ are the predictors or features. [[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]
- $\beta_0, \ldots, \beta_p$ are unknown parameters we are trying to estimate. [[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]
- $\epsilon$ is the irreducible error. [[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]
- $\beta_j$ is the association between the predictor $X_j$ and $Y$. [[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]

All of these definitions are on [[COGS 109 Lecture 05 Slides.pdf#page=7|S7]].

> [!definition]
> $\beta_j$ is the "slope" or expected change in $Y$ for a 1-unit increase in $X_j$, holding all other predictors $X_{-j}$ fixed. $\beta_0$ is the "y-intercept," or expected $Y$ when $X_1, \ldots, X_p = 0$ ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]).

> [!warning] Common confusion
> "Holding all other predictors fixed" is the most important part of reading an MLR coefficient, and forgetting it is the biggest mistake students make on exams. If several predictors change at once, you cannot tell which one produced the change in $Y$, so you interpret $\beta_j$ by changing only $X_j$ ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]). %%T 18:16%% %%T 18:58%%

With several predictors, $\beta_0$ can no longer be read off a plot as a y-intercept, since the model lives in more than two dimensions, but it is still the value of $Y$ when every predictor is 0 ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]). %%T 20:01%%

For the Advertising data the model is $\text{sales} = \beta_0 + \beta_1 \text{TV} + \beta_2 \text{Radio} + \beta_3 \text{Newspaper}$ ([[COGS 109 Lecture 05 Slides.pdf#page=8|S8]]).

### One equation per observation, then matrix form

Writing the model out for each observation gives $y_i = \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \ldots + \beta_p x_{ip} + \epsilon_i$ for $i = 1, \ldots, n$ ([[COGS 109 Lecture 05 Slides.pdf#page=10|S10]]).

Stacking all $n$ equations gives the matrix form: [[COGS 109 Lecture 05 Slides.pdf#page=11|S11]]

$$Y = X\beta + \epsilon$$
([[COGS 109 Lecture 05 Slides.pdf#page=11|S11]])

| Symbol | Meaning | Size |
|---|---|---|
| $Y$ | output, response (sales) | $n \times 1$ ([[COGS 109 Lecture 05 Slides.pdf#page=11\|S11]]) |
| $X$ | predictors, features (TV, radio, newspaper), with a first column of 1's | $n \times (p+1)$ ([[COGS 109 Lecture 05 Slides.pdf#page=11\|S11]]) |
| $\beta$ | unknown parameters | $(p+1) \times 1$ ([[COGS 109 Lecture 05 Slides.pdf#page=11\|S11]]) |
| $\epsilon$ | irreducible error | $n \times 1$ ([[COGS 109 Lecture 05 Slides.pdf#page=11\|S11]]) |

The column of 1's is added for the y-intercept ([[COGS 109 Lecture 05 Slides.pdf#page=11|S11]]). Multiplying it by $\beta_0$ gives back $\beta_0$, so the matrix product reproduces the scalar equation for every observation. This is also why the Python code adds a constant column to the predictors ([[COGS 109 Lecture 05 Slides.pdf#page=15|S15]]). %%T 25:07%% %%T 32:54%%

The $\beta$'s are called coefficients, parameters or weights, depending on the field, and $\beta_0$ is also called the bias; expect different names for the same thing in other classes ([[COGS 109 Lecture 05 Slides.pdf#page=11|S11]]). %%T 28:01%% %%T 28:21%%

MLR has the same model attributes as SLR: low flexibility and high interpretability, as the map of model attributes marks it for $Y = X\beta + \epsilon$ ([[COGS 109 Lecture 05 Slides.pdf#page=12|S12]]). The map also carries the labels prediction, inference, supervised and parametric; they are left unexplained.

## Fitting the model: ordinary least squares

> [!definition]
> Ordinary least squares (OLS) fits a multiple linear regression model by finding the values of $\hat\beta_0, \hat\beta_1, \ldots, \hat\beta_p$ that minimize the residual sum of squares (RSS) ([[COGS 109 Lecture 05 Slides.pdf#page=13|S13]]).

$$\text{RSS} = \sum_{i=1}^{n} \left(y_i - \hat f(x_i)\right)^2$$
([[COGS 109 Lecture 05 Slides.pdf#page=13|S13]])

- $y_i - \hat f(x_i)$ is the residual, the vertical gap between an observation and the fitted surface ([[COGS 109 Lecture 05 Slides.pdf#page=13|S13]]).
- $n$ is the number of observations ([[COGS 109 Lecture 05 Slides.pdf#page=11|S11]]).
- With two predictors the fit is a plane, not a line, and a residual is the distance from a point to that plane; with more predictors you can no longer draw it ([[COGS 109 Lecture 05 Slides.pdf#page=13|S13]]). %%T 29:47%% %%T 31:54%%
- With two predictors the fit is a plane, chosen to minimize the sum of the squared vertical distances from the observations ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=91|ISLP p. 82]]).

To find the minimum ([[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]):

1. Set the derivative to zero: $\dfrac{\partial \text{RSS}}{\partial \beta_j} = \dfrac{\partial \sum_{i=1}^{n}(y_i - \hat y_i)^2}{\partial \beta_j} = 0$. [[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]
2. Using matrix form: $= X^T(Y - X\hat\beta) = 0$. [[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]
3. Expand: $= X^T Y - (X^T X)\hat\beta = 0$. [[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]
4. Rearrange: $\Rightarrow X^T Y = (X^T X)\hat\beta$. [[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]
5. Solve: $\Rightarrow \hat\beta = (X^T X)^{-1}(X^T Y)$. [[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]

There is a closed-form solution for each $\beta_j$, and you use a program to compute it ([[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]). The estimates are most easily written with matrix algebra, and statistical software computes them ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=90|ISLP p. 81]]). The fitted value is written $\hat f(x_i)$ on the previous slide ([[COGS 109 Lecture 05 Slides.pdf#page=13|S13]]) and $\hat y_i$ on this one ([[COGS 109 Lecture 05 Slides.pdf#page=14|S14]]); they are not said to be the same thing, but they play the same role in RSS.

The matrix solution is what the code computes when you call `model.fit`, for SLR and MLR alike. %%T 31:03%% In Python the code is the same as for SLR, but you include more predictors in X ([[COGS 109 Lecture 05 Slides.pdf#page=15|S15]]):

```
import statsmodels.api as sm
X = sm.add_constant(x)       # adds a column of 1s
model = sm.OLS(y, X).fit()   # fit the model
```

The lab fits the Boston data with lstat and age using `sm.OLS` and a model-matrix builder ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=131|ISLP p. 122]]). It then fits all predictors using `Boston.columns.drop('medv')` as the list of terms ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=131|ISLP p. 122]]).

## Reading the output

`model.summary()` for the Advertising model has several places to look ([[COGS 109 Lecture 05 Slides.pdf#page=16|S16]]):

| Part of the output | What it is |
|---|---|
| coef column | the estimates $\hat\beta_0, \hat\beta_1, \hat\beta_2, \hat\beta_3$ ([[COGS 109 Lecture 05 Slides.pdf#page=16\|S16]]) |
| P>\|t\| column | p-value for each parameter |
| [0.025, 0.975] columns | 95% confidence intervals |
| F-statistic and Prob (F-statistic) | the F-statistic and its p-value on the F-test ([[COGS 109 Lecture 05 Slides.pdf#page=16\|S16]]) |

Read the output in this order. First check that the dependent variable is sales and the method is OLS. Then look at the F-statistic's p-value to see whether at least one predictor is significant. Only then read the coefficients and their p-values to see which ones. %%T 34:01%% %%T 44:17%%

The output lists estimates for the intercept, TV, Radio and Newspaper, a p-value for each, and an F-statistic ([[COGS 109 Lecture 05 Slides.pdf#page=16|S16]]). The same fit gives an intercept of 2.939, TV 0.046, radio 0.189 and newspaper -0.001, with a newspaper p-value of 0.8599 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]]). The $R^2$ is 0.897 and an F-statistic of 570 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=94|ISLP p. 85]]). The values in the printed output itself are in the image only and are not checked here.

## Is at least one predictor useful? The F-test

> [!definition]
> The F-test asks whether at least one predictor is useful. $H_0$: $\beta_1 = \beta_2 = \ldots = \beta_p = 0$, there is no relationship between $Y$ and $X_{1:p}$. $H_A$: at least one $\beta_j \neq 0$, there is at least one significant predictor $X_j$. The output is an F-stat and a p-value ([[COGS 109 Lecture 05 Slides.pdf#page=9|S9]], [[COGS 109 Lecture 05 Slides.pdf#page=17|S17]]).

$$F = \frac{(TSS - RSS)/p}{RSS/(n - p - 1)}$$
([[COGS 109 Lecture 05 Slides.pdf#page=17|S17]])

- $TSS$ and $RSS$: $TSS = \sum (y_i - \bar y)^2$ and $RSS = \sum (y_i - \hat y_i)^2$ ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=93|ISLP p. 84]]). TSS is not defined in S17.
- $p$ is the number of predictors and $n$ is the number of observations ([[COGS 109 Lecture 05 Slides.pdf#page=17|S17]], [[COGS 109 Lecture 05 Slides.pdf#page=11|S11]]).

How to read it: when there is no relationship, the F-statistic is expected to be close to 1, and when the alternative is true we expect F to be greater than 1 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=93|ISLP p. 84]]). For the Advertising data F is 570, far larger than 1, which is strong evidence that at least one medium is related to sales ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=93|ISLP p. 84]]). In practice, read the p-value of the F-test rather than the size of F, because how big F is varies with the model and the number of data points; a large F goes with a small p-value ([[COGS 109 Lecture 05 Slides.pdf#page=17|S17]]). %%T 40:34%% %%T 43:47%%

How large F must be depends on the number of observations and predictors ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=94|ISLP p. 85]]).

> [!warning] Common confusion
> Why look at the F-stat in addition to p-values? For a large number of predictors, individual p-values can be below 0.05 by chance, and the F-stat adjusts for the number of predictors ([[COGS 109 Lecture 05 Slides.pdf#page=17|S17]]). Example: with $p = 100$ and no true association, about 5% of the individual p-values will fall below 0.05 by chance ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=95|ISLP p. 86]]).

The F-test is about the whole model; individual predictors do not have F-statistics of their own. %%T 44:24%% %%T 44:29%%

Individual coefficients: the t-statistic and p-value reported for each predictor say whether that predictor is related to the response after adjusting for the other predictors ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=94|ISLP p. 85]]). Each of these is equivalent to the F-test that omits that single variable ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=94|ISLP p. 85]]).

> [!example] Worked example
> Try three questions about the Advertising output ([[COGS 109 Lecture 05 Slides.pdf#page=18|S18]]). No answers are given, so these are read from the output and from S9.
> 1. $H_0$ and $H_A$ of the F-test are the pair above ([[COGS 109 Lecture 05 Slides.pdf#page=9|S9]]).
> 2. TV and Radio are significant. Newspaper is not, so it is not contributing to the prediction of sales in this model (and you would consider dropping it; how many to drop is a later topic): in ISLP's version of this fit its p-value is 0.8599 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]], [[COGS 109 Lecture 05 Slides.pdf#page=18|S18]]).
> 3. The Radio coefficient $\hat\beta_2$ (0.189 in ISLP) is the expected change in sales for a 1-unit increase in Radio, holding the other predictors fixed ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]], [[COGS 109 Lecture 05 Slides.pdf#page=18|S18]], [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]]).

## Why a coefficient differs between SLR and MLR

Newspaper is significant in the SLR but not in the MLR ([[COGS 109 Lecture 05 Slides.pdf#page=19|S19]]). In the MLR its coefficient is -0.001 and its p-value is 0.8599 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]]). The correlation between radio and newspaper is 0.3541 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]]).

The explanation ([[COGS 109 Lecture 05 Slides.pdf#page=20|S20]]):

- Coefficients can change values and lose significance between SLR and MLR.
- In SLR, a single predictor gets credit for everything it shares with the other excluded predictors. [[COGS 109 Lecture 05 Slides.pdf#page=20|S20]]
- In MLR, each coefficient reflects that predictor's association with the outcome holding the others fixed. [[COGS 109 Lecture 05 Slides.pdf#page=20|S20]]

Why this happens: markets with high newspaper spending tend to also have high radio spending. If radio is associated with sales and newspaper is not, a simple regression of sales on newspaper still shows a positive relationship. Newspaper is a surrogate for radio and gets "credit" for the association between radio and sales ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]]). Another example: regressing shark attacks on ice cream sales alone shows a positive relationship. Adding temperature makes ice cream sales no longer significant ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=92|ISLP p. 83]]).

> [!warning] Common confusion
> In the SLR, newspaper "soaks up" credit that radio and TV would have explained, because it is correlated with radio. %%T 49:11%% The same predictor can have a different coefficient in SLR and MLR because the SLR ignores the other predictors, while the MLR holds them fixed ([[COGS 109 Lecture 05 Slides.pdf#page=20|S20]]).

Compare two predictor pairs: radio and newspaper (r = 0.354) and radio and TV (r = 0.054). The takeaway is to check for multicollinearity in predictors ([[COGS 109 Lecture 05 Slides.pdf#page=22|S22]]).

## Assumptions

The assumptions are the same as for SLR plus one extra: little or no multicollinearity. Predictors being a little correlated is fine; what you want to avoid is predictors highly correlated with each other. %%T 49:37%% %%T 49:56%% ([[COGS 109 Lecture 05 Slides.pdf#page=21|S21]]):

1. Linearity: linear relationship between $X$ and $Y$. [[COGS 109 Lecture 05 Slides.pdf#page=21|S21]]
2. Independent errors: errors/residuals are uncorrelated.
3. Homoscedasticity: errors/residuals have constant variance.
4. Normality of errors: errors/residuals are normally distributed.
5. No multicollinearity: predictors are not highly correlated with each other.

The extra one is the fifth ([[COGS 109 Lecture 05 Slides.pdf#page=21|S21]]).

## Judging fit: RSE and $R^2$

These are the same metrics as in SLR ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]).

$$\text{RSE} = \sqrt{\frac{\text{RSS}}{n - p - 1}}, \qquad \text{RSS} = \sum_{i=1}^{n} (y_i - \hat y_i)^2$$
([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]])

- RSE is in units of $Y$, adjusted for the number of predictors $p$, so it is easy to interpret: it is how far, on average, the observed values deviate from the fitted line. Mean squared error is in squared units and does not have this property ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]). %%T 3:57%% %%T 5:18%%
- RSE is in units of $Y$, adjusted for the number of predictors $p$ ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]).

$$R^2_{adj} = 1 - (1 - R^2)\frac{n - 1}{n - p - 1}$$
([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]])

- $R^2$ read as a percentage is the share of the variance in $Y$ explained by the predictors. It is not a correlation, and it is not the share of cases predicted correctly. Small $r$ is the Pearson correlation; big $R^2$ is variance explained, and for simple linear regression only, $R^2$ equals $r^2$ ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]). %%T 9:06%% %%T 10:18%% %%T 11:17%%
- $R^2 \in [0,1]$ is the proportion of variance in $Y$ explained by $X$ ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]).
- $p$ is the number of predictors ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]).

> [!warning] Common confusion
> $R^2$ always increases with more predictors, and tiny gains can be meaningless, so use adjusted $R^2$ instead ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]). Example: adding newspaper to a model with TV and radio gives only a tiny increase in $R^2$. This is because adding a variable always lowers RSS on the training data ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=97|ISLP p. 88]]).

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> Which statement best interprets β₃ in Y = β₀ + β₁X₁ + β₂X₂ + β₃X₃ + ϵ? (A) Change in Y per 1-unit change in X₃, ignoring other X’s. (B) Change in Y per 1-unit change in X₃, holding all other X’s fixed. (C) Proportion of variance explained by X₃. (D) Mean of Y when all X’s are 0.

> [!note]- Answer
> (B). β_j is the expected change in Y for a 1-unit increase in X_j, holding all other predictors fixed ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]], [[COGS 109 Lecture 05 Slides.pdf#page=20|S20]]). (A) describes a simple regression coefficient, (C) describes R², and (D) describes the intercept β₀ ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]], [[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]). The poll slide itself marks no answer; this follows from S7 and S20.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> Which dataset best meets the assumptions of a multiple linear regression model? (A), (B), (C), (D): the slide shows four plots. (A) residuals against fitted values, forming a U shape. (B) residuals against fitted values, with spread that widens as fitted values grow. (C) a scatterplot of X1 (Radio Advertising Budget) against X2 (TV Advertising Budget) with no visible pattern. (D) a scatterplot of Predictor X1 against Predictor X2 lying close to a straight line.

> [!note]- Answer
> (C). The assumptions are linearity, independent errors, constant variance of the errors, normal errors, and no multicollinearity, meaning predictors are not highly correlated with each other ([[COGS 109 Lecture 05 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 05 Slides.pdf#page=22|S22]]). Panel D shows two strongly correlated predictors, which violates the last one. In panel A the residuals follow a curve rather than scattering around 0, which points to a failure of linearity, and in panel B their spread changes with the fitted value, which points to non-constant variance ([[COGS 109 Lecture 05 Slides.pdf#page=21|S21]]). Panel C shows two predictors with no visible relationship, so none of the listed assumptions is visibly broken. The poll slide itself marks no answer, and the lecture's slides do not explain how to read residual plots, so the readings of A and B are taken from the plots against the S21 list.
<!-- /poll -->

RSE can also go up when a variable is added, because the fall in RSS may be small relative to the increase in the number of predictors ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=98|ISLP p. 89]]).

## Extra material in the assigned reading

Extra points from ISLP.

- **Choosing predictors.** Variable selection decides which predictors are associated with the response ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=95|ISLP p. 86]]). Trying all subsets is infeasible, since there are 2 to the power of the number of predictors models ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=96|ISLP p. 87]]). Three classical approaches are forward, backward and mixed selection ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=96|ISLP p. 87]]).
- **Plot the data.** A residual pattern in Figure 3.5 suggests an interaction effect between TV and radio ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=98|ISLP p. 89]]).
- **Prediction uncertainty.** Prediction intervals are always wider than confidence intervals, because they include the irreducible error ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=99|ISLP p. 90]]).
- **Collinearity in code.** The lab computes variance inflation factors for each predictor ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=133|ISLP p. 124]]).

These are extras beyond the deck.

## Know for the exam

- [ ] Write the equation for a multiple linear regression (MLR) model in scalar and matrix form, and explain why it is better than fitting separate SLR models ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).
- [ ] Interpret the coefficients of an MLR model, and explain why it can differ from the SLR estimate for the same predictor ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).
- [ ] State the null and alternative hypotheses for the overall F-test and for individual coefficients, and use them to decide which predictors are related to the response ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).
- [ ] Identify whether a dataset satisfies or violates the assumptions of MLR ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).
- [ ] Evaluate an MLR model using residual standard error (RSE) and $R^2$ to judge how well the model fits ([[COGS 109 Lecture 05 Slides.pdf#page=3|S3]]).
- [ ] Explain why the F-stat is checked in addition to individual p-values ([[COGS 109 Lecture 05 Slides.pdf#page=17|S17]]).
- [ ] Interpret an RSE and an $R^2$ in words, and tell $R^2$ from the correlation $r$ **(instructor emphasis)** ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]). %%T 9:15%% %%T 10:04%%
- [ ] Interpret $\beta_j$ with "holding all other predictors fixed" **(instructor emphasis)** ([[COGS 109 Lecture 05 Slides.pdf#page=7|S7]]). %%T 18:58%%
- [ ] Explain why adjusted $R^2$ is preferred over $R^2$ when adding predictors ([[COGS 109 Lecture 05 Slides.pdf#page=23|S23]]).
