# COGS 109 Lecture 20: Modern tree methods (XGBoost, LightGBM)

## What this lecture is about

Boosting builds a prediction out of many small trees grown one after another, each fitted to the errors the model still makes ([[COGS 109 Lecture 20 Slides.pdf#page=3|S3]]). You first follow one six-point example by hand, then see the general algorithm and its three tuning knobs. XGBoost and LightGBM are two modern versions of the same model: XGBoost adds penalties that fight overfitting, LightGBM adds speed ([[COGS 109 Lecture 20 Slides.pdf#page=16|S16]]). The skill to take away is knowing when to reach for each one ([[COGS 109 Lecture 20 Slides.pdf#page=23|S23]]). %%T 48:36%%

## Boosting: the idea

Like bagging, boosting improves accuracy by training many models and combining them. The difference is the order: bagging and random forests grow their trees in parallel and average them, while boosting grows trees **sequentially** ([[COGS 109 Lecture 20 Slides.pdf#page=3|S3]]). %%T 3:45%% %%T 3:56%%

Each new tree is fitted to the residuals (errors) of the model so far, and is then added to it. The model grows slowly, fixing a little of what it still gets wrong at each step ([[COGS 109 Lecture 20 Slides.pdf#page=3|S3]]).

## Worked example: exam score from hours studied

Six students: hours studied $x$ and exam score $y$ ([[COGS 109 Lecture 20 Slides.pdf#page=4|S4]]).

| Hours | Score |
|---|---|
| 1 | 70 |
| 2 | 72 |
| 3 | 80 |
| 4 | 82 |
| 5 | 94 |
| 6 | 94 |

**Step 0: start with the mean.** Predict the mean score for everyone, $\hat f_0 = \bar y = 82$. The residuals are $r_i = y_i - \hat f_0$: $-12, -10, -2, 0, +12, +12$ ([[COGS 109 Lecture 20 Slides.pdf#page=4|S4]]). Here $\hat f_0$ is the starting prediction, $\bar y$ the mean score, $y_i$ student $i$'s score and $r_i$ the residual (the error shown as the red lines in the plot). %%T 5:11%%

**Step 1: fit Tree 1 to the residuals.** Tree 1 never sees $y$. The outcome it predicts is the residuals $r$ ([[COGS 109 Lecture 20 Slides.pdf#page=5|S5]]). It splits on hours studied at the point that fits the residuals best, $x < 4.5$, which separates the negative residuals from the big positive ones. Each leaf holds the mean residual of its region ([[COGS 109 Lecture 20 Slides.pdf#page=6|S6]]):

- $x < 4.5$: $\dfrac{-12-10-2+0}{4} = -6$ ([[COGS 109 Lecture 20 Slides.pdf#page=6|S6]])
- $x > 4.5$: $\dfrac{12+12}{2} = +12$ ([[COGS 109 Lecture 20 Slides.pdf#page=6|S6]])

The split point comes from trying split points and keeping the one with the smallest error in predicting the residuals. %%T 7:49%%

> [!warning] Common confusion
> The tree is predicting residuals, not exam scores. A leaf value of $-6$ means that the first model overshoots this group by about 6, not that these students score $-6$ ([[COGS 109 Lecture 20 Slides.pdf#page=6|S6]]). %%T 8:52%%

**Step 2: update the prediction.** Add Tree 1's output to the previous prediction, scaled by a learning rate $\eta$ ([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]]):

$$\hat y_i \leftarrow \hat y_i + \eta\, \hat f^1(x_i), \qquad \eta = 0.5$$
([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]])

Here $\hat y_i$ is the current prediction for student $i$, $\eta$ the learning rate (ISLP calls it $\lambda$), and $\hat f^1(x_i)$ Tree 1's prediction (its leaf value) for $x_i$. The example uses $\eta = 0.5$ only so the steps are visible ([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]]); typical values are much smaller, roughly 0.01 to 0.1. %%T 18:57%%

- $x < 4.5$: $82 + 0.5 \times (-6) = 79$ ([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]])
- $x > 4.5$: $82 + 0.5 \times 12 = 88$ ([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]])

**Step 3: new pseudo-residuals.** Recompute $r_i = y_i - \hat y_i$. These are called pseudo-residuals because they measure how wrong the current model still is, not the errors of the original mean ([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]]). %%T 13:03%% They are $-9, -7, +1, +3, +6, +6$ for hours 1 to 6 ([[COGS 109 Lecture 20 Slides.pdf#page=8|S8]]); each is smaller in size than before.

**Step 4: fit Tree 2 to the pseudo-residuals.** Tree 2 predicts the pseudo-residuals left from Tree 1. Its best split is $x < 2.5$, with leaf values ([[COGS 109 Lecture 20 Slides.pdf#page=9|S9]]):

- $x < 2.5$: $\dfrac{-9-7}{2} = -8$ ([[COGS 109 Lecture 20 Slides.pdf#page=9|S9]])
- $x > 2.5$: $\dfrac{1+3+6+6}{4} = +4$ ([[COGS 109 Lecture 20 Slides.pdf#page=9|S9]])

Check by arithmetic: $-9 + (-7) = -16$ and $16/2 = 8$; $1+3+6+6 = 16$ and $16/4 = 4$. The model is updated again ([[COGS 109 Lecture 20 Slides.pdf#page=9|S9]]):

$$\hat f(x) = \hat f_0 + \eta\,\hat f^1(x) + \eta\,\hat f^2(x) + \cdots + \eta\,\hat f^B(x)$$
([[COGS 109 Lecture 20 Slides.pdf#page=9|S9]])

where $\hat f^b$ is the $b$-th tree and $B$ the number of trees ([[COGS 109 Lecture 20 Slides.pdf#page=12|S12]]). Then new pseudo-residuals are computed, and they shrink each time ([[COGS 109 Lecture 20 Slides.pdf#page=9|S9]]).

**The result: a sum of stumps.** A tree with a single split is a stump. %%T 14:19%% Each stump alone predicts badly, but the sum predicts well. For one hour of study ([[COGS 109 Lecture 20 Slides.pdf#page=10|S10]]):

$$\hat y(1\text{ hour}) = 82 + 0.5(-6) + 0.5(-8) = 75$$
([[COGS 109 Lecture 20 Slides.pdf#page=10|S10]])

Check: $82 - 3 - 4 = 75$. Adding many stumps with a small $\eta$ gives a smooth fit ([[COGS 109 Lecture 20 Slides.pdf#page=10|S10]]).

## The boosting algorithm

The same procedure in general form ([[COGS 109 Lecture 20 Slides.pdf#page=11|S11]]):

1. Start with $\hat f(x) = \hat f_0 = \bar y$ and residuals $r_i = y_i - \hat f_0$. ([[COGS 109 Lecture 20 Slides.pdf#page=11|S11]])
2. For $b = 1, \dots, B$: fit a small tree $\hat f^b$ ($d$ splits) to the residuals $r_i$, then update $\hat f(x) \leftarrow \hat f(x) + \eta\,\hat f^b(x)$ and $r_i \leftarrow r_i - \eta\,\hat f^b(x_i)$. ([[COGS 109 Lecture 20 Slides.pdf#page=11|S11]])
3. Predict with the sum: $\hat f(x) = \hat f_0 + \sum_{b=1}^{B} \eta\,\hat f^b(x)$. ([[COGS 109 Lecture 20 Slides.pdf#page=11|S11]])

Here $B$ is the number of trees, $d$ the number of splits per tree, $\eta$ the learning rate, $\hat f^b$ the $b$-th tree, and $x_i$, $y_i$, $r_i$ observation $i$'s predictor, outcome and residual. The three plots show the fit after 1, 10 and 100 trees: one tree is crude, ten follow the trend, and a hundred hug nearly every data point, which risks overfitting ([[COGS 109 Lecture 20 Slides.pdf#page=11|S11]]). %%T 21:08%% %%T 21:26%%

## Tuning parameters

Boosting has three hyperparameters. These are chosen by hand (tuned), not estimated like regression coefficients, and are picked by cross-validation: plot the cross-validation error against a hyperparameter and take the value with the lowest error. %%T 23:33%% %%T 25:47%% %%T 25:52%%

| Hyperparameter | Meaning | Effect |
|---|---|---|
| $B$ | number of trees | controls model complexity; unlike bagging and random forests, too large a $B$ causes overfitting ([[COGS 109 Lecture 20 Slides.pdf#page=12\|S12]]) |
| $\eta$ (also called $\lambda$ in ISLP) | learning rate | smaller values mean slower learning and less overfitting ([[COGS 109 Lecture 20 Slides.pdf#page=12\|S12]]) |
| $d$ | tree depth: number of node splits in one tree | controls how much each tree can model interactions; usually 1 to 3 ([[COGS 109 Lecture 20 Slides.pdf#page=12\|S12]]) |

([[COGS 109 Lecture 20 Slides.pdf#page=12|S12]])

The recipe for best predictive accuracy is large $B$, small $\eta$ and small $d$ ([[COGS 109 Lecture 20 Slides.pdf#page=12|S12]]). Large $\eta$ and deep trees mean each tree gets a lot of weight and grows fast, which makes overfitting likely. %%T 29:36%% %%T 29:45%%

> [!warning] Common confusion
> More trees help in bagging and random forests because averaging reduces variance. In boosting, more trees can hurt, so $B$ is something you must tune ([[COGS 109 Lecture 20 Slides.pdf#page=12|S12]]). %%T 22:04%% %%T 22:11%%

### Boosting versus random forests and bagging

- Bagging and random forests grow trees in parallel, which reduces variance.
- Boosting grows small trees sequentially, which reduces bias.
- Boosting is often the most accurate (lowest test error). In the test-error plot, boosting with $d=1$ and $d=2$ ends below the random forest with $m=\sqrt{p}$. ([[COGS 109 Lecture 20 Slides.pdf#page=13|S13]])

([[COGS 109 Lecture 20 Slides.pdf#page=13|S13]])

<!-- poll -->
> [!question] Practice: lecture poll (S14)
> Which configuration of boosting tuning parameters is most likely to overfit the data? (A) Small $B$, small $\lambda$, shallow tree depth (small $d$) (B) Large $B$, small $\lambda$, shallow tree depth (small $d$) (C) Large $B$, large $\lambda$, deep tree depth (large $d$) (D) Small $B$, large $\lambda$, deep tree depth (large $d$)

> [!note]- Answer
> **C**, given aloud by the instructor %%T 29:23%%. A large $B$ leads to overfitting, and a large learning rate and deep trees make the model grow fast; the best settings are the opposite: small learning rate and small tree depth %%T 29:36%%. This agrees with the slides ([[COGS 109 Lecture 20 Slides.pdf#page=12|S12]]). Here $\lambda$ is the learning rate %%T 28:02%%.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S15)
> In boosting, what is each new tree fit to? (A) A new bootstrap sample of the training data (B) The residuals of the current model (C) A random subset of $m$ predictors at each split (D) The original response $y$, with a smaller learning rate

> [!note]- Answer
> The poll slide marks no answer, and the instructor skipped it in class %%T 30:01%%; the answer comes from the slides alone. **B**: each new tree is fit on the residuals of the previous tree ([[COGS 109 Lecture 20 Slides.pdf#page=3|S3]]), and Tree 1 never sees $y$ ([[COGS 109 Lecture 20 Slides.pdf#page=6|S6]]). Bootstrap samples and random predictor subsets are not part of the boosting algorithm on these slides ([[COGS 109 Lecture 20 Slides.pdf#page=11|S11]]), and D is ruled out because the trees never fit $y$ itself.
<!-- /poll -->

## Modern tree methods

XGBoost and LightGBM are fast, regularized versions of gradient boosting with decision trees. The model is the same sum $\hat f(x) = \hat f_0 + \eta\,\hat f^1(x) + \cdots + \eta\,\hat f^B(x)$; what changes is how trees are fit and regularized. Plain boosting is slow on big data and overfits, so XGBoost adds regularization and LightGBM adds speed ([[COGS 109 Lecture 20 Slides.pdf#page=16|S16]]).

### From residuals to gradients

Pick a loss function $L(y, \hat y)$ that fits the problem (regression versus classification). Each new tree fits the negative gradient of the loss, the pseudo-residual ([[COGS 109 Lecture 20 Slides.pdf#page=17|S17]]):

$$r_i = -\frac{\partial L(y_i, \hat y_i)}{\partial \hat y_i}$$
([[COGS 109 Lecture 20 Slides.pdf#page=17|S17]])

Here $L$ is the loss, $y_i$ the true outcome and $\hat y_i$ the current prediction. ([[COGS 109 Lecture 20 Slides.pdf#page=17|S17]])

| Problem | Loss | Pseudo-residual |
|---|---|---|
| Regression | squared error, $L = \frac{1}{2}(y - \hat y)^2$ | $r = y - \hat y$, the residual used above ([[COGS 109 Lecture 20 Slides.pdf#page=17\|S17]]) |
| Classification | cross-entropy | $r = y - p$, where $p$ is the predicted probability ([[COGS 109 Lecture 20 Slides.pdf#page=17\|S17]]) |

([[COGS 109 Lecture 20 Slides.pdf#page=17|S17]]) The $\frac12$ in the squared-error loss is there to make the math simpler: it cancels the 2 from the derivative. %%T 33:38%%

Each tree is one small step downhill on the loss function: gradient descent, where the steps are trees ([[COGS 109 Lecture 20 Slides.pdf#page=17|S17]]). For classification the idea is the same: each tree is used to fix the errors of the previous one. %%T 22:53%%

> [!example] Worked example: your turn
> Four points with $x = 1, 2, 3, 4$ and $y = 3, 5, 9, 11$; the current prediction is $\hat y = 7$ for every point ([[COGS 109 Lecture 20 Slides.pdf#page=18|S18]]).
>
> 1. Residuals $r = y - \hat y$: $3-7 = -4$, $5-7 = -2$, $9-7 = 2$, $11-7 = 4$. %%T 34:36%%
> 2. The next tree splits at $x < 2.5$. The left leaf (points 1 and 2) has mean residual $\frac{-4-2}{2} = -3$; the right leaf (points 3 and 4) has $\frac{2+4}{2} = 3$. %%T 35:19%%
> 3. With $\eta = 0.1$: left points $7 + 0.1 \times (-3) = 6.7$; right points $7 + 0.1 \times 3 = 7.3$. %%T 36:02%%
>
> The exercise gives no answers, so these come from working the problem ([[COGS 109 Lecture 20 Slides.pdf#page=18|S18]]). The split groups 3 and 5 together and 9 and 11 together because each pair is close. %%T 37:19%%

### XGBoost: boosting plus regularization

XGBoost means eXtreme Gradient Boosting. Like ridge and lasso, it adds a penalty to the loss ([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]]):

$$\text{Obj} = \sum_{i=1}^{n} L(y_i, \hat y_i) + \sum_{b=1}^{B}\left[\gamma\, T_b + \tfrac{1}{2}\lambda \sum_{j=1}^{T_b} w_j^2 + \alpha \sum_{j=1}^{T_b} |w_j|\right]$$
([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]])

- $T_b$: number of leaves in tree $b$; $\gamma$ charges a price per leaf. ([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]])
- $w_j$: leaf $j$'s weight (the value it predicts). ([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]])
- $\lambda$: shrinks leaf weights toward 0, like ridge (the L2 penalty). ([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]])
- $\alpha$: lasso-style penalty (L1), can set leaf weights to 0. ([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]])

Not explained: $n$ and $B$ are not defined in this formula; $B$ is the number of trees as elsewhere in these notes. In XGBoost, $\lambda$ is a penalty, not the learning rate ISLP calls $\lambda$ ([[COGS 109 Lecture 20 Slides.pdf#page=19|S19]]). Overall the penalties say: do not grow too many leaves, and especially not leaves that add nothing to the prediction. %%T 39:50%% This works like pruning: it controls overfitting by removing leaves or by growing fewer of them. %%T 41:00%%

[[COGS 109 Lecture 20 Slides.pdf#page=20|S20]] shows how the penalties change a tree. With squared error, the best weight for a leaf is

$$w^* = \frac{\sum_{i \in \text{leaf}} r_i}{n_{\text{leaf}} + \lambda}$$
([[COGS 109 Lecture 20 Slides.pdf#page=20|S20]])

where $r_i$ are the residuals in the leaf, $n_{\text{leaf}}$ is the number of data points in that leaf %%T 44:06%%, and $\lambda$ is the penalty. For the left leaf of the example above (residuals $-4$ and $-2$, so $n_{\text{leaf}} = 2$) ([[COGS 109 Lecture 20 Slides.pdf#page=20|S20]]):

| $\lambda$ | $w^*$ ([[COGS 109 Lecture 20 Slides.pdf#page=20\|S20]]) |
|---|---|
| 0 | $-6/2 = -3$ ([[COGS 109 Lecture 20 Slides.pdf#page=20\|S20]]) |
| 1 | $-6/3 = -2$ ([[COGS 109 Lecture 20 Slides.pdf#page=20\|S20]]) |
| 4 | $-6/6 = -1$ ([[COGS 109 Lecture 20 Slides.pdf#page=20\|S20]]) |

- Increasing $\lambda$ shrinks the leaf's prediction toward 0. Leaves with few points shrink the most, which is wanted because their predictions are noisy. ([[COGS 109 Lecture 20 Slides.pdf#page=20|S20]])
- Increasing $\gamma$ reduces the number of leaves in a tree, because a split only happens if it significantly lowers the loss. A split that does not improve prediction is not worth a leaf. ([[COGS 109 Lecture 20 Slides.pdf#page=20|S20]])

([[COGS 109 Lecture 20 Slides.pdf#page=20|S20]])

### LightGBM: built for speed

Two ideas make LightGBM fast ([[COGS 109 Lecture 20 Slides.pdf#page=21|S21]]):

- **Histogram binning.** Instead of trying every value of each predictor (for example every possible HoursStudied), it makes bins and only tries splits at the bin edges, such as $X = 2.5$, $X = 3.5$ or $X = 4.5$. ([[COGS 109 Lecture 20 Slides.pdf#page=21|S21]])
- **Leaf-wise growth.** It splits whichever leaf lowers the loss the most, whereas level-wise growth (XGBoost) splits every node at each depth.

With the same number of leaves, leaf-wise growth reaches a lower training loss, so fewer trees are needed, which is good for big data ([[COGS 109 Lecture 20 Slides.pdf#page=21|S21]]). Binning is what makes it faster. %%T 48:13%%

### XGBoost versus LightGBM

| | XGBoost | LightGBM |
|---|---|---|
| Tree growth | level-wise (depth by depth) | leaf-wise (best leaf first) |
| Split finding | histograms (now the default) | histograms (made them popular) |
| Speed on large data | fast | fastest |
| Overfitting risk on small data | moderate | higher |
| Main complexity knob | `max_depth` | `num_leaves` |

([[COGS 109 Lecture 20 Slides.pdf#page=22|S22]])

On a small dataset like the homework's, both fit in under a second, so speed matters less ([[COGS 109 Lecture 20 Slides.pdf#page=22|S22]]). %%T 49:12%%

### Choosing a method

- Large dataset (millions of rows or many features) where speed matters: LightGBM.
- Small or medium data, worried about overfitting: XGBoost (depth-limited, level-wise trees).
- Want the most widely documented, well-tested default: XGBoost.
- Interpretability still matters: a single decision tree or a linear model.

([[COGS 109 Lecture 20 Slides.pdf#page=23|S23]]) Be ready to defend the choice: the size of your dataset should justify the method (for example, LightGBM on 100 data points is hard to defend). %%T 48:52%% %%T 49:05%%

### Early stopping

Increasing $B$ always keeps training loss falling, but validation loss bottoms out and then rises, which is overfitting. Early stopping halts after a set number of rounds with no improvement ("patience") and keeps the best number of trees (106 in the example) ([[COGS 109 Lecture 20 Slides.pdf#page=24|S24]]).

### Summary

- Boosting: small trees added sequentially, each fit to the residuals (the negative gradient of the loss); reduces bias.
- XGBoost: penalties on the number of leaves and on leaf weights, plus regularization.
- LightGBM: histogram binning plus leaf-wise growth; fastest on large data.

([[COGS 109 Lecture 20 Slides.pdf#page=25|S25]])

## Know for the exam

- [ ] Describe how boosting differs from bagging and random forests: sequential versus parallel, bias versus variance ([[COGS 109 Lecture 20 Slides.pdf#page=13|S13]]).
- [ ] Carry out boosting steps by hand: residuals, leaf values as mean residuals, the update $\hat y \leftarrow \hat y + \eta \hat f^b(x)$, new pseudo-residuals ([[COGS 109 Lecture 20 Slides.pdf#page=7|S7]], [[COGS 109 Lecture 20 Slides.pdf#page=18|S18]]).
- [ ] State what $B$, $\eta$ and $d$ do and which settings overfit ([[COGS 109 Lecture 20 Slides.pdf#page=12|S12]]).
- [ ] Say what each new tree is fit to (the negative gradient of the loss; for squared error, the residual) ([[COGS 109 Lecture 20 Slides.pdf#page=17|S17]]).
- [ ] Explain what $\lambda$ and $\gamma$ do in XGBoost and compute $w^*$ for a leaf ([[COGS 109 Lecture 20 Slides.pdf#page=20|S20]]).
- [ ] Explain histogram binning and leaf-wise growth, and compare XGBoost with LightGBM ([[COGS 109 Lecture 20 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 20 Slides.pdf#page=22|S22]]).
- [ ] Choose between LightGBM, XGBoost and a simpler model for a described dataset **(instructor emphasis)** ([[COGS 109 Lecture 20 Slides.pdf#page=23|S23]]). %%T 48:36%%
- [ ] Explain early stopping ([[COGS 109 Lecture 20 Slides.pdf#page=24|S24]]).
