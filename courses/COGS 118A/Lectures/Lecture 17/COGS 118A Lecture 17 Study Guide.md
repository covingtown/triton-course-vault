# COGS 118A Lecture 17: VC Dimension and Cross-Validation

## What this lecture is about

A classifier's testing error is bounded by its training error plus a penalty that grows with the classifier's complexity, and the Vapnik-Chervonenkis (VC) dimension $h$ is the measure of that complexity ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]). You learn to compute $h$ by testing whether a classifier can shatter $n$ points, and you work through the result for linear classifiers: $r+1$ in $\mathbb{R}^r$ ([[COGS 118A Lecture 17 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 17 Slides.pdf#page=28|S28]]). Structural risk minimization uses $h$ to choose among nested classifiers ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]). Because the VC theory is impractical in many real situations, cross-validation replaces it as the empirical way to pick hyperparameters and compare classifiers ([[COGS 118A Lecture 17 Slides.pdf#page=32|S32]], [[COGS 118A Lecture 17 Slides.pdf#page=36|S36]]). Cross-validation is also what the final project needs. %%T 0:14%% %%T 0:17%% %%T 1:14:09%%

## Why we need a measure of power

Different machines have different amounts of "power" ([[COGS 118A Lecture 17 Slides.pdf#page=7|S7]]). More power means the machine can model more complex classifiers but might overfit; less power means it will not overfit but is restricted in what it can model ([[COGS 118A Lecture 17 Slides.pdf#page=7|S7]]). The question is how to put a number on that power ([[COGS 118A Lecture 17 Slides.pdf#page=7|S7]]).

Typically, a more powerful classifier reaches a smaller training error but incurs a larger generalization error ([[COGS 118A Lecture 17 Slides.pdf#page=19|S19]]). The power depends on the type of classifier and on how many parameters it learns, not on the particular optimal parameters found after training on one task ([[COGS 118A Lecture 17 Slides.pdf#page=19|S19]]).

> [!warning] Common confusion
> VC dimension is related to the number of parameters but is not the same thing ([[COGS 118A Lecture 17 Slides.pdf#page=3|S3]]). Counting parameters cannot be the universal yardstick, because parameters have different interpretations in different types of classifier ([[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]). Two classifiers with the same number of parameters can differ in power, for example when one is linear and one is not. %%T 34:09%% %%T 34:20%%

## The VC bound

$$e_{testing} \le e_{training} + \sqrt{\frac{h(\log(2n/h+1))-\log(\eta/4)}{n}}$$ ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]])

Here $e_{testing}$ is the testing error, $e_{training}$ the training error, $n$ the number of training samples, $h$ the VC dimension of the classifier $f$, and $1-\eta$ the confidence level, which can be ignored for the moment ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]).

What it gives you and how to use it:
- It estimates the error on future data from only the training error and $h$ ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]).
- It is a not-so-tight bound and makes sense when $n$ is big (for example, more than 10,000) ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]).
- To reduce the testing error you must reduce both the training error and the VC dimension of the classifier ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]).

The square-root term is the generalization term. It shrinks as $n$ grows, so more data lowers the bound: $n$ is in the denominator and also inside a logarithm in the numerator, and the logarithm grows much more slowly than $n$. This is the theoretical support for the value of more data. ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]) %%T 2:48%% %%T 2:55%%  %%T 3:09%% %%T 3:12%%

## Shattering

Machine $f$ can shatter a set of unlabeled points $\mathbf{x}_1,\mathbf{x}_2,..,\mathbf{x}_r$ if and only if, for every possible labeling $\{y_1,y_2,...,y_r\}$ ($y_i\in\{-1,+1\}$), forming the training set $(\mathbf{x}_1,y_1),(\mathbf{x}_2,y_2),...,(\mathbf{x}_r,y_r)$, there exists some value of the free parameter(s) that gets zero training error ([[COGS 118A Lecture 17 Slides.pdf#page=9|S9]]). There are $2^r$ such training sets, one for each combination of $+1$s and $-1$s ([[COGS 118A Lecture 17 Slides.pdf#page=9|S9]]).

Three details students miss:
- The points arrive unlabeled and you try every labeling. %%T 11:20%% %%T 11:35%%
- The parameter value may differ from one labeling to the next ([[COGS 118A Lecture 17 Slides.pdf#page=9|S9]]). You do not hold $\mathbf{w}$ fixed across all configurations; for each configuration you may pick any parameters that work, and there is no need for the best ones, only for a perfect separation. %%T 46:36%% %%T 46:55%% %%T 47:27%%
- Failing on any single labeling means the classifier cannot shatter those $n$ points ([[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]).

The idea behind it is a stress test, like a bank stress test: you check a classifier against all $2^n$ labeling configurations of $n$ non-overlapping points ([[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]). Shattering lets you measure the capability of a classifier in a way that is agnostic across all types of classifier ([[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]).

### Worked examples with two points

> [!example] Worked example
> **A linear classifier through the origin.** $f(\mathbf{x};\mathbf{w})=sign(\mathbf{w}^T\mathbf{x})$ with $\mathbf{x}\in\mathbb{R}^2$; the free parameter is $\mathbf{w}\in\mathbb{R}^2$ and $\mathbf{w}$ can be any value ([[COGS 118A Lecture 17 Slides.pdf#page=9|S9]]). Can it shatter two points? List all four labelings: $(-1,-1)$, $(-1,+1)$, $(+1,-1)$, $(+1,+1)$. A suitable $\mathbf{w}$ exists for each (for the two points drawn, for example $\mathbf{w}=(1,-1)$, $(0,-1)$, $(-1,1)$ and $(0,1)$ cover the four cases) ([[COGS 118A Lecture 17 Slides.pdf#page=10|S10]], [[COGS 118A Lecture 17 Slides.pdf#page=12|S12]]). **Yes, it shatters the two points.**

> [!example] Worked example
> **A circle centered at the origin.** $f(\mathbf{x};w)=sign(\mathbf{x}^T\mathbf{x}-w)$ with $\mathbf{x}\in\mathbb{R}^2$ and free parameter $w\in\mathbb{R}$; the boundary $\mathbf{x}^T\mathbf{x}-w=0$ is a circle of radius $\sqrt{w}$ ([[COGS 118A Lecture 17 Slides.pdf#page=14|S14]]). Points outside the circle are $+1$ and points inside are $-1$. %%T 5:05%% %%T 5:33%%
> - Both $-1$: a large circle around both points works. Both $+1$: a small circle works. The nearer point $-1$ and the farther point $+1$: a circle between them works. The nearer point $+1$ and the farther point $-1$ is the one labeling that fails: a circle too small makes both points $+1$, and a circle large enough to make the farther point $-1$ makes the nearer point $-1$ too. So the answer is **No** ([[COGS 118A Lecture 17 Slides.pdf#page=14|S14]]). %%T 24:46%% %%T 25:09%%
> - The failure comes from the design: the circle is forced to be centered at the origin. %%T 25:41%%

Allowing the center to move adds a free parameter $\mathbf{a}$: $f(\mathbf{x};w,\mathbf{a})=sign((\mathbf{x}-\mathbf{a})\cdot(\mathbf{x}-\mathbf{a})-w)$, where $\mathbf{a}$ is the circle's center and $w$ is as before ([[COGS 118A Lecture 17 Slides.pdf#page=15|S15]]). With the extra parameter the disk can be placed around just one of the two points, so the failed configuration becomes solvable, and the power of the basic classifier increases. %%T 30:02%% %%T 30:56%% %%T 31:02%% %%T 33:20%%

The same point carries to three dimensions: the disk becomes a ball, and an origin-centered ball still cannot shatter two points. %%T 32:41%% %%T 32:59%%

### Understanding shattering on a line

$f(x;a,b)=sign(ax^2+b)$ with $x,a,b\in\mathbb{R}$ has a decision boundary made of a set of points on the axis, the $x$ values where $ax^2+b=0$ ([[COGS 118A Lecture 17 Slides.pdf#page=16|S16]]). Different $a,b$ give parabolas that cross the axis in different places, for example $a=1,b=-2$, $a=1,b=1$ and $a=-0.5,b=2$, and the sign of $a$ flips the parabola upside down ([[COGS 118A Lecture 17 Slides.pdf#page=17|S17]]). One point can be given either label by choosing a parabola whose axis crossings put the point inside or outside ([[COGS 118A Lecture 17 Slides.pdf#page=18|S18]]). Moving the parabola anywhere along the axis and flipping it is enough to shatter three points, but four points with alternating labels ($+,-,+,-$) cannot be done: the outer $+$ points force the middle ones to be $+$ as well. %%T 39:00%% %%T 41:29%% %%T 42:22%% %%T 43:03%% %%T 43:11%% So the VC dimension of this classifier is 3. %%T 43:34%%

## Definition of VC dimension

Given machine $f$, the VC dimension $h$ is the **maximum** number of points that **can** (there exists any situation) be arranged so that $f$ can shatter them ([[COGS 118A Lecture 17 Slides.pdf#page=21|S21]]).

> [!definition]
> **VC dimension ($h$)**: the maximum number of points a classifier $f$ can shatter ([[COGS 118A Lecture 17 Slides.pdf#page=29|S29]]). It defines the maximum capability of $f$ ([[COGS 118A Lecture 17 Slides.pdf#page=30|S30]]).

How to find it ([[COGS 118A Lecture 17 Slides.pdf#page=29|S29]], [[COGS 118A Lecture 17 Slides.pdf#page=30|S30]]):
1. Check shattering sequentially for $n=1,2,3,\dots$ until it fails ([[COGS 118A Lecture 17 Slides.pdf#page=29|S29]]).
2. For a given $n$, you only need to find one arrangement of $n$ non-overlapping points that works. You do not have to shatter every possible set of $n$ points ([[COGS 118A Lecture 17 Slides.pdf#page=30|S30]]). %%T 35:20%% %%T 35:39%%
3. Once the $n$ points are fixed, all $2^n$ labeling configurations must be classified correctly ([[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]). If one fails, $n$ fails ([[COGS 118A Lecture 17 Slides.pdf#page=30|S30]]).

> [!warning] Common confusion
> "Exists" and "all" apply to different things. For the points, you only need to find some arrangement. For the labels, you must handle every labeling of those points. ([[COGS 118A Lecture 17 Slides.pdf#page=30|S30]])

Example: for $f(\mathbf{x};w)=sign(\mathbf{x}^T\mathbf{x}-w)$ with $\mathbf{x}\in\mathbb{R}^2$ and free parameter $w\in\mathbb{R}$, the VC dimension is 1 ([[COGS 118A Lecture 17 Slides.pdf#page=21|S21]]). A single point can be labeled either way by the radius, but two points cannot be shattered (see above).

The analogy to hold onto: the VC dimension is the most stress you can take and still hit the score, so a higher VC dimension means more power ([[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]). %%T 16:15%% %%T 20:21%% %%T 20:35%%

## VC dimension of a linear classifier

**Theory.** The VC dimension of the set of oriented hyperplanes in $\mathbb{R}^r$ is $r+1$: you can always choose $r+1$ points, then choose one of them as origin so that the position vectors of the remaining $r$ points are linearly independent, but you can never choose $r+2$ such points ([[COGS 118A Lecture 17 Slides.pdf#page=3|S3]]).

For a linear classifier,
$$f(\mathbf{x};\mathbf{w},b)=sign(\mathbf{w}^T\mathbf{x}+b),\quad \mathbf{x},\mathbf{w}\in\mathbb{R}^r,\ b\in\mathbb{R}$$ ([[COGS 118A Lecture 17 Slides.pdf#page=3|S3]])
$\mathbf{x}$ is the input, $\mathbf{w}$ the weight vector, $b$ the bias, and $r$ the input dimension; the total number of parameters is $r+1$ ([[COGS 118A Lecture 17 Slides.pdf#page=3|S3]]). The decision stump, logistic regression classifier and SVM are all linear classifiers of this form, so their VC dimension is $r+1$ ([[COGS 118A Lecture 17 Slides.pdf#page=4|S4]]).

In the plane ($\mathbf{x}\in\mathbb{R}^2$, $\mathbf{w}\in\mathbb{R}^2$, $b\in\mathbb{R}$) the VC dimension is 3 ([[COGS 118A Lecture 17 Slides.pdf#page=22|S22]]). The proof checks $n=1,2,3,4$:

| Points | Labelings to check | Result |
| --- | --- | --- |
| 1 | $y_1=+1$ and $y_1=-1$: a line with $\mathbf{w}$ pointing to the correct side for each | Yes ([[COGS 118A Lecture 17 Slides.pdf#page=22\|S22]]) |
| 2 | All 4 labelings: a separating line for each | Yes ([[COGS 118A Lecture 17 Slides.pdf#page=25\|S25]]) |
| 3 (not collinear, as drawn) | All 8 labelings: a separating line for each | Yes ([[COGS 118A Lecture 17 Slides.pdf#page=27\|S27]]) |
| 4 | Some labeling fails, for example the diagonal pairing $y_1=-1,y_4=+1$ with $y_2=-1,y_3=+1$, where no line separates the classes | No ([[COGS 118A Lecture 17 Slides.pdf#page=28\|S28]]) |

Three points give $2^3=8$ configurations, and a separating line can be found for each; four points fail, so $h=3$ ([[COGS 118A Lecture 17 Slides.pdf#page=28|S28]]). %%T 48:06%% %%T 48:51%%

**General rule**: for $\mathbf{w},\mathbf{x}\in\mathbb{R}^r$ and $b\in\mathbb{R}$, $VCD(sign(\mathbf{w}\cdot\mathbf{x}+b))=r+1$ ([[COGS 118A Lecture 17 Slides.pdf#page=28|S28]]). This is an important conclusion: in $\mathbb{R}^2$ it is 3 and in $\mathbb{R}^3$ it is 4. **(instructor emphasis)** %%T 50:24%% %%T 50:46%%

## Structural risk minimization

Let $\phi(f)$ be the set of functions representable by $f$. Suppose $\phi(f_1)\subseteq\phi(f_2)\subseteq\cdots\phi(f_n)$, a nested family of classifiers ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]). Then $h(f_1)\le h(f_2)\le\cdots h(f_n)$ ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]).

To decide which machine to use, train each one and make a table with its training error, its generalization term (the square root in the bound) and the resulting upper bound on $e_{testing}$ ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]). Going from $f_1$ to $f_5$, the training error falls while the generalization term grows, so the upper bound is smallest in the middle: the choice in the example is the third machine ($f_3$, row C) ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]). %%T 53:27%% %%T 53:51%%

A machine that is too simple generalizes well but trains poorly, so its overall testing error is still too large. A machine that is too complex reaches almost zero training error but carves a zigzag decision boundary and has too large a generalization error. Pick a decent, small training error without being overly complex ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]). %T 54:15% %%T 54:31%% %%T 53:51%%

The principle: be simple enough to get a small training error with an easy objective. If a simple theory explains the data well enough, you do not need a more complicated one. %%T 56:14%% %%T 56:45%%

## Cross-validation

**Why.** The VC dimension theory is nice but impractical in many real-world situations ([[COGS 118A Lecture 17 Slides.pdf#page=32|S32]]). The bound is loose, and for non-linear classifiers computing the exact VC dimension is very challenging. Cross-validation is the empirical way to estimate generalization for almost any classifier. %%T 57:55%% %%T 58:11%% %%T 58:51%% %%T 58:58%% It works for both regression and classification ([[COGS 118A Lecture 17 Slides.pdf#page=33|S33]]).

### K-fold cross-validation

Start from a labeled training set, for example $S_{training}=\{(\mathbf{x}_1,+1),(\mathbf{x}_2,-1),(\mathbf{x}_3,+1),(\mathbf{x}_4,+1),(\mathbf{x}_5,-1),(\mathbf{x}_6,-1),(\mathbf{x}_7,+1)\}$ ([[COGS 118A Lecture 17 Slides.pdf#page=33|S33]]). For 3-fold cross-validation split it into three subsets: $Sub_1=\{(\mathbf{x}_1,+1),(\mathbf{x}_2,-1)\}$, $Sub_2=\{(\mathbf{x}_6,-1),(\mathbf{x}_7,+1)\}$ and $Sub_3=\{(\mathbf{x}_3,+1),(\mathbf{x}_4,+1),(\mathbf{x}_5,-1)\}$ ([[COGS 118A Lecture 17 Slides.pdf#page=33|S33]]).

The procedure ([[COGS 118A Lecture 17 Slides.pdf#page=35|S35]]):

1. For $i=1$ to $k$: train classifier $f^{(i)}$ on a set that includes all the subsets but $Sub_i$, and compute its training error $e_{train}(f^{(i)})$ ([[COGS 118A Lecture 17 Slides.pdf#page=35|S35]]).
2. Compute the testing error $e(f^{(i)})$ on $Sub_i$ ([[COGS 118A Lecture 17 Slides.pdf#page=35|S35]]).
3. Fine-tune the model and hyperparameter to minimize the cross-validation error $\bar{e}=\frac{1}{k}\sum_i e(f^{(i)})$ ([[COGS 118A Lecture 17 Slides.pdf#page=35|S35]]), where $k$ is the number of folds, $f^{(i)}$ the classifier trained without $Sub_i$, and $e(f^{(i)})$ its error on $Sub_i$ ([[COGS 118A Lecture 17 Slides.pdf#page=35|S35]]).

For the first fold the testing error is $e_{testing}(f^{(1)})=\frac12[\mathbf{1}(y_1\ne f^{(1)}(\mathbf{x}_1))+\mathbf{1}(y_2\ne f^{(1)}(\mathbf{x}_2))]$, the fraction of the held-out points misclassified, with $\mathbf{1}(\cdot)$ the indicator and $y_i$ the label ([[COGS 118A Lecture 17 Slides.pdf#page=34|S34]]). The variance across folds is $var=\frac1k\sum_i(e_{testing}(f^{(i)})-\bar{e})^2$ ([[COGS 118A Lecture 17 Slides.pdf#page=34|S34]]).

Key points:
- Each fold is a simulation of the testing situation ([[COGS 118A Lecture 17 Slides.pdf#page=34|S34]]). The held-out subset plays the role of unseen test data. %%T 1:00:44%% %%T 1:01:47%%
- The weights differ from fold to fold, because each $f^{(i)}$ is trained on different data ([[COGS 118A Lecture 17 Slides.pdf#page=34|S34]]).
- **The purpose of cross-validation is to find the "optimal" hyperparameter, not the weights** ([[COGS 118A Lecture 17 Slides.pdf#page=34|S34]]). **(instructor emphasis)** %%T 1:03:41%% %%T 1:03:47%%
- Labels are never changed. Only the partition into training and held-out subsets varies. %%T 59:55%% %%T 1:00:27%%

> [!warning] Common confusion
> The hyperparameter $C$ cannot simply be minimized together with the other parameters: the total loss is smallest at $C=0$, which is useless. So $C$ is found by searching candidate values and comparing their cross-validation errors. %%T 59:35%% %%T 1:05:30%% %%T 1:05:37%% %%T 1:05:54%%

> [!warning] Common confusion
> Never use real test data while training or tuning. Mixing test data into training makes results invalid, and reviewers see only your numbers, not your implementation. The held-out folds in cross-validation are simulated testing, not the real test set. %%T 1:06:37%% %%T 1:06:49%% %%T 1:07:35%% %%T 1:07:49%%

### What cross-validation answers

Cross-validation helps decide which model (linear or nonlinear) to use, how to fine-tune the hyperparameter, whether enough data has been collected for training, and whether a hypothesis is statistically significant ([[COGS 118A Lecture 17 Slides.pdf#page=36|S36]]).

| Pros | Cons |
| --- | --- |
| Easy to implement | Time-consuming to compute |
| Works well on both small and large training data | Not needed when your data is truly large: a hold-out dataset is sufficient ([[COGS 118A Lecture 17 Slides.pdf#page=37\|S37]]) |
| Widely used in data analysis | |

([[COGS 118A Lecture 17 Slides.pdf#page=37|S37]]) With a very large dataset, overfitting is hard, so setting aside one validation set and skipping the repetitions works. %%T 1:11:36%% %%T 1:11:49%% %%T 1:11:52%%

### Using it: two examples

> [!example] Worked example
> **Choosing the hyperparameter $C$.** The task is to find the best value of $C$ for an SVM trained to minimize $\mathcal{L}(\mathbf{w},b)=\frac{1}{2}||\mathbf{w}||^2+C\sum_{i=1}^{n}(1-y_i(\mathbf{w}^T\mathbf{x}_i+b))_+$, where $\mathbf{w}$ is the weight vector, $b$ the bias, $y_i$ the label, $\mathbf{x}_i$ the sample and $C$ the weight on the loss ([[COGS 118A Lecture 17 Slides.pdf#page=38|S38]]). For each candidate $C$, run the cross-validation and compute $\bar{e}=\frac13[e(f^{(1)})+e(f^{(2)})+e(f^{(3)})]$ ([[COGS 118A Lecture 17 Slides.pdf#page=38|S38]]). The candidates give $\bar{e}_{C=0}=0.38$, $\bar{e}_{C=0.1}=0.30$, $\bar{e}_{C=1.0}=0.15$, $\bar{e}_{C=10.0}=0.10$ and $\bar{e}_{C=100.0}=0.25$, so the best is $C=10.0$ with the smallest error ([[COGS 118A Lecture 17 Slides.pdf#page=38|S38]]). %%T 1:12:38%%

> [!example] Worked example
> **Choosing the classifier type.** With many design choices for classifier types and configurations (often decided by hyperparameters), run the same cross-validation for each candidate ([[COGS 118A Lecture 17 Slides.pdf#page=39|S39]]). The errors are $\bar{e}_{perceptron}=0.39$, $\bar{e}_{SVM}=0.19$, $\bar{e}_{NN}=0.27$, $\bar{e}_{Tree1}=0.38$ and $\bar{e}_{Tree2}=0.35$, so SVM is chosen ([[COGS 118A Lecture 17 Slides.pdf#page=39|S39]], [[COGS 118A Lecture 17 Slides.pdf#page=40|S40]]). The comparison is fair even though the classifiers have different complexity, because every one is scored by its average cross-validation error. %%T 1:13:40%% %%T 1:13:49%% %%T 1:13:54%%

Cross-validation does not, by itself, cause a problem of overfitting when many hyperparameters are tried, except in strange corner cases. %%T 1:14:37%% %%T 1:14:47%% %%T 1:14:51%%

## Know for the exam

- [ ] Explain what VC dimension measures and why it is related to, but not the same as, the number of parameters ([[COGS 118A Lecture 17 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]).
- [ ] Write the VC bound and say which terms shrink with more data and which grow with $h$ ([[COGS 118A Lecture 17 Slides.pdf#page=8|S8]]).
- [ ] State the definition of shattering, and why there are $2^n$ labelings to check ([[COGS 118A Lecture 17 Slides.pdf#page=9|S9]], [[COGS 118A Lecture 17 Slides.pdf#page=20|S20]]).
- [ ] Decide whether a given classifier can shatter two points by trying all four labelings (linear through the origin: yes; circle at the origin: no) ([[COGS 118A Lecture 17 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 17 Slides.pdf#page=14|S14]]).
- [ ] Compute a VC dimension by testing $n=1,2,3,\dots$ until it fails, with "exists" for the points and "all" for the labelings ([[COGS 118A Lecture 17 Slides.pdf#page=30|S30]]).
- [ ] Know that the VC dimension of a linear classifier in $\mathbb{R}^r$ is $r+1$, and 3 in the plane, with the 4-point failure ([[COGS 118A Lecture 17 Slides.pdf#page=28|S28]]). **(instructor emphasis)** %%T 50:24%%
- [ ] Use a table of training error, generalization term and bound to choose among nested classifiers ([[COGS 118A Lecture 17 Slides.pdf#page=31|S31]]).
- [ ] Run $k$-fold cross-validation and compute $\bar{e}$ ([[COGS 118A Lecture 17 Slides.pdf#page=35|S35]]).
- [ ] Say that the purpose of cross-validation is the hyperparameter, not the weights ([[COGS 118A Lecture 17 Slides.pdf#page=34|S34]]). **(instructor emphasis)** %%T 1:03:41%%
- [ ] Choose a hyperparameter or a classifier from a list of cross-validation errors, and state the pros and cons of cross-validation ([[COGS 118A Lecture 17 Slides.pdf#page=37|S37]], [[COGS 118A Lecture 17 Slides.pdf#page=38|S38]], [[COGS 118A Lecture 17 Slides.pdf#page=39|S39]]).
