# COGS 109 Lecture 12: Multinomial Logistic Regression & Classification Neural Networks

## What this lecture is about

Binary logistic regression can only sort observations into two classes. This material extends it to any number of classes (multinomial logistic regression) and then to classification neural networks, which keep the same softmax output but add hidden layers so the class boundaries can curve ([[COGS 109 Lecture 12 Slides.pdf#page=8|S8]]). You then learn why these models are fit with cross-entropy loss instead of classification error ([[COGS 109 Lecture 12 Slides.pdf#page=18|S18]]), and three remedies for class imbalance ([[COGS 109 Lecture 12 Slides.pdf#page=20|S20]]).

## From two classes to K classes

Binary multiple logistic regression models one probability, $P(Y=1|X)$, and has a logit form ([[COGS 109 Lecture 12 Slides.pdf#page=4|S4]]):

$$P(Y = 1|X) = p(X) = \frac{\exp(\beta_0 + \beta_1X_1+\cdots+\beta_pX_p)}{1 + \exp(\beta_0 + \beta_1X_1+\cdots+\beta_pX_p)}, \qquad \text{logit}\; p(X) = \beta_0 + \beta_1X_1+\cdots+\beta_pX_p$$ ([[COGS 109 Lecture 12 Slides.pdf#page=4|S4]])

Here $X_1,\dots,X_p$ are the predictors, $\beta_0,\dots,\beta_p$ the coefficients, and $p(X)$ the probability of outcome 1 ([[COGS 109 Lecture 12 Slides.pdf#page=4|S4]]). This only works for two outcomes. Classifying a student as a COGS, MATH or DSC major, or an image as a dog, cat or house, needs more than two, which is the job of multinomial logistic regression ([[COGS 109 Lecture 12 Slides.pdf#page=4|S4]]).

## The multinomial model

There is one equation for each class $k$ ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]):

$$P(Y = k|X = x) = \frac{\exp(\beta_{k0} + \beta_{k1}X_1+\cdots+\beta_{kp}X_p)}{\sum_{l=1}^{K} \exp(\beta_{l0} + \beta_{l1}X_1+\cdots+\beta_{lp}X_p)}$$ ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]])

- $Y$ is the outcome, $k$ the class being asked about, $K$ the number of classes, $X_1,\dots,X_p$ the predictors, $x$ their observed values, $\beta_{k0},\dots,\beta_{kp}$ the coefficients belonging to class $k$ ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]). The index $l$ in the denominator runs over all $K$ classes, while $k$ names the one class in the numerator ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]). %%T 7:28%%
- **Numerator:** each class gets its own linear predictor with its own coefficients ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]). With many classes you therefore estimate many more parameters than in binary logistic regression ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]). %%T 6:12%%
- **Denominator:** it sums over all classes, so the $K$ probabilities add up to 1 ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]).
- Predictors can be quantitative or qualitative (dummy coding); the outcome is a category ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]). %%T 8:25%%

To classify, pick the class with the highest probability. If a model gives DSC 0.6, MATH 0.2, COGS 0.2, the student is classified as DSC ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]). %%T 6:50%% Each observation truly belongs to one class, and the model's job is to put the highest probability on it. %%T 9:17%%

### Softmax form

The same model is written by naming the linear predictor $z_k$ ([[COGS 109 Lecture 12 Slides.pdf#page=6|S6]]):

$$P(Y = k|X = x) = \frac{\exp(z_k)}{\sum_l \exp(z_l)}, \quad z_k = \beta_{k0} + \beta_{k1}X_1+\cdots+\beta_{kp}X_p, \quad P(Y = k|X = x) = \text{softmax}(z_k)$$ ([[COGS 109 Lecture 12 Slides.pdf#page=6|S6]])

$z_k$ is class $k$'s linear predictor (its raw score), and softmax turns the raw scores into probabilities that sum to 1 ([[COGS 109 Lecture 12 Slides.pdf#page=6|S6]]). The softmax coding treats all $K$ classes symmetrically ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=154&selection=412,33,416,21|ISLP p. 145]] %%q: we treat all K classes symmetrically%%). Softmax returns when the network's output layer is built ([[COGS 109 Lecture 12 Slides.pdf#page=12|S12]]). %%T 10:48%%

### Where it sits among models

| Attribute | Multinomial logistic regression |
| --- | --- |
| Type | Supervised, classification ([[COGS 109 Lecture 12 Slides.pdf#page=6\|S6]]) |
| Parametric? | Parametric ([[COGS 109 Lecture 12 Slides.pdf#page=6\|S6]]) |
| Flexibility | MID ([[COGS 109 Lecture 12 Slides.pdf#page=6\|S6]]) |
| Interpretability | MID ([[COGS 109 Lecture 12 Slides.pdf#page=6\|S6]]) |

Coefficients can be interpreted, but this course does not cover how, because that interpretation is not widely used; the model is mostly used to predict a data point's class. %%T 12:32%% It is used for both prediction and inference, more useful for inference than a classification neural network and less than binary logistic regression. %%T 13:08%%

### Linear boundaries

Binary logistic regression learns one linear boundary between two classes. Multinomial logistic regression separates more than two classes, but the boundaries are still linear ([[COGS 109 Lecture 12 Slides.pdf#page=7|S7]]). The example predicts a student's major from study hours and sleep hours. With more than two predictors the boundaries become planes; the key point is that they are straight, not curved. %%T 18:48%% So this model can only learn straight decision boundaries. %%T 16:14%%

> [!warning] Common confusion
> Multinomial logistic regression handles more than two classes, but it is not more flexible in shape. Its relationship between predictors and outcome is still linear ([[COGS 109 Lecture 12 Slides.pdf#page=8|S8]]).

## Why a neural network: non-linear relationships

When the relationship between predictors and a multi-class outcome is non-linear, a classification neural network is the next step ([[COGS 109 Lecture 12 Slides.pdf#page=8|S8]]). Image data is the typical case, such as handwritten digits (the MNIST data set), where handwriting varies so much that classifying digits is hard and needs learned non-linear features. %%T 19:35%%

### Forward pass, recalled

A feedforward network computes each layer from the previous one ([[COGS 109 Lecture 12 Slides.pdf#page=9|S9]]):

1. $A_k^{(1)} = g\left(w_{0k}^{(1)} + \sum_{j=1}^{p} w_{kj}^{(1)}X_j\right)$ ([[COGS 109 Lecture 12 Slides.pdf#page=9|S9]])
2. $A_k^{(2)} = g\left(w_{0k}^{(2)} + \sum_{j=1}^{K_1} w_{kj}^{(2)}A_j^{(1)}\right)$ ([[COGS 109 Lecture 12 Slides.pdf#page=9|S9]])
3. $f_k(X) = w_{0k}^{(3)} + \sum_{j=1}^{K_2} w_{kj}^{(3)}A_j^{(2)}$ ([[COGS 109 Lecture 12 Slides.pdf#page=9|S9]])

$X_j$ are the $p$ inputs, $A^{(1)}_k$ and $A^{(2)}_k$ the hidden-layer values, $g$ the activation function, $w$ the weights (with $w_{0k}$ the constant term), $K_1$ and $K_2$ the numbers of units in the hidden layers, and $f_k(X)$ the outputs ([[COGS 109 Lecture 12 Slides.pdf#page=9|S9]]). The takeaway: feedforward networks are linear combinations plus nonlinear activations of the previous layer's neurons ([[COGS 109 Lecture 12 Slides.pdf#page=9|S9]]). The activation $g$ is what makes the network non-linear; without it the model collapses to a linear model ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=408&selection=287,10,287,54|ISLP p. 401]] %%q: would collapse into a simple linear model in%%).

In the forward pass, the step that differs from a regression network is the last layer, which turns the outputs into probabilities ([[COGS 109 Lecture 12 Slides.pdf#page=10|S10]]). %%T 23:00%% It is a prediction model with HIGH flexibility and LOW interpretability ([[COGS 109 Lecture 12 Slides.pdf#page=10|S10]]). Training follows the same five steps as before: initialize weights randomly, forward pass, compute the loss, backward pass, update the weights ([[COGS 109 Lecture 12 Slides.pdf#page=11|S11]]).

## Softmax output layer

Apply softmax as the activation function of the output layer ([[COGS 109 Lecture 12 Slides.pdf#page=12|S12]]):

$$f_k(X) = p(Y = k) = \frac{\exp(z_k)}{\sum_j \exp(z_k)}, \qquad f_k(X) = \text{softmax}(z_k)$$ ([[COGS 109 Lecture 12 Slides.pdf#page=12|S12]])

$z_k$ is the raw output value for class $k$ and $f_k(X)$ the resulting class probability ([[COGS 109 Lecture 12 Slides.pdf#page=12|S12]]). The denominator's summed quantity is printed as $z_k$ with index $j$; the sum runs over all classes' raw values. The expanded form is $\text{softmax}\left(w_{0k}^{(2)} + \sum_{k=1}^{K} w_{kj}^{(2)}A_j\right)$, a linear combination of the hidden units ([[COGS 109 Lecture 12 Slides.pdf#page=12|S12]]); its summation index is printed inconsistently and is not explained.

> [!example] Worked example: pass or fail
> Two outputs: Pass ($Y=1$), $z_1 = 2.5$, and Fail ($Y=2$), $z_2 = 1$ ([[COGS 109 Lecture 12 Slides.pdf#page=13|S13]]).
> 1. $p(Y=1) = \dfrac{e^{2.5}}{e^{2.5}+e^{1}} = 0.82$
> 2. $p(Y=2) = \dfrac{e^{1}}{e^{2.5}+e^{1}} = 0.18$
>
> Both use the same denominator, so the probabilities sum to 1. The student is more likely to pass ([[COGS 109 Lecture 12 Slides.pdf#page=13|S13]]). %%T 26:48%%

> [!example] Worked example: three majors
> $z_1 = 1.2$ (COGS), $z_2 = 0.5$ (MATH), $z_3 = 2$ (DSC):
> $p(Y=1)=\dfrac{e^{1.2}}{e^{1.2}+e^{0.5}+e^{2}}=0.27$, $p(Y=2)=\dfrac{e^{0.5}}{e^{1.2}+e^{0.5}+e^{2}}=0.13$, $p(Y=3)=\dfrac{e^{2}}{e^{1.2}+e^{0.5}+e^{2}}=0.6$.
> The highest probability wins, so the student is classified as DSC ([[COGS 109 Lecture 12 Slides.pdf#page=14|S14]]). Softmax works for any number of classes ([[COGS 109 Lecture 12 Slides.pdf#page=14|S14]]).

## How the two models connect

- **Multinomial logistic regression:** $z_k = \beta_{k0} + \beta_{k1}X_1 + \cdots$, then softmax; each class's $z_k$ is linear in the predictors $X$ ([[COGS 109 Lecture 12 Slides.pdf#page=15|S15]]).
- **Classification neural network:** hidden layers build non-linear features $A$ from $X$; each class's $z_k$ is linear in $A$, then softmax ([[COGS 109 Lecture 12 Slides.pdf#page=15|S15]]).
- A classification network with no hidden layers and a softmax output is a multinomial logistic regression ([[COGS 109 Lecture 12 Slides.pdf#page=15|S15]]). Weights and coefficients are the same thing. %%T 30:27%%
- Hidden layers add flexibility at the cost of interpretability ([[COGS 109 Lecture 12 Slides.pdf#page=15|S15]]).

| | Multinomial logistic regression | Classification neural network |
| --- | --- | --- |
| Data needed | Less (about 20-30 observations per parameter) ([[COGS 109 Lecture 12 Slides.pdf#page=16\|S16]]) | Much more, because there are many more weights ([[COGS 109 Lecture 12 Slides.pdf#page=16\|S16]]) |
| Decision boundaries | Linear only | Can be non-linear |

Both rows come from ([[COGS 109 Lecture 12 Slides.pdf#page=16\|S16]]). Every hidden layer you add brings many more parameters. %%T 33:34%%

## Loss for classification

A loss function $L$ measures the deviation between predicted and actual outcomes. For regression the weights minimize mean squared error ([[COGS 109 Lecture 12 Slides.pdf#page=17|S17]]):

$$\min_w L(W) = \frac{1}{n}\sum_{i=1}^{n}(f_W(x_i) - y_i)^2$$ ([[COGS 109 Lecture 12 Slides.pdf#page=17|S17]])

where $W$ are the weights, $n$ the number of observations, $f_W(x_i)$ the prediction and $y_i$ the actual outcome; $f_W(x_i)-y_i$ is the residual ([[COGS 109 Lecture 12 Slides.pdf#page=17|S17]]).

For classification the weights minimize cross-entropy loss ([[COGS 109 Lecture 12 Slides.pdf#page=18|S18]]):

$$\min_w L(W) = -\frac{1}{n}\sum_{i=1}^{n}\sum_k y_{ik}\log p(y_i = k), \qquad y_{ik}=\begin{cases}1, & \text{if } y_i = k\\ 0, & \text{otherwise}\end{cases}$$ ([[COGS 109 Lecture 12 Slides.pdf#page=18|S18]])

$y_{ik}$ is 1 only for observation $i$'s true class, so each observation contributes the log of the probability the network gave to its true class; $p(y_i = k)$ is the predicted probability ([[COGS 109 Lecture 12 Slides.pdf#page=18|S18]]). Cross-entropy quantifies how far the predicted probabilities deviate from the true class label ([[COGS 109 Lecture 12 Slides.pdf#page=18|S18]]).

**Why not classification error?** Two reasons ([[COGS 109 Lecture 12 Slides.pdf#page=18|S18]]):
1. Cross-entropy is differentiable, which is needed to compute the gradients (partial derivatives) used in training. %%T 35:57%%
2. It is a more specific measure of error: classification error says only right or wrong, not how right or wrong. %%T 38:04%%

> [!example] Worked example: error stays flat, loss improves
> The true major is DSC ([[COGS 109 Lecture 12 Slides.pdf#page=19|S19]]).
>
> | | Predicted probability | Classification error | Cross-entropy loss |
> | --- | --- | --- | --- |
> | Early training | 0.60 | 0 (correct) | 0.51 |
> | After training | 0.95 | 0 (correct) | 0.05 |
>
> Classification error only reports correct or incorrect, while cross-entropy loss rewards an increase in the true class's probability ([[COGS 109 Lecture 12 Slides.pdf#page=19|S19]]). A loss of 0 would mean the network gave the true class probability 1. %%T 40:20%%

## Class imbalance

Class imbalance means one outcome class is much rarer than the others; common in fraud, disease and loan default ([[COGS 109 Lecture 12 Slides.pdf#page=20|S20]]). If only 3.3% of people in a data set have cancer, a naive baseline that predicts nobody has cancer is 96.7% accurate while missing every cancer patient ([[COGS 109 Lecture 12 Slides.pdf#page=20|S20]]). %%T 42:26%% Three remedies ([[COGS 109 Lecture 12 Slides.pdf#page=20|S20]]):

### 1. Report the right evaluation metric

Recall and precision describe accuracy specifically for the people who actually have cancer ([[COGS 109 Lecture 12 Slides.pdf#page=21|S21]]). With TP, FP, TN and FN as the confusion-matrix counts (true/false positives and negatives):

- **Recall** (true positive rate) $=\dfrac{TP}{TP+FN}$: of the actual 1's, the fraction caught ([[COGS 109 Lecture 12 Slides.pdf#page=21|S21]]).
- **Precision** $=\dfrac{TP}{TP+FP}$: of the predicted 1's, the fraction that are actually 1 ([[COGS 109 Lecture 12 Slides.pdf#page=21|S21]]).

### 2. Give rare observations more weight

Logistic regression is fit by choosing the $\beta$s that maximize the likelihood ([[COGS 109 Lecture 12 Slides.pdf#page=22|S22]]):

$$\hat\beta = \arg\max_\beta L(\beta),\qquad L(\beta)=\prod_{i=1}^{n}p(x_i;\beta)^{y_i}\bigl(1-p(x_i;\beta)\bigr)^{1-y_i}$$ ([[COGS 109 Lecture 12 Slides.pdf#page=22|S22]])

$$\log L(\beta) = \sum_{i=1}^{n} w_i\left[y_i\log p(x_i) + (1-y_i)\log\bigl(1-p(x_i)\bigr)\right],\qquad w_k = \frac{n}{K\,n_k}$$ ([[COGS 109 Lecture 12 Slides.pdf#page=22|S22]])

$p(x_i;\beta)$ is the model's probability for observation $i$, $y_i$ its outcome, $w_i$ its weight, $n$ the total number of observations, $K$ the number of classes and $n_k$ the number in class $k$ ([[COGS 109 Lecture 12 Slides.pdf#page=22|S22]]). Taking the log turns the product into a sum. %%T 44:55%% A rare class has a small $n_k$, so it gets a larger weight and the fitted coefficients are tuned to predict the rare class more accurately. %%T 45:05%%

### 3. Resample the data

Add rows by randomly sampling and duplicating rare observations (bootstrapping), or create new points with SMOTE ([[COGS 109 Lecture 12 Slides.pdf#page=23|S23]]). SMOTE (Synthetic Minority Over-sampling Technique) picks a rare observation, finds its nearest neighbors and chooses a random point between the neighbors as an entirely new synthetic observation ([[COGS 109 Lecture 12 Slides.pdf#page=23|S23]]). It is available in Python through `imbalanced-learn` ([[COGS 109 Lecture 12 Slides.pdf#page=23|S23]]).

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> Classification NN A predicts p(COGS) = 0.5 while NN B predicts p(COGS) = 0.02. Both NN predict that the student is a MATH major (which is correct). Compare their classification error and cross-entropy loss: (A) Both are the same (B) Same classification error; B has lower cross-entropy loss (C) Same classification error; A has lower cross-entropy loss (D) B has lower error

> [!note]- Answer
> (B). Both are correct, so the classification error is 0 for both. B puts a very low probability on the wrong class, which implies a higher probability on MATH, so its cross-entropy loss is lower ([[COGS 109 Lecture 12 Slides.pdf#page=19|S19]]). %%T 49:10%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> A researcher measures sleep hours, daily screen time, and stress score for 500 students. She wants to predict which study strategy each student prefers: flashcards, practice tests, or rereading. Which models can be used? Select all that apply. (A) Multiple linear regression (B) Multiple logistic regression (binary outcome) (C) Multinomial logistic regression (D) Regression neural network (E) Classification neural network

> [!note]- Answer
> (C) and (E). The outcome has three classes, which needs a model for more than two classes ([[COGS 109 Lecture 12 Slides.pdf#page=4|S4]]); a classification neural network also classifies any number of classes ([[COGS 109 Lecture 12 Slides.pdf#page=14|S14]]). A binary model handles only two outcomes ([[COGS 109 Lecture 12 Slides.pdf#page=4|S4]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> A real estate analyst records square footage, number of bedrooms, and distance to downtown. She wants to predict each home's sale price (in dollars) and report how much each predictor adds to the price. Which of the following models can be used? (A) Multiple linear regression (B) Multiple logistic regression (binary outcome) (C) Multinomial logistic regression (D) Regression neural network (E) Classification neural network

> [!note]- Answer
> The outcome is a number, which rules out the classification models (B, C, E) ([[COGS 109 Lecture 12 Slides.pdf#page=5|S5]]), leaving (A) and (D). Whether either one reports how much each predictor adds is not covered, and no answer was given in class.
<!-- /poll -->

## Know for the exam

- [ ] Write the multinomial logistic regression model for more than two classes and explain how it extends the binary case ([[COGS 109 Lecture 12 Slides.pdf#page=3|S3]]).
- [ ] Calculate class probabilities from a classification neural network's raw outputs using softmax, and classify an observation ([[COGS 109 Lecture 12 Slides.pdf#page=3|S3]]).
- [ ] Explain why cross-entropy loss, rather than classification error, is used to fit classification models ([[COGS 109 Lecture 12 Slides.pdf#page=3|S3]]).
- [ ] Apply strategies for class imbalance in logistic regression ([[COGS 109 Lecture 12 Slides.pdf#page=3|S3]]). Learning goals tell you exactly what you will be tested on ([[COGS 109 Lecture 12 Slides.pdf#page=3|S3]]). **(instructor emphasis)**
- [ ] State what a classification network with no hidden layers is ([[COGS 109 Lecture 12 Slides.pdf#page=15|S15]]).
- [ ] Compare the two models on data needs and boundary shape ([[COGS 109 Lecture 12 Slides.pdf#page=16|S16]]).
- [ ] Compute recall and precision from a confusion matrix ([[COGS 109 Lecture 12 Slides.pdf#page=21|S21]]).
