# COGS 118B Lecture 04: Principal Component Analysis

## What this lecture is about

Real objects (a person, a photo, a document) become long numerical vectors, and long vectors are expensive to store, compare and classify. Principal component analysis (PCA) finds a new set of axes, rotated to point along the directions where the data vary most, so you can keep only the few axes that matter ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=16|S16]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]). The axes are the eigenvectors of the data's covariance matrix, ranked by their eigenvalues ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=7|S7]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=8|S8]]). The idea is built from sketches, restates it with scores and eigenvalues on a scatterplot, and then runs a complete 2D numerical example from raw data to reconstruction ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=32|S32]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=44|S44]]).

## Why reduce dimensions

A data point is a numerical vector. A person can be written as a vector such as [height, weight, age], and these vectors can be seen as points in a space ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=11|S11]]). A picture can be one dimension per pixel value, so a picture from an iPhone is a vector with about 10 million dimensions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=12|S12]]). Documents can likewise be turned into vectors over a dictionary of words, with TF-IDF (term frequency, inverse document frequency) named as the weighting ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=2|S2]]). Because the vectors are so long, the goal is to reduce them, for example from 10,000,000 dimensions to 10,000 ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=12|S12]]).

Picking pixels by hand is not an obvious way to do this. The sketch asks how to select 1000 values from a picture of 10,000,000 pixels, and one candidate is to summarize blocks of pixels by a single average value ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=12|S12]]). PCA is the principled alternative: it looks at the variance of the pixels across the dataset ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=14|S14]]).

Compression also helps classification. Classification can be expensive, because you must either search (for example nearest neighbors) or store large probability density functions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]]). Once the data are summarized in a few coordinates, storing and comparing points is much cheaper, and the saving is bigger for higher-dimensional problems ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=29|S29]]).

## The core idea: rotate the axes

PCA is a rotation of the coordinate axes. Suppose a population is measured on $p$ random variables $X_1,\ldots,X_p$. These variables are the $p$ axes of the Cartesian coordinate system the population lives in. The goal is a new set of $p$ axes, which are linear combinations of the original ones, pointing in the directions of greatest variability ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=16|S16]]). In the stated goal, PCA explains or summarizes the variance-covariance structure of a large set of variables through a few linear combinations of them ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=19|S19]]).

Three properties define the new axes ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]):

- All principal components (PCs) start at the origin of the ordinate axes ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]).
- The first PC is the direction of maximum variance from the origin ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]).
- Subsequent PCs are orthogonal to the 1st PC and describe the maximum residual variance ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]).

> [!definition] Principal component
> A principal component is one of the new axes. PC 1 is the direction in which the data have the largest variance, and each later PC is perpendicular to the earlier ones and captures the most variance still left ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]).

The handwritten sketches show the two jobs in order: find the new axes, then find each point's coordinates along them ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=3|S3]]). If the points lie close to one axis, writing them in that axis loses only a slight amount of information, because the off-axis offsets are small ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=3|S3]]). The first PC is the axis along which the data have the largest variance, and the PCs are sorted from high to low variance ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=5|S5]]).

> [!figure] Scatterplot: wavelength 1 against wavelength 2 with PC 1 and PC 2
> Data points on two wavelength axes (0 to 30 each) with two perpendicular PC axes drawn through them, PC 1 along the long direction of the cloud and PC 2 across it ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]).

> [!figure] Scatterplot: the two principal components of a correlated cloud
> A cloud of points rising from lower left to upper right, with a long red arrow labeled 1st Principal Component, y1, along the cloud and a shorter blue arrow labeled 2nd Principal Component, y2, perpendicular to it ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=21|S21]]).

### Scores and eigenvalues on the scatterplot

A point has original coordinates $x_{i1}$ and $x_{i2}$. Its PCA scores $y_{i,1}$ and $y_{i,2}$ are its coordinates measured along the 1st and 2nd PC axes ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=22|S22]]). The eigenvalues $\lambda_1$ and $\lambda_2$ are marked as brackets on the 1st and 2nd PC axes respectively ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=23|S23]]).

> [!figure] Scatterplot: PCA scores of one highlighted point
> One point is highlighted, with dashed blue lines to its original coordinates $x_{i1}$ and $x_{i2}$ and dashed red segments to the two PC axes labeled $y_{i,1}$ and $y_{i,2}$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=22|S22]]).

> [!figure] Scatterplot: eigenvalues as spread along each PC
> The same cloud and PC arrows as before, with a large bracket labeled $\lambda_1$ along PC 1 and a smaller bracket labeled $\lambda_2$ along PC 2 ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=23|S23]]).

## PCs are eigenvectors of the covariance matrix

The central statement is: PCs are the eigenvectors of the covariance matrix, written $PC = eig(Cov(X))$, where $X$ is the data and $S = Cov(X)$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=7|S7]]).

**The covariance matrix.** For two variables the covariance matrix $\Sigma$ holds $Cov(x_1,x_1)$ and $Cov(x_2,x_2)$ on the diagonal, which are the variances of $x_1$ and $x_2$, and $Cov(x_1,x_2)$ and $Cov(x_2,x_1)$ off the diagonal. The mean of the data is the vector $\mu(D)=(\mu_{x_1},\mu_{x_2})$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=6|S6]]).

**Eigenvectors.** For a matrix $M$ and a vector $x$, $x$ is an eigenvector of $M$ if transforming $x$ by $M$ just scales it by a factor $k$, that is $Mx = kx$, where $k$ is a scalar and is the eigenvalue belonging to that eigenvector ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=7|S7]]). The importance of a PC is given by its eigenvalue: the higher the eigenvalue, the more important the PC ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=7|S7]]).

> [!definition] Eigenvector and eigenvalue
> $Mx = kx$: $M$ is a matrix, $x$ is an eigenvector of $M$, and the scalar $k$ is the eigenvalue. Applying $M$ to $x$ only rescales it ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=7|S7]]).

### The recipe

1. Find the covariance matrix $\Sigma$ of the data ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=8|S8]]).
2. Find the eigenvectors of $\Sigma$ and the corresponding eigenvalues.
3. Sort the eigenvectors by descending eigenvalue ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=8|S8]]).

If $X$ is an $n \times d$ matrix, where $d$ is the dimension of the data and $n$ is the number of data points, then $\Sigma$ is $d \times d$ and has $d$ eigenvectors ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=8|S8]]). The sorted eigenvectors $e_1, e_2, \ldots, e_d$ become the columns of a matrix, with the sorted eigenvalues listed alongside ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=8|S8]]).

### Projecting the data

To express a data point in the new axes, take the dot product of the point with each eigenvector. The projection length of $(x_{11}, x_{12})$ onto the eigenvector $(ev_{11}, ev_{12})$ is $x_1 \cdot ev_1$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=9|S9]]). Doing this for every data point and every eigenvector at once is the matrix product $XE$, where $E$ has the sorted eigenvectors in its columns ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=10|S10]]). The rows of $XE$ are the data points written in eigenvector coordinates, and you can keep only the first $k$ columns of $XE$ to project the data down to $k$ dimensions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=10|S10]]).

## Why n pictures give at most n-1 dimensions

With $n$ points, the points can at most span $n-1$ dimensions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=13|S13]]). The sketch shows three points in 3D forming a triangle, which lies in a plane, so two dimensions suffice ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=13|S13]]). Applied to pictures of 10 megapixels, a dataset of 10,001 pictures lets PCA rewrite the 10,000,000 pixel values so that only 10,000 entries are non-zero ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=14|S14]]). With 20,000 pictures, PCA finds the best, most informative 10,000 dimensions by looking at the variation ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=15|S15]]).

> [!warning] Common confusion
> With 10,001 pictures, the extra dimensions are completely zeroed out ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=14|S14]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=15|S15]]). Dropping components of lesser significance does lose some information, but little if their eigenvalues are small ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=39|S39]]).

## PCA on the covariance matrix or the correlation matrix

You can run PCA on either matrix, and they behave differently ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24|S24]]):

| | Covariance matrix | Correlation matrix |
| --- | --- | --- |
| Units | Variables must be in same units ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24\|S24]]) | Variables can be in different units ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24\|S24]]) |
| Scaling | Emphasizes variables with most variance ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24\|S24]]) | Variables are standardized (mean 0.0, SD 1.0); all variables have same impact on analysis ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24\|S24]]) |
| Mean eigenvalue | Mean eigenvalue ≠ 1.0 ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24\|S24]]) | Mean eigenvalue = 1.0 ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24\|S24]]) |

For $k$ variables, the $j$-th eigenvector $\{a_{j1}, a_{j2}, \ldots, a_{jk}\}$ of the correlation or covariance matrix supplies the coefficients of the $j$-th principal component ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=25|S25]]). Summed up, PCA rotates a multivariate dataset into a new configuration that is easier to interpret, to simplify data, look at relationships between variables and look at patterns of units ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=26|S26]]).

## Higher dimensions and compression

With $N$-dimensional data the same procedure applies. The eigenvectors of $A$ define a new coordinate system. The eigenvector with the largest eigenvalue captures the most variation among the training vectors $x$, and the one with the smallest eigenvalue has the least variation ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=30|S30]]). Compressing means using only the top few eigenvectors, which is choosing a linear subspace: points are represented on a line, plane or hyper-plane, and these eigenvectors are the principal components ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=30|S30]]).

The classification picture makes this concrete. Fit a line through the orange points. A point $x$ is converted into coordinates along $v_1$ and $v_2$ with the formula ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]])

$$\mathbf{x} \rightarrow ((\mathbf{x}-\overline{x})\cdot \mathbf{v_1}, (\mathbf{x}-\overline{x})\cdot \mathbf{v_2})$$
Slide: [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]]

where $\overline{x}$ is the mean of the orange points ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]]). The $v_2$ coordinate measures distance to the line and is used for classification, since it is near 0 for orange points. The $v_1$ coordinate measures position along the line and specifies which orange point it is ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]]). Since the $v_2$ coordinates are all essentially 0, the orange points can be represented by their $v_1$ coordinates alone ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=29|S29]]).

> [!figure] Scatterplot: orange class points among purple points in R-G space
> Orange points lie along a line among scattered purple points. Axes $v_1$ and $v_2$ are drawn at the orange mean $\overline{x}$, and a sample point $x$ is shown with its offset ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]]).

PCA can also be paired with a labeled-class view. In the handwritten sketch of two clouds (orange and blue), PC 1 and PC 2 are drawn, and Fisher's Linear Discriminant Projection (LDA, Fisher Linear Discriminant Analysis) is named next to them ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=4|S4]]). How LDA differs from PCA is not explained in the material.

> [!figure] Hand sketch: orange and blue point clouds with PC 1 and PC 2
> Two groups of points with a long PC 1 line and a crossing PC 2 line ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=4|S4]]), with arrows pointing the points toward PC 1 and a Fisher's Linear Discriminant Projection label below ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=4|S4]]).

## A complete 2D example

The example follows five steps and uses 10 data points ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=32|S32]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=33|S33]]).

```mermaid
flowchart TD
    A["STEP 1: Subtract the mean"] --> B["STEP 2: Calculate the covariance matrix"]
    B --> C["STEP 3: Calculate the eigenvectors and eigenvalues of the covariance matrix"]
    C --> D["STEP 4: Reduce dimensionality and form feature vector"]
    D --> E["STEP 5: Deriving the new data"]
    E --> F["Reconstruction of original data"]
```

Step labels from [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=32|S32]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=35|S35]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=36|S36]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=38|S38]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=41|S41]] and [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=44|S44]].

### Step 1: subtract the mean

Subtract the mean of each dimension from its values (the x values have the mean of x subtracted, the y values the mean of y). The result is a data set whose mean is zero. This makes variance and covariance calculation easier by simplifying their equations, and the variance and covariance values are not affected by the mean value ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=32|S32]]).

| x | y | zero-mean x | zero-mean y |
| --- | --- | --- | --- |
| 2.5 | 2.4 | .69 | .49 |
| 0.5 | 0.7 | -1.31 | -1.21 |
| 2.2 | 2.9 | .39 | .99 |
| 1.9 | 2.2 | .09 | .29 |
| 3.1 | 3.0 | 1.29 | 1.09 |
| 2.3 | 2.7 | .49 | .79 |
| 2 | 1.6 | .19 | -.31 |
| 1 | 1.1 | -.81 | -.81 |
| 1.5 | 1.6 | -.31 | -.31 |
| 1.1 | 0.9 | -.71 | -1.01 |

Table from [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=33\|S33]].

> [!figure] Scatterplot: original PCA example data
> The ten original points rise from lower left to upper right, with x between about 0.5 and 3.5 and y between about 0.7 and 3.8, plotted against axes from -1 to 4 ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=34|S34]]).

### Step 2: covariance matrix

$$cov = \begin{pmatrix} .616555556 & .615444444 \\ .615444444 & .716555556 \end{pmatrix}$$
Slide: [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=35|S35]]

The off-diagonal elements are positive, so x and y are expected to increase together ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=35|S35]]).

### Step 3: eigenvalues and eigenvectors

$$eigenvalues = \begin{pmatrix} .0490833989 \\ 1.28402771 \end{pmatrix}, \quad eigenvectors = \begin{pmatrix} -.735178656 & -.677873399 \\ .677873399 & -.735178656 \end{pmatrix}$$
Slide: [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=36|S36]]

The eigenvalues are arranged in a column and the eigenvectors in columns, so the first eigenvalue .0490833989 belongs to the first column and the larger eigenvalue 1.28402771 belongs to the second column ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=36|S36]]). The two eigenvectors are perpendicular to each other when plotted as diagonal dotted lines. One goes through the middle of the points like a line of best fit. The other shows the less important pattern, that the points follow the main line but are off to its side by some amount ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=37|S37]]).

A handwritten note shows that data written as a row vector, multiplied by the eigenvectors written as column vectors, gives the row of data written in eigenvector (PCA) coordinates ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=36|S36]]).

### Step 4: choose components and form the feature vector

The eigenvector with the highest eigenvalue is the principal component of the data set. In the example it is the one that points down the middle of the data. Order the eigenvectors by eigenvalue, highest to lowest, to get the components in order of significance ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=38|S38]]).

You may then ignore components of lesser significance. You lose some information, but if the eigenvalues are small, you do not lose much. With $n$ dimensions you calculate $n$ eigenvectors and eigenvalues, choose only the first $p$ eigenvectors, and the final data set has only $p$ dimensions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=39|S39]]).

The feature vector is

$$PCAxis\ Vector = (eig_1\ eig_2\ eig_3 \ldots eig_n)$$
Slide: [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=40|S40]]

where each $eig_i$ is an eigenvector, kept as a column ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=40|S40]]). Keeping both eigenvectors gives

$$\begin{pmatrix} -.677873399 & -.735178656 \\ -.735178656 & .677873399 \end{pmatrix}$$
Slide: [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=40|S40]]

with the first column marked PCA 1 and the second PCA 2. Leaving out the less significant component leaves one column, $(-.677873399,\ -.735178656)^T$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=40|S40]]).

### Step 5: derive the new data

$$FinalData = RowPCAxisVector \times RowZeroMeanData$$
Slide: [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=41|S41]]

$RowPCAxisVector$ is the matrix with the eigenvectors in the columns, transposed so that the eigenvectors are in the rows, with the most significant eigenvector at the top, so each eigenvector is one row. $RowZeroMeanData$ is the mean-adjusted data transposed, so each data item is a column and each row holds one dimension; one $d$-dimensional point is written as a column vector of length $d$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=41|S41]]).

The result, transposed so dimensions run along columns ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=42|S42]]):

| x | y |
| --- | --- |
| -.827970186 | -.175115307 |
| 1.77758033 | .142857227 |
| -.992197494 | .384374989 |
| -.274210416 | .130417207 |
| -1.67580142 | -.209498461 |
| -.912949103 | .175282444 |
| .0991094375 | -.349824698 |
| 1.14457216 | .0464172582 |
| .438046137 | .0177646297 |
| 1.22382056 | -.162675287 |

The x column holds the coordinates along the first eigenvector, and the y column the coordinates along the second ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=41|S41]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=42|S42]]).

> [!figure] Scatterplot: data transformed with 2 eigenvectors
> The ten transformed points on axes from -2 to 2. They spread mostly horizontally, from about -1.7 to 1.8 on the first axis, and stay within about 0.4 of 0 on the second ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=43|S43]]).

### Reconstruction

If you reduce the dimensionality, reconstruction loses the dimensions you discarded. In the example, only the x dimension is kept ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=44|S44]]). The single-column result is just the first column of the table above ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=45|S45]]).

> [!figure] Scatterplot: original data restored using only a single eigenvector
> The restored points fall on a straight line rising from lower left to upper right, on axes from -1 to 4, in contrast to the original points that scatter around that line ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=34|S34]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=45|S45]]).

Not explained in lecture: how the restored coordinates are computed from the single column.

## Gaps in the materials

Several slides are handwritten sketches whose lettering is only partly legible: the document-as-vector slide with a 5000-document dataset and a dictionary size ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=2|S2]]), the sketch of cumulative variance against number of dimensions, whose axis labels are only partly legible ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=5|S5]]), and the labeled points on [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=3|S3]]. Only the points above that are clearly legible are taught here. The sketch on [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=5|S5]] shows a curve that climbs steeply at first and levels off, which says that a few components capture most of the variance.

## Know for the exam

- [ ] State the goal of PCA: summarize the variance-covariance structure of many variables through a few linear combinations ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=19|S19]]).
- [ ] Describe PCs: start at the origin, PC 1 is the direction of maximum variance, later PCs are orthogonal and describe maximum residual variance ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=18|S18]]).
- [ ] Explain that PCs are the eigenvectors of the covariance matrix, with importance given by the eigenvalue ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=7|S7]]).
- [ ] Give the three-step recipe (covariance matrix, eigenvectors and eigenvalues, sort by descending eigenvalue), and the shape of $\Sigma$ for an $n \times d$ data matrix ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=8|S8]]).
- [ ] Compute coordinates in the new axes by dot products, $XE$, and keep the first $k$ columns to reduce to $k$ dimensions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=10|S10]]).
- [ ] Explain why $n$ points span at most $n-1$ dimensions ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=13|S13]]).
- [ ] Contrast PCA on the covariance matrix with PCA on the correlation matrix ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=24|S24]]).
- [ ] Walk through the five steps of the 2D example, including the covariance matrix, eigenvalues and eigenvectors, and $FinalData = RowPCAxisVector \times RowZeroMeanData$ ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=35|S35]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=36|S36]], [[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=41|S41]]).
- [ ] Say what the $v_1$ and $v_2$ coordinates measure in the classification example ([[COGS 118B Lecture 04 Slides - Principal Component Analysis.pdf#page=28|S28]]).
