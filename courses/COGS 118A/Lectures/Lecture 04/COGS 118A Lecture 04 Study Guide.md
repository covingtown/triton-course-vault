# COGS 118A Lecture 04: Decision Boundary and Decision Stump

## What this lecture is about

A binary linear classifier is built from a weight vector w and a bias b. Together they define a line (or hyper-plane), the decision boundary, that splits the space into a positive and a negative area ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=2|S2]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=24|S24]]). To judge how good a classifier is, you need training error and testing error, and you need to know why testing error is, in nearly all situations, no smaller than training error ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=47|S47]]). The last part introduces the decision stump, a very simple classifier you learn by exhaustive search over one feature and one threshold ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=56|S56]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=59|S59]]).

## The key classifier formulation

This is "the key formulation for COGS 118A" ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=2|S2]]), so learn it first; everything else here is about what $\mathbf{w}$ and $b$ do.

$$y = \begin{cases} +1 & \text{if } \mathbf{w}\cdot\mathbf{x}+b \geq 0 \\ -1 & \text{otherwise} \end{cases} \qquad\text{or}\qquad y = sign(\mathbf{w}\cdot\mathbf{x}+b)$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=2|S2]])

- $\mathbf{x}$ is the input vector (the observation) and $y$ is its label ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=10|S10]]).
- $\mathbf{w}$ is the model parameter vector and $b$ is a scalar bias ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=29|S29]]).
- The two forms are equivalent: $sign$ returns +1 or -1 according to the case split. $sign$ is not defined in words ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=2|S2]]).

The input data $\mathbf{x}$ and the model parameter $\mathbf{w}$ are always represented as (high dimensional) vectors made of a number of features ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=7|S7]]). Vector addition gives another vector in the same space as the two added vectors ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=3|S3]]).

## Setup: data, labels, classifier

> [!definition]
> Training data: $S = \{(\mathbf{x}_i, y_i), i = 1..n\}$ with $\mathbf{x} = (x_1, ..., x_m), x_i \in \mathcal{R}$ and $\mathbf{x} \in \mathcal{R}^m$. $\mathbf{x}_i$ is the input vector, $y_i$ its label, $n$ the number of training samples and $m$ the number of features ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=10|S10]]). Labels are $y \in \{-1,+1\}$, with $y=-1$ negative and $y=+1$ positive ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]]).

The classification example uses features such as $x_1$: color and $x_2$: weight for an animal, with $y = 1$ meaning bird ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=53|S53]]). Keep three variables straight: the input $\mathbf{x}$, the label $y$ and the model parameter $W$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=54|S54]]). Another example separates salmon from sea bass using width and lightness ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=10|S10]]).

> [!warning] Common confusion
> Sometimes people use $y \in \{0,1\}$ for class 0 being negative and class 1 being positive ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=61|S61]]). The classifier output is written as $f(\mathbf{x};W) \in \{0,1\}$ while $y \in \{-1,+1\}$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]]), and as $f(\mathbf{x};W) \in \{-1,+1\}$ elsewhere ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=43|S43]]). This difference is not commented on, so check which convention a problem uses.

## Decision boundary

> [!definition]
> The decision boundary of a binary classifier is the set of data samples that are "on the fence" between a positive and a negative decision, that is 50%-50% ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=14|S14]]). In the general notation it is $\{\mathbf{x}_i, f(\mathbf{x}_i) = 0\}$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=10|S10]]).

- It is a characteristic of the learned model, so it varies with the choice of model and how it was trained ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=14|S14]]).
- For a linear model it is a line or hyper-plane, depending on the dimension of the data ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=29|S29]]).
- A sample lying on it receives a decision that is equally positive and negative ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=34|S34]]).

Take $f(\mathbf{x}) = a \times x_1 + b \times x_2 - c$: the line $f(\mathbf{x})=0$ crosses the axes at $c/a$ and $c/b$, with $f(\mathbf{x}) > 0$ on one side and $f(\mathbf{x}) < 0$ on the other ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=11|S11]]). A boundary does not have to be a line: one example is a closed diamond shape, with $f(\mathbf{x}) > 0$ on one side and $f(\mathbf{x}) < 0$ on the other. No further explanation is given ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=12|S12]]).

### The linear boundary

$$\{\mathbf{x};\forall\mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}+b=0\}$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]]) Here $\mathbf{w}=(w_1,w_2)^T$ and $\mathbf{x}=(x_1,x_2)^T$ are 2-D vectors and $b \in \mathbb{R}$ is a scalar ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]]). The area with $\mathbf{w}^T\mathbf{x}+b>0$ is the positive area; the area with $\mathbf{w}^T\mathbf{x}+b<0$ is the negative area ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=24|S24]]).

Key facts about w and b:

1. $\mathbf{w}$ is the normal direction of the line, orthogonal to the decision boundary ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=8|S8]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=29|S29]]). Often $||\mathbf{w}||_2 = 1$, a unit vector ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=8|S8]]).
2. $\mathbf{w}$ points toward the positive samples ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=34|S34]]).
3. $\mathbf{w}$ itself is NOT the decision boundary ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=29|S29]]).
4. The bias $b$ is the translation (shift) of the decision boundary ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=29|S29]]).
5. The values of $\mathbf{w}$ and $b$ are learned during training, which is covered in future lectures ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]]).
6. Once $\mathbf{w}$ and $b$ are known, the boundary is fully decided. If only the boundary is given, $\mathbf{w}$ and $b$ are not fully decided (they can change in direction and magnitude together with $b$), but you still get a sense of what the classifier looks like ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]]).

Any point on the line through the origin satisfies $\mathbf{w}^T\mathbf{x} \equiv <\mathbf{w},\mathbf{x}> \equiv \mathbf{w}\cdot\mathbf{x} = 0$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=26|S26]]), where $\mathbf{w}^T\mathbf{x}$, $<\mathbf{w},\mathbf{x}>$ and $\mathbf{w}\cdot\mathbf{x}$ are three notations for the same inner product ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=17|S17]]).

> [!example] Worked example
> The line $x_2 = 1.2 \times x_1$ passes through the point $(1, 1.2)$. Its normal, as a unit vector, is $\mathbf{w} = (-\frac{1.2}{\sqrt{2.44}}, \frac{1}{\sqrt{2.44}})^T$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=8|S8]]).

### Why one side is positive and the other negative

Why do points below the line give a value below 0 and points above it a value above 0? It depends on the angle formed by $\mathbf{w}$ and $\mathbf{x}$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=17|S17]]):

$$\mathbf{w}^T\mathbf{x} = ||\mathbf{w}|| \cdot ||\mathbf{x}|| \cdot \cos\theta$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=17|S17]])

Here $||\mathbf{w}||$ and $||\mathbf{x}||$ are the lengths of the two vectors and $\theta$ is the angle between them ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=17|S17]]; the figure marks the angles $\theta_1$ and $\theta_2$ for two points, and the symbols are not spelled out in words).

### Distance to the decision boundary

This is "arguably the most important concept in machine learning" ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=15|S15]]): the (signed) distance of any point $\mathbf{x}$ to the decision boundary is $\mathbf{w}^T\mathbf{x}+b$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=24|S24]]). It is positive on the positive side and negative on the negative side ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=24|S24]]).

### Effect of the bias b

- When $b=0$ the boundary is $\{\mathbf{x};\forall\mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}=0\}$ and always goes through the origin ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=26|S26]]).
- When $b>0$ the boundary is moved along the opposite direction of $\mathbf{w}$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=26|S26]]).
- When $b<0$ the boundary is moved along the same direction of $\mathbf{w}$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=26|S26]]).
- "The sign of b depends on w too!" ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=31|S31]]).

Typical examples, all assuming $\mathbf{w}$ normalized with $||\mathbf{w}||_2 = \sqrt{w_1^2+w_2^2} = 1$ on S27 and S30 ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=27|S27]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=30|S30]]):

| w | b | Boundary | Positive area | Source |
| --- | --- | --- | --- | --- |
| $(0,1)^T$ | $0$ | $x_2=0$ | $x_2>0$ | [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=27\|S27]] |
| $(0,1)^T$ | $-2$ | $x_2-2=0$ | $x_2-2>0$ | [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=27\|S27]] |
| $(-1,0)^T$ | $0$ | $-x_1=0$ | $-x_1>0$ | [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=30\|S30]] |
| $(-1,0)^T$ | $2$ | $-x_1+2=0$ | $-x_1+2>0$ | [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=30\|S30]] |
| $(-1,1)^T$ | $0$ | $-x_1+x_2=0$ | $-x_1+x_2>0$ | [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=33\|S33]] |
| $(-1,1)^T$ | $-1$ | $-x_1+x_2-1=0$ | $-x_1+x_2-1>0$ | [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=33\|S33]] |

Try this poll-style question: can a drawn red line be the decision boundary of the classifier with $\mathbf{w}=(-1/\sqrt{2}, 1/\sqrt{2})^T$ and $y=+1$ if $\mathbf{w}^T\mathbf{x}>0$, $-1$ if $\mathbf{w}^T\mathbf{x}<0$? The marked answer is B, "No"; no explanation is given ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=19|S19]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=20|S20]]).

> [!definition]
> Recap: the boundary of a discriminative classifier is a set of possible samples on the border (typically 50%-50%) of the separation between the positive and negative areas ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=37|S37]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=14|S14]]). The boundary of a linear classifier is a hyper-plane; $\mathbf{w}$ is along its normal pointing to the positive samples; $b$ translates it ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=34|S34]]).

## Training error

$$e_{training} = \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f(\mathbf{x}_i;W))$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]]) $\mathbf{1}(\cdot)$ is an indicator function: it is 1 if the statement is 'True' and 0 if 'False'. Each $y_i \neq f(\mathbf{x}_i;W)$ is a mistake, a disagreement between the prediction and the ground-truth label. The sum counts the total number of mistakes and $e_{training}$ is the proportion of mistakes ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]]). $n$ is the number of training samples and $W$ the model parameter ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]]).

Ignoring overfitting for now, nearly all supervised classifiers are learned by minimizing the training error, either implicitly or explicitly; its definition varies with the type of classifier ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=42|S42]]).

If you try your best, $e_{training} \leq 0.5$. Why? If $e_{training} > 0.5$, flip every prediction by defining $f^{(reverse)}(\mathbf{x}_i;W) = -f(\mathbf{x}_i;W)$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=43|S43]]). With equal numbers of positives and negatives, the worst possible training error when trying your best is therefore 0.5 ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=52|S52]]).

## Testing error

Testing data are $S_{testing} = \{(\mathbf{x}_i,y_i), i=1..q\}$. For each $\mathbf{x}_i$ we predict $y_i$. The label $y_i$ is given to evaluate the classifier and is not given in reality ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=44|S44]]).

$$e_{testing} = \frac{1}{q}\sum_{i=1}^{q}\mathbf{1}(y_i \neq f(\mathbf{x}_i;W))$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=45|S45]]) $q$ is the number of testing samples ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=44|S44]]).

### Training error versus testing error

- Both are between 0 and 1. In nearly all situations for any classifier, testing error is no smaller than training error. The difference is called generalization error ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=47|S47]]).
- Why: we always predict history better than the future. The future is unknown, whereas training has full access to the history ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=48|S48]]).

$$e_{testing} = e_{training} + generalization(f)$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=49|S49]]) $generalization(f)$ is the generalization term for classifier $f$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=49|S49]]).

### Two extreme cases with $e_{testing}=0.5$

| | Case 1 ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=49\|S49]]): $0.5 + 0.0$ | Case 2 ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=49\|S49]]): $0.0 + 0.5$ |
| --- | --- | --- |
| What happens | Completely random guess even after training; nothing learned, error 0.5 ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=50\|S50]]) | Perfect classification of training data by memorizing the labels of every training sample ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=50\|S50]]) |
| Generalization | A random guess is highly generalizable and incurs no generalization error ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=50\|S50]]) | Memorizing is highly non-generalizable and incurs the largest generalization error, since no identical training sample appears in testing ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=50\|S50]]) |

Both are extreme cases that lead to trivial models to avoid. Nearly all practical ML algorithms seek a compromise: a model that does well after training and generalizes reasonably well in testing ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=51|S51]]).

> [!warning] Common confusion
> Low training error does not mean low testing error. Perfect training classification by memorization is one of the extreme cases to avoid ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=47|S47]]).

## Comparing algorithms

Caruana and Niculescu-Mizil (ICML 2006) ranked models by overall mean performance across problems and metrics, based on bootstrap analysis. The models include BST-DT, RF, BAG-DT, SVM, ANN, KNN, BST-STMP, DT, LOGREG and NB. Treat the ranking as "informative, but by no means final" ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=55|S55]]).

## Decision stump

Now for "a simpler classifier that is learned using exhaustive search" ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=56|S56]]).

> [!definition]
> A decision stump is one of the simplest classifiers. It looks at ONE feature only and finds the "best" threshold to make a decision ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=59|S59]]).

$$f(\mathbf{x},j,Th) = \begin{cases} +1 & \text{if } \mathbf{x}(j) \geq Th \\ -1 & \text{otherwise} \end{cases}$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=61|S61]]) $\mathbf{x}(j)$ is the $j$-th feature of the sample, $Th$ the threshold, $m$ the number of features ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=61|S61]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=63|S63]]). In 2-D, a threshold on $x_1$ is a vertical line and a threshold on $x_2$ is a horizontal one ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=58|S58]]).

The optimal stump minimizes the training error:

$$(j^*,Th^*) = \arg\min_{j,Th} e_{training}(j,Th) = \arg\min_{j,Th}\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f(\mathbf{x}_i,j,Th))$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=62|S62]]) $j^*$ and $Th^*$ are the chosen feature index and threshold.

### Training procedure (exhaustive search)

1. For $j = 1$ to $m$ (every feature) ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=63|S63]]).
2. For $Th = min\_val\_j$ to $max\_val\_j$ (every threshold from that feature's minimum to maximum value) ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=63|S63]]).
3. Compute $e_{training}(j,Th) = \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f(\mathbf{x}_i,j,Th))$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=63|S63]]).
4. Report the $(j^*,Th^*)$ with the lowest $e_{training}(j,Th)$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=63|S63]]).

### Both directions

The inequality can point either way. So define $f_{\geq}$ (+1 if $\mathbf{x}(j) \geq Th$) and $f_{\leq}$ (+1 if $\mathbf{x}(j) \leq Th$); the labels on the two sides of the threshold can be $y=-1$ or $y=1$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=67|S67]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=68|S68]]). The final training step then takes the smaller of the two errors:

$$e_{training}(j,Th) = min\left(\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f_{\geq}(\mathbf{x}_i,j,Th)),\ \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i \neq f_{\leq}(\mathbf{x}_i,j,Th))\right)$$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=70|S70]])

### Properties

- Simple, efficiently learned and implemented ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=59|S59]]).
- Extremely low model complexity once trained: feature ID plus the threshold ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=59|S59]]).
- After training only one feature is needed for testing; computational complexity is also very low since only one comparison is needed ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=71|S71]]).
- It can be a basic component of other classifiers, e.g. decision tree and boosting ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=59|S59]]); the recap names AdaBoost (weak classifiers) and KD-tree (each tree node) ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=71|S71]]).

## Know for the exam

- [ ] Write the classifier $y = sign(\mathbf{w}\cdot\mathbf{x}+b)$ and say what $\mathbf{w}$, $\mathbf{x}$ and $b$ are; it is the key formulation of the course ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=2|S2]]) **(instructor emphasis, slide wording)**
- [ ] Define the decision boundary as the set of samples that are 50%-50% positive and negative ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=14|S14]])
- [ ] State that $\mathbf{w}$ is the normal to the boundary, points to the positive side, and is NOT the boundary itself ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=29|S29]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=34|S34]])
- [ ] Say what the bias $b$ does and how its sign moves the boundary relative to $\mathbf{w}$ ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=26|S26]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=31|S31]])
- [ ] Given $\mathbf{w}$ and $b$, write the boundary equation and the positive and negative areas, as in the typical examples ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=27|S27]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=30|S30]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=33|S33]])
- [ ] Use $\mathbf{w}^T\mathbf{x}+b$ as the signed distance of a point to the boundary, as given for the linear boundary ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=22|S22]])
- [ ] Compute training error and testing error from the indicator-function formulas ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=39|S39]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=45|S45]])
- [ ] Explain why testing error is no smaller than training error, and what generalization error is ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=47|S47]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=48|S48]])
- [ ] Explain the two extreme cases with testing error 0.5 and why practical algorithms seek a compromise ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=50|S50]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=51|S51]])
- [ ] Explain why $e_{training} \leq 0.5$ if we try our best ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=43|S43]])
- [ ] Write the decision stump classifier, the $\arg\min$ training objective, and the exhaustive-search pseudo-code, including both inequality directions ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=62|S62]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=63|S63]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=70|S70]])
- [ ] List the properties of a decision stump and where it is used ([[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=59|S59]], [[COGS118A_2026_Lecture_04_DecisionBoundary_DecisionStump.pdf#page=71|S71]])
