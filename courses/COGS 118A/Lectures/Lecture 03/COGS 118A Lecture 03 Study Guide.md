# COGS 118A Lecture 03: Vector and Decision Boundary

## What this lecture is about

Every learning algorithm in this course takes a vector of numbers as input, so the first job is turning raw data (an image, a fish, a city name) into one. [[COGS 118A Lecture 3 Slides.pdf#page=17|S17]] You will meet the three typical feature types, see why categorical features need one-hot encoding, and see how embeddings such as Word2Vec extend that idea. [[COGS 118A Lecture 3 Slides.pdf#page=26|S26]] [[COGS 118A Lecture 3 Slides.pdf#page=30|S30]] The second half turns to vectors and lines: the decision boundary of a linear classifier, the role of the weight vector $\mathbf{w}$ and the bias $b$, and the signed distance from a point to the boundary. [[COGS 118A Lecture 3 Slides.pdf#page=62|S62]] [[COGS 118A Lecture 3 Slides.pdf#page=67|S67]] That distance to the decision boundary is "arguably the most important concept in machine learning". [[COGS 118A Lecture 3 Slides.pdf#page=48|S48]]

## Supervised learning versus clustering

In classification the ground-truth labels are categorical and not directly comparable: you cannot say "bird" < "non-bird", even if the labels are written as +1 and -1. [[COGS 118A Lecture 3 Slides.pdf#page=3|S3]] The running example is a bird (positive) versus non-bird (negative) task. [[COGS 118A Lecture 3 Slides.pdf#page=2|S2]] Binary classification is the basic case, multi-class classification extends from it, and this course mostly focuses on classification. %%T¶3%% %%T¶4%%

Clustering has no ground-truth labels, so you must decide how many groups there are and how to divide the samples into them. [[COGS 118A Lecture 3 Slides.pdf#page=5|S5]] It is unsupervised and carries more uncertainty than supervised learning. [[COGS 118A Lecture 3 Slides.pdf#page=5|S5]] Its results are not unique: the same people in a room can be grouped in several equally defensible ways, so clustering is subjective, whereas supervised data (admitted versus rejected applicants) has a clear definition. [[COGS 118A Lecture 3 Slides.pdf#page=6|S6]] %%T¶8%% %%T¶10%% %%T¶11%% That is why the course concentrates on supervised learning. %%T¶9%% Prof. Tu's view is that even training a large language model by next-token prediction is supervised, because every word is human-made and the next word is a label drawn from a very large vocabulary. [[COGS 118A Lecture 3 Slides.pdf#page=5|S5]] %%T¶14%% %%T¶15%%

> [!warning] Common confusion
> Writing the two classes as +1 and -1 does not make them numbers you can compare. The labels remain categorical. [[COGS 118A Lecture 3 Slides.pdf#page=3|S3]]

## Recap: the three key variables

Supervised learning deals with three key variables: the input $\mathbf{x}=(x_1,x_2,...)$, the label $y\in\{-1,+1\}$, and the model parameter $W$. [[COGS 118A Lecture 3 Slides.pdf#page=19|S19]] A classifier written $f(\mathbf{x};W)$ draws a line through labelled points. [[COGS 118A Lecture 3 Slides.pdf#page=19|S19]] Humans supply most of the labels, which is why collecting data is expensive; at test time the model does not know the ground truth. %%T¶108%% %%T¶109%%

## Features

### Why features matter, and how to define them

Raw data rarely tells a learning algorithm what it needs, so you have to ask what features are, how they are given, how they differ from the input, and how to compute, evaluate and use them. [[COGS 118A Lecture 3 Slides.pdf#page=7|S7]] Each data sample is often described by a set of features, for example $x_1$: color and $x_2$: weight. [[COGS 118A Lecture 3 Slides.pdf#page=20|S20]] Historically a machine learning expert would ask the domain expert for a feature description; in modern AI, feature definition and the learning method are highly integrated. [[COGS 118A Lecture 3 Slides.pdf#page=7|S7]] %%T¶19%% %%T¶20%% %%T¶21%%

A grid of pixel numbers ([[COGS 118A Lecture 3 Slides.pdf#page=8|S8]]) or a black-and-white block image ([[COGS 118A Lecture 3 Slides.pdf#page=9|S9]]), titled "Why are features important", does not tell you what the picture shows, and the question "What is it?" comes with four animal or object choices. [[COGS 118A Lecture 3 Slides.pdf#page=10|S10]] A computer sees only raw pixel values and must turn them into something with semantic meaning; that is what features are. [[COGS 118A Lecture 3 Slides.pdf#page=10|S10]] %%T¶27%% %%T¶30%% %%T¶31%%

### Images become vectors

A raw image is a matrix of height $n$ by width $m$ of pixel values, and each image is turned into a vector of size $n \times m$. [[COGS 118A Lecture 3 Slides.pdf#page=12|S12]] [[COGS 118A Lecture 3 Slides.pdf#page=13|S13]] The rows of the matrix are placed one after another in a single long row. [[COGS 118A Lecture 3 Slides.pdf#page=13|S13]] Although an image looks like a matrix, it is represented as one vector, a single point in a high-dimensional space, and a matrix representation is fundamentally different from a vector representation as a data point. This is very important. [[COGS 118A Lecture 3 Slides.pdf#page=12|S12]] %%T¶34%% %%T¶35%% In practice the entries are rescaled to run from -1 to +1, which centers them at zero; this is the best practice in current deep learning. [[COGS 118A Lecture 3 Slides.pdf#page=12|S12]] %%T¶102%% %%T¶106%%

S15 and S16 show a small diagram of input space, a mapping, and output space that is too small to read, so no details are given here. [[COGS 118A Lecture 3 Slides.pdf#page=15|S15]] [[COGS 118A Lecture 3 Slides.pdf#page=16|S16]]

### Three typical feature types

Features are often multi-modality. [[COGS 118A Lecture 3 Slides.pdf#page=20|S20]] Three types are typical:

| Type | Notation | Example |
| --- | --- | --- |
| Real number (continues) | $x \in \mathbb{R}$ | weight [[COGS 118A Lecture 3 Slides.pdf#page=20\|S20]] |
| Integer (continues) | $x \in \mathbb{Z}$ | age [[COGS 118A Lecture 3 Slides.pdf#page=20\|S20]] |
| Categorical (disjoint) | $x \in \{red, blue, green, ...\}$ | color [[COGS 118A Lecture 3 Slides.pdf#page=20\|S20]] |

Take a fish: its weight, length, color (silver), eye count or size and scale description are collected and turned into one vector. %%T¶44%% %%T¶45%% %%T¶46%% Weight and length are continuous values in $\mathbb{R}$ (the real-number type, [[COGS 118A Lecture 3 Slides.pdf#page=20|S20]]), while silver is a color and therefore categorical. %%T¶48%% %%T¶49%%

### Why a canonical numerical representation

Modern machine learning works on canonical numerical values, whereas traditional AI handles mixed raw inputs including continuous, discrete and categorical ones. [[COGS 118A Lecture 3 Slides.pdf#page=17|S17]] [[COGS 118A Lecture 3 Slides.pdf#page=21|S21]] Think of remodeling a house: in old expert systems everything (features and algorithm) was entangled and built for one task, like making your own flooring from trees. Modern machine learning is modular: the algorithm treats every sample as a vector and does not care where each entry came from. %%T¶53%% %%T¶54%% %%T¶55%% %%T¶60%% %%T¶75%% %%T¶79%% %%T¶80%%

Why care about a canonical feature representation? The options are: to build generic mathematical formulations, to scale up learning, to build transparent algorithms, to make different algorithms directly comparable, and to make a faster prediction at testing time. Exactly one of these statements is FALSE. [[COGS 118A Lecture 3 Slides.pdf#page=21|S21]] [[COGS 118A Lecture 3 Slides.pdf#page=22|S22]] It is the last (E): a canonical representation does not necessarily make prediction faster. [[COGS 118A Lecture 3 Slides.pdf#page=22|S22]] %%T¶114%%

## One-hot encoding

### The idea

Take a categorical feature such as a city, $x_{i2}\in\{Los Angeles, San Diego, Irvine\}$. With $N$ possible states, the feature expands to $N$ dimensions. [[COGS 118A Lecture 3 Slides.pdf#page=23|S23]] This is one-hot encoding: [[COGS 118A Lecture 3 Slides.pdf#page=23|S23]]

| City | Coded values |
| --- | --- |
| Los Angeles | 1, 0, 0 [[COGS 118A Lecture 3 Slides.pdf#page=23\|S23]] |
| San Diego | 0, 1, 0 [[COGS 118A Lecture 3 Slides.pdf#page=23\|S23]] |
| Irvine | 0, 0, 1 [[COGS 118A Lecture 3 Slides.pdf#page=23\|S23]] |

One-hot encoding has a pro and a con. Pro: we can naturally deal with any type of input and can associate confidence directly. Con: the feature dimension becomes much larger. [[COGS 118A Lecture 3 Slides.pdf#page=23|S23]] One category of $k$ classes becomes $k$ real numbers in [0, 1], and one-hot encoded values can take standard mathematical operations like real numbers. [[COGS 118A Lecture 3 Slides.pdf#page=26|S26]]

### Why not just number the categories?

> [!warning] Common confusion
> Coding Los Angeles as 1, San Diego as 2 and Irvine as 3 is wrong, because it implies Los Angeles (1) + San Diego (2) = Irvine (3), and that Irvine (3) > San Diego (2). [[COGS 118A Lecture 3 Slides.pdf#page=27|S27]]

This matters because later algorithms forget which entry came from which feature, and all of them compute with products, sums and similar operations. A classifier computes a dot product with $\mathbf{w}$ and adds a bias, so these operations must be meaningful for every entry. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]] %%T¶125%% %%T¶127%% %%T¶130%% %%T¶133%% With integer codes the algorithm would treat the city numbers as quantities. [[COGS 118A Lecture 3 Slides.pdf#page=27|S27]] %%T¶128%%

### Soft values

One-hot encoding can also hold soft values, which have a probabilistic interpretation that is measurable and comparable. [[COGS 118A Lecture 3 Slides.pdf#page=26|S26]] [[COGS 118A Lecture 3 Slides.pdf#page=28|S28]]

> [!example] Worked example
> A city that is partly Los Angeles and partly San Diego, one split between San Diego and Irvine, and plain Irvine each get a vector whose entries sit in the matching positions. In the soft cases the entries add up to one, and plain Irvine is the one-hot vector with a one in the third position. [[COGS 118A Lecture 3 Slides.pdf#page=28|S28]]

Because the entries still add up to one, adding such vectors is a meaningful operation. [[COGS 118A Lecture 3 Slides.pdf#page=28|S28]] %%T¶143%% %%T¶145%% %%T¶146%%

### The cost and why it matters

One-hot encoding gains convenience in a canonical mathematical representation by sacrificing space: one category of $k$ classes becomes $k$ numbers. [[COGS 118A Lecture 3 Slides.pdf#page=26|S26]] With five colors each color needs a five-entry vector, and a raw dictionary of words would need a very large vector for every word, which is why embeddings are used. [[COGS 118A Lecture 3 Slides.pdf#page=26|S26]] %%T¶159%% %%T¶160%% %%T¶161%% %%T¶162%%

Encoding matters because it turns categorical features into a representation treated uniformly as numbers. Without it, categorical features need special treatment, such as logic operations, that linear algebra and matrix calculation cannot handle. Canonical representations for categorical and real-valued features enabled modern machine learning and AI algorithms to scale and generalize. [[COGS 118A Lecture 3 Slides.pdf#page=29|S29]] Other strategies, such as Word2Vec, can also turn categorical features into real numbers. [[COGS 118A Lecture 3 Slides.pdf#page=26|S26]]

## Embeddings

Embedding learning is a key driving force for recent advances in AI and large language (multimodal) models, with Word2Vec (Mikolov et al. 2013), BERT (Devlin et al. 2018) and the GPT series as the named examples. [[COGS 118A Lecture 3 Slides.pdf#page=30|S30]] The Word2Vec recipe is: supply text, wait a few hours, and get a $d\times|V|$ matrix, a vector for each word. [[COGS 118A Lecture 3 Slides.pdf#page=31|S31]] Not defined in lecture: $d$ and $|V|$. [[COGS 118A Lecture 3 Slides.pdf#page=31|S31]]

The word "take" becomes a vector of eight numbers beginning 0.286, 0.792, and on a map related words (for example be, is, are, was, were) sit near each other, so syntactic and semantic similarity is captured. [[COGS 118A Lecture 3 Slides.pdf#page=32|S32]]

### Word analogies

Do word vectors capture dimensions of similarity as linear relations? Mikolov, Yih & Zweig (2013) tested this. [[COGS 118A Lecture 3 Slides.pdf#page=33|S33]] The task is $a:b :: c:?$, and the formula for the answer is:

$$d = \arg\max_{x} \frac{(w_b - w_a + w_c)^T w_x}{\|w_b - w_a + w_c\|}$$ [[COGS 118A Lecture 3 Slides.pdf#page=33|S33]]

Not defined in lecture: $d$, $w_a$, $w_b$, $w_c$ and $w_x$. From the worked example below, $w$ with a subscript appears to denote the vector of a word, but this is not stated. [[COGS 118A Lecture 3 Slides.pdf#page=33|S33]]

> [!example] Worked example
> For man:woman :: king:?, add king [0.30 0.70], subtract man [0.20 0.20], add woman [0.60 0.30], and you get queen [0.70 0.80]. [[COGS 118A Lecture 3 Slides.pdf#page=33|S33]]

This geometry in semantic space is why embeddings matter: king minus man plus woman equals queen. [[COGS 118A Lecture 3 Slides.pdf#page=33|S33]] %%T¶169%% %%T¶171%%

Huth, de Heer, Griffiths, Theunissen & Gallant (Nature 2016), "Natural speech reveals the semantic maps that tile human cerebral cortex", is cited with a video. [[COGS 118A Lecture 3 Slides.pdf#page=34|S34]] It connects embeddings to cognitive science: words map to locations in the brain, so the brain also seems to hold a map of word meaning. [[COGS 118A Lecture 3 Slides.pdf#page=34|S34]] %%T¶172%% %%T¶177%% The next slide is titled "What you will be learning in COSG 118A" and has no further explanation. [[COGS 118A Lecture 3 Slides.pdf#page=35|S35]]

## Vectors

Vector addition works componentwise: for $\mathbf{a}=(a_1,a_2,a_3)^T$ and $\mathbf{b}=(b_1,b_2,b_3)^T$ the sum is $\mathbf{a}+\mathbf{b}=(a_1+b_1,a_2+b_2,a_3+b_3)^T$, and it is still a vector in the same space as $\mathbf{a}$ and $\mathbf{b}$. [[COGS 118A Lecture 3 Slides.pdf#page=36|S36]] Understanding the mathematical and physical meaning of a vector is very important in machine learning, and a 3Blue1Brown video is the pointer for a visual treatment. [[COGS 118A Lecture 3 Slides.pdf#page=37|S37]] [[COGS 118A Lecture 3 Slides.pdf#page=40|S40]] Input data $\mathbf{x}$ and the classification model parameter $\mathbf{w}$ are always represented as (high dimensional) vectors made of a number of features. [[COGS 118A Lecture 3 Slides.pdf#page=40|S40]]

## Line and vector

### A line through the origin

Picture a line (the decision boundary) in the $(x_1,x_2)$ plane with a vector $\mathbf{w}=(w_1,w_2)^T$ perpendicular to it. [[COGS 118A Lecture 3 Slides.pdf#page=38|S38]] Any point $\mathbf{x}$ on the line satisfies

$$\mathbf{w}^T\mathbf{x} \equiv \langle \mathbf{w},\mathbf{x}\rangle \equiv \mathbf{w}\cdot\mathbf{x} = 0$$ [[COGS 118A Lecture 3 Slides.pdf#page=38|S38]]

Here $\mathbf{x}=(x_1,x_2)^T$ is a point, $\mathbf{w}$ is the normal direction of the line, and the three notations on the left are equivalent. [[COGS 118A Lecture 3 Slides.pdf#page=38|S38]] Often $\|\mathbf{w}\|_2=1$, i.e. $\mathbf{w}$ is a unit vector. [[COGS 118A Lecture 3 Slides.pdf#page=38|S38]]

> [!example] Worked example
> For the line $x_2 = 1.2\times x_1$, the normal vector normalized to length one is $\mathbf{w}=\left(-\frac{1.2}{\sqrt{2.44}},\ \frac{1}{\sqrt{2.44}}\right)^T$. [[COGS 118A Lecture 3 Slides.pdf#page=41|S41]]

## Decision boundary

### Definition

Given training data $S=\{(\mathbf{x}_i,y_i),\ i=1..n\}$ with $\mathbf{x}=(x_1,...,x_m)$, $x_i\in\mathcal{R}$ and $\mathbf{x}\in\mathcal{R}^m$, a classifier $f(\mathbf{x})$ has the decision boundary $\{\mathbf{x}_i,\ f(\mathbf{x}_i)=0\}$. [[COGS 118A Lecture 3 Slides.pdf#page=43|S43]] Here $\mathbf{x}$ is the input vector (observation) and $y$ its label. [[COGS 118A Lecture 3 Slides.pdf#page=43|S43]] The example is salmon versus sea bass plotted by lightness and width, with a line between them. [[COGS 118A Lecture 3 Slides.pdf#page=43|S43]]

For a two-feature linear function, $f(\mathbf{x}) = a\times x_1 + b\times x_2 - c$. The boundary $f(\mathbf{x})=0$ is a line crossing the axes at $c/b$ and $c/a$, with $f(\mathbf{x})>0$ on one side and $f(\mathbf{x})<0$ on the other. [[COGS 118A Lecture 3 Slides.pdf#page=44|S44]] Not defined in lecture: $a$, $b$, $c$. The letter $b$ here is a coefficient of $x_2$, not the bias term used later. [[COGS 118A Lecture 3 Slides.pdf#page=44|S44]] The same picture appears for a closed curve with $f(\mathbf{x})>0$, $=0$ and $<0$ regions, with no explanation. [[COGS 118A Lecture 3 Slides.pdf#page=46|S46]]

The decision boundary of a binary classifier is the set of samples "on the fence" between a positive and a negative decision, that is 50%-50%. [[COGS 118A Lecture 3 Slides.pdf#page=47|S47]] It is a characteristic of the learned model, so it varies with the choice of model and how it was trained. [[COGS 118A Lecture 3 Slides.pdf#page=47|S47]] In short, it is a set of possible samples on the border of the separation between positive and negative areas. [[COGS 118A Lecture 3 Slides.pdf#page=70|S70]]

### Signed distance without a bias

For a point $\mathbf{x}$ the (signed) distance to the line is $\mathbf{w}^T\mathbf{x}\equiv\langle\mathbf{w},\mathbf{x}\rangle$. [[COGS 118A Lecture 3 Slides.pdf#page=48|S48]] If $\mathbf{w}^T\mathbf{x}>0$ the point is above the line, and if $\mathbf{w}^T\mathbf{x}<0$ it is below. [[COGS 118A Lecture 3 Slides.pdf#page=48|S48]] Why does the sign work this way? Because

$$\mathbf{w}^T\mathbf{x} = \|\mathbf{w}\|\cdot\|\mathbf{x}\|\cdot\cos\theta$$ [[COGS 118A Lecture 3 Slides.pdf#page=50|S50]]

where $\theta$ is the angle formed by $\mathbf{w}$ and $\mathbf{x}$, so the sign depends on that angle. [[COGS 118A Lecture 3 Slides.pdf#page=50|S50]] The two points in the picture have angles $\theta_1$ and $\theta_2$. [[COGS 118A Lecture 3 Slides.pdf#page=50|S50]]

Test the idea: can a given red line be the decision boundary of the classifier with $\mathbf{w}=(-1/\sqrt{2},\ 1/\sqrt{2})^T$ and $y=+1$ if $\mathbf{w}^T\mathbf{x}>0$, $-1$ if $\mathbf{w}^T\mathbf{x}<0$? The answer is B (No), because the drawn line does not pass through the origin. [[COGS 118A Lecture 3 Slides.pdf#page=52|S52]] [[COGS 118A Lecture 3 Slides.pdf#page=53|S53]]

### Adding a bias

Putting the weights and the bias together gives the full linear classifier: [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]

$$y=f(\mathbf{x};\mathbf{w},b)=\begin{cases}+1 & \text{if } \mathbf{w}^T\mathbf{x}+b\ge 0\\ -1 & \text{otherwise}\end{cases}\qquad\text{same as}\qquad y=\mathrm{sign}(\mathbf{w}\cdot\mathbf{x}+b)$$ [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]

with decision boundary $\{\mathbf{x};\ \forall\mathbf{x}\text{ such that }\mathbf{w}^T\mathbf{x}+b=0\}$. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]] Symbols: $\mathbf{w}=(w_1,w_2)^T$ is the weight (model parameter) vector, $\mathbf{x}=(x_1,x_2)^T$ is the input, and $b\in\mathbb{R}$ is a scalar. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]] The signed distance of any point $\mathbf{x}$ to the decision boundary is $\mathbf{w}^T\mathbf{x}+b$; the positive area has $\mathbf{w}^T\mathbf{x}+b>0$ and the negative area $\mathbf{w}^T\mathbf{x}+b<0$. [[COGS 118A Lecture 3 Slides.pdf#page=57|S57]] [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]

For $n$ features the same holds with $\mathbf{w}\in\mathbb{R}^n$, $\mathbf{x}\in\mathbb{R}^n$, $b\in\mathbb{R}$. The signed distance to the hyper-plane is $\mathbf{w}^T\mathbf{x}+b\equiv\langle\mathbf{w},\mathbf{x}\rangle+b\equiv\mathbf{w}\cdot\mathbf{x}+b$, with $>0$ above and $<0$ below the hyper-plane. [[COGS 118A Lecture 3 Slides.pdf#page=68|S68]]

### Notes about $\mathbf{w}$ and $b$

1. The value (including direction) of $\mathbf{w}$ and of $b$ are learned during the training stage, covered in future lectures. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]
2. Once $\mathbf{w}$ and $b$ are known for this linear classifier, the decision boundary is fully decided. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]
3. If only the decision boundary is given, $\mathbf{w}$ and $b$ are not fully decided: the direction and magnitude of $\mathbf{w}$ can change together with $b$. You still get a sense of what the classifier looks like. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]

### What the bias does

When $b=0$ the boundary $\mathbf{w}^T\mathbf{x}=0$ always goes through the origin. [[COGS 118A Lecture 3 Slides.pdf#page=59|S59]] When $b>0$ the boundary is moved along the opposite direction of $\mathbf{w}$; when $b<0$ it is moved along the same direction of $\mathbf{w}$, and the shift is $|b|$. [[COGS 118A Lecture 3 Slides.pdf#page=59|S59]] The sign of $b$ depends on $\mathbf{w}$ too. [[COGS 118A Lecture 3 Slides.pdf#page=64|S64]]

> [!warning] Common confusion
> $\mathbf{w}$ itself is not the decision boundary. $\mathbf{w}$ lies along the normal direction, orthogonal to the boundary. [[COGS 118A Lecture 3 Slides.pdf#page=62|S62]]

### Typical examples

The examples assume $\mathbf{w}$ is normalized, $\|\mathbf{w}\|_2=\sqrt{w_1^2+w_2^2}=1$. [[COGS 118A Lecture 3 Slides.pdf#page=60|S60]]

| $\mathbf{w}$ | $b$ [[COGS 118A Lecture 3 Slides.pdf#page=60\|S60]] | Boundary | Positive area |
| --- | --- | --- | --- |
| $(0,1)^T$ | $0$ | $x_2=0$ [[COGS 118A Lecture 3 Slides.pdf#page=60\|S60]] | $x_2>0$ [[COGS 118A Lecture 3 Slides.pdf#page=60\|S60]] |
| $(0,1)^T$ | $-2$ | $x_2-2=0$ [[COGS 118A Lecture 3 Slides.pdf#page=60\|S60]] | $x_2-2>0$ [[COGS 118A Lecture 3 Slides.pdf#page=60\|S60]] |
| $(-1,0)^T$ | $0$ | $-x_1=0$ [[COGS 118A Lecture 3 Slides.pdf#page=63\|S63]] | $-x_1>0$ [[COGS 118A Lecture 3 Slides.pdf#page=63\|S63]] |
| $(-1,0)^T$ | $2$ | $-x_1+2=0$ [[COGS 118A Lecture 3 Slides.pdf#page=63\|S63]] | $-x_1+2>0$ [[COGS 118A Lecture 3 Slides.pdf#page=63\|S63]] |
| $(-1,1)^T$ | $0$ | $-x_1+x_2=0$ [[COGS 118A Lecture 3 Slides.pdf#page=66\|S66]] | $-x_1+x_2>0$ [[COGS 118A Lecture 3 Slides.pdf#page=66\|S66]] |
| $(-1,1)^T$ | $-1$ | $-x_1+x_2-1=0$ [[COGS 118A Lecture 3 Slides.pdf#page=66\|S66]] | $-x_1+x_2-1>0$ [[COGS 118A Lecture 3 Slides.pdf#page=66\|S66]] |

In each example the positive area is on the side $\mathbf{w}$ points to. [[COGS 118A Lecture 3 Slides.pdf#page=66|S66]] The box for the last pair of examples does not restate the unit-length assumption. [[COGS 118A Lecture 3 Slides.pdf#page=66|S66]]

### Take-home message

Any sample on the decision boundary receives a classification decision that is equally positive and negative. The boundary of a linear classifier is a hyper-plane. $\mathbf{w}$ is along the normal direction of the boundary, pointing to the positive samples. The bias $b$ is the translation (shift) of the boundary. [[COGS 118A Lecture 3 Slides.pdf#page=67|S67]] Also, for a linear model the boundary is a line or hyper-plane depending on the dimension of the data. [[COGS 118A Lecture 3 Slides.pdf#page=62|S62]]

## Know for the exam

- [ ] Explain the difference between supervised learning (classification) and clustering, including why clustering results are not unique. [[COGS 118A Lecture 3 Slides.pdf#page=3|S3]] [[COGS 118A Lecture 3 Slides.pdf#page=5|S5]] [[COGS 118A Lecture 3 Slides.pdf#page=6|S6]]
- [ ] Name the three key variables $\mathbf{x}$, $y\in\{-1,+1\}$ and $W$. [[COGS 118A Lecture 3 Slides.pdf#page=19|S19]]
- [ ] List the three typical feature types and give an example of each. [[COGS 118A Lecture 3 Slides.pdf#page=20|S20]]
- [ ] Turn an image of $n$ by $m$ pixels into a vector. **(instructor emphasis)** [[COGS 118A Lecture 3 Slides.pdf#page=12|S12]] %%T¶35%%
- [ ] One-hot encode a categorical feature, including soft values, and explain why coding categories as 1, 2, 3 is wrong. **(instructor emphasis)** [[COGS 118A Lecture 3 Slides.pdf#page=27|S27]] [[COGS 118A Lecture 3 Slides.pdf#page=28|S28]] %%T¶127%% %%T¶128%%
- [ ] State the cost of one-hot encoding (higher dimension) and why a canonical numerical representation lets algorithms be modular, generic and scalable; know that faster prediction at testing time was the false option. [[COGS 118A Lecture 3 Slides.pdf#page=22|S22]] [[COGS 118A Lecture 3 Slides.pdf#page=29|S29]] %%T¶114%%
- [ ] Say what embeddings (Word2Vec, BERT, GPT) are for and describe the man:woman :: king:? analogy. [[COGS 118A Lecture 3 Slides.pdf#page=30|S30]] [[COGS 118A Lecture 3 Slides.pdf#page=33|S33]]
- [ ] Write the decision boundary $\mathbf{w}^T\mathbf{x}+b=0$ and the classifier $y=\mathrm{sign}(\mathbf{w}\cdot\mathbf{x}+b)$. [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]
- [ ] Interpret $\mathbf{w}^T\mathbf{x}+b$ as a signed distance and explain its sign through $\|\mathbf{w}\|\cdot\|\mathbf{x}\|\cdot\cos\theta$. **(billed as "arguably the most important concept in machine learning")** [[COGS 118A Lecture 3 Slides.pdf#page=48|S48]] [[COGS 118A Lecture 3 Slides.pdf#page=50|S50]] [[COGS 118A Lecture 3 Slides.pdf#page=55|S55]]
- [ ] Explain that $\mathbf{w}$ is normal to the boundary and points to the positive samples, and that $b$ shifts the boundary (opposite to $\mathbf{w}$ for $b>0$, along $\mathbf{w}$ for $b<0$). [[COGS 118A Lecture 3 Slides.pdf#page=59|S59]] [[COGS 118A Lecture 3 Slides.pdf#page=67|S67]]
- [ ] Given $\mathbf{w}$ and $b$, find the boundary and the positive area (the typical examples). [[COGS 118A Lecture 3 Slides.pdf#page=60|S60]] [[COGS 118A Lecture 3 Slides.pdf#page=63|S63]] [[COGS 118A Lecture 3 Slides.pdf#page=66|S66]]
