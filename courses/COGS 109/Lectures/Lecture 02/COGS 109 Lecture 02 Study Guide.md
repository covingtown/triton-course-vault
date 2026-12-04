# COGS 109 Lecture 02: Assessing Model Accuracy

## What this lecture is about

Last time's question was which kind of model to choose. The question now is how to tell whether a model is any good. The answer is to judge a model on data it has not seen, using an evaluation metric: error rate for classification and mean squared error (MSE) for regression [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=17|S17]]. Comparing training and test error shows whether a model underfits or overfits [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=21|S21]], and the bias-variance trade-off explains why test MSE is U-shaped as flexibility grows [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=29|S29]].

## Learning goals

These five goals are exactly what you will be tested on [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]]:

1. Contrast reducible and irreducible error, and identify examples of each. [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]]
2. Explain why data is split into training and test sets, and why it is important for generalization. [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]]
3. Describe the model evaluation work flow and calculate the appropriate evaluation metric for a regression (MSE) or classification (error/accuracy rate) problem. [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]]
4. Distinguish over fitting from underfitting by interpreting train/test error patterns across models of varying flexibility. [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]]
5. Explain the bias-variance trade-off and why it produces a U-shaped test MSE curve. [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]]

## Recap: choosing a model

Before judging a model you have to know what you want it for. Last class split this into prediction and inference [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3|S3]]. Either way, the model is written $\hat{Y} = \hat{f}(X)$, where $\hat{Y}$ is the predicted output, $\hat{f}$ is the estimated function and $X$ the predictors [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3|S3]].

| | Prediction | Inference |
|---|---|---|
| Priority | Predict $Y$ as accurately as possible | Understand how predictors $X$ relate to $Y$, or patterns within the predictors $X$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3\|S3]] |
| Class of model | Supervised: regression and classification | Supervised and unsupervised |
| Best to use | Non-parametric models | Parametric models |
| Models tend to be | More flexible, less interpretable | More interpretable, less flexible [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3\|S3]] |

Source for the whole table: [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3\|S3]].

<!-- poll -->
> [!question] Practice: lecture poll (S5)
> Which goal and model type best describes this scenario: You want to accurately predict whether a patient will survive a surgery. (A) Goal: Prediction, Model: Unsupervised, Non-parametric, Flexibility: Low, Interpretability: High. (B) Goal: Prediction, Model: Supervised, Non-parametric, Flexibility: High, Interpretability: Low. (C) Goal: Inference, Model: Unsupervised, Parametric, Flexibility: Low, Interpretability: High. (D) Goal: Inference, Model: Supervised, Parametric, Flexibility: High, Interpretability: Low. (E) I don’t know / I’m not sure.

> [!note]- Answer
> (B). Accurate prediction of Y is the prediction goal; prediction uses supervised models (regression and classification), is best served by non-parametric models, and such models tend to be more flexible and less interpretable ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3|S3]]). The poll slide itself marks no answer; this follows from the recap table on S3.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S6)
> Which goal and model type best describes this scenario: You want to know if a student’s study habits is related to their exam score. (A) Goal: Prediction, Model: Unsupervised, Non-parametric, Flexibility: Low, Interpretability: High. (B) Goal: Prediction, Model: Supervised, Non-parametric, Flexibility: High, Interpretability: Low. (C) Goal: Inference, Model: Unsupervised, Parametric, Flexibility: High, Interpretability: Low. (D) Goal: Inference, Model: Supervised, Parametric, Flexibility: Low, Interpretability: High. (E) I don’t know / I’m not sure.

> [!note]- Answer
> (D). Asking how a predictor relates to Y is the inference goal; the recap table pairs inference with parametric models that tend to be more interpretable and less flexible ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3|S3]]). Exam score is the response and study habits the predictor, so the problem is supervised ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=3|S3]]). The poll slide itself marks no answer; this follows from S3.
<!-- /poll -->

## The regression framework

In regression, the output is an unknown function of the predictors plus noise [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=9|S9]]:


$$Y = f(X) + \epsilon$$
[[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=9|S9]] Here $Y$ is the output (also called the response or dependent variable), $X$ is the predictors (features, independent variables), $f$ is some unknown function we are trying to estimate, and $\epsilon$ is random or irreducible error with mean zero [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=9|S9]].

## Reducible vs. irreducible error

A model's prediction errors come from two sources, and only one of them is yours to fix [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10|S10]].

| | Reducible error | Irreducible error |
|---|---|---|
| Formula | $[f(X) - \hat{f}(X)]^2$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] | $Var(\epsilon)$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] |
| What it is | Error due to model limitations (the model is not a good fit) [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] | Random noise from unmeasured or unpredictable factors [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] |
| Can a better model fix it? | Yes, with a better model $f$ or by adding features $X$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] | No [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] |
| Examples | A linear model when the true relationship is nonlinear; leaving out an important predictor | A thermometer shows slightly different temperatures with each measurement; random fluctuations in stock prices [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]] |

Source for the table: [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10\|S10]].

Picture income plotted against years of education, with a fitted curve and vertical lines marking each point's error [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10|S10]]. The symbols are $f$ (true function), $\hat{f}$ (the estimate), $X$ (predictors) and $\epsilon$ (error with variance $Var(\epsilon)$) [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=9|S9]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10|S10]].

## Why split the data

A model is only useful if it works on data it has never seen. The goal of supervised learning is to make predictions on such new data, and this is called generalization [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=12|S12]]. Checking a model on the same data it learned from cannot tell you whether it generalizes. So the dataset is split: one part trains the model (learns $\hat{f}$) and the other tests it on "unseen" data [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=12|S12]]. What matters is predictions on previously unseen test data, not on the data used for fitting; examples are predicting a stock's price from past returns, and diabetes risk for future patients [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=38&selection=111,15,111,72|ISLP p. 28]] %%q: We can train the method using stock returns from the past%%.

> [!example] Worked example
> Predict whether someone gets into UCSD from SAT score [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=12|S12]]. Train the model on 80% of student data, pairs of $x_i$ and $y_i$. Then take the $x_i$ (SAT scores) of the other 20% as test data and predict $y_i$ (admitted or not) [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=13|S13]].

Is a model that is 100% accurate on a small dataset of N=100 good or bad? This is left open as a discussion question; no answer is given [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=11|S11]].

## Evaluation metrics

A model evaluation metric quantifies how well the model's predictions match the actual data [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]]. To judge a model, you need some way to measure how well its predictions match the observed data: [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=38&selection=21,18,22,32|ISLP p. 28]] %%q: we need some way to measure how well its predictions actually match the observed data%%

### Classification: accuracy and error rate

When $Y$ is qualitative, use the accuracy (or error) rate [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]].

$$\text{acc. rate} = \frac{1}{n} \sum_{i=1}^{n} I\left(y_i = \hat{f}(x_i)\right)$$
[[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]] Here $n$ is the number of points, $y_i$ the actual category, $\hat{f}(x_i)$ the predicted category, and $I = 1$ if $y_i = \hat{f}(x_i)$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]]. The error rate is $1 - \text{acc. rate}$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=16|S16]]. In ISLP's terms, the training error rate is the fraction of incorrect classifications [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=45&selection=127,55,128,51|ISLP p. 35]] %%q: Hence Equation 2.8 computes the fraction of incorrect classifications.%%

A **confusion matrix** lays out the predictions against reality, with predicted $Y$ down the side and actual $Y$ across the top. Reject is coded 0 and admit is coded 1. The cells are True -, False -, False + and True +; False - and False + are the highlighted errors, the cases where the model got it wrong [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]].

> [!example] Worked example
> For example, a confusion matrix can hold 7000 (predicted reject, actual reject), 300 (predicted reject, actual admit), 400 (predicted admit, actual reject) and 2300 (predicted admit, actual admit) [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=15|S15]].

**Work it out:** take $y = \{0,1,1,0,0,1\}$ and $\hat{f}(x) = \{0,0,1,0,1,1\}$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=16|S16]]. The two sequences agree at four of six positions, so the accuracy rate is 4/6 and the error rate is 1 - 4/6 = 1/3.

### Regression: mean squared error

When $Y$ is quantitative, a common metric is MSE [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=17|S17]].

$$\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} \left(y_i - \hat{f}(x_i)\right)^2$$
[[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=17|S17]] Here $y_i$ is the actual value, $\hat{f}(x_i)$ the predicted value, and $n$ the number of points [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=17|S17]]. It answers one question: for a given point $x_i$, how close is $\hat{f}(x_i)$ to $y_i$? [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=17|S17]] MSE is small when predictions are close to the true responses, and large when they differ substantially for some observations [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=38&selection=88,16,89,78|ISLP p. 28]] %%q: The MSE will be small if the predicted responses are very close to the true responses,%%

> [!example] Worked example
> Take $y = \{2,6,3,2\}$ and $\hat{f}(x) = \{3,5,6,1\}$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=18|S18]]. The differences $y_i - \hat{f}(x_i)$ are -1, 1, -3, 1. Squared they are 1, 1, 9, 1, which sum to 12. Divide by $n = 4$: MSE = 3.

> [!warning] Common confusion
> An MSE computed on the training data is really the training MSE. What you care about is the test MSE on unseen observations, not the lowest training MSE [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=39&selection=151,2,151,40|ISLP p. 29]] %%q: as opposed to the lowest training MSE.%%

To practice choosing a metric, pick by the type of $Y$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=14|S14]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=17|S17]]. The discussion scenarios on [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=19|S19]] are predicting patient surgery survival, relating study habits to exam letter grade, and predicting brain activity measured as a continuous number from muscle movements.

## Underfitting and overfitting

- **Underfitting:** the model is too simple for the training data and performs poorly on both training and test data [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=21|S21]].
- **Overfitting:** the model fits the training data too well (0 error, perfectly accurate) but would fit poorly on new test data [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=21|S21]].

> [!definition]
> A method that yields a small training MSE but a large test MSE is overfitting the data [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=40&selection=100,69,106,9|ISLP p. 30]] %%q: When a given method yields a small training MSE but a large test MSE, we are said to be overfitting the data.%%

Comparing train and test error is how you measure how well a model generalizes [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=22|S22]]. In the income example, income is predicted from years of education, with $\hat{f}$ estimated from training data and then checked on unseen test data; a large test MSE means a poor fit [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=22|S22]].

### Reading the flexibility plots

Compare three models of increasing flexibility (least flexible = linear, moderate, most flexible) beside a plot of train and test MSE against flexibility [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=23|S23]].

- Train MSE always decreases as flexibility increases, but test MSE may not [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=23|S23]]. Training MSE declines monotonically as flexibility increases [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=40&selection=48,61,49,52|ISLP p. 30]] %%q: The training MSE declines monotonically as flexibility increases.%%
- The least flexible model is underfitting, the most flexible is overfitting, and the moderate one is the "sweet spot", the best model (lowest test MSE) [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=23|S23]].
- Training MSE is almost always smaller than test MSE, and overfitting means a less flexible model would have given a smaller test MSE [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=41&selection=70,46,72,9|ISLP p. 31]] %%q: Overfitting refers specifically to the case in which a less flexible model would have yielded a smaller test MSE.%%

**Your turn, example 1 ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=24|S24]]).** The true function is strongly nonlinear. The yellow linear fit has the highest test and train MSE, so it is the underfitting model. The blue moderate fit has the lowest test MSE, so it is the best [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=24|S24]]. The green most flexible fit has a lower train MSE but a higher test MSE than blue [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=24|S24]].

**Your turn, example 2 ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=25|S25]]).** The true function is close to linear. The green most flexible model has the lowest train MSE but a high test MSE, so it is overfitting. The yellow and blue models have low test MSE; the blue is marginally lower on the plot [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=25|S25]]. No answers are given; these are read off the plots.

**Different data, different best flexibility.** Put the three datasets side by side and the lesson is that "Different levels of model flexibility are optimal for different datasets!" [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=26|S26]] In the first example the best model was the moderately flexible one, in the second a flexible model overfit, and the first flexibility plot put the sweet spot at moderate [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=24|S24]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=25|S25]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=23|S23]].

> [!definition]
> "No free lunch": no single algorithm or statistical model is universally superior for all datasets [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=27|S27]]. In ISLP's words: [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=37&selection=147,0,151,19|ISLP p. 27]] %%q: There is no free lunch in statistics: no one method dominates all others over all possible data sets.%%

## Bias and variance

Test error can be broken into pieces, and that breakdown explains the U shape. Expected test MSE for a data point $(x_0, y_0)$ is a sum of three quantities [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]]:

$$E\left(y_0 - \hat{f}(x_0)\right)^2 = Var\left(\hat{f}(x_0)\right) + \left[Bias(\hat{f}(x_0))\right]^2 + Var(\epsilon)$$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]]

where $Bias(\hat{f}(x_0)) = [\hat{f}(x_0)] - y_0$ [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]]. Symbols: $(x_0, y_0)$ is a data point, $\hat{f}(x_0)$ the model's prediction at $x_0$, $E$ the expectation (the left side is the expected test MSE), $Var(\epsilon)$ the irreducible error [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10|S10]].

- **Variance:** how sensitive $\hat{f}$ (the model) is to changes in the training data; high variance means the model is too flexible [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]].
- **Bias:** error from a model being too simple for the data; high bias means too inflexible [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]].
- You need both low bias and low variance to minimize test MSE [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]]. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=42&selection=255,18,257,12|ISLP p. 32]] %%q: a statistical learning method that simultaneously achieves low variance%%

More flexible methods have higher variance [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=42&selection=307,2,308,64|ISLP p. 32]] %%q: In general, more flexible statistical methods have higher variance.%% and less bias [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=43&selection=132,51,133,28|ISLP p. 33]] %%q: Generally, more flexible methods result in less bias.%%

> [!warning] Common confusion
> High variance goes with too much flexibility; high bias goes with too little. Do not mix them up [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]].

## The trade-off and the U shape

The U shape of test MSE comes from the bias-variance trade-off, and this holds regardless of the dataset or the model [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=29|S29]]. As flexibility rises, bias falls and variance rises, and test MSE is lowest where they balance [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=29|S29]]. As a rule, flexibility lowers bias and raises variance, and early on bias drops faster than variance rises, so test MSE falls; later variance dominates and test MSE rises [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=43&selection=134,0,135,36|ISLP p. 33]] %%q: As a general rule, as we use more flexible methods, the variance will increase and the bias will decrease.%%

<!-- poll -->
> [!question] Practice: lecture poll (S30)
> You train a model that reduces bias slightly but causes the model to much more sensitive to small changes in the training data. What happened? Even though you reduced bias… (A) variance increased significantly and increased the test MSE. (B) variance increased significantly and decreased the test MSE. (C) variance decreased significantly and increased the test MSE. (D) variance decreased significantly and decreased the test MSE.

> [!note]- Answer
> (A). Variance is how sensitive the model is to changes in the training data, so being much more sensitive means variance increased significantly. The slide's decomposition shows expected test MSE as Var(f̂(x₀)) + [Bias(f̂(x₀))]² + Var(ϵ), so a large rise in variance outweighs a slight bias reduction and test MSE goes up ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]], [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=30|S30]]). The poll slide itself marks no answer; the lecture does not give numbers, so the "outweighs" step reads the question's wording (slightly versus much more).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S31)
> You train a model that reduces variance slightly but causes the model to significantly underfit the data. What happened? Even though you reduced bias… (A) bias decreased significantly and increased the test MSE. (B) bias decreased significantly and decreased the test MSE. (C) bias increased significantly and increased the test MSE. (D) bias increased significantly and decreased the test MSE.

> [!note]- Answer
> (C). High bias means the model is too inflexible for the data, which is underfitting, so a significantly underfit model has significantly higher bias ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=21|S21]], [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]]). Bias squared is a term of expected test MSE, so test MSE increases ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]], [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=31|S31]]). The poll slide itself marks no answer (its stem reads "Even though you reduced bias…", as printed); this follows from S21 and S28.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S32)
> As a model gets more flexible… (A) bias decreases; variance decreases. (B) bias increases; variance increases. (C) bias decreases; variance increases. (D) bias increases; variance decreases. (The slide shows the plot of test MSE, bias and variance against flexibility.)

> [!note]- Answer
> (C). On the slide's plot, as flexibility rises bias falls and variance rises, and test MSE is lowest where they balance ([[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=29|S29]], [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=32|S32]]). The poll slide itself marks no answer; the plot on S29 shows the same curves.
<!-- /poll -->

## Model evaluation workflow

Everything above comes together in one routine [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=33|S33]]:

1. Split the data into a training set (80%) and a test set (20%).
2. Train the model on the training data.
3. Use the trained model to make predictions on the test data.
4. Use an evaluation metric to quantify training and test performance (MSE for regression, accuracy or error rate for classification). [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=33|S33]]
5. Diagnose overfitting or underfitting by comparing training and test error.
6. Refine the model if needed.

Source: [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=33|S33]].

## Know for the exam

- [ ] Contrast reducible and irreducible error and give examples of each [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=10|S10]]
- [ ] Explain why data is split into training and test sets, and why this matters for generalization [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=12|S12]]
- [ ] Describe the model evaluation workflow and calculate MSE (regression) or error/accuracy rate (classification) [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=33|S33]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=16|S16]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=18|S18]]
- [ ] Distinguish overfitting from underfitting by reading train/test error across flexibility [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=21|S21]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=23|S23]]
- [ ] Explain the bias-variance trade-off and why it produces a U-shaped test MSE curve [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=8|S8]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=28|S28]] [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=29|S29]]
- [ ] State "no free lunch" [[COGS 109 Lecture 02 Slides - Assessing Model Accuracy.pdf#page=27|S27]]
