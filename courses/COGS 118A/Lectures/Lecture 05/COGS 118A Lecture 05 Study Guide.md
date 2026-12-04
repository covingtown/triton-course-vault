# COGS 118A Lecture 05: Training-Testing and Decision Stump

## What this lecture is about

A linear classifier splits the space into a positive side and a negative side, and the line (or hyper-plane) between them is its decision boundary; the sign of $\mathbf{w}^T\mathbf{x}+b$ tells you which side a point is on ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=7|S7]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]]). Once you can classify points, you need a way to score the classifier: training error and testing error are the fraction of mistakes on each data set, and testing error is, in nearly all situations, no smaller than training error ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=23|S23]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=25|S25]]). The decision stump is the simplest classifier you can train: it uses one feature and one threshold, and finds them by exhaustive search ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=37|S37]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]).

## Decision boundary

> [!definition]
> The decision boundary of a binary classifier is the set of data samples that are "on the fence" between a positive and a negative decision, that is, 50%-50% ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=7|S7]]). For a linear model it is a line or hyper-plane, depending on the dimension of the data ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=7|S7]]).

For a linear classifier the boundary is the set of all points where $\mathbf{w}^T\mathbf{x}+b$ equals zero ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=4|S4]]):

$$\{\mathbf{x};\forall \mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}+b=0\}$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=4|S4]])

- $\mathbf{x}$ is a data point, $\mathbf{w}=\begin{pmatrix}w_1\\w_2\end{pmatrix}$ is the model parameter vector, and $b$ is a real-valued scalar ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=2|S2]]).
- $\mathbf{w}$ points along the normal direction, orthogonal to the boundary, and $b$ is the translation (shift) of the boundary ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=7|S7]]). So $\mathbf{w}$ sets the tilt of the boundary and $b$ slides it.

> [!warning] Common confusion
> $\mathbf{w}$ itself is NOT the decision boundary ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=7|S7]]). It is the direction perpendicular to the boundary, pointing toward the positive samples ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=12|S12]]).

### The role of the bias $b$

Start with no shift and then see what changing the shift does ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=4|S4]]).

- When $b=0$, the boundary is $\{\mathbf{x};\forall \mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}=0\}$ and always goes through the origin ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=4|S4]]).
- When $b>0$, the boundary is moved along the opposite direction of $\mathbf{w}$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=4|S4]]).
- When $b<0$, the boundary is moved along the same direction as $\mathbf{w}$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=4|S4]]).
- Do not memorize a fixed direction for positive or negative $b$: its sign depends on $\mathbf{w}$ too ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=9|S9]]).

### Worked examples

Each example normalizes $\mathbf{w}$, so $||\mathbf{w}||_2=\sqrt{w_1^2+w_2^2}=1$, with $\mathbf{x}=\begin{pmatrix}x_1\\x_2\end{pmatrix}$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=5|S5]]). For each pair, plug $\mathbf{w}$ and $b$ into $\mathbf{w}^T\mathbf{x}+b$ to get the boundary, and the positive area is where the same expression is greater than 0.

| Vector | Bias | Boundary | Positive area | Slide |
| --- | --- | --- | --- | --- |
| $\begin{pmatrix}0\\1\end{pmatrix}$ | $0$ | $x_2=0$ | $x_2>0$ | [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=5\|S5]] |
| $\begin{pmatrix}0\\1\end{pmatrix}$ | $-2$ | $x_2-2=0$ | $x_2-2>0$ | [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=5\|S5]] |
| $\begin{pmatrix}-1\\0\end{pmatrix}$ | $0$ | $-x_1=0$ | $-x_1>0$ | [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=8\|S8]] |
| $\begin{pmatrix}-1\\0\end{pmatrix}$ | $2$ | $-x_1+2=0$ | $-x_1+2>0$ | [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=8\|S8]] |
| $\begin{pmatrix}-1\\1\end{pmatrix}$ | $0$ | $-x_1+x_2=0$ | $-x_1+x_2>0$ | [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=11\|S11]] |
| $\begin{pmatrix}-1\\1\end{pmatrix}$ | $-1$ | $-x_1+x_2-1=0$ | $-x_1+x_2-1>0$ | [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=11\|S11]] |

The last pair uses $\mathbf{w}=\begin{pmatrix}-1\\1\end{pmatrix}$, and the normalization assumption is not restated for it and not commented on ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=11|S11]]).

These examples show why the sign of $b$ depends on $\mathbf{w}$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=9|S9]]). With $\mathbf{w}=\begin{pmatrix}0\\1\end{pmatrix}$ the boundary moves up with $b=-2$, and with $\mathbf{w}=\begin{pmatrix}-1\\0\end{pmatrix}$ it moves to positive $x_1$ with $b=2$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=9|S9]]).

### Take-home message

- A point on the decision boundary gets a classification decision that is equally positive and negative ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=12|S12]]).
- The boundary of a linear classifier is a hyper-plane ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=12|S12]]).
- $\mathbf{w}$ is along the normal direction of the boundary, pointing to the positive samples, and $b$ shifts the boundary ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=12|S12]]).

## Distance to the decision boundary

This is "arguably the most important concept in machine learning" ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]]). For $\mathbf{w}\in\mathbb{R}^n$, $b\in\mathbb{R}$ and $\mathbf{x}\in\mathbb{R}^n$, the signed distance of a point $\mathbf{x}$ to the hyper-plane is ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]]):

$$\mathbf{w}^T\mathbf{x}+b\equiv\langle \mathbf{w},\mathbf{x}\rangle+b\equiv\mathbf{w}\cdot\mathbf{x}+b$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]])

- The three forms are notations for the same quantity, so expect to see any of them ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]]).
- $\mathbf{w}^T\mathbf{x}+b>0$ means the point is above the hyper-plane, and $\mathbf{w}^T\mathbf{x}+b<0$ means below ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]]).

This signed distance is what turns the boundary into a classifier ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=15|S15]]):

$$y=f(\mathbf{x};\mathbf{w},b)=\begin{cases}+1 & if\ \mathbf{w}^T\mathbf{x}+b\geq 0\\ -1 & otherwise\end{cases}\qquad\text{same as}\qquad y=sign(\mathbf{w}\cdot\mathbf{x}+b)$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=15|S15]])

- $y$ is the predicted label, $f$ the classifier, $\mathbf{w}$ the parameter vector, $b$ the scalar bias ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=15|S15]]).
- $sign$ is not defined explicitly ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=15|S15]]).
- The positive area is where $\mathbf{w}^T\mathbf{x}+b>0$ and the negative area is where $\mathbf{w}^T\mathbf{x}+b<0$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=15|S15]]).

## Training error

Training error measures how often the classifier is wrong on the data it learned from. The setup is a training set of $n$ labeled samples, with $\mathbf{x}\in\mathbb{R}^m$ and $y\in\{-1,+1\}$, where $y=-1$ is negative and $y=+1$ is positive ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]]). The running example is a classifier for salmon versus sea bass, built from preprocessing, feature extraction and classification ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=16|S16]]).

$$e_{training}=\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i\neq f(\mathbf{x}_i;W))$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]])

- $n$ is the number of training samples, $y_i$ the ground-truth label of sample $i$, $f(\mathbf{x}_i;W)$ the classifier's prediction, and $W$ the model parameter to be learned ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]]).
- $\mathbf{1}(\cdot)$ is the indicator function: 1 if the statement is "True" and 0 if "False" ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]]).
- Each $y_i\neq f(\mathbf{x}_i;W)$ is a mistake, a disagreement between prediction and ground-truth label ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]]).
- The sum counts the total number of mistakes, and $e_{training}$ is the portion of mistakes ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]]).

Gap: S17 and S18 write the classifier output as $f(\mathbf{x};W)\in\{0,1\}$ while the labels are $y\in\{-1,+1\}$; later slides write $f(\mathbf{x};W)\in\{-1,+1\}$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=21|S21]]). The difference is not commented on. S39 notes that some people use $y\in\{0,1\}$, with class 0 negative and class 1 positive ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=39|S39]]).

Ignoring overfitting for now, nearly all supervised classifiers are learned by minimizing the training error, either implicitly or explicitly ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=20|S20]]). The exact definition of training error varies with the type of classifier, and the formula above is the typical one ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=20|S20]]).

### Why training error is at most 0.5 if we try our best

If $e_{training}>0.5$, you can fix the classifier by defining $f^{(reverse)}(\mathbf{x}_i;W)=-f(\mathbf{x}_i;W)$, which flips every prediction ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=21|S21]]). Reversing gets right exactly what the original got wrong, so a classifier that is trying its best never stays above 0.5 ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=21|S21]]). A follow-up question asks for the worst possible training error with equal numbers of positives and negatives, with five options from 0 to 1.0; the answer marked is C, 0.5 ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=30|S30]]).

## Testing error

Testing asks the question that matters in practice: how does the trained classifier do on samples it has not seen? Train $f(\mathbf{x};W)$ on the training set, then evaluate on a testing set $S_{testing}=\{(\mathbf{x}_i,y_i),i=1..q\}$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=22|S22]]). For each $\mathbf{x}_i$ the classifier predicts $y_i$; the label $y_i$ is given only to evaluate the classifier and is not given in reality ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=22|S22]]).

$$e_{testing}=\frac{1}{q}\sum_{i=1}^{q}\mathbf{1}(y_i\neq f(\mathbf{x}_i;W))$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=23|S23]])

- $q$ is the number of testing samples; the other symbols are as in training error ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=23|S23]]).
- It is the portion of mistakes in testing after training ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=23|S23]]).

### Training versus testing error

- Both errors are between 0 and 1 ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=25|S25]]).
- In nearly all situations, for any classifier, testing error is no smaller than training error; the difference is the generalization error ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=25|S25]]).
- The reason: we always predict history better than the future. The future is unknown, whereas training has full access to the history ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=26|S26]]).
- Written as a decomposition, $e_{testing}=e_{training}+generalization(f)$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=27|S27]]).

### Two extreme cases with the same testing error 0.5

Suppose there are equal numbers of positives and negatives. Two very different models can both reach $e_{testing}=0.5$, split as $0.5+0.0$ and $0.0+0.5$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=27|S27]]).

| ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=27\|S27]]) | Case 1: $0.5+0.0$ | Case 2: $0.0+0.5$ |
| --- | --- | --- |
| What happens | Completely random guess even after training; nothing learned, error of 0.5 | Perfect classification of the training data by memorizing the labels of every training sample |
| Generalization | Highly generalizable, no generalization error | Highly non-generalizable, the largest generalization error, since no identical training sample will appear in testing |
| Verdict | A trivial ML model | A trivial ML model |

Source for the table: [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=28|S28]].

Both extremes are trivial models to avoid. The goal is a model that does well after training and generalizes reasonably well in testing, and nearly all practical ML algorithms seek a compromise ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=29|S29]]).

## Summary of the classification problem

Three key variables: the input $\mathbf{x}=(x_1,x_2,...)$, the label $y\in\{-1,+1\}$, and the model parameter $W$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=32|S32]]). In the example, an animal is described by features such as color and weight, with $y=1$ for bird; the pairs $(\mathbf{x}_i,y_i)$ form $S_{training}$, and then $f(\mathbf{x};W)$ is trained ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=31|S31]]).

## Empirical comparison of algorithms

A table from Caruana and Niculesu-Mizil (ICML 2006) gives the overall rank of ten algorithms by mean performance across problems and metrics, based on bootstrap analysis ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=33|S33]]). Treat it as informative, but by no means final ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=33|S33]]). Not explained in lecture beyond that.

## Decision stump

Training a general classifier is hard, so a simpler classifier comes next, one that is that is learned using exhaustive search ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=34|S34]]).

> [!definition]
> A decision stump looks at ONE feature only and finds the "best" threshold to make its decision ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=37|S37]]).

Why it is worth learning ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=37|S37]]):

- It is one of the simplest classifiers and can be learned and implemented efficiently.
- Once trained, model complexity is extremely low: the feature ID plus the threshold.
- It can be used as a basic component of other classifiers, for example decision trees and boosting.

Testing needs only one operation (a comparison), and stumps are used as weak classifiers in AdaBoost and for each tree node in a KD-tree ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=49|S49]]).

### The classifier

$$f(\mathbf{x},j,Th)=\begin{cases}+1 & if\ \mathbf{x}(j)\geq Th\\ -1 & otherwise\end{cases}$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=40|S40]])

- $\mathbf{x}=(x_1,...,x_m)\in\mathbb{R}^m$ is the input, $y\in\{-1,+1\}$ the label, $j$ the index of the chosen feature, so $\mathbf{x}(j)$ is that feature's value, and $Th$ the threshold ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=39|S39]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=40|S40]]).
- In the 2-D picture ($\mathbf{x}\in\mathbb{R}^2$), the threshold is a vertical line on $x_1$ or a horizontal line on $x_2$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=36|S36]]).

### Training: pick the best feature and threshold

The optimal stump is the feature and threshold with the smallest training error ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=40|S40]]):

$$(j^*,Th^*)=\arg\min_{j,Th}e_{training}(j,Th)=\arg\min_{j,Th}\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i\neq f(\mathbf{x}_i,j,Th))$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=40|S40]])

- $(j^*,Th^*)$ is the best feature index and threshold; $\arg\min$ returns the arguments that give the smallest training error ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=40|S40]]).

Because there are only two quantities to choose, you can simply try them all ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=37|S37]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]):

1. For each feature $j$ from 1 to $m$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]):
2. For each threshold $Th$ from $min\_val\_j$ to $max\_val\_j$, compute $e_{training}(j,Th)$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]).
3. Report the $(j^*,Th^*)$ with the lowest $e_{training}(j,Th)$ ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]).

Gap: how finely $Th$ is stepped between $min\_val\_j$ and $max\_val\_j$ is not stated ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]).

### Direction of the inequality

The positive class does not always sit above the threshold: two datasets have the positive class on opposite sides ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=45|S45]]). So there are two versions, $f_{\geq}$ (+1 if $\mathbf{x}(j)\geq Th$) and $f_{\leq}$ (+1 if $\mathbf{x}(j)\leq Th$), each otherwise $-1$, so either side of the threshold can be the positive class ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=46|S46]]). The final training rule takes the smaller of the two errors ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=48|S48]]):

$$e_{training}(j,Th)=\min\left(\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i\neq f_{\geq}(\mathbf{x}_i,j,Th)),\ \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i\neq f_{\leq}(\mathbf{x}_i,j,Th))\right)$$
([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=48|S48]])

- The symbols are as above; $\min$ picks whichever inequality direction makes fewer mistakes ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=48|S48]]).

### Recap of the stump

A stump finds the best feature at the best threshold to separate the two classes; after training, prediction needs only one feature of the input ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=49|S49]]). Model and computational complexity are both very low, so even though its classification power is restricted, it is still practically useful ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=49|S49]]).

## Know for the exam

- [ ] Define the decision boundary as the set where $\mathbf{w}^T\mathbf{x}+b=0$, and say what $\mathbf{w}$ and $b$ each do ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=7|S7]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=12|S12]]).
- [ ] Given $\mathbf{w}$ and $b$, write the boundary and name the positive and negative areas ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=5|S5]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=8|S8]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=11|S11]]).
- [ ] Use the sign of $\mathbf{w}^T\mathbf{x}+b$ to say which side of the boundary a point is on ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=13|S13]]).
- [ ] Write and explain $e_{training}$ and $e_{testing}$ with the indicator function ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=17|S17]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=23|S23]]).
- [ ] Explain why training error is at most 0.5 when we try our best (flip the classifier) ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=21|S21]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=30|S30]]).
- [ ] Explain why testing error is no smaller than training error, and define generalization error ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=25|S25]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=26|S26]]).
- [ ] Describe the two extreme cases that both give testing error 0.5 ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=28|S28]]).
- [ ] Write the decision stump $f(\mathbf{x},j,Th)$ and its training procedure, and say what is stored after training ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=37|S37]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=41|S41]]).
- [ ] Explain why both $f_{\geq}$ and $f_{\leq}$ are tried ([[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=45|S45]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=46|S46]], [[COGS118A_2026_Lecture_05_TrainTest_DecisionStump.pdf#page=48|S48]]).
