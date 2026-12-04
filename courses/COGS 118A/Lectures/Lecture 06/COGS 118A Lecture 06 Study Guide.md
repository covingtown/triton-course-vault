# COGS 118A Lecture 06: Estimation

Slides S38–S86 (convexity onward) were not reached in this class and are not covered here.

## What this lecture is about

You finish the decision stump classifier, one of the simplest classifiers, and see exactly how it is trained ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]). Then you meet the machinery for estimation: monotonic functions, argmin and argmax, and the idea that learning means searching for the best parameters $W$ of a loss function ([[COGS 118A Lecture 06 Slides.pdf#page=32|S32]]). The material ends with the vocabulary of optimization (global versus local optimum, "minimum" versus "minimal") ([[COGS 118A Lecture 06 Slides.pdf#page=36|S36]]). Midterm I logistics are also announced ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]).

## Midterm I

- Midterm I is on 10/22/2026 (Thursday), 3:30PM-4:50PM, in Center Hall Room 115 (or by arrangement) ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]).
- It is open-book, but large language model (LLM) empowered and/or AI assisted Q&A systems such as ChatGPT are not allowed during the exam ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]).
- The material covered runs up to the 10/20/2026 (Tuesday) lecture, and a study guide along with a practice exam will be provided later that week ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]).
- Laptops may be used to open the course materials, your homework and your own work, but not to look up solutions online or to use AI ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]) %%T 31:03%% %%T 31:19%% %%T 31:31%%.
- Expect multiple-choice questions, fill-in-the-blank questions where you supply missing numbers, true/false and conceptual questions, and a little work by hand, such as deriving a decision boundary. Exact code is probably not asked, though that is not guaranteed ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]) %%T 34:49%% %%T 34:57%% %%T 35:06%% %%T 35:32%%.
- The practice exam on Canvas has an answer key and a similar flavor; the real exam is on paper, in person ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]) %%T 31:46%% %%T 31:57%% %%T 32:06%% %%T 32:38%%.

## The decision stump classifier

### What it is and why you study it

A decision stump is one of the simplest classifiers. It learns to look at one feature only and finds the "best" threshold to make a decision ([[COGS 118A Lecture 06 Slides.pdf#page=4|S4]]). After training, all that is stored is the feature index and the threshold, so the model complexity is extremely low ([[COGS 118A Lecture 06 Slides.pdf#page=4|S4]]). Testing is just as cheap: one comparison on one feature, no matter how many features each sample has ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]) %%T 18:19%%.

Its restriction is real: the decision boundary is orthogonal to one axis and cannot rotate, and every other feature is ignored. Allowing a rotated boundary is left for later classes ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]) %%T 16:06%% %%T 16:46%%.

It is still practically very useful, because it can be adopted as a basic component of other classifiers: as a weak classifier in AdaBoost and for each tree node in a KD-tree ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]).

Three advantages to remember ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]) %%T 18:55%%:

1. The trained result is globally optimal for the stump form, and running training again returns the same answer.
2. Training is cheap.
3. Testing is cheaper still.

### Setup and notation

The training set is $S_{training} = \{(\mathbf{x}_i, y_i), i = 1..n\}$ ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]]).

- $n$ is the number of training samples; $i$ indexes them ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]]).
- $\mathbf{x} = (x_1, ..., x_m), x_j \in \mathbb{R}, \mathbf{x} \in \mathbb{R}^m$: each sample is a vector of $m$ real-valued features, and $x_j$ is feature $j$ ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]]).
- $y \in \{-1, +1\}$ is the label ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]]).

Some people use $y \in \{0, 1\}$ instead, with class 0 the negative and class 1 the positive ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]]). When data arrive labeled 0 and 1, the course converts them to $-1$ and $+1$ to stay consistent %%T 14:02%% %%T 14:07%%. The same stump written with 0/1 outputs appears in [[COGS 118A Lecture 06 Slides.pdf#page=25|S25]].

The stump classifier is ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]])

$$f(\mathbf{x}, j, Th) = \begin{cases} +1 & if\ \mathbf{x}(j) \geq Th \\ -1 & otherwise \end{cases}$$
($\mathbf{x}(j)$ is feature $j$ of the sample $\mathbf{x}$, $j$ is which feature to look at, and $Th$ is the threshold) ([[COGS 118A Lecture 06 Slides.pdf#page=5|S5]]).

The optimal stump $f(\mathbf{x}, j^*, Th^*)$ minimizes the training error ([[COGS 118A Lecture 06 Slides.pdf#page=6|S6]]):

$$e_{training} = \frac{1}{n}\sum_{i=1}^{n} \mathbf{1}(y_i \neq f(\mathbf{x}_i))$$
$\mathbf{1}(\cdot)$ ([[COGS 118A Lecture 06 Slides.pdf#page=6|S6]]) is 1 when the statement inside is true (a mistake) and 0 otherwise, so the sum counts the training samples whose label $y_i$ differs from the prediction $f(\mathbf{x}_i)$, and dividing by $n$ turns the count into a fraction ([[COGS 118A Lecture 06 Slides.pdf#page=6|S6]]). The indicator $\mathbf{1}$ is not defined in words; the meaning above is read from how the formula is used.

The best feature and threshold are ([[COGS 118A Lecture 06 Slides.pdf#page=6|S6]])

$$(j^*, Th^*) = \arg\min_{j, Th} e_{training}(j, Th) = \arg\min_{j,Th} \frac{1}{n}\sum_{i=1}^{n} \mathbf{1}(y_i \neq f(\mathbf{x}_i, j, Th))$$
($j^*$ and $Th^*$ are the winning feature index and threshold; $f(\mathbf{x}_i, j, Th)$ is the stump with that feature and threshold) ([[COGS 118A Lecture 06 Slides.pdf#page=6|S6]]).

### Training: try everything, keep the best

Training is an exhaustive search ([[COGS 118A Lecture 06 Slides.pdf#page=7|S7]]):

1. For each feature $j = 1$ to $m$ ([[COGS 118A Lecture 06 Slides.pdf#page=7|S7]]),
2. for each threshold $Th$ from $min\_val\_j$ to $max\_val\_j$ (the smallest to the largest value of that feature) ([[COGS 118A Lecture 06 Slides.pdf#page=7|S7]]),
3. compute $e_{training}(j, Th) = \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f(\mathbf{x}_i, j, Th))$ ([[COGS 118A Lecture 06 Slides.pdf#page=7|S7]]),
4. report the $(j^*, Th^*)$ with the lowest $e_{training}(j, Th)$ ([[COGS 118A Lecture 06 Slides.pdf#page=7|S7]]).

In practice you keep a running best: whenever a feature and threshold give a smaller error than the best so far, you save it, otherwise you skip it %%T 22:07%% %%T 24:01%%. Only a discretized set of thresholds is tried, not every real number %%T 22:45%%.

Because training checks every possibility, no talk of convexity is needed for the stump, and every run returns the same unique best solution given the stump form ([[COGS 118A Lecture 06 Slides.pdf#page=7|S7]]) %%T 48:52%% %%T 49:12%%.

### Which side is positive: the min over two signs

The positive class can sit on the right of the threshold or on the left. The two versions are $f(\mathbf{x}, j, Th) = +1$ if $\mathbf{x}(j) \geq Th$, or $f(\mathbf{x}, j, Th) = +1$ if $\mathbf{x}(j) \leq Th$, and the otherwise branch is $-1$ ([[COGS 118A Lecture 06 Slides.pdf#page=11|S11]]). They are written $f_{\geq}$ and $f_{\leq}$ ([[COGS 118A Lecture 06 Slides.pdf#page=12|S12]]). The figure shows a vertical threshold line for $x_1$ and a horizontal one for $x_2$, each labeled with the two possible class assignments on either side ([[COGS 118A Lecture 06 Slides.pdf#page=12|S12]]).

So at each threshold, training scores both and keeps the better one %%T 21:43%%:

$$e_{training}(j, Th) = min\left(\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f_{\geq}(\mathbf{x}_i, j, Th)),\ \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f_{\leq}(\mathbf{x}_i, j, Th))\right)$$
($f_{\geq}$ and $f_{\leq}$ are the two stump versions above, and the $min$ picks whichever makes fewer mistakes) ([[COGS 118A Lecture 06 Slides.pdf#page=14|S14]]).

> [!example] Worked example
> The scatter plot has red points $y = +1$ and black points $y = -1$ in the $(x_1, x_2)$ plane. With the stump $f$ from above, a vertical line near the left puts the labels $y = -1$ on its left and $y = +1$ on its right ([[COGS 118A Lecture 06 Slides.pdf#page=3|S3]]). A horizontal line for feature 2 has $y = +1$ above and $y = -1$ below ([[COGS 118A Lecture 06 Slides.pdf#page=3|S3]]). Training tries both features and every threshold, with both sign choices, and keeps whichever line leaves the fewest mistakes. Spreading of the classes along $x_2$ made $x_2$ a more informative feature than $x_1$, where the two classes overlap %%T 15:24%% %%T 15:32%% %%T 15:35%%.

### A stump is a linear classifier

A stump is equivalent to a linear classifier %%T 39:11%%. In the weight-and-bias form of a linear classifier, the weight vector is zero everywhere except the entry for the chosen feature (positive when the positive class is above the threshold, negative when it is below), and the bias is set by the threshold. No slide shows this; it was worked through aloud only %%T 44:00%%.

### Recap

Intuition: find the best feature at the best threshold to separate the two classes. Only that one feature is needed at test time; only the feature index and one threshold are stored; computational complexity is also very low since only one comparison is needed ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]).

## Monotonic functions

A function is monotonic if it keeps the order of its inputs, either always increasing or always decreasing. The examples are the line $f(x) = ax + b$ with $a > 0$, $e^x$ and $\ln(x)$, all monotonically increasing ([[COGS 118A Lecture 06 Slides.pdf#page=16|S16]]); $f(x) = -x + b$ is monotonically decreasing ([[COGS 118A Lecture 06 Slides.pdf#page=23|S23]]).

> [!definition]
> A function $g(v)$ is monotonically increasing if for all $v_1 > v_2$ it is always true that $g(v_1) > g(v_2)$ ([[COGS 118A Lecture 06 Slides.pdf#page=30|S30]]). The relative ranking is kept; the actual values can be squished or stretched. The relative ranking is the point: whatever amounts of money people hold, an increasing change applied to everyone keeps the same order %%T 52:42%% %%T 52:46%% %%T 55:18%%.

Why care? In machine learning, monotonicity of functions is used to significantly reduce the difficulty/complexity of an estimation/learning problem ([[COGS 118A Lecture 06 Slides.pdf#page=23|S23]]). Using that property lets you significantly reduce the complexity of estimation %%T 54:45%% %%T 54:49%%.

Rules to know, each tested by an in-class poll ([[COGS 118A Lecture 06 Slides.pdf#page=21|S21]]), where $f$ and $g$ are monotonically increasing:

| If both functions are monotonically increasing | Result | Source |
| --- | --- | --- |
| $-f(x)$ | monotonically decreasing: Yes | [[COGS 118A Lecture 06 Slides.pdf#page=17\|S17]] |
| $\ln f(x)$, when $f(x) \in R^+$ | monotonically increasing: Yes | [[COGS 118A Lecture 06 Slides.pdf#page=19\|S19]] |
| $f(x) + g(x)$ | monotonically increasing: Yes | [[COGS 118A Lecture 06 Slides.pdf#page=21\|S21]] |
| $f(x) - g(x)$ | It depends | [[COGS 118A Lecture 06 Slides.pdf#page=22\|S22]] |

%%T 59:50%% %%T 1:00:07%% %%T 1:00:19%% %%T 1:02:07%%

> [!warning] Common confusion
> Adding monotonically increasing functions keeps them increasing, but subtracting one from the other tells you nothing: $f(x) - g(x)$ "depends" ([[COGS 118A Lecture 06 Slides.pdf#page=22|S22]]) %%T 1:01:52%%.

## argmin and argmax

$\arg\min$ and $\arg\max$ are two commonly used terms in machine learning and optimization, because learning is a process in which the "best" model parameters are to be learned ([[COGS 118A Lecture 06 Slides.pdf#page=26|S26]]).

> [!definition]
> The operator $\arg\min$ defines the optimal value (in the argument of function $L()$) $w^*$ that minimizes $L(w)$: $w^* = \arg\min_w L(w)$. It does not return the value of $L(w)$ ([[COGS 118A Lecture 06 Slides.pdf#page=28|S28]]). Likewise, $w^* = \arg\max_w G(w)$ gives the $w^*$ that maximizes $G(w)$, not the value of $G(w)$ ([[COGS 118A Lecture 06 Slides.pdf#page=29|S29]]).

The analogy: asking who is the richest person in the world is a question about the person, not the amount of money; the answer is the person (the argmax), not the $487 billion ([[COGS 118A Lecture 06 Slides.pdf#page=26|S26]]) %%T 45:34%%. In the plots, $w^*$ is the position on the $w$ axis where the curve is lowest (for $\arg\min$) or highest (for $\arg\max$) ([[COGS 118A Lecture 06 Slides.pdf#page=28|S28]], [[COGS 118A Lecture 06 Slides.pdf#page=29|S29]]).

### Flipping between argmin and argmax

$$w^* = \arg\min_w L(w) = \arg\max_w -L(w)$$
($L(w)$ is a function of the parameter $w$) ([[COGS 118A Lecture 06 Slides.pdf#page=27|S27]]).

In the richest-person form: $\text{person}^{richest} = \arg\max_{\text{person}} NetWorth(\text{person}) = \arg\min_{\text{person}} -NetWorth(\text{person})$, and $\text{person}^{richest} = \text{person}^{-poorest}$ ([[COGS 118A Lecture 06 Slides.pdf#page=27|S27]]). Turn everyone's assets into debt and the richest person becomes the poorest %%T 1:05:52%%. Know how to flip them, depending on whether the function you apply is monotonically increasing or decreasing %%T 1:10:04%% %%T 1:10:14%%.

### Applying a monotonically increasing function does not move the solution

If $g(v)$ is monotonically increasing, then ([[COGS 118A Lecture 06 Slides.pdf#page=30|S30]])

$$w^* = \arg\min_w L(w) = \arg\min_w g(L(w))$$
($L(w)$ is the loss and $g$ is applied to its value) ([[COGS 118A Lecture 06 Slides.pdf#page=30|S30]]). For example, with $g(v) = 2 \times v + 10$, $w^* = \arg\min_w L(w) = \arg\min_w 2 \times L(w) + 10$ ([[COGS 118A Lecture 06 Slides.pdf#page=30|S30]]). Nothing about $L(w)$ itself needs to be increasing or decreasing for this to hold %%T 1:08:41%%. The intuition: if everyone's assets are halved and everyone gets the same raise, the richest person is still the richest %%T 1:09:16%%.

### The log trick

$\ln(v)$ is monotonically increasing: for all $v_1 > v_2$, $\ln(v_1) > \ln(v_2)$ ([[COGS 118A Lecture 06 Slides.pdf#page=31|S31]]). So

$$w^* = \arg\max_w G(w) = \arg\max_w \ln(G(w)) = \arg\min_w -\ln(G(w))$$
($G(w)$ is the function being maximized; the last step uses the minus sign flip from above) ([[COGS 118A Lecture 06 Slides.pdf#page=31|S31]]).

This is why the log is so valuable. The recap applies it to a product over the $n$ samples ([[COGS 118A Lecture 06 Slides.pdf#page=23|S23]]), so:

$$w^* = \arg\max_w \prod_{i=1}^{n} p(y_i|x_i; w) = \arg\max_w \ln\left[\prod_{i=1}^{n} p(y_i|x_i; w)\right] = \arg\min_w -\sum_{i=1}^{n} \ln[p(y_i|x_i; w)]$$
Here $w$ is the parameter being learned ([[COGS 118A Lecture 06 Slides.pdf#page=23|S23]]), $x_i$ and $y_i$ are the $i$-th sample and label, and $n$ is the number of samples. The meaning of $p(y_i|x_i; w)$ is not defined in words. A product of $n$ terms is hard to work with, especially for derivatives, while the log turns it into a sum where each term can be handled separately %%T 57:16%% %%T 58:59%% %%T 59:27%%. The log is a particularly convenient monotonic function for this reason %%T 59:30%%.

## Why optimization and estimation matter in machine learning

The test error decomposes as $e_{testing} = e_{training} + generalization(f)$ ([[COGS 118A Lecture 06 Slides.pdf#page=32|S32]]). Ideally you minimize $e_{testing}$; for the moment you minimize $e_{training}$, that is, $\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f(\mathbf{x}_i; W))$ ([[COGS 118A Lecture 06 Slides.pdf#page=32|S32]]). In general, $W^* = \arg\min_W \mathcal{L}(W)$ where $\mathcal{L}(W) = e_{training}$ defines a loss/objective function in machine learning ([[COGS 118A Lecture 06 Slides.pdf#page=32|S32]]). The generalization term is not explained here.

Argmin is the natural tool because what you keep after training is the parameters $W$ ([[COGS 118A Lecture 06 Slides.pdf#page=32|S32]]): after training a large model, the data can be thrown away and the learned parameters are what remains %%T 1:12:32%% %%T 1:12:46%%.

Our goal is to find the "optimal" $W$ that minimizes the error (most of the time); sometimes there are other constraints, such as model complexity (for example, a full deep model cannot be afforded on local smartphone devices) ([[COGS 118A Lecture 06 Slides.pdf#page=33|S33]]).

For learning and estimation with convex functions, a pointer is given to Boyd and Vandenberghe's book *Convex Optimization* ([[COGS 118A Lecture 06 Slides.pdf#page=34|S34]]); a visual introduction to machine learning is linked at [[COGS 118A Lecture 06 Slides.pdf#page=35|S35]]. No content from either is given.

## Optimization vocabulary

The picture shows a loss curve with two basins: $w^*$ at the lower one and $w^\star$ at the higher one ([[COGS 118A Lecture 06 Slides.pdf#page=36|S36]]). In modern deep learning, loss functions really do have many local optima, so you are looking for the $w^*$ with the lowest $L(w)$ %%T 1:06:42%%.

> [!definition]
> 1. $w^*$ is a globally optimal solution if $w^* \in \Omega$ and $L(w^*) \leq L(w)\ \forall w \in \Omega$.
> 2. $w^\star$ is a locally optimal solution if there is a neighborhood $\mathcal{N}$ around $w$ such that $w^\star \in \Omega$ and $L(w^\star) \leq L(w),\ \forall w \in \mathcal{N} \cap \Omega$.
>
> ([[COGS 118A Lecture 06 Slides.pdf#page=36|S36]]) Not explained: what $\Omega$ is, beyond the set $w$ must belong to; the first definition is printed with $\theta^*$ where $w^*$ appears elsewhere, and $\theta$ is not defined.

To solve an optimization problem you often need, for all $w$, to check whether $w \in \Omega$, and to compute $L(w)$, $\nabla L(w)$ and $\nabla^2 L(w)$ ([[COGS 118A Lecture 06 Slides.pdf#page=36|S36]]). The symbols $\nabla L$ and $\nabla^2 L$ are not defined here.

Optimizers have changed over time; today, stochastic gradient descent type methods are used for complex problems instead of very complex optimization strategies %%T 1:13:44%% %%T 1:13:52%%.

### Minimum versus minimal

- **Minimum:** the smallest value of the objective function within a specific domain. It can be a global minimum (the absolute lowest value across the entire domain) or a local minimum (lower than at neighboring points, but maybe not the smallest overall) ([[COGS 118A Lecture 06 Slides.pdf#page=37|S37]]).
- **Minimal:** a more general, qualitative sense that something is "as small as possible" in a given context. It often implies no other solution is smaller or simpler, but it need not be the smallest numerical value ([[COGS 118A Lecture 06 Slides.pdf#page=37|S37]]).

"Minimum" is a specific calculated value; "minimal" describes something qualitatively reduced. The example given is the term "minimum wage" ([[COGS 118A Lecture 06 Slides.pdf#page=37|S37]]). These are subtle; in professional settings people tend to mix the two words %%T 1:18:02%%.

## Know for the exam

- [ ] State the midterm's date, time, rules (open-book, no LLM or AI Q&A) and coverage through the 10/20/2026 lecture ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]). **(exam scope)** %%T 30:28%%
- [ ] Expect multiple choice, fill in the blank, true/false and conceptual questions plus some by-hand work such as decision boundaries; exact code is unlikely ([[COGS 118A Lecture 06 Slides.pdf#page=2|S2]]). **(exam scope)** %%T 34:49%% %%T 35:32%%
- [ ] Write the stump $f(\mathbf{x}, j, Th)$ and the training error, and explain what $(j^*, Th^*) = \arg\min_{j,Th} e_{training}(j, Th)$ means ([[COGS 118A Lecture 06 Slides.pdf#page=6|S6]]).
- [ ] Run the stump training loop: all features, all thresholds, both sign choices, keep the lowest error ([[COGS 118A Lecture 06 Slides.pdf#page=14|S14]]).
- [ ] Explain why a stump has extremely low model complexity and why it is still used (AdaBoost, KD-tree) ([[COGS 118A Lecture 06 Slides.pdf#page=15|S15]]).
- [ ] Define monotonically increasing, and answer the four polls: $-f$, $\ln f$ for $f \in R^+$, $f+g$, $f-g$ ([[COGS 118A Lecture 06 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 06 Slides.pdf#page=19|S19]], [[COGS 118A Lecture 06 Slides.pdf#page=21|S21]], [[COGS 118A Lecture 06 Slides.pdf#page=22|S22]], [[COGS 118A Lecture 06 Slides.pdf#page=30|S30]]).
- [ ] Say what argmin returns (the argument, not the value) and convert between argmin and argmax with a minus sign ([[COGS 118A Lecture 06 Slides.pdf#page=28|S28]], [[COGS 118A Lecture 06 Slides.pdf#page=27|S27]]). **(instructor emphasis)** %%T 1:06:26%%
- [ ] Explain why a monotonically increasing function applied to $L(w)$ leaves $\arg\min$ unchanged, and why the log turns a product into a sum ([[COGS 118A Lecture 06 Slides.pdf#page=30|S30]], [[COGS 118A Lecture 06 Slides.pdf#page=23|S23]]).
- [ ] Write $e_{testing} = e_{training} + generalization(f)$ and $W^* = \arg\min_W \mathcal{L}(W)$ ([[COGS 118A Lecture 06 Slides.pdf#page=32|S32]]).
- [ ] Distinguish global from local optima and "minimum" from "minimal" ([[COGS 118A Lecture 06 Slides.pdf#page=36|S36]], [[COGS 118A Lecture 06 Slides.pdf#page=37|S37]]).
