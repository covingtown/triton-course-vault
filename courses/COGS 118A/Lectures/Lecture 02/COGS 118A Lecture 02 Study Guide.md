# COGS 118A Lecture 02: Basics

## What this lecture is about

Here you build the vocabulary and notation you will use for the rest of the course. Data samples are vectors, labels are +1 or -1, and a linear classifier is a vector $\mathbf{w}$ plus a scalar $b$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]). You review sets and vectors, separate supervised learning (regression, classification) from unsupervised learning (clustering), and see how categorical features become numbers through one-hot encoding and embeddings ([[COGS118A_2026_Lecture_02_Basics.pdf#page=28|S28]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=44|S44]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=48|S48]]). The second half is about the decision boundary and the signed distance of a point to it ([[COGS118A_2026_Lecture_02_Basics.pdf#page=64|S64]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=82|S82]]). The expression $\mathbf{w}\cdot\mathbf{x}+b$ is the central equation of the course: once you understand it, much of what follows gets easier %%T¶19%% %%T¶89%%.

## Where the course sits

Modern A.I. sits where many fields meet: computer science, mathematics and statistics, cognitive science, neuroscience, and others ([[COGS118A_2026_Lecture_02_Basics.pdf#page=3|S3]]). Classification methods have a timeline that runs from neural networks and kernel SVMs, through boosting and random forests, to linear SVMs, deep learning and large foundation models ([[COGS118A_2026_Lecture_02_Basics.pdf#page=4|S4]]).

That history is a spiral %%T¶120%% %%T¶124%%. Early methods used small data and hand-designed features. Later methods learn features and structure automatically from large data, which took about 40 years %%T¶128%%. Even with deep and foundation models, the linear part is still there at the top %%T¶121%%.

Five things have driven modern machine learning ([[COGS118A_2026_Lecture_02_Basics.pdf#page=6|S6]]):

1. Representation: a better understanding of the statistics of the data and methods.
2. Evaluation: aim at your target directly.
3. Optimization: given a representation and an evaluation, choose a mathematical or statistical strategy to reach the goal ([[COGS118A_2026_Lecture_02_Basics.pdf#page=6|S6]]).
4. Data: enough of it for learning and justification.
5. Computing power: both capacity and computation.

These are the five major drivers %%T¶151%%. For optimization, the class will mostly use gradient descent %%T¶148%%.

## Sets

> [!definition]
> A set is a collection of distinct elements ([[COGS118A_2026_Lecture_02_Basics.pdf#page=7|S7]]).

Order in a set does not matter, but which elements are present does: $\{\text{white, red, blue, green}\} = \{\text{red, white, green, blue}\}$, yet adding black makes a different set ([[COGS118A_2026_Lecture_02_Basics.pdf#page=7|S7]]). Think of a bag: you can shuffle what is in it, but adding or removing an element changes it %%T¶155%% %%T¶159%%.

Three set operations matter here ([[COGS118A_2026_Lecture_02_Basics.pdf#page=8|S8]]):

| Operation | Notation | Example |
|---|---|---|
| Size (number of elements) | $\lvert S\rvert$ | $\lvert\{\text{white, red, blue, green}\}\rvert = 4$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=8\|S8]]) |
| Intersection | $S_1 \cap S_2$ | $\{\text{white, red, blue, green}\} \cap \{\text{black, red, blue}\} = \{\text{red, blue}\}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=8\|S8]]) |
| Union | $S_1 \cup S_2$ | $\{\text{white, red, blue, green}\} \cup \{\text{black, red, blue}\} = \{\text{white, black, red, blue, green}\}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=8\|S8]]) |

Further operations (complements, Cartesian product) come from a Wikipedia page and are not needed explicitly in the class, but a basic understanding is important ([[COGS118A_2026_Lecture_02_Basics.pdf#page=9|S9]]).

Each operation has a data meaning. Size is how big your dataset is. Intersection is the overlap between data collected on two occasions. Union is the combined dataset %%T¶177%% %%T¶180%% %%T¶181%%.

## Vectors and notation

> [!definition]
> A vector is a sequence of elements, and for vectors the order DOES matter ([[COGS118A_2026_Lecture_02_Basics.pdf#page=10|S10]]).

| | Set | Vector |
|---|---|---|
| What it is | a collection of distinct elements ([[COGS118A_2026_Lecture_02_Basics.pdf#page=7\|S7]]) | a sequence of elements ([[COGS118A_2026_Lecture_02_Basics.pdf#page=10\|S10]]) |
| Does order matter? | no ([[COGS118A_2026_Lecture_02_Basics.pdf#page=7\|S7]]) | yes ([[COGS118A_2026_Lecture_02_Basics.pdf#page=10\|S10]]) |
| Written as | $\{\ldots\}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=7\|S7]]) | (white, red, blue, green), or in Python a list ([[COGS118A_2026_Lecture_02_Basics.pdf#page=10\|S10]]) |

Vectors are probably the most important concept in the class ([[COGS118A_2026_Lecture_02_Basics.pdf#page=10|S10]]). Vector representation underlies essentially everything in modern AI representation and hypotheses **(instructor emphasis)** %%T¶183%% %%T¶189%%.

### Notation for the three key variables

**Input.** Lowercase $x$ is a single feature value (a scalar). The $i$th sample is a bold vector ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]]):

$$\mathbf{x}_i = (x_{i1}, ..., x_{im}) \in \mathbb{R}^m$$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]])

Here $\mathbf{x}_i$ is the $i$th input sample, $x_{i1}, \dots, x_{im}$ are its feature values, and $m$ is the number of elements; it is a row vector of $m$ elements ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]]).

The whole dataset is a set, so the order of samples usually does not matter ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]]):

$$S = \{\mathbf{x}_i, i = 1..n\}$$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]])

$S$ is the dataset, $n$ is the number of samples, and $i$ runs from 1 to $n$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]]). For training, it makes no difference whether a sample sits first or hundredth in the set %%T¶200%% %%T¶201%%.

**Output.** Lowercase $y$ is a binary classification label. $y=-1$ (or sometimes $y=0$) is the negative class and $y=+1$ is the positive class. Given $\mathbf{x}_i$, the goal is to predict whether $y_i$ is $-1$ or $+1$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=14|S14]]). The values $-1$ and $+1$ are mathematically more convenient than $0$ and $1$ %%T¶217%%.

**Model parameters.** The model is $\mathbf{w}=(w_1,\ldots,w_m)\in\mathbb{R}^m$, in the same dimension as the input, and the bias is a scalar $b\in\mathbb{R}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]). The classifier is:

$$y = \begin{cases} +1 & \text{if } \mathbf{w}\cdot\mathbf{x}+b \ge 0 \\ -1 & \text{otherwise} \end{cases}$$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]])

Here $\cdot$ is the dot product of two vectors ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]). The same rule is written $y = sign(\mathbf{w}\cdot\mathbf{x}+b)$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=2|S2]]). Two alternative notations are also used: $<\mathbf{w},\mathbf{x}>+b$, and $\mathbf{w}\mathbf{x}^T+b$ for row vectors or $\mathbf{w}^T\mathbf{x}+b$ for column vectors ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]). Capital $W$ also appears for the model parameter, as in $f(\mathbf{x};W)$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=39|S39]]).

### What w·x + b means

Keep two facts straight: $\mathbf{w}$ lives in the same (usually high-dimensional) space as $\mathbf{x}$, and $b$ is a scalar ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]) **(instructor emphasis)** %%T¶17%% %%T¶18%% %%T¶19%%. The dot product can be read three ways: as a dot-product operation, as a projection from $\mathbf{w}$ onto $\mathbf{x}$, or as alignment %%T¶84%%. Alignment can be positive or negative, and it tells you how much the data point lines up with $\mathbf{w}$ %%T¶140%%.

Dimensions have grown from small to ten thousand or even a million, and the basic operations stay the same while some properties change %%T¶21%% %%T¶23%%. For next-token prediction in language models, every candidate word is a vector: the model takes dot products between its hypothesis vector and each candidate and picks the best fit %%T¶28%% %%T¶31%%. Here everything is simplified to two classes; with many classes you pick the largest %%T¶65%% %%T¶334%%.

## The classification problem in one picture

Seven points $\mathbf{x}_1$ to $\mathbf{x}_7$ sit on either side of a decision boundary $\mathbf{x}\cdot\mathbf{w}+b=0$, with the vector $\mathbf{w}$ and the classifier $f(\mathbf{x};\mathbf{w},b)$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=5|S5]]). The bird example makes this concrete. Each animal becomes $\mathbf{x}=(x_1,x_2,\ldots)$ with $x_1$ the color and $x_2$ the weight. The label is $y=1$ for bird and $y=-1$ for non-bird ([[COGS118A_2026_Lecture_02_Basics.pdf#page=17|S17]]). The training set is a list of pairs $\{(\mathbf{x}_1,y_1),\ldots,(\mathbf{x}_5,y_5)\}$, the classifier is $\mathbf{w}\cdot\mathbf{x}+b$, and $\mathbf{w}, b$ are the model parameters ([[COGS118A_2026_Lecture_02_Basics.pdf#page=17|S17]]).

University admission gives the same picture. An applicant's profile (grades, activities, awards) becomes a high-dimensional vector $\mathbf{x}$, and the label is accept (+1) or reject (-1) ([[COGS118A_2026_Lecture_02_Basics.pdf#page=14|S14]]); the classifier is written with $\mathbf{w}$ and $b$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]) %%T¶226%% %%T¶227%% %%T¶383%%. Here $\mathbf{w}$ acts like the office's preference, and past decisions form the training set %%T¶229%% %%T¶253%%. In this class the features are taken as given, and only $\mathbf{w}$ and $b$ are learned %%T¶248%% %%T¶251%%. Copying history exactly is not the goal, because old standards can be obsolete or unfair %%T¶257%%.

To do well in machine learning you need Intuition + Math/Stat + Implementation/Coding ([[COGS118A_2026_Lecture_02_Basics.pdf#page=18|S18]]). The weight of coding has dropped while intuition has grown more important %%T¶392%% %%T¶395%%.

## Training and testing (supervised)

The running example predicts blood pressure from age, sex, weight (lb) and height (cm). Each sample is $\mathbf{x}_i=(x_{i1},\ldots,x_{im})$ and each label is $y_i\in\mathbb{R}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=19|S19]]).

**Training.** The training set is $S_{training}=\{(\mathbf{x}_i,y_i), i=1..n\}$, so every sample comes with its label $y_i$, "the solution" ([[COGS118A_2026_Lecture_02_Basics.pdf#page=19|S19]]). The three training rows have blood pressures $y_1=131$, $y_2=150$ and $y_3=105$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=19|S19]]).

1. You start with a list of data samples ([[COGS118A_2026_Lecture_02_Basics.pdf#page=20|S20]]).
2. Each sample has a label, $-1$ or $+1$ in binary classification, often drawn by hand and sometimes automatically ([[COGS118A_2026_Lecture_02_Basics.pdf#page=20|S20]]).
3. The training data give you a model for future prediction ([[COGS118A_2026_Lecture_02_Basics.pdf#page=20|S20]]).
4. In modern machine learning this process is guided by principled mathematical formulations and algorithms ([[COGS118A_2026_Lecture_02_Basics.pdf#page=20|S20]]).

Because labels are often manual, labeled data is expensive to produce %%T¶402%%.

**Testing.** The test set is $S_{testing}=\{(\mathbf{x}_i), i=1..u\}$, and the question is what $y_i$ is ([[COGS118A_2026_Lecture_02_Basics.pdf#page=21|S21]]). $u$ is not defined; from the index range it is the number of test samples. The two test rows leave $y_1$ and $y_2$ as question marks ([[COGS118A_2026_Lecture_02_Basics.pdf#page=21|S21]]).

1. Given the learned model, you predict in "future" situations ([[COGS118A_2026_Lecture_02_Basics.pdf#page=22|S22]]).
2. To simulate and evaluate this, you build a testing set whose ground-truth labels are unknown to the model ([[COGS118A_2026_Lecture_02_Basics.pdf#page=22|S22]]).
3. You still hold the ground-truth labels for evaluation ([[COGS118A_2026_Lecture_02_Basics.pdf#page=22|S22]]).

Think of a final exam. The student does not see the answers, but the grader does and grades with them %%T¶407%% %%T¶408%% %%T¶413%%. That is why the data are split into training and test sets %%T¶424%% %%T¶425%%.

> [!warning] Common confusion
> "Unknown to the model" in testing does not mean the true labels do not exist. They exist and are used only for evaluation ([[COGS118A_2026_Lecture_02_Basics.pdf#page=22|S22]]) %%T¶417%%.

## Regression, classification, clustering

| | Regression | Classification | Clustering |
|---|---|---|---|
| Supervised? | supervised ([[COGS118A_2026_Lecture_02_Basics.pdf#page=23\|S23]]) | supervised ([[COGS118A_2026_Lecture_02_Basics.pdf#page=25\|S25]]) | unsupervised ([[COGS118A_2026_Lecture_02_Basics.pdf#page=28\|S28]]) |
| Ground-truth labels | continuous values that are directly comparable ([[COGS118A_2026_Lecture_02_Basics.pdf#page=24\|S24]]) | categorical labels that are NOT directly comparable ([[COGS118A_2026_Lecture_02_Basics.pdf#page=26\|S26]]) | none given ([[COGS118A_2026_Lecture_02_Basics.pdf#page=28\|S28]]) |
| Example | weight prediction ([[COGS118A_2026_Lecture_02_Basics.pdf#page=23\|S23]]) | positive (bird) vs negative (non-bird) ([[COGS118A_2026_Lecture_02_Basics.pdf#page=25\|S25]]) | separate samples into "groups" ([[COGS118A_2026_Lecture_02_Basics.pdf#page=28\|S28]]) |

In clustering you must decide how many groups there are and how to divide the samples, so it carries a greater level of uncertainty than supervised learning ([[COGS118A_2026_Lecture_02_Basics.pdf#page=28|S28]]). A figure titled "Clustering results are not UNIQUE" circles animals into three groups ([[COGS118A_2026_Lecture_02_Basics.pdf#page=29|S29]]). In short, regression predicts a continuous value and classification predicts plus or minus %%T¶432%% %%T¶434%%.

## Features and representation

Each data sample is described by a set of features, often multi-modality. Three typical types are real numbers (e.g. weight), integers (e.g. age), and categorical values such as color ([[COGS118A_2026_Lecture_02_Basics.pdf#page=40|S40]]). Questions to ask about features: what defines them, how they are given, how they differ from the input, and how to compute, evaluate and use them ([[COGS118A_2026_Lecture_02_Basics.pdf#page=30|S30]]).

A raw image is a matrix of pixel values with $n$ as height and $m$ as width. Lay the rows end to end and it becomes a vector of size $n \times m$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=35|S35]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=36|S36]]).

**Modern ML versus traditional AI.** The major difference is data representation. Machine learning uses canonical numerical values; traditional AI uses mixed raw inputs: continuous, discrete and categorical ([[COGS118A_2026_Lecture_02_Basics.pdf#page=37|S37]]). Traditional AI also relied on expert systems with manually specified rules, while modern machine learning is more statistical %%T¶287%% %%T¶288%% %%T¶290%%.

Why create a canonical feature representation? Five reasons (A to E) are listed in a "Which of the following statements is FALSE?" question ([[COGS118A_2026_Lecture_02_Basics.pdf#page=41|S41]]): generic mathematical formulations, scaling up training, transparent algorithms, directly comparable algorithms, and faster prediction at test time ([[COGS118A_2026_Lecture_02_Basics.pdf#page=42|S42]]). The answer is not given in lecture.

## One-hot encoding

For a categorical feature such as a city in $\{LosAngeles, SanDiego, Irvine\}$, expand the feature to $N$ dimensions when there are $N$ possible states ([[COGS118A_2026_Lecture_02_Basics.pdf#page=43|S43]]).

| City | Coded values |
|---|---|
| Los Angeles | $1,0,0$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=43\|S43]]) |
| San Diego | $0,1,0$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=43\|S43]]) |
| Irvine | $0,0,1$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=43\|S43]]) |

Pros: any type of input is handled naturally, and confidence can be attached directly. Cons: the feature dimension becomes much larger ([[COGS118A_2026_Lecture_02_Basics.pdf#page=43|S43]]).

> [!warning] Common confusion
> Simply coding the cities as 1, 2, 3 is wrong, because it implies Los Angeles (1) + San Diego (2) = Irvine (3) and Irvine (3) > San Diego (2) ([[COGS118A_2026_Lecture_02_Basics.pdf#page=45|S45]]).

One-hot values behave like ordinary real numbers and support standard mathematical operations. A category of $k$ classes becomes $k$ real numbers in [0, 1], trading space for convenience ([[COGS118A_2026_Lecture_02_Basics.pdf#page=44|S44]]). Soft values have a probabilistic interpretation: $70\%$ Los Angeles and $30\%$ San Diego is $0.7, 0.3, 0$, and $50\%$ San Diego and $50\%$ Irvine is $0, 0.5, 0.5$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=46|S46]]). Other encodings, such as Word2Vec, also turn categories into real numbers ([[COGS118A_2026_Lecture_02_Basics.pdf#page=44|S44]]).

Why it matters: without a proper encoding, categorical features need special treatment such as logic operations, which linear algebra and matrix calculation cannot handle. Canonical representations let modern ML and AI algorithms scale and generalize ([[COGS118A_2026_Lecture_02_Basics.pdf#page=47|S47]]).

## Embeddings and Word2Vec

Embedding learning has been a key driving force in the recent advancement of AI and large language (multimodal) models, with Word2Vec (Mikolov et al. 2013), BERT (Devlin et al. 2018) and the GPT series as examples ([[COGS118A_2026_Lecture_02_Basics.pdf#page=48|S48]]). The word2vec recipe is a three-step pipeline ([[COGS118A_2026_Lecture_02_Basics.pdf#page=49|S49]]):

```mermaid
flowchart LR
    A[Supply text] --> B[word2vec: wait a few hours]
    B --> C[Get a d x V matrix: a vector for each word]
```

The output is a $d\times|V|$ matrix, one vector per word ([[COGS118A_2026_Lecture_02_Basics.pdf#page=49|S49]]). With these distributed representations, syntactic and semantic similarity is captured: the word "take" is a vector of real numbers, with similar words plotted nearby ([[COGS118A_2026_Lecture_02_Basics.pdf#page=50|S50]]).

> [!example] Worked example
> Word analogies test linear relationships in word vectors: a:b :: c:? ([[COGS118A_2026_Lecture_02_Basics.pdf#page=51|S51]]). The formula is
>
> $$d = \arg\max_x \frac{(w_b - w_a + w_c)^T w_x}{||w_b - w_a + w_c||}$$
>
> where $w_a, w_b, w_c$ are the word vectors for $a, b, c$ and $w_x$ is the vector of a candidate word $x$; $d$ is the answer to a:b :: c:? ([[COGS118A_2026_Lecture_02_Basics.pdf#page=51|S51]]).
>
> For man:woman :: king:?, add king, subtract man, add woman, element by element ([[COGS118A_2026_Lecture_02_Basics.pdf#page=51|S51]]):
> 1. king $=[0.30, 0.70]$, man $=[0.20, 0.20]$, woman $=[0.60, 0.30]$.
> 2. First element: $0.30 - 0.20 + 0.60 = 0.70$. Second element: $0.70 - 0.20 + 0.30 = 0.80$.
> 3. The result $[0.70, 0.80]$ is the vector for queen ([[COGS118A_2026_Lecture_02_Basics.pdf#page=51|S51]]).

A Nature 2016 paper, "Natural speech reveals the semantic maps that tile human cerebral cortex" (Huth et al.), is cited with no explanation ([[COGS118A_2026_Lecture_02_Basics.pdf#page=52|S52]]).

## Vector addition and lines

Vector addition adds elements position by position: $\mathbf{a}+\mathbf{b}=(a_1+b_1, a_2+b_2, a_3+b_3)$ for 3-element column vectors $\mathbf{a}$ and $\mathbf{b}$. The sum is still a vector in the same space as $\mathbf{a}$ and $\mathbf{b}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=53|S53]]).

For visual intuition about vectors, watch the 3Blue1Brown video ([[COGS118A_2026_Lecture_02_Basics.pdf#page=54|S54]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=57|S57]]); it also covers vectors and neural networks %%T¶4%% %%T¶45%%. Vectors and vector calculus have become enormously important today **(instructor emphasis)**, because GPT-style models and image generators boil down to a dot product with candidates %%T¶46%% %%T¶48%%. Both $\mathbf{x}$ and $\mathbf{w}$ are always represented as (high dimensional) vectors of features ([[COGS118A_2026_Lecture_02_Basics.pdf#page=57|S57]]).

> [!example] Worked example
> A line and its normal vector ([[COGS118A_2026_Lecture_02_Basics.pdf#page=58|S58]]): the line is $x_2 = 1.2 \times x_1$. The vector $\mathbf{w}$ is the normal direction of the line, often with $||\mathbf{w}||_2 = 1$ (a unit vector). Here
>
> $$\mathbf{w} = \begin{pmatrix} -\frac{1.2}{\sqrt{2.44}} \\ \frac{1}{\sqrt{2.44}} \end{pmatrix}$$
>
> Both components are divided by $\sqrt{2.44}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=58|S58]]).

## Decision boundary

> [!definition]
> The decision boundary of a binary classifier is the set of data samples that are "on the fence" between positive and negative, that is 50%-50% ([[COGS118A_2026_Lecture_02_Basics.pdf#page=63|S63]]).

It is one of the most important concepts in machine learning. It is a characteristic of the learned model, so it changes with the model chosen and how it was trained ([[COGS118A_2026_Lecture_02_Basics.pdf#page=63|S63]]). The class focuses on linear decision boundaries almost exclusively %%T¶133%%.

### From a general classifier to a linear one

Start with a training set $S=\{(\mathbf{x}_i,y_i), i=1..n\}$ and a classifier $f(\mathbf{x})$, with the decision boundary $\{\mathbf{x}_i, f(\mathbf{x}_i)=0\}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=60|S60]]). A two-dimensional example is $f(\mathbf{x}) = a\times x_1 + b\times x_2 - c$. The line $f(\mathbf{x})=0$ separates the region $f(\mathbf{x})>0$ from the region $f(\mathbf{x})<0$, and it crosses the axes at $c/a$ and $c/b$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=62|S62]]). $a$, $b$ and $c$ are not defined beyond this formula; note that this $b$ is a coefficient on $x_2$, not the bias term used later. Another region is labeled with $f(\mathbf{x})>0$, $f(\mathbf{x})=0$ and $f(\mathbf{x})<0$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=62|S62]]).

### Signed distance

The distance to the decision boundary is arguably the most important concept in machine learning ([[COGS118A_2026_Lecture_02_Basics.pdf#page=64|S64]]). The signed distance of a point $\mathbf{x}$ to the line is ([[COGS118A_2026_Lecture_02_Basics.pdf#page=64|S64]]):

$$\mathbf{w}^T\mathbf{x} \equiv <\mathbf{w},\mathbf{x}>$$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=64|S64]])

Here $\mathbf{w}$ is the normal vector with components $w_1, w_2$ and $\mathbf{x}$ the point with components $x_1, x_2$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=64|S64]]). If $\mathbf{w}^T\mathbf{x}>0$ the point is above the line, and if $\mathbf{w}^T\mathbf{x}<0$ it is below ([[COGS118A_2026_Lecture_02_Basics.pdf#page=64|S64]]).

Why? The sign depends on the angle formed by $\mathbf{w}$ and $\mathbf{x}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=66|S66]]):

$$\mathbf{w}^T\mathbf{x} = \|\mathbf{w}\| \cdot \|\mathbf{x}\| \cdot \cos\theta$$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=66|S66]])

Here $\theta$ is the angle between $\mathbf{w}$ and $\mathbf{x}$ ($\theta_1$ and $\theta_2$ mark the two example points) ([[COGS118A_2026_Lecture_02_Basics.pdf#page=66|S66]]). The sign of the product is the sign of $\cos\theta$, which is why the sign depends on the angle.

A practice question asks: with $\mathbf{w}=(-1/\sqrt{2},\ 1/\sqrt{2})^T$, can the drawn red line be the decision boundary of the classifier that gives $+1$ if $\mathbf{w}^T\mathbf{x}>0$ and $-1$ if $\mathbf{w}^T\mathbf{x}<0$? The options are Yes, No, It depends ([[COGS118A_2026_Lecture_02_Basics.pdf#page=67|S67]]). No answer is given. A hint: with no $b$, the boundary always goes through the origin ([[COGS118A_2026_Lecture_02_Basics.pdf#page=73|S73]]).

### The linear classifier with a bias

For a linear classifier the decision boundary is ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]):

$$\{\mathbf{x};\forall\mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}+b=0\}$$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]])

with $b\in\mathbb{R}$, $\mathbf{w}=(w_1,w_2)^T$ and $\mathbf{x}=(x_1,x_2)^T$. The classifier is $y=f(\mathbf{x};\mathbf{w},b)$, equal to $+1$ if $\mathbf{w}\cdot\mathbf{x}+b \ge 0$ and $-1$ otherwise, the same as $y=sign(\mathbf{w}\cdot\mathbf{x}+b)$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]). The signed distance of any point $\mathbf{x}$ to the boundary is $\mathbf{w}^T\mathbf{x}+b$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]). The positive area is $\mathbf{w}^T\mathbf{x}+b>0$ and the negative area is $\mathbf{w}^T\mathbf{x}+b<0$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=71|S71]]).

Three facts about $\mathbf{w}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]):

1. The values of $\mathbf{w}$ (including direction) and $b$ are learned during training, covered in future lectures ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]).
2. Once $\mathbf{w}$ and $b$ are known, the boundary is fully decided ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]).
3. If only the boundary is given, $\mathbf{w}$ and $b$ are not fully decided: the direction and magnitude of $\mathbf{w}$ can change together with $b$, because the equations cannot be fully solved. You still get a general sense of the classifier ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]).

### The role of b

When $b=0$ the boundary is $\{\mathbf{x};\forall\mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}=0\}$ and always goes through the origin. When $b>0$ it moves along the opposite direction of $\mathbf{w}$, and when $b<0$ along the same direction ([[COGS118A_2026_Lecture_02_Basics.pdf#page=73|S73]]). The sign of $b$ depends on $\mathbf{w}$ too ([[COGS118A_2026_Lecture_02_Basics.pdf#page=78|S78]]).

Think of $b$ as a threshold. Asking only whether $\mathbf{w}^T\mathbf{x}$ is greater than zero may not be enough, so $b$ shifts the cut-off, for example when an admission GPA requirement goes up ([[COGS118A_2026_Lecture_02_Basics.pdf#page=73|S73]]) %%T¶349%% %%T¶350%% %%T¶351%% %%T¶352%% %%T¶354%%.

> [!example] Worked example
> The typical examples use a normalized $\mathbf{w}$ with $||\mathbf{w}||_2=\sqrt{w_1^2+w_2^2}=1$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=74|S74]]). To find the boundary, set $\mathbf{w}^T\mathbf{x}+b=0$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]) and simplify. The positive area is where the left side is $>0$.

| Normal vector | Bias | Decision boundary | Source |
|---|---|---|---|
| $(0,1)$ | $0$ | $x_2=0$ | [[COGS118A_2026_Lecture_02_Basics.pdf#page=74\|S74]] |
| $(0,1)$ | $-2$ | $x_2-2=0$ | [[COGS118A_2026_Lecture_02_Basics.pdf#page=74\|S74]] |
| $(-1,0)$ | $0$ | $-x_1=0$ | [[COGS118A_2026_Lecture_02_Basics.pdf#page=77\|S77]] |
| $(-1,0)$ | $2$ | $-x_1+2=0$ | [[COGS118A_2026_Lecture_02_Basics.pdf#page=77\|S77]] |
| $(-1,1)$ | $0$ | $-x_1+x_2=0$ | [[COGS118A_2026_Lecture_02_Basics.pdf#page=80\|S80]] |
| $(-1,1)$ | $-1$ | $-x_1+x_2-1=0$ | [[COGS118A_2026_Lecture_02_Basics.pdf#page=80\|S80]] |

In every row, the positive area lies on the side that $\mathbf{w}$ points toward ([[COGS118A_2026_Lecture_02_Basics.pdf#page=74|S74]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=77|S77]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=80|S80]]).

### Hyperplanes and the recap

For $\mathbf{w},\mathbf{x}\in\mathbb{R}^n$ and $b\in\mathbb{R}$, the signed distance of any point to the hyper-plane is $\mathbf{w}^T\mathbf{x}+b\equiv<\mathbf{w},\mathbf{x}>+b\equiv\mathbf{w}\cdot\mathbf{x}+b$. Positive means above the hyper-plane and negative means below ([[COGS118A_2026_Lecture_02_Basics.pdf#page=82|S82]]).

For a linear model the boundary is a line or hyper-plane depending on the dimension of the data. $\mathbf{w}$ is along the normal direction, orthogonal to the boundary, and has the same size as $\mathbf{x}$ %%T¶134%%. $b$ is the translation (shift) of the boundary ([[COGS118A_2026_Lecture_02_Basics.pdf#page=76|S76]]).

> [!warning] Common confusion
> $\mathbf{w}$ itself is NOT the decision boundary ([[COGS118A_2026_Lecture_02_Basics.pdf#page=76|S76]]). It is the normal vector, orthogonal to the boundary, and it points toward the positive samples ([[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]).

Take-home message ([[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]):

1. A sample on the boundary receives a decision that is equally positive and negative ([[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]).
2. The boundary of a linear classifier is a hyper-plane ([[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]).
3. $\mathbf{w}$ is along the normal direction, pointing to the positive samples ([[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]).
4. $b$ is the translation (shift) of the boundary ([[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]).

In recap: intuitively, the boundary of a discriminative classifier is a set of samples on the border (typically $50\% - 50\%$) between the positive and negative areas. In math, it is the set $\{\mathbf{x};\forall\mathbf{x}\ such\ that\ \mathbf{w}^T\mathbf{x}+b=0\}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=84|S84]]).

## Reading: Goodfellow chapter 2

The assigned reading is the linear algebra chapter. A scalar is a single number, a vector an ordered array of numbers, a matrix a 2-D array, and a tensor an array with more than two axes ([[Goodfellow et. al (2016) - Deep Learning.pdf#page=46|Goodfellow p. 31]], [[Goodfellow et. al (2016) - Deep Learning.pdf#page=47|Goodfellow p. 32]], [[Goodfellow et. al (2016) - Deep Learning.pdf#page=48|Goodfellow p. 33]]). Vectors are points in space, each element giving a coordinate along a different axis ([[Goodfellow et. al (2016) - Deep Learning.pdf#page=47|Goodfellow p. 32]]). The dot product of two same-size vectors is the matrix product of the first vector's transpose with the second, and it is commutative ([[Goodfellow et. al (2016) - Deep Learning.pdf#page=49|Goodfellow p. 34]], [[Goodfellow et. al (2016) - Deep Learning.pdf#page=50|Goodfellow p. 35]]). It can be rewritten with norms and the angle between the vectors, which is the identity used on S66 ([[Goodfellow et. al (2016) - Deep Learning.pdf#page=55|Goodfellow p. 40]]). Two vectors are orthogonal when their dot product is zero, which at nonzero norm means a 90 degree angle ([[Goodfellow et. al (2016) - Deep Learning.pdf#page=56|Goodfellow p. 41]]). The chapter goes on to inverses, norms, eigendecomposition, SVD and PCA ([[Goodfellow et. al (2016) - Deep Learning.pdf#page=52|Goodfellow p. 37]], [[Goodfellow et. al (2016) - Deep Learning.pdf#page=57|Goodfellow p. 42]], [[Goodfellow et. al (2016) - Deep Learning.pdf#page=59|Goodfellow p. 44]], [[Goodfellow et. al (2016) - Deep Learning.pdf#page=63|Goodfellow p. 48]]); none of these is needed for this material.

## Gaps in the material

- S31 to S34 show figures of pixel values and a "What is it?" question with options A to D, with no explanation ([[COGS118A_2026_Lecture_02_Basics.pdf#page=33|S33]]).
- S41 and S42 pose a question about which listed statement is false, without an answer ([[COGS118A_2026_Lecture_02_Basics.pdf#page=42|S42]]).
- S67 asks whether a red line can be a decision boundary, without an answer ([[COGS118A_2026_Lecture_02_Basics.pdf#page=67|S67]]).
- S52 cites a Nature 2016 paper with no explanation ([[COGS118A_2026_Lecture_02_Basics.pdf#page=52|S52]]).

## Know for the exam

No learning goals are listed ([[COGS118A_2026_Lecture_02_Basics.pdf#page=2|S2]]); this checklist follows the emphasis of the material.

- [ ] State the difference between a set and a vector, and which one cares about order ([[COGS118A_2026_Lecture_02_Basics.pdf#page=7|S7]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=10|S10]]).
- [ ] Compute and explain the size, intersection and union of sets ([[COGS118A_2026_Lecture_02_Basics.pdf#page=8|S8]]).
- [ ] Read the notation: $\mathbf{x}_i$ for samples, $y$ for labels, $\mathbf{w}$ and $b$ for the model ([[COGS118A_2026_Lecture_02_Basics.pdf#page=11|S11]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=14|S14]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]).
- [ ] Know that $\mathbf{w}\cdot\mathbf{x}+b$ is the central equation and what it measures: dot product, projection, alignment **(instructor emphasis)** ([[COGS118A_2026_Lecture_02_Basics.pdf#page=15|S15]]) %%T¶19%% %%T¶84%%.
- [ ] Explain why vector representation matters for modern AI **(instructor emphasis)** %%T¶46%% %%T¶189%%.
- [ ] Contrast training and testing, and say why test labels still exist ([[COGS118A_2026_Lecture_02_Basics.pdf#page=20|S20]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=22|S22]]).
- [ ] Tell regression, classification and clustering apart ([[COGS118A_2026_Lecture_02_Basics.pdf#page=24|S24]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=26|S26]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=28|S28]]).
- [ ] Name the three feature types and one-hot encode a categorical feature, including soft values; say why 1, 2, 3 coding is wrong ([[COGS118A_2026_Lecture_02_Basics.pdf#page=40|S40]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=43|S43]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=45|S45]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=46|S46]]).
- [ ] Work the word-analogy arithmetic on vectors ([[COGS118A_2026_Lecture_02_Basics.pdf#page=51|S51]]).
- [ ] Define the decision boundary and the signed distance $\mathbf{w}^T\mathbf{x}+b$, and say what its sign means ([[COGS118A_2026_Lecture_02_Basics.pdf#page=63|S63]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=69|S69]]).
- [ ] Explain why the sign depends on the angle between $\mathbf{w}$ and $\mathbf{x}$ ([[COGS118A_2026_Lecture_02_Basics.pdf#page=66|S66]]).
- [ ] Find the boundary for a given $\mathbf{w}$ and $b$, and say how $b$ shifts it ([[COGS118A_2026_Lecture_02_Basics.pdf#page=73|S73]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=74|S74]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=77|S77]]).
- [ ] Remember that $\mathbf{w}$ is normal to the boundary and is not the boundary itself ([[COGS118A_2026_Lecture_02_Basics.pdf#page=76|S76]], [[COGS118A_2026_Lecture_02_Basics.pdf#page=81|S81]]).
