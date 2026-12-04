# COGS 109 Lecture 19: Ensemble Methods (Bagging, Random Forests, Boosting)

## What this lecture is about

A single decision tree is easy to read but unstable and not very accurate, so the toolkit for classification trees is finished here for classification trees and then fixes the weaknesses of single trees by combining many of them. You first learn the three split criteria for classification trees (classification error, Gini index, cross-entropy) and why the first one is the weakest ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]]). Then come three ensemble methods: bagging, random forests and boosting ([[COGS 109 Lecture 19 Slides.pdf#page=11|S11]]). Bagging and random forests average independent trees to cut variance; boosting grows trees one after another to cut bias ([[COGS 109 Lecture 19 Slides.pdf#page=24|S24]]).

## Course logistics from this class

- Assigned reading: ISLP Ch 8.1–8.2. Homework 7 is due the following Monday ([[COGS 109 Lecture 19 Slides.pdf#page=1|S1]]).
- The class is device-free ([[COGS 109 Lecture 19 Slides.pdf#page=1|S1]]).
- **Project Checkpoint 3.** Pick one outcome type, regression (Checkpoint 1) or classification (Checkpoint 2), and reuse that checkpoint's question. Each student chooses a different method from: decision tree, bagging, random forest, boosting methods (including XGBoost/LightGBM), PCA. Then synthesize: do the predictors that mattered in Checkpoint 1 or 2 also matter now? Weigh accuracy against interpretability and answer the question. It is due Friday of Week 10 ([[COGS 109 Lecture 19 Slides.pdf#page=2|S2]]). It is worth slightly more points than Checkpoints 1 and 2, and it is one of the only things due on a Friday because the last class meeting is a project expo where each group presents live to another group in a different room %%T 2:53%% %%T 3:01%%.
- **Individual oral exams.** Each student books a 5-minute, one-on-one oral exam with Prof. Lai, in person in CSB 244, December 4–7. If you book Friday, Dec 4, your group's full video is due at least 6 hours before the earliest oral exam in your group ([[COGS 109 Lecture 19 Slides.pdf#page=3|S3]]). Questions cover four areas: assumptions, your modeling choices, defending those choices on bias/variance, accuracy and limitations, and interpretation of the model and findings ([[COGS 109 Lecture 19 Slides.pdf#page=3|S3]]). Prof. Lai watches your project video first and asks about what you said in it, so anything you recap from Checkpoints 1 and 2 is fair game; you bring no notes, and she may put your slides on screen %%T 6:11%% %%T 7:26%% %%T 8:27%%.
- A Cognitive Science Student Association grad student panel (Thursday, Nov 19, DIB 208, 5:30–7:30 PM) is advertised on a flyer ([[COGS 109 Lecture 19 Slides.pdf#page=4|S4]]). Office hours are today 3:15–4:30 pm at the CSB Courtyard ([[COGS 109 Lecture 19 Slides.pdf#page=27|S27]]).

## Part 1: Split criteria for classification trees

For a regression tree the error to minimize is the RSS. For a classification tree there are three possible objectives, and each one searches for regions $R_1, R_2, \ldots, R_J$ that make it small %%T 10:09%%. All three use the same ingredient, $\hat{p}_{mk}$: the proportion of data points in the $m$th region that are from the $k$th class ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]]).

### Objective 1: classification error

$$\text{Error} = 1 - \max_k(\hat{p}_{mk})$$
Source: ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]])

- $\hat{p}_{mk}$: proportion of data points in the $m$th region from the $k$th class; $\max_k$ picks the majority class's proportion; $R_1,\ldots,R_J$ are the regions (boxes) ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]]).

It is the fraction of observations in a region that are not in the majority class. Its flaw is that it ignores how mixed the other classes are ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]]).

> [!example] Worked example
> Take three classes in a node. Node A has $p_m = (0.6, 0.4, 0)$ and Node B has $p_m = (0.6, 0.2, 0.2)$. In both, the majority proportion is 0.6, so the error is $1 - 0.6 = 0.4$ for both. Node A is purer because its classes are less mixed (it provides clearer class separation), yet classification error cannot tell the two nodes apart ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]]). Both nodes would predict the same class; Node B just has more mixed minority classes %%T 14:18%%.

That blind spot is why classification error is not the best metric to grow a tree on %%T 14:36%%.

### Objective 2: Gini index

$$G = \sum_{k=1}^{K} \hat{p}_{mk}(1-\hat{p}_{mk})$$
Source: ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]])

- $G$: the Gini index of region $m$; $K$: the number of classes; $\hat{p}_{mk}$: proportion of data points in the $m$th region from the $k$th class ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]]).

The Gini index measures total variance across the $K$ classes. $G$ is small when every $\hat{p}_{mk}$ is close to 0 or 1, which means the leaf contains mostly data from a single class: small $G$ means high node purity ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]]). A quick check of why: a proportion near 0 or near 1 makes $\hat{p}(1-\hat{p})$ close to 0, while a middling proportion makes it larger %%T 15:24%%.

> [!example] Worked example
> Same two nodes as above. Node A, $p_m = (0.6, 0.4, 0)$, gives $G = 0.48$ and is the purer node. Node B, $p_m = (0.6, 0.2, 0.2)$, gives $G = 0.56$ ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]]). Unlike classification error, the Gini index separates them, and the smaller value marks the purer node.

**Instructor emphasis:** the Gini index is the one to focus on for the homework and the exams %%T 17:30%%.

### Objective 3: cross-entropy

$$D = -\sum_{k=1}^{K} \hat{p}_{mk} \log \hat{p}_{mk}$$
Source: ([[COGS 109 Lecture 19 Slides.pdf#page=7|S7]])

- $D$: the cross-entropy of region $m$; $K$ and $\hat{p}_{mk}$ as above ([[COGS 109 Lecture 19 Slides.pdf#page=7|S7]]).

Cross-entropy measures how uncertain the class distribution is. $D$ is small when $\hat{p}_{mk}$ is close to 0 or 1; low entropy means leaf nodes hold mostly one class, high entropy means mixed labels. It is very similar to the Gini index and also measures node purity ([[COGS 109 Lecture 19 Slides.pdf#page=7|S7]]). Gini and cross-entropy essentially tell you the same thing; Gini is more common for decision trees, cross-entropy for neural networks %%T 19:43%% %%T 19:51%%.

### Comparison

| | Classification error | Gini index | Cross-entropy |
| --- | --- | --- | --- |
| Formula | $1 - \max_k(\hat{p}_{mk})$ | $\sum_{k=1}^{K}\hat{p}_{mk}(1-\hat{p}_{mk})$ | $-\sum_{k=1}^{K}\hat{p}_{mk}\log\hat{p}_{mk}$ |
| Sees how mixed the classes are? | No, only the majority class ([[COGS 109 Lecture 19 Slides.pdf#page=5\|S5]]) | Yes, a purity measure ([[COGS 109 Lecture 19 Slides.pdf#page=6\|S6]]) | Yes, a purity measure ([[COGS 109 Lecture 19 Slides.pdf#page=7\|S7]]) |
| Small value means | Few observations outside the majority class | Leaf is mostly one class | Leaf is mostly one class |

> [!warning] Common confusion
> Two nodes can have identical classification error and still differ in purity (0.4 and 0.4 above, but $G$ of 0.48 versus 0.56). Purity criteria are the ones that reward nodes dominated by a single class ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]], [[COGS 109 Lecture 19 Slides.pdf#page=6|S6]]).

<!-- poll -->
> [!question] Practice: lecture poll (S8)
> Which of the following will maximize the node purity of a classification tree? Select all that apply. (A) Split nodes on predictors that minimize the classification error (B) Split nodes on predictors that minimize the Gini index (C) Split nodes on predictors that minimize cross-entropy (D) Grow the tree until each leaf has only 1 data point

> [!note]- Answer
> **B, C and D** %%T 21:08%%. Gini index and cross-entropy both measure node purity ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 19 Slides.pdf#page=7|S7]]); classification error ignores how mixed the classes are, so A is out ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]]). D is true because a leaf with a single data point is trivially pure %%T 21:21%%. Growing a full tree also overfits ([[COGS 109 Lecture 19 Slides.pdf#page=9|S9]]).
<!-- /poll -->

## Part 2: Why combine trees

Single decision trees have clear strengths ([[COGS 109 Lecture 19 Slides.pdf#page=9|S9]]):

- very easy to interpret and visualize;
- handle numerical and categorical data naturally, with no dummy variables needed;
- need little preprocessing (no scaling or normalization);
- model nonlinear relationships and interactions automatically.

They also have limitations ([[COGS 109 Lecture 19 Slides.pdf#page=9|S9]]):

- full (unpruned) trees overfit;
- they are unstable, meaning high variance: small changes in the data can produce very different trees;
- the greedy splitting algorithm can miss the optimal tree;
- a single tree has lower prediction accuracy.

The fix is to combine trees to improve prediction, at the cost of some interpretability. The ensemble methods are bagging, random forests and boosting ([[COGS 109 Lecture 19 Slides.pdf#page=9|S9]]). Once you combine many trees you can no longer draw the model as one tree %%T 24:04%%. A decision tree has high variance, and a low-variance procedure gives similar results on distinct data sets ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=350&selection=39,0,42,1|ISLP p. 343]] %%q: The decision trees discussed in Section 8.1 suffer from high variance.%%).

> [!definition]
> Bagging, random forests and boosting are not models by themselves. They are methods of combining many decision trees to increase prediction accuracy ([[COGS 109 Lecture 19 Slides.pdf#page=11|S11]]). They are very commonly used in industry %%T 24:32%%.

## Part 3: Bagging

**The problem.** Decision trees have high variance: change the training data a little and you can end up with an entirely different tree ([[COGS 109 Lecture 19 Slides.pdf#page=12|S12]]).

> [!definition]
> **Bagging** = bootstrap aggregation: a method of averaging predictions from many models in order to reduce variance. It works for regression or classification trees, is more flexible but less interpretable than a single tree, and gives higher prediction accuracy than a single tree ([[COGS 109 Lecture 19 Slides.pdf#page=12|S12]]). Bagging is a general-purpose method that can be applied to models other than trees; here it is used with trees %%T 26:22%%.

The bootstrap is the resampling idea from earlier in the course: draw a new sample from your data with replacement, the same size as the original (the candy-bag demonstration) %%T 25:49%%.

### The bagging algorithm ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]])

1. Sample $B$ bootstrapped training data sets from the original data set (use a large $B$). ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]])
2. Fit $B$ full decision trees (no pruning) to the $B$ training sets. ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]])
3. Obtain $\hat{f}^{*b}(x)$, tree $b$'s prediction for a new data point $x$. ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]])
4. **Regression trees:** average all the predictions:
   $$\hat{f}_{\text{bag}}(x) = \frac{1}{B}\sum_{b=1}^{B}\hat{f}^{*b}(x)$$
Source: ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]])
5. **Classification trees:** take the majority vote across all predictions to obtain $\hat{f}_{\text{bag}}(x)$. ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]])

- $\hat{f}^{*b}(x)$: tree $b$'s prediction for a new data point $x$; $B$: the number of bootstrapped training sets (and trees); $b$: the index of a tree; $\hat{f}_{\text{bag}}(x)$: the bagged prediction ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]]).

Why it works: averaging across many predictions reduces variance because random noise in the individual models gets averaged out ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]]). Each tree is grown deep and not pruned, so each has high variance but low bias, and averaging reduces the variance ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=351&selection=79,20,80,9|ISLP p. 344]] %%q: Hence each individual tree has high variance, but low bias.%%).

**How many trees?** Use a large $B$, on the order of 200 to 300 trees %%T 28:13%%; a large $B$ is the first thing the algorithm asks for ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]]); with only a few trees the majority vote could split, which is why you need many %%T 28:13%% %%T 31:32%%. A very large $B$ does not cause bagging to overfit ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=351&selection=132,0,136,28|ISLP p. 344]] %%q: using a very large value of B will not lead to overfitting%%).

> [!example] Worked example
> Predict exam score with a regression tree. Bagging fits $B$ trees, each giving a different predicted exam score for a student, and averages them. For a classification outcome (industry, master's or PhD) each of the $B$ trees votes for a class and the most common vote wins, for instance when 70% of the trees say "industry" %%T 29:18%% %%T 30:25%% ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]]).

### Out-of-bag (OOB) error estimation ([[COGS 109 Lecture 19 Slides.pdf#page=14|S14]])

How do you estimate the test error of a bagged decision tree? Use the bootstrap itself:

1. Draw $B$ bootstrap samples of size $n$ with replacement from your dataset. ([[COGS 109 Lecture 19 Slides.pdf#page=14|S14]])
2. Train $B$ trees on the bootstrap samples (each contains about 63.2% of the data points). ([[COGS 109 Lecture 19 Slides.pdf#page=14|S14]])
3. Use the trees to make "out-of-bag" predictions: predict the outcome for the data points that were NOT included in the bootstrap sample (about 36.8% of data points).
4. Average the OOB error of the $B$ trees to obtain an estimate of the bagged test error. ([[COGS 109 Lecture 19 Slides.pdf#page=14|S14]])

The candy example is a dataset of five items, a bootstrap sample that repeats one item and omits two, and those two omitted items forming the OOB sample ([[COGS 109 Lecture 19 Slides.pdf#page=14|S14]]).

The OOB error is a valid test-error estimate because each observation is predicted using only trees that were not fit using it, and it avoids cross-validation, which is convenient for large data sets ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=352&selection=65,41,66,47|ISLP p. 345]] %%q: The resulting OOB error is a valid estimate of the test error for the bagged model%%).

### Variable importance ([[COGS 109 Lecture 19 Slides.pdf#page=15|S15]])

Bagged models predict very accurately but are not very interpretable, because you average over many different trees. To find which predictors matter, use **variable (feature) importance**: how much a predictor $X_j$ helps reduce the training RSS (regression) or the Gini index (classification) when it is used to split a node. The bigger the drop in RSS or Gini index, the more important $X_j$ is ([[COGS 109 Lecture 19 Slides.pdf#page=15|S15]]). The drop is averaged over all $B$ trees ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=352&selection=92,20,93,28|ISLP p. 345]] %%q: one can obtain an overall summary of the importance of each predictor using the RSS%%).

Intuition: if the best predictor is chosen as the root split in most of many trees, it is a very important predictor %%T 34:50%%. You will compute variable importance in the homework and in Project Checkpoint 3 if you use a tree model %%T 36:12%%.

> [!warning] Common confusion
> Bagging improves accuracy but costs interpretability: you can no longer read off a single tree ([[COGS 109 Lecture 19 Slides.pdf#page=12|S12]], [[COGS 109 Lecture 19 Slides.pdf#page=15|S15]]). Variable importance is the substitute for interpretation, not a restored tree.

## Part 4: Random forests

Random forests reduce variance even more than bagging ([[COGS 109 Lecture 19 Slides.pdf#page=16|S16]]). The method is the same as bagging, building $B$ decision trees from $B$ bootstrapped samples, but every time a tree is split, a random sample of $m$ predictors is chosen as split candidates from the full set of $p$ predictors, and the split may only use one of those $m$ randomly chosen predictors ([[COGS 109 Lecture 19 Slides.pdf#page=16|S16]]).

- $B$: number of trees; $m$: number of randomly chosen candidate predictors at a split; $p$: total number of predictors ([[COGS 109 Lecture 19 Slides.pdf#page=16|S16]]).

**Why restrict the splits?** In some data sets, bagged trees would come out nearly identical. Restricting candidates makes the trees slightly different from each other, which decorrelates the trees; averaging then reduces the variance by averaging out random noise ([[COGS 109 Lecture 19 Slides.pdf#page=16|S16]]) %%T 37:45%%. The mechanism: if one very strong predictor exists, most bagged trees use it at the top split, so the trees are highly correlated, and averaging highly correlated quantities reduces variance much less ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=354&selection=5,57,6,53|ISLP p. 347]] %%q: does not lead to as large of a reduction in variance as averaging many%%).

**Choosing $m$** ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]]):

- When $m = p$, random forests = bagging. ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]])
- We typically use $m \approx \sqrt{p}$. ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]])
- If predictors are correlated, use a smaller $m$. ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]])
- Test error is lower for random forests ($m \approx \sqrt{p}$) than for bagging ($m = p$). The plot compares $m = p$, $m = p/2$ and $m = \sqrt{p}$ against the number of trees. ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]])

> [!definition]
> **Bagging is the special case of a random forest with $m = p$** ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]]). The only difference between them is how many predictors each split may consider.

Because random forests typically have lower test error than bagging, people default to random forests %%T 40:22%%. Using $m \approx \sqrt{p}$ is the common choice %%T 39:29%%. ([[COGS 109 Lecture 19 Slides.pdf#page=17|S17]])

### Bagging vs. random forest, in the plot ([[COGS 109 Lecture 19 Slides.pdf#page=18|S18]])

The plot shows error against $B$ (the number of bootstrapped training sets, i.e. trees) for four quantities plus a dashed line for the test error of one decision tree: true test error for bagging, true test error for random forest, OOB error for bagging, and OOB error for random forest. Takeaway: random forests have lower test and OOB error than bagging. With enough trees both ensembles end below the dashed single-tree line, though bagging's test error climbs above it for a stretch near 140 to 165 trees; random forest stays below it throughout %%T 40:53%%. ([[COGS 109 Lecture 19 Slides.pdf#page=18|S18]])

## Part 5: Boosting

> [!definition]
> **Boosting** improves prediction accuracy like bagging, by training multiple models and combining them. But it grows the trees **sequentially**: each new tree is fit on the residuals (errors) of the previous tree and then added to the previous tree. This allows the model to grow slowly ([[COGS 109 Lecture 19 Slides.pdf#page=19|S19]]).

Bagging and random forests train independent trees on different bootstrap data sets; boosting builds each tree to make up for what the earlier trees did not capture %%T 42:03%% %%T 42:28%%. Boosting uses no bootstrap sampling and fits each tree to a modified version of the original data ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=355&selection=70,13,71,59|ISLP p. 348]] %%q: Boosting does not involve bootstrap sampling; instead each tree is fit on a modified version of the original data set.%%). Plain boosting is introduced here; gradient boosting, the modern version, comes next class %%T 41:42%%.

### The boosting algorithm ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]])

1. Fit a small tree $b$ with 1 split ($d = 1$) and make predictions $\hat{f}^b$. ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]])
2. Calculate the residuals (error): $y_i - \hat{f}^b(x_i)$. ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]])
3. Then fit the next small tree on the residuals of the previous tree (it tries to make up for the errors of the first tree).
4. Repeat #1–4 a total of $B$ times. ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]])
5. The final boosted model's prediction is a weighted sum of all the trees' predictions:
   $$\hat{f}(x) = \sum_{b=1}^{B} \lambda \hat{f}^b(x_i)$$
Source: ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]])

- $b$: tree index; $d$: number of splits (tree depth); $\hat{f}^b$: tree $b$'s prediction; $y_i$: the observed outcome of data point $i$; $x_i$: its predictors; $B$: the number of repetitions; $\lambda$: the weight on each tree's prediction (named the learning rate / shrinkage on the tuning-parameter slide, [[COGS 109 Lecture 19 Slides.pdf#page=22|S22]]). The formula mixes $x$ on the left with $x_i$ inside the sum; it is copied as written ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]]).

The growth, diagrammed: iteration 1 is a single small tree with high error, iteration 2 adds a second tree and the error falls, and by iteration $N$ the sum of $N$ trees has the lowest error ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]]). In this algorithm $B$ is the number of iterations of fitting a tree to the residuals, so the larger $B$ is, the more you are fitting residuals, and a very large $B$ risks overfitting %%T 45:25%% %%T 45:47%%.

**Residuals.** The error being fit is the residual of the current model, not a right/wrong classification flag. In the exam score example, the next tree is fit on each person's remaining error in exam score %%T 44:56%%.

### Adding up trees ([[COGS 109 Lecture 19 Slides.pdf#page=21|S21]])

> [!example] Worked example
> Tree 1 splits on *age < 20*: younger people get +2 and older people get -1. Tree 2 splits on *Use Computer Daily*: yes gets +0.9 and no gets -0.9. A young person who uses a computer daily gets $f = 2 + 0.9 = 2.9$. An older person who does not use a computer daily gets $f = -1 - 0.9 = -1.9$. Predictions are made by adding values across the sequential trees ([[COGS 109 Lecture 19 Slides.pdf#page=21|S21]]). With more trees you keep adding each tree's value %%T 47:35%%.

### Boosting tuning parameters ([[COGS 109 Lecture 19 Slides.pdf#page=22|S22]])

| Parameter | Meaning | Effect |
| --- | --- | --- |
| $B$ | number of trees | controls model complexity; unlike bagging and random forests, too large a $B$ may cause boosting to overfit | ([[COGS 109 Lecture 19 Slides.pdf#page=22\|S22]])
| $\lambda$ | learning rate (shrinkage) | smaller values mean slower learning and less overfitting | ([[COGS 109 Lecture 19 Slides.pdf#page=22\|S22]])
| $d$ | tree depth (how many splits) | controls how much each tree can model interactions between variables (usually $d$ = 1–3) | ([[COGS 109 Lecture 19 Slides.pdf#page=22\|S22]])

Rule of thumb: with large $B$, small $\lambda$, and small $d$ you can maximize predictive accuracy ([[COGS 109 Lecture 19 Slides.pdf#page=22|S22]]) %%T 49:40%%. So for boosting you do not want $B$ too high or too low, unlike bagging and random forests where you want $B$ high %%T 48:35%%. Fitting a boosted model well is an art %%T 49:50%%. Boosting can overfit if $B$ is too large, so $B$ is chosen by cross-validation ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=356&selection=165,37,170,12|ISLP p. 349]] %%q: boosting can overfit if B is too large%%); typical $\lambda$ values are 0.01 or 0.001 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=356&selection=179,35,189,3|ISLP p. 349]] %%q: Typical values are 0.01 or 0.001%%); and $d = 1$ often works well ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=356&selection=206,25,212,10|ISLP p. 349]] %%q: Often d = 1 works well%%).

> [!warning] Common confusion
> $B$ plays opposite roles. In bagging and random forests, more trees is safe (you average more); in boosting, too many trees can overfit because each tree chases the previous tree's residuals ([[COGS 109 Lecture 19 Slides.pdf#page=22|S22]]) %%T 48:35%%.

### Boosting vs. random forest ([[COGS 109 Lecture 19 Slides.pdf#page=23|S23]])

The plot of test classification error against $B$ compares random forest with $m = \sqrt{p}$, boosting with $d = 2$ and boosting with $d = 1$. The $d = 1$ boosted model ends lowest, the $d = 2$ boosted model next and the random forest highest. Takeaway: boosting outperforms random forests (and bagging) in terms of minimizing test error ([[COGS 109 Lecture 19 Slides.pdf#page=23|S23]]).

## Part 6: Summary of the three methods ([[COGS 109 Lecture 19 Slides.pdf#page=24|S24]])

| | Bagging / random forests | Boosting |
| --- | --- | --- |
| How trees are trained | independently, in parallel | sequentially |
| How predictions are combined | average the trees' predictions | add the trees' predictions |
| Main goal | reduce model variance | reduce model bias, achieving higher accuracy |
| Accuracy | better than a single tree; random forests better than bagging | best for predictive accuracy |

The two diagrams contrast the "Parallel" arrangement of bagging with the "Sequential" arrangement of boosting ([[COGS 109 Lecture 19 Slides.pdf#page=24|S24]]).

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> Which statement correctly compares bagging and random forests? (A) Bagging reduces variance more than random forests (B) Random forests are less accurate than bagging (C) Random forests are more flexible than bagging (D) Bagging is more flexible than random forests

> [!note]- Answer
> The poll slide marks no answer, and the recording ends before this poll was taken. The lecture settles that A and B are wrong: random forests reduce variance even more than bagging ([[COGS 109 Lecture 19 Slides.pdf#page=16|S16]]) and have lower test and OOB error ([[COGS 109 Lecture 19 Slides.pdf#page=18|S18]]). The materials do not compare the flexibility of random forests and bagging, so they do not settle C versus D.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> Which configuration of boosting tuning parameters is most likely to overfit the data? (A) Small $B$, small $\lambda$, shallow tree depth (small $d$) (B) Large $B$, small $\lambda$, shallow tree depth (small $d$) (C) Large $B$, large $\lambda$, deep tree depth (large $d$) (D) Small $B$, large $\lambda$, deep tree depth (large $d$)

> [!note]- Answer
> The poll slide marks no answer, and the recording ends before this poll was taken. What the lecture establishes: too large a $B$ may cause overfitting, smaller $\lambda$ means slower learning and less overfitting, and $d$ controls how much interaction each tree can model; the recommended accuracy-maximizing setting is large $B$, small $\lambda$, small $d$ ([[COGS 109 Lecture 19 Slides.pdf#page=22|S22]]) %%T 49:40%%. Option C is the only one that pairs a large $B$ with a large $\lambda$ and deep trees, so it is the likeliest to overfit by these rules, but the slides do not state that conclusion directly.
<!-- /poll -->

## Know for the exam

- [ ] Compute classification error, Gini index and cross-entropy's qualitative behavior for a node, and explain why classification error fails to distinguish nodes of different purity ([[COGS 109 Lecture 19 Slides.pdf#page=5|S5]], [[COGS 109 Lecture 19 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 19 Slides.pdf#page=7|S7]]).
- [ ] **(instructor emphasis)** Focus on the Gini index for homework and exams: compute it for a node such as $p_m = (0.6, 0.4, 0)$ ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]]) %%T 17:30%%.
- [ ] State that a small $G$ or $D$ means a purer node, and that growing a tree until each leaf holds one data point also gives pure leaves ([[COGS 109 Lecture 19 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 19 Slides.pdf#page=7|S7]]) %%T 21:08%%.
- [ ] List the strengths and limitations of single decision trees ([[COGS 109 Lecture 19 Slides.pdf#page=9|S9]]).
- [ ] Explain what ensemble methods are and why they are not models by themselves ([[COGS 109 Lecture 19 Slides.pdf#page=11|S11]]).
- [ ] Define bagging and write the five-step algorithm, including the regression average and the classification majority vote ([[COGS 109 Lecture 19 Slides.pdf#page=13|S13]]).
- [ ] Describe OOB error estimation, including the roughly 63.2% / 36.8% split ([[COGS 109 Lecture 19 Slides.pdf#page=14|S14]]).
- [ ] **(instructor emphasis)** Explain variable importance and how it is computed from the drop in RSS or Gini index; you will compute it in the homework and Checkpoint 3 ([[COGS 109 Lecture 19 Slides.pdf#page=15|S15]]) %%T 36:12%%.
- [ ] Explain how random forests differ from bagging, why that decorrelates trees, and the role of $m$ ($m = p$ gives bagging, $m \approx \sqrt{p}$ is typical, smaller $m$ for correlated predictors) ([[COGS 109 Lecture 19 Slides.pdf#page=16|S16]], [[COGS 109 Lecture 19 Slides.pdf#page=17|S17]]).
- [ ] Interpret the bagging vs. random forest plot: random forests have lower test and OOB error ([[COGS 109 Lecture 19 Slides.pdf#page=18|S18]]).
- [ ] Describe the boosting algorithm, the sequential fitting on residuals and the weighted-sum prediction, and add trees' values as in the age / computer example ([[COGS 109 Lecture 19 Slides.pdf#page=20|S20]], [[COGS 109 Lecture 19 Slides.pdf#page=21|S21]]).
- [ ] Name boosting's three hyperparameters ($B$, $\lambda$, $d$), what each does, and which settings risk overfitting ([[COGS 109 Lecture 19 Slides.pdf#page=22|S22]]).
- [ ] Compare the three methods: variance reduction in parallel versus bias reduction sequentially; boosting gives the lowest test error in the plot ([[COGS 109 Lecture 19 Slides.pdf#page=23|S23]], [[COGS 109 Lecture 19 Slides.pdf#page=24|S24]]).
- [ ] Be ready for the oral exam areas (assumptions, modeling choices, bias/variance and accuracy defence, interpretation) for the model you present ([[COGS 109 Lecture 19 Slides.pdf#page=3|S3]]).
