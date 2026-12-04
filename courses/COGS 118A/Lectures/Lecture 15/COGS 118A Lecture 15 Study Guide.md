# COGS 118A Lecture 15: Support Vector Machine (Linear and Non-linear Kernels)

## What this lecture is about

A linear classifier can reach zero training error in many different places, so training error alone cannot say which decision boundary to pick ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]). The support vector machine (SVM) adds a second goal: a wide empty buffer around the boundary, called the margin, which makes the classifier robust ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]). Maximizing the margin turns out to mean making $\|\mathbf{w}\|$ small, and that term acts as a regularizer ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]], [[COGS 118A Lecture 15 Slides.pdf#page=9|S9]]). The result is a convex loss, the hinge loss plus the margin term, that gradient descent can minimize, and it ends up as a linear classifier that predicts exactly like logistic regression ([[COGS 118A Lecture 15 Slides.pdf#page=23|S23]]). Only slides S1 to S28 were lectured; S29 (duality) and cross-validation were not covered.

## Midterm II logistics

Midterm II is Thursday 11/19/2026, 3:30PM-4:50PM, in Center Hall Room 115. It is open book (as many printed pages and cheat sheets as you want), but ChatGPT-style AI question-answering tools, laptops and smartphones are not allowed. It covers material up to Tuesday's (11/17/2026) lecture. A study guide and a practice exam have been provided ([[COGS 118A Lecture 15 Slides.pdf#page=2|S2]]). %%T 0:00%% %%T 0:25%%

## Why a margin? Two goals, not one

Training data: $S=\{(\mathbf{x}_1,y_1),\dots,(\mathbf{x}_n,y_n)\}$ with $\mathbf{x}_i\in\mathbb{R}^m$ and $y_i\in\{-1,+1\}$. The classifier predicts $\mathrm{sign}[\mathbf{w}\cdot\mathbf{x}_i+b]$ ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]).

If you only minimize the 0/1 training loss, several different $(\mathbf{w},b)$ give exactly the same loss of 0. Any boundary that separates the positives from the negatives is "equally good" by this measure ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]). %%T 6:07%% Yet intuition says to put the boundary in the middle, not hugging one class: if you must separate infants from elderly people, you would not pick a line right next to one group ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]). %%T 7:07%%

So the SVM has two criteria ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]):

1. Place the boundary so the training loss is minimal (0 in the separable case). ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]])
2. Also create a "no-man's land" around the boundary that is as wide as possible, to obtain robustness in classification. This is a regularization. ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]])

A wide no-man's land means a small perturbation of a sample will not push it to the other side. %%T 12:27%% These two terms, a direct loss and a regularization term, are part of nearly all machine-learning training. (instructor emphasis) %%T 14:18%% %%T 15:23%%

> [!definition]
> **Margin / no-man's land**: the empty zone between the two planes $\mathbf{w}^T\mathbf{x}+b=-1$ and $\mathbf{w}^T\mathbf{x}+b=+1$, with the decision boundary in the middle ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]). It is only implicit: it is not a separate region the classifier treats differently. %%T 16:50%%

> [!warning] Common confusion
> A sample that lands inside the margin is still classified by the usual rule, the side of the boundary it falls on. The margin is only an extra requirement used during training; at prediction time it is forgotten ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]]). %%T 16:36%% %%T 1:00:26%%

### Why margin? (link to generalization)

Generalization is tied to the margin through a bound on the testing error ([[COGS 118A Lecture 15 Slides.pdf#page=9|S9]]):

$$e_{testing}\le e_{training}+\sqrt{\frac{h(\log(2n/h+1))-\log(\eta/4)}{n}}$$ ([[COGS 118A Lecture 15 Slides.pdf#page=9|S9]])

Here $e_{testing}$ and $e_{training}$ are the testing and training errors and $n$ is the number of training samples. The symbols $h$ and $\eta$ are not defined anywhere here. How the square-root term relates to $\|\mathbf{w}\|^2$ is posed as an open question, to be taken up in the next lecture (not explained here). [[COGS 118A Lecture 15 Slides.pdf#page=9|S9]] %%T 41:49%%

"Regularization" is the term used to prevent overfitting, and the margin is one way researchers regularize a classifier ([[COGS 118A Lecture 15 Slides.pdf#page=9|S9]]). The same idea is written as: testing error $\le$ training error $+$ a bound on generalization, where the bound plays the role of the regularization term ([[COGS 118A Lecture 15 Slides.pdf#page=10|S10]]).

## Computing the margin width (worked derivation)

This is the key step for connecting "wide margin" to "small $\mathbf{w}$" ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]).

Setup: $\mathbf{x}^-$ is a point on the negative plane and $\mathbf{x}^+$ is the point on the positive plane reached by moving along $\mathbf{w}$. ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])

1. $\mathbf{w}^T\mathbf{x}^-+b=-1$ ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])
2. $\mathbf{x}^+=\mathbf{x}^-+\lambda\mathbf{w}$ ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])
3. $\mathbf{w}^T\mathbf{x}^++b=+1$ ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])
4. The margin is $M=\|\mathbf{x}^+-\mathbf{x}^-\|_2=\|\lambda\mathbf{w}\|_2\in\mathbb{R}$, and $M=|\lambda\mathbf{w}|$. ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])
5. $\lambda=\dfrac{2}{\mathbf{w}^T\mathbf{w}}$ with $\lambda\in\mathbb{R}$, and $\|\mathbf{w}\|_2=\sqrt{\mathbf{w}^T\mathbf{w}}$. ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])
6. Putting these together: $M=\|\lambda\mathbf{w}\|_2=\dfrac{2\sqrt{\mathbf{w}^T\mathbf{w}}}{\mathbf{w}^T\mathbf{w}}=\dfrac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}$, which is $\dfrac{2}{\|\mathbf{w}\|_2}$ (the L2 norm, i.e. the magnitude of $\mathbf{w}$). ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]])

Symbols: $\mathbf{w}$ is the weight vector, $b$ the bias, $\mathbf{x}^+$ and $\mathbf{x}^-$ the two points above, $\lambda$ a real-valued scalar, $M$ the margin ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]). The derivation of $\lambda$ itself is not shown. [[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]

> [!warning] Common confusion
> $\mathbf{w}$ is by no means a unit vector ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]). If it were always length 1, the margin $2/\|\mathbf{w}\|_2$ would never change, and you could not make it wider. %%T 19:03%%

### Margin and $\|\mathbf{w}\|$ move in opposite directions

The margin is **inverse** to the magnitude of $\mathbf{w}$: the greater $\|\mathbf{w}\|_2$, the smaller the margin; the smaller $\|\mathbf{w}\|_2$, the greater the margin. (instructor emphasis) ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]) %%T 20:40%%

The example on S4 ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]):

| Boundary ([[COGS 118A Lecture 15 Slides.pdf#page=4\|S4]]) | $\|\mathbf{w}\|_2$ | Margin $2/\|\mathbf{w}\|_2$ ([[COGS 118A Lecture 15 Slides.pdf#page=5\|S5]]) | No-man's land |
| --- | --- | --- | --- |
| $(\mathbf{w}_2,b_2)$, red, in the middle | 0.1 | $2/0.1=20$ | wide ([[COGS 118A Lecture 15 Slides.pdf#page=5\|S5]]) |
| $(\mathbf{w}_3,b_3)$, purple, hugging a class | 65.0 | $2/65.0\approx 0.03$ | relatively small ([[COGS 118A Lecture 15 Slides.pdf#page=4\|S4]]) |

The numbers are illustrative only; they show the direction of the effect. [[COGS 118A Lecture 15 Slides.pdf#page=4|S4]] %%T 19:41%% Both boundaries have zero training loss, so only the margin separates them ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]).

> [!example] Worked example: how large can the margin get?
> To increase the margin you shrink $\|\mathbf{w}\|$ (poll choice B, infinitely small magnitude), not make it a unit vector or huge ([[COGS 118A Lecture 15 Slides.pdf#page=6|S6]]). But $\mathbf{w}$ cannot shrink without limit: as you widen the margin you eventually hit training samples, and past that point you could no longer classify them. So the best margin is the widest one reached just before touching samples. [[COGS 118A Lecture 15 Slides.pdf#page=7|S7]] %%T 22:19%% %%T 22:45%% The search is like growing the boundary outward until it hits a positive or negative sample, then keeping the widest street. %%T 31:49%%

## Turning two goals into one minimization (separable case)

Maximizing $\dfrac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}$ is equivalent to minimizing $\mathbf{w}^T\mathbf{w}=\|\mathbf{w}\|^2$ ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]]). This matters because the loss is a minimization and the margin is a maximization; since the margin is inverse to $\|\mathbf{w}\|$, both become minimizations and can be combined. Squaring just makes the formulation easier to derive. %%T 23:32%% %%T 24:03%%

The separable-case problem ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]], [[COGS 118A Lecture 15 Slides.pdf#page=8|S8]]):

$$\arg\min_{\mathbf{w}}\ \tfrac12\|\mathbf{w}\|^2\qquad\text{subject to}\quad y_i(\mathbf{w}^T\mathbf{x}+b)-1\ge 0$$ ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]])

Symbols: $y_i\in\{-1,+1\}$ is the ground-truth label, $\mathbf{w}^T\mathbf{x}+b=\mathbf{w}\cdot\mathbf{x}+b$ is the logit, and $y_i(\mathbf{w}\cdot\mathbf{x}_i+b)$ is the logit times the label ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]], [[COGS 118A Lecture 15 Slides.pdf#page=8|S8]]).

The single constraint does two jobs ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]]):

- $y_i(\mathbf{w}\cdot\mathbf{x}_i+b)>0$ means the sample is on the correct side of the decision boundary (correctly classified). ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]])
- $y_i(\mathbf{w}\cdot\mathbf{x}_i+b)\ge 1$ means in addition it is outside the no-man's land. ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]])

Example: a positive sample $\mathbf{x}_{20}$ with $\mathbf{w}\cdot\mathbf{x}_{20}+b=5.5$ and $y_{20}=+1$ gives $5.5>1$. A negative sample with logit $-5$ and $y=-1$ gives $(-1)(-5)=5>1$. Multiplying by $y$ turns a very negative logit for a negative sample into a large positive value ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]]). %%T 26:59%%

This version only works when the data are separable, i.e. zero training error is attainable ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]]). %%T 33:32%%

## The non-separable case: soft margin

When positives and negatives overlap, no line gives zero training error. The first attempt is to minimize two things at once, $\mathbf{w}\cdot\mathbf{w}$ and the number of misclassified samples: ([[COGS 118A Lecture 15 Slides.pdf#page=10|S10]])

$$\arg\min_{\mathbf{w}}\ C\times(\#\,training\ errors)+\tfrac12\|\mathbf{w}\|^2$$ ([[COGS 118A Lecture 15 Slides.pdf#page=10|S10]])

where $C$ is the tradeoff parameter, $C\times(\#training\ errors)$ is the training error term and $\tfrac12\|\mathbf{w}\|^2$ is the generalization / regularization term. This approach is doable but not ideal ([[COGS 118A Lecture 15 Slides.pdf#page=10|S10]]) Counting errors is the 0/1 loss, which has the zero-gradient problem below ([[COGS 118A Lecture 15 Slides.pdf#page=20|S20]]).

### Slack and the hinge loss

Each sample that violates the margin gets a **slack** $\varepsilon_i\ge 0$, the amount it must be pushed back to the correct side and out of the no-man's land ([[COGS 118A Lecture 15 Slides.pdf#page=11|S11]]). %%T 44:27%% The problem becomes ([[COGS 118A Lecture 15 Slides.pdf#page=11|S11]]):

$$\arg\min_{\mathbf{w}}\ \tfrac12\|\mathbf{w}\|^2+C\times\sum_{i=1}^{n}\varepsilon_i,\quad \varepsilon_i\ge 0,\ \forall i$$ ([[COGS 118A Lecture 15 Slides.pdf#page=11|S11]])

$$\text{subject to:}\quad y_i\times(\mathbf{w}^T\mathbf{x}_i+b)\ge 1-\varepsilon_i$$ ([[COGS 118A Lecture 15 Slides.pdf#page=11|S11]])

This is the same as ([[COGS 118A Lecture 15 Slides.pdf#page=11|S11]]):

$$\arg\min_{\mathbf{w},b}\ \tfrac12\|\mathbf{w}\|^2+C\times\sum_{i=1}^{n}\max\big(0,\,1-y_i(\mathbf{w}^T\mathbf{x}_i+b)\big)=\arg\min_{\mathbf{w},b}\ \tfrac12\|\mathbf{w}\|^2+C\times\sum_{i=1}^{n}\big(1-y_i(\mathbf{w}^T\mathbf{x}_i+b)\big)_+$$ ([[COGS 118A Lecture 15 Slides.pdf#page=11|S11]])

Symbols: $\varepsilon_i$ is the slack of sample $i$; $C$ is the hyperparameter that balances training loss and regularization; $(\cdot)_+$ is $\max(0,\cdot)$ ([[COGS 118A Lecture 15 Slides.pdf#page=8|S8]], [[COGS 118A Lecture 15 Slides.pdf#page=11|S11]]).

**Hinge loss**: $(1-v)_+=\max(0,1-v)$ with $v=y_i(\mathbf{w}\cdot\mathbf{x}_i+b)$, the logit times the ground-truth label ([[COGS 118A Lecture 15 Slides.pdf#page=8|S8]]).

- If $v\ge 1$, the loss is 0: the sample $\mathbf{x}_i$ is correctly classified **and** out of the no-man's land. ([[COGS 118A Lecture 15 Slides.pdf#page=8|S8]])
- Otherwise the sample incurs a penalty, even if it is on the correct side but has sneaked into the no-man's land. %%T 39:54%% %%T 40:15%%

The first term $\tfrac12\|\mathbf{w}\|^2$ is the regularizer, and the hinge sum is not the exact training loss, because it also penalizes correctly classified samples inside the margin ([[COGS 118A Lecture 15 Slides.pdf#page=8|S8]]). %%T 40:54%%

> [!definition]
> **C**: a hyperparameter that balances training loss against regularization ([[COGS 118A Lecture 15 Slides.pdf#page=8|S8]]). A larger $C$ pushes toward less training error; a smaller $C$ favors a wider margin. %%T 39:02%% $C$ is typically chosen by cross-validation ([[COGS 118A Lecture 15 Slides.pdf#page=24|S24]]). (Cross-validation itself was not covered.) You will search for $C$ in the final project. %%T 1:01:06%%

### A homely analogy for the margin penalty

Under the plain 0/1 rule, a correct sample is simply fine, like getting a B+ earns a nice dinner. Under the hinge rule, being correct is not enough: you must be correct and comfortably outside the margin, or you pay a penalty, like a parent now demanding an A. %%T 54:50%%

## Three loss functions, from hard to soft

Loss functions run from hard to half-hard to soft, all as functions of $y_i(\mathbf{w}^T\mathbf{x}_i+b)$ ([[COGS 118A Lecture 15 Slides.pdf#page=20|S20]], [[COGS 118A Lecture 15 Slides.pdf#page=22|S22]]):

| Loss | Training objective | Gradient | Used in |
| --- | --- | --- | --- |
| 0/1 loss ([[COGS 118A Lecture 15 Slides.pdf#page=20\|S20]]) | $\sum_i \mathbf{1}(y_i\ne sign(\mathbf{w}^T\mathbf{x}_i+b))$ | zero almost everywhere, not differentiable: no gradient feedback | the most direct loss, but the hardest to minimize |
| Soft (logistic) loss ([[COGS 118A Lecture 15 Slides.pdf#page=21\|S21]]) | $\sum_{i=1}^{n}\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$ | every data point receives a loss: gradient everywhere | logistic regression |
| Hinge loss ([[COGS 118A Lecture 15 Slides.pdf#page=22\|S22]]) | $\tfrac12\|\mathbf{w}\|^2+C\sum_{i=1}^{n}(1-y_i(\mathbf{w}^T\mathbf{x}_i+b))_+$ | zero for correct classification beyond the margin; a gradient for misclassified or within-margin points | SVM (linear kernel) |

Logistic regression has no explicit margin term: everything in its training is a soft loss. %%T 1:06:22%% %%T 1:08:11%%

> [!warning] Common confusion
> The hinge loss is not smooth everywhere like the logistic loss, and it is zero (no gradient) for points beyond the margin. That is by design: those samples need no more pushing ([[COGS 118A Lecture 15 Slides.pdf#page=22|S22]]).

## Training the SVM by gradient descent

Convexity: $\tfrac12\|\mathbf{w}\|^2$ is convex, the hinge loss is convex, and the summation of convex functions is also convex, so the SVM objective is convex ([[COGS 118A Lecture 15 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 15 Slides.pdf#page=17|S17]]). It has no closed-form solution, but a global optimum exists ([[COGS 118A Lecture 15 Slides.pdf#page=12|S12]]). %%T 49:21%% Because of that, gradient descent is the training method.

The loss to minimize ([[COGS 118A Lecture 15 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 15 Slides.pdf#page=13|S13]]):

$$\mathcal{L}(\mathbf{w},b)=\tfrac12\|\mathbf{w}\|^2+C\sum_{i=1}^{n}\big(1-y_i(\mathbf{w}^T\mathbf{x}_i+b)\big)_+$$ ([[COGS 118A Lecture 15 Slides.pdf#page=12|S12]])

The derivative of the hinge with respect to $v$ is 0 if $v\ge 1$ and $-1$ otherwise. With $v=y_i(\mathbf{w}\cdot\mathbf{x}_i+b)$ the chain rule gives $-y_i\mathbf{x}_i$ for $\mathbf{w}$ (because $\partial v/\partial\mathbf{w}=y_i\mathbf{x}_i$) and $-y_i$ for $b$ ([[COGS 118A Lecture 15 Slides.pdf#page=12|S12]]). %%T 46:48%% Hence ([[COGS 118A Lecture 15 Slides.pdf#page=13|S13]]):

$$\frac{\partial\mathcal{L}(\mathbf{w},b)}{\partial\mathbf{w}}=\mathbf{w}+C\sum_{i=1}^{n}\begin{cases}0 & \text{if } y_i(\mathbf{w}^T\mathbf{x}_i+b)\ge 1\\ -y_i\mathbf{x}_i & \text{otherwise}\end{cases}$$ ([[COGS 118A Lecture 15 Slides.pdf#page=13|S13]])

$$\frac{\partial\mathcal{L}(\mathbf{w},b)}{\partial b}=C\sum_{i=1}^{n}\begin{cases}0 & \text{if } y_i(\mathbf{w}^T\mathbf{x}_i+b)\ge 1\\ -y_i & \text{otherwise}\end{cases}$$ ([[COGS 118A Lecture 15 Slides.pdf#page=13|S13]])

Reading it: the margin term contributes $\mathbf{w}$ (the gradient of $\tfrac12\|\mathbf{w}\|^2$); only the samples violating the margin or misclassified contribute to the hinge part. %%T 56:51%% Symbols: $\mathcal{L}$ is the loss, $C$ the balancing hyperparameter, $\mathbf{x}_i,y_i$ sample $i$ and its label ([[COGS 118A Lecture 15 Slides.pdf#page=13|S13]]).

**Gradient descent update** ([[COGS 118A Lecture 15 Slides.pdf#page=14|S14]]): $W_{t+1}\leftarrow W_t-\lambda_t\nabla L(W_t)$, where $\lambda_t$ is the step size. The linear-kernel implementation ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]]):

1. Pick a direction $\nabla\mathcal{L}(\mathbf{w}_t,b_t)$. ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]])
2. Pick a step size $\lambda_t$. ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]])
3. $\mathbf{w}_{t+1}=\mathbf{w}_t-\lambda_t\times\nabla\mathcal{L}_{\mathbf{w}_t}(\mathbf{w}_t,b_t)$ such that the function decreases; $b_{t+1}=b_t-\lambda_t\times\nabla\mathcal{L}_{b_t}(\mathbf{w}_t,b_t)$. ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]])
4. Repeat.

The landscape assumptions behind this: given $\mathbf{w}$ you can always evaluate $L(\mathbf{w})$; you do not know the entire shape of $L(\mathbf{w})$ in advance (no access to the entire map); the estimation process hopefully finds the $\mathbf{w}$ with the smallest $L(\mathbf{w})$ ([[COGS 118A Lecture 15 Slides.pdf#page=15|S15]]).

In the demo, the learning rate and the number of iterations are set by hand (or training stops when the gradient is small), and $C$ balances training loss and regularization. The loss goes down roughly smoothly but is a bit noisy because of the learning rate. %%T 57:31%% %%T 58:14%% Not every point ends up outside the margin: some samples still fall inside the no-man's land. %%T 59:40%% ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]])

## Prediction, and SVM versus logistic regression

At test time the SVM ignores the margin and uses only the sign of $\mathbf{w}\cdot\mathbf{x}+b$ ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]]):

$$f(\mathbf{x};\mathbf{w},b)=\begin{cases}+1 & \text{if } \mathbf{w}^T\mathbf{x}+b\ge 0\\ -1 & \text{otherwise}\end{cases}$$ ([[COGS 118A Lecture 15 Slides.pdf#page=25|S25]])

Logistic regression ([[COGS 118A Lecture 15 Slides.pdf#page=19|S19]]): $p(y|\mathbf{x})=\dfrac{1}{1+e^{-y(\mathbf{w}^T\mathbf{x}+b)}}$, trained by $\arg\min_{(\mathbf{w},b)}\sum_{i=1}^{n}\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$, tested by $f(\mathbf{x};\mathbf{w},b)=+1$ if $\dfrac{1}{1+e^{-(\mathbf{w}^T\mathbf{x}+b)}}\ge 0.5$ and $-1$ otherwise, which is equivalent to $+1$ if $\mathbf{w}^T\mathbf{x}+b\ge 0$.

| | Logistic regression | SVM (linear kernel) |
| --- | --- | --- |
| Training | soft logistic loss, no explicit margin; convex optimization | $\tfrac12\|\mathbf{w}\|^2$ + hinge loss, includes the margin; convex optimization ([[COGS 118A Lecture 15 Slides.pdf#page=23\|S23]]) |
| Testing | $\mathbf{w}^T\mathbf{x}+b\ge 0$ | $\mathbf{w}^T\mathbf{x}+b\ge 0$ ([[COGS 118A Lecture 15 Slides.pdf#page=19\|S19]]) |

([[COGS 118A Lecture 15 Slides.pdf#page=23|S23]]) They differ in training but give the same prediction rule in testing. Thresholding the probability at 0.5 is exactly the same as checking whether the logit is $\ge 0$, so once trained both are linear classifiers with the same form. (instructor emphasis) ([[COGS 118A Lecture 15 Slides.pdf#page=19|S19]]) %%T 1:06:01%% %%T 1:07:31%%

> [!warning] Common confusion
> The same prediction rule in testing holds for the **linear** kernel only. The non-linear SVM turns the prediction function into a more complicated form. ([[COGS 118A Lecture 15 Slides.pdf#page=26|S26]]) %%T 1:07:31%% %%T 1:02:47%%

The SVM is a stepping stone: the concepts of regularization and margin should stay with you, whether or not the hinge loss is used. %%T 1:09:43%%

## Support vectors and the learned weights

The learned weights $\mathbf{w}$ are carried in the weights of the training samples, and the samples with non-zero weights are called **support vectors** ([[COGS 118A Lecture 15 Slides.pdf#page=24|S24]]).

> [!definition]
> **Support vector**: a training sample with a non-zero weight in the representation of $\mathbf{w}$ ([[COGS 118A Lecture 15 Slides.pdf#page=24|S24]]).

The intuition comes from the ridge-regression example ([[COGS 118A Lecture 15 Slides.pdf#page=28|S28]]): with this slightly changed objective the closed-form $\mathbf{w}$ is a weighted sum of the training samples $\mathbf{x}_i$, so the prediction $\mathbf{w}\cdot\mathbf{x}+b$ becomes a weighted sum of $\mathbf{x}_i\cdot\mathbf{x}$ over $i=1,\dots,n$, a similarity of the new $\mathbf{x}$ to every training sample. Each stored sample acts as a vote. %%T 1:14:59%% %%T 1:15:25%% %%T 1:16:07%% Not explained in lecture: which training points end up with non-zero weights, and how those weights are computed (S29 on duality was not covered).

## Kernels (not on Midterm II)

Kernel material: only basic concepts are required here ([[COGS 118A Lecture 15 Slides.pdf#page=26|S26]]), and none of it is part of Midterm II. (exam scope) %%T 1:02:47%%

What you need at a high level:

- A kernel-based SVM makes non-separable samples feasible to classify by projecting the data onto higher dimensional spaces, and the features defined under kernels do not need to be computed explicitly ([[COGS 118A Lecture 15 Slides.pdf#page=24|S24]]).
- The linear classifier is still $\mathbf{w}\cdot\mathbf{x}+b$; the non-linear one replaces it with a more complicated non-parametric form, giving highly non-linear decision boundaries in the original space. %%T 1:02:47%% %%T 1:03:04%%
- Ridge regression example: $\arg\min_{\mathbf{w}}\ \lambda\|\mathbf{w}\|^2+\sum_{i=1}^{n}(y_i-\mathbf{w}\cdot\mathbf{x}_i)^2$ with constant $\lambda$ is convex and has a closed-form (analytic) solution (choice A); gradient descent works too ([[COGS 118A Lecture 15 Slides.pdf#page=27|S27]], [[COGS 118A Lecture 15 Slides.pdf#page=28|S28]]).

## Know for the exam

- [ ] Explain why zero training loss alone does not choose a boundary, and state the two SVM goals: minimize training loss and create a wide no-man's land (regularization). (instructor emphasis) ([[COGS 118A Lecture 15 Slides.pdf#page=4|S4]]) %%T 14:18%%
- [ ] Reproduce $M=2/\|\mathbf{w}\|_2$ and say what each step of the derivation uses ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]]).
- [ ] Say why a greater $\|\mathbf{w}\|$ means a smaller margin, and why maximizing the margin is equivalent to minimizing $\|\mathbf{w}\|^2$. (instructor emphasis) ([[COGS 118A Lecture 15 Slides.pdf#page=5|S5]], [[COGS 118A Lecture 15 Slides.pdf#page=7|S7]]) %%T 20:40%%
- [ ] State what $y_i(\mathbf{w}\cdot\mathbf{x}_i+b)>0$ and $\ge 1$ each mean ([[COGS 118A Lecture 15 Slides.pdf#page=7|S7]]).
- [ ] Write the hinge loss and the SVM objective, define slack and $C$, and say what increasing or decreasing $C$ does ([[COGS 118A Lecture 15 Slides.pdf#page=8|S8]], [[COGS 118A Lecture 15 Slides.pdf#page=11|S11]]) %%T 39:02%%
- [ ] Give the gradients of the SVM loss with respect to $\mathbf{w}$ and $b$, in both cases of the margin condition ([[COGS 118A Lecture 15 Slides.pdf#page=13|S13]]).
- [ ] Say why the SVM objective is convex and has a global optimum but no closed form ([[COGS 118A Lecture 15 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 15 Slides.pdf#page=17|S17]]).
- [ ] Compare the 0/1, logistic and hinge losses (where each has gradient) ([[COGS 118A Lecture 15 Slides.pdf#page=20|S20]], [[COGS 118A Lecture 15 Slides.pdf#page=21|S21]], [[COGS 118A Lecture 15 Slides.pdf#page=22|S22]]).
- [ ] State how logistic regression and a linear-kernel SVM differ in training and why they are identical in testing. (instructor emphasis) ([[COGS 118A Lecture 15 Slides.pdf#page=23|S23]]) %%T 1:07:31%%
- [ ] Define support vectors ([[COGS 118A Lecture 15 Slides.pdf#page=24|S24]]).
- [ ] Midterm II facts: date, open book, no AI tools or laptops, coverage through Tuesday's lecture ([[COGS 118A Lecture 15 Slides.pdf#page=2|S2]]).
- [ ] Kernels are not on Midterm II. (exam scope) ([[COGS 118A Lecture 15 Slides.pdf#page=26|S26]]) %%T 1:02:47%%
