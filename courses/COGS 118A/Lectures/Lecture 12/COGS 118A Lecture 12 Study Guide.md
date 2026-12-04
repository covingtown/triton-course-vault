# COGS 118A Lecture 12: Logistic Regression

## What this lecture is about

Plain classification error can look excellent for a useless classifier when the classes are unbalanced, so the first part finishes the error metrics that fix that: precision, recall (sensitivity), specificity and the F-value ([[COGS 118A Lecture 12 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 12 Slides.pdf#page=5|S5]], [[COGS 118A Lecture 12 Slides.pdf#page=11|S11]]). It then starts the logistic regression classifier. You meet the linear model, the logit $\mathbf{w}\cdot\mathbf{x}+b$ as a confidence score, and the reason the hard 0/1 loss cannot be trained while a softened loss can ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]], [[COGS 118A Lecture 12 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 12 Slides.pdf#page=19|S19]]). The probability formulas and the full training procedure belong to the next lecture, so they are not covered here.

## Midterm II logistics

Midterm II is Thursday 11/19/2026, 3:30 PM to 4:50 PM, in Center Hall Room 115 (or arrangement). It is open-book: any number of printed pages and cheat sheets. AI-assisted Q&A systems such as ChatGPT are not allowed, and laptops and smartphones are not allowed for completing the exam. The material runs up to Tuesday's (11/17/2026) lecture. A study guide and a practice exam will be provided ([[COGS 118A Lecture 12 Slides.pdf#page=2|S2]]).

The format matches the first midterm, and Midterm II builds on Midterm I material (convexity, gradient descent, training, testing and errors), so you need that material to get through it ([[COGS 118A Lecture 12 Slides.pdf#page=2|S2]]) %%T 1:15%% %%T 1:38%%. A calculator is allowed, though you will rarely need one ([[COGS 118A Lecture 12 Slides.pdf#page=2|S2]]) %%T 0:45%%.

## Why classification error is not enough

The classification error averages mistakes over all samples:

$$e=\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(y_i\neq f(\mathbf{x}_i;W))$$
([[COGS 118A Lecture 12 Slides.pdf#page=12|S12]])

Here $n$ is the number of samples, $y_i$ is the true label of sample $i$, $f(\mathbf{x}_i;W)$ is the classifier's prediction for input $\mathbf{x}_i$ with parameters $W$, and $\mathbf{1}(z)$ is 1 if $z$ is TRUE and 0 otherwise ([[COGS 118A Lecture 12 Slides.pdf#page=12|S12]], [[COGS 118A Lecture 12 Slides.pdf#page=4|S4]]). Accuracy is $1-error$ ([[COGS 118A Lecture 12 Slides.pdf#page=12|S12]]).

The trouble is that real datasets are often unbalanced ([[COGS 118A Lecture 12 Slides.pdf#page=4|S4]]). With 1,000 negative samples and 1 positive sample, a classifier that blindly labels every input negative is wrong only once, so its error looks tiny. Yet it finds none of the positives: recall is $\frac{0}{1}=0$ and precision is $\frac{0}{0}$ ([[COGS 118A Lecture 12 Slides.pdf#page=4|S4]]). The same idea in medicine: declaring everyone COVID-negative early on, when almost nobody had it, would earn a good-looking error rate while being worthless %%T 6:08%%.

Precision, recall and their relatives exist to make a learned classifier faithful rather than trivial %%T 7:12%%. Training can later weight the classes to ease this problem, but you still must understand that error alone does not tell the whole story %%T 6:37%%.

## Precision, recall, sensitivity, specificity

Read these from a confusion matrix. In these tables the rows are what the classifier said (classify +, classify -) and the columns are the truth (sick +, sick -) ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]).

$$\text{precision}=\frac{P(sick+\ and\ classify+)}{P(classify+)}\qquad \text{recall}=\frac{P(sick+\ and\ classify+)}{P(sick+)}$$
([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]])

Both use the same numerator, the samples that are sick and classified positive. They differ in the denominator:

| Measure | Question it answers | Denominator | Written as |
| --- | --- | --- | --- |
| Precision | Of those I classified positive, how many are truly sick? | the classify + row | $P(sick+\mid classify+)$ [[COGS 118A Lecture 12 Slides.pdf#page=5\|S5]] |
| Recall = sensitivity = true positive rate | Of those truly sick, how many did I catch? | the sick + column | $P(classify+\mid sick+)$ [[COGS 118A Lecture 12 Slides.pdf#page=5\|S5]] |
| Specificity = true negative rate | Of those truly healthy, how many did I call healthy? | the sick - column | $P(classify-\mid sick-)$ [[COGS 118A Lecture 12 Slides.pdf#page=5\|S5]] |

Recall and specificity are written the same way on [[COGS 118A Lecture 12 Slides.pdf#page=11|S11]]. Always check the numerator and denominator before computing anything; that care is very important %%T 24:45%%.

> [!definition]
> Sensitivity is the same quantity as recall. Specificity is not the same as precision: specificity looks at the negatives, precision looks at the classified positives ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]) %%T 13:41%% %%T 13:55%%.

Healthcare (FDA-style test approval) mostly uses sensitivity and specificity, while computer science mostly uses precision and recall %%T 4:52%% %%T 20:14%%. Even so, high sensitivity and high precision tend to go together with high specificity, so a classifier cannot cheat all of them at once %%T 15:15%%.

### Worked computation from the confusion matrix

> [!example] Worked example
> First table: 30 sick and classified +, 10 healthy but classified +, 10 sick but classified -, 50 healthy and classified -. Row totals are 40 and 60, column totals are 40 and 60, and the grand total is 100 ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]).
>
> 1. Precision: the classify + row has 40 samples, 30 of them sick, so $\frac{30}{40}=0.75$ ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]).
> 2. Recall: the sick column has 40 samples, 30 of them caught, so $\frac{30}{40}=0.75$ ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]).
> 3. Specificity: the healthy column has 60 samples, 50 of them classified -, so $\frac{50}{60}$ ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]) %%T 13:35%%.

Second table: 32 sick and classified +, 15 healthy but classified +, 8 sick but classified -, 45 healthy and classified -; row totals 47 and 53, column totals 40 and 60 ([[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]). Recall is $\frac{32}{40}=0.8$ ([[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]). The printed precision is $\frac{30}{47}=0.64$, but the 47 classified-positive samples contain 32 sick ones, so the fraction from the table's counts is $\frac{32}{47}\approx0.68$; the worked F-value below uses the printed 0.64 ([[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]) %%T 27:07%% %%T 27:16%%. Specificity is $\frac{45}{60}$ ([[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]).

Comparing the two tables, neither is simply better: the second has higher recall but lower precision ([[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]) %%T 39:18%%.

The four entries are not independent: two numbers determine the rest, so two unknowns give you all the ratios ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]) %%T 22:07%%.

### What the trivial classifiers do

Classify everyone positive. With 1,000 healthy and 1 sick sample, recall is $\frac{1}{1}=1$, since the one sick person is retrieved, and sensitivity is also 1. Precision is $\frac{1}{1001}$, because all 1,001 samples are classified positive. Specificity is 0, because none of the 1,000 healthy samples is called healthy ([[COGS 118A Lecture 12 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]) %%T 15:40%% %%T 17:03%% %%T 19:02%% %%T 23:44%%. The all-negative version gives recall $\frac{0}{1}=0$ and specificity $\frac{1000}{1000}=1$ ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]).

The same trick on the balanced 40 sick / 60 healthy table: everyone classified sick gives recall 1, precision $\frac{40}{100}=0.4$ and specificity 0 ([[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]) %%T 32:23%% %%T 33:06%% %%T 34:12%%. For balanced data the baseline is not zero but a random guess, 0.5, so a precision of 0.4 is worse than random guessing %%T 34:24%% %%T 34:35%%. A perfect classifier gets precision, recall, sensitivity and specificity all equal to 1 %%T 41:19%%.

> [!warning] Common confusion
> A classifier with a perfect recall is not necessarily good. Recall alone is satisfied by labeling everything positive. Check precision (or specificity) as well ([[COGS 118A Lecture 12 Slides.pdf#page=4|S4]]) %%T 24:18%%.

Computing these from a confusion matrix is a basic requirement, and these concepts matter beyond the course, including in interviews **(instructor emphasis)** ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]) %%T 24:51%% %%T 25:02%%.

Why does healthcare prefer sensitivity and specificity? One explanation: numbers near 0 are easy to explain to a patient (a specificity of zero is obviously bad), whereas explaining a random-guess baseline takes more words ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]) %%T 37:31%% %%T 38:06%%.

## The target example

Picture a 6 × 8 grid of possible locations containing 3 targets to hit. Precision is $P(target|hit)=\frac{\#(target,hit)}{\#(hit)}$ and recall is $P(hit|target)=\frac{\#(target,hit)}{\#(target)}$ ([[COGS 118A Lecture 12 Slides.pdf#page=9|S9]]).

| Strategy | Precision | Recall | F-value |
| --- | --- | --- | --- |
| Hit everything (all hit) | $\frac{3}{48}$ | $\frac{3}{3}$ | $\frac{0.125}{1.0625}$ [[COGS 118A Lecture 12 Slides.pdf#page=9\|S9]] |
| Hit nothing (zero hit) | $\frac{0}{0}$ | $\frac{0}{3}$ | $\frac{0}{1}$ [[COGS 118A Lecture 12 Slides.pdf#page=9\|S9]] |
| Three hits, two correct (miss one) | $\frac{2}{3}$ | $\frac{2}{3}$ | $\approx 0.667$ [[COGS 118A Lecture 12 Slides.pdf#page=9\|S9]] |

([[COGS 118A Lecture 12 Slides.pdf#page=9|S9]]). Hitting everything gives high recall and very low precision; hitting nothing gives trivial recall, and precision counted as 1 because $\frac{0}{0}$ is treated as 1 in this example, which is why its F-value is written $\frac{0}{1}$ ([[COGS 118A Lecture 12 Slides.pdf#page=9|S9]]) %%T 43:53%% %%T 44:42%%. A precision and recall that match, as in the miss-one case, are a special situation; they normally differ %%T 56:27%% %%T 56:59%%.

## The F-value

Two numbers are hard to compare when one classifier has higher precision and the other higher recall. The F-score gives a single number:

$$\text{F-value}=\frac{2\times precision\times recall}{precision+recall}$$
([[COGS 118A Lecture 12 Slides.pdf#page=11|S11]])

Precision and recall are as defined above ([[COGS 118A Lecture 12 Slides.pdf#page=11|S11]], [[COGS 118A Lecture 12 Slides.pdf#page=12|S12]]). It lies in $[0,1]$. A trivial classifier that predicts all samples as positive (or all as negative) gets an F-score of 0, and a perfect classifier with 0 error gets 1 ([[COGS 118A Lecture 12 Slides.pdf#page=12|S12]]). Strictly, the hit-everything strategy in the target example scores $\frac{0.125}{1.0625}\approx0.12$, small but not 0 ([[COGS 118A Lecture 12 Slides.pdf#page=9|S9]]); a trivial solution gets near 0 %%T 50:27%%.

> [!example] Worked example
> The 40 / 60 dummy classifier has precision 0.4 and recall 1, so F $=\frac{2\times0.4\times1}{0.4+1}=\frac{0.8}{1.4}\approx0.57$. The first table has precision and recall 0.75, so F = 0.75. For the second table, F $=\frac{2\times0.64\times0.8}{0.64+0.8}\approx0.711$. The first table therefore wins slightly, 0.75 against 0.711. (With the count-based precision $\frac{32}{47}\approx0.68$, F $\approx0.74$; the first table still wins.) ([[COGS 118A Lecture 12 Slides.pdf#page=11|S11]]) %%T 46:54%% %%T 47:17%% %%T 50:12%%.

So the F-value is a more faithful classification error metric than the direct error. The balance between precision and recall is something you "often seek", and the threshold of an already trained classifier can be tuned to favor higher precision or higher recall ([[COGS 118A Lecture 12 Slides.pdf#page=11|S11]], [[COGS 118A Lecture 12 Slides.pdf#page=12|S12]]). The catch: the F-value is usually hard to directly optimize ([[COGS 118A Lecture 12 Slides.pdf#page=11|S11]]). It is highly non-convex, so most classifiers are trained by minimizing a training loss instead, which is easier because many such losses are convex %%T 53:00%% %%T 54:25%%.

A related drawing, the precision-recall plot, puts recall (= sensitivity) on the horizontal axis and precision on the vertical axis, each up to 1; the figure gives no further explanation ([[COGS 118A Lecture 12 Slides.pdf#page=8|S8]]).

## From error metrics to logistic regression

Logistic regression is a classifier, not a kind of linear regression. Linear regression solves regression tasks; logistic regression solves classification, regressing to an underlying probability rather than to the positive/negative label. It belongs to the same family as the decision stump classifier, not to linear regression ([[COGS 118A Lecture 12 Slides.pdf#page=13|S13]]) %%T 58:29%% %%T 58:44%% %%T 59:03%%.

Its decision rule is still linear: the probability formulation is nonlinear, but the classification itself is a linear classifier, exactly the previous $\mathrm{sign}(\mathbf{w}\cdot\mathbf{x}+b)$; what changes is how the score is interpreted ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]) %%T 59:28%% %%T 59:41%%.

### The linear model

$$f(\mathbf{x};\mathbf{w},b)=\langle\mathbf{w},\mathbf{x}\rangle+b=\mathbf{w}\cdot\mathbf{x}+b=\mathbf{w}^{T}\mathbf{x}+b$$
([[COGS 118A Lecture 12 Slides.pdf#page=14|S14]])

with $\mathbf{x}\in\mathbb{R}^m$, $\mathbf{w}\in\mathbb{R}^m$ and $b\in\mathbb{R}$ ([[COGS 118A Lecture 12 Slides.pdf#page=14|S14]]). The three forms are the same function written three ways (inner product, dot product, transpose product). It is a linear function, and learning means finding the optimal $\mathbf{w}$ and $b$ to best fit the prediction ([[COGS 118A Lecture 12 Slides.pdf#page=14|S14]]).

### The linear classifier and the logit

$\mathbf{x}\in\mathbb{R}^m$ is a data sample, $\mathbf{w}\in\mathbb{R}^m$ and $b\in\mathbb{R}$ are the model parameters, and $y\in\{-1,+1\}$ is the predicted label ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]):

$$y=\begin{cases}+1 & if\ \mathbf{w}\cdot\mathbf{x}+b\geq 0\\ -1 & otherwise\end{cases}$$
([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]])

The decision boundary is where $\mathbf{x}\cdot\mathbf{w}+b=0$, with $\mathbf{w}$ drawn as an arrow pointing from the boundary toward the positive (red) side ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]). The quantity $\mathbf{w}\cdot\mathbf{x}+b$ is called the **logit**, and it measures the confidence of the prediction ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]).

The logit reads as a signed distance: for every point it tells you how far from the decision boundary it is, and on which side, positively or negatively %%T 1:00:44%% %%T 1:00:51%%. A probability is then built from this distance. Check your math against intuition: a point deep on the positive side (take a logit of 9.5 %%T 1:03:32%%) should have a probability of being positive near 1, and so a probability of being negative near 0; a point just below the boundary should be near 0.5, slightly under for positive. Any sample's two label probabilities add to 1 ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]) %%T 1:03:49%% %%T 1:06:13%% %%T 1:08:38%% %%T 1:06:41%%. The explicit probability formula is not on the covered slides.

Why bother with probabilities instead of the raw logit? A raw score such as 1.2 has no physical meaning to most people, whereas a probability such as 80% healthy does ([[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]) %%T 1:11:42%% %%T 1:12:18%% %%T 1:12:32%%. Nothing is 100% certain: every sample has some chance of being misclassified, and the farther from the boundary, the smaller that chance %%T 1:13:20%% %%T 1:14:19%%.

## Why the hard 0/1 loss is replaced

The training goal for the plain linear classifier is the 0/1 loss:

$$\mathcal{L}(\mathbf{w},b)=\sum_i \mathbf{1}(y_i\neq sign(\mathbf{w}^T\mathbf{x}_i+b))$$
([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]])

Here $y_i$ is sample $i$'s label, $\mathbf{w}^T\mathbf{x}_i+b$ its score, and $\mathbf{1}(\cdot)$ the indicator ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]]). Plotted against $y_i(\mathbf{w}^T\mathbf{x}_i+b)$, it is a flat step: 1 on the negative side and 0 on the positive side, so the gradient is zero nearly everywhere and training gets no gradient feedback ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]]). It is the most direct loss and also the hardest to minimize ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]]).

An analogy: it is like a course with no midterms or homework, only a final pass or fail: you would get no feedback to adjust how you learn. A soft measure acts like graded assignments that tell you how you are doing %%T 1:19:02%% %%T 1:20:09%% ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]]).

The main motivation is a path from hard to half-hard to soft error ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]]). Logistic regression uses the soft end:

$$\mathcal{L}(\mathbf{w},b)=\sum_{i=1}^{n}\ln\left(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}\right)$$
([[COGS 118A Lecture 12 Slides.pdf#page=19|S19]])

The symbols are as above, with $n$ the number of samples ([[COGS 118A Lecture 12 Slides.pdf#page=19|S19]]). Every data point receives a loss, so there is a gradient everywhere. The loss is based on the distance to the decision boundary for wrong classification, and it is the loss used in the logistic regression classifier ([[COGS 118A Lecture 12 Slides.pdf#page=19|S19]]). The details of minimizing it come in the next lecture %%T 1:20:44%%.

> [!warning] Common confusion
> The 0/1 loss measures what you finally care about (mistakes) but cannot guide training. The soft loss is only a stand-in that can be trained ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 12 Slides.pdf#page=19|S19]]).

## Know for the exam

- [ ] State when and where Midterm II is, that it is open-book, which devices and AI tools are banned, and that it covers material up to the 11/17 lecture ([[COGS 118A Lecture 12 Slides.pdf#page=2|S2]]).
- [ ] Explain why classification error misleads on unbalanced data, using the 1,000 negative / 1 positive example ([[COGS 118A Lecture 12 Slides.pdf#page=4|S4]]).
- [ ] Compute precision, recall (sensitivity) and specificity from a confusion matrix, checking each denominator **(instructor emphasis)** ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]], [[COGS 118A Lecture 12 Slides.pdf#page=6|S6]]) %%T 24:45%% %%T 25:02%%.
- [ ] Say how sensitivity relates to recall, and how specificity differs from precision ([[COGS 118A Lecture 12 Slides.pdf#page=5|S5]]).
- [ ] Compute the F-value and explain why it penalizes trivial classifiers, and why it is hard to optimize directly ([[COGS 118A Lecture 12 Slides.pdf#page=9|S9]], [[COGS 118A Lecture 12 Slides.pdf#page=11|S11]], [[COGS 118A Lecture 12 Slides.pdf#page=12|S12]]).
- [ ] Write the linear model and the linear classifier's decision rule, and say what the logit is ([[COGS 118A Lecture 12 Slides.pdf#page=14|S14]], [[COGS 118A Lecture 12 Slides.pdf#page=15|S15]]).
- [ ] Explain why the 0/1 loss gives no gradient feedback and how the soft loss in logistic regression fixes it ([[COGS 118A Lecture 12 Slides.pdf#page=17|S17]], [[COGS 118A Lecture 12 Slides.pdf#page=19|S19]]).
