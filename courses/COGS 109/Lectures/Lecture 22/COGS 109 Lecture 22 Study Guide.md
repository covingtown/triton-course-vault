# COGS 109 Lecture 22: PCA (continued)

## What this lecture is about

Last time you saw what PCA is for. The mechanics of PCA come next: how PCs are actually found: each PC is a weighted sum of the variables, the best weights are eigenvectors of the covariance matrix, and the matching eigenvalues are the variances ([[COGS 109 Lecture 22 Slides.pdf#page=8|S8]], [[COGS 109 Lecture 22 Slides.pdf#page=13|S13]]). You then learn to measure how much variance each PC captures, decide how many PCs to keep, reconstruct the data from a few PCs, and use PCs as predictors in a regression ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]], [[COGS 109 Lecture 22 Slides.pdf#page=16|S16]], [[COGS 109 Lecture 22 Slides.pdf#page=17|S17]], [[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]).

## Recap: three facts about PC1

1. PC1 is the direction of maximum variance: it maximizes the spread of the projections of the data onto the line ([[COGS 109 Lecture 22 Slides.pdf#page=5|S5]]). %%T 5:40%%
2. PC1 is also the line closest to the data: it minimizes the perpendicular distance from each data point to the line ([[COGS 109 Lecture 22 Slides.pdf#page=5|S5]]). These two descriptions are equivalent. %%T 6:44%%
3. PC1 is not the linear regression line of $X_2$ vs. $X_1$ ([[COGS 109 Lecture 22 Slides.pdf#page=5|S5]]). No $Y$ is involved in PCA, and regression error is a vertical distance to the line, not a perpendicular one ([[COGS 109 Lecture 22 Slides.pdf#page=5|S5]]). %%T 7:38%%

> [!warning] Common confusion
> A PC line and a regression line can look alike on a scatterplot, but they minimize different distances (perpendicular vs. vertical) and PCA has no outcome variable ([[COGS 109 Lecture 22 Slides.pdf#page=5|S5]]). Remember: PC1 is not the linear regression line.

## Before you run PCA

The data matrix $D$ has $n$ observations (rows) and $p$ features (columns) ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]). Prepare it in this order:

1. Keep only quantitative variables; take out qualitative ones ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]). In the College data, that means dropping the Private column, and also any variable that could serve as an outcome. %%T 8:38%%
2. Standardize each column (mean = 0, standard deviation = 1) ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]). Variables can be on different scales, which is why this matters. %%T 9:04%%
3. Remove outliers and rows with missing data, or impute them ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]). The matrix must have no missing entries. %%T 9:14%%

The College example has $n = 776$ colleges (rows) and $p = 16$ variables (columns). The goal is to describe each college with a few PCs instead of 16 variables ([[COGS 109 Lecture 22 Slides.pdf#page=7|S7]]).

> [!example] Why scaling matters (reading)
> If you do PCA on unscaled variables, the variable with by far the highest variance dominates: in USArrests, the first loading vector put a very large loading on Assault because it had the highest variance ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=519&selection=325,0,325,75|ISLP p. 513]] %%q: the first principal component loading vector will have a very large loading%%).

## A PC is a weighted sum

Each PC is a weighted sum of the variables:

$$Z_1 = \phi_{11}X_1 + \phi_{21}X_2 + \cdots + \phi_{p1}X_p = \mathbf{X}\phi$$
Here $Z_1$ is the first PC (one score per college), $X_1,\dots,X_p$ are the variables, and $\phi_{11},\dots,\phi_{p1}$ are the loadings ([[COGS 109 Lecture 22 Slides.pdf#page=8|S8]]). The loadings are like dials you set, one per variable. Turning the dials gives a different $Z_1$ ([[COGS 109 Lecture 22 Slides.pdf#page=8|S8]]). %%T 11:01%%

The loadings come with a constraint: they are normalized so their sum of squares equals one ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=511&selection=249,2,251,36|ISLP p. 505]] %%q: We constrain the loadings so that their sum of squares is equal to one%%).

### Loadings vs. scores

In matrix form, $\mathbf{X}\phi_1 = Z_1$ ([[COGS 109 Lecture 22 Slides.pdf#page=9|S9]]). The sizes are $n \times p$ (776 × 16) for $\mathbf{X}$, $p \times 1$ for $\phi_1$ (one weight per variable, 16) and $n \times 1$ for $Z_1$ (one score per college, 776) ([[COGS 109 Lecture 22 Slides.pdf#page=9|S9]]).

| | Loadings | Scores |
|---|---|---|
| Describe | the variables | the colleges |
| How many | one per variable ($p$) | one per observation ($n$) ([[COGS 109 Lecture 22 Slides.pdf#page=9\|S9]]) |

Source for the table: [[COGS 109 Lecture 22 Slides.pdf#page=9\|S9]].

> [!warning] Common confusion
> Loadings: one per variable (16). Scores: one per college (776). Do not swap them ([[COGS 109 Lecture 22 Slides.pdf#page=9|S9]]). %%T 11:42%%

### The geometry of the dials

The dial is the direction the loading line points. Each college's score is its "shadow" (projection) on that line ([[COGS 109 Lecture 22 Slides.pdf#page=10|S10]]). PCA looks for the dial setting that makes the scores most spread out (largest variance) ([[COGS 109 Lecture 22 Slides.pdf#page=10|S10]]). PC2 uses the leftover variance that PC1 missed, and it is orthogonal to PC1 ([[COGS 109 Lecture 22 Slides.pdf#page=13|S13]]). %%T 16:00%%

## Finding the best loadings

The goal is to find the loadings $\phi$ (the "dials") that maximize the variance of $Z_1$, the spread of the PC scores ([[COGS 109 Lecture 22 Slides.pdf#page=11|S11]]):

$$\underset{\phi}{\text{maximize}}\ \mathrm{Var}(Z_1) = \mathrm{Var}(\mathbf{X}\phi) = \frac{1}{n-1}(\mathbf{X}\phi)^T(\mathbf{X}\phi) = \phi^T \frac{1}{n-1}\mathbf{X}^T\mathbf{X}\,\phi \quad \text{subject to}\ \phi^T\phi = 1$$
Here $\phi$ is the vector of loadings, $\mathbf{X}$ the standardized data matrix, $n$ the number of observations ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]), and $Z_1$ the PC1 scores ([[COGS 109 Lecture 22 Slides.pdf#page=11|S11]]).

The constraint $\phi^T\phi = 1$ limits the size of $\phi$. Without it you could keep increasing the values of $\phi$ to raise the variance of $Z_1$, so there would be no best answer ([[COGS 109 Lecture 22 Slides.pdf#page=11|S11]]). %%T 18:30%%

The middle of the expression contains a familiar object:

$$C = \frac{1}{n-1}\mathbf{X}^T\mathbf{X}$$
$C$ is the covariance of the data $\mathbf{X}$ ([[COGS 109 Lecture 22 Slides.pdf#page=11|S11]]). Its diagonal entries are variances (all 1 for standardized data), and its off-diagonal entries are correlations ([[COGS 109 Lecture 22 Slides.pdf#page=11|S11]]). So maximizing the variance of the PC scores is the same as maximizing $\phi^T C\,\phi$. %%T 19:54%%

This optimization finds PC1; the other PCs follow the same principle on the variance that is left. %%T 22:32%%

### Refresher: eigenvectors and eigenvalues

A matrix describes a transformation of space (vector in, vector out), and most vectors change direction ([[COGS 109 Lecture 22 Slides.pdf#page=12|S12]]). Eigenvectors are the special vectors that do not change direction; they are only stretched by their eigenvalue $\lambda$:

$$C\phi = \lambda\phi$$
Here $C$ is the matrix, $\phi$ an eigenvector and $\lambda$ its eigenvalue ([[COGS 109 Lecture 22 Slides.pdf#page=12|S12]]). The notation $\phi$ is used because the eigenvectors of the covariance matrix are the loadings. %%T 26:03%%

### The solution

$$C\phi_1 = \lambda_1\phi_1 \implies \mathrm{Var}(Z_1) = \phi_1^T C\,\phi_1 = \lambda_1$$
$\phi_1$ is the top eigenvector of $C$ and $\lambda_1$ its eigenvalue ([[COGS 109 Lecture 22 Slides.pdf#page=13|S13]]).

- The variance of the PC1 scores is largest when $\phi_1$ points where $C$ stretches the most: the eigenvector with the largest eigenvalue ([[COGS 109 Lecture 22 Slides.pdf#page=13|S13]]).
- So the loadings of PC1 are the top eigenvector $\phi_1$, and the variance PC1 captures is $\lambda_1$ ([[COGS 109 Lecture 22 Slides.pdf#page=13|S13]]).
- PC2 is the eigenvector with the second largest eigenvalue, perpendicular to PC1, and so on for all $p$ PCs ([[COGS 109 Lecture 22 Slides.pdf#page=13|S13]]). There are as many eigenvectors (and PCs) as columns of the data. %%T 29:07%%

## Computing PCs, step by step

1. Center/standardize each column of $\mathbf{X}$ (mean = 0, std = 1) ([[COGS 109 Lecture 22 Slides.pdf#page=14|S14]]).
2. Compute the covariance matrix $C = \frac{1}{n-1}\mathbf{X}^T\mathbf{X}$, a $p \times p$ matrix ([[COGS 109 Lecture 22 Slides.pdf#page=14|S14]]).
3. Find the eigenvectors and eigenvalues of $C$, sorted so $\lambda_1 \geq \lambda_2 \geq \dots \geq \lambda_p$.
4. Loadings of PC $m$ = eigenvector $\phi_m$; PC scores $Z_m = \mathbf{X}\phi_m$ ([[COGS 109 Lecture 22 Slides.pdf#page=14|S14]]).

All four steps are on [[COGS 109 Lecture 22 Slides.pdf#page=14|S14]]. In Python, sklearn.decomposition.PCA does all of this automatically ([[COGS 109 Lecture 22 Slides.pdf#page=14|S14]]). In code you can also call the singular value decomposition; you never need to solve it by hand, but you should know where PCs come from. %%T 32:30%%

| Covariance matrix | Meaning in PCA |
|---|---|
| eigenvector $\phi_m$ | the direction of PC $m$: its loadings (its "dials") ([[COGS 109 Lecture 22 Slides.pdf#page=14\|S14]]) |
| eigenvalue $\lambda_m$ | the variance of PC $m$'s scores: how much variance in the data it captures ([[COGS 109 Lecture 22 Slides.pdf#page=14\|S14]]) |

Source for the table: [[COGS 109 Lecture 22 Slides.pdf#page=14\|S14]].

## Proportion of variance explained (PVE)

The total variance of the data is the sum of all eigenvalues. For standardized data, the total variance equals $p$ (here $p = 16$ variables, each with variance 1) ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]]).

$$\mathrm{PVE}_m = \frac{\lambda_m}{\lambda_1 + \lambda_2 + \cdots + \lambda_p}$$
$\lambda_m$ is the eigenvalue of PC $m$, and the denominator is the total variance ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]]). The cumulative PVE adds up the PVEs of the first $M$ PCs ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]]). The PVEs of all PCs sum to one ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=517&selection=211,22,211,47|ISLP p. 511]] %%q: and their PVEs sum to one%%).

> [!example] Worked example
> For the College data: PC1 has $\lambda = 5.18$, so PVE = 5.18 / 16 = 32.4%. PC2 has $\lambda = 4.33$, so PVE = 4.33 / 16 = 27.0%, and the cumulative PVE is 59.4%. PC3 has $\lambda = 1.15$, so PVE = 1.15 / 16 = 7.2% and the cumulative PVE is 66.6% ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]]). Two PCs already describe about 60% of the variation of 16 variables, but PC3 adds much less. %%T 36:25%%

## How many PCs should you keep?

There is no single right answer ([[COGS 109 Lecture 22 Slides.pdf#page=16|S16]]). Three approaches:

1. Look for the elbow of the scree plot (PVE of each PC against PC number) ([[COGS 109 Lecture 22 Slides.pdf#page=16|S16]]).
2. Choose a threshold on the cumulative PVE, e.g. 80% of the variance ([[COGS 109 Lecture 22 Slides.pdf#page=16|S16]]). In the College data the cumulative curve crosses 80% at about five PCs. %%T 38:30%%
3. If the PCs will be predictors in a supervised model (e.g., linear regression with PCs), choose the number of PCs by cross-validation ([[COGS 109 Lecture 22 Slides.pdf#page=16|S16]]).

## Reconstructing data from PCs

$$\mathbf{X} \approx Z_1\phi_1^T + Z_2\phi_2^T + \cdots + Z_M\phi_M^T$$
$Z_m$ is the column of scores of PC $m$, $\phi_m^T$ is its row of loadings, and $M$ is the number of PCs used ([[COGS 109 Lecture 22 Slides.pdf#page=17|S17]]). Each PC adds information, and more PCs mean more variance explained and a more faithful reconstruction ([[COGS 109 Lecture 22 Slides.pdf#page=17|S17]]). College heat maps show $M = 1$ (32% variance), $M = 2$ (59%) and $M = 5$ (78%), looking more like the original each time ([[COGS 109 Lecture 22 Slides.pdf#page=17|S17]]).

### Image compression

An image can be treated as a data set: each pixel is a grayscale number, so the image has rows and columns ([[COGS 109 Lecture 22 Slides.pdf#page=18|S18]]). %%T 45:16%% Reconstructing the image from $k = 1$, $20$ and $60$ components gives progressively better pictures, and the cumulative variance curve flattens as components are added ([[COGS 109 Lecture 22 Slides.pdf#page=18|S18]]). One component captures only which areas are light and dark; 20 shows the individual people; 60 is grainy but good. %%T 46:06%% PCA is therefore useful for information compression ([[COGS 109 Lecture 22 Slides.pdf#page=18|S18]]). %%T 44:51%%

## Principal components regression (PCR)

PCR does PCA on the $p$ predictors, then replaces them with the first $M$ PC scores $Z_1, Z_2, \dots, Z_M$ and fits least squares ([[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]):

$$Y = \beta_0 + \beta_1 Z_1 + \beta_2 Z_2 + \dots + \beta_M Z_M \quad\text{instead of}\quad Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_p X_p$$
$Y$ is the outcome, $\beta$'s are coefficients and $M$ is the number of PCs kept ([[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]).

- It is a good way to deal with many correlated predictors, and $M$ is chosen by cross-validation (test error) ([[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]). %%T 40:53%%
- Catch: the loadings are fit to maximize variance in $\mathbf{X}$, and PCA never sees the outcome $Y$. The directions with the most variance in $\mathbf{X}$ are not guaranteed to be the ones that best predict $Y$ ([[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]). %%T 41:34%%

> [!warning] Common confusion
> PCR combines an unsupervised step (PCA) with a supervised step (regression). It is not "semi-supervised", which means some of the data have labels and some do not ([[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]). %%T 42:26%%

## Main takeaways

1. A PC is a weighted sum of the variables; the weights are the loadings (the dials) ([[COGS 109 Lecture 22 Slides.pdf#page=20|S20]]).
2. Loadings: 1 per variable. Scores: 1 per observation.
3. PCA sets the dials to make the scores as spread out as possible (direction only: $\phi^T\phi = 1$) ([[COGS 109 Lecture 22 Slides.pdf#page=20|S20]]).
4. The best dials are the eigenvectors of the covariance matrix, and each eigenvalue is the variance of that PC ([[COGS 109 Lecture 22 Slides.pdf#page=20|S20]]).
5. $\mathrm{PVE}$ is $\lambda_m / \sum\lambda$; choose $M$ by elbow, threshold, or cross-validation (for supervised methods) ([[COGS 109 Lecture 22 Slides.pdf#page=20|S20]]).
6. Scores × loadings reconstruct the data; more PCs give a more faithful reconstruction.

All six are on [[COGS 109 Lecture 22 Slides.pdf#page=20|S20]].

<!-- poll -->
> [!question] Practice: lecture poll (S21)
> Imagine that you have a standardized dataset with p=5 variables (total variance = 5). You use PCA to reduce the dimensionality of the predictor space and get these eigenvalues: 2.5, 1.5, 0.5, 0.3, 0.2. What is the cumulative PVE of the first two PCs? (A) 40% (B) 80% (C) 50% (D) 4%

> [!note]- Answer
> (B) 80%. Add the first two eigenvalues, 2.5 + 1.5 = 4, and divide by the total variance 5 ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]]). %%T 49:15%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S22)
> For the College data (776 colleges, 16 variables), how many loadings and how many scores does PC1 have? (A) 16 loadings and 776 scores (B) 776 loadings and 16 scores (C) 16 loadings and 16 scores (D) 776 loadings and 776 scores

> [!note]- Answer
> (A). One loading per variable (16) and one score per college (776) ([[COGS 109 Lecture 22 Slides.pdf#page=9|S9]]). %%T 11:42%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> If one variable in a dataset is $\in [0,1]$ and another $\in [0,100]$, and you perform PCA without standardizing, what will likely happen? (A) The variable with the larger numeric scale will dominate the first principal component (B) The smaller-scale variable will dominate because of low variance (C) PCA will automatically rescale variables (D) The results will be identical after standardization.

> [!note]- Answer
> (A). PCA data must be standardized because variables can be on different scales ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]); in the reading, unscaled PCA put a very large loading on the variable with by far the highest variance ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=519&selection=325,0,325,75|ISLP p. 513]] %%q: the first principal component loading vector will have a very large loading%%). The instructor did not give an answer aloud.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> In this College dataset biplot, the PhD arrow points almost straight to the right. What does this mean? (A) Colleges with a high % of PhD faculty have high PC2 scores (B) PhD has the largest variance of the 16 variables (C) PhD was not standardized (D) PhD loads mainly on PC1

> [!note]- Answer
> The figure ([[COGS 109 Lecture 22 Slides.pdf#page=24|S24]]) plots PC1 score on the horizontal axis and PC2 score on the vertical axis, and the PhD arrow runs along the horizontal direction, so (D) fits it. Biplots are not explained in the lecture materials, and no answer is marked or given aloud, so this rests only on the figure's axes.
<!-- /poll -->

## Know for the exam

- [ ] Connect PCA to the covariance matrix: loadings are eigenvectors, eigenvalues are variances ([[COGS 109 Lecture 22 Slides.pdf#page=3|S3]]).
- [ ] Compute the proportion of variance explained and use a scree plot to choose how many PCs to keep ([[COGS 109 Lecture 22 Slides.pdf#page=3|S3]]).
- [ ] Understand how data can be reconstructed from the top $M$ PCs ([[COGS 109 Lecture 22 Slides.pdf#page=3|S3]]).
- [ ] State that the Learning Goals tell you exactly what you will be tested on ([[COGS 109 Lecture 22 Slides.pdf#page=3|S3]]). **(instructor emphasis)**
- [ ] State the steps to compute PCs ([[COGS 109 Lecture 22 Slides.pdf#page=14|S14]]) and the prep steps before PCA ([[COGS 109 Lecture 22 Slides.pdf#page=6|S6]]).
- [ ] Give the number of loadings (one per variable) and scores (one per observation) for a data set ([[COGS 109 Lecture 22 Slides.pdf#page=9|S9]]).
- [ ] Compute PVE and cumulative PVE from eigenvalues, using total variance $= p$ for standardized data ([[COGS 109 Lecture 22 Slides.pdf#page=15|S15]]).
- [ ] Explain why PCR does not guarantee the PCs that best predict $Y$ ([[COGS 109 Lecture 22 Slides.pdf#page=19|S19]]).
- [ ] **(exam scope)** The final lecture, on clustering, was cancelled ([[COGS 109 Lecture 22 Slides.pdf#page=1|S1]]), and clustering will not be on the exam. %%T 2:07%% Exam 3 is Wednesday, Dec 2, in class ([[COGS 109 Lecture 22 Slides.pdf#page=26|S26]]).
