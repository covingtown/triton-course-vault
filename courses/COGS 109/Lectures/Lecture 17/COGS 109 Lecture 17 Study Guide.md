# COGS 109 Lecture 17: Predictive modeling workflow

## What this lecture is about

Predictive modeling strings the whole course into one six-step workflow: define the problem, explore the data, choose candidate models, select among them, evaluate once, and interpret ([[COGS 109 Lecture 17 Slides.pdf#page=9|S9]]). A single scenario carries it from start to finish: predicting daily San Diego beach visitors from the forecast and the calendar ([[COGS 109 Lecture 17 Slides.pdf#page=10|S10]]). Learn the workflow as a checklist you can run on a fresh scenario: at each step, ask the key question and reach for the matching tool. Treat it as Exam 2 review: it integrates the course so far, drawing on Lectures 7, 13, 15 and 16 ([[COGS 109 Lecture 17 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 17 Slides.pdf#page=22|S22]], [[COGS 109 Lecture 17 Slides.pdf#page=23|S23]], [[COGS 109 Lecture 17 Slides.pdf#page=26|S26]]). %%T 11:53%%

## Exam 2 logistics

- Exam 2 is on Monday, November 9th, 9-9:50am. It has 18 multiple-choice questions and 2 free-response questions, exactly twice the quiz ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]).
- The multiple-choice answers go on a bubble sheet that is provided. Bring a pen or pencil ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]). An eraser is a good idea too. %%T 3:28%%
- Phones and notes are not allowed ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]).
- A handwritten cheatsheet submitted on Gradescope earns +1 course point. The hard deadline is 9am on exam day ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]).
- If you used the overflow room (CSB 003) for the last exam, go there again ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]). It is the same for exam three. %%T 3:54%%
- If you are sick or have an emergency on exam day, tell Prof. Lai as soon as possible ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]). If you are very late, email, and you can take the exam later so you get the full time. %%T 4:32%% %%T 4:39%%
- Study in this priority order: do the practice exam; attend the TA/PLA review session in section; use the compiled deck of Webclicker questions from Weeks 4-6; look over the Learning Objectives for Weeks 4-6; review HW 4-6 and Quiz 4-6; go to office hours ([[COGS 109 Lecture 17 Slides.pdf#page=3|S3]]).

> [!warning] Common confusion
> Do the practice exam as a real exam instead of reading the answer key first. Seeing the answer makes it look obviously right (confirmation bias). Test-taking is largely telling the correct answer apart from an almost-correct distractor, and only practice exposes your subtle misunderstandings ([[COGS 109 Lecture 17 Slides.pdf#page=3|S3]]). %%T 5:38%% %%T 5:47%% %%T 6:01%%

## The six-step workflow

| Step | Key question | Tools from class |
| --- | --- | --- |
| 1. Define | What is Y? Prediction or inference? | Regression vs. classification; supervised vs. unsupervised |
| 2. Explore | Do the assumptions hold? | Residual plots, log/polynomial transforms, VIF, class balance |
| 3. Choose | Which models fit Y, the goal, and n vs. p? | Linear, logistic, multinomial, neural nets, subset selection, ridge/lasso |
| 4. Select | Which model and settings generalize best? | Train/test split, k-fold CV, Cp/AIC/BIC/adj. R², λ by CV, thresholds |
| 5. Evaluate | How well will it do on new data? | Refit, test once; RMSE/R² or recall/precision/AUC vs. a naive baseline |
| 6. Interpret | What did we learn, and how sure are we? | Coefficients, odds ratios, log interpretations, CIs, bootstrap SEs |

All of this is from [[COGS 109 Lecture 17 Slides.pdf#page=9|S9]]. The rest of the guide walks the beach example through each row.

```mermaid
flowchart LR
  A[1 Define] --> B[2 Explore] --> C[3 Choose] --> D[4 Select] --> E[5 Evaluate once] --> F[6 Interpret]
```

## The scenario

San Diego lifeguards want to predict the number of beach visitors, and the question is whether tomorrow's visitors can be predicted from the forecast and the calendar. The outcome is daily beach visitors (median 626, max 8,066). The data are n = 730 days (2 years) and p = 16 predictors in three groups ([[COGS 109 Lecture 17 Slides.pdf#page=10|S10]]):

| Weather | Ocean | Calendar and other |
| --- | --- | --- |
| temp_air (°F), uv (index), cloud (%), rain (0/1), wind (mph) | temp_water (°F), wave (ft), red_tide (0/1), lowtide_noon (0/1) | weekend (0/1), holiday, school_break (0/1), surf_contest (0/1), parking_fee (dollars), gas_price (dollars), pollen (count) |

## Step 1: Define the problem

Ask what Y is and whether the goal is prediction or inference ([[COGS 109 Lecture 17 Slides.pdf#page=9|S9]]). Here the captain wants a number for tomorrow, so Y (visitors) is quantitative and the task is regression, and the goal is accurate prediction ([[COGS 109 Lecture 17 Slides.pdf#page=11|S11]]). %%T 16:34%% It would be inference only if the goal were to learn how each factor relates to the outcome. %%T 16:51%% It is not unsupervised, because every day has a recorded visitor count to learn from ([[COGS 109 Lecture 17 Slides.pdf#page=10|S10]]).

## Step 2: Explore the data

After defining the problem, fit a model with all the predictors, if you can, and check its assumptions first. %%T 17:08%%

### Residual plots: Model A

Model A is multiple linear regression of visitors on all 16 predictors ([[COGS 109 Lecture 17 Slides.pdf#page=12|S12]]). Two assumptions fail:

- **Linearity.** Visitors against temperature already curves upward, even with one predictor, and the residuals against fitted values show a curve ([[COGS 109 Lecture 17 Slides.pdf#page=13|S13]]). %%T 18:22%%
- **Constant variance (homoscedasticity).** The residuals fan out at the high-fitted end, so their variance is not constant. %%T 18:38%%

The fix is to transform the outcome: Model B regresses log(visitors) on the same 16 predictors, and its residuals form an even band around zero ([[COGS 109 Lecture 17 Slides.pdf#page=13|S13]]). %%T 18:51%%

### Multicollinearity

- temp_air, temp_water and uv are all correlated, with r = 0.87-0.93 ([[COGS 109 Lecture 17 Slides.pdf#page=14|S14]]). That makes sense, because hot days mean warm water and more UV. %%T 20:35%%
- VIF: temp_water 12.8, uv 8.5, temp_air 6.0. All are above 5, which is cause for concern ([[COGS 109 Lecture 17 Slides.pdf#page=14|S14]]). %%T 21:00%%
- gas_price is also correlated with the weather variables (r ≈ 0.7-0.8) ([[COGS 109 Lecture 17 Slides.pdf#page=14|S14]]).

> [!warning] Common confusion
> A correlation between gas_price and the weather variables does not mean gas prices cause beach trips. Correlation is not causation ([[COGS 109 Lecture 17 Slides.pdf#page=14|S14]]). %%T 21:20%%

Correlated predictors motivate subset selection or regularization ([[COGS 109 Lecture 17 Slides.pdf#page=14|S14]]).

## Step 3: Choose candidate models

Start from the type of Y. Log(visitors) is still quantitative even though it was transformed, so logistic and multinomial regression are out, because they are classification models ([[COGS 109 Lecture 17 Slides.pdf#page=16|S16]]). %%T 26:37%% %%T 26:44%% That leaves three candidates, ordered from least to most flexible:

| Model | Flexibility | Interpretability | Reason to consider it |
| --- | --- | --- | --- |
| Linear regression (all 16 or a subset) | Low | High | Coefficients answer "how much does rain cost?"; subset selection drops noise predictors |
| Ridge regression | Low | Mid | Built for correlated predictors |
| Regression neural network | High | Low | Captures non-linear interactions, but has many weights to learn from only a few hundred days |

Source: [[COGS 109 Lecture 17 Slides.pdf#page=16|S16]].

Ridge ranks "mid" on interpretability because constraining the coefficients blurs how much each variable contributes. %%T 27:59%% Correlated predictors make coefficient estimates unstable, and ridge stabilizes them, so it is the best choice if you want to keep all the correlated predictors. %%T 25:39%% %%T 26:21%% The neural net is plausible if you suspect complex interactions, but it is a weak choice here with many weights to learn from only a few hundred days ([[COGS 109 Lecture 17 Slides.pdf#page=16|S16]]). %%T 28:26%% %%T 28:43%%

> [!warning] Common confusion
> Despite its name, logistic regression does not predict quantitative outcomes. It predicts categories ([[COGS 109 Lecture 17 Slides.pdf#page=16|S16]]). %%T 26:54%%

Step 3 asks which models are possible given Y, the goal, and n versus p ([[COGS 109 Lecture 17 Slides.pdf#page=9|S9]]). It does not ask which is best, which depends on much more context. %%T 29:01%%

<!-- poll -->
> [!question] Practice: lecture poll (S11)
> The lifeguard captain wants a number for tomorrow: how many visitors to staff for. What kind of problem is this? (A) Classification, focused on inference (B) Regression, focused on prediction (C) Regression, focused on inference (D) Unsupervised learning, because nobody labels the days

> [!note]- Answer
> (B). Visitors is a quantitative outcome, so it is regression, and the goal is accurately predicting how many visitors come ([[COGS 109 Lecture 17 Slides.pdf#page=10|S10]], [[COGS 109 Lecture 17 Slides.pdf#page=9|S9]]). %%T 16:34%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S15)
> Y = log(visitors), n = 730 days, p = 16 correlated predictors. Which are reasonable model candidates? Select all that apply. (A) Multiple linear regression (B) Multiple logistic regression (C) Ridge regression (D) Regression neural network (E) Multinomial logistic regression

> [!note]- Answer
> (A), (C) and (D). Y is quantitative, so logistic and multinomial regression (B, E) are out ([[COGS 109 Lecture 17 Slides.pdf#page=16|S16]]). %%T 24:29%%
<!-- /poll -->

## Step 4: Split and select

### The data split

Put the test set away ([[COGS 109 Lecture 17 Slides.pdf#page=17|S17]]):

- All 730 days are split into a training set of 584 days (80%) and a test set of 146 days (20%) ([[COGS 109 Lecture 17 Slides.pdf#page=17|S17]]). The 80/20 split is not a hard rule. %%T 29:44%%
- Within the training set, use 10-fold cross-validation ([[COGS 109 Lecture 17 Slides.pdf#page=17|S17]]).
- Every candidate is fit and compared using the training set. The test set is used only at the very end, in Step 5 ([[COGS 109 Lecture 17 Slides.pdf#page=17|S17]]).

In 10-fold CV ([[COGS 109 Lecture 17 Slides.pdf#page=17|S17]]), each fold takes a turn as the validation set while the other nine folds fit the model. The CV error is the average of the error over the ten validation sets. %%T 31:07%% For regression the error is the mean squared error, and for classification it is the error rate. %%T 31:29%% For classification the error metric can instead be one that suits the question, such as false negative rate, false positive rate, precision or recall. %%T 35:19%%

### Bias and variance of the CV methods

Compared to 10-fold CV ([[COGS 109 Lecture 17 Slides.pdf#page=18|S18]]):

| Method | Bias | Across-sample variance |
| --- | --- | --- |
| LOOCV | Lower | Higher |
| Validation set approach | Higher | Higher |

Why:

- The bias of a CV method depends on how much data it trains on. 10-fold CV trains on nine of its ten folds ([[COGS 109 Lecture 17 Slides.pdf#page=17|S17]]). %%T 36:07%%
- LOOCV trains on all but one point, so it trains on much more data and has low bias. But every fit uses almost exactly the same data, so on a new sample the estimate can change a lot: higher across-sample variance. %%T 36:35%%
- The validation set approach trains on even less data (a single split of the training set into a training half and a validation half), and that split is very variable, so its estimates are variable within and across samples. %%T 37:45%%
- In practice the validation set approach is never used; k-fold is the standard. Knowing why it has higher bias and higher variance is the point. %%T 38:37%% %%T 38:43%%

### Candidate 1: forward selection

n = 584 is much larger than p = 16, so forward or backward selection both work. Best subset would fit 2^16 = 65,536 models, which is too expensive, so forward selection is used ([[COGS 109 Lecture 17 Slides.pdf#page=20|S20]]).

Forward selection gives the best model of each size k = 1, ..., 16, and a metric then picks k ([[COGS 109 Lecture 17 Slides.pdf#page=19|S19]]):

- Mallows' Cp (lower is better) picks k = 11.
- BIC (lower is better) picks k = 9.
- Adjusted R² (higher is better) picks k = 13.

All three are on [[COGS 109 Lecture 17 Slides.pdf#page=20|S20]]. Different metrics can give different k, because they measure slightly differently. You still have to commit to one. %%T 46:38%%

Why these metrics, and not RSS:

- Cp, BIC and adjusted R² all account for the number of predictors. They adjust the training error as an estimate of test error, while cross-validation estimates the test error directly. %%T 43:17%%
- RSS and ordinary (unadjusted) R² always improve when predictors are added, so they cannot choose the number of predictors; adding predictors can just overfit. %%T 44:04%%
- 10-fold CV error on the training set is also a valid way to choose k ([[COGS 109 Lecture 17 Slides.pdf#page=19|S19]]). %%T 43:04%%

<!-- poll -->
> [!question] Practice: lecture poll (S19)
> Another way we can select predictors is to use subset selection using normal linear regression, which gives us a best model of each size k = 1, …, 16. Which model evaluation metrics could we use to choose k? Select all that apply. (A) 10-fold CV error on the training set (B) BIC (C) RSS (D) Mallows' Cp (E) Adjusted R²

> [!note]- Answer
> (B), (D) and (E) are the metrics plotted against k. Cross-validation can also be used, so (A) works as well. RSS (C) cannot, because it always improves as predictors are added ([[COGS 109 Lecture 17 Slides.pdf#page=20|S20]]). %%T 41:59%% %%T 43:04%% %%T 44:04%%
<!-- /poll -->

If p is greater than n, backward selection cannot be used, because it starts from the full model and OLS cannot fit that. If p is equal to or close to n, avoid it too, because the coefficients are unstable. %%T 45:30%% %%T 45:54%% %%T 45:59%%

#### Why BIC picks the smallest model

$$\text{AIC} = -2\log(\hat{L}) + 2p \qquad \text{BIC} = -2\log(\hat{L}) + p\log(n)$$ ([[COGS 109 Lecture 17 Slides.pdf#page=21|S21]])

Here $p$ is the number of predictors and $n$ the number of observations; $\hat{L}$ is never defined in the course materials ([[COGS 109 Lecture 17 Slides.pdf#page=21|S21]]). The BIC penalty multiplies $p$ by $\log(n)$, so it grows with the size of the data set. It is the greatest penalty on the number of predictors, which is why BIC picks the smallest model. %%T 47:37%%

<!-- poll -->
> [!question] Practice: lecture poll (S21)
> Cp picks 11 predictors, BIC picks 9, adjusted R² picks 13. Why does BIC choose the smallest model? AIC = −2 log(L̂) + 2p; BIC = −2 log(L̂) + p log(n). (A) It has the greatest penalty on number of predictors (B) BIC is computed on the test set, Cp on the training set (C) BIC estimates test error directly, like CV (D) They should agree; this is a coding bug

> [!note]- Answer
> (A). In BIC the number of predictors is multiplied by log(n), so the penalty grows with the data set ([[COGS 109 Lecture 17 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 17 Slides.pdf#page=20|S20]]). %%T 47:37%%
<!-- /poll -->

### Candidate 2: lasso

Lasso can also reduce the number of predictors. %%T 48:13%% Standardize the predictors first (temperatures are in °F, cloud in %, fees in dollars), then choose λ by 10-fold CV on the training set ([[COGS 109 Lecture 17 Slides.pdf#page=22|S22]]). Standardizing puts the predictors on the same scale, so they are penalized equally. %%T 49:04%%

As λ increases, coefficients shrink toward zero (some reach exactly zero) and model error grows. %%T 49:13%% Pick the λ with the lowest CV error, or the largest λ within 1 SE of the minimum error ([[COGS 109 Lecture 17 Slides.pdf#page=22|S22]]). The 1-SE detail is not required; what you need to know is that λ is chosen by cross-validation. %%T 49:38%%

### Comparing models

10-fold CV RMSE on predicting log(visitors) ([[COGS 109 Lecture 17 Slides.pdf#page=23|S23]]):

| Model | CV RMSE |
| --- | --- |
| Naive baseline (predict the mean, no model) | 0.988 |
| OLS (all 16) | 0.284 |
| Forward selection (BIC, k = 9) | 0.284 |
| Ridge (λ by CV) | 0.284 |
| Lasso (λ 1-SE) | 0.291 |
| Neural net (1 hidden layer) | 0.479 |

All the regression models beat the naive baseline. The neural net is the most flexible but has the worst CV error of the models, because it has many weights to learn from few days ([[COGS 109 Lecture 17 Slides.pdf#page=16|S16]]). OLS, forward selection and ridge tie for the lowest. Forward selection with 9 predictors is the simplest of the tied models, and it is the model carried to the test set ([[COGS 109 Lecture 17 Slides.pdf#page=24|S24]], [[COGS 109 Lecture 17 Slides.pdf#page=25|S25]]).

> [!warning] Common confusion
> The most flexible model is not automatically the best. Choose by CV error ([[COGS 109 Lecture 17 Slides.pdf#page=23|S23]]). Forward selection with 9 predictors wins here because it is tied for the lowest error with the simplest model ([[COGS 109 Lecture 17 Slides.pdf#page=24|S24]]).

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> Given our results on CV RMSE: OLS (k=16) 0.284; Forward (k=9) 0.284; Ridge 0.284; Lasso 0.291; Neural net 0.479. Which model should we choose as our final model and take to the test set? (A) The neural net: it is the most flexible (B) OLS with all 16 predictors: more information can't hurt (C) Forward selection (9 predictors): tied for the lowest CV error with the simplest model (D) All five: report whichever does best on the test set

> [!note]- Answer
> (C). The 9-predictor model ties for the lowest CV error and is the simplest, and it is the model carried to the test set. Choosing among models on the test set (D) is a listed pitfall ([[COGS 109 Lecture 17 Slides.pdf#page=24|S24]], [[COGS 109 Lecture 17 Slides.pdf#page=23|S23]], [[COGS 109 Lecture 17 Slides.pdf#page=25|S25]], [[COGS 109 Lecture 17 Slides.pdf#page=27|S27]]). The answer to this poll is not given aloud in the recording.
<!-- /poll -->

## Step 5: Evaluate once

Refit the 9-predictor model on the entire training set, then predict once on the test set. Test RMSE = 0.286 (test R² = 0.92). The CV error was 0.284, so the CV estimate was pretty accurate ([[COGS 109 Lecture 17 Slides.pdf#page=25|S25]]). Compare against the naive baseline, and for classification report recall and precision as well, since accuracy misleads on imbalanced classes ([[COGS 109 Lecture 17 Slides.pdf#page=27|S27]]).

## Step 6: Interpret

Because Y = log(visitors), each coefficient is the $\beta \times 100\%$ change in visitors, holding the other predictors fixed ([[COGS 109 Lecture 17 Slides.pdf#page=26|S26]]). Here $\beta$ is the coefficient.

| Predictor | Coefficient | Change in visitors |
| --- | --- | --- |
| weekend | 0.547 | +73% |
| school_break | 0.465 | +59% |
| holiday | 0.428 | +53% |
| temp_air (per °F) | 0.046 | +4.7% |
| temp_water (per °F) | 0.044 | +4.5% |
| cloud (per %) | −0.004 | −0.4% |
| wave (per ft) | −0.055 | −5.4% |
| red_tide | −0.573 | −44% |
| rain | −0.770 | −54% |

> [!example] Worked example
> weekend: holding the other predictors fixed, a weekend day has about 73% more visitors than a weekday. temp_air: holding the other predictors fixed, each extra °F of air temperature is associated with about 4.7% more visitors ([[COGS 109 Lecture 17 Slides.pdf#page=26|S26]]).

The table and the $\beta \times 100\%$ rule disagree for large coefficients. For weekend, $0.547 \times 100\%$ gives 54.7%, while the table shows +73%, which matches $\exp(0.547) \approx 1.73$ ([[COGS 109 Lecture 17 Slides.pdf#page=26|S26]]). The fix for this pitfall states the rule as $\exp(\beta)$ being a multiplicative change, approximately a percent change ([[COGS 109 Lecture 17 Slides.pdf#page=27|S27]]). For small coefficients such as temp_air (0.046, +4.7%) the two agree ([[COGS 109 Lecture 17 Slides.pdf#page=26|S26]]). The lecture does not explain the difference; the recording ends before this slide.

## Common pitfalls and fixes

| Pitfall | Fix |
| --- | --- |
| Choosing a model on the test set | Choose with CV or a validation set; test once |
| Reporting training error | Report CV or test error; training error underestimates |
| Skipping the residual plot | Check assumptions before trusting R², SEs or p-values |
| Regularizing unstandardized Xs | Standardize before ridge, lasso or elastic net |
| Accuracy on imbalanced classes | Compare to the naive baseline; report recall and precision |
| Reading log(Y) coefficients as raw units | exp(β) is a multiplicative change (≈ % change) ([[COGS 109 Lecture 17 Slides.pdf#page=27\|S27]]) |

Source: [[COGS 109 Lecture 17 Slides.pdf#page=27|S27]].

## Know for the exam

- [ ] Implement the entire predictive modeling workflow ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]). The learning goals tell you exactly what you will be tested on ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] Define a modeling problem: name Y, regression vs. classification, prediction vs. inference ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] Choose a suitable model and justify the choice by its flexibility, interpretability, and how much data it needs ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] Design a train/validation/test strategy and select the final model ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] Evaluate the final model with metrics that suit the problem ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] Interpret and communicate modeling results ([[COGS 109 Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] **(exam scope)** List the possible models for a scenario by matching the outcome type to the model; expect one or two such questions, and no question asking for the single best model ([[COGS 109 Lecture 17 Slides.pdf#page=16|S16]]). %%T 28:56%% %%T 29:06%%
- [ ] **(instructor emphasis)** Explain, as you would to a neighbor, why LOOCV has lower bias and higher across-sample variance than 10-fold CV, and why the validation set approach has higher bias and higher variance ([[COGS 109 Lecture 17 Slides.pdf#page=18|S18]]). %%T 35:55%%
- [ ] Read a residual plot: spot non-linearity and fanning, and fix with log(Y) ([[COGS 109 Lecture 17 Slides.pdf#page=13|S13]]).
- [ ] Use VIF above 5 and the correlation heat map to flag multicollinearity, and name subset selection and regularization as responses ([[COGS 109 Lecture 17 Slides.pdf#page=14|S14]]).
- [ ] Say which metrics can choose k (CV, BIC, Cp, adjusted R²), why RSS cannot, and why BIC picks the smallest model ([[COGS 109 Lecture 17 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 17 Slides.pdf#page=21|S21]]).
- [ ] Standardize before ridge or lasso, and choose λ by CV ([[COGS 109 Lecture 17 Slides.pdf#page=22|S22]]).
- [ ] Use the test set once, at the end, and compare CV error with test error ([[COGS 109 Lecture 17 Slides.pdf#page=25|S25]]).
- [ ] Interpret a log(Y) coefficient in one sentence ([[COGS 109 Lecture 17 Slides.pdf#page=26|S26]]).
- [ ] Know the exam format and logistics above ([[COGS 109 Lecture 17 Slides.pdf#page=2|S2]]).
