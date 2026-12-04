# COGS 118A Lecture 09: Regression and Robust Estimation

## What this lecture is about

Linear regression is the first place where the vector and matrix calculus of the earlier lectures pays off: a fitting problem written as a sum over samples collapses into one matrix expression, and one derivative gives the best model in a single step ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]). You start from a small example (predicting birthweight from a mother's estriol level), turn the question of which line fits best into a numeric loss, and then arrive at the least squares solution $W^* = (X^TX)^{-1}X^TY$ ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]). The goal is that you can write that training step in one or two lines of code yourself, rather than only calling a toolbox. %%T 13:16%% The title also promises robust estimation, but the material ends with the least squares solution, so that part is left out ([[COGS 118A Lecture 09 Slides.pdf#page=1|S1]]). %%T 1:15:34%%

## Norms: measuring a vector's size

For a vector $\mathbf{a} = (a_1, a_2, ..., a_n),\ a_i \in \mathbb{R}$, two norms matter ([[COGS 118A Lecture 09 Slides.pdf#page=4|S4]]):

$$||\mathbf{a}||_2 = \sqrt{\sum_{i=1}^{n} a_i^2} \qquad ||\mathbf{a}||_2^2 = \sum_{i=1}^{n} a_i^2 \qquad ||\mathbf{a}||_1 = \sum_{i=1}^{n} |a_i|$$
([[COGS 118A Lecture 09 Slides.pdf#page=4|S4]])

Here $a_i$ is the $i$-th component of $\mathbf{a}$ and $n$ is its number of components ([[COGS 118A Lecture 09 Slides.pdf#page=4|S4]]). The L2 norm squares the components, sums them and takes the square root; the L1 norm just sums the absolute values of the components. %%T 13:53%%

A norm is a non-negative real number (a scalar) that measures a vector's "length" (magnitude); L2 is the usual choice ([[COGS 118A Lecture 09 Slides.pdf#page=5|S5]]). In machine learning you use it in two ways: to normalize an input vector, or as a regularization term on the model parameters to prevent overfitting ([[COGS 118A Lecture 09 Slides.pdf#page=5|S5]]).

The two norms have different shapes. All vectors with $||\mathbf{a}||_2 = r$ lie on a circle of radius $r$; all vectors with $||\mathbf{a}||_1 = r$ lie on a diamond with corners at distance $r$ from the origin ([[COGS 118A Lecture 09 Slides.pdf#page=4|S4]]). %%T 14:24%% L2 amplifies errors, while L1 is more resistant to outliers. %%T 15:14%%

## Vector and matrix calculus: why bother

Writing a learning problem with vectors and matrices gives one canonical form that generic algorithms (neural networks, decision trees, nearest neighbors, boosting, logistic regression) can accept, and makes training, evaluating, scaling up and transferring much easier ([[COGS 118A Lecture 09 Slides.pdf#page=6|S6]]). The way to master it is to think of the scalar case first; derivatives with respect to a scalar and a vector then give you the leverage to optimize and train models ([[COGS 118A Lecture 09 Slides.pdf#page=7|S7]]).

Inputs and model parameters are both vectors in high-dimensional space, and vector operations let you train, estimate and predict in a way that scales ([[COGS 118A Lecture 09 Slides.pdf#page=8|S8]]). The dot product and the angle between two vectors are:

$$\langle \mathbf{a}, \mathbf{b} \rangle \equiv \mathbf{a} \cdot \mathbf{b} \equiv \mathbf{a}^T\mathbf{b} \equiv a_1b_1 + a_2b_2 + a_3b_3 \qquad \cos(\theta) = \frac{\langle \mathbf{a}, \mathbf{b} \rangle}{||\mathbf{a}||_2 \times ||\mathbf{b}||_2}$$
([[COGS 118A Lecture 09 Slides.pdf#page=8|S8]])

where $\mathbf{a}, \mathbf{b}$ are 3-component vectors and $\theta$ is the angle between them ([[COGS 118A Lecture 09 Slides.pdf#page=8|S8]]). Much of modern AI computation is exactly this kind of dot product between data and a learned model, which measures their similarity. %%T 2:12%%

### The derivative table you need

Matrix-derivative identities come from a standard table. The table comes in two layouts; in the denominator layout (result is a column vector) the rows you use are ([[COGS 118A Lecture 09 Slides.pdf#page=2|S2]], [[COGS 118A Lecture 09 Slides.pdf#page=25|S25]]):

| Condition | Expression | Result (denominator layout) |
| --- | --- | --- |
| $\mathbf{a}$ is not a function of $\mathbf{x}$ | $\frac{\partial(\mathbf{a}\cdot\mathbf{x})}{\partial \mathbf{x}} = \frac{\partial(\mathbf{x}\cdot\mathbf{a})}{\partial \mathbf{x}} = \frac{\partial \mathbf{a}^T\mathbf{x}}{\partial \mathbf{x}} = \frac{\partial \mathbf{x}^T\mathbf{a}}{\partial \mathbf{x}}$ | $\mathbf{a}$ [[COGS 118A Lecture 09 Slides.pdf#page=2\|S2]] |
| $\mathbf{A}$ not a function of $\mathbf{x}$, $\mathbf{A}$ symmetric | $\frac{\partial \mathbf{x}^T\mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$ | $2\mathbf{A}\mathbf{x}$ [[COGS 118A Lecture 09 Slides.pdf#page=2\|S2]] |

The full table also has rows for $\frac{\partial \mathbf{b}^T\mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$, for non-symmetric $\mathbf{A}$, and for second derivatives ([[COGS 118A Lecture 09 Slides.pdf#page=2|S2]]).

The trick for remembering them is to reduce to the scalar case and then match dimensions. %%T 11:09%% For example, $\mathbf{x}^T\mathbf{A}\mathbf{x}$ is the vector version of $a x^2$, whose derivative is $2ax$, and that is the $2\mathbf{A}\mathbf{x}$ in the table. %%T 11:40%% Always check dimensions: if $\mathbf{A}$ is $3 \times 3$ and $\mathbf{x}$ is $3 \times 1$, then $\mathbf{y} = \mathbf{A}\mathbf{x}$ is $3 \times 1$ and its derivative with respect to $\mathbf{x}$ is $3 \times 3$. A dot product $\mathbf{a}\cdot\mathbf{x}$ is a scalar, and its derivative with respect to a $3 \times 1$ vector $\mathbf{x}$ is $3 \times 1$. %%T 5:00%% %%T 7:12%% ([[COGS 118A Lecture 09 Slides.pdf#page=2|S2]])

## Why derivatives: a closed-form optimum

For a convex function that is everywhere differentiable, the best parameter is where the derivative is zero ([[COGS 118A Lecture 09 Slides.pdf#page=18|S18]]):

$$\left.\frac{\partial L(w)}{\partial w}\right|_{w^*} = 0$$
([[COGS 118A Lecture 09 Slides.pdf#page=18|S18]])

$L(w)$ is the loss as a function of the parameter $w$ and $w^*$ is the optimal value ([[COGS 118A Lecture 09 Slides.pdf#page=18|S18]]). An analytical (closed) form is a direct solution $w^* = q(X, Y)$, where $X$ and $Y$ are your training data with their ground-truth labels: you get the model in one shot, with no iterations ([[COGS 118A Lecture 09 Slides.pdf#page=18|S18]]).

> [!definition]
> **Analytical (closed) form:** a direct formula for the optimal parameter in terms of the training data, needing no iterations ([[COGS 118A Lecture 09 Slides.pdf#page=18|S18]]).

## The regression problem: birthweight from estriol

You want to predict a baby's birthweight from the mother's estriol level. Five training pairs $(x, y)$ are given, with estriol in mg/24h and birthweight in g/1000 ([[COGS 118A Lecture 09 Slides.pdf#page=9|S9]]):

| Estriol x | 1 | 3 | 2 | 5 | 4 |
| --- | --- | --- | --- | --- | --- |
| Birthweight y | 1 | 1.9 | 1.05 | 4.1 | 2.1 |

This is regression, not classification, because you are predicting a continuous value (the weight) rather than deciding a class (such as overweight or not). %%T 17:18%% ([[COGS 118A Lecture 09 Slides.pdf#page=9|S9]])

### Which line is better?

Two candidate lines, $\mathbf{w}_a$ (sloping down) and $\mathbf{w}_b$ (sloping up through the data), are compared; $\mathbf{w}_b$ is the preferred model ([[COGS 118A Lecture 09 Slides.pdf#page=12|S12]]). Eyeballing works in one dimension, but it gives no guarantee that a line is the best, and it cannot be done by hand with ten or a hundred input dimensions. So the intuition has to become a mathematical criterion. %%T 22:07%%

The criterion is the training error. With $S_{training} = \{(x_i, y_i), i = 1..n\}$ and the five data points above ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]]):

- For $\mathbf{w}_a = (w_0, w_1) = (1, -0.5)$: $e_{training}(\mathbf{w}_a) = \frac{1}{5}\sum_{i=1}^{5}(y_i - (1 - 0.5x_i))^2 = 9.62$ ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]]).
- For $\mathbf{w}_b = (w_0, w_1) = (1, 0.5)$: $e_{training}(\mathbf{w}_b) = \frac{1}{5}\sum_{i=1}^{5}(y_i - (1 + 0.5x_i))^2 = 0.54$ ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]]).

Here $w_0$ is the intercept, $w_1$ the slope, $x_i, y_i$ the $i$-th training pair, and the $\frac{1}{5}$ averages over the five samples ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]]). Because $e_{training}(\mathbf{w}_b) < e_{training}(\mathbf{w}_a)$, $\mathbf{w}_b$ is better ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]]).

Each error is squared because a point above the line is as bad as a point below it; this is not classification, so the sign of the error carries no meaning. %%T 26:20%% The key benefit is that training losses of different candidate $\mathbf{w}$'s are directly comparable, so in principle you could search all $\mathbf{w}$ for the best. %%T 31:56%% But $\mathbf{w}_b$ is not the best; the goal is the optimal $\mathbf{w}^* = (w_0, w_1)^*$ ([[COGS 118A Lecture 09 Slides.pdf#page=17|S17]]):

$$\mathbf{w}^* = \arg_{\mathbf{w}} \min e_{training}(\mathbf{w}) = \frac{1}{5}\sum_{i=1}^{5}(y_i - (w_0 + w_1 \times x_i))^2$$
([[COGS 118A Lecture 09 Slides.pdf#page=17|S17]])

Symbols are as above; $\mathbf{w}^*$ is the line that minimizes the training error ([[COGS 118A Lecture 09 Slides.pdf#page=17|S17]]). Drawing it by hand will not land exactly on $\mathbf{w}^*$, so you need a method. %%T 35:23%%

> [!warning] Common confusion
> A line that looks good is not shown to be the best line. Better than a rival ($\mathbf{w}_b$ beats $\mathbf{w}_a$) is different from optimal ($\mathbf{w}^*$) ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]], [[COGS 118A Lecture 09 Slides.pdf#page=17|S17]]).

## The linear regression model

Linear regression learns a linear function ([[COGS 118A Lecture 09 Slides.pdf#page=19|S19]]):

$$f(\mathbf{x}; \mathbf{w}, b) = \langle \mathbf{w}, \mathbf{x} \rangle + b = \mathbf{w}\cdot\mathbf{x} + b = \mathbf{w}^T\mathbf{x} + b$$
([[COGS 118A Lecture 09 Slides.pdf#page=19|S19]])

with $\mathbf{x} \in \mathbb{R}^m$, $\mathbf{w} \in \mathbb{R}^m$ and $b \in \mathbb{R}$; $\mathbf{w}$ holds the weights and $b$ is the bias ([[COGS 118A Lecture 09 Slides.pdf#page=19|S19]]). The job is to find the best $\mathbf{w}$ and $b$ for prediction; once learned, the function is easy to compute ([[COGS 118A Lecture 09 Slides.pdf#page=19|S19]]).

**The bias trick.** Define $W = (\mathbf{w}, b)$: $b$ is just another parameter in $W$ when a constant 1 is appended to every $\mathbf{x}$ ([[COGS 118A Lecture 09 Slides.pdf#page=19|S19]]). In the one-input example, $w_0 + w_1 x$ is $w_0$ times a constant feature of 1 plus $w_1$ times $x$, and every sample shares that constant feature ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]). %%T 39:25%% Augmenting each input with the constant 1 lets you treat the bias as a generic weight on a feature. %%T 55:25%% %%T 56:05%%

## Least squares: from sum to matrix

For the one-input model, $f(x, W) = w_0 + w_1 x$ with ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]):

$$W = \begin{pmatrix} w_0 \\ w_1 \end{pmatrix} \qquad \mathbf{x}_i = \begin{pmatrix} 1 \\ x_i \end{pmatrix} \qquad W^* = \arg\min_W \sum_i (\mathbf{x}_i^T W - y_i)^2$$
([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]])

Stack the samples: $X = (\mathbf{x}_1, ..., \mathbf{x}_n)^T$ and $Y = (y_1, ..., y_n)^T$ ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]). Then the sum collapses to:

$$W^* = \arg\min_W L(W) = (XW - Y)^T(XW - Y)$$
([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]])

$L(W)$ is the total squared error, $XW$ the vector of predictions and $Y$ the vector of labels ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]). Why this works: $XW - Y$ is a column vector with one error per sample; multiplying its transpose by itself sums the squared errors. %%T 52:03%% This is the trick that turns a long summation into one succinct matrix expression, and the loss is everywhere differentiable in $W$. %%T 53:17%% %%T 58:26%%

For the five-point example ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]):

$$Y = XW,\quad Y = \begin{pmatrix} 1 \\ 1.9 \\ 1.05 \\ 4.1 \\ 2.1 \end{pmatrix},\quad X = \begin{pmatrix} 1, 1 \\ 1, 3 \\ 1, 2 \\ 1, 5 \\ 1, 4 \end{pmatrix},\quad W = \begin{pmatrix} w_0 \\ w_1 \end{pmatrix}$$
([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]])

The first column of $X$ is the constant 1 for the bias and the second holds the estriol values ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]). %%T 43:09%%

## Solving for $W^*$

The optimal $W$ is where the derivative of the loss is zero, so you differentiate $L(W)$ ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]) with respect to $W$ using the matrix-calculus table ([[COGS 118A Lecture 09 Slides.pdf#page=18|S18]], [[COGS 118A Lecture 09 Slides.pdf#page=25|S25]]). The loss $L(W)$ is a scalar and $W$ is a vector, so its derivative with respect to $W$ is a vector shaped like $W$ (here $2 \times 1$), not a scalar. %%T 59:26%% ([[COGS 118A Lecture 09 Slides.pdf#page=25|S25]])

Only $W$ is unknown; $X$ and $Y$ are the given data. Expanding $(XW - Y)^T(XW - Y)$ gives terms that each match a row of the table, with $W$ playing the role of $\mathbf{x}$, $X^TX$ the role of $\mathbf{A}$ and $X^TY$ the role of $\mathbf{a}$; a term without $W$ has derivative 0. %%T 1:03:17%% %%T 1:07:39%% ([[COGS 118A Lecture 09 Slides.pdf#page=25|S25]]) The intermediate steps are not written out; the result is:

$$W^* = (X^TX)^{-1}X^TY$$
([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]])

$X$ and $Y$ are the stacked inputs and labels defined above and $W^*$ is the optimal weight vector ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]). In the example $X$ is $5 \times 2$, so $X^TX$ is $2 \times 2$, a square matrix. %%T 1:10:11%% The solution exists unless the data points are degenerate. %%T 56:34%% ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]])

In Python this is one line: `from numpy.linalg import inv`, then `W* = np.dot(inv(np.dot(np.transpose(X), X)), np.dot(np.transpose(X), Y))` ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]).

> [!example] Worked example
> For the birthweight data, $W^* = (X^TX)^{-1}X^TY$ gives $W = (-0.145, 0.725)^T$, so the fitted line $f(x, W) = w_0 + w_1 x$ is $y = -0.145 + 0.725x$ ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]], [[COGS 118A Lecture 09 Slides.pdf#page=22|S22]]).

What you keep after training is the parameters $W$; different data sets give different training logs, but the parameters are what you are after. %%T 3:21%% %%T 3:37%% ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]])

## Know for the exam

- [ ] Write the L2 norm, the squared L2 norm and the L1 norm of a vector, and describe their shapes (circle vs. diamond) ([[COGS 118A Lecture 09 Slides.pdf#page=4|S4]]).
- [ ] State two uses of a norm in machine learning ([[COGS 118A Lecture 09 Slides.pdf#page=5|S5]]).
- [ ] Use the denominator-layout rows for $\frac{\partial \mathbf{a}^T\mathbf{x}}{\partial \mathbf{x}}$ and $\frac{\partial \mathbf{x}^T\mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$, and check dimensions ([[COGS 118A Lecture 09 Slides.pdf#page=2|S2]]).
- [ ] Compare two candidate lines by their training error, and explain why a rival being better is not the same as being optimal ([[COGS 118A Lecture 09 Slides.pdf#page=15|S15]], [[COGS 118A Lecture 09 Slides.pdf#page=17|S17]]).
- [ ] Explain how the bias becomes a weight on a constant feature 1 ([[COGS 118A Lecture 09 Slides.pdf#page=19|S19]]).
- [ ] Write the least squares loss as $(XW - Y)^T(XW - Y)$ and build $X$ and $Y$ for a data set ([[COGS 118A Lecture 09 Slides.pdf#page=22|S22]], [[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]).
- [ ] Write the least squares training step $W^* = (X^TX)^{-1}X^TY$ as one or two lines of code **(instructor emphasis)** ([[COGS 118A Lecture 09 Slides.pdf#page=24|S24]]). %%T 13:16%%
