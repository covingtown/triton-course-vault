# COGS 118A Lecture 18: K-nearest Neighborhood, Decision Tree, and Ensemble Learning

## What this lecture is about

Three families of classifiers are covered here. The k-nearest neighbor classifier labels a query point by the labels of the training points closest to it ([[COGS 118A Lecture 18 Slides.pdf#page=3|S3]]). The decision tree classifier splits the data recursively, guided by entropy, and assigns labels only at its leaves ([[COGS 118A Lecture 18 Slides.pdf#page=26|S26]], [[COGS 118A Lecture 18 Slides.pdf#page=32|S32]]). Ensemble methods (bagging, random forests and boosting) combine many classifiers into one ([[COGS 118A Lecture 18 Slides.pdf#page=57|S57]], [[COGS 118A Lecture 18 Slides.pdf#page=58|S58]]). A recap of the whole course comes last ([[COGS 118A Lecture 18 Slides.pdf#page=106|S106]]).

## K-nearest neighbor classifier

### The rule

Given a training set $S_{training} = \{(\mathbf{x}_i, y_i), i = 1..n\}$, the k-nearest neighbor rule classifies $\mathbf{x}$ by finding its $k$ nearest labeled samples and assigning the label that appears most often among them ([[COGS 118A Lecture 18 Slides.pdf#page=3|S3]]). It extends the nearest neighbor rule, which is the case $k=1$ ([[COGS 118A Lecture 18 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 18 Slides.pdf#page=4|S4]]).

> [!example] Worked example
> Circles are the samples with $y=+1$ and asterisks the samples with $y=-1$ ([[COGS 118A Lecture 18 Slides.pdf#page=4|S4]]).
> - $k=1$: the single closest sample to $\mathbf{x}$ decides. In one picture the closest sample is a circle, so $y=+1$ is assigned to $\mathbf{x}$ ([[COGS 118A Lecture 18 Slides.pdf#page=4|S4]]). In another picture the closest is an asterisk, so $y=-1$ is assigned ([[COGS 118A Lecture 18 Slides.pdf#page=5|S5]]).
> - $k=3$: the three closest samples vote. With 1 positive and 2 negative neighbors, $y=-1$ is assigned ([[COGS 118A Lecture 18 Slides.pdf#page=6|S6]]). With 2 positive and 1 negative, $y=+1$ is assigned ([[COGS 118A Lecture 18 Slides.pdf#page=7|S7]]).

Training and test points almost never coincide exactly, so the classifier cannot just look up an answer. It lets nearby memorized samples vote, like asking your closest friend (k = 1) or your three closest friends (k = 3) which movie to see. %%T 35:42%% %%T 36:32%% %%T 37:22%%

### Strengths and costs

- Very easy to implement and works very well in practice ([[COGS 118A Lecture 18 Slides.pdf#page=8|S8]], [[COGS 118A Lecture 18 Slides.pdf#page=23|S23]], [[COGS 118A Lecture 18 Slides.pdf#page=124|S124]]).
- It is a non-parametric model ([[COGS 118A Lecture 18 Slides.pdf#page=8|S8]]). Most k-nearest neighbor classifiers simply save every training sample. %%T 34:27%%
- Model complexity is too high when the training set is large, and computational complexity is high ([[COGS 118A Lecture 18 Slides.pdf#page=8|S8]], [[COGS 118A Lecture 18 Slides.pdf#page=23|S23]], [[COGS 118A Lecture 18 Slides.pdf#page=124|S124]]). The bottleneck is computing the distance from the test point to every single training sample. %%T 54:09%%

### From voting to a density estimate

Behind the vote is an estimate of how densely each class populates the neighborhood of the query point ([[COGS 118A Lecture 18 Slides.pdf#page=14|S14]]). Each training point carries a kernel, which works like an umbrella: the kernel's size is how wide the umbrella opens, and summing the umbrellas of the $K$ points gives the total $\sum_{k=1}^{K} f_k(x)$ ([[COGS 118A Lecture 18 Slides.pdf#page=13|S13]]). The kernel is written $\varphi(\frac{\mathbf{x}-\mathbf{x}_i}{h_n})$, with the kernel size $h_n$ set to 1, 0.5 or 0.2 ([[COGS 118A Lecture 18 Slides.pdf#page=10|S10]]). %%T 38:37%%

Kernel size trades smoothness against precision.
- With a small $h$ and few samples ($n = 1, 10, 100$), the estimate is spiky or jagged; with $n=\infty$ every kernel size gives the same smooth shape ([[COGS 118A Lecture 18 Slides.pdf#page=11|S11]], [[COGS 118A Lecture 18 Slides.pdf#page=12|S12]]).
- A big umbrella covers everywhere and smooths the result out; a small umbrella is more precise but leaves points uncovered. %%T 39:27%% %%T 39:52%% %%T 40:17%%

### The estimate and the two strategies

$$p_l(\mathbf{x}) \cong \frac{k_l(\mathbf{x})}{l \times V_l(\mathbf{x})}$$ ([[COGS 118A Lecture 18 Slides.pdf#page=14|S14]])

Here $\mathbf{x}$ is a test (query) data sample, $l$ is a hyper-parameter, $k_l(\mathbf{x})$ is the number of samples within the Region, and $V_l(\mathbf{x})$ is the volume of the Region ([[COGS 118A Lecture 18 Slides.pdf#page=14|S14]]). The formula is computed separately for the positive samples and for the negative samples, which gives $p_l(\mathbf{x}\mid y=+1)$ and $p_l(\mathbf{x}\mid y=-1)$ ([[COGS 118A Lecture 18 Slides.pdf#page=15|S15]]); the two are then compared with

$$p(y=+1\mid\mathbf{x}) = \frac{p_l(\mathbf{x}\mid y=+1)}{p_l(\mathbf{x}\mid y=-1)+p_l(\mathbf{x}\mid y=+1)}$$ ([[COGS 118A Lecture 18 Slides.pdf#page=15|S15]])

There are two ways to fix the balance between how many samples fall inside the region and how big the region is. %%T 42:23%%

| | Strategy I | Strategy II |
| --- | --- | --- |
| What is fixed | The region: $V_l(\mathbf{x}) = 1/\sqrt{l}$ ([[COGS 118A Lecture 18 Slides.pdf#page=15\|S15]]) | The count: $k_l = \sqrt{l}$ ([[COGS 118A Lecture 18 Slides.pdf#page=19\|S19]]) |
| What varies | The count $k_l(\mathbf{x})$ of samples inside the ball | The size of the ball, which grows until it includes $\sqrt{l}$ points ([[COGS 118A Lecture 18 Slides.pdf#page=19\|S19]]) |
| Example size | $l=9$ gives a ball of size $1/3$ ([[COGS 118A Lecture 18 Slides.pdf#page=15\|S15]]) | $l=9$ grows the ball to include $\sqrt{9}=3$ points ([[COGS 118A Lecture 18 Slides.pdf#page=19\|S19]]) |

Strategy I throws a fixed-size ball at the query point and counts what it hits; Strategy II keeps enlarging the ball until it has caught the required number of points. %%T 45:23%% %%T 48:18%% The size of the region is a hyper-parameter that you tune by cross-validation. %%T 47:28%%

> [!example] Worked example
> **Strategy I, $l=9$** (ball size $1/3$). Each term below is $p_l(\mathbf{x}\mid y=\pm1) \cong \frac{k_l(\mathbf{x})}{l\times V_l(\mathbf{x})}$ for one class ([[COGS 118A Lecture 18 Slides.pdf#page=15|S15]]).
> - 2 positives and 2 negatives inside the ball: both terms are $\propto \frac{2}{9\times(1/3)} \propto \frac{2}{3}$, so $p(y=+1\mid\mathbf{x}) = 0.5$ ([[COGS 118A Lecture 18 Slides.pdf#page=15|S15]]).
> - 2 positives and 1 negative: $\frac{2}{3}$ against $\frac{1}{3}$, so $p(y=+1\mid\mathbf{x}) = 0.66$ ([[COGS 118A Lecture 18 Slides.pdf#page=16|S16]]).
>
> **Strategy I, $l=4$** (ball size $1/2$).
> - 2 positives and 3 negatives: $\propto \frac{2}{4\times(1/2)} \propto 1$ against $\propto\frac{3}{2}$, so $p(y=+1\mid\mathbf{x}) = 0.4$ ([[COGS 118A Lecture 18 Slides.pdf#page=17|S17]]).
> - 3 positives and 1 negative: $\frac{3}{2}$ against $\frac{1}{2}$, so $p(y=+1\mid\mathbf{x}) = 0.75$ ([[COGS 118A Lecture 18 Slides.pdf#page=18|S18]]).

> [!example] Worked example
> **Strategy II, $l=9$** (grow the ball to include 3 points per class) ([[COGS 118A Lecture 18 Slides.pdf#page=19|S19]]). A class that reaches its 3 points with a smaller ball is denser at the query point, so it gets the larger probability. %%T 49:58%%
> - Region volumes 0.6 (positives) and 0.55 (negatives): $\frac{3}{9\times0.6} \propto \frac{3}{5.4}$ against $\frac{3}{9\times0.55} \propto \frac{3}{4.95}$, giving $p(y=+1\mid\mathbf{x}) = 0.48$ ([[COGS 118A Lecture 18 Slides.pdf#page=19|S19]]).
> - Region volumes 0.5 and 0.8: $\frac{3}{4.5}$ against $\frac{3}{7.2}$, giving 0.62 ([[COGS 118A Lecture 18 Slides.pdf#page=20|S20]]).
>
> **Strategy II, $l=4$** (2 points per class).
> - Volumes 0.3 and 0.35: $\frac{2}{1.2}$ against $\frac{2}{1.4}$, giving 0.53 ([[COGS 118A Lecture 18 Slides.pdf#page=21|S21]]).
> - Volumes 0.3 and 0.4: $\frac{2}{1.2}$ against $\frac{2}{1.6}$, giving 0.57 ([[COGS 118A Lecture 18 Slides.pdf#page=22|S22]]).

The traditional 1-nearest-neighbor classifier is simpler still: put the positives and negatives together and take the label of whichever single point is closest ([[COGS 118A Lecture 18 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 18 Slides.pdf#page=5|S5]]). %%T 51:13%%

## Decision tree classifier

### How it trains and tests

A decision tree is tested by running a sequence of decisions that ends at a leaf node, and the leaf gives the classification ([[COGS 118A Lecture 18 Slides.pdf#page=26|S26]], [[COGS 118A Lecture 18 Slides.pdf#page=48|S48]]). A decision node decides which path to pass the data on; a leaf (end) node holds the class or class probability ([[COGS 118A Lecture 18 Slides.pdf#page=48|S48]]). The general rule is divide-and-conquer ([[COGS 118A Lecture 18 Slides.pdf#page=48|S48]]).

Training is different from the classifiers you have seen so far, which minimize an explicit loss ([[COGS 118A Lecture 18 Slides.pdf#page=25|S25]]). A tree minimizes an objective function that is defined recursively for splitting, and no explicit error or loss is minimized ([[COGS 118A Lecture 18 Slides.pdf#page=26|S26]]). The reason: at an internal node the tree is not deciding whether the left side is positive or negative, only how to split the data. The label of a branch depends on how many positives and negatives land in it. %%T 56:14%% %%T 1:03:24%%

> [!warning] Common confusion
> A decision node does not classify anything. All positive-or-negative decisions happen at the leaf nodes, which is why there is no intermediate loss to write down ([[COGS 118A Lecture 18 Slides.pdf#page=27|S27]], [[COGS 118A Lecture 18 Slides.pdf#page=48|S48]]). %%T 56:14%%

A decision tree is in general not a parametric model: leaf nodes typically store the class labels of the training samples, and the depth and the number of leaf nodes increase when there is more training data ([[COGS 118A Lecture 18 Slides.pdf#page=28|S28]]). Some treat it as sitting between the two kinds, but it is mostly considered non-parametric. %%T 54:59%%

### Example: XOR

Four points sit at $(-1,1)$, $(1,1)$, $(-1,-1)$ and $(1,-1)$, with the two diagonal pairs in different classes ([[COGS 118A Lecture 18 Slides.pdf#page=29|S29]]). A tree with two levels of splits (first $x_1<0$ versus $x_1\ge 0$, then $x_2<0$ versus $x_2\ge 0$) gives four leaves, one for each quadrant ([[COGS 118A Lecture 18 Slides.pdf#page=29|S29]], [[COGS 118A Lecture 18 Slides.pdf#page=30|S30]]).

### Entropy: measuring how mixed a node is

Entropy is a statistical measure of how clean or pure a data distribution is ([[COGS 118A Lecture 18 Slides.pdf#page=32|S32]]). The higher the entropy, the more uncertain and mixed the distribution; the lower the entropy, the purer it is ([[COGS 118A Lecture 18 Slides.pdf#page=32|S32]]). It is used because either the left or the right node can turn out positive, so you cannot decide a node's label in advance ([[COGS 118A Lecture 18 Slides.pdf#page=32|S32]]). %%T 56:14%% In the pictured comparison of three distributions of $p(y\mid x)$, the one with its probability concentrated in a tall block (A) has the lowest entropy; a flat distribution is the most uncertain ([[COGS 118A Lecture 18 Slides.pdf#page=34|S34]], [[COGS 118A Lecture 18 Slides.pdf#page=35|S35]]). Another way to say it: entropy measures how valuable it would be to know $x$ under $p(x)$ ([[COGS 118A Lecture 18 Slides.pdf#page=38|S38]]).

$$H(X) = -\sum_i P(X=x_i)\log P(X=x_i) \qquad \text{(discrete)}$$
$$H(X) = -\int p(x)\log p(x)\,dx \qquad \text{(continuous)}$$ ([[COGS 118A Lecture 18 Slides.pdf#page=36|S36]])

$X$ is the random variable and $P(X=x_i)$ (or the density $p(x)$) is its probability ([[COGS 118A Lecture 18 Slides.pdf#page=36|S36]]). Worked values:

| Distribution | Entropy |
| --- | --- |
| 0.5, 0.5 | $H(X) = -(0.5\times\log 0.5+0.5\times\log 0.5)\approx 0.30$ ([[COGS 118A Lecture 18 Slides.pdf#page=36\|S36]]) |
| 0.9, 0.1 | $H(X) = -(0.9\times\log 0.9+0.1\times\log 0.1)\approx 0.14$ ([[COGS 118A Lecture 18 Slides.pdf#page=36\|S36]]) |
| 0.1, 0.9 | the same expression, $\approx 0.14$ ([[COGS 118A Lecture 18 Slides.pdf#page=36\|S36]]) |

The even split is the most uncertain, and the lopsided splits are less so ([[COGS 118A Lecture 18 Slides.pdf#page=36|S36]]). The log base is not stated.

**Joint entropy** extends this to two variables:

$$H(X,Y) = -\sum_{i,j}P(X=x_i,Y=y_j)\log P(X=x_i,Y=y_j)$$ ([[COGS 118A Lecture 18 Slides.pdf#page=37|S37]])

$P(X=x_i,Y=y_j)$ is the joint probability ([[COGS 118A Lecture 18 Slides.pdf#page=37|S37]]). For the table with entries 0.2, 0.4, 0.35 and 0.05, $H(X,Y) = -[0.2\log0.2+0.4\log0.4+0.35\log0.35+0.05\log0.05] = 1.2$ ([[COGS 118A Lecture 18 Slides.pdf#page=37|S37]]). The title of the joint-entropy page also mentions mutual information, but no definition is given ([[COGS 118A Lecture 18 Slides.pdf#page=37|S37]]).

### What makes a good tree

1. For the same training error, a shallow tree is preferred over a deep tree: low complexity ([[COGS 118A Lecture 18 Slides.pdf#page=33|S33]]).
2. For the same number of nodes, a balanced tree is preferred over an unbalanced tree: less overfitting ([[COGS 118A Lecture 18 Slides.pdf#page=33|S33]]).

If one split already separates the data completely you are done; the simpler tree is the better one ([[COGS 118A Lecture 18 Slides.pdf#page=33|S33]]). %%T 1:00:51%% Uncertainty is bad when splitting, so each split should lower the entropy of the left and right sets ([[COGS 118A Lecture 18 Slides.pdf#page=32|S32]], [[COGS 118A Lecture 18 Slides.pdf#page=33|S33]]). %%T 1:01:16%% %%T 1:01:41%%

### C4.5 (J. Quinlan)

C4.5 trains in two parts: tree construction (divide-and-conquer) and tree pruning, which acts in a way like cross-validation to reduce generalization error ([[COGS 118A Lecture 18 Slides.pdf#page=39|S39]]).

**Construction.** Hunt's method builds a tree from a set $S$ of training samples, and the set $S$ falls into one of three possibilities: (1) $S$ contains one or more samples that all belong to a single class; (2) $S$ contains no samples; (3) $S$ contains samples that belong to a mixture of classes ([[COGS 118A Lecture 18 Slides.pdf#page=40|S40]]). What to do in each case is not explained.

For the mixed case, the tree is built recursively: at each step it finds the feature at a particular value that maximizes the gain (minimizes the cost) ([[COGS 118A Lecture 18 Slides.pdf#page=41|S41]]).

$$f^* = \arg\max_f \; gain(S^{(f)}_{left}) + gain(S^{(f)}_{right}) - gain(S)$$
$$gain(S) = -|S|\times Entropy(Y_S)$$ ([[COGS 118A Lecture 18 Slides.pdf#page=43|S43]])

Here $f$ is a candidate split, $S_{left}^{(f)}$ and $S_{right}^{(f)}$ are the two sets it produces, $|S|$ is the number of samples in $S$ and $Entropy(Y_S)$ is the entropy of the labels in $S$ ([[COGS 118A Lecture 18 Slides.pdf#page=43|S43]]). Because $gain(S)=-|S|\times Entropy(Y_S)$, maximizing the gain picks the split whose two sides have the smallest size-weighted entropy ([[COGS 118A Lecture 18 Slides.pdf#page=43|S43]]). %%T 1:02:58%%

> [!example] Worked example
> Six samples (three with $y=+1$, three with $y=-1$) can be cut three ways ([[COGS 118A Lecture 18 Slides.pdf#page=41|S41]], [[COGS 118A Lecture 18 Slides.pdf#page=42|S42]]). The totals add the left and right gains:
> - Split (1): $gain(S_{left}) = 1\times(1\times\log(1)+0\times\log(0)) = 0$ and $gain(S_{right}) = 5\times(0.4\times\log(0.4)+0.6\times\log(0.6)) = -3.365$, total $-3.365$ ([[COGS 118A Lecture 18 Slides.pdf#page=44|S44]]).
> - Split (2): $3\times(0.33\times\log(0.33)+0.67\times\log(0.67)) = -1.9095$ on each side, total $-3.819$ ([[COGS 118A Lecture 18 Slides.pdf#page=44|S44]]).
> - Split (3): $gain(S_{left}) = 4\times(0.25\times\log(0.25)+0.75\times\log(0.75)) = -2.2493$ and $gain(S_{right}) = 2\times(0\times\log(0)+1\times\log(1)) = 0$, total $-2.2493$ ([[COGS 118A Lecture 18 Slides.pdf#page=44|S44]]).
>
> Split (3) has the largest total, so it is chosen ([[COGS 118A Lecture 18 Slides.pdf#page=44|S44]]). Split (1) is badly unbalanced, and split (3) leaves one side perfectly pure. %%T 1:02:32%%

After the first split, the tree recursively splits the still-mixed side again ([[COGS 118A Lecture 18 Slides.pdf#page=45|S45]]).

**Pruning.** Pruning discards one or more subtrees and replaces them with leaves, which simplifies the tree ([[COGS 118A Lecture 18 Slides.pdf#page=46|S46]]). There are two kinds:
- **Prepruning**: decide not to divide a set of samples any further under some conditions, usually using a statistical test such as the $\chi^2$-test ([[COGS 118A Lecture 18 Slides.pdf#page=46|S46]]).
- **Postpruning**: remove part of the tree structure retrospectively using selected accuracy criteria ([[COGS 118A Lecture 18 Slides.pdf#page=46|S46]]).

C4.5 follows a postpruning approach (pessimistic pruning) ([[COGS 118A Lecture 18 Slides.pdf#page=46|S46]]). Splitting continues until each leaf is pure, then pruning cuts some leaves back; this costs some purity but gains robustness ([[COGS 118A Lecture 18 Slides.pdf#page=39|S39]], [[COGS 118A Lecture 18 Slides.pdf#page=46|S46]]). %%T 1:04:14%% %%T 1:04:39%% In the illustration, the extra subtree under the left branch is replaced by a single leaf ([[COGS 118A Lecture 18 Slides.pdf#page=47|S47]]).

> [!example] Worked example
> **C4.5 on labor-negotiation data.** Each case is classified good or bad from attributes such as wage increase in the first year, working hours, statutory holidays and contribution to the health plan ([[COGS 118A Lecture 18 Slides.pdf#page=49|S49]]). The tree ([[COGS 118A Lecture 18 Slides.pdf#page=50|S50]]):
> - Root: wage increase first year. If $\le 2.5$, test working hours: $\le 36$ is good; $>36$ tests contribution to health plan (none is bad, half is good, full is bad) ([[COGS 118A Lecture 18 Slides.pdf#page=50|S50]]).
> - If wage increase first year $>2.5$, test statutory holidays: $>10$ is good; $\le 10$ tests wage increase first year again ($\le 4$ is bad, $>4$ is good) ([[COGS 118A Lecture 18 Slides.pdf#page=50|S50]]).
>
> The C4.5 printout reads 40 cases (16 attributes) for training and evaluates on 17 test items ([[COGS 118A Lecture 18 Slides.pdf#page=51|S51]]). The training tree has size 12 with 1 error (2.5%) before pruning and size 7 with 1 error (2.5%) after pruning, with an estimate of 17.4%. On the test data the tree has 3 errors (17.6%) before pruning and 3 errors (17.6%) after ([[COGS 118A Lecture 18 Slides.pdf#page=51|S51]]). So pruning shrank the tree from size 12 to size 7 without adding errors ([[COGS 118A Lecture 18 Slides.pdf#page=51|S51]]).

### Recap: decision tree

The decision tree is one of the most widely used classifiers in machine learning; it is a non-parametric model that can grow deep, its key spirit is divide-and-conquer, it has a nice balance between model complexity and classification power, and it is often combined with boosting and bagging for enhanced performance ([[COGS 118A Lecture 18 Slides.pdf#page=52|S52]], [[COGS 118A Lecture 18 Slides.pdf#page=126|S126]]). The implementation recap shows the C4.5 printout above ([[COGS 118A Lecture 18 Slides.pdf#page=53|S53]]).

## Ensemble learning

### Where ensembles stand

In a ranking of ten classifier families by mean performance across problems and metrics (Caruana and Niculesu-Mizil, ICML 2006), the most likely rank of each is the following (the highest probability in each row of the table) ([[COGS 118A Lecture 18 Slides.pdf#page=55|S55]]):

| Rank | Method | Probability of that rank |
| --- | --- | --- |
| 1st | BST-DT (boosting with decision tree weak classifier) | 0.580 |
| 2nd | RF (random forest) | 0.525 |
| 3rd | BAG-DT (bagging with decision tree weak classifier) | 0.571 |
| 4th | SVM | 0.574 |
| 5th | ANN (neural nets) | 0.606 |
| 6th | KNN | 0.592 |
| 7th | BST-STMP (boosting with decision stump weak classifier) | 0.710 |
| 8th | DT (decision tree) | 0.616 |
| 9th | LOGREG | 0.423 |
| 10th | NB (naive Bayesian) | 0.686 |

The top three methods are all ensemble methods ([[COGS 118A Lecture 18 Slides.pdf#page=55|S55]]). %%T 1:05:04%% The comparison is informative, but by no means final ([[COGS 118A Lecture 18 Slides.pdf#page=55|S55]], [[COGS 118A Lecture 18 Slides.pdf#page=82|S82]]).

The timeline of classification methods runs neural networks, SVM (kernel), boosting, random forests, SVM (linear), then deep learning ([[COGS 118A Lecture 18 Slides.pdf#page=56|S56]]).

Three ensemble methods are covered: bagging (Breiman 1994), boosting (Freund and Schapire 1995, Friedman et al. 1998) and random forests (Breiman 2001). Each predicts a class label for unseen data by aggregating a set of predictions from classifiers learned from the training data ([[COGS 118A Lecture 18 Slides.pdf#page=57|S57]]). The idea is simply to train multiple classifiers instead of one. %%T 1:06:19%% Ensembles are a reliable way to lift a basic classifier's accuracy. %%T 1:06:44%% %%T 1:07:59%%

### The general idea

From the training data $S$, draw multiple data sets $S_1,\dots,S_T$, learn a classifier $h_1,\dots,h_T$ from each, and combine them into one classifier $H$ ([[COGS 118A Lecture 18 Slides.pdf#page=58|S58]]). The classifier $h$ can be of any type, such as an SVM, a nearest neighborhood classifier or a decision tree, and the combination is

$$H(\mathbf{x}) = sign\Big(\sum_{t=1}^{T}\alpha_t \times h_t(\mathbf{x})\Big), \qquad h_t(\mathbf{x})\in\{-1,+1\}$$ ([[COGS 118A Lecture 18 Slides.pdf#page=59|S59]])

where $\alpha_t$ is the weight given to classifier $h_t$ ([[COGS 118A Lecture 18 Slides.pdf#page=59|S59]]).

**Sampling with replacement versus without.** With replacement, each drawn sample is put back, so the original training set stays intact and the statistics stay simple ([[COGS 118A Lecture 18 Slides.pdf#page=59|S59]]). Without replacement, drawn samples are removed, so later subsets depend on earlier ones, which makes the analysis more complex ([[COGS 118A Lecture 18 Slides.pdf#page=60|S60]]). Most ensemble algorithms sample with replacement. %%T 1:08:49%% %%T 1:09:39%% %%T 1:10:04%%

### Why combining works

> [!example] Worked example
> Suppose there are 25 base classifiers, each with error rate $\epsilon=0.35$, and assume independence among the classifiers. The ensemble classifier is $sign(\sum_{t=1}^{25}h_t)$ with $h_t\in\{-1,+1\}$ ([[COGS 118A Lecture 18 Slides.pdf#page=61|S61]], [[COGS 118A Lecture 18 Slides.pdf#page=66|S66]]). The ensemble is wrong only when most of the 25 are wrong:
> $$error=\sum_{t=13}^{25}\binom{25}{t}\epsilon^{t}(1-\epsilon)^{25-t}=0.06$$ ([[COGS 118A Lecture 18 Slides.pdf#page=66|S66]])
> $\epsilon$ is each classifier's error rate and $t$ ranges from 13 to 25, the cases where a majority of the classifiers err; $t$ is not defined separately ([[COGS 118A Lecture 18 Slides.pdf#page=66|S66]]). %%T 1:13:28%% %%T 1:14:19%% The final error of 0.06 is much lower than the 0.35 of any single classifier ([[COGS 118A Lecture 18 Slides.pdf#page=62|S62]]). **(instructor emphasis)** %%T 1:11:20%% %%T 1:13:28%%

> [!warning] Common confusion
> The 0.06 is computed under the stated assumption that the classifiers are independent ([[COGS 118A Lecture 18 Slides.pdf#page=61|S61]], [[COGS 118A Lecture 18 Slides.pdf#page=66|S66]]). The calculation does not cover classifiers that are correlated with each other.

It works like democracy: if each voter is only somewhat better than random, the chance that most of them are wrong at once is tiny. %%T 1:12:36%% %%T 1:13:03%%

### Bagging (Breiman 1994)

**Training:**
1. At each iteration $t$, sample a training set $S_t$ with replacement from $S$ (bootstrapping) ([[COGS 118A Lecture 18 Slides.pdf#page=63|S63]]).
2. Learn a classifier $h_t$ for each $S_t$ ([[COGS 118A Lecture 18 Slides.pdf#page=63|S63]]).

**Classification:** each classifier $h_t$ returns its class prediction on an unseen sample $\mathbf{x}$, and the bagged classifier $H$ counts the votes and assigns the class with the most votes ([[COGS 118A Lecture 18 Slides.pdf#page=63|S63]]). For regression (continuous values), take the average of the predictions ([[COGS 118A Lecture 18 Slides.pdf#page=63|S63]]).

In code form: given $S$; for $t=1$ to $T$ build subset $S_t$ by sampling with replacement from $S$ and learn $h_t$ from $S_t$; predict by majority vote of the $T$ classifiers, $H(\mathbf{x})=\sum_{t=1}^{T}h_t(\mathbf{x})$ ([[COGS 118A Lecture 18 Slides.pdf#page=76|S76]]).

Why it helps and where it helps:
- Bagging reduces variance by voting or averaging. In some pathological hypothetical situations the overall error might increase, but usually the more classifiers the better ([[COGS 118A Lecture 18 Slides.pdf#page=64|S64]]).
- There is only one dataset, so new ones of size $n$ are generated by bootstrapping, that is, sampling with replacement ([[COGS 118A Lecture 18 Slides.pdf#page=64|S64]]).
- It can help a lot if the data is noisy ([[COGS 118A Lecture 18 Slides.pdf#page=64|S64]]).
- Bagging works when the learning algorithm is unstable, meaning small changes to the training set cause large changes in the learned classifier; then bagging almost always improves performance ([[COGS 118A Lecture 18 Slides.pdf#page=71|S71]]). Candidates: decision tree, decision stump, regression tree, linear regression, SVMs ([[COGS 118A Lecture 18 Slides.pdf#page=71|S71]]).
- Any standard classifier (SVM, logistic regression, decision tree) can serve as the weak classifier; the more variant the base classifiers are, the more apparent the effect; typically 50-200 weak classifiers work best; and training can be efficient because the weak classifiers are trained in parallel ([[COGS 118A Lecture 18 Slides.pdf#page=75|S75]], [[COGS 118A Lecture 18 Slides.pdf#page=127|S127]]).

Pros and cons of building ensembles: they improve predictive performance, other types of classifiers can be directly included, they are easy to implement, and they need no much parameter tuning. The combined classifier is not so transparent (a black box) and not a compact representation ([[COGS 118A Lecture 18 Slides.pdf#page=65|S65]]).

**Why bagging works, in math.** Let $S=\{(y_i,\mathbf{x}_i), i=1..n\}$ be the training dataset, $\{S_t\}$ a sequence of training sets each containing a sub-set of $S$, and $P$ the underlying distribution of $S$ ([[COGS 118A Lecture 18 Slides.pdf#page=67|S67]]). Bagging replaces the prediction of the model with the majority of the predictions given by the classifiers:

$$H_A(\mathbf{x},P) = E_S\big(H(\mathbf{x},S_t)\big)$$ ([[COGS 118A Lecture 18 Slides.pdf#page=67|S67]])

The direct error and the bagging error are

$$e = E_S E_{y,\mathbf{x}}[y-H(\mathbf{x},S)]^2 \qquad e_A = E_{y,\mathbf{x}}[y-H_A(\mathbf{x},P)]^2$$ ([[COGS 118A Lecture 18 Slides.pdf#page=68|S68]])

and Jensen's inequality, $E[Z]^2\le E[Z^2]$ ([[COGS 118A Lecture 18 Slides.pdf#page=68|S68]]), gives

$$e = E[y^2]-2E[yH_A]+E_{y,\mathbf{x}}E_S[H^2(\mathbf{x},S)] \;\ge\; E[y-H_A]^2 = e_A$$ ([[COGS 118A Lecture 18 Slides.pdf#page=68|S68]], [[COGS 118A Lecture 18 Slides.pdf#page=69|S69]])

So the bagging error $e_A$ is no larger than the direct error $e$ ([[COGS 118A Lecture 18 Slides.pdf#page=68|S68]]). $E$ is not defined explicitly beyond its subscripts.

**Bias-variance decomposition.** This is used to analyze how much the selection of a specific training set affects performance. Assume infinitely many classifiers built from different training sets. For any learning scheme, bias is the expected error of the combined classifier on new data, and variance is the expected error due to the particular training set used; the total expected error is about bias plus variance ([[COGS 118A Lecture 18 Slides.pdf#page=70|S70]]).

**Randomization.** Instead of randomizing the inputs you can randomize the learning algorithm: some algorithms already have a random component (such as random initialization), and most can be randomized, for example by picking at random from the $N$ best options instead of always the best one, or in the splitting rule of a decision tree ([[COGS 118A Lecture 18 Slides.pdf#page=72|S72]]). Random projection in kNN is another example (Freund and Dasgupta 08) ([[COGS 118A Lecture 18 Slides.pdf#page=72|S72]]).

### Random forests (Breiman 2001)

Random forests (RF) combine tree predictors. Each tree depends on the values of a random vector sampled independently; the generalization error depends on the strength of the individual trees and the correlation between them; and using a random selection of features gives results favorable to AdaBoost and more robust with respect to noise ([[COGS 118A Lecture 18 Slides.pdf#page=78|S78]]).

**Algorithm** ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]):
1. Given a training set $S$, for $t=1$ to $T$ ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]):
2. Build subset $S_t$ by sampling with replacement from $S$ ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]).
3. Learn tree $h_t$ from $S_t$; at each node choose the best split from a random subset of $F$ features ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]).
4. Each tree grows to the largest extent, with no pruning ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]).
5. Predict by majority vote of the $T$ trees ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]).

The overall classifier is $H(\mathbf{x})=sign(\sum_{t=1}^{T}h_t(\mathbf{x}))$, where each $h_t(\mathbf{x})$ is a decision-tree-based classifier, and random forests often give significantly improved performance over a single decision tree ([[COGS 118A Lecture 18 Slides.pdf#page=80|S80]]).

> [!warning] Common confusion
> A single decision tree is pruned to improve robustness, but forest trees are not pruned. Inside an ensemble you want each individual classifier to overfit, because combining them gives even better results. %%T 1:16:25%% ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]])

Features of random forests ([[COGS 118A Lecture 18 Slides.pdf#page=81|S81]], [[COGS 118A Lecture 18 Slides.pdf#page=129|S129]]): unexcelled accuracy among current algorithms; efficient on large databases; handles thousands of input variables without variable deletion; gives estimates of which features are important; generates an internal unbiased estimate of the generalization error as the forest is built; has an effective method for estimating missing data and keeps accuracy when a large proportion of data is missing; and has methods for balancing error in unbalanced class populations.

In a study of high-dimensional data (Caruana et al., ICML 2008), the ranking for algorithms that perform consistently well is (1) random forest, (2) neural nets, (3) boosted tree, (4) SVMs ([[COGS 118A Lecture 18 Slides.pdf#page=83|S83]]).

### Boosting (Freund and Schapire 1995)

Bagging and random forests weigh every classifier equally; boosting asks what happens if you weigh the individual classifiers differently ([[COGS 118A Lecture 18 Slides.pdf#page=101|S101]]). Boosting trains weak classifiers one after another, updating the weight of each training sample after every round, and each weak classifier gets its own weight. %%T 1:16:50%% %%T 1:17:15%% %%T 1:17:40%%

**Toy example** ([[COGS 118A Lecture 18 Slides.pdf#page=85|S85]]-[[COGS 118A Lecture 18 Slides.pdf#page=87|S87]]). Points $\mathbf{x}\in\mathbb{R}^2$ with $y\in\{-1,+1\}$ and a decision stump as the weak classifier $h$, with thresholds $th_1$, $th_2$, $th_3$ ([[COGS 118A Lecture 18 Slides.pdf#page=85|S85]]). Each sample carries a weight $D_t(i)$, its importance, drawn as the size of the dot ([[COGS 118A Lecture 18 Slides.pdf#page=86|S86]]), and the weak classifier minimizes the weighted error

$$e_t=\sum_i D_t(i)\times\mathbf{1}(y_i\ne h_t(\mathbf{x}_i))$$ ([[COGS 118A Lecture 18 Slides.pdf#page=86|S86]])

where $\mathbf{1}(\cdot)$ is the indicator of a wrong prediction ([[COGS 118A Lecture 18 Slides.pdf#page=86|S86]]). Three rounds ([[COGS 118A Lecture 18 Slides.pdf#page=86|S86]]):

| Round | Weak classifier | Error | Weight (alpha) |
| --- | --- | --- | --- |
| 1 | $h_1(\mathbf{x})=sign(x_1\le th_1)$ | $\epsilon_1=3/9$ | $\alpha_1=0.42$ ([[COGS 118A Lecture 18 Slides.pdf#page=86\|S86]]) |
| 2 | $h_2(\mathbf{x})=sign(x_1\le th_2)$ | $\epsilon_2=0.215$ | $\alpha_2=0.63$ on S86, 0.65 on S87 ([[COGS 118A Lecture 18 Slides.pdf#page=86\|S86]], [[COGS 118A Lecture 18 Slides.pdf#page=87\|S87]]) |
| 3 | $h_3(\mathbf{x})=sign(x_2\ge th_3)$ | $\epsilon_3=0.137$ | $\alpha_3=0.92$ ([[COGS 118A Lecture 18 Slides.pdf#page=86\|S86]]) |

with $\alpha=\frac{1}{2}\ln\frac{1-\epsilon}{\epsilon}$ and the final classifier $H(\mathbf{x})=sign(\sum_{t=1}^{T}\alpha_t h_t(\mathbf{x}))$ ([[COGS 118A Lecture 18 Slides.pdf#page=86|S86]]). The combined classifier is $H(\mathbf{x})=0.42\times h_1(\mathbf{x})+0.65\times h_2(\mathbf{x})+0.92\times h_3(\mathbf{x})$, a staircase-shaped boundary ([[COGS 118A Lecture 18 Slides.pdf#page=87|S87]]). The values 0.63 and 0.65 are both printed for $\alpha_2$ ([[COGS 118A Lecture 18 Slides.pdf#page=86|S86]], [[COGS 118A Lecture 18 Slides.pdf#page=87|S87]]), and applying the $\alpha$ formula to $\epsilon_1=3/9$ does not give the printed 0.42, so treat the toy numbers as illustrative and use the formula itself.

**Formal description** (R. Schapire) ([[COGS 118A Lecture 18 Slides.pdf#page=88|S88]]): given training set $(x_1,y_1),\dots,(x_m,y_m)$ with $y_i\in\{-1,+1\}$ the correct label of instance $x_i\in X$; for $t=1,\dots,T$, construct a distribution $D_t$ on $\{1,\dots,m\}$, find a weak classifier (a rule of thumb) $h_t:X\to\{-1,+1\}$ with small error $\epsilon_t=\Pr_{i\sim D_t}[h_t(x_i)\ne y_i]$ on $D_t$; output the final classifier $H_{final}$ ([[COGS 118A Lecture 18 Slides.pdf#page=88|S88]]).

**AdaBoost (Freund and Schapire)** ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]]):

$$D_1(i)=1/m$$ ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]])
$$D_{t+1}(i)=\frac{D_t(i)}{Z_t}\times\begin{cases}e^{-\alpha_t} & \text{if } y_i=h_t(x_i)\\ e^{\alpha_t} & \text{if } y_i\ne h_t(x_i)\end{cases}=\frac{D_t(i)}{Z_t}\exp(-\alpha_t\,y_i\,h_t(x_i))$$ ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]])
$$\alpha_t=\frac{1}{2}\ln\Big(\frac{1-\epsilon_t}{\epsilon_t}\Big)>0 \qquad H_{final}(x)=sign\Big(\sum_t\alpha_t h_t(x)\Big)$$ ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]])

$Z_t$ is a normalization constant, $\epsilon_t$ the weighted error of $h_t$ and $D_t(i)$ the weight of sample $i$ in round $t$ ([[COGS 118A Lecture 18 Slides.pdf#page=88|S88]], [[COGS 118A Lecture 18 Slides.pdf#page=89|S89]]). The initial weights are not necessarily equal ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]]). The update makes correctly classified samples lighter and misclassified samples heavier ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]], [[COGS 118A Lecture 18 Slides.pdf#page=90|S90]]).

**Why the exponential? The motivation** ([[COGS 118A Lecture 18 Slides.pdf#page=91|S91]]-[[COGS 118A Lecture 18 Slides.pdf#page=93|S93]]):
1. The direct error $e=\sum_i\mathbf{1}(y_i\ne H(\mathbf{x}_i))=\sum_i\mathbf{1}(y_i\times\sum_{t=1}^{T}\alpha_t h_t(\mathbf{x})<0)$ is a step function that is hard to minimize. It is turned into the approximation $e=\sum_i\exp\{-y_i\times\sum_{t=1}^{T}\alpha_t h_t(\mathbf{x}_i)\}$, a smooth curve ([[COGS 118A Lecture 18 Slides.pdf#page=91|S91]]).
2. Coordinate descent minimizes this error one classifier at a time: writing the next term as $\alpha_{T+1}h_{T+1}$ turns the error into $e=\sum_i D_T\exp\{-y_i\times\alpha_{T+1}h_{T+1}(\mathbf{x}_i)\}$ ([[COGS 118A Lecture 18 Slides.pdf#page=92|S92]]). The best next weak classifier is $h^*_{T+1}=\arg\min_{h_{T+1}}\sum_i D_T^{(i)}\exp\{-y_i\times h_{T+1}(\mathbf{x}_i)\}$, found by enumerating all the features and choosing the best one ([[COGS 118A Lecture 18 Slides.pdf#page=93|S93]]). The best weight is $\alpha^*_{T+1}=\arg\min_{\alpha_{T+1}}\sum_i D_T^{(i)}\exp\{-y_i\times\alpha_{T+1}\times h^*_{T+1}(\mathbf{x}_i)\}$, found by taking the derivative and setting it to zero ([[COGS 118A Lecture 18 Slides.pdf#page=93|S93]]).

### Training error and test error of boosting

The training error of a boosting classifier can reach 0, and almost always does ([[COGS 118A Lecture 18 Slides.pdf#page=95|S95]]). The generalization bound is $e_{testing}\le e_{training}+bound(generalization(H))$ ([[COGS 118A Lecture 18 Slides.pdf#page=96|S96]]). The expectation from theory is that the training error keeps dropping (or reaches zero), while the test error increases once $H_{final}$ becomes too complex (Occam's razor, overfitting), and it is hard to know when to stop training ([[COGS 118A Lecture 18 Slides.pdf#page=96|S96]]).

In practice, boosting C4.5 on the "letter" dataset does not behave this way ([[COGS 118A Lecture 18 Slides.pdf#page=97|S97]]):
- The test error does not increase even after 1000 rounds (total size more than 2,000,000 nodes) ([[COGS 118A Lecture 18 Slides.pdf#page=97|S97]]).
- The test error continues to drop even after the training error is zero: at 5, 100 and 1000 rounds the training error is 0.0 each time while the test error is 8.4, 3.3 and 3.1 ([[COGS 118A Lecture 18 Slides.pdf#page=97|S97]]).
- Occam's razor wrongly predicts that the simpler rule is better ([[COGS 118A Lecture 18 Slides.pdf#page=97|S97]]). %%T 1:18:05%% %%T 1:18:30%%

**Margin analysis** explains this ([[COGS 118A Lecture 18 Slides.pdf#page=98|S98]]). One theorem: large margins give a better bound on generalization error, independent of the number of rounds. The proof idea is that if all margins are large, the final classifier can be approximated by a much smaller classifier, just as polls can predict a not-too-close election. A second theorem: boosting tends to increase the margins of the training examples, given the weak learning assumption. Put together, although the final classifier is getting larger, margins are likely increasing, so the final classifier is actually getting close to a simpler classifier, driving down the test error ([[COGS 118A Lecture 18 Slides.pdf#page=98|S98]]).

### Random forests compared with boosting

Random forest compared with boosting ([[COGS 118A Lecture 18 Slides.pdf#page=99|S99]]):

| | Random forest |
| --- | --- |
| Pros | More robust; faster to train (no reweighting, each split is on a small subset of data and features); can handle missing or partial data; easier to extend to an online version ([[COGS 118A Lecture 18 Slides.pdf#page=99\|S99]]) |
| Cons | The feature selection process is not explicit; feature fusion is also less obvious; weaker performance on small training data ([[COGS 118A Lecture 18 Slides.pdf#page=99\|S99]]) |

Boosting (AdaBoost), from the summary pages ([[COGS 118A Lecture 18 Slides.pdf#page=102|S102]], [[COGS 118A Lecture 18 Slides.pdf#page=103|S103]]):

| | Boosting |
| --- | --- |
| Pros | A greedy, sequentially learned algorithm that works without studying the joint space of all the features; performs effective feature selection; great classification power ([[COGS 118A Lecture 18 Slides.pdf#page=102\|S102]]) |
| Cons | When the input feature space is high, the greedy approach becomes a bottleneck; very hard to make parallel because step $t+1$ depends on the reweighting of step $t$; when $t$ becomes large ($>20$) the reweighting scheme becomes ineffective ([[COGS 118A Lecture 18 Slides.pdf#page=103\|S103]]) |

The summary of the classifier forms: bagging and random forests use $H(\mathbf{x})=sign(\sum_{t=1}^{T}h_t(\mathbf{x}))$ with each classifier equally weighted, whereas AdaBoost replaces $e_{training}=\sum_{i=1}^{n}\mathbf{1}(y_i\ne H(\mathbf{x}_i))$ by $e_{training}=\sum_{i=1}^{n}e^{-y_i\times H(\mathbf{x}_i)}$ and uses $H(\mathbf{x}_i)=\sum_{t=1}^{T}\alpha_t h(\mathbf{x}_t)$, where the $\alpha_t$ differ and are learned sequentially ([[COGS 118A Lecture 18 Slides.pdf#page=101|S101]], [[COGS 118A Lecture 18 Slides.pdf#page=102|S102]], [[COGS 118A Lecture 18 Slides.pdf#page=103|S103]]).

Recap of boosting: any standard classifier (SVM, logistic regression, decision tree) can be combined; typically a decision stump or decision tree is the weak classifier; combining 50-200 weak classifiers works best; the training can be hindered by the sequential process ([[COGS 118A Lecture 18 Slides.pdf#page=104|S104]], [[COGS 118A Lecture 18 Slides.pdf#page=130|S130]]).

Face detection (Viola and Jones 2001, a landmark paper in vision) used (1) a large number of Haar features, (2) integral images, (3) a cascade of classifiers and (4) boosting. All the components can be replaced now: HOG and part-based features can stand in for the Haar features, and RF, SVM, PBT and NN for the cascade of classifiers ([[COGS 118A Lecture 18 Slides.pdf#page=100|S100]]).

### Empirical observations

- Boosting with decision trees (C4.5) often works very well ([[COGS 118A Lecture 18 Slides.pdf#page=105|S105]]).
- A 2-3 level decision tree gives a good balance between effectiveness and efficiency ([[COGS 118A Lecture 18 Slides.pdf#page=105|S105]]).
- Random forests require less training time ([[COGS 118A Lecture 18 Slides.pdf#page=105|S105]]).
- Both can be used in regression ([[COGS 118A Lecture 18 Slides.pdf#page=105|S105]]).
- One-vs-all works well in most cases in multi-class classification ([[COGS 118A Lecture 18 Slides.pdf#page=105|S105]]).
- Both are implicit and not so compact ([[COGS 118A Lecture 18 Slides.pdf#page=105|S105]]).

## Course recap

| Concept | One-line takeaway | Slide |
| --- | --- | --- |
| Supervised learning | A prediction task with a clear objective where history data with known results is available for training: $S_{training}=\{(\mathbf{x}_i,y_i),i=1..n\}$, then predict $y_i$ for $S_{testing}=\{(\mathbf{x}_i),i=1..u\}$. | [[COGS 118A Lecture 18 Slides.pdf#page=107\|S107]] |
| One-hot encoding | Turns categorical features into real numbers: Los Angeles is $(1,0,0)$, San Diego $(0,1,0)$, Irvine $(0,0,1)$. | [[COGS 118A Lecture 18 Slides.pdf#page=108\|S108]] |
| Vector calculus | Data and model parameters are vectors, so vector operations train, estimate and predict; $\langle\mathbf{a},\mathbf{b}\rangle\equiv\mathbf{a}^T\mathbf{b}$ and $cos(\theta)=\frac{\langle\mathbf{a},\mathbf{b}\rangle}{\Vert\mathbf{a}\Vert_2\times\Vert\mathbf{b}\Vert_2}$. | [[COGS 118A Lecture 18 Slides.pdf#page=109\|S109]] |
| Decision boundary | The set of samples on the border between positive and negative areas; for a linear classifier $\{\mathbf{x};\forall\mathbf{x}\text{ such that }\mathbf{w}^T\mathbf{x}+b=0\}$, and $\mathbf{w}^T\mathbf{x}+b$ is the signed distance. | [[COGS 118A Lecture 18 Slides.pdf#page=110\|S110]] |
| Decision stump | Find the best feature at the best threshold; only one feature index and one threshold are stored; used as a weak classifier in AdaBoost. | [[COGS 118A Lecture 18 Slides.pdf#page=111\|S111]] |
| Monotonicity | A monotonic function (such as $\ln$) lets you turn $\arg\max_w\prod_i p(y_i\mid x_i;w)$ into $\arg\min_w-\sum_i\ln p(y_i\mid x_i;w)$. | [[COGS 118A Lecture 18 Slides.pdf#page=112\|S112]] |
| Estimation | Training finds the optimal parameter $w^*=\arg\min_w L(w)$, which is not the minimal value of the function itself. | [[COGS 118A Lecture 18 Slides.pdf#page=113\|S113]] |
| Convexity | Convexity tells you global versus local optimum: $aL(w_0)+(1-a)L(w_1)\ge L(aw_0+(1-a)w_1)$ for $a\in[0,1]$. | [[COGS 118A Lecture 18 Slides.pdf#page=114\|S114]] |
| Linear regression | A squared loss gives a convex quadratic with a closed-form solution $W^*=(X^TX)^{-1}X^TY$. | [[COGS 118A Lecture 18 Slides.pdf#page=115\|S115]] |
| Error metrics | Plain error can mislead on unbalanced data, so use precision, recall and F-value $=\frac{2\times precision\times recall}{precision+recall}$; a classifier that predicts all positives or all negatives has F-score 0, a perfect classifier has 1. | [[COGS 118A Lecture 18 Slides.pdf#page=116\|S116]] |
| 0/1 loss | The most direct loss but the hardest to minimize: zero gradient nearly everywhere. | [[COGS 118A Lecture 18 Slides.pdf#page=117\|S117]] |
| Soft loss | Every data point receives a loss (gradient everywhere); used in logistic regression. | [[COGS 118A Lecture 18 Slides.pdf#page=118\|S118]] |
| Hinge loss | Zero loss for correct classification beyond the margin; a loss with gradient for misclassification or within the margin; used in SVM. | [[COGS 118A Lecture 18 Slides.pdf#page=119\|S119]] |
| Support vector machine | Combines a margin ("regularization") with a hinge-loss error, balanced by $C$ (chosen by cross-validation); training minimizes $\mathcal{L}(\mathbf{w},b)=\frac{1}{2}\Vert\mathbf{w}\Vert^2+C\sum_{i=1}^{n}(1-y_i(\mathbf{w}^T\mathbf{x}_i+b))_+$; samples with non-zero weights are the support vectors. | [[COGS 118A Lecture 18 Slides.pdf#page=120\|S120]], [[COGS 118A Lecture 18 Slides.pdf#page=121\|S121]] |
| Kernel SVM (pros and cons) | Very robust, works very well in practice and is mathematically well-defined; but has no intrinsic feature selection stage and may not handle large high-dimensional training data because of its kernel. | [[COGS 118A Lecture 18 Slides.pdf#page=125\|S125]] |
| VC dimension | The maximum number of points a classifier can shatter, found by checking 1, 2, 3, ... points until shattering fails. | [[COGS 118A Lecture 18 Slides.pdf#page=122\|S122]] |
| Structural risk minimization and cross-validation | $e_{testing}\le e_{training}+\sqrt{\frac{h(\log(2n/h+1))-\log(\eta/4)}{n}}$, where $h$ is the VC dimension and $n$ the number of training samples; in practice, cross-validation tunes hyper-parameters such as $C$ in SVM, L2 versus L1, or the type of classifier. | [[COGS 118A Lecture 18 Slides.pdf#page=123\|S123]] |

The classifiers that close the course are nearest neighborhood ([[COGS 118A Lecture 18 Slides.pdf#page=124|S124]]), decision tree ([[COGS 118A Lecture 18 Slides.pdf#page=126|S126]]), bagging ([[COGS 118A Lecture 18 Slides.pdf#page=127|S127]], [[COGS 118A Lecture 18 Slides.pdf#page=128|S128]]), random forests ([[COGS 118A Lecture 18 Slides.pdf#page=129|S129]]) and boosting ([[COGS 118A Lecture 18 Slides.pdf#page=130|S130]]).

## Know for the exam

- [ ] State the k-nearest neighbor rule and classify a point for $k=1$ and $k=3$ ([[COGS 118A Lecture 18 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 18 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 18 Slides.pdf#page=5|S5]], [[COGS 118A Lecture 18 Slides.pdf#page=6|S6]], [[COGS 118A Lecture 18 Slides.pdf#page=7|S7]]).
- [ ] List the five properties of the k-nearest neighbor classifier ([[COGS 118A Lecture 18 Slides.pdf#page=8|S8]], [[COGS 118A Lecture 18 Slides.pdf#page=23|S23]]).
- [ ] Use $p_l(\mathbf{x})\cong\frac{k_l(\mathbf{x})}{l\times V_l(\mathbf{x})}$ with Strategy I (fixed region) and Strategy II (grow the region) to get $p(y=+1\mid\mathbf{x})$ ([[COGS 118A Lecture 18 Slides.pdf#page=14|S14]], [[COGS 118A Lecture 18 Slides.pdf#page=15|S15]], [[COGS 118A Lecture 18 Slides.pdf#page=19|S19]]).
- [ ] Explain how a decision tree is trained and tested, and why no explicit loss function is minimized ([[COGS 118A Lecture 18 Slides.pdf#page=26|S26]], [[COGS 118A Lecture 18 Slides.pdf#page=27|S27]]).
- [ ] Explain why a decision tree is in general not a parametric model ([[COGS 118A Lecture 18 Slides.pdf#page=28|S28]]).
- [ ] Compute entropy for a discrete distribution and say which of several distributions has the lowest entropy ([[COGS 118A Lecture 18 Slides.pdf#page=35|S35]], [[COGS 118A Lecture 18 Slides.pdf#page=36|S36]]).
- [ ] Choose among candidate splits by computing $gain(S)=-|S|\times Entropy(Y_S)$ for the left and right sets ([[COGS 118A Lecture 18 Slides.pdf#page=43|S43]], [[COGS 118A Lecture 18 Slides.pdf#page=44|S44]]).
- [ ] Describe Hunt's three cases, and the difference between prepruning and postpruning; C4.5 uses postpruning ([[COGS 118A Lecture 18 Slides.pdf#page=40|S40]], [[COGS 118A Lecture 18 Slides.pdf#page=46|S46]]).
- [ ] Prefer shallow and balanced trees, and say why ([[COGS 118A Lecture 18 Slides.pdf#page=33|S33]]).
- [ ] Describe the general idea of an ensemble, and sampling with versus without replacement ([[COGS 118A Lecture 18 Slides.pdf#page=58|S58]], [[COGS 118A Lecture 18 Slides.pdf#page=59|S59]], [[COGS 118A Lecture 18 Slides.pdf#page=60|S60]]).
- [ ] Compute why 25 independent classifiers with error 0.35 give an ensemble error of 0.06 **(instructor emphasis)** ([[COGS 118A Lecture 18 Slides.pdf#page=62|S62]], [[COGS 118A Lecture 18 Slides.pdf#page=66|S66]]). %%T 1:11:20%% %%T 1:13:28%% %%T 1:14:44%% %%T 1:15:09%%
- [ ] Write the bagging algorithm and say when bagging works, and which base classifiers can be used ([[COGS 118A Lecture 18 Slides.pdf#page=63|S63]], [[COGS 118A Lecture 18 Slides.pdf#page=71|S71]], [[COGS 118A Lecture 18 Slides.pdf#page=75|S75]]).
- [ ] Write the random forest algorithm and say why its trees are not pruned ([[COGS 118A Lecture 18 Slides.pdf#page=79|S79]]).
- [ ] Write the AdaBoost update for $D_{t+1}(i)$, $\alpha_t$ and $H_{final}$ ([[COGS 118A Lecture 18 Slides.pdf#page=89|S89]]).
- [ ] Explain why boosting replaces the 0/1 error with an exponential and minimizes it by coordinate descent ([[COGS 118A Lecture 18 Slides.pdf#page=91|S91]], [[COGS 118A Lecture 18 Slides.pdf#page=92|S92]], [[COGS 118A Lecture 18 Slides.pdf#page=93|S93]]).
- [ ] Explain why boosting's test error can keep dropping after the training error reaches zero ([[COGS 118A Lecture 18 Slides.pdf#page=97|S97]], [[COGS 118A Lecture 18 Slides.pdf#page=98|S98]]).
- [ ] Compare random forests with boosting: pros and cons of each ([[COGS 118A Lecture 18 Slides.pdf#page=99|S99]], [[COGS 118A Lecture 18 Slides.pdf#page=102|S102]], [[COGS 118A Lecture 18 Slides.pdf#page=103|S103]]).
- [ ] Recap the whole course: the concepts in the course recap table, in order ([[COGS 118A Lecture 18 Slides.pdf#page=107|S107]]-[[COGS 118A Lecture 18 Slides.pdf#page=123|S123]]).
