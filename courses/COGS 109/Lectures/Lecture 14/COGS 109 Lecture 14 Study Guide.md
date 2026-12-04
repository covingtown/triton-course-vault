# COGS 109 Lecture 14: Bootstrap methods

## What this lecture is about

Cross-validation estimates a model's test error. The bootstrap is a second resampling method with a different main job: it estimates the uncertainty (standard errors and 95% confidence intervals) around a statistic or a model parameter ([[COGS 109 Lecture 14 Slides.pdf#page=7|S7]]). You will see how to build a bootstrap sample, how to turn many of them into a standard error, why that is useful when the usual formulas rest on shaky assumptions, and how the leftover "out-of-bag" data give a test-error estimate that beats cross-validation only when the dataset is small ([[COGS 109 Lecture 14 Slides.pdf#page=14|S14]], [[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]).

<!-- poll -->
> [!question] Practice: lecture poll (S2)
> You fit a regression model for your group project and report the MSE on the training set as evidence that the model performs well. Your TA suggests using cross-validation instead. Why is cross-validation preferred in this case? (A) Because cross-validation uses a different metric than MSE to assess model accuracy. (B) Because cross-validation always produces a smaller MSE than the training set. (C) Because cross-validation provides an estimate of how the MSE would behave on the test data. (D) Because MSE cannot be computed without cross-validation.

> [!note]- Answer
> (C). Cross-validation resamples the data to estimate the model's test error ([[COGS 109 Lecture 14 Slides.pdf#page=7|S7]]). It uses the same metric, MSE, but computed on a validation set instead of the test set, so (A) is a common misconception. %%T 5:34%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S3)
> Which method is most computationally expensive for large datasets? (A) Validation set approach (B) 5-fold CV (C) 10-fold CV (D) LOOCV

> [!note]- Answer
> (D). LOOCV fits the model once for every data point, leaving that point out each time, so it takes the most computation. %%T 6:55%% Cross-validation itself is not retaught here, and the poll slide marks no answer ([[COGS 109 Lecture 14 Slides.pdf#page=3|S3]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S4)
> Compared to 10-fold cross-validation, LOOCV generally has: (A) Higher bias and lower across-sample variance in its estimate of test error. (B) Lower bias and lower across-sample variance in its estimate of test error. (C) Higher bias and higher across-sample variance in its estimate of test error. (D) Lower bias and higher across-sample variance in its estimate of test error.

> [!note]- Answer
> (D). LOOCV fits each model on all but one data point, the most data of any CV method, so it has the lowest bias; but it depends heavily on the particular sample, so its estimates vary more across samples. %%T 9:04%% Not taught on this lecture's slides; the poll slide marks no answer ([[COGS 109 Lecture 14 Slides.pdf#page=4|S4]]).
<!-- /poll -->

## Resampling: two methods, two jobs

Resampling means fitting the same model several times on different subsets (samples) of the original dataset ([[COGS 109 Lecture 14 Slides.pdf#page=7|S7]]). Two methods do it, and each answers a different question:

| Method | What it resamples the data for |
| --- | --- |
| Cross-validation | Estimating the model's **test error** ([[COGS 109 Lecture 14 Slides.pdf#page=7\|S7]]) |
| Bootstrapping | Estimating the **uncertainty around parameters**, such as standard errors and 95% CIs ([[COGS 109 Lecture 14 Slides.pdf#page=7\|S7]]) |

Both support model evaluation (judging performance) and model selection (choosing the best model) ([[COGS 109 Lecture 14 Slides.pdf#page=7|S7]]). %%T 10:59%%

The name comes from the saying "pull yourself up by the bootstraps": get yourself into or out of a situation using the resources you already have. In statistics it means using the data you already have to make an estimate about the population ([[COGS 109 Lecture 14 Slides.pdf#page=8|S8]]). You cannot go out and collect more data, so you reuse what is in hand. %%T 12:29%%

## Why uncertainty needs an estimate

Descriptive statistics describe the sample (mean, median, standard deviation). Inferential statistics use the sample to make estimates about the population ([[COGS 109 Lecture 14 Slides.pdf#page=9|S9]]). A fitted regression line is an inference about the population, and it would come out slightly different for every sample you drew. %%T 13:25%%

> [!definition]
> The **standard error (SE)** of a parameter such as $\beta_1$ quantifies how much that estimate would vary across repeated samples from the same population. A **confidence interval (CI)** uses the SE to give a range of plausible values for the true parameter ([[COGS 109 Lecture 14 Slides.pdf#page=9|S9]]).

The 95% CI for $\beta_1$ is ([[COGS 109 Lecture 14 Slides.pdf#page=9|S9]]):

$$\hat{\beta}_1 \pm 1.96 \times SE(\beta_1)$$ ([[COGS 109 Lecture 14 Slides.pdf#page=9|S9]])

Here $\hat{\beta}_1$ is the estimated coefficient and $SE(\beta_1)$ is its standard error; the interval is written as $\beta_1 \in [\hat{\beta}_1 \pm 1.96 \times SE(\beta_1)]$ ([[COGS 109 Lecture 14 Slides.pdf#page=9|S9]]).

Bootstrapping can estimate this kind of uncertainty for any population statistic or parameter estimate: the mean height of a population and the slope $\beta_1$ are both examples ([[COGS 109 Lecture 14 Slides.pdf#page=9|S9]], [[COGS 109 Lecture 14 Slides.pdf#page=12|S12]]). %%T 14:36%%

## What a bootstrap sample is

Sampling with replacement means you draw an observation, record it, and put it back before the next draw. In the in-class candy demo, each candy was drawn from the bag and put back before the next draw, and the same candy (M&Ms) came up twice ([[COGS 109 Lecture 14 Slides.pdf#page=10|S10]]). %%T 17:02%%

> [!example] Worked example
> The original data have five items: KitKat, Chewy bar, M&Ms, Reese's, Snickers. Bootstrap sample 1 is Chewy, KitKat, Reese's, Chewy, Chewy. It contains the Chewy bar three times and has no M&Ms or Snickers. Bootstrap sample 2 is Snickers, Reese's, Chewy, Reese's, M&Ms, with Reese's twice ([[COGS 109 Lecture 14 Slides.pdf#page=11|S11]]). Each sample has the same size as the original data (five draws for five items). %%T 17:50%%

Two rules to keep straight:

- Each bootstrap sample has size $n$, the size of your original dataset. A dataset of 5 observations means 5 draws with replacement per bootstrap sample ([[COGS 109 Lecture 14 Slides.pdf#page=12|S12]]). %%T 29:34%%
- How many bootstrap samples you make is a separate choice. It is not tied to $n$: even for a huge dataset, a couple hundred bootstrap samples is typical ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]). %%T 32:15%%

> [!warning] Common confusion
> A bootstrap sample is not a reshuffled copy of the data (a permutation, where every item appears exactly once). Because you put each draw back, some items repeat and others never appear. %%T 28:14%%

## Bootstrapping to estimate a standard error

The procedure for the SE of a coefficient $\beta_1$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]):

1. Draw a bootstrap sample of size $n$ with replacement from your dataset of size $n$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).
2. Fit your model to the bootstrap sample to get $\hat{\beta}_1$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).
3. Repeat steps 1-2 200-300 times to get 200-300 estimates of $\hat{\beta}_1$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).
4. Average all those $\hat{\beta}_1$ values to get a bootstrapped estimate ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).
5. Compute the standard deviation of those 200-300 estimates. That is the standard error (SE) of $\hat{\beta}_1$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).

The averaging in step 4 is

$$\bar{\beta}_1^{*} = \frac{1}{B}\sum_{b=1}^{B} \hat{\beta}_1^{*b}$$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]])

Here $\hat{\beta}_1^{*b}$ is the estimate from the $b$-th bootstrap sample and $\bar{\beta}_1^{*}$ is the bootstrapped estimate, their average. $B$ is not defined in lecture ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).

There is no fixed magic number of repetitions. A couple hundred is usually enough ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]). If you doubt it, do more: the estimates probably won't change much from 300 repeats to 500. %%T 31:45%%

The same recipe works for any statistic: draw bootstrap samples, compute the statistic (the mean, $\beta_1$) on each, and use the spread of those values as your SE and 95% CI ([[COGS 109 Lecture 14 Slides.pdf#page=12|S12]]). Each bootstrap estimate is a stand-in for what you would get if you could draw a fresh sample from the population ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=221&selection=284,12,284,71|ISLP p. 213]] %%q: we instead obtain distinct data sets by repeatedly sampling%%). Averaging over many bootstrap samples averages out the noise of any single one. %%T 31:29%%

> [!warning] Common confusion
> Bootstrapping does not shrink a wide interval. A wide CI can mean the uncertainty about the parameter really is high, and bootstrapping would report the same. %%T 22:14%%

## Why use it when software already reports SEs and CIs

The usual SE, and therefore the 95% CI, is computed under several assumptions, for example normality of residuals. For complex, non-linear models, or data with non-normal residuals, the SE may be hard to estimate accurately. Bootstrapping is a general method that makes very few assumptions and works for any model ([[COGS 109 Lecture 14 Slides.pdf#page=14|S14]]). %%T 22:26%%

For simple linear regression, which satisfies the assumptions, the bootstrap SE should match the software's SE, so you probably do not need the bootstrap there. %%T 31:05%%

Real data show what happens when assumptions fail. Predicting mpg from horsepower in the Auto data, the formula-based SEs are 0.717 (intercept) and 0.006 (slope), while the bootstrap gives 0.85 and 0.0074 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=231&selection=124,19,124,70|ISLP p. 223]] %%q: are 0.717 for the intercept and 0.006 for the slope%%). The difference does not signal a problem with the bootstrap. The standard formulas rely on assumptions, and the relationship in the data is non-linear, which inflates the noise estimate; the bootstrap does not rely on those assumptions and is likely more accurate ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=231&selection=161,2,161,71|ISLP p. 223]] %%q: The bootstrap approach does not rely on any of these assumptions, and%%).

Why care about uncertainty at all? A point estimate may be all you need, but if you are saving for retirement you want the plausible upper and lower bounds, not just one number. %%T 23:21%%

## Bootstrapping to estimate test error

The bootstrap can also estimate test error, in the same spirit as cross-validation ([[COGS 109 Lecture 14 Slides.pdf#page=16|S16]]). The new ingredient is the **out-of-bag (OOB) sample**: the observations that were not drawn into the bootstrap sample.

1. Draw a bootstrap sample of size $n$ with replacement from your dataset of size $n$ ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).
2. Train your model on the bootstrap sample ([[COGS 109 Lecture 14 Slides.pdf#page=16|S16]]).
3. Test it on the OOB observations ([[COGS 109 Lecture 14 Slides.pdf#page=16|S16]]).
4. Compute the OOB error (MSE or classification error) ([[COGS 109 Lecture 14 Slides.pdf#page=16|S16]]).
5. Repeat steps 1-4 200-300 times and average across the OOB errors. This average approximates the expected test error ([[COGS 109 Lecture 14 Slides.pdf#page=16|S16]]).

> [!example] Worked example
> In the candy dataset, a bootstrap sample of Chewy, KitKat, Reese's, Chewy, Chewy leaves M&Ms and Snickers out of the bag. Those two items form the OOB sample, and the model is tested on them ([[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]). %%T 34:17%%

Sampling with replacement is what makes this work: by chance some data points are never drawn, and those left-out points are your OOB sample. %%T 38:16%%

## Bootstrap or cross-validation for test error?

Use bootstrap over cross-validation to estimate test error only for small samples, fewer than 10 observations per predictor ([[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]). Roughly, anything under about 100 data points counts as small. %%T 35:53%%

The reason is that with small $n$, $k$-fold cross-validation leaves too few points in each validation fold, which makes the CV error highly variable. With $n = 100$, 10-fold CV gives folds of size 10 and 5-fold CV gives folds of size 20 ([[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]). Estimating test error from 10 or 20 points is a thin basis. The bootstrap gives more stable, though slightly biased, estimates ([[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]). %%T 37:32%%

| Your goal | Use |
| --- | --- |
| A good estimate of test error (large enough $n$) | Cross-validation ([[COGS 109 Lecture 14 Slides.pdf#page=18\|S18]]) |
| Uncertainty of a statistic or parameter (SEs, 95% CIs) | Bootstrap ([[COGS 109 Lecture 14 Slides.pdf#page=18\|S18]]) |
| Test error with a small-$n$ dataset | Bootstrap (OOB error) instead of CV ([[COGS 109 Lecture 14 Slides.pdf#page=18\|S18]]) |

## Where bootstrap goes next

Bagging creates bootstrap samples of the data to train independent models in parallel ([[COGS 109 Lecture 14 Slides.pdf#page=13|S13]]). Bootstrapping is the foundation of bagging, which returns with decision trees and tree methods in two weeks. %%T 19:55%%

<!-- poll -->
> [!question] Practice: lecture poll (S19)
> In which of these situations is it appropriate to use bootstrap? (A) You have a large dataset (n=10k) and want to estimate a model's test error (B) You have a small (n=40) dataset with many predictors and want to estimate a model's test error (C) You fit a model with non-normal residuals and want 95% confidence intervals for its parameters (D) A and C (E) B and C

> [!note]- Answer
> (E). Bootstrap is preferred over CV for test error only for small samples, fewer than 10 observations per predictor ([[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]), so B fits and A does not. For parameter uncertainty, such as when residuals are non-normal and the usual SEs rest on assumptions that fail, bootstrap applies ([[COGS 109 Lecture 14 Slides.pdf#page=14|S14]], [[COGS 109 Lecture 14 Slides.pdf#page=18|S18]]). %%T 40:09%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S20)
> If your training dataset is n = 1000, how many observations are used to train / validate if you are using 5-fold CV? (A) 999 for training / 1 for validation (B) 800 for training / 200 for validation (C) 500 for training / 200 for validation (D) 200 for training / 800 for validation

> [!note]- Answer
> (B). With 5 folds, each fold is $1000/5 = 200$ observations; one fold validates and the other four (800) train ([[COGS 109 Lecture 14 Slides.pdf#page=20|S20]]). %%T 41:24%%
<!-- /poll -->

## Know for the exam

- [ ] Describe the bootstrap procedure (resampling $n$ observations with replacement) and why it works ([[COGS 109 Lecture 14 Slides.pdf#page=6|S6]]).
- [ ] Estimate the standard error and 95% CI of a statistic or model parameter using bootstrap samples ([[COGS 109 Lecture 14 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 14 Slides.pdf#page=15|S15]]).
- [ ] Explain when bootstrapping is preferable to standard SE and CI formulas, for example non-linear models and non-normal data ([[COGS 109 Lecture 14 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 14 Slides.pdf#page=14|S14]]).
- [ ] Calculate out-of-bag (OOB) error to estimate test error, and decide when to use bootstrap versus cross-validation ([[COGS 109 Lecture 14 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 14 Slides.pdf#page=16|S16]], [[COGS 109 Lecture 14 Slides.pdf#page=17|S17]], [[COGS 109 Lecture 14 Slides.pdf#page=18|S18]]).
- [ ] State the difference in purpose: cross-validation estimates test error, bootstrapping estimates uncertainty around parameters ([[COGS 109 Lecture 14 Slides.pdf#page=7|S7]]).
- [ ] Say what is in a bootstrap sample (size $n$, drawn with replacement, repeats possible) and what is in the OOB sample ([[COGS 109 Lecture 14 Slides.pdf#page=15|S15]], [[COGS 109 Lecture 14 Slides.pdf#page=17|S17]]).
