# COGS 109 Lecture 13: Cross-Validation

## What this lecture is about

Cross-validation is not a new model. It is a way of evaluating models and choosing the best one %%T 10:25%%. You can't use the test set to tune a model without spoiling it as an honest test, so you carve a validation set out of the training data and tune on that instead ([[COGS 109 Lecture 13 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 13 Slides.pdf#page=7|S7]]). Three versions of this idea (validation set approach, LOOCV, k-fold CV) trade off bias, variance and computing time, and k-fold with k = 5 or 10 is the usual compromise ([[COGS 109 Lecture 13 Slides.pdf#page=15|S15]]).

## Model evaluation versus model selection

> [!definition]
> **Model evaluation (assessment)** means judging a single model's performance on the test set with a metric. **Model selection (comparison)** means comparing different models to pick the best one ([[COGS 109 Lecture 13 Slides.pdf#page=4|S4]]).

- Evaluation metrics: RSE and (R)MSE, $R^2$ and adjusted $R^2$ for regression, and classification error, precision and recall for classification ([[COGS 109 Lecture 13 Slides.pdf#page=4|S4]]).
- A typical selection problem is choosing the right level of flexibility, for example the number of parameters ([[COGS 109 Lecture 13 Slides.pdf#page=4|S4]]). More parameters or more predictors means a more flexible model %%T 13:11%%.
- The goal is the "sweet spot" between underfitting and overfitting, where test MSE is lowest ([[COGS 109 Lecture 13 Slides.pdf#page=4|S4]]).

## Resampling

Resampling means fitting the same model several times on different subsets of the original dataset ([[COGS 109 Lecture 13 Slides.pdf#page=5|S5]]). There are two methods:

1. **Cross-validation** resamples the data to estimate a model's test error (today).
2. **Bootstrapping** resamples the data to estimate uncertainty around parameters, such as standard errors and 95% CIs (Friday) ([[COGS 109 Lecture 13 Slides.pdf#page=5|S5]]).

Both serve model evaluation and model selection ([[COGS 109 Lecture 13 Slides.pdf#page=5|S5]]).

## Why you need a validation set

Training set to fit, test set to check generalization: that is all we have used so far ([[COGS 109 Lecture 13 Slides.pdf#page=6|S6]]). The trouble starts when you use the test set to fine-tune or choose a model, for example by comparing models with different numbers of parameters. Then it is no longer a true test set, because a test set must give an unbiased evaluation of a final model's fit ([[COGS 109 Lecture 13 Slides.pdf#page=6|S6]]).

An (admittedly imperfect) analogy: clicker questions and practice questions are the training data, a "quiz" is the held-out test, and the real exam is truly unseen data. If you study the questions you missed on the quiz, you are studying the test, and your score no longer tells you how you will do on the exam ([[COGS 109 Lecture 13 Slides.pdf#page=6|S6]]) %%T 17:52%%.

**The fix** is a three-way split ([[COGS 109 Lecture 13 Slides.pdf#page=7|S7]]):

| Set | Share of dataset | Job | Analogy |
| --- | --- | --- | --- |
| Training | 60-80% | fit the model | practice questions |
| Validation | ~10-20% | estimate test error, fine-tune the model | "quiz" |
| Test | ~10-20% | final, honest evaluation | "exam" |

Workflow ([[COGS 109 Lecture 13 Slides.pdf#page=8|S8]]):

```mermaid
flowchart LR
  A[Train model on Training Set] --> B[Evaluate on Validation Set]
  B --> C[Tweak model according to Validation results]
  C --> A
  B --> D[Pick model that does best on Validation Set]
  D --> E[Confirm results on Test Set]
```

Tweaking can mean adding or removing predictors, squaring predictors, or log-transforming predictors or the outcome %%T 20:42%%. The test set is touched once, at the very end, and it is set aside first (split train/test, then split the training set again) %%T 34:48%% ([[COGS 109 Lecture 13 Slides.pdf#page=8|S8]]).

## Validation set approach

Steps ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]]):

1. Split data into train and test sets (e.g., 80/20%).
2. Randomly split the train set again in half into a "mini" train set and a validation set (50/50%). ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]])
3. Fit the model on the train half and predict responses for the validation half. ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]])
4. Compute the validation set error (e.g., MSE or classification error). It provides an estimate of what the test error would be. ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]])
5. Repeat steps 2-4 for many random splits, or for many models of varying flexibility, to compare validation set error. ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]])

> [!example] Worked example
> Compare three models of increasing flexibility: sales $= \beta_0 + \beta_1 \times$ TV; then adding $\beta_2 \times$ radio; then adding $\beta_3 \times$ newspaper. Fit each on the mini train set, compute each one's validation set error, pick the lowest, then refit and predict once on the test set ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]]) %%T 23:37%%. Homework 5 has you do something similar %%T 23:24%%.

**Two drawbacks** ([[COGS 109 Lecture 13 Slides.pdf#page=10|S10]]):

1. The error can be highly variable depending on how the data is split. Repeating the random 50/50 split gives a different validation MSE curve every time. ([[COGS 109 Lecture 13 Slides.pdf#page=10|S10]])
2. Only 50% of the train observations fit the model (even fewer observations than before), so the validation error tends to overestimate the true test error. ([[COGS 109 Lecture 13 Slides.pdf#page=10|S10]])

With less data to train on, each fit is more variable %%T 25:53%%. The remedy is to train on more and validate on less, which is what the next two methods do %%T 26:25%%.

## Leave-one-out cross-validation (LOOCV)

Say it "look-v" ([[COGS 109 Lecture 13 Slides.pdf#page=11|S11]]).

1. Split the train set into a train set of $n-1$ observations and a validation set of 1 observation. ([[COGS 109 Lecture 13 Slides.pdf#page=11|S11]])
2. Fit the model on the $n-1$ observations and predict the outcome of the single held-out observation. ([[COGS 109 Lecture 13 Slides.pdf#page=11|S11]])
3. Compute the CV error of that single prediction.
4. Repeat, each time holding a different observation out.

$$\text{CV error} = \frac{1}{n}\sum_{i=1}^{n} \text{Err}_i$$
with $\text{Err}_i = (y_i - \hat{y}_i)^2$ for regression and $\text{Err}_i = I(y_i \neq \hat{y}_i)$ for classification ([[COGS 109 Lecture 13 Slides.pdf#page=11|S11]]). Here $n$ is the number of observations in the train set, $i$ indexes the held-out observation, $y_i$ is its actual outcome, $\hat{y}_i$ is the model's prediction for it, and $I(\cdot)$ is left undefined. $\text{Err}_i$ is defined only for these two cases.

> [!example] Worked example
> To predict exam scores for a class, fit the model on everyone except one student, predict that student's score, and record the error (say the prediction is 90 and the actual score is 95, so the error is 5 before squaring). Do this for every student, so $n$ different models get fit, and average the errors ([[COGS 109 Lecture 13 Slides.pdf#page=11|S11]]) %%T 30:31%%.

**Advantages** ([[COGS 109 Lecture 13 Slides.pdf#page=12|S12]]):
- It always gives the same CV error within a dataset, since there are no random splits (unlike the validation set approach). ([[COGS 109 Lecture 13 Slides.pdf#page=12|S12]])
- Less bias: the model is fit on almost all the training data instead of half, so it does not overestimate test error. ([[COGS 109 Lecture 13 Slides.pdf#page=12|S12]])

**Drawback**: in most cases it is computationally expensive, because the model must be fit $n$ times ([[COGS 109 Lecture 13 Slides.pdf#page=12|S12]]). With a huge dataset it may be infeasible %%T 33:45%%.

One exception: for least squares linear or polynomial regression, a shortcut formula makes LOOCV cost the same as a single fit, but it does not hold in general ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=213&selection=88,12,89,21|ISLP p. 205]] %%q: an amazing shortcut makes the cost of LOOCV the same as that of a single model fit%%).

## k-fold cross-validation

The alternative to LOOCV ([[COGS 109 Lecture 13 Slides.pdf#page=13|S13]]):

1. Split the train set into $k$ groups (folds) of equal size ($n/k$). ([[COGS 109 Lecture 13 Slides.pdf#page=13|S13]])
2. Treat one fold as the validation set.
3. Fit the model on the other folds and predict on the validation fold. ([[COGS 109 Lecture 13 Slides.pdf#page=13|S13]])
4. Compute the CV error.
5. Repeat, using the next fold as the validation set.

$$\text{CV error} = \frac{1}{k}\sum_{i=1}^{k} \text{Err}_i$$
Here $k$ is the number of folds and $\text{Err}_i$ is the error on fold $i$ ($\text{Err}_i$ is not defined separately for k-fold; the average error of the points in the validation fold is the natural reading) ([[COGS 109 Lecture 13 Slides.pdf#page=13|S13]]) %%T 38:02%%. $k = 5$ or $k = 10$ is typical ([[COGS 109 Lecture 13 Slides.pdf#page=13|S13]]). The test data stays set aside for the final evaluation.

LOOCV is just k-fold CV with one fold per training observation %%T 37:13%%. Choosing between them is not subjective, since it comes down to bias, variance and compute %%T 37:30%%.

**Advantages over LOOCV** ([[COGS 109 Lecture 13 Slides.pdf#page=14|S14]]):
- Computationally cheaper: the model is fit $k$ times instead of $n$. ([[COGS 109 Lecture 13 Slides.pdf#page=14|S14]])
- Still accurate estimates of test error, because it fits on the majority of the train set. ([[COGS 109 Lecture 13 Slides.pdf#page=14|S14]])
- Low within-sample variability. LOOCV gives the same MSE every time, while 10-fold CV varies a little with how the folds are drawn. ([[COGS 109 Lecture 13 Slides.pdf#page=14|S14]])

Both can assess any model ([[COGS 109 Lecture 13 Slides.pdf#page=14|S14]]).

## Comparing the three methods: bias and variance

> [!definition]
> **Bias** (accuracy) of the CV error: how close it is to the true test error. It depends on how much data you use to train ([[COGS 109 Lecture 13 Slides.pdf#page=15|S15]], [[COGS 109 Lecture 13 Slides.pdf#page=17|S17]]).
> **Within-sample variance**: variability of CV error across multiple runs on the same dataset, caused by differences in how you split ([[COGS 109 Lecture 13 Slides.pdf#page=16|S16]]).
> **Across-sample variance**: variability of CV error across different random samples of the population. If you repeated CV with a new sample, how much would the CV error fluctuate? ([[COGS 109 Lecture 13 Slides.pdf#page=16|S16]])

> [!warning] Common confusion
> "This method has high variance" means high **across-sample** variance ([[COGS 109 Lecture 13 Slides.pdf#page=16|S16]]) %%T 44:52%%. LOOCV has no within-sample variance but still has high across-sample variance ([[COGS 109 Lecture 13 Slides.pdf#page=17|S17]]). We care because we want a CV error that would not change much on a different sample %%T 45:07%%.

Orderings ([[COGS 109 Lecture 13 Slides.pdf#page=15|S15]]):
- Bias: LOOCV < k-fold CV < validation set.
- Across-sample variance: k-fold CV < LOOCV < validation set.

| Method | Training set size | Bias | Within-sample variance | Across-sample variance |
| --- | --- | --- | --- | --- |
| Validation set | $n/2$ ([[COGS 109 Lecture 13 Slides.pdf#page=17\|S17]]) | High (trained on half) | High (depends on the 50/50 split) | Highest |
| LOOCV | $n-1$ ([[COGS 109 Lecture 13 Slides.pdf#page=17\|S17]]) | Low (almost full train set) | None (same split every time) | High (CV errors highly correlated within a sample, so averaging barely reduces variance) |
| k-fold CV | $(k-1)/k \cdot n$ ([[COGS 109 Lecture 13 Slides.pdf#page=17\|S17]]) | Moderate (trained on $k-1$ folds) | Moderate (averaging across folds helps) | Moderate (errors less correlated) |

([[COGS 109 Lecture 13 Slides.pdf#page=17|S17]]). The validation set approach is the worst overall %%T 45:46%%, and k-fold, which is what most people use, is the sweet spot %%T 46:13%%. That is why you typically use $k = 5$ or $k = 10$: it balances bias and variance ([[COGS 109 Lecture 13 Slides.pdf#page=15|S15]]).

Why LOOCV's variance is high: it averages many models trained on almost identical data, so their outputs are highly correlated, and the mean of highly correlated quantities has higher variance ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=217&selection=75,29,77,20|ISLP p. 209]] %%q: the mean of many highly correlated quantities has higher variance than does the mean of many quantities that are not as highly correlated%%).

When might the validation set approach still make sense? With an enormous dataset and little compute, halving the data still leaves plenty to train on %%T 46:50%%.

## Using CV to estimate test error versus to select a model

On simulated data the true test MSE is known, so the plot compares it with the 10-fold and LOOCV estimates. The two CV curves are close to each other and not far from the true test MSE; in Dataset 1 the CV estimate is roughly 0.75 against a true minimum of about 1.1 %%T 48:06%% ([[COGS 109 Lecture 13 Slides.pdf#page=18|S18]]).

- Sometimes you care about the **accuracy** of the test error estimate (e.g., MSE). ([[COGS 109 Lecture 13 Slides.pdf#page=18|S18]])
- Sometimes you only care about finding the **optimal model flexibility** (the position of the minimum on the x-axis) ([[COGS 109 Lecture 13 Slides.pdf#page=18|S18]]).

CV serves both purposes %%T 48:52%%.

## After choosing the winner

Refit the winning model on the original training set (including the data that was used for validation), then predict once on the test set as your final prediction ([[COGS 109 Lecture 13 Slides.pdf#page=19|S19]]). Project Checkpoint 2 asks you to do cross-validation on your dataset %%T 49:35%%.

<!-- poll -->
> [!question] Practice: lecture poll (S20)
> You fit a regression model for your group project and report the MSE on the training set as evidence that the model performs well. Your TA suggests using cross-validation instead. Why is cross-validation preferred in this case? (A) Because cross-validation uses a different metric than MSE to assess model accuracy. (B) Because cross-validation always produces a smaller MSE than the training set. (C) Because cross-validation provides an estimate of how the MSE would behave on the test data. (D) Because MSE cannot be computed without cross-validation.

> [!note]- Answer
> (C). A validation-based error provides an estimate of what the test error would be ([[COGS 109 Lecture 13 Slides.pdf#page=9|S9]]), and cross-validation resamples the data to estimate test error ([[COGS 109 Lecture 13 Slides.pdf#page=5|S5]]). No answer is marked on the poll; this one follows from S9 and S5.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S21)
> Which method is most computationally expensive for large datasets? (A) Validation set approach (B) 5-fold CV (C) 10-fold CV (D) LOOCV

> [!note]- Answer
> (D). LOOCV must fit the model $n$ times, versus $k$ times for k-fold ([[COGS 109 Lecture 13 Slides.pdf#page=12|S12]], [[COGS 109 Lecture 13 Slides.pdf#page=14|S14]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S22)
> Which of these correctly defines bias and across-sample variance of the CV error: (A) Bias measures how much the CV error fluctuates across different training/test splits, while variance measures how accurate the CV error is (how close it is to true test error). (B) Bias measures how far the model's fitted parameters are from the population parameters, while variance measures how far the model predictions are from the training data. (C) Bias measures how accurate your CV error is (how close it is to the true test error), while variance measures how much the CV error would vary across different random samples.

> [!note]- Answer
> (C). Bias is how accurate the CV error is relative to the test error; across-sample variance is variability of CV error across different samples ([[COGS 109 Lecture 13 Slides.pdf#page=17|S17]], [[COGS 109 Lecture 13 Slides.pdf#page=16|S16]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> In which of the following scenarios could it actually make sense to use the validation set approach instead of k-fold or LOOCV? (A) You have only 100 observations. (B) You have 1 billion observations and limited compute resources. (C) You want the most precise possible estimate of test error, regardless of computation time. (D) You are comparing models with similar training speeds and want to minimize variance in the error estimate.

> [!note]- Answer
> (B). With a huge dataset, halving it still leaves plenty to train on, and the cheaper method saves compute %%T 46:50%%. The other options favor k-fold or LOOCV, which have lower bias ([[COGS 109 Lecture 13 Slides.pdf#page=15|S15]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> You use 10-fold CV to estimate classification error for models with different numbers of predictors. After plotting classification error vs. number of predictors and selecting the model with lowest CV error, what's the correct next step? (A) Report the CV error and call it a day. (B) Skip the test set since cross-validation estimates true error. (C) Average predictions from all 10 folds and report that as the final model's prediction. (D) Refit the selected model on the entire training set, then evaluate it by making predictions once using the test set.

> [!note]- Answer
> (D) ([[COGS 109 Lecture 13 Slides.pdf#page=19|S19]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> Compared to 10-fold cross-validation, LOOCV generally has: (A) Higher bias and lower variance in its estimate of test error. (B) Lower bias and lower variance in its estimate of test error. (C) Higher bias and higher variance in its estimate of test error. (D) Lower bias and higher variance in its estimate of test error.

> [!note]- Answer
> (D). LOOCV has lower bias than k-fold, but higher across-sample variance ([[COGS 109 Lecture 13 Slides.pdf#page=15|S15]]).
<!-- /poll -->

## Know for the exam

- [ ] Distinguish model assessment from model selection ([[COGS 109 Lecture 13 Slides.pdf#page=3|S3]]).
- [ ] Describe the roles of the training, validation, and test sets ([[COGS 109 Lecture 13 Slides.pdf#page=3|S3]]).
- [ ] Calculate the CV error for the validation set approach, LOOCV, and k-fold CV ([[COGS 109 Lecture 13 Slides.pdf#page=3|S3]]).
- [ ] Compare the three CV methods in terms of bias, variance, and computational cost ([[COGS 109 Lecture 13 Slides.pdf#page=3|S3]]).
- [ ] Apply the full CV workflow: select a model with CV, refit it on the entire training set, then evaluate it once on the test set ([[COGS 109 Lecture 13 Slides.pdf#page=3|S3]]).
- [ ] The learning goals say exactly what you will be tested on ([[COGS 109 Lecture 13 Slides.pdf#page=3|S3]]).
- [ ] **(exam scope)** Exams are not exactly cumulative, but some questions refer to models from earlier in the course and ask you to choose the right model for a scenario %%T 2:11%%. For each scenario, first ask what is being predicted and how many outcomes there are, then what the predictors are %%T 3:52%%.
- [ ] **(instructor emphasis)** Expect model-choice questions on the exam, with more answer choices as the course adds model types %%T 10:07%%.
