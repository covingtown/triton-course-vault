# COGS 118A Lecture 10: Linear regression with least squares estimation

## What this lecture is about

Linear regression learns a function that predicts a numeric output (a label) from inputs, by choosing the weights that make the squared prediction errors on the training data as small as possible ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]], [[COGS 118A Lecture 10 Slides.pdf#page=19|S19]]). The loss is quadratic and convex, so the best weights have a closed-form analytic solution ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]). The same recipe handles a line, a polynomial and several input variables, because each of them is linear in the weights ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 10 Slides.pdf#page=30|S30]]).

## Where this fits: choosing among classifiers

Classification methods follow one another on a timeline from the 1980s to the 2020s: neural networks, kernel SVMs, boosting, random forests, linear SVMs, deep learning and large foundation models ([[COGS 118A Lecture 10 Slides.pdf#page=2|S2]]). An empirical comparison of many algorithms (Caruana and Niculescu-Mizil, ICML 2006) ranks them by mean performance across problems and metrics; it is informative, but by no means final ([[COGS 118A Lecture 10 Slides.pdf#page=3|S3]]). The table gives, for each of ten classifiers, the fraction of the time it ranked first through tenth. Boosting with a decision tree ranks first most often (0.580), then random forest (0.390); bagging with a decision tree is first only 0.030 of the time and the other classifiers are never first ([[COGS 118A Lecture 10 Slides.pdf#page=3|S3]]) %%T 2:00%% %%T 2:57%%. Those datasets date from 2006, before big data, so they are relatively small ([[COGS 118A Lecture 10 Slides.pdf#page=3|S3]]) %%T 3:17%%.

The course skills that frame this material ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]):

- know the basic concepts of training, validation and testing;
- know that a classification task has different classifier choices, and that no single classifier works best all the time ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]);
- given training data, know how to train to obtain the "optimal" classifier parameters ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]);
- know how to cross-validate to find the "best" hyper-parameters, compare learned classifiers and choose the best one ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]);
- complete the whole pipeline: collect data, pick classifiers, train and validate them, and report the optimal one ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]).

These skills are what the final project asks you to demonstrate ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]) %%T 3:44%%. Hyper-parameters (for example a decision tree's maximum depth) are not learned directly by training, so you search over them with cross-validation ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]) %%T 4:17%%. Boosting with a decision tree was strong in the comparison but not always best, which is why no single classifier wins everywhere ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]) %%T 10:12%%. Computation cost is not a concern for the project, though it matters later: a large model needs heavy GPU computing, while a simple classifier runs on a laptop ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]) %%T 10:44%%. Coding tools make it easy to turn ideas into action, but you still need to understand what training, overfitting, testing, cross-validation and an optimal parameter mean ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]) %%T 11:47%%.

## The basic model

Linear regression learns a linear function ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]):

$$f(\mathbf{x};\mathbf{w},b) = \mathbf{w}\cdot\mathbf{x} + b$$ ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]])

Here $\mathbf{w}\in\mathbb{R}^m$ is the weight vector, $b\in\mathbb{R}$ is the bias, and $\mathbf{x}\in\mathbb{R}^m$ is the input ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]).

The bias is folded into the weights: $W=(\mathbf{w},b)$, because $b$ can be viewed as a parameter in $W$ once a constant 1 is appended to every $\mathbf{x}$. The model then becomes $f(\mathbf{x};W)=W\cdot\mathbf{x}$ ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]).

For the one-input case, $f(x,W)=w_0+w_1x$ with $W=\begin{pmatrix}w_0\ w_1\end{pmatrix}$ and $\mathbf{x}_i=\begin{pmatrix}1\ x_i\end{pmatrix}$ ([[COGS 118A Lecture 10 Slides.pdf#page=5|S5]]). The leading 1 in $\mathbf{x}_i$ multiplies $w_0$, so $w_0$ plays the role of the bias $b$ ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]).

> [!definition] Why this is supervised
> The variable plotted on the y-axis is treated as a label: a truth to estimate and predict for new data. In the example, birthweight $y$ is predicted from estriol level $x$ ([[COGS 118A Lecture 10 Slides.pdf#page=19|S19]]).

## Least squares estimation

The weights are the ones that minimize the sum of squared errors over the training points ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]):

$$W^* = \arg\min_W \sum_i (\mathbf{x}_i^T W - y_i)^2$$ ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]])

$W^*$ is the best weight vector, $\mathbf{x}_i$ is the $i$-th input (with the leading 1), $y_i$ is its label, and $\mathbf{x}_i^TW$ is the prediction ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]).

### Derivation of the closed-form solution

Stack the inputs into a matrix $X$ and the labels into a vector $Y$ ([[COGS 118A Lecture 10 Slides.pdf#page=24|S24]]). Then:

1. Write the loss in matrix form ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]):
   $$W^* = \arg\min_W L(W) = (XW-Y)^T(XW-Y)$$
2. Expand it. $L(W)$ is a quadratic (convex) function with a closed-form solution ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]):
   $$L(W) = W^TX^TXW - W^TX^TY - Y^TXW + Y^TY$$
3. Set the derivative to zero ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]):
   $$\frac{dL(W)}{dW} = 2X^TXW - 2X^TY = 0$$
4. Solve for $W$ ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]):
   $$W^* = (X^TX)^{-1}X^TY$$ ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]).

The loss as a function of the weights is a bowl-shaped curve with a single marked minimum ([[COGS 118A Lecture 10 Slides.pdf#page=5|S5]]). Because the loss has one lowest point and a formula for it, no iterative search is needed: the solution is closed-form and analytic ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]). Two properties do the work: the function is convex and differentiable everywhere, so the solution is guaranteed to be the global optimum, and it is quadratic, so you can take the derivative and set it to zero ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]) %%T 18:45%%. In $XW$, the labels $Y$ and the inputs $X$ are known from the training data and only $W$ is unknown ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]) %%T 14:19%%.

The constant-1 trick also lets any feature (categorical, continuous, integer) be turned into one standard matrix form, so the same solution applies ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]) %%T 19:27%%. Drawing a line by hand gives no guarantee that it is optimal, and in high dimensions you cannot place a line or hyperplane by eye; the formula is guaranteed optimal for the squared-error definition ([[COGS 118A Lecture 10 Slides.pdf#page=10|S10]]) %%T 21:03%%. Note that the loss is built from squares of the differences: least squares ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]]) %%T 23:01%%.

### The algorithm in five steps

The running example fits a line through five points ([[COGS 118A Lecture 10 Slides.pdf#page=10|S10]]).

1. **Select a model**: $y = w_0 + w_1x$ ("for us right now, not always") ([[COGS 118A Lecture 10 Slides.pdf#page=6|S6]]).
2. **Put the data into matrix form**: $y = Xw$ ([[COGS 118A Lecture 10 Slides.pdf#page=7|S7]]).
3. **Solve for the weights in Python** ([[COGS 118A Lecture 10 Slides.pdf#page=8|S8]]):
   ```python
   from numpy.linalg import inv
   w=np.dot(inv(np.dot(np.transpose(X), X) ),np.dot(np.transpose(X),Y))
   ```
   This is the formula $W^*=(X^TX)^{-1}X^TY$ typed as code ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]), and it solves the regression problem in one line whether you use Python or another language ([[COGS 118A Lecture 10 Slides.pdf#page=8|S8]]) %%T 16:43%%. To simplify, the code names $A=(X^TX)$ first ([[COGS 118A Lecture 10 Slides.pdf#page=5|S5]]).
4. **Report the model**: plug the $w$ values into the model from step 1. For the example, $y = -0.145 + 0.725x$ ([[COGS 118A Lecture 10 Slides.pdf#page=9|S9]]).
5. **Visualize the model using model predictions**: plot the fitted line $\mathbf{w}^*$ over the data points ([[COGS 118A Lecture 10 Slides.pdf#page=10|S10]]).

> [!warning] Common confusion
> The matrix form is written as $y = Xw$ in step 2 and $y = Aw$ in later steps ([[COGS 118A Lecture 10 Slides.pdf#page=7|S7]], [[COGS 118A Lecture 10 Slides.pdf#page=9|S9]]). The matrix is the data matrix $X$ in the Python line. In the code on S5, `A` is a different object: $A=(X^TX)$ ([[COGS 118A Lecture 10 Slides.pdf#page=5|S5]]). Not explained in lecture why step 2 switches letters.

## More complex linear combinations

The basic line extends to two more forms ([[COGS 118A Lecture 10 Slides.pdf#page=15|S15]]).

| Form | Output | Input |
| --- | --- | --- |
| Univariate | $y = w_0 + w_1x_1$ | one variable ([[COGS 118A Lecture 10 Slides.pdf#page=30\|S30]]) |
| Polynomial | $y = w_0 + w_1x_1 + w_2x_1^2 + ... + w_qx_1^q$ | one variable raised to higher powers ([[COGS 118A Lecture 10 Slides.pdf#page=15\|S15]]) |
| Multivariate | $y = w_0 + w_1x_1 + w_2x_2 + ... + w_mx_m$ | several variables ([[COGS 118A Lecture 10 Slides.pdf#page=15\|S15]]) |

### Why they are all still linear regression

The estimation function is still linear in terms of $W$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]). Only the input vector changes, and $f(\mathbf{x};W)=W\cdot\mathbf{x}$ stays the same ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]):

- polynomial: $\mathbf{x}=(1, x, x^2, .., x^q)^T$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]);
- multivariate: $\mathbf{x}=(1, x_1, x_2, .., x_m)^T$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]).

The data matrix is $X=(\mathbf{x}_1,\mathbf{x}_2,...,\mathbf{x}_n)$, and the learning equations carry over unchanged ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]):

$$L(W) = W^TX^TXW - W^TX^TY - Y^TXW + Y^TY$$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]])

$$\frac{dL(W)}{dW} = 2X^TXW - 2X^TY = 0$$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]])

> [!warning] Common confusion
> "Linear" refers to the weights, not to the shape of the curve. A quadratic in $x$ is a curve, but $y=w_0+w_1x+w_2x^2$ is linear in $W$, so the same least squares solution applies ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 10 Slides.pdf#page=23|S23]], [[COGS 118A Lecture 10 Slides.pdf#page=24|S24]]).

### Polynomial linear regression

In polynomial regression, "polynomial" describes $x$ and "linear" describes $W$: the model is still $W\cdot\mathbf{x}$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]) %%T 24:35%%. A higher power of $x$ adds no difficulty in training because $Y$ and every $x$ are known constants in training and only the $W$ are unknown; adding powers of $x$ just augments the features into a higher-dimensional space and the solution keeps the same form ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]) %%T 26:41%% %%T 53:41%%.

The training set is $S_{training}=\{(x_i,y_i), i=1..n\}$, with input $x\in R$ and model parameters $\mathbf{w}=(w_0,w_1,...,w_d), w_i\in R$. The combination of terms has the input variable raised to an additional power for each subsequent term ([[COGS 118A Lecture 10 Slides.pdf#page=20|S20]]). The parameters are indexed up to $d$ and the output up to $q$ without relating them; this is not explained in lecture.

For the quadratic $f(x,W)=w_0+w_1x+w_2x^2$, the vectors are $W=(w_0,w_1,w_2)^T$ and $\mathbf{x}_i=(1,x_i,x_i^2)^T$, with $X=(\mathbf{x}_1,...,\mathbf{x}_n)^T$ and $Y=(y_1,...,y_n)^T$ ([[COGS 118A Lecture 10 Slides.pdf#page=24|S24]]). The loss, derivative and solution are the same as before ([[COGS 118A Lecture 10 Slides.pdf#page=25|S25]]).

> [!example] Worked example
> The training set is $\{(1,1),(3,1.9),(2,1.05),(5,4.1),(4,2.1)\}$ ([[COGS 118A Lecture 10 Slides.pdf#page=21|S21]]). Using $y=w_0+w_1x+w_2x^2$, each point gives one equation, for example $1.9 = w_0 + w_1\times 3 + w_2\times 9$ ([[COGS 118A Lecture 10 Slides.pdf#page=23|S23]]). In matrix form $Y=XW$ with ([[COGS 118A Lecture 10 Slides.pdf#page=23|S23]]):
>
> - $Y=(1,\ 1.9,\ 1.05,\ 4.1,\ 2.1)^T$
> - rows of $X$: $(1,1,1)$, $(1,3,9)$, $(1,2,4)$, $(1,5,25)$, $(1,4,16)$
>
> Each row of $X$ is $(1, x_i, x_i^2)$ for one point ([[COGS 118A Lecture 10 Slides.pdf#page=24|S24]]). Solving $W^*=(X^TX)^{-1}X^TY$ gives $(1.48,\ -0.67,\ 0.2321)^T$ ([[COGS 118A Lecture 10 Slides.pdf#page=23|S23]]).

### Multivariate linear regression

The input is $\mathbf{x}=(x_1,...,x_m)$ with $x_i\in R$, the parameters are $\mathbf{w}=(w_0,w_1,...,w_m)$, and the least squares fitting method is applied again ([[COGS 118A Lecture 10 Slides.pdf#page=27|S27]]). With two inputs, the fitted model is a plane in 3-D rather than a line ([[COGS 118A Lecture 10 Slides.pdf#page=27|S27]]). The extra inputs are just additional features describing each example, and the estimation stays exactly the same ([[COGS 118A Lecture 10 Slides.pdf#page=27|S27]]) %%T 38:57%%.

> [!example] Worked example
> The training set is $\{((1,0.5),1),((3,0.9),1.9),((2,1.0),1.05),((5,6.7),4.1),((4,2.5),2.1)\}$ and the model is $y=w_0+w_1x_1+w_2x_2$ ([[COGS 118A Lecture 10 Slides.pdf#page=28|S28]]). Each row of $X$ is $(1, x_1, x_2)$ ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]]), for example $(1, 3, 0.9)$ ([[COGS 118A Lecture 10 Slides.pdf#page=28|S28]]). Solving $W^*=(X^TX)^{-1}X^TY$ gives $(0.482,\ 0.2552,\ 0.338)^T$ ([[COGS 118A Lecture 10 Slides.pdf#page=28|S28]]).
>
> Solving a linear or multivariate regression problem comes down to putting the inputs and the labels into the right matrix forms $X$ and $Y$; one line of code then gives $W^*$ ([[COGS 118A Lecture 10 Slides.pdf#page=28|S28]]) %%T 41:44%%.

## Selecting a model by training error

The three fitted models, compared by training error $e_{training}(\mathbf{w}^*)$ ([[COGS 118A Lecture 10 Slides.pdf#page=29|S29]]):

| Model | Training error |
| --- | --- |
| Linear (one input) | 0.21 |
| Polynomial | 0.063 |
| Multivariate (two inputs) | 0.052 |

The same comparison appears in the polynomial example: the earlier linear model has $e_{training}(\mathbf{w}^*)=0.21$, against 0.063 for the polynomial ([[COGS 118A Lecture 10 Slides.pdf#page=21|S21]]). It also lists $e_{training}(\mathbf{w}_a)=9.62$ and $e_{training}(\mathbf{w}_b)=0.54$; what $\mathbf{w}_a$ and $\mathbf{w}_b$ are is not explained in lecture.

No formula for $e_{training}$ is given; it is a training error, a measure of how far the model's predictions fall from the labels on the training points, built from squared differences ([[COGS 118A Lecture 10 Slides.pdf#page=29|S29]]) %%T 46:40%%. Because every model has such an error, the three can be compared, and the multivariate model has the lowest training error ([[COGS 118A Lecture 10 Slides.pdf#page=29|S29]]) %%T 45:06%%.

> [!warning] Common confusion
> The smallest training error does not necessarily mean the best model, because you might overfit the training data ([[COGS 118A Lecture 10 Slides.pdf#page=29|S29]]) %%T 44:55%%. Higher polynomial degrees keep lowering the training loss, but a demo of different degrees shows almost no gain after the second degree, and very high degrees fit awkwardly and overfit; the real test is the testing stage, just as memorizing practice-exam answers does not mean you understand ([[COGS 118A Lecture 10 Slides.pdf#page=29|S29]]) %%T 52:07%%.

## Linear regression versus least squares

All three forms share the general form $Y = XW$, linear with respect to $W$, and the analytical solution $W^*=(X^TX)^{-1}X^TY$ ([[COGS 118A Lecture 10 Slides.pdf#page=30|S30]]).

> [!definition] Two different things
> Linear regression is the definition of the estimation function. Least squares estimation is the estimation method. Methods other than least squares can be used to solve the linear regression problem ([[COGS 118A Lecture 10 Slides.pdf#page=31|S31]]).

## Know for the exam

- [ ] Describe the skills listed for the course: training, validation and testing; no single best classifier; training for optimal parameters; cross-validation for hyper-parameters; comparing and choosing classifiers ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]])
- [ ] Explain why regression is supervised: the y-axis variable is the label ([[COGS 118A Lecture 10 Slides.pdf#page=19|S19]])
- [ ] Name the final-project skills: pick three classifiers, search hyper-parameters by cross-validation, and report the optimal classifier; be able to explain training, overfitting, testing and cross-validation ([[COGS 118A Lecture 10 Slides.pdf#page=4|S4]]) %%T 11:55%%
- [ ] Write the model $f(\mathbf{x};W)=W\cdot\mathbf{x}$ and explain how the bias is absorbed by appending a constant 1 ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]])
- [ ] Write the least squares objective $W^* = \arg\min_W \sum_i (\mathbf{x}_i^T W - y_i)^2$ ([[COGS 118A Lecture 10 Slides.pdf#page=13|S13]])
- [ ] Derive $W^*=(X^TX)^{-1}X^TY$ from $L(W)=(XW-Y)^T(XW-Y)$ ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]])
- [ ] List the five steps of the linear regression algorithm ([[COGS 118A Lecture 10 Slides.pdf#page=10|S10]])
- [ ] **(instructor emphasis)** Build $X$ and $Y$ for a polynomial or multivariate model from a small training set and state the solution formula; the homework tests whether you can put the data into the right form ([[COGS 118A Lecture 10 Slides.pdf#page=23|S23]], [[COGS 118A Lecture 10 Slides.pdf#page=28|S28]]) %%T 41:27%%
- [ ] Explain why polynomial and multivariate regression are still linear (linear in $W$), and why the $x$ terms are constants in training ([[COGS 118A Lecture 10 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 10 Slides.pdf#page=30|S30]]) %%T 53:41%%
- [ ] Explain why a convex, everywhere-differentiable quadratic loss guarantees a global optimum with a closed-form solution ([[COGS 118A Lecture 10 Slides.pdf#page=14|S14]]) %%T 18:45%%
- [ ] **(instructor emphasis)** Explain why the lowest training error does not necessarily mean the best model ([[COGS 118A Lecture 10 Slides.pdf#page=29|S29]]) %%T 44:55%%
- [ ] Distinguish linear regression (the estimation function) from least squares estimation (the method) ([[COGS 118A Lecture 10 Slides.pdf#page=31|S31]])
