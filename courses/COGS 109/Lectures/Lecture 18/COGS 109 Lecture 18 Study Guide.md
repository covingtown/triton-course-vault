# COGS 109 Lecture 18: Decision Trees

## What this lecture is about

A decision tree is a model that splits the predictor space into a number of regions, and the splitting rules can be drawn as a tree-like picture ([[COGS 109 Lecture 18 Slides.pdf#page=3|S3]]). That makes it a model you can read and visualize directly, which linear and logistic regression only allow in low dimensions. %%T 2:39%% The sections below build up how to read a tree, how a tree is fit (recursive binary splitting), how to keep it from overfitting (cost complexity pruning with cross-validation), and how the same ideas carry over to classification trees ([[COGS 109 Lecture 18 Slides.pdf#page=19|S19]]). Reading: ISLP 8.1 and 8.2 ([[COGS 109 Lecture 18 Slides.pdf#page=1|S1]]). Project Checkpoint 2 was due that day and Homework 7 is due the following Monday ([[COGS 109 Lecture 18 Slides.pdf#page=1|S1]]); office hours and last-minute project help are announced at the end ([[COGS 109 Lecture 18 Slides.pdf#page=26|S26]]).

## The running example: predicting log(Salary)

The example is the ISLP Hitters data: predict log(Salary) from Hits and Years ([[COGS 109 Lecture 18 Slides.pdf#page=3|S3]]). The outcome is log-transformed, as in the earlier homework on this data set. %%T 4:20%%

### Anatomy of a tree

> [!definition]
> - **Root**: the first split, at the top of the tree.
> - **Branch**: a path leaving a split.
> - **Internal node**: a split that comes after the root.
> - **Terminal node (leaf)**: an end of the tree, where a prediction is made.
>
> ([[COGS 109 Lecture 18 Slides.pdf#page=4|S4]])

Trees are drawn upside down, with the root at the top and the leaves at the bottom. %%T 5:52%% Decision trees are typically drawn upside down, with the leaves at the bottom ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=340&selection=111,0,114,37|ISLP p. 333]] %%q: decision trees are typically drawn upside down, in the sense that the leaves are at%%).

The Hitters tree splits on Years < 4.5 at the root, then splits the larger branch on Hits < 117.5. That produces 3 regions, and each leaf holds the mean log(Salary) of the observations that fall in it: 5.11, 6.00 and 6.74 ([[COGS 109 Lecture 18 Slides.pdf#page=4|S4]]). The three regions are R1 (Years < 4.5), R2 (Years ≥ 4.5 and Hits < 117.5) and R3 (Years ≥ 4.5 and Hits ≥ 117.5), shown as boxes on a Years-by-Hits scatterplot ([[COGS 109 Lecture 18 Slides.pdf#page=4|S4]]).

### Making a prediction

To predict, run a new observation down the tree and read off the leaf's mean. All observations that fall in the same leaf get the same predicted value ([[COGS 109 Lecture 18 Slides.pdf#page=5|S5]]). Example: a player with more than 4.5 years of experience but fewer than 117.5 hits lands in the leaf with predicted log(Salary) 6.00; a player with under 4.5 years gets 5.11 ([[COGS 109 Lecture 18 Slides.pdf#page=4|S4]]). %%T 11:18%% Prediction is just reading the tree. %%T 11:24%%

### Interpreting the tree

- The split at the top of the tree is the most important predictor of the outcome. Here that is Years ([[COGS 109 Lecture 18 Slides.pdf#page=5|S5]]). %%T 10:10%% If you picture a tree, the root is the part you cannot do without, so the root variable is the most important one. %%T 30:36%%
- Players with less experience earn less ([[COGS 109 Lecture 18 Slides.pdf#page=5|S5]]).
- Among players with more than 4.5 years, those with more Hits (> 117.5) tend to have higher salaries ([[COGS 109 Lecture 18 Slides.pdf#page=5|S5]]).

> [!warning] Common confusion
> A tree's regions are always boxes: every split makes a straight-line boundary on one predictor, so regions can never be triangles or other shapes. %%T 8:06%% %%T 27:24%% The predictor space is divided into high-dimensional rectangles, or boxes, for simplicity and ease of interpretation ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=341&selection=87,56,91,16|ISLP p. 334]] %%q: we choose to divide the predictor space into high-dimensional rectangles, or boxes, for simplicity%%).

The same predictor can be split on again further down; a predictor is not used up after one split. %%T 38:44%% Two sibling splits can even use the same variable and cutpoint, because each split acts on a different region. %%T 13:27%%

## Model definition: regression trees and classification trees

| | Regression tree | Classification tree |
|---|---|---|
| Predicts | A quantitative outcome (log(Salary) in the example) | A category (heart disease: Yes/No in the example) |
| Leaf prediction | Mean of the observations in the leaf | Majority vote of the observations in the leaf |

([[COGS 109 Lecture 18 Slides.pdf#page=6|S6]])

Qualitative (categorical) predictors can be included in trees too ([[COGS 109 Lecture 18 Slides.pdf#page=6|S6]]). A split on a categorical variable sends some of its values down one branch and the rest down the other (for example, one value of the heart-disease tree's Thal variable goes left and every other value goes right). %%T 12:19%% A split on a qualitative variable amounts to assigning some of the qualitative values to one branch and the remaining to the other ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=347&selection=157,30,158,65|ISLP p. 340]] %%q: a split on one of these variables amounts to assigning some of the qualitative values to one branch%%). Trees can handle qualitative predictors without creating dummy variables ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=349&selection=146,0,148,23|ISLP p. 342]] %%q: Trees can easily handle qualitative predictors without the need to create dummy variables.%%).

### Where the model sits on the course's attribute table

| Attribute | Decision tree |
|---|---|
| Goal | Prediction (not inference) |
| Learning type | Supervised: regression or classification |
| Parametric? | Non-parametric |
| Flexibility | HIGH |
| Interpretability | MID |

([[COGS 109 Lecture 18 Slides.pdf#page=6|S6]])

Why these ratings: a tree is mainly used for prediction. You can read its structure, but you are not fitting and interpreting coefficients the way you do in linear regression. %%T 17:04%% It is non-parametric in the sense that it has no parameters like regression coefficients (the tuning parameters that appear later are a different thing). %%T 17:51%% Interpretability is medium because you can see which factors are split on, but you are not interpreting parameters. %%T 18:18%%

> [!example] Worked example
> The regression tree from the in-class poll predicts exam score from X1 (study hours) and X2 (sleep hours). Its root is X2 ≤ 5. The Yes branch splits on X1 ≤ 6 (leaves 55 and 70); the No branch splits on X1 ≤ 10 (leaves 80 and 90) ([[COGS 109 Lecture 18 Slides.pdf#page=7|S7]]). To reach the leaf with y = 90, sleep must be more than 5 hours (No at the root), then study must be more than 10 hours (No at the second split) ([[COGS 109 Lecture 18 Slides.pdf#page=7|S7]]). %%T 23:54%% The convention: for a condition like "≤ 5", Yes goes to the left branch and No to the right, like a number line. %%T 23:36%%

## When to use a decision tree

- It is a very powerful non-linear model for prediction ([[COGS 109 Lecture 18 Slides.pdf#page=8|S8]]).
- It helps when the true decision boundary, or the relationship between the predictors and Y, is non-linear ([[COGS 109 Lecture 18 Slides.pdf#page=8|S8]]). ISLP's figure makes the point: if the true boundary is linear, a classical linear approach beats a tree that splits parallel to the axes; if the true boundary is non-linear, a linear model cannot capture it and a tree succeeds ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=349&selection=126,31,128,17|ISLP p. 342]] %%q: Here a linear model is unable to capture the true decision boundary%%). A data set a straight line separates is a job for logistic regression, and a tree does not make sense there. %%T 27:03%%
- Many modern methods used in industry are extensions of decision trees: bagging, random forests and gradient boosted decision trees ([[COGS 109 Lecture 18 Slides.pdf#page=8|S8]]). A single "vanilla" tree is not the best predictor; the extensions combine the predictions of many trees, and the next lectures cover them. %%T 20:26%%
- Use a tree when interpretability and visualization matter, as in medical decision-making ([[COGS 109 Lecture 18 Slides.pdf#page=9|S9]]). A tree reads like a flow chart a doctor can follow. %%T 28:17%% Compared with a neural network, a tree is more interpretable because you can say which nodes matter for reaching the prediction. %%T 29:54%%

ISLP's summary of the trade-offs: trees are very easy to explain and can be displayed graphically, but they generally do not match the predictive accuracy of other approaches and can be very non-robust ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=349&selection=152,15,154,70|ISLP p. 342]] %%q: trees generally do not have the same level of predictive accuracy as some of the other regression and classification approaches%%).

## Fitting a regression tree

### The objective

Find the regions (boxes) that minimize the residual sum of squares. The boxes are J distinct, non-overlapping regions R1, R2, …, RJ ([[COGS 109 Lecture 18 Slides.pdf#page=10|S10]]).

$\displaystyle \text{RSS} = \sum_{j=1}^{J} \sum_{i \in R_j} \left(y_i - \hat{y}_{R_j}\right)^2$ ([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]])

- $J$: the number of regions; $\sum_{j=1}^{J}$ sums over all the regions. ([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]])
- $\sum_{i \in R_j}$: sums up the errors (residuals) for all data points in region $j$. ([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]])
- $y_i$: the response of data point $i$ (not defined on the slide). ([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]])
- $\hat{y}_{R_j}$: the mean response for the training data in the $j$th box/partition. ([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]])

([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]])

In words: within each box, compare each point to the box mean, square the gaps and add them; then add up across boxes. For the Hitters R3 box, the prediction is the mean (6.74, [[COGS 109 Lecture 18 Slides.pdf#page=4|S4]]) and each point's error is measured against it. %%T 33:21%%

<!-- poll -->
> [!question] Practice: lecture poll (S7)
> A regression tree predicts exam score ($Y$) from $X_1$: study hours and $X_2$: sleep hours. The tree has root x2 ≤ 5?; its Yes branch tests x1 ≤ 6? (leaves y=55 and y=70) and its No branch tests x1 ≤ 10? (leaves y=80 and y=90). What kind of student will score ~90? (A) sleeps > 5 hours and studies > 10 hours (B) studies > 5 hours and sleeps > 10 hours (C) sleeps ≤ 5 hours and studies > 6 hours (D) studies ≤ 5 hours and sleeps ≤ 6 hours

> [!note]- Answer
> **A.** The y=90 leaf is reached by answering No at the root (x2 > 5, sleep more than 5 hours) and No at x1 ≤ 10 (study more than 10 hours) ([[COGS 109 Lecture 18 Slides.pdf#page=7|S7]]). %%T 23:54%%
<!-- /poll -->

### Why we cannot just search all partitions

Checking every possible partition of the predictor space into boxes is computationally infeasible ([[COGS 109 Lecture 18 Slides.pdf#page=12|S12]]; [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=341&selection=150,23,155,5|ISLP p. 334]] %%q: it is computationally infeasible to consider every possible partition of the feature space into J boxes%%). The solution is **recursive binary splitting**, a top-down, greedy approach ([[COGS 109 Lecture 18 Slides.pdf#page=12|S12]]).

> [!definition]
> - **Top-down**: start with the whole predictor space at the top of the tree and split it step by step.
> - **Greedy**: pick the best split at each step without looking ahead for a better split later.
>
> ([[COGS 109 Lecture 18 Slides.pdf#page=12|S12]])

Greedy versus look-ahead in the baseball example: the greedy choice splits on Years first, because that gives the biggest immediate reduction in RSS. A non-greedy (look-ahead) choice would pick a worse first split, such as HmRun, that does not minimize RSS now but would lead to a better tree overall after more splits ([[COGS 109 Lecture 18 Slides.pdf#page=12|S12]]). A look-ahead search is very expensive, because it would have to build a whole tree for each candidate first split, so the course only uses the greedy approach, recursive binary splitting. %%T 36:44%% %%T 37:07%%

### Recursive binary splitting, step by step

1. Choose the predictor $X_j$ and the cutpoint $t$ that split the predictor space into $X_j > t$ and $X_j \le t$ and that reduce RSS the most. ([[COGS 109 Lecture 18 Slides.pdf#page=13|S13]])
2. Repeat: after splitting, look for the next predictor $X_j$ and cutpoint $t$ whose split reduces RSS the most within one of the regions created in Step 1. ([[COGS 109 Lecture 18 Slides.pdf#page=13|S13]])
3. Keep splitting regions in the same way until a stopping rule is reached (for example, each region has fewer than 5 data points left).

([[COGS 109 Lecture 18 Slides.pdf#page=13|S13]])

Here $X_j$ is the $j$th predictor and $t$ is the cutpoint, the threshold of the split ([[COGS 109 Lecture 18 Slides.pdf#page=13|S13]]). The figure shows a five-region tree with splits $X_1 \le t_1$, $X_2 \le t_2$, $X_1 \le t_3$ and $X_2 \le t_4$ ([[COGS 109 Lecture 18 Slides.pdf#page=13|S13]]). A cutpoint example: for GPA, a cutpoint of 3.0 puts students above 3.0 on one side and at or below on the other. %%T 37:25%%

## Overfitting and pruning

Recursive binary splitting gives good predictions on the training set but risks overfitting ([[COGS 109 Lecture 18 Slides.pdf#page=14|S14]]). The remedy is a smaller tree with fewer splits (fewer regions), which can lower variance and improve interpretation at the cost of a little bias ([[COGS 109 Lecture 18 Slides.pdf#page=14|S14]]). An overfit tree typically has very low bias and very high variance, and the goal is a tree just big enough to predict accurately. %%T 40:14%% Some splits may be useless: they reduce error very little. %%T 39:26%%

**Tree pruning**: grow a very large tree $T_0$ and prune it back to obtain a subtree ([[COGS 109 Lecture 18 Slides.pdf#page=14|S14]]). Stopping the moment a split gains little is not the answer: stop growing when a split gains little: a seemingly worthless split early on might be followed by a very good split later ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=343&selection=20,75,22,10|ISLP p. 336]] %%q: a seemingly worthless split early on in the tree might be followed by a very good split%%). Think of pruning a plant: cut back overcrowded branches. %%T 40:37%%

### Cost complexity (weakest link) pruning

Cost complexity pruning balances prediction accuracy (minimizing RSS) with tree complexity, measured by the number of terminal nodes ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]]). The goal is to find a subtree $T \subset T_0$ that minimizes

$\displaystyle \sum_{m=1}^{|T|} \sum_{i \in R_m} \left(y_i - \hat{y}_{R_m}\right)^2 + \alpha |T|$ ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])

- $\sum_{m=1}^{|T|}$: sum over all the regions in the subtree. ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- $\sum_{i \in R_m}$: sum up the errors (residuals) for all data points in region $m$. ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- $|T|$: the number of terminal nodes in the subtree. ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- $\alpha$: a tuning parameter that penalizes the complexity of subtree $T$. ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- $T_0$: the full tree (the symbol $y_i$ is the response, as in the RSS formula; $\hat{y}_{R_m}$ is the mean response in region $m$, the same idea as $\hat{y}_{R_j}$ above). ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])

([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])

How $\alpha$ behaves:
 ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- When $\alpha \to \infty$, the penalty is larger and the subtree gets smaller (more pruning). ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- When $\alpha = 0$, the subtree equals the full tree: $T = T_0$. ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])
- Choose $\alpha$ via cross-validation. ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])

([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])

The penalty works like the regularization penalty seen earlier in the course, and $\alpha$ plays the role the regularization parameter lambda did. %%T 42:52%% The penalty form is reminiscent of the lasso ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=343&selection=199,23,199,63|ISLP p. 336]] %%q: Equation 8.4 is reminiscent of the lasso%%). The reason for choosing $\alpha$ by cross-validation is that how much to prune depends on how well the tree predicts unseen data. %%T 43:32%% ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]])

> [!warning] Common confusion
> Complexity is counted in terminal nodes, not in how deep the tree is. More terminal nodes means a bigger tree with only a few observations per leaf. %%T 41:25%% A bigger $\alpha$ prices each terminal node higher, so the minimizing subtree has fewer of them ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]]).

### Putting it together: how to build a decision tree

```mermaid
flowchart TD
    A["1. Grow: recursive binary splitting on the train set until each terminal node has fewer than 5 observations (full tree T0)"] --> B["2. Prune: cost complexity pruning of T0 gives subtrees T for different values of alpha"]
    B --> C["3. Tune: cross-validation picks the alpha (optimal subtree) with the lowest CV error"]
```

([[COGS 109 Lecture 18 Slides.pdf#page=16|S16]])

**Alternative:** skip pruning and use cross-validation to tune stopping criteria directly, such as maximum depth or the minimum number of observations per node ([[COGS 109 Lecture 18 Slides.pdf#page=16|S16]]). Both options work. %%T 45:50%% ISLP's version of the algorithm: grow a large tree on the training data, apply cost complexity pruning to get a sequence of best subtrees as a function of $\alpha$, use K-fold cross-validation to choose $\alpha$, and return the subtree for the chosen $\alpha$ ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=344&selection=8,3,9,4|ISLP p. 337]] %%q: Use recursive binary splitting to grow a large tree on the training data%%).

### Tools: scikit-learn in Homework 7

Homework 7 uses `DecisionTreeRegressor`. The parameters to know: `criterion='squared_error'` (minimize RSS), `max_depth` (tree depth), `min_samples_split` and `min_samples_leaf` (stopping criteria) and `ccp_alpha` (cost complexity pruning $\alpha$) ([[COGS 109 Lecture 18 Slides.pdf#page=17|S17]]). You can tune `ccp_alpha`, or the depth and minimum-samples settings, with cross-validation. %%T 46:48%%

### Example: choosing tree size on the Hitters data

An unpruned Hitters tree beside a plot of mean squared error against tree size for the training, cross-validation and test sets ([[COGS 109 Lecture 18 Slides.pdf#page=18|S18]]). The training error is always lowest and keeps falling as the tree grows; the cross-validation curve guides the choice of size. It is lowest at a size of 3. The test error is close to its minimum there too (its lowest point on the plot is at size 10, only slightly lower). %%T 47:27%% %%T 47:53%% The minimum cross-validation error occurs at a tree size of three ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=346&selection=44,62,45,54|ISLP p. 339]] %%q: The minimum cross-validation error occurs at a tree size of three.%%). The pruned three-leaf tree is the one in Figure 8.1, the example tree above ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=344&selection=72,0,72,71|ISLP p. 337]] %%q: The pruned tree containing three terminal nodes is shown in Figure 8.1.%%).

## Classification trees

Most of what applies to regression trees also applies to classification trees. The differences: trees are grown with a different error metric (not RSS), and predictions are made by the majority vote of the observations in the leaf ([[COGS 109 Lecture 18 Slides.pdf#page=19|S19]]). Three metrics are used: classification error, the Gini index and cross-entropy ([[COGS 109 Lecture 18 Slides.pdf#page=19|S19]]). Example of a majority vote: a leaf with 3 fail and 2 pass predicts fail. %%T 48:42%% The class proportions in a leaf are also worth reading, not just the class ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=344&selection=96,23,97,50|ISLP p. 337]] %%q: we are often interested not only in the class prediction corresponding to a particular terminal node region%%).

In all three formulas, $\hat{p}_{mk}$ is the proportion of data points in the $m$th region that are from the $k$th class ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 18 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 18 Slides.pdf#page=22|S22]]). $K$ is the number of classes ([[COGS 109 Lecture 18 Slides.pdf#page=21|S21]]).

### Objective 1: classification error

$\text{Error} = 1 - \max_{k}\left(\hat{p}_{mk}\right)$ ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]])

The fraction of observations in a region that are not in the majority class ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]]). Its weakness: it ignores how mixed the classes in a region are. With node A having $p_m = (0.6, 0.4, 0)$ and node B having $p_m = (0.6, 0.2, 0.2)$, both have $\max_k = 0.6$ and error $= 1 - 0.6 = 0.4$. They have the same classification error, but node A is purer and gives clearer class separation ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]]).

### Objective 2: Gini index

$G = \sum_{k=1}^{K} \hat{p}_{mk}\left(1 - \hat{p}_{mk}\right)$ ([[COGS 109 Lecture 18 Slides.pdf#page=21|S21]])

The Gini index is a measure of total variance across the $K$ classes. $G$ is small if all $\hat{p}_{mk}$ are close to 0 or 1, so it measures **node purity**: a small $G$ means the leaf nodes contain mostly data from a single class ([[COGS 109 Lecture 18 Slides.pdf#page=21|S21]]). Same two nodes: node A $p_m = (0.6, 0.4, 0)$ gives $G = 0.48$ (more pure); node B $p_m = (0.6, 0.2, 0.2)$ gives $G = 0.56$ ([[COGS 109 Lecture 18 Slides.pdf#page=21|S21]]). Unlike classification error, the Gini index tells the two nodes apart.

### Objective 3: cross-entropy

$D = -\sum_{k=1}^{K} \hat{p}_{mk} \log \hat{p}_{mk}$ ([[COGS 109 Lecture 18 Slides.pdf#page=22|S22]])

Cross-entropy measures how uncertain the class distribution is. $D$ is small if $\hat{p}_{mk}$ is close to 0 or 1. It is very similar to the Gini index and also measures node purity: low entropy (small $D$) means leaf nodes contain mostly observations from a single class; high entropy (big $D$) means leaf nodes have mixed labels ([[COGS 109 Lecture 18 Slides.pdf#page=22|S22]]). The Gini index and entropy are quite similar numerically ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=346&selection=126,44,127,41|ISLP p. 339]] %%q: the Gini index and the entropy are quite similar numerically%%).

### Which metric for what

| Metric | Behaviour | Source |
|---|---|---|
| Classification error | Fraction not in the majority class; ignores how mixed a node is | [[COGS 109 Lecture 18 Slides.pdf#page=20\|S20]] |
| Gini index | Small when the $\hat{p}_{mk}$ are near 0 or 1; measures node purity | [[COGS 109 Lecture 18 Slides.pdf#page=21\|S21]] |
| Cross-entropy | Small when the $\hat{p}_{mk}$ are near 0 or 1; measures node purity, very similar to Gini | [[COGS 109 Lecture 18 Slides.pdf#page=22\|S22]] |

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> Which of the following statements about $\alpha$ (the tuning parameter in cost complexity pruning) is TRUE? Select all that apply. (A) Larger values of $\alpha$ result in smaller trees (B) When $\alpha = 0$ the tree is full size (C) As $\alpha$ increases, training RSS decreases (D) As $\alpha$ increases, the tree's bias increases (E) As $\alpha$ increases, the tree's variance increases

> [!note]- Answer
> **A, B and D.** The recording ends as this poll is read, so the reasoning comes from the slides: (A) is true, since as $\alpha \to \infty$ the subtree gets smaller ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]]). (B) is true, since at $\alpha = 0$ the subtree equals the full tree, $T = T_0$ ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]]). (D) is consistent with the slides: a smaller tree lowers variance at the cost of a little bias ([[COGS 109 Lecture 18 Slides.pdf#page=14|S14]]), so (E) is false. For (C), the slides do not say what happens to training RSS; ISLP says $\alpha$ controls a trade-off between the subtree's complexity and its fit to the training data, so a bigger $\alpha$ pays for a smaller tree with a worse training fit and (C) is false ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=343&selection=197,11,198,19|ISLP p. 336]] %%q: there is a price to pay for having a tree with many terminal nodes%%).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> Which of the following will maximize the node purity of a classification tree? Select all that apply. (A) Split nodes on predictors that minimize the classification error (B) Split nodes on predictors that minimize the Gini index (C) Split nodes on predictors that minimize cross-entropy (D) Grow the tree until each leaf has only 1 data point

> [!note]- Answer
> The poll was not taken in this class; it reappears as the first poll of Lecture 19, whose quiz gives the answer. What this lecture's slides establish: the Gini index and cross-entropy are node-purity measures, so (B) and (C) target purity ([[COGS 109 Lecture 18 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 18 Slides.pdf#page=22|S22]]). Classification error ignores how mixed the classes in a region are, and two nodes can share the same error while one is purer, so (A) does not track purity ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]]). For (D), the slides do not say whether single-observation leaves count as maximal purity; they do warn that very large trees risk overfitting ([[COGS 109 Lecture 18 Slides.pdf#page=14|S14]]).
<!-- /poll -->

Gini or entropy is typically used to evaluate the quality of a split, because these two are more sensitive to node purity than the classification error rate ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=346&selection=129,66,131,10|ISLP p. 339]] %%q: since these two approaches are more sensitive to node purity than is the classification error rate%%). The classification error rate is preferable if prediction accuracy of the final pruned tree is the goal ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=346&selection=136,10,137,33|ISLP p. 339]] %%q: the classification error rate is preferable if prediction accuracy of the final pruned tree is the goal%%).

> [!example] Worked example
> Why would a tree make a split whose two leaves predict the same class? In the heart-disease tree, some splits give two leaves that both predict Yes. The split still helps because it increases node purity: the right leaf has all 9 observations Yes, while the left leaf has 7 of 11 Yes, so a test observation in the right leaf is far more certain to be Yes. Classification error does not improve, but the Gini index and entropy do ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=348&selection=4,54,8,1|ISLP p. 341]] %%q: The split is performed because it leads to increased node purity.%%). The tree simply picks whichever split lowers its splitting metric the most, and a tree can keep splitting until every observation is its own leaf, which pruning then cuts back. %%T 14:24%% %%T 14:58%%

## Know for the exam

- [ ] Name the parts of a tree (root, branch, internal node, terminal node/leaf) and read a prediction off a regression tree ([[COGS 109 Lecture 18 Slides.pdf#page=4|S4]], [[COGS 109 Lecture 18 Slides.pdf#page=5|S5]]).
- [ ] Given a tree diagram, say what kind of observation reaches a given leaf, as in the exam-score poll ([[COGS 109 Lecture 18 Slides.pdf#page=7|S7]]).
- [ ] Explain that the root-level split is the most important predictor, and that all observations in a leaf share one prediction ([[COGS 109 Lecture 18 Slides.pdf#page=5|S5]]).
- [ ] State how regression and classification trees predict (leaf mean versus majority vote) ([[COGS 109 Lecture 18 Slides.pdf#page=6|S6]]).
- [ ] Place trees on the attribute table: prediction, supervised, non-parametric, flexibility HIGH, interpretability MID ([[COGS 109 Lecture 18 Slides.pdf#page=6|S6]]).
- [ ] Give reasons to use a tree: non-linear relationships, building block for modern methods, interpretability and visualization ([[COGS 109 Lecture 18 Slides.pdf#page=8|S8]], [[COGS 109 Lecture 18 Slides.pdf#page=9|S9]]).
- [ ] Write the RSS objective for regression trees and define every symbol ([[COGS 109 Lecture 18 Slides.pdf#page=11|S11]]).
- [ ] Explain why recursive binary splitting is used, and define top-down and greedy with the Years-first versus HmRun-first example ([[COGS 109 Lecture 18 Slides.pdf#page=12|S12]]).
- [ ] List the steps of recursive binary splitting and give an example stopping rule ([[COGS 109 Lecture 18 Slides.pdf#page=13|S13]]).
- [ ] Explain why large trees overfit and how pruning trades variance against a little bias ([[COGS 109 Lecture 18 Slides.pdf#page=14|S14]]).
- [ ] Write the cost complexity criterion, define $\alpha$ and $|T|$, and state what happens as $\alpha \to \infty$ and at $\alpha = 0$ ([[COGS 109 Lecture 18 Slides.pdf#page=15|S15]]).
- [ ] Describe the grow, prune, tune procedure and the alternative of tuning stopping criteria by cross-validation ([[COGS 109 Lecture 18 Slides.pdf#page=16|S16]]).
- [ ] Match the Homework 7 `DecisionTreeRegressor` parameters to their roles ([[COGS 109 Lecture 18 Slides.pdf#page=17|S17]]).
- [ ] Choose a tree size from a training/CV/test error plot ([[COGS 109 Lecture 18 Slides.pdf#page=18|S18]]).
- [ ] Write classification error, Gini index and cross-entropy, define $\hat{p}_{mk}$, and compute them for a node like $p_m = (0.6, 0.4, 0)$ ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 18 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 18 Slides.pdf#page=22|S22]]).
- [ ] Explain why classification error cannot separate two nodes that Gini and cross-entropy can, and what node purity means ([[COGS 109 Lecture 18 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 18 Slides.pdf#page=21|S21]]).
- [ ] The two polls on $\alpha$ and node purity are practice; answer them from the quiz's Lecture polls section ([[COGS 109 Lecture 18 Slides.pdf#page=23|S23]], [[COGS 109 Lecture 18 Slides.pdf#page=24|S24]]).
