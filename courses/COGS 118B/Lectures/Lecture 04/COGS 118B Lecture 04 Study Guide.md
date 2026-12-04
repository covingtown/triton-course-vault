# COGS 118B — Lecture 04: Principal Component Analysis

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide comprehensively covers Principal Component Analysis (PCA) as an unsupervised dimensionality reduction and data summarization technique. Derived from foundational linear algebra and statistical mechanics, PCA rotates a Cartesian coordinate system formed by $p$ original random variables ($X_1, \dots, X_p$) into a new orthogonal coordinate system (principal components, or PCs) aligned with the directions of maximal variance (Slides 16–20). The guide details the mathematical workflow—centering data to zero-mean, computing variance-covariance matrices, extracting eigenvalues and eigenvectors, sorting components by significance, projecting data onto reduced feature subspaces, and performing data reconstruction (Slides 31–45). It contrasts covariance-based PCA with correlation-based PCA (Slide 24) and frames PCA within classification and subspace compression paradigms (Slides 28–30).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Fundamental Principles & Geometric Intuition
* **Coordinate System Rotation**: 
  * Given a population measured on $p$ random variables $X_1, \dots, X_p$ representing the axes of a Cartesian coordinate system, PCA develops a new set of $p$ axes (linear combinations of the original axes) oriented along the directions of greatest variability (Slides 16–17, 20).
  * All principal components start at the origin of the ordinate axes (Slide 18).
* **Principal Component Definitions**:
  * **First Principal Component (PC 1)**: The direction of maximum variance originating from the center (Slide 18).
  * **Subsequent Principal Components (PC 2, PC $k$)**: Orthogonal to the 1st PC and describing the maximum residual variance remaining in the data (Slide 18).
* **Core Objective**: Explain and summarize the underlying variance-covariance structure of a large set of variables through a compact set of linear combinations (Slide 19).

### Covariance Matrix vs. Correlation Matrix PCA
* **Covariance Matrix PCA**:
  * Requires all variables to be measured in the same units (Slide 24).
  * Emphasizes variables possessing the highest absolute variance (Slide 24).
  * Mean eigenvalue $\neq 1.0$ (Slide 24).
* **Correlation Matrix PCA**:
  * Requires variables to be standardized (mean $= 0.0$, standard deviation $= 1.0$) (Slide 24).
  * Permissible when variables are in different units (Slide 24).
  * Ensures all variables have an equal impact on the analysis (Slide 24).
  * Mean eigenvalue $= 1.0$ (Slide 24).

### Mathematical Formalism of Eigen-Decomposition
* Let $\{a_{11}, a_{12}, \dots, a_{1k}\}$ represent the 1st eigenvector of the correlation or covariance matrix, serving as the coefficients of the first principal component (Slide 25).
* Let $\{a_{21}, a_{22}, \dots, a_{2k}\}$ represent the 2nd eigenvector, and so forth up to $\{ak_1, ak_2, \dots, akk\}$ for the $k$-th eigenvector (Slide 25).

### Subspace Classification and Dimensionality Reduction
* **Classification Mechanics**: Converting original coordinates $x$ into subspace coordinates $(v_1, v_2)$ (Slides 28–29).
  * $v_1$ coordinate: Measures position *along* the principal line, specifying the exact identity of a data point (Slide 28).
  * $v_2$ coordinate: Measures perpendicular *distance to the line*, remaining near zero for points clustered along the primary axis, making it highly effective for classification (e.g., separating orange points) (Slide 28).
* **Computational Efficiency**: Full-dimensional classification can be expensive, requiring nearest-neighbor searches or large probability density function storage (Slide 28). Dimensionality reduction retains only the $v_1$ coordinates while discarding near-zero $v_2$ coordinates, drastically reducing storage and comparison costs (Slide 29).
* **Higher Dimensions ($N$-Dimensional Extension)**:
  * Eigenvectors of matrix $A$ define a new coordinate system where the eigenvector with the largest eigenvalue captures maximum variation, and the eigenvector with the smallest eigenvalue captures least variation (Slide 30).
  * Compressing data by selecting only the top few eigenvectors corresponds to choosing a linear subspace (line, plane, or hyperplane) (Slide 30).

### Step-by-Step Numerical Walkthrough of PCA
* **Step 1: Mean Centering (Slide 32–34)**:
  * Subtract the mean from each data dimension (subtract $\bar{x}$ from $x$ values, $\bar{y}$ from $y$ values) to yield a zero-mean dataset.
  * *Rationale*: Simplifies variance and covariance equations. Mean subtraction alters neither variance nor covariance values.
* **Step 2: Covariance Matrix Calculation (Slide 35)**:
  * Compute the covariance matrix. Positive non-diagonal elements indicate that $x$ and $y$ variables increase together (co-vary positively).
* **Step 3: Eigen-Decomposition (Slides 36–37)**:
  * Calculate eigenvalues ($\lambda_1 = 0.049$, $\lambda_2 = 1.284$) and their corresponding orthogonal eigenvectors (Slide 36).
  * The eigenvector with the largest eigenvalue runs directly down the middle of the data points (line of best fit); the second eigenvector captures secondary dispersion perpendicular to the main line (Slide 37).
* **Step 4: Feature Vector Formation & Dimensionality Reduction (Slides 38–40)**:
  * Order eigenvectors by eigenvalue magnitude from highest to lowest (Slide 38).
  * Form the PCAxis vector containing $p$ selected eigenvectors: $\text{PCAxis Vector} = [eig_1, eig_2, \dots, eig_n]$ (Slide 40). Discarding smaller eigenvalues results in minimal information loss (Slide 39).
* **Step 5: Deriving Projected Data (Slides 41–43)**:
  * Compute final projected data: $\text{FinalData} = \text{RowPCAxisVector} \times \text{RowZeroMeanData}$ (Slide 41).
  * $\text{RowPCAxisVector}$: Transposed matrix of eigenvectors arranged with the most significant eigenvector at the top row (Slide 41).
  * $\text{RowZeroMeanData}$: Transposed mean-adjusted data where each column represents a data point and each row holds a separate dimension (Slide 41).
* **Data Reconstruction (Slides 44–45)**:
  * Reconstructing original data from reduced dimensions involves reversing the projection, noting that discarded dimensions result in information loss (Slides 44–45).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Principal Component (PC)** | Orthogonal linear combinations of original variables capturing maximal variance, originating at the Cartesian coordinate system origin (Slides 16–18). |
| **Covariance Matrix PCA** | Variance-covariance decomposition applied when all variables share identical units; emphasizes variables with the largest raw variance and yields a mean eigenvalue $\neq 1.0$ (Slide 24). |
| **Correlation Matrix PCA** | Standardized variance-covariance decomposition (mean $0.0$, SD $1.0$) applied when variables have mixed units, ensuring equal analytical impact across variables with a mean eigenvalue $= 1.0$ (Slide 24). |
| **Eigenvalue ($\lambda$)** | Quantitative metric representing the magnitude of variance captured by its corresponding eigenvector along a principal axis (Slides 23, 30). |
| **Eigenvector** | Directional vector defining the orientation of principal axes in multivariate space, computed via matrix eigen-decomposition (Slides 25, 30). |
| **Mean Centering** | Preprocessing step where empirical mean values ($\bar{x}, \bar{y}$) are subtracted from raw dimensions to yield a zero-mean dataset, simplifying covariance equations without altering variance structures (Slide 32). |
| **PCAxis Vector** | Ordered matrix of selected eigenvectors arranged by significance, used to project mean-centered data into a lower-dimensional subspace (Slides 40–41). |
| **Subspace Classification** | Dimensionality reduction strategy using primary coordinates ($v_1$) for position identification and secondary coordinates ($v_2$) for orthogonal distance-to-line classification (Slide 28). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Multivariate Dataset ($X_1, \dots, X_p$)"] -->|"Step 1: Subtract Mean"| B["Zero-Mean Centered Data"]
    B -->|"Step 2: Calculate Covariance / Correlation"| C["Variance-Covariance Matrix"]
    C -->|"Step 3: Eigen-Decomposition"| D["Eigenvalues ($\lambda$) & Eigenvectors"]
    D -->|"Step 4: Sort & Select Top $p$ Components"| E["PCAxis Feature Vector"]
    E -->|"Step 5: Matrix Multiplication ($\text{"RowPCAxis"} \times \text{"RowZeroMean"}$)"| F["Final Projected Subspace Data"]
    F -->|"Optional Step: Reconstruction"| G["Low-Dimensional Reconstructed Data"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While lecture slides emphasize geometric intuition and matrix operations over explicit formula derivations, the core mathematical projection step is formalized below.)*

* **Data Centering Transformation**:
  $$\mathbf{x}_{\text{centered}} = \mathbf{x} - \boldsymbol{\mu}$$
  where $\boldsymbol{\mu}$ represents the mean vector across dimensions (Slide 32).

* **Final Projected Data Derivation**:
  $$\text{FinalData} = \text{RowPCAxisVector} \times \text{RowZeroMeanData}$$
  where $\text{RowPCAxisVector}$ contains transposed eigenvectors sorted by descending eigenvalues, and $\text{RowZeroMeanData}$ contains mean-adjusted data points as column vectors (Slide 41).

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Covariance vs. Correlation Matrix Selection
> A researcher is analyzing a dataset containing patient metrics: Age (years), Height (centimeters), Weight (kilograms), and Income (US dollars). Should the researcher run PCA on the covariance matrix or the correlation matrix, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The researcher must run PCA on the **correlation matrix**. 
> > **Explanation:** According to Slide 24, PCA on a covariance matrix requires all variables to be in the same units and disproportionately emphasizes variables with the largest absolute variance (e.g., Income in thousands/millions vs. Age in decades). Because these patient variables span completely different units and scales, the correlation matrix must be used to standardize all variables to a mean of $0.0$ and SD of $1.0$, ensuring equal analytical impact across all dimensions.

---

> [!question] Drill 2: Geometric Interpretation of Subspace Coordinates
> In a 2D PCA subspace projection where data points are mapped onto coordinates $v_1$ and $v_2$, what do $v_1$ and $v_2$ specifically measure, and how are they utilized?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **$v_1$ coordinate:** Measures position *along* the principal line of best fit, used to specify and distinguish individual data points (Slide 28).
> > * **$v_2$ coordinate:** Measures perpendicular *distance to the line*, remaining near zero for points clustering along the primary axis, and is utilized for efficient classification (Slide 28).

---

> [!question] Drill 3: Necessity of Mean Centering
> During Step 1 of Principal Component Analysis, why is mean centering performed on the raw data dimensions, and does this preprocessing step alter the variance and covariance calculations?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Mean centering subtracts the mean from each data dimension to produce a dataset whose mean is zero (Slide 32). 
> > **Explanation:** Mean centering does **not** affect or alter the variance and covariance values; rather, it simplifies their equations, making subsequent calculations easier (Slide 32).