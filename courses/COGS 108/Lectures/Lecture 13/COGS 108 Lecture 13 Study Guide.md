# COGS 108 Lecture 13: Model Assessment Metrics

## What this lecture is about

Once a model makes predictions, you need a number that says how good they are. The right number depends on whether you predict a continuous variable (squared or absolute error) or a category (accuracy, recall, specificity, precision, the confusion matrix, ROC-AUC) ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=5|S5]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=6|S6]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=7|S7]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=11|S11]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=13|S13]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=15|S15]]). The second half is about model selection, where the goal is to prevent overfitting ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=16|S16]]). You choose among algorithms, hyperparameters and features, and you split your data so that the test set never influences those choices ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=22|S22]]).

## Assessing continuous predictions

### Squared error

For a continuous target, the average squared difference between each true value and its prediction is the mean squared error. Its square root is RMSE ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=5|S5]]).

$$\text{MSE} = \frac{1}{n}\sum_{i=1}^{n}\left(Y_i - \hat{Y}_i\right)^2 \qquad RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2}$$ [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=5|S5]]


MSE is computationally simpler. RMSE is in the same units as $y$ ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=5|S5]]).

> [!warning] Common confusion
> Squaring makes large errors count disproportionately. A few outliers can cause a big increase in squared error even when all the other predictions are pretty good ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=5|S5]]).

### Absolute error

If you care more about most errors and less about the outliers, use the mean absolute error instead ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=6|S6]]).

$$\text{MAE} = \frac{\sum_{i=1}^{n}|y_i - x_i|}{n} = \frac{\sum_{i=1}^{n}|e_i|}{n}.$$ [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=6|S6]]


## Assessing categorical predictions

### Accuracy, and why it can mislead

$$\text{Accuracy} = \frac{\#\text{ of samples predicted correctly}}{\#\text{ of samples predicted}} * 100$$ [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=7|S7]]

Accuracy is the percentage of samples predicted correctly ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=7|S7]]).

Accuracy misleads when classes are imbalanced, because you have to ask what "chance performance" would be ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=8|S8]]).

> [!example] Worked example: detecting cancer
> Suppose 1 in 1000 people actually have cancer, and your algorithm misdiagnoses 1% of healthy people. The algorithm tells 10 people who are healthy they are sick for every 1 person who is actually sick ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=8|S8]]).

### The confusion matrix

Predictions are sorted by what the model said (rows) against what is actually true (columns) ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=11|S11]]).

| | Actual Positive | Actual Negative |
| --- | --- | --- |
| **Predicted Positive** | True Positive (TP) | False Positive (FP) |
| **Predicted Negative** | False Negative (FN) | True Negative (TN) |

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=9|S9]])

The pregnancy-test example makes the cells concrete. A positive test for a truly pregnant person is a true positive. A negative test for a truly pregnant person is a Type II error (false negative), shown as a doctor telling a pregnant patient she is not pregnant. A positive result for someone who is truly not pregnant is a Type I error (false positive), shown as a doctor telling a man he is pregnant. A negative test for someone not pregnant is a true negative ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=10|S10]]).

> [!figure] Heatmap: a binary confusion matrix from code output
> Two classes labelled 0 and 1, with true label on the vertical axis and predicted label on the horizontal axis. The cell counts are the ones tabulated below; the colour scale runs up to 12. ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=12|S12]])

| | Predicted 0 | Predicted 1 |
| --- | --- | --- |
| **True 0** | 12 (True Negative) | 1 (False Positive) |
| **True 1** | 2 (False Negative) | 10 (True Positive) |

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=12|S12]])

The same display works with more than two classes. The second matrix has three classes (Adelie, Chinstrap, Gentoo):

| True \ Predicted | Adelie | Chinstrap | Gentoo |
| --- | --- | --- | --- |
| **Adelie** | 46 | 4 | 2 |
| **Chinstrap** | 11 | 7 | 2 |
| **Gentoo** | 1 | 0 | 37 |

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=12|S12]])

### Four metrics read from the matrix

Each metric answers a different question ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=13|S13]]).

| Metric | Question it answers |
| --- | --- |
| Accuracy | What % were predicted correctly? |
| Recall (a.k.a. Sensitivity) | Of those that were positives, what % were predicted to be positive? |
| Specificity | Of those that were negatives, what % were predicted to be negative? |
| Precision (a.k.a. PPV) | Of those that we predicted positive, what % were positives? |

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=13|S13]])

Recall and specificity start from the actual class (a column of the matrix). Precision starts from the predicted class (a row of the matrix). That follows directly from how each question is worded.

> [!figure] Diagram: sick and healthy distributions split by a cut-off
> Two bell curves, healthy and sick, along a unit of measure of the test, cut by a vertical cut-off line. The sick curve's area to the right of the cut-off is true positive and to the left is false negative. The healthy curve's area to the left of the cut-off is true negative and to the right is false positive. Small fraction pictures of these areas define PPV, NPV, sensitivity and specificity next to a coloured confusion matrix. ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=14|S14]])

> [!warning] Common confusion
> The fraction pictures label both PPV and sensitivity "aka recall" ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=14|S14]]). The definitions list recall as sensitivity and PPV as precision ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=13|S13]]). Treat the definitions as the rule: recall is sensitivity, and PPV is precision. NPV is shown in the picture but not defined in words.

### ROC and AUC

The Receiver Operating Characteristic (ROC) plots the true positive rate (TPR) against the false positive rate (FPR). The area under it, ROC-AUC, ranges from 0 to 1. A random classifier on balanced data scores 0.5 ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=15|S15]]).

> [!figure] Line plot: ROC curves for bad, good and great models
> Three curves of TPR against FPR, with a dashed diagonal for chance. The "great model" hugs the top-left corner, the "good model" bends well above the diagonal, and the "bad model" stays closest to the diagonal. Two small examples on the right pair a pair of overlapping predictor distributions with an ROC: one with a visible shift between classes has AUC = 0.853, and one where the two distributions almost completely overlap has AUC = 0.496, close to the diagonal. ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=15|S15]])

## Model selection: preventing overfitting

The goal of model selection is to prevent overfitting ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=16|S16]]).

### What you can select

- Different algorithms: k-NN, SVM-linear, neural network, and so on.
- For each algorithm, a variety of hyperparameters, such as k = 1, 3, 5, 7, 9.
- For each algorithm, different features: all possible subsets of n variables.
- Or any subset of the above ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=17|S17]]).

### Hyperparameters, the most common choice

The dataset informs the grid you search ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=18|S18]]).

| Algorithm | Hyperparameter values tried | How the dataset guides you |
| --- | --- | --- |
| k-NN | k = 1, 3, 5, 7, 9, 11, … | 300 samples and 10 categories: don't go very high. 300k samples and 2 categories: you can go very big. |
| SVM | C = 0.0001, 0.001, 0.01, 0.1, 1, 10, 100, 1000, 10000 | A noisy problem needs soft C values (< 1). |
| Decision tree | max_depth = 2, 3, 4, 5, 6, 7, … | The number of tree nodes is $2^{\text{max\_depth}}$ ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=18\|S18]]), so complexity grows exponentially. |

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=18|S18]])

### Why it matters: a real failure

A news story about UnitedHealth using an AI model with a 90% error rate to deny care illustrates the stakes. When AI models err, it is typically because the dataset is a bad sample, which raises the chance of overfitting patterns particular to that sample. Two issues are at play: bad procedures (or carelessness) led to a bad model, and then ethical failings put the model into service and kept it there ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=19|S19]]).

### Data versus model size

Simpler models pair with bigger datasets ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=20|S20]]). Complex models pair with smaller datasets ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=23|S23]]). 

### Train / validation / test split

A hand-drawn procedure shows how to select a model without peeking at the test set ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=21|S21]]).

1. Randomly shuffle the rows of the dataset.
2. Split into training, validation and test sets.
3. If you have M models to try, train each on the training set and see how good it is on the validation set, once for each.
4. Pick the best model from validation set performance, train it on training plus validation (T+V), then test it on the test set to estimate how good it will be in the future.

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=21|S21]])

### K-fold cross-validation

The remaining data is split into K folds ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=24|S24]]).

1. Randomly shuffle the rows of the dataset.
2. Split off a test set.
3. Split the remaining data into K folds with even(ish) amounts of data and same(ish) distributions.
4. Every split gets its turn as the validation set, using all other splits as training. Validation performance is the mean across splits.
5. Do steps 3 and 4 for each of M models, pick the best validation performance model, train it, and the test set gives estimated future performance.

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=24|S24]])

### Needs and trade-offs

- **Need:** don't leak information from the training and selection process into the test set.
- **Trade-off:** there is usually not enough data for completely separate train, validation and test sets, so you must decide which to prioritize.
  - Low training data gives a bad fit.
  - Low validation data gives a bad selection of model, feature or hyperparameter.
  - Low test data gives a poor estimate of generalization performance.

([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=22|S22]])

## Know for the exam

- [ ] Choose between MSE, RMSE and MAE, and explain why outliers affect squared error more ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=5|S5]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=6|S6]]).
- [ ] Explain why accuracy misleads with imbalanced classes and work the cancer example ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=8|S8]]).
- [ ] Fill in a confusion matrix and name TP, FP, FN, TN, including Type I and Type II errors ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=10|S10]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=12|S12]]).
- [ ] Define accuracy, recall (sensitivity), specificity and precision (PPV) in words ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=13|S13]]).
- [ ] Read an ROC curve and AUC; know that a random classifier on balanced data scores 0.5 ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=15|S15]]).
- [ ] List what can be selected (algorithm, hyperparameters, features) and give hyperparameter examples ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=17|S17]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=18|S18]]).
- [ ] Describe the train / validation / test procedure and K-fold cross-validation, and why the test set must not leak ([[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=21|S21]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=24|S24]], [[COGS 108 Lecture 13 Slides - Model Assessment Metrics.pdf#page=22|S22]]).
