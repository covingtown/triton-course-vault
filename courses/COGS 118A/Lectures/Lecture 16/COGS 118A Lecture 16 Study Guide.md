# COGS 118A Lecture 16: Complexity

## What this lecture is about

Final-project requirements and the grading policy come first ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]], [[COGS 118A Lecture 16 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 16 Slides.pdf#page=5|S5]]); then the four linear models from earlier in the course are compared by two separate questions: is the model linear at test time, and is its training objective convex ([[COGS 118A Lecture 16 Slides.pdf#page=16|S16]], [[COGS 118A Lecture 16 Slides.pdf#page=17|S17]])? Ridge regression then shows that the best weight vector is a weighted sum of the training samples, which is the idea behind kernels, support vectors and non-parametric models ([[COGS 118A Lecture 16 Slides.pdf#page=27|S27]], [[COGS 118A Lecture 16 Slides.pdf#page=31|S31]]). The material ends on classifier complexity and the Vapnik-Chervonenkis (VC) bound on testing error ([[COGS 118A Lecture 16 Slides.pdf#page=42|S42]], [[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]). The math behind the Gram matrix and duality was shown but deliberately skipped; the concepts are what matter. %%T 46:27%% %%T 50:38%%

## Final project and grading

**The task.** Train classifiers under the setting of the empirical study by Caruana and Niculescu-Mizil (ICML 2006) and reproduce results consistent with that paper, allowing small variations ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]]). One metric is enough, for example classification accuracy, and you report the cross-validated results with the learned hyperparameters ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]]).

**The basic requirement is 3 trials × 3 classifiers × 3 datasets × 3 partitions (20/80, 50/50, 80/20)**, and for each you report the best accuracy under the chosen hyperparameters ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]]). That is 81 experiments, which you average. %%T 6:28%% The ten classifiers named in the study include boosting and bagging with decision trees, random forests, SVM, KNN, logistic regression and decision stumps; most of them are covered in the course, with the ensemble methods in the last lecture, and neural networks are left to future classes. %%T 2:05%% %%T 2:28%%

Points to get right in the experiments:
- Cross-validation is needed to tune hyperparameters that are not directly learnable ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]]). %%T 4:38%%
- More training data should give higher accuracy. The smallest training partition should score lower than the largest; if it does not, something is wrong and points are deducted. %%T 5:11%% %%T 5:23%%
- Different random shuffles of the same split give different results, which is why there are three trials per partition. %%T 5:47%% %%T 6:04%%
- If a dataset is badly unbalanced (for example one positive for 1,000 negatives), accuracy or error alone is misleading, so rebalance the classes to half and half. %%T 3:42%% %%T 3:59%%
- Results should be consistent and unsurprising: a decision stump beating a random forest across several datasets "cannot happen" overall. %%T 11:18%% %%T 11:32%%

**Report.** More than 1,000 words (excluding references) with an abstract, introduction, method, experiment, conclusion and references; any NeurIPS, ICML or ICLR style is acceptable, and Google Docs or Word is allowed ([[COGS 118A Lecture 16 Slides.pdf#page=3|S3]]). The due date is 11:59pm (PST), Dec. 11, 2026 (finals week) ([[COGS 118A Lecture 16 Slides.pdf#page=3|S3]]). Clean, clear, easy-to-read and conclusive reports with significant and consistent results are the goal, and heatmaps, error or accuracy comparisons and confusion matrices are welcome ([[COGS 118A Lecture 16 Slides.pdf#page=4|S4]]). It is an individual project in COGS 118A, not a team one. %%T 14:24%%

**Bonus points** can come from many more classifiers and datasets, novel ideas and applications, large efforts in your own data collection or preparation, state-of-the-art classification results, or new algorithms; write a "Bonus Points" section that says why you deserve them ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]]). Building and deploying an application on top of a standard algorithm also counts. %%T 8:22%% %%T 9:11%%

**Grading policy** ([[COGS 118A Lecture 16 Slides.pdf#page=5|S5]]):

| Component | Weight |
| --- | --- |
| Homework assignments (6, lowest dropped; total points capped, bonus only offsets points lost) ([[COGS 118A Lecture 16 Slides.pdf#page=5\|S5]]) | 40% |
| Midterm 1 | 20% |
| Midterm 2 | 20% |
| Final project | 20% |
| Bonus (classroom participation + Piazza activities + final project) | 3% |

The late policy is a 5% reduction for the first day and 10% for every extra day past due, for homeworks and the final project ([[COGS 118A Lecture 16 Slides.pdf#page=5|S5]]). Class means so far: Midterm 1 85.57, Midterm 2 81.63, HW1 to HW5 between 97.80 and 108.94 ([[COGS 118A Lecture 16 Slides.pdf#page=5|S5]]).

## Linear models: linear at test time versus convex in training

Two questions are about different phases and must be kept apart. **Inference (test time):** is the prediction function linear, meaning the decision boundary is a hyperplane? **Training:** is the objective being minimized convex? %%T 18:12%% %%T 18:25%%

> [!warning] Common confusion
> Midterm II multiple choice 18 and 19 tested exactly this, and few students got both right. A model can have a linear decision boundary and still have a non-convex training problem. The decision stump is the example. (instructor emphasis) %%T 16:15%% %%T 22:56%%

### Decision stump

A decision stump looks at one feature $j$ and a threshold $Th$: $f(\mathbf{x},j,Th)=+1$ if $\mathbf{x}(j)\ge Th$ and $-1$ otherwise ([[COGS 118A Lecture 16 Slides.pdf#page=7|S7]]). Training loops over every feature $j=1$ to $m$ and every threshold from $min\_val_j$ to $max\_val_j$, computes $e_{training}(j,Th)$, and reports the $(j^*,Th^*)$ with the lowest training error ([[COGS 118A Lecture 16 Slides.pdf#page=7|S7]]). This training procedure is non-convex ([[COGS 118A Lecture 16 Slides.pdf#page=7|S7]]).

Its decision boundary is still linear. It is the special case $\mathbf{w}\cdot\mathbf{x}+b\ge0$ with $w_i=0$ for $i\ne j$ and $w_j=1$, a hyperplane orthogonal to one coordinate axis ([[COGS 118A Lecture 16 Slides.pdf#page=7|S7]]). %%T 16:34%% The training loss is the 0/1 loss, which is a step function with zero gradient nearly everywhere, so gradient descent gets no feedback ([[COGS 118A Lecture 16 Slides.pdf#page=8|S8]]). That is why a stump is trained by exhaustive search over every feature at every possible threshold rather than by gradient descent. %%T 22:39%% %%T 22:46%%

> [!definition]
> **0/1 loss**: $\mathcal{L}(\mathbf{w},b)=\sum_i \mathbf{1}(y_i\ne sign(\mathbf{w}^T\mathbf{x}_i+b))$, where $\mathbf{1}(\cdot)$ is the indicator, $y_i$ is the label, $\mathbf{x}_i$ the sample, and $\mathbf{w},b$ the weights and bias ([[COGS 118A Lecture 16 Slides.pdf#page=8|S8]]). It is the most direct loss but the hardest to minimize, with zero gradient everywhere ([[COGS 118A Lecture 16 Slides.pdf#page=8|S8]]).

### Logistic regression

The prediction is $f(\mathbf{x};\mathbf{w},b)=+1$ if $\frac{1}{1+e^{-(\mathbf{w}^T\mathbf{x}+b)}}\ge0.5$ and $-1$ otherwise. This is identical to $+1$ if $\mathbf{w}^T\mathbf{x}+b\ge0$, and $-1$ otherwise, written $sign(\mathbf{w}\cdot\mathbf{x}+b)$ ([[COGS 118A Lecture 16 Slides.pdf#page=9|S9]]). So although the model is probabilistic, its decision boundary is a hyperplane and it is a linear classifier. %%T 17:23%% %%T 17:35%%

Training minimizes $\mathcal{L}(\mathbf{w},b)=\sum_{i=1}^{n}\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$, where $y_i\in\{-1,+1\}$ ([[COGS 118A Lecture 16 Slides.pdf#page=10|S10]]). It is a soft loss: every data point receives a loss and there is a gradient everywhere, and the loss is convex ([[COGS 118A Lecture 16 Slides.pdf#page=10|S10]]). %%T 17:49%% %%T 18:08%%

### Linear SVM

The prediction is again $sign(\mathbf{w}^T\mathbf{x}+b)$, a linear boundary ([[COGS 118A Lecture 16 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 16 Slides.pdf#page=13|S13]]). Training minimizes $\mathcal{L}(\mathbf{w},b)=\frac12\|\mathbf{w}\|^2+C\sum_{i=1}^{n}(1-y_i(\mathbf{w}^T\mathbf{x}_i+b))_+$, the hinge loss plus a margin term, with $C$ the weight on the loss ([[COGS 118A Lecture 16 Slides.pdf#page=12|S12]]). The hinge loss is zero for correct classification beyond the margin (no gradient there) and grows with distance to the boundary for misclassified or within-margin points ([[COGS 118A Lecture 16 Slides.pdf#page=12|S12]]). The objective is still convex ([[COGS 118A Lecture 16 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 16 Slides.pdf#page=13|S13]]). %%T 19:37%% %%T 19:48%%

Comparing the two: both are linear at test time and both have convex training, but the losses differ. The SVM hinge has zero gradient past the margin, whereas the logistic loss gradient is soft everywhere but quickly saturates toward zero on both sides, so the SVM is described as more robust. %%T 20:10%% %%T 20:23%% [[COGS 118A Lecture 16 Slides.pdf#page=13|S13]]

### Multivariate linear regression

The model is $y=w_0+w_1x_1+w_2x_2+\dots+w_mx_m$ with input $\mathbf{x}=(x_1,\dots,x_m)$ and parameters $\mathbf{w}=(w_0,w_1,\dots,w_m)$; it is a linear function but not a classifier ([[COGS 118A Lecture 16 Slides.pdf#page=14|S14]]). Training finds $W^*=\arg\min_W\sum_i(\mathbf{x}_i^T\cdot W-y_i)^2$, whose closed-form solution is $W^*=(X^TX)^{-1}X^TY$ ([[COGS 118A Lecture 16 Slides.pdf#page=15|S15]]). Here $X$ stacks the inputs, $Y$ holds the targets, and $\mathbf{x}_i=(1,x_i)^T$ in the one-variable case ([[COGS 118A Lecture 16 Slides.pdf#page=15|S15]]). Its objective is a smooth quadratic bowl, convex, and it is solved in one shot with no gradient descent. %%T 21:29%% %%T 21:37%%

### The comparison table

| Model | Form | Linear? | Convex training? | How it is optimized |
| --- | --- | --- | --- | --- |
| Decision stump | $sign(x_j-\theta)$ | yes | no | exhaustive search over features and thresholds ([[COGS 118A Lecture 16 Slides.pdf#page=17\|S17]]) |
| Logistic regression | $sign(\mathbf{w}^T\mathbf{x}+b)$ | yes | yes | gradient-based iterative methods ([[COGS 118A Lecture 16 Slides.pdf#page=17\|S17]]) |
| Linear SVM | $sign(\mathbf{w}^T\mathbf{x}+b)$ | yes | yes | subgradient or coordinate descent, or quadratic programming ([[COGS 118A Lecture 16 Slides.pdf#page=17\|S17]]) |
| Linear regression | $W^T\mathbf{x}+b$ | yes | yes | closed-form normal equations (not a classifier) ([[COGS 118A Lecture 16 Slides.pdf#page=17\|S17]]) |

Source for linear and convex columns: ([[COGS 118A Lecture 16 Slides.pdf#page=16\|S16]]). A decision stump has a linear decision boundary but its feature-and-threshold selection problem is not convex; linear regression predicts continuous values and is not inherently a classifier ([[COGS 118A Lecture 16 Slides.pdf#page=16|S16]]). Gradient descent is useless on the stump because its landscape is flat plateaus and jumps, while logistic regression and the SVM replace the 0/1 loss with smooth or piecewise-linear convex surrogate losses that guarantee one global basin ([[COGS 118A Lecture 16 Slides.pdf#page=17|S17]]).

## Ridge regression and the weighted sum of training samples

The SVM can be connected to a kernel form through a simpler loss. Replace the hinge loss with a squared regression loss and the problem becomes quadratic with a closed-form solution. %%T 25:55%% %%T 26:16%% Ridge regression finds $\arg\min_{\mathbf{w}}\ \lambda\|\mathbf{w}\|^2+\sum_{i=1}^{n}(y_i-\mathbf{w}\cdot\mathbf{x}_i)^2$ ([[COGS 118A Lecture 16 Slides.pdf#page=26|S26]]). Let $X=(\mathbf{x}_1,\mathbf{x}_2,\mathbf{x}_n)^T$ be the input data matrix and $Y=(y_1,y_2,\dots,y_n)^T$ the training labels; $I_m$ is the $m\times m$ identity and $I_n$ the $n\times n$ identity ([[COGS 118A Lecture 16 Slides.pdf#page=26|S26]]). The solution is

$$\mathbf{w}^*=(X^TX+\lambda I_m)^{-1}X^TY=X^T(G+\lambda I_n)^{-1}Y$$ ([[COGS 118A Lecture 16 Slides.pdf#page=26|S26]])

Here $G=XX^T$ is a Gram matrix of dimension $n\times n$, $n$ is the number of samples, and $G_{ij}=\mathbf{x}_i\mathbf{x}_j^T$ ([[COGS 118A Lecture 16 Slides.pdf#page=27|S27]]). The identity term serves as a regularizer ([[COGS 118A Lecture 16 Slides.pdf#page=25|S25]]). The second form follows step by step from setting the gradient to zero ([[COGS 118A Lecture 16 Slides.pdf#page=21|S21]]); that derivation was shown but not worked through in class, so the formulas are what to remember. %%T 46:27%%

Two spaces give the same answer: the **feature space** form $(X^TX+\lambda I_m)^{-1}X^TY$ uses the $m\times m$ matrix $X^TX$, and the **kernel space** form $X^T(XX^T+\lambda I_n)^{-1}Y$ uses the $n\times n$ matrix $XX^T$ ([[COGS 118A Lecture 16 Slides.pdf#page=23|S23]]).

The key consequence is

$$\mathbf{w}=\sum_i\alpha_i\times\mathbf{x}_i$$ ([[COGS 118A Lecture 16 Slides.pdf#page=27|S27]])

where each $\alpha_i$ is a learned scalar: the best parameter is a linear combination of the data samples, with learned contributions (importance of each data point) ([[COGS 118A Lecture 16 Slides.pdf#page=27|S27]]). In the six-sample example with $\lambda=100$, $\mathbf{w}=(0.0051,\ 0.0687)^T$ with weights $\alpha$ between $-0.0098$ and $0.0096$; with $\lambda=0.1$, $\mathbf{w}^*=(0.3245,\ 0.4746)^T$ and weights $\mathbf{a}$ between $-9.3$ and $8.0$ ([[COGS 118A Lecture 16 Slides.pdf#page=24|S24]], [[COGS 118A Lecture 16 Slides.pdf#page=28|S28]]). The smaller regularization constant gives much larger weights on the samples. Not explained in lecture beyond the numbers.

## Parametric versus non-parametric

**Parametric.** With $sign(\mathbf{w}\cdot\mathbf{x}+b)$, the input is $\mathbf{x}$ and $\mathbf{w},b$ are the model parameters; the model is fully specified, and the inference time complexity is fixed, whatever the amount of training data ([[COGS 118A Lecture 16 Slides.pdf#page=20|S20]]). %%T 28:24%% %%T 29:42%% With 10 or one billion training samples, $\mathbf{w}$ has the same dimensionality and inference costs the same. %%T 30:40%% %%T 30:55%%

**Non-parametric.** After learning, suppose $\mathbf{w}^*=\sum_i\alpha_i\mathbf{x}_i$. Then $sign(\mathbf{w}^*\cdot\mathbf{x})=sign(\sum_i\alpha_i\,\mathbf{x}_i\cdot\mathbf{x})=sign(\sum_i\alpha_i\langle\mathbf{x}_i,\mathbf{x}\rangle)$ ([[COGS 118A Lecture 16 Slides.pdf#page=20|S20]]). The learned model is hidden in two kinds of numbers: how important each sample $\mathbf{x}_i$ is ($\alpha_i$), and how much $\mathbf{x}_i$ is similar to the query sample $\mathbf{x}$ ($\langle\mathbf{x}_i,\mathbf{x}\rangle$) ([[COGS 118A Lecture 16 Slides.pdf#page=20|S20]]). You never store an explicit $\mathbf{w}^*$. %%T 38:22%% %%T 39:22%% %%T 39:41%%

An analogy: a parametric way to pick dinner is to weight your hunger, mood and time and compute a decision; a non-parametric way is to ask friends how much they like each option, weighted by how much you trust each friend. %%T 40:03%% %%T 43:03%%

In testing only $\mathbf{x}_i\cdot\mathbf{x}=\langle\mathbf{x}_i,\mathbf{x}\rangle$ for each $i$ is needed, and in training only $\mathbf{x}_i\cdot\mathbf{x}_j=\langle\mathbf{x}_i,\mathbf{x}_j\rangle$ for all $i,j$; the original feature representation of $\mathbf{x}_i$ and $\mathbf{x}$ can stay implicit ([[COGS 118A Lecture 16 Slides.pdf#page=22|S22]]).

> [!definition]
> **Rule of thumb:** ask whether the model's complexity changes with more training data. Parametric: fixed parameters, fixed inference time, independent of how much data was used. Non-parametric: the model keeps the training samples (or some of them), so inference time grows with how many it stores. Nearest neighbor is definitely non-parametric; a decision tree was also described as non-parametric. Most modern AI is a mixture of explicit and implicit parts. %%T 53:41%% %%T 54:41%% %%T 55:11%% %%T 43:21%% %%T 45:34%%

The price of the implicit form is inference cost: the more stored samples there are to check, the longer prediction takes, like a person with many friends to consult. %%T 43:33%% %%T 44:20%%

## Support vectors and the SVM dual

The SVM in primal and dual form ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]):

- Primal: $\arg\min_{\mathbf{w}}\ \frac12\|\mathbf{w}\|^2+C\times\sum_{i=1}^{n}(1-y_i\times(\mathbf{w}\cdot\mathbf{x}_i+b))_+$ ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]).
- Dual: $\arg\max_{\alpha_1,\dots,\alpha_n}\ \sum_{i=1}^{n}\alpha_i-\frac12\sum_{j=1}^{n}\sum_{i=1}^{n}\alpha_j\alpha_iQ_{ij}$, where $Q_{ji}=y_jy_iK(\mathbf{x}_j,\mathbf{x}_i)$, subject to $0\le\alpha_i\le C,\ \forall i$ and $\sum_{i=1}^{n}\alpha_iy_i=0$. In the dual, $\mathbf{x}_j\cdot\mathbf{x}_i$ is replaced by a more general form, a kernel ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]).
- The solution is $\mathbf{w}^*=\sum_{i=1}^{n}\alpha_i^*y_i\mathbf{x}_i$ and $b^*=y_k(1-\varepsilon_k)-\mathbf{w}^*\cdot\mathbf{x}_k$ where $k=\arg\max_k\alpha_k$; $\alpha_i^*$ and $y_i$ are scalars and $\mathbf{x}_i$ is a data vector ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]).

$\varepsilon_k$ is not defined ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]), and the dual derivation was skipped in class. %%T 50:17%% %%T 50:32%%

What to know is the consequence: **most $\alpha_i$ are 0, and only the non-zero data samples are saved. Those are the support vectors of the learned classifier** ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]). The learned classifier is $sign(\sum_i\alpha_iy_i\times K(\mathbf{x}_i,\mathbf{x}))$ ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]). Samples with large magnitude of $\alpha_i$ are the support vectors ([[COGS 118A Lecture 16 Slides.pdf#page=32|S32]]). Look at the magnitude, not the sign: a large negative $\alpha_i$ also marks a support vector. %%T 51:08%% %%T 51:38%% Samples with tiny $\alpha$ are dropped after training, and the model physically stores only the support vectors, which are used during prediction. ([[COGS 118A Lecture 16 Slides.pdf#page=30|S30]]) %%T 52:08%%

> [!example] Worked example
> A query $\mathbf{x}$ is classified with $sign(\langle\mathbf{w},\mathbf{x}\rangle+b)=sign(\sum_{i}\alpha_iy_i\langle\mathbf{x}_i,\mathbf{x}\rangle)$. In the example, the contributions of the support vectors are summed: $0.7\times(+1)\times0.5+0.8\times(-1)\times1.5+0.7\times(-1)\times1.3+0.5\times(+1)\times0.7+0.1\times(-1)\times0.5+0.05\times(+1)\times0.4=-1.44$, so the prediction is $sign(\langle\mathbf{w},\mathbf{x}\rangle+b)=-1$ ([[COGS 118A Lecture 16 Slides.pdf#page=30|S30]]). Each term is $\alpha_i$ times the label $y_i$ times the similarity of $\mathbf{x}_i$ to the query. If the whole sum is negative the prediction is negative, otherwise positive. %%T 53:11%% %%T 53:41%%

The "support vector" idea in plain language: the model learns who your best friends are. The number of friends who matter changes with how large a circle you consider. %%T 49:28%% %%T 50:01%%

## Kernels

Two main motivations for kernels ([[COGS 118A Lecture 16 Slides.pdf#page=31|S31]]):

1. Turn non-separable or difficult classification problems into separable, easy ones by projecting the original feature space into non-linear (typically higher) dimensions ([[COGS 118A Lecture 16 Slides.pdf#page=31|S31]]). It lifts the data, so that otherwise non-separable samples become separable. %%T 56:55%% %%T 57:25%%
2. Turn a parametric (explicit) representation into a non-parametric (implicit) form ([[COGS 118A Lecture 16 Slides.pdf#page=31|S31]]): $sign(\mathbf{w}^T\mathbf{x}+b)\rightarrow sign(\sum_i\alpha_i\times K(\mathbf{x}_i,\mathbf{x}))$, where $K(\mathbf{x}_i,\mathbf{x})$ measures the "similarity" between $\mathbf{x}_i$ and $\mathbf{x}$ in the kernel space, and $\alpha_i\in\mathbb{R}$ is the learned "weight" of each input sample ([[COGS 118A Lecture 16 Slides.pdf#page=32|S32]]).

These two are the key properties to know: a kernel is non-linear (unless the space is linear, but most kernels are non-linear) and lifts to a higher-dimensional space where learning becomes easier. %%T 58:32%% %%T 59:12%%

There are two strategies to compute $K(\mathbf{x}_i,\mathbf{x})$ ([[COGS 118A Lecture 16 Slides.pdf#page=33|S33]]):

1. **If you know the projection function** $\phi(\mathbf{x})$: $K(\mathbf{x}_i,\mathbf{x})=\phi(\mathbf{x}_i)^T\phi(\mathbf{x})\equiv\phi(\mathbf{x}_i)\cdot\phi(\mathbf{x})\equiv\langle\phi(\mathbf{x}_i),\phi(\mathbf{x})\rangle$ ([[COGS 118A Lecture 16 Slides.pdf#page=33|S33]], [[COGS 118A Lecture 16 Slides.pdf#page=34|S34]]). The example maps $\mathbf{x}=(x_1,x_2)$ (non-separable) to $\phi(\mathbf{x})=(x_1^2,\ x_2^2,\ \sqrt2\,x_1\times x_2)$ (separable) ([[COGS 118A Lecture 16 Slides.pdf#page=34|S34]]). A ring of red points around a cluster of blue points becomes separable in a 3-D space ([[COGS 118A Lecture 16 Slides.pdf#page=34|S34]]).
2. **If you do not know the projection function**, use an implicit function that computes the similarity without knowing $\phi(\mathbf{x})$ explicitly, for example $K(\mathbf{x}_i,\mathbf{x})=e^{-\|\mathbf{x}_i-\mathbf{x}\|^2}$ ([[COGS 118A Lecture 16 Slides.pdf#page=33|S33]]). With a scale constant $c$ this is $K(\mathbf{x}_1,\mathbf{x}_2)=e^{-\|\mathbf{x}_1-\mathbf{x}_2\|^2/c}$ ([[COGS 118A Lecture 16 Slides.pdf#page=37|S37]]). This is the Gaussian (RBF) kernel, one to choose for the final project's SVM. %%T 1:00:33%% %%T 1:01:42%%

The kernel trick maps non-linearly into a space $F$ that can be high-D, infinite-D countable, or a function (Hilbert) space: $\Phi:\mathbf{x}\rightarrow\phi(\mathbf{x}),\ \Re^d\rightarrow F$ ([[COGS 118A Lecture 16 Slides.pdf#page=35|S35]]). The problem is that the dimension of $\Phi(\mathbf{x})$ can be very large, making $\mathbf{w}$ hard to represent in memory and hard for the quadratic program (QP) to solve ([[COGS 118A Lecture 16 Slides.pdf#page=36|S36]]). The Representer theorem (Kimeldorf & Wahba, 1971) gives $w=\sum_{i=1}^{n}\alpha_i\phi(\mathbf{x}_i)$ for some variables $\alpha$, so you optimize $\alpha$ instead of $w$, and $f(\mathbf{x})=\sum_{i=1}^{n}\alpha_i\phi(\mathbf{x}_i)\cdot\phi(\mathbf{x})$ ([[COGS 118A Lecture 16 Slides.pdf#page=36|S36]]). The kernel function is $K(\mathbf{x}_i,\mathbf{x})=\phi(\mathbf{x}_i)\cdot\phi(\mathbf{x})=\langle\phi(\mathbf{x}_i),\phi(\mathbf{x})\rangle$ ([[COGS 118A Lecture 16 Slides.pdf#page=36|S36]]).

Other kernels are listed: $K(\mathbf{x}_1,\mathbf{x}_2)=(\langle\mathbf{x}_1,\mathbf{x}_2\rangle+\theta)^d$, $\tanh(\alpha\langle\mathbf{x}_1,\mathbf{x}_2\rangle+\theta)$ and $\frac{1}{\sqrt{\|\mathbf{x}_1-\mathbf{x}_2\|^2+c^2}}$; no further explanation is given ([[COGS 118A Lecture 16 Slides.pdf#page=37|S37]]).

An SVM objective can also carry a regularization term, which is the $\frac12\|\mathbf{w}\|^2$ part. %%T 1:02:13%% [[COGS 118A Lecture 16 Slides.pdf#page=29|S29]]

> [!warning] Common confusion
> A kernel SVM is not linear in the input space unless the kernel is linear. The linear-kernel SVM ([[COGS 118A Lecture 16 Slides.pdf#page=13|S13]]) predicts with a hyperplane; with a non-linear kernel the decision boundary is not necessarily linear, even though the formula looks like a weighted sum ([[COGS 118A Lecture 16 Slides.pdf#page=32|S32]]). %%T 51:08%% %%T 58:32%%

**Kernel SVM: strengths and weaknesses** ([[COGS 118A Lecture 16 Slides.pdf#page=39|S39]]). Pros: very robust, works very well in practice, mathematically well-defined and extendable to many places. Cons: no intrinsic feature selection stage, and it may not handle a large amount of high-dimensional training data because of its kernel.

## Classifier complexity and the VC bound

Classification setup: a training set $S_{training}=\{(\mathbf{x}_1,y_1),\dots,(\mathbf{x}_5,y_5)\}$ and a trained classifier $f(\mathbf{x};W)$ where $W$ is the model parameter ([[COGS 118A Lecture 16 Slides.pdf#page=41|S41]]). A learning machine $f$ takes an input $\mathbf{x}$ and transforms it, using weights, into a predicted output $y\in\{-1,+1\}$, with $\mathbf{w}$ a vector of adjustable parameters ([[COGS 118A Lecture 16 Slides.pdf#page=42|S42]]).

The testing error on $S_{testing}=\{(\mathbf{x}_i,y_i),i=1..q\}$ is $e_{testing}=\frac1q\sum_{i=1}^{q}\mathbf{1}(y_i\ne f(\mathbf{x}_i;W))$, with $\mathbf{1}(z)=1$ if $z=TRUE$ and $0$ otherwise ([[COGS 118A Lecture 16 Slides.pdf#page=43|S43]]).

**Complex is not powerful.** The salmon versus sea bass figure shows a wiggly decision boundary that fits every training point, labelled overfitting, next to a smooth curve ([[COGS 118A Lecture 16 Slides.pdf#page=43|S43]]). The complicated boundary is complex but not necessarily powerful, because its testing error is not necessarily small. %%T 1:05:18%% %%T 1:05:50%%

### The bound

$$Pr(e_{testing}\le e_{training}+e_{gen}(f))=1-\eta,\qquad e_{gen}(f)=\sqrt{\frac{h(\log(2n/h+1))-\log(\eta/4)}{n}}$$ ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]])

Here $n$ is the number of training samples, $h$ is the complexity (VC dimension) of the classifier $f$, and $1-\eta$ is the confidence ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]). $e_{gen}(f)$ is the generalization error term; the confidence part is a manual specification you can set aside. %%T 1:06:24%% %%T 1:07:01%% (The VC dimension is introduced as Vapnik's theory, Vapnik 1982 ([[COGS 118A Lecture 16 Slides.pdf#page=42|S42]]); how to compute $h$ was left for the next lecture. %%T 1:17:56%%)

To bring testing error down, you want a small training error and a small generalization term. Assuming zero training error, the generalization term decides everything, and it depends on two things: how powerful the classifier is ($h$) and how much training data there is ($n$) ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]). %%T 1:08:37%% %%T 1:09:11%% %%T 1:09:47%%

1. **More training data, smaller $e_{gen}(f)$.** The larger $n$, the smaller $e_{gen}(f)$ ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]). Because $n$ appears in the numerator only inside a log, but plainly in the denominator, growing $n$ shrinks the term. %%T 1:10:17%% %%T 1:10:47%%
2. **A simpler classifier, a lower generalization error.** The simpler the classifier is, the lower generalization error it incurs ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]).

**Subject to the same training error, we prefer (1) a simpler algorithm and (2) more training data** ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]). Simpler models generalize better. %%T 1:11:50%% %%T 1:13:18%%

> [!warning] Common confusion
> The bound says more complexity does not buy lower test error at the same training error: a more complex classifier tends to overfit. The VC dimension is one way to measure complexity and does not necessarily describe today's very large AI models; scaling-law behavior in large language models is not explained by it. %%T 1:15:38%% %%T 1:16:41%% %%T 1:17:12%%

Do not memorize the equation; remember the overarching concepts. (instructor emphasis) %%T 1:06:24%% [[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]

## Know for the exam

- [ ] Explain, for the decision stump, logistic regression, linear SVM and linear regression, whether the prediction function is linear and whether the training objective is convex, and reproduce the comparison table ([[COGS 118A Lecture 16 Slides.pdf#page=16|S16]], [[COGS 118A Lecture 16 Slides.pdf#page=17|S17]]). (instructor emphasis) %%T 16:15%% %%T 22:56%%
- [ ] Distinguish inference from training: a linear decision boundary does not imply a convex training problem, and vice versa ([[COGS 118A Lecture 16 Slides.pdf#page=13|S13]], [[COGS 118A Lecture 16 Slides.pdf#page=16|S16]]). (instructor emphasis) %%T 18:12%%
- [ ] Say why a decision stump has a hyperplane boundary (only $w_j=1$, other weights 0) yet a non-convex, zero-gradient training loss, and how it is actually trained ([[COGS 118A Lecture 16 Slides.pdf#page=7|S7]], [[COGS 118A Lecture 16 Slides.pdf#page=8|S8]]). (instructor emphasis) %%T 16:34%% %%T 22:46%%
- [ ] Contrast the logistic loss and the hinge loss: gradient everywhere but saturating, versus zero gradient beyond the margin; both convex ([[COGS 118A Lecture 16 Slides.pdf#page=10|S10]], [[COGS 118A Lecture 16 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 16 Slides.pdf#page=13|S13]]). %%T 20:23%%
- [ ] Explain that linear regression has a closed-form convex solution but is not a classifier ([[COGS 118A Lecture 16 Slides.pdf#page=14|S14]], [[COGS 118A Lecture 16 Slides.pdf#page=15|S15]], [[COGS 118A Lecture 16 Slides.pdf#page=16|S16]], [[COGS 118A Lecture 16 Slides.pdf#page=17|S17]]).
- [ ] State that the ridge regression solution is $\mathbf{w}^*=X^T(G+\lambda I_n)^{-1}Y$, so $\mathbf{w}=\sum_i\alpha_i\mathbf{x}_i$ is a weighted sum of training samples ([[COGS 118A Lecture 16 Slides.pdf#page=26|S26]], [[COGS 118A Lecture 16 Slides.pdf#page=27|S27]]).
- [ ] Define parametric and non-parametric models using the rule of thumb about fixed parameters and inference time versus dependence on the stored training samples, and classify SVM, KNN and a decision tree ([[COGS 118A Lecture 16 Slides.pdf#page=20|S20]], [[COGS 118A Lecture 16 Slides.pdf#page=31|S31]]). (instructor emphasis) %%T 53:41%% %%T 55:49%% %%T 54:41%% %%T 55:11%%
- [ ] Define support vectors as the samples with non-zero (large-magnitude) $\alpha_i$, and compute a prediction as the sign of $\sum_i\alpha_iy_i\langle\mathbf{x}_i,\mathbf{x}\rangle$ ([[COGS 118A Lecture 16 Slides.pdf#page=29|S29]], [[COGS 118A Lecture 16 Slides.pdf#page=30|S30]], [[COGS 118A Lecture 16 Slides.pdf#page=32|S32]]).
- [ ] State the two main motivations for kernels, and that $K(\mathbf{x}_i,\mathbf{x})$ measures similarity ([[COGS 118A Lecture 16 Slides.pdf#page=31|S31]], [[COGS 118A Lecture 16 Slides.pdf#page=32|S32]]). (instructor emphasis) %%T 59:12%%
- [ ] Read the VC bound: identify $n$, $h$ and $1-\eta$, and explain why more training data and a simpler classifier lower $e_{gen}(f)$ at equal training error ([[COGS 118A Lecture 16 Slides.pdf#page=44|S44]]).
- [ ] Explain why a complex decision boundary is not necessarily powerful (overfitting) ([[COGS 118A Lecture 16 Slides.pdf#page=43|S43]]).
- [ ] Know the final project requirements: 3 trials × 3 classifiers × 3 datasets × 3 partitions, one metric, cross-validated results, a report above 1,000 words, due 11:59pm (PST), Dec. 11, 2026 ([[COGS 118A Lecture 16 Slides.pdf#page=2|S2]], [[COGS 118A Lecture 16 Slides.pdf#page=3|S3]]).
