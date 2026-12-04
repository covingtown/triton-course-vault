# COGS 118A Lecture 11: Error Metrics

## What this lecture is about

Two things. First, it finishes linear regression: the loss you choose (squared, L1, or a mix) is separate from the method you use to minimize it, and L1 gives robustness to outliers at the price of a closed-form solution ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]], [[COGS 118A Lecture 11 Slides.pdf#page=13|S13]]). Second, it turns to classification, where you need an honest way to score a classifier. The plain classification error can be made to look excellent by a useless classifier when the classes are unbalanced, so you use sensitivity and specificity, or precision and recall, computed from a confusion matrix ([[COGS 118A Lecture 11 Slides.pdf#page=24|S24]], [[COGS 118A Lecture 11 Slides.pdf#page=28|S28]], [[COGS 118A Lecture 11 Slides.pdf#page=43|S43]], [[COGS 118A Lecture 11 Slides.pdf#page=46|S46]]).

## Finishing linear regression: choosing the penalty

The training set is $S_{training} = \{(\mathbf{x}_i, y_i), i = 1..n\}$ ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]]). Different choices of the penalty give different robustness ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]]):

- Squared error: $e = \sum_{i=1}^n (y_i - f(\mathbf{x}_i;\mathbf{w}))^2$ ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]])
- L1 error: $e = \sum_{i=1}^n |y_i - f(\mathbf{x}_i;\mathbf{w})|$ ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]])

Here $y_i$ is the label, $f(\mathbf{x}_i;\mathbf{w})$ is the model's prediction and $n$ is the number of training points ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]]). Least squares makes the total loss quadratic and differentiable everywhere, which is why it has a closed-form (analytic) solution %%T 0:11%% %%T 0:19%%.

### Why L1: robustness to outliers

An outlier is a point far from the others. The squared loss lets one outlier pull the fitted line a long way, while L1 is more robust to it and is influenced less %%T 9:35%% %%T 20:08%% ([[COGS 118A Lecture 11 Slides.pdf#page=6|S6]]). The L1 objective is $\mathbf{w}^* = \arg\min_\theta \sum_{i=1}^n |y_i - f(\mathbf{x}_i;\mathbf{w})|$ ([[COGS 118A Lecture 11 Slides.pdf#page=3|S3]]).

> [!definition] L1 regression: what you gain and lose
> The function $\sum_{i=1}^n |y_i - f(\mathbf{x}_i;\mathbf{w})|$ is convex, but a closed-form solution for $w^*$ does not exist ([[COGS 118A Lecture 11 Slides.pdf#page=3|S3]]). You can still reach the global optimum, because the loss is convex, by gradient descent %%T 10:27%% %%T 10:38%%.

Outliers are not always bad data. A record-setting salary in a small group is a true number, but it misrepresents the group's average %%T 6:43%% %%T 16:21%%. With very large datasets an outlier's influence shrinks, and the computational convenience of the quadratic form has won out over robustness in recent practice %%T 7:33%% %%T 8:12%%.

### The L1 gradient

The absolute value is not differentiable at 0, so the derivative is defined piece by piece ([[COGS 118A Lecture 11 Slides.pdf#page=4|S4]]):

$$\frac{\partial |f(w)|}{\partial w} = \begin{cases} \frac{\partial f(w)}{\partial w} & f(w) > 0 \\ 0 & f(w) = 0 \\ -\frac{\partial f(w)}{\partial w} & \text{otherwise}\end{cases} = sign(f(w)) \cdot \frac{\partial f(w)}{\partial w}, \qquad sign(z) = \begin{cases} +1 & z > 0 \\ 0 & z = 0 \\ -1 & \text{otherwise}\end{cases}$$ ([[COGS 118A Lecture 11 Slides.pdf#page=4|S4]])

$f(w)$ is the quantity inside the absolute value, and $sign(z)$ returns the sign of $z$ ([[COGS 118A Lecture 11 Slides.pdf#page=4|S4]]). Setting the derivative to 0 at the kink is a convention: it is strictly not the true derivative, but machine learning does it, and in practice it barely matters because few points land exactly on the kink %%T 20:33%% %%T 23:08%% %%T 24:04%%. Modern deep learning treats piecewise differentiable functions as differentiable, and automatic gradient tools (PyTorch, TensorFlow) compute gradients for you %%T 27:12%% %%T 28:48%%.

### The three-step recipe

Every loss here is trained with the same three steps ([[COGS 118A Lecture 11 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 11 Slides.pdf#page=7|S7]]). The model is $f(x,\mathbf{w}) = w_0 + w_1 x$ with $W = \begin{pmatrix} w_0 \\ w_1 \end{pmatrix}$ and $\mathbf{x}_i = \begin{pmatrix} 1 \\ x_i \end{pmatrix}$ ([[COGS 118A Lecture 11 Slides.pdf#page=7|S7]]).

| Loss | 1. Loss (cost) function | 2. Gradient |
| --- | --- | --- |
| Squared ([[COGS 118A Lecture 11 Slides.pdf#page=9\|S9]]) | $L(W) = \sum_{i=1}^n (\mathbf{x}_i^T \cdot W - y_i)^2$ | $\frac{\partial L(W)}{\partial W} = \sum_{i=1}^n 2 \times (\mathbf{x}_i^T \cdot W - y_i) \times \mathbf{x}_i$ |
| L1 ([[COGS 118A Lecture 11 Slides.pdf#page=7\|S7]]) | $L(W) = \sum_{i=1}^n \lvert\mathbf{x}_i^T \cdot W - y_i\rvert$ | $\frac{\partial L(W)}{\partial W} = \sum_{i=1}^n sign(\mathbf{x}_i^T W - y_i) \times \mathbf{x}_i$ |
| L1 + square ([[COGS 118A Lecture 11 Slides.pdf#page=11\|S11]]) | $L(W) = \sum_{i=1}^n [(\mathbf{x}_i^T \cdot W - y_i)^2 + \alpha \lvert\mathbf{x}_i^T \cdot W - y_i\rvert]$ | $\frac{\partial L(W)}{\partial W} = \sum_{i=1}^n [2 \times (\mathbf{x}_i^T \cdot W - y_i) + \alpha \times sign(\mathbf{x}_i^T \cdot W - y_i)] \times \mathbf{x}_i$ |

3. Update the parameter, the same for every row ([[COGS 118A Lecture 11 Slides.pdf#page=7|S7]]):

$$W_{t+1} = W_t - \lambda_t \frac{\partial L(W)}{\partial W}$$ ([[COGS 118A Lecture 11 Slides.pdf#page=7|S7]])

$W_t$ is the weight vector at step $t$, and $\frac{\partial L(W)}{\partial W}$ is the gradient of the loss. $\lambda_t$ is the step size, also called the learning rate %%T 26:32%%. $\alpha$ in the mixed loss sets how much weight the L1 term gets next to the squared term ([[COGS 118A Lecture 11 Slides.pdf#page=11|S11]]) %%T 30:51%%. Because the gradient of a sum is the sum of the gradients, the mixed loss's gradient is just the squared-loss gradient plus $\alpha$ times the L1 gradient ([[COGS 118A Lecture 11 Slides.pdf#page=11|S11]]) %%T 30:40%%.

> [!example] Worked example: the outlier point
> The running example fits a line to five points $(1,1), (3,1.9), (2,1.05), (5,4.1), (4,2.1)$ ([[COGS 118A Lecture 11 Slides.pdf#page=7|S7]]). Adding a sixth point $(x_6, y_6)$ with $x = 1.1$ and $y = 6.0$ (birthweight against estriol level) creates a clear outlier far above the others ([[COGS 118A Lecture 11 Slides.pdf#page=6|S6]]). The L1 loss is the one trained on this data with the same three steps ([[COGS 118A Lecture 11 Slides.pdf#page=6|S6]]). L1 and squared loss land on different weights in the demo %%T 9:35%% %%T 10:58%%.

### Squared loss by gradient descent, and combining losses

Least squares can also be solved by gradient descent. It reaches the same answer as the analytic formula but is slower; its advantage is flexibility, because you can add other terms such as L1 to the loss %%T 5:48%% %%T 30:25%%. This is why "what if we want both L1 loss and squared loss" has an answer: add them, take the gradient of the sum and descend ([[COGS 118A Lecture 11 Slides.pdf#page=8|S8]], [[COGS 118A Lecture 11 Slides.pdf#page=11|S11]]).

> [!warning] Common confusion
> Convexity and having a closed-form solution are different properties. The squared loss has both. L1 and L1 + square are still convex, so gradient descent finds the global optimum, but neither has a closed-form solution ([[COGS 118A Lecture 11 Slides.pdf#page=3|S3]]) %%T 10:34%%. Do not conclude that a loss with no closed form must be non-convex.

Gradient descent is also used on non-convex problems: large language models are trained with stochastic gradient descent, a special case of it, and their objectives are highly non-convex %%T 12:31%% %%T 12:44%%.

The takeaways ([[COGS 118A Lecture 11 Slides.pdf#page=13|S13]]):

- The formulation of a regression problem (for example linear) is separate from its solution (for example the least-squares solution itself). ([[COGS 118A Lecture 11 Slides.pdf#page=13|S13]])
- You can solve a least-squares problem with the closed-form solution or with gradient descent. ([[COGS 118A Lecture 11 Slides.pdf#page=13|S13]])
- Robust statistics such as L1, solved by gradient descent, opens a wide range of directions for regression. ([[COGS 118A Lecture 11 Slides.pdf#page=13|S13]])

Mixing a squared term with a sparsity-promoting term was a popular formulation; lasso is the sparse-loss relative used in biology and neuroscience %%T 32:06%% %%T 32:18%%. Implementing L1 (and the mix) by gradient descent is part of the homework %%T 10:22%% %%T 11:36%%.

## Why error metrics matter

One thing that separates modern machine learning from traditional AI is benchmarks built on widely accepted common evaluation metrics ([[COGS 118A Lecture 11 Slides.pdf#page=19|S19]]). Faithfully comparing different algorithms speeds up the field, and a clear objective function (errors plus regularization) to optimize when training is a key reason modern machine and deep learning succeed ([[COGS 118A Lecture 11 Slides.pdf#page=19|S19]]). Before such metrics, people could not compare results: a score only means something if everyone takes the same test, as with the GRE or SAT %%T 18:11%% %%T 18:41%% %%T 34:14%%. A shared benchmark such as ImageNet is what allowed deep learning to be pushed forward %%T 34:14%%.

Learning algorithms have three components: representation, evaluation and optimization ([[COGS 118A Lecture 11 Slides.pdf#page=17|S17]]). The evaluation column lists accuracy/error rate, precision and recall, squared error, likelihood, posterior probability, information gain, K-L divergence, cost/utility and margin ([[COGS 118A Lecture 11 Slides.pdf#page=17|S17]]). Here, evaluation means the metrics; optimization means gradient descent and similar methods ([[COGS 118A Lecture 11 Slides.pdf#page=17|S17]]) %%T 33:02%%. The salmon and sea bass picture shows a preprocessing, feature extraction, classification pipeline with no explanation of its own ([[COGS 118A Lecture 11 Slides.pdf#page=18|S18]]).

## Classification error: training and testing

For binary classification, features are $\mathbf{x} = (x_1, ..., x_m)$ with $x_i \in \mathbb{R}$ and $\mathbf{x} \in \mathbb{R}^m$, labels are $y \in \{-1,+1\}$ with $y=-1$ for sick- and $y=+1$ for sick+, the classifier is $Classify = f(\mathbf{x};W) \in \{-1,+1\}$, and $W$ is the model parameter to be learned ([[COGS 118A Lecture 11 Slides.pdf#page=20|S20]]).

The training error is the fraction of training points the classifier gets wrong ([[COGS 118A Lecture 11 Slides.pdf#page=20|S20]]):

$$e_{training} = \frac{1}{n}\sum_{i=1}^n \mathbf{1}(y_i \neq f(\mathbf{x}_i;W))$$ ([[COGS 118A Lecture 11 Slides.pdf#page=20|S20]])

$n$ is the number of training points, $f(\mathbf{x}_i;W)$ is the classifier's output, and $\mathbf{1}(\cdot)$ is the indicator: it counts 1 for each misclassified point %%T 35:36%%, which is how 3 wrong points give 3/10. In the example, 3 of 10 points are wrong, so $e_{training} = \frac{3}{10} = 0.3$ ([[COGS 118A Lecture 11 Slides.pdf#page=20|S20]]). The testing error has the same form over a test set $S_{testing} = \{(\mathbf{x}_i, y_i), i = 1..q\}$ with the learned $W$: $e_{testing} = \frac{1}{q}\sum_{i=1}^q \mathbf{1}(y_i \neq f(\mathbf{x}_i;W))$, and in the example $e_{testing} = \frac{4}{11} = 0.3636$ ([[COGS 118A Lecture 11 Slides.pdf#page=21|S21]]).

## Why classification error is not enough

When the training set is balanced (the same number of positives and negatives), classification error is a sound metric ([[COGS 118A Lecture 11 Slides.pdf#page=24|S24]]). In practice datasets are often unbalanced, with far more negatives than positives ([[COGS 118A Lecture 11 Slides.pdf#page=24|S24]]).

> [!example] Worked example: a classifier that cheats
> With 1,000 negative samples and 1 positive sample, classify every input as negative (a trivial solution). The classification error is $e = \frac{1}{1{,}001}$: seemingly low, but misleading ([[COGS 118A Lecture 11 Slides.pdf#page=24|S24]]). The same classifier has sensitivity (recall) $= \frac{0}{1} = 0$ and specificity $= \frac{1000}{1000} = 1$, so it never finds the one positive ([[COGS 118A Lecture 11 Slides.pdf#page=35|S35]]).

A hypothetical "COVID test" that declares everyone negative makes the point: when almost nobody is infected it scores a near-perfect error, yet it is useless %%T 37:44%% %%T 39:20%% %%T 40:29%%. Nothing is wrong with the test as a procedure to be judged; the problem is the metric, and the cure is numbers that cannot be gamed in this way %%T 41:44%% %%T 42:47%%.

## The confusion matrix

A confusion matrix is a 2 by 2 table that turns the list of (true label, predicted label) pairs into counts ([[COGS 118A Lecture 11 Slides.pdf#page=22|S22]]). Rows are the classifier's output and columns are the true label ([[COGS 118A Lecture 11 Slides.pdf#page=22|S22]]):

| | sick + | sick - | Total |
| --- | --- | --- | --- |
| classify + | 30 | 10 | 40 |
| classify - | 10 | 50 | 60 |
| Total | 40 | 60 | 100 |

([[COGS 118A Lecture 11 Slides.pdf#page=26|S26]]). The four cells are sick+ and classify+, sick+ and classify-, sick- and classify+, sick- and classify- ([[COGS 118A Lecture 11 Slides.pdf#page=28|S28]]). Fill the table by going through the list of training or test points once and incrementing the cell that matches each point's (y, f(x; W)) pair ([[COGS 118A Lecture 11 Slides.pdf#page=22|S22]]) %%T 45:21%%. Computing the "error" is not unique: there are several ways to summarize the same matrix ([[COGS 118A Lecture 11 Slides.pdf#page=26|S26]]) %%T 49:21%%.

## Error rates from the confusion matrix

Each rate is a conditional probability ([[COGS 118A Lecture 11 Slides.pdf#page=28|S28]]):

| Rate | Definition | Also called | Preferred | Value on the matrix above |
| --- | --- | --- | --- | --- |
| True positive rate | P(classify+ \| sick+) | sensitivity, recall | larger | 30/40 = 0.75 |
| False positive rate | P(classify+ \| sick-) | | smaller | 10/60 = 0.167 |
| True negative rate | P(classify- \| sick-) | specificity | larger | 50/60 = 0.833 |
| False negative rate | P(classify- \| sick+) | | smaller | 10/40 = 0.25 |

(definitions and preferences from [[COGS 118A Lecture 11 Slides.pdf#page=28\|S28]], values from [[COGS 118A Lecture 11 Slides.pdf#page=31\|S31]] and [[COGS 118A Lecture 11 Slides.pdf#page=42\|S42]]). Read each rate as: among the people who really are in one class, how often does the classifier say the other or the same label. The denominator is a column total: the 40 sick people for true positive and false negative, the 60 healthy people for false positive and true negative %%T 54:47%% %%T 54:53%%.

### Which rates sum to 1

> [!warning] Common confusion
> True positive rate + false positive rate does **not** equal 1. The pairs that sum to 1 are true positive rate + false negative rate, and false positive rate + true negative rate ([[COGS 118A Lecture 11 Slides.pdf#page=33|S33]]). Check the denominators: a pair sums to 1 only when both rates divide by the same total %%T 51:48%% %%T 1:09:42%% %%T 1:09:52%%.

On the example, 0.75 + 0.167 + 0.833 + 0.25 is not 1; 0.75 + 0.25 = 1 and 0.167 + 0.833 = 1 ([[COGS 118A Lecture 11 Slides.pdf#page=33|S33]]).

### Why two numbers cannot be cheated

Labeling everyone positive gives sensitivity 1 but specificity 0; labeling everyone negative gives specificity 1 but sensitivity 0, so neither extreme looks good on both numbers %%T 56:17%% %%T 57:47%% %%T 58:18%% %%T 59:43%% ([[COGS 118A Lecture 11 Slides.pdf#page=35|S35]]). A perfect classifier has 100% sensitivity and 100% specificity, which is hard to achieve in practice, so you seek a balance ([[COGS 118A Lecture 11 Slides.pdf#page=43|S43]]). Medical and biological fields commonly use sensitivity and specificity, and a regulator such as the FDA relies on them rather than accuracy %%T 53:12%% %%T 53:17%% ([[COGS 118A Lecture 11 Slides.pdf#page=43|S43]]). A single number such as classification error is sometimes insufficient, especially when positives and negatives are unbalanced ([[COGS 118A Lecture 11 Slides.pdf#page=43|S43]]).

### Second matrix

A second classifier on the same 100 people has the matrix classify+: 32, 15, total 47; classify-: 8, 45, total 53 ([[COGS 118A Lecture 11 Slides.pdf#page=40|S40]]). Its true positive rate is $\frac{32}{40} = 0.8$ and its true negative rate is $\frac{45}{60} = 0.75$ ([[COGS 118A Lecture 11 Slides.pdf#page=42|S42]]). Compared with the first, it trades specificity (0.833 down to 0.75) for sensitivity (0.75 up to 0.8) ([[COGS 118A Lecture 11 Slides.pdf#page=42|S42]]).

## The threshold: tuning sensitivity against specificity

Once training is finished, the model parameters $(\mathbf{w}, b)$ are fixed ([[COGS 118A Lecture 11 Slides.pdf#page=39|S39]]). To favor high sensitivity or high specificity after learning, add a threshold $th$ to the decision rule ([[COGS 118A Lecture 11 Slides.pdf#page=39|S39]]):

$$f(\mathbf{x};\mathbf{w},b) = \begin{cases} +1 & if\ \mathbf{w}\cdot\mathbf{x} + b \geq th \\ -1 & otherwise\end{cases}$$ ([[COGS 118A Lecture 11 Slides.pdf#page=39|S39]])

$\mathbf{w}$ is the weight vector, $b$ the bias, and $th$ the threshold; with $th = 0$ it reduces to the rule $\mathbf{w}\cdot\mathbf{x} + b \geq 0$ ([[COGS 118A Lecture 11 Slides.pdf#page=38|S38]]). Moving $th$ moves the classification line and changes the confusion matrix, so sensitivity and specificity change together ([[COGS 118A Lecture 11 Slides.pdf#page=38|S38]], [[COGS 118A Lecture 11 Slides.pdf#page=36|S36]]). Typically, when specificity goes up, sensitivity goes down, and you pick the operating point you prefer %%T 1:13:27%% %%T 1:13:33%%.

Which one to favor depends on the cost of each mistake ([[COGS 118A Lecture 11 Slides.pdf#page=36|S36]]):

- High sensitivity: virus detection ([[COGS 118A Lecture 11 Slides.pdf#page=36|S36]]). For a cancer test whose early detection matters, a missed case costs more than a false alarm, because a false alarm can be settled by a confirming test %%T 1:02:39%% %%T 1:03:40%% %%T 1:04:05%%.
- High specificity: an earthquake alarm ([[COGS 118A Lecture 11 Slides.pdf#page=36|S36]]). An alarm that is too sensitive fires constantly and society cannot function %%T 1:07:28%% %%T 1:07:34%%.

> [!definition] Intuition test (S30)
> For the matrix with 30, 10, 10, 50, sensitivity is 0.75 and specificity is 0.833, so the answer is B: high sensitivity, high specificity ([[COGS 118A Lecture 11 Slides.pdf#page=30|S30]], [[COGS 118A Lecture 11 Slides.pdf#page=31|S31]]) %%T 1:08:14%%.

## Precision and recall

A second commonly used pair is precision and recall ([[COGS 118A Lecture 11 Slides.pdf#page=44|S44]]):

$$\text{precision} = P(sick+ | classify+) = \frac{P(sick+\ and\ classify+)}{P(classify+)}$$ ([[COGS 118A Lecture 11 Slides.pdf#page=46|S46]])

$$\text{recall} = P(classify+ | sick+) = \frac{P(sick+\ and\ classify+)}{P(sick+)}$$ ([[COGS 118A Lecture 11 Slides.pdf#page=46|S46]])

([[COGS 118A Lecture 11 Slides.pdf#page=46|S46]]). Precision asks: among the cases the classifier called positive, how many really are positive? Its denominator is the number predicted positive. Recall asks: among the truly positive cases, how many did the classifier find? Its denominator is the number truly positive %%T 1:11:26%% %%T 1:11:34%% %%T 1:11:44%%. Recall is the same quantity as sensitivity ([[COGS 118A Lecture 11 Slides.pdf#page=28|S28]]), and precision is also called the positive predictive value ([[COGS 118A Lecture 11 Slides.pdf#page=27|S27]]).

> [!example] Worked example (S45)
> Of 30 data points, 20 are positive and 10 are negative. The model predicts 5 positives, and 4 of those are right. Precision $= \frac{4}{5}$ (high), recall $= \frac{4}{20}$ (low). The answer is A: high precision, low recall ([[COGS 118A Lecture 11 Slides.pdf#page=45|S45]], [[COGS 118A Lecture 11 Slides.pdf#page=46|S46]]).

The all-negative classifier on 1,000 negatives and 1 positive has precision $\frac{0}{0}$ (undefined, no positive predictions) and recall $\frac{0}{1} = 0$, so recall exposes it again ([[COGS 118A Lecture 11 Slides.pdf#page=47|S47]]). Moving the threshold trades precision against recall, and different classifiers trace different precision-recall curves, with recall on the x-axis and precision on the y-axis; the best classifier sits in the top right corner %%T 1:13:49%% %%T 1:14:08%%. Training can use a single score that combines precision and recall, commonly called the F-score or F1 score %%T 1:14:29%% %%T 1:15:21%%; the formula is not given. Other measures on the same table (false discovery rate, negative predictive value, accuracy, likelihood ratios, Type I and Type II errors) are listed on the table in [[COGS 118A Lecture 11 Slides.pdf#page=27|S27]] without explanation.

## Know for the exam

- [ ] State what separates modern machine learning from traditional AI: common benchmarks, common metrics and a clear objective function ([[COGS 118A Lecture 11 Slides.pdf#page=19|S19]]).
- [ ] Write the squared and L1 errors, and explain why L1 is more robust to outliers ([[COGS 118A Lecture 11 Slides.pdf#page=2|S2]], [[COGS 118A Lecture 11 Slides.pdf#page=3|S3]]) %%T 20:08%%.
- [ ] Explain why L1 has no closed-form solution but is still convex, so you solve it by gradient descent ([[COGS 118A Lecture 11 Slides.pdf#page=3|S3]]).
- [ ] Write the L1 gradient with the $sign$ function and run the three steps: loss, gradient, update ([[COGS 118A Lecture 11 Slides.pdf#page=4|S4]]).
- [ ] Combine squared and L1 loss and write the combined gradient ([[COGS 118A Lecture 11 Slides.pdf#page=11|S11]]).
- [ ] State the take-home message: formulation is separate from solution ([[COGS 118A Lecture 11 Slides.pdf#page=13|S13]]).
- [ ] Compute training and testing error from the indicator formula ([[COGS 118A Lecture 11 Slides.pdf#page=20|S20]], [[COGS 118A Lecture 11 Slides.pdf#page=21|S21]]).
- [ ] Explain, with the 1,000 negatives and 1 positive example, why classification error misleads on unbalanced data ([[COGS 118A Lecture 11 Slides.pdf#page=24|S24]], [[COGS 118A Lecture 11 Slides.pdf#page=35|S35]]).
- [ ] Fill a confusion matrix and compute true positive rate (sensitivity, recall), false positive rate, true negative rate (specificity) and false negative rate ([[COGS 118A Lecture 11 Slides.pdf#page=28|S28]], [[COGS 118A Lecture 11 Slides.pdf#page=31|S31]], [[COGS 118A Lecture 11 Slides.pdf#page=42|S42]]).
- [ ] Say which rates sum to 1 and why, and which do not ([[COGS 118A Lecture 11 Slides.pdf#page=33|S33]]).
- [ ] Explain the extra threshold after training, and when to favor sensitivity or specificity ([[COGS 118A Lecture 11 Slides.pdf#page=39|S39]], [[COGS 118A Lecture 11 Slides.pdf#page=36|S36]]).
- [ ] Define precision and recall and compute them from counts ([[COGS 118A Lecture 11 Slides.pdf#page=46|S46]], [[COGS 118A Lecture 11 Slides.pdf#page=45|S45]]).
