# COGS 108 Lecture 11: ML Overview

## What this lecture is about

Machine learning is the toolbox for predictive analysis: using the data you have now to make predictions about the future ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=4|S4]]). ML sits inside AI and has a few main families; the usual recipe is to partition the data, select features, select a model, and assess it ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=7|S7]]). Then comes a tour of classifiers (k-nearest neighbors, support vector machines, logistic regression, decision trees) and fit against complexity for regression and k-nearest neighbors.

## Why ML: a predictive question

Consider detecting whether credit card charges are fraudulent. The data science question is whether the time, location and price of a charge can predict that the charge is fraudulent, and the type of analysis is predictive analysis ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=3|S3]]).

Statistical approaches care more about the model accurately reflecting the process than about nailing the predictions. Predictive analysis flips the priority: train a model on data, then predict. Machine learning approaches are used for predictive analysis ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=4|S4]]).

## Where ML sits

> [!figure] Nested outlines: AI, machine learning, neural nets, deep learning
> Four nested regions. Artificial intelligence contains machine learning; machine learning contains neural nets (the machine learning region also holds dozens of different ML methods outside the neural nets region); neural nets contain deep learning. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=5|S5]])

```mermaid
flowchart TD
    AI["Artificial Intelligence"] --> ML["Machine Learning"]
    ML --> NN["Neural Nets"]
    NN --> DL["Deep Learning"]
```
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=5|S5]]

The main types of machine learning, each with the situation that calls for it ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=6|S6]]):

| Type | When it fits |
| --- | --- |
| Classical ML | Simple data, clear features |
| Ensembles | When quality is a real problem |
| Neural networks and deep learning | Complicated data, unclear features, belief in a miracle ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=6\|S6]]) |
| Reinforcement learning | No data, but we have an environment to interact with ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=6\|S6]]) |

Ensembles and neural networks are labeled "eternal competitors" ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=6\|S6]]). Classical ML is the boxed branch ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=6|S6]]).

## The ML recipe

The usual ingredients are data partitioning, feature selection, model selection and model assessment ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=7|S7]]). The question is "Drowning in data? Limited data?" ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=8|S8]]).

## Data partitioning

### Two sets, with lots of data

Split all the data into a **training set**, the data used to build your model, and a **test set**, used to assess how good the final model is. How well the model does on the test set measures generalization, its performance on new data ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=9|S9]]).

### Three sets: validation

Adding a **validation set** lets you find the best version of your model. It is used to fine-tune the model to increase prediction accuracy: hyper-parameter tuning, feature selection and model selection ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=10|S10]]). The test set stays reserved for the final assessment of generalization ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=10|S10]]).

Typical sizes: the training set is the biggest chunk, 50-80%; the validation set is smaller, 10-25%; the test set is smaller, 10-25% ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=12|S12]]).

> [!definition] Training, validation and test sets
> Training set: data used to build your model. Validation set: data used to fine-tune the model (hyper-parameters, features, model choice). Test set: data used to assess how good the final model is, that is, how well it generalizes. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=10|S10]])

### Selecting a model by validation

Suppose the ML model has a hyper-parameter k taking values from 1 to 4 ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=11|S11]]). The procedure:

```mermaid
flowchart TD
    A["training set"] -->|"k=1"| V["validation set"]
    A -->|"k=2"| V
    A -->|"k=3"| V
    A -->|"k=4"| V
    V --> T["test set"]
```
Beside the arrows: "Pick the model that performs best on validation data…"; "Now retrain that k-value on a combo of training set + validation set"; "And evaluate its future performance level on the test set".
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=11|S11]]

1. Train one model per k on the training set.
2. Pick the model that performs best on the validation data.
3. Retrain that k-value on the training set plus validation set combined.
4. Evaluate its future performance on the test set.

The test set is used only in step 4 ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=11|S11]]).

### Cross validation, when you don't have huge data

With limited data, split the data into five folds and rotate which fold is held out ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=13|S13]]):

| | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Fold 5 |
| --- | --- | --- | --- | --- | --- |
| Split 1 | Hold out | Training set | Training set | Training set | Training set |
| Split 2 | Training set | Hold out | Training set | Training set | Training set |
| Split 3 | Training set | Training set | Hold out | Training set | Training set |
| Split 4 | Training set | Training set | Training set | Hold out | Training set |
| Split 5 | Training set | Training set | Training set | Training set | Hold out |

Use the mean of the hold out set performances to estimate either test or validation error ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=13|S13]]).

## Feature selection

Features are the columns of the data table. Elephant height data are likely not predictive of US elections ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=15|S15]]); previous elections, voting district demographics and voter information are likely predictive of US election outcomes ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=16|S16]]).

> [!figure] Diagram: elephant height does not predict US elections
> An elephant icon with an arrow to a map of the US, the arrow crossed out, annotated "elephant height data are likely not predictive of US elections". ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=15|S15]])

> [!figure] Diagram: a data table pointing to the US map
> A table whose columns are labeled previous elections, voting district demographics and voter information, with an arrow to the US map, annotated "these data are likely predictive of US election outcomes". ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=16|S16]])

Feature selection determines which variables are most predictive and includes them in the model ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=17|S17]]).

> [!warning] Common confusion
> Variables that predict accurately exploit the relationship between the variables, but this does NOT mean that one causes the other. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=18|S18]])

Feature selection uses the same validation machinery as hyper-parameter tuning. Train the model on different subsets of the data columns, C (for example C=[1,2], C=[1,3], C=[1,4], …), pick the subset that performs best on validation data, retrain that column subset on training plus validation, and evaluate its future performance on the test set ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=19|S19]]).

## Families of machine learning

> [!figure] Concept map: the branches of machine learning
> A map with Machine Learning at the center and branches for classical learning, reinforcement learning, ensemble methods, and neural nets and deep learning. Classical learning, the boxed part, splits into unsupervised (clustering, pattern search, dimension reduction) and supervised (classification, regression), with algorithm names listed beside each. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=20|S20]])

Two modes of machine learning ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=21|S21]]):

- Supervised: you give examples, and the computer learns from them.
- Unsupervised: the computer determines how to classify based on properties within the data ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=21|S21]]).

```mermaid
flowchart TD
    ML["Machine learning approaches"] --> SUP["Supervised learning"]
    ML --> UNS["Unsupervised learning"]
    SUP --> C1["Classification: categorical variables"]
    SUP --> R1["Regression: continuous variables"]
    UNS --> C2["Clustering: categorical variables"]
    UNS --> D2["Dim Red: continuous variables"]
```
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=23|S23]]

| | Regression | Classification |
| --- | --- | --- |
| Predicts | continuous variable | categorical variable |
| Example uses | Stock price forecasts; demand and sales volume analysis; medical diagnosis; any number-time correlations ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=22\|S22]]) | Spam filtering; language detection; a search of similar documents; sentiment analysis; recognition of handwritten characters and numbers; fraud detection |
| Popular algorithms | Linear and Polynomial regressions | Naive Bayes, Decision Tree, Logistic Regression, K-Nearest Neighbours, Support Vector Machine ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=22\|S22]]) |

([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=22\|S22]])

Regression draws a line through the dots ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=22|S22]]). Classification splits objects based on an attribute known beforehand, such as separating socks by color, documents by language, or music by genre ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=22|S22]]).

## Regression and the fit trade-off

> [!figure] Scatterplots: predicting traffic jams, linear against polynomial
> Travel time against current hour (4:00 to 24:00). A straight line is fit to the scattered points on the left, and a wavy polynomial curve on the right. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=24|S24]])

A regression can be linear or polynomial ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=24|S24]]). 

> [!figure] Curve-fit plots and error curves: overfit, best fit and underfit
> Three regression fits to the same points: a wiggly curve that chases every point (overfit), a smooth curve (best fit?), and a straight line (underfit). Below, an error-against-model-complexity chart: training error keeps falling as complexity grows, while test error falls and then rises again; the best fit sits where test error bottoms out, with underfitting to its left and overfitting to its right. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=26|S26]])

Training error keeps decreasing with complexity, but test error turns upward once the model overfits ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=26|S26]]). The test set assesses how good the final model is ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=10|S10]]).

## Classifiers

### K-nearest neighbors

In the example the new point has Class A (red stars) and Class B (green triangles) around it, and the circles for K=3 and K=7 show how many neighbors count ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=27|S27]]).

> [!figure] Scatterplot: classifying a new example with K=3 and K=7
> Red stars (Class A) and green triangles (Class B) on X and Y axes, with a yellow question mark for the new example and two dashed circles marked K=3 and K=7. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=27|S27]])

> [!figure] Decision-boundary plots: 15-nearest and 1-nearest neighbor classifiers
> The 15-nearest neighbor boundary is smoother, though stepped; the 1-nearest neighbor boundary is jagged and carves small islands around individual points. The error-against-complexity chart from [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=28|S28]] sits below. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=28|S28]])

A small k gives a jagged boundary (more complex, overfitting side); a large k gives a smooth one ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=28|S28]]). Not explained in text: the link between k and the complexity axis is shown only by the figure.

### Support vector machines

Support Vector Machines find the support data points that maximize the margin M ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=29|S29]]). Three lines are marked:

$$\mathbf{w}^T\mathbf{x} = +1,\quad \mathbf{w}^T\mathbf{x} = 0,\quad \mathbf{w}^T\mathbf{x} = -1$$
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=29|S29]]

The middle line, $\mathbf{w}^T\mathbf{x} = 0$, is the middle line; the other two bound the margin M, and the starred points on them are the support points ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=29|S29]]). The symbols $\mathbf{w}$ and $\mathbf{x}$ are not defined in the materials.

> [!figure] Scatterplot: SVM with margin M
> Red and yellow points separated by a solid line with two dotted lines on either side, the margin M between them, and three starred points touching the dotted lines. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=29|S29]])

**Hard and soft margin.** A hard margin (C = 10.0 in the example) gives a narrow margin with few circled support points; a soft margin (C = 0.1) gives a wide margin with many circled points ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=30|S30]]). The objective is:

$$\arg\min_{\mathbf{w}} \frac{1}{2}||\mathbf{w}||^2 + C \times \sum_{i=1}^{n}(1 - y_i \times (\mathbf{w}^T\mathbf{x}_i + b))_+$$
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=30|S30]]

The panels are titled C = 10.0 (hard margin) and C = 0.1 (soft margin) ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=30|S30]]). The symbols $y_i$, $\mathbf{x}_i$, $b$ and $n$ are not defined in the materials.

**Kernels.** ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=31|S31]]) When classes can't be separated by a line in the original space (one class ringed around the other), map the points into three dimensions. The mapping is

$$\phi(\mathbf{x}) = \left[x_1,\ x_2,\ x_1 \cdot x_2 + x_1^2 \cdot x_2^2\right]$$
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=31|S31]]

and more generally this is the polynomial kernel ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=31|S31]]). Here $x_1$ and $x_2$ are the two original features, and $\phi(\mathbf{x})$ is the new three-coordinate point.

> [!figure] Scatterplots: a ring of points around a center cluster, before and after the mapping
> In the original x1, x2 plane, class 1 (orange) sits in the middle and class 0 (blue) forms a ring around it. After the mapping, in a 3D plot with $\phi(\mathbf{x})_3$ as the vertical axis, the ring lifts above the cluster. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=31|S31]])

Two points x and x′ are marked in both the original plane and the mapped 3D space ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=32|S32]]). Not explained in text: what the figure is meant to show.

### Logistic regression and classifier comparison

> [!figure] Grid of decision-boundary plots: classifier comparison on three datasets
> Rows are three datasets and columns are classifiers: an Input data column, then Nearest Neighbors, Linear SVM, RBF SVM, Gaussian Process, Decision Tree, Random Forest and Neural Net, with a test score printed in each panel. Linear SVM boundaries are straight; Decision Tree and Random Forest boundaries are axis-aligned steps; the others curve. ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=33|S33]])

For example, on the second dataset the Linear SVM scores .40 against .93 for Nearest Neighbors and .88 for the RBF SVM ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=33|S33]]). Logistic regression appears only as a label.

### Linear versus non-linear

| | Linear | Non-linear |
| --- | --- | --- |
| Complexity | Lower | Higher |
| Overfitting | Less | More |
| Power | Less | More |
| Examples | Logistic regression; "Linear kernel" SVM | K-nearest Neighbors; "RBF kernel" SVM |

([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=34\|S34]])

### Decision trees

A decision tree classifies by asking a sequence of questions about the features ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=35|S35]]). The loan example:

```mermaid
flowchart TD
    A["CREDIT HISTORY"] -->|bad| B["HAVE A PLEDGE"]
    A -->|good| C["HAVE A DEBT > $1000"]
    B -->|no| N1["NOPE"]
    B -->|yes| G["GUARANTORS?"]
    G -->|yes| Y1["YES"]
    G -->|no| N2["NOPE"]
    C -->|no| Y2["YES"]
    C -->|yes| N3["NOPE"]
```
[[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=35|S35]]

## Know for the exam

- [ ] Say why a predictive question (fraud detection) calls for machine learning, and how it differs from the statistical priority of reflecting the process ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=3|S3]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=4|S4]]).
- [ ] Place deep learning inside neural nets, inside ML, inside AI, and name the four main types of ML ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=5|S5]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=6|S6]]).
- [ ] List the four ingredients of the ML recipe ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=7|S7]]).
- [ ] Define training, validation and test sets, their jobs and typical sizes (50-80%, 10-25%, 10-25%) ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=10|S10]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=12|S12]]).
- [ ] Walk through selecting a model (k = 1 to 4) and a column subset, including the retrain on training plus validation and the single test-set evaluation ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=11|S11]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=19|S19]]).
- [ ] Explain 5-fold cross validation and what is averaged ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=13|S13]]).
- [ ] Explain why predictive features do not imply causation ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=18|S18]]).
- [ ] Contrast supervised and unsupervised learning, regression and classification, continuous and categorical variables ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=21|S21]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=23|S23]]).
- [ ] Recognize overfit, best fit and underfit, and describe training and test error against complexity ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=26|S26]]).
- [ ] Describe k-nearest neighbors, SVM margins (hard versus soft, kernels), and the linear versus non-linear trade-off ([[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=31|S31]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=27|S27]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=30|S30]], [[COGS 108 Lecture 11 Slides - ML Overview.pdf#page=34|S34]]).
