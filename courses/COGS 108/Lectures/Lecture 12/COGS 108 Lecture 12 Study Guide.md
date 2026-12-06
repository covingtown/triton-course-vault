# COGS 108 Lecture 12: Classification Algorithms

## What this lecture is about

The material tours the main classification algorithms (k-nearest neighbors, support vector machines, logistic regression, decision trees), then the two unsupervised tasks (clustering and dimensionality reduction), then neural networks and the deep-learning models built from them. It closes with the vocabulary you need to talk about a model: algorithm, solver, hyperparameters and parameters. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32|S32]])

## Starting point: regression and the fit-complexity trade-off

Regression predicts a number. The traffic-jam example fits travel time against the current hour, once with a straight line and once with a polynomial curve that bends to follow the data. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=2|S2]])

> [!figure] Scatterplots: predicting traffic jams with a linear and a polynomial fit
> Both panels plot travel time against the current hour (4:00 to 24:00) with a cloud of points. The linear panel draws one rising straight line; the polynomial panel draws a wavy curve that follows the bumps in the points. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=2|S2]])

A model that is too flexible is overfit, one that is too simple is underfit, and the goal is the best fit between them. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=4|S4]])

> [!figure] Curve-fit plots and an error curve: overfit, best fit, underfit
> Three regression fits to the same points: a jagged curve that chases every point (overfit), a smooth gentle curve (labelled "Best fit?"), and a nearly straight line (underfit). Below, training error keeps falling as model "complexity" grows, while test error falls and then rises again; the lowest point of the test-error curve is marked "Best Fit", with underfitting to its left and overfitting to its right. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=4|S4]])

On the error curve, training error keeps falling as complexity grows, but past the best-fit point test error rises ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=4|S4]]). The same curve is repeated beside the nearest-neighbor boundaries ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=6|S6]]).

## K-nearest neighbors

To classify a new example, look at the closest labeled points and let them vote. A new example sits among red stars (Class A) and green triangles (Class B). The dashed inner circle, K=3, and the outer circle, K=7, mark how many neighbors are consulted. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=5|S5]])

> [!figure] Scatterplot: classifying a new example with K=3 and K=7
> Red stars (Class A) and green triangles (Class B) on X and Y axes, with a yellow "?" marking the new example. Two dashed circles around it are labelled K=3 and K=7, showing which neighbors count for each choice of K. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=5|S5]])

A 1-nearest-neighbor classifier produces a jagged decision boundary full of small islands around individual points, while a 15-nearest-neighbor classifier produces a much smoother boundary. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=6|S6]])

> [!figure] Decision-boundary plots: 15-nearest-neighbor against 1-nearest-neighbor
> The same orange and blue points are shown twice. With 15 neighbors one smooth boundary separates the two colors; with 1 neighbor the boundary is jagged and wraps tiny regions around single points. The training/test error curve from S4 is repeated underneath. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=6|S6]])

> [!warning] Common confusion
> Don't read K=15 as simply better or worse than K=1: the two give a smooth and a jagged boundary on the same points. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=6|S6]])

## Support vector machines

A support vector machine (SVM) draws the line that separates two classes with the widest possible gap. The data points that sit on the edge of that gap are the support points. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=7|S7]])

> [!definition]
> **Margin M**: the width of the gap between the two classes. An SVM finds the support data points that maximize the margin M. The separating line is $\mathbf{w}^T\mathbf{x} = 0$ and the two edges of the margin are $\mathbf{w}^T\mathbf{x} = +1$ and $\mathbf{w}^T\mathbf{x} = -1$. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=7|S7]])

Here $\mathbf{w}$ and $\mathbf{x}$ are not named beyond the line equations and the plotted points, and neither is defined further in lecture. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=7|S7]])

> [!figure] Scatterplot: an SVM margin between red and yellow points
> Red points sit in the upper left and yellow points in the lower right. A solid line is $\mathbf{w}^T\mathbf{x} = 0$, with dotted lines at $\mathbf{w}^T\mathbf{x} = +1$ and $\mathbf{w}^T\mathbf{x} = -1$ on either side; a double arrow marks the margin M between the dotted lines, and three blue stars mark the support points. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=7|S7]])

### Hard margin versus soft margin

A hard margin allows (almost) no points inside the gap, and the gap ends up narrow. A soft margin tolerates points inside the gap, which gives a wider margin and many more support points. The contrast is C = 10.0 for the hard margin and C = 0.1 for the soft margin. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]])

> [!figure] Scatterplots: hard margin (C = 10.0) against soft margin (C = 0.1)
> The same two clouds of points (classes 0 and 1) are separated by a narrow band in the hard-margin panel, with only a few circled support points. In the soft-margin panel the band is much wider and many more points are circled. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]])

The SVM minimizes this quantity ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]]):

$$\text{Find: } \arg\min_{\mathbf{w}} \frac{1}{2}\|\mathbf{w}\|^2 + C \times \sum_{i=1}^{n}\left(1 - y_i \times (\mathbf{w}^T\mathbf{x}_i + b)\right)_+$$
([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]])

The symbols $\mathbf{w}$, $C$, $y_i$, $\mathbf{x}_i$, $b$ and $n$ are not defined in lecture. C is the knob that appears in the contrast between the hard-margin (C = 10.0) and soft-margin (C = 0.1) panels. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]])

### Kernels: separating what a line cannot

Some data cannot be split by a straight line ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=9|S9]]). Here one class forms a ring around the other. Mapping every point $\mathbf{x}$ into a higher-dimensional space with

$$\phi(\mathbf{x}) = \left[x_1,\; x_2,\; x_1 \cdot x_2 + x_1^2 \cdot x_2^2\right]$$
([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=9|S9]])

lifts the points into 3D, where the inner class sits flat near the floor and the outer ring floats above it. More generally this is the polynomial kernel. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=9|S9]])

Here $x_1$ and $x_2$ are the two original features and $\phi$ is the mapping into three dimensions; the third coordinate is plotted as $\phi(\mathbf{x})_3$. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=9|S9]])

> [!figure] Scatterplot and 3D plot: a ring of points lifted into three dimensions
> On the left, blue points (class 0) form a ring around a tight cluster of orange points (class 1) in the x1-x2 plane. On the right the same points are plotted after the mapping: the orange cluster stays near zero on the vertical axis $\phi(\mathbf{x})_3$ while the blue ring sits higher. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=9|S9]])

Two points, $\mathbf{x}$ and $\mathbf{x}'$, are marked in both the original and the lifted space. Not explained in lecture. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=10|S10]])

## Linear versus non-linear classifiers

The classifiers sort into two families that trade complexity against power. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=12|S12]])

| | Examples | Trade-off |
| --- | --- | --- |
| Linear | Logistic regression; "linear kernel" SVM | Lower complexity, less over fitting, less power ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=12\|S12]]) |
| Non-linear | K-nearest neighbors; "RBF kernel" SVM | Higher complexity, more over fitting, more power ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=12\|S12]]) |

A grid from scikit-learn compares the families on three small datasets ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=11|S11]]). The number printed in the corner of each panel is that classifier's score on the dataset. The linear-SVM column is labeled "Logistic regression" at the top. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=11|S11]])

| Dataset (row) | Nearest Neighbors | Linear SVM | RBF SVM | Gaussian Process | Decision Tree | Random Forest | Neural Net |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (two interleaved crescents) | .97 | .88 | .97 | .97 | .95 | .95 | .90 |
| 2 (one class inside a ring of the other) | .93 | .40 | .88 | .90 | .80 | .85 | .90 |
| 3 (two roughly side-by-side groups) | .93 | .93 | .95 | .93 | .95 | .95 | .95 |

The numbers are copied from [[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=11|S11]]. The row descriptions are of the input-data panels in the figure.

> [!figure] Grid of decision-boundary plots: eight classifiers on three datasets
> Each row is one dataset (input panel at left); each column colors the plane by what that classifier predicts. The linear SVM draws straight bands and scores .40 on the second dataset, where one class sits inside a ring of the other, while the other classifiers draw curved or boxy regions and score .80 to .93 there. The decision tree and random forest regions are made of rectangles. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=11|S11]])

## Decision trees

Decision trees are machine learning that humans can read. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=13|S13]])

- Each node is an if-then statement, visualizable as a decision boundary perpendicular to one axis in the data space. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=13|S13]])
- Nodes are arranged in a tree structure.
- The axis and its threshold are found by exhaustive search for the choice that minimizes the impurity of the nodes after the split. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=13|S13]])
- A tree is a collection of rules and can be read by humans. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=13|S13]])

The "give a loan?" tree makes that concrete:

```mermaid
flowchart TD
    A["CREDIT HISTORY"] -- bad --> B["HAVE A PLEDGE"]
    A -- good --> C["HAVE A DEBT > $1000"]
    B -- no --> D["NOPE"]
    B -- yes --> E["GUARANTORS?"]
    E -- yes --> F["YES"]
    E -- no --> G["NOPE"]
    C -- no --> H["YES"]
    C -- yes --> I["NOPE"]
```

([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=13|S13]])

A second, interactive example sorts fruit by tree splits on Diameter and Height (apple, cherry, oak), alongside a plot of the resulting rectangular regions. Impurity is quantified with entropy: a node holding several classes is impure, and a node with only one class is pure. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=14|S14]])

> [!figure] Tree diagram, scatterplot and entropy curve: an interactive decision-tree demo
> A small tree splits first on Diameter ≤ 0.45, then on Height and Diameter again, ending in the leaves cherry, oak and apple. Beside it a scatterplot of Diameter against Height is divided into rectangles, one per leaf. An inset curve shows entropy peaking at 1.000 when a node holds 3 positive and 3 negative examples. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=14|S14]])

## Unsupervised learning

Unsupervised learning takes unlabeled examples and finds structure on its own. Two tasks are named: clustering, which works with categorical variables, and dimensionality reduction, which works with continuous variables. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=15|S15]])

> [!figure] Cartoon characters grouped, and UMAP and t-SNE embeddings of a 3D Swiss roll
> A mix of cartoon characters goes into "Unsupervised Learning" and comes out as three groups. Below, a 3D Swiss-roll dataset is flattened by UMAP (varying min_dist) and a t-SNE variant (varying q), giving visibly different pictures as the setting changes. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=15|S15]])

### Dimensionality reduction

Dimensionality reduction assembles specific features into more high-level ones It is used for recommender systems, visualizations, topic modeling and similar document search, fake-image analysis and risk management. Popular algorithms: principal component analysis (PCA), singular value decomposition (SVD), latent Dirichlet allocation (LDA), latent semantic analysis (LSA, pLSA, GLSA) and t-SNE (for visualization). ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=16|S16]])

The warning to take away: modern dimensionality-reduction algorithms have hyperparameters that can make you think patterns are there when they really aren't, and vice versa. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=17|S17]]) In the S15 picture, changing min_dist or q changes the shapes you see ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=15|S15]]).

> [!warning] Common confusion
> A clear pattern in a t-SNE or UMAP plot is not proof that the pattern exists in the data. Check how the picture changes with the hyperparameters. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=17|S17]])

### Clustering

Clustering divides objects based on unknown features; the machine chooses the best way It is used for market segmentation (types of customers, loyalty), merging close points on a map, image compression, analyzing and labeling new data, and detecting abnormal behavior. Popular algorithms: K-means clustering, Mean-Shift and DBSCAN. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=18|S18]])

K-means is illustrated by placing kebab kiosks in a city. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=19|S19]])

```mermaid
flowchart TD
    A["1. Put kebab kiosks in random places in city"] --> B["2. Watch how buyers choose the nearest one"]
    B --> C["3. Move kiosks closer to the centers of their popularity"]
    C --> D["4. Watch and move again"]
    D --> E["5. Repeat a million times"]
    E --> F["6. Done! You're god of kebabs!"]
```

([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=19|S19]])

The kiosks are the cluster centers and each buyer joins the nearest kiosk ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=19|S19]]).

## Supervised or unsupervised? A prompt-style question

Suppose you want to predict someone's emotion from an image; how would you approach it with machine learning? The options are supervised regression, supervised classification, unsupervised dimensionality reduction, unsupervised clustering, or unsupervised neural network. No answer is marked. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=20|S20]])

The face-emotion example later in the deck (surprise, happy, sad, angry) shows emotion as a label set. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=28|S28]])

## Neural networks

### The neuron

A biological neuron receives signals at its synapses and, when triggered, sends a signal along its axon. The mathematical neuron abstracts this: it takes inputs $x_1$, $x_2$, $x_3$ and a constant $+1$, and produces an output $h_{w,b}(x)$. It is either on or off based on the sum of its inputs. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=21|S21]])

> [!figure] Diagrams: a biological neuron next to a mathematical neuron
> Left, a labeled drawing of a neuron (dendrites, cell body, nucleus, axon hillock, axon, myelin sheath, synaptic terminals, synapse) passing a signal to a postsynaptic cell. Right, three inputs and a +1 bias feeding one circle that outputs $h_{w,b}(x)$. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=21|S21]])

Weights tell the neuron to respond more to one input and less to another. Weights are adjusted during training, and that is how the network learns. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=22|S22]])

> [!example] Worked example
> Three inputs, 10, 7 and 3, arrive with weights 0.5, 1.0 and 0.1. The neuron computes 10 x 0.5 + 7 x 1.0 + 3 x 0.1 = 12.3. It asks whether the sum is greater than 10, and since 12.3 is greater than 10 it outputs 1 (YES). ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=22|S22]])

### Layers

Many neurons arranged in an input layer, a hidden layer and an output layer form a network. The labeled diagram is flagged as "mostly unhelpful," and you will likely see it again. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=23|S23]])

> [!figure] Network diagram: input, hidden and output layers
> Six input nodes, eight hidden nodes and four output nodes, with every node joined to every node in the next layer. Weights are labeled $w_{ij}$ and $w'_{jk}$, and the output is compared with the target. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=23|S23]])

A multilayer perceptron (MLP) applies this to a handwritten digit: each pixel is one input, two hidden layers follow, and there are ten outputs labeled 0 to 9. The output node for 4 lights up, so the network answers "4". ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=25|S25]])

### Convolutional neural networks

Older image pipelines labeled features by hand: original image, then preliminary processing, then hand-crafted features, then a neural network, then a result such as "cat." ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=26|S26]])

```mermaid
flowchart LR
    A["Original image"] --> B["Preliminary processing"] --> C["Hand-crafted features"] --> D["Neural Network"] --> E["Result"]
```

A convolutional neural network (CNN) avoids the manual feature step. The network itself learns how to build important features from simple lines (convolution kernels), and a final perceptron finds the important features specific to a cat. CNNs are used for searching for objects in photos and videos, face recognition, style transfer, generating and enhancing images, and effects like slow-mo and improving image quality; they are used in all cases that involve pictures and videos. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=27|S27]])

An earlier slide shows the same idea as a layered picture: an image of a car passes through layers whose learned feature patches are shown above each stage, ending in the label "Audi A7". ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=24|S24]])

> [!figure] Photo and layer diagram: a CNN labels a car "Audi A7"
> A car photo at the top, three panels of learned feature patches above successive layers of nodes, and the label "Audi A7" at the output. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=24|S24]])

The face-classification example labels four faces with emotions: surprise, happy, sad and angry. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=28|S28]])

### Transformers

Transformers train a foundation model on many kinds of data (text, images, speech, structured data, 3D signals), then adapt it to tasks such as question answering, sentiment analysis, information extraction, image captioning, object recognition and instruction following. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=29|S29]])

```mermaid
flowchart LR
    A["Data: text, images, speech, structured data, 3D signals"] -- Training --> B["Foundation Model"]
    B -- Adaptation --> C["Tasks: question answering, sentiment analysis, information extraction, image captioning, object recognition, instruction following"]
```

([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=29|S29]])

The architecture has an encoder and a decoder. The encoder stacks self-attention and a feed-forward layer; the decoder stacks self-attention, encoder-decoder attention and a feed-forward layer. The example translates the French input Je suis étudiant into the English output I am a student. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=30|S30]])

```mermaid
flowchart LR
    I["INPUT: Je suis étudiant"] --> E1["ENCODER: Self-Attention, then Feed Forward"]
    E1 --> D1["DECODER: Self-Attention, then Encoder-Decoder Attention, then Feed Forward"]
    D1 --> O["OUTPUT: I am a student"]
```

([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=30|S30]])

Much of deep learning's success comes from semi-supervised tricks that avoid large hand-labeled datasets. The masked language model (Masked LM) is the example: mask out k% of the input words and then predict the masked words, always using k = 15. In the sentence with two [MASK] tokens (the man went to the store to buy a gallon of milk) the masked words are "store" and "gallon". Too little masking is too expensive to train; too much masking leaves not enough context. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=31|S31]])

## ML jargon

The model is the algorithm plus hyperparameters; parameters are the result of training the model. ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32|S32]])

| Term | Meaning |
| --- | --- |
| Algorithm | Some math to optimally solve a problem given some training data ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32\|S32]]) |
| Solver | The software implementation or approximation of the math; many different ways to get the job done ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32\|S32]]) |
| Hyperparameters | Knobs and dials that affect how the algorithm solves the problem; the solver is one such ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32\|S32]]) |
| Parameters | The solution to the optimization problem being solved on the training data ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32\|S32]]) |

> [!warning] Common confusion
> Hyperparameters are knobs that affect how the algorithm solves the problem; parameters are the solution found on the training data ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32|S32]]). Examples of knobs shown elsewhere: K ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=6|S6]]), C ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]]), min_dist and q ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=15|S15]]).

## Know for the exam

- [ ] Explain overfit, best fit and underfit, and read the training-error and test-error curves against model complexity ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=4|S4]])
- [ ] Classify a new point with K-nearest neighbors and say how K=1 differs from K=15 ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=5|S5]], [[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=6|S6]])
- [ ] Describe an SVM's margin, support points, and the effect of a hard versus soft margin ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=8|S8]])
- [ ] Explain why a kernel helps when classes are not linearly separable ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=9|S9]])
- [ ] Sort the classifiers into linear (logistic regression, linear-kernel SVM) and non-linear (K-nearest neighbors, RBF-kernel SVM) and state the trade-off ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=12|S12]])
- [ ] Read a decision tree as a set of if-then rules and say how each split is chosen ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=13|S13]])
- [ ] Name the two unsupervised tasks, with an example algorithm for each, and give the t-SNE/UMAP caution ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=16|S16]], [[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=18|S18]], [[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=17|S17]])
- [ ] Compute a single neuron's output from inputs and weights ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=22|S22]])
- [ ] Say what a CNN does that older pipelines did by hand ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=27|S27]])
- [ ] Define algorithm, solver, hyperparameters and parameters ([[COGS 108 Lecture 12 Slides - Classification Algorithms.pdf#page=32|S32]])
