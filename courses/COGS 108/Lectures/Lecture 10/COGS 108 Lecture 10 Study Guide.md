# COGS 108 — Lecture 10: Dimensionality Reduction & PCA

> [!abstract] Executive Summary & Scope
> This lecture explores **Dimensionality Reduction**, focusing primarily on **Principal Component Analysis (PCA)** as a foundational unsupervised learning technique for Exploratory Data Analysis (EDA) and feature transformation. We examine the mathematical and conceptual foundations of PCA—including data centering, covariance matrices, eigenvalues/eigenvectors, loadings, and scree plots—along with real-world applications in financial markets (S&P 500 stock tracking), nutritional demographics (UK food consumption), and population genetics (European ancestry via SNPs). Finally, the lecture contrasts linear global PCA with non-linear **Manifold Learning** and **t-Distributed Stochastic Neighbor Embedding (t-SNE)**, highlighting parameters like perplexity for balancing local versus global structure preservation `(Slides 1–37)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations & Dual Objectives of Dimensionality Reduction
* **Core Definition:** A mathematical process used to reduce the number of random variables under consideration, projecting high-dimensional quantitative data down to a more manageable, compact set of variables `(Slides 2–4)`.
* **Primary Dual Use Cases:**
  1. **Exploratory Data Analysis (EDA) for Wide Datasets:** Acts as an EDA tool to gain high-level insights, visualize high-D spaces, and understand complex relationships and covariances among multiple variables `(Slides 6–7)`.
  2. **Feature Transformation for Predictive Modeling:** Generates a smaller subset of transformed variables to serve as inputs for downstream models (e.g., linear regression, classification), thereby reducing data volume, computational time, and overfitting risk `(Slides 4, 6)`.
* **Industrial & Scientific Applications:**
  * **Industrial Monitoring:** Compressing thousands of continuous sensor streams into a few informative features to build interpretable process-failure prediction models `(Slide 5)`.
  * **Demographic & Nutritional Analysis:** Identifying nutritional similarity and dietary clusters among global populations based on consumed food quantities `(Slides 5, 21–22)`.
  * **Population Genetics:** Inferring ancestral geographical origins by analyzing hundreds of thousands of genetic variants across human cohorts `(Slides 5, 24–28)`.

---

### Principal Component Analysis (PCA): Mechanics & Algorithm
* **Core Principle:** PCA combines multiple numeric predictor variables into a smaller set of synthetic variables called **Principal Components (PCs)**. Each PC is a weighted linear combination of the original predictor set that captures the maximum possible variance with minimal redundancy `(Slides 8–10, 19)`.
* **Step-by-Step Computational Workflow:**
  1. **Center the Data:** Subtract the mean from each feature column so that the data has a mean of zero `(Slide 12)`.
  2. **Compute Covariance Matrix:** Calculate the covariance matrix to capture pairwise linear relationships and feature-to-feature variance across all dimensions `(Slide 12)`.
  3. **Compute Eigenvectors and Eigenvalues:** Decompose the covariance matrix to find its orthogonal eigenvectors (representing the principal directions of variance) and corresponding eigenvalues (representing the magnitude of variance explained along each eigenvector) `(Slide 12)`.
  4. **Subset Eigenvectors (Optional):** Rank-order eigenvalues from highest to lowest and select the top $m$ eigenvectors corresponding to the $m$ largest eigenvalues `(Slide 12)`.
  5. **Project Datapoints:** Project the original high-dimensional data points into the new lower-dimensional space by taking the dot product of the centered data and the selected eigenvectors `(Slide 12)`.

---

### Key Mathematical & Interpretive Components of PCA
* **Principal Component (PC):** An orthogonal linear combination of the original predictor variables. By definition, subsequent PCs (e.g., $Z_1, Z_2$) are constructed to be completely uncorrelated with one another, eliminating multicollinearity and reducing redundancy `(Slides 8, 10, 13, 19)`.
* **Loadings (Weights):** The quantitative weights assigned to each original predictor variable that define how much that variable contributes to a given principal component. Loadings act as the transformation coefficients that map original space to PC space `(Slides 8–10)`.
* **Scree Plot & Eigenvalue Analysis:** A diagnostic plot displaying the variance explained (or eigenvalue magnitude) associated with each sequential principal component `(Slide 8, 15)`.
  * *Etymology:* Named after geological "scree" (loose stones or rubble at the base of a cliff), representing minor components that add little explanatory power beyond the major cliff drop `(Slide 15)`.
  * *Elbow Method:* Used to determine the optimal number of PCs to retain by locating the sharp inflection point ("elbow") where eigenvalue size drops dramatically `(Slides 15, 17, 20)`.

---

### Empirical Case Studies
* **Case Study 1: Financial Market Dynamics (S&P 500 Stocks):**
  * *Dataset:* 5,648 trading days across 517 stocks (focused on 16 top companies) `(Slide 14)`.
  * *PC Interpretations:* 
    * **PC1:** Represents the overall macroeconomic stock market trend `(Slide 16)`.
    * **PC2:** Captures the price volatility and shared movement of energy stocks (e.g., Chevron, ExxonMobil) `(Slides 11, 16)`.
    * **PC3:** Isolates idiosyncratic co-movements of specific retail/tech giants like Apple and Costco `(Slide 16)`.
* **Case Study 2: Nutritional Demographics (UK Diet):**
  * *Dataset:* 17 food categories across 4 UK countries `(Slide 21)`.
  * *Findings:* Spatial projections immediately separate Northern Ireland from England, Scotland, and Wales due to stark nutritional divergences (e.g., significantly higher fresh potato consumption paired with lower fresh fruit, cheese, and fish intake), directly mirroring real-world geographic and cultural differences `(Slide 22)`.
* **Case Study 3: Population Genetics & European Geography:**
  * *Dataset:* 1,387 European individuals genotyped across 500,000 Single Nucleotide Polymorphisms (SNPs) `(Slides 24, 26)`.
  * *Definitions:* A **SNP (Single Nucleotide Polymorphism)** is a genomic locus where DNA base pairs (A, C, T, G) naturally vary across at least 1% of the human population, serving as markers for ancestry and human variation `(Slide 25)`.
  * *Geographic Alignment:* Projecting individuals onto PC1 and PC2 reconstructs an uncanny two-dimensional genetic map of Europe: **PC1 maps East-West**, and **PC2 maps North-South**, proving that genetic variance correlates directly with geographic proximity `(Slides 26–28)`.

---

### Beyond Linear PCA: Manifold Learning & t-SNE
* **Limitations of Linear PCA:** PCA fails when datasets contain strong non-linear relationships or complex curved geometries where linear variance maximization and global covariance metrics are insufficient `(Slides 32–33)`.
* **Manifold Learning:** An approach to dimensionality reduction based on the premise that high-dimensional datasets often lie on or near a lower-dimensional, non-linear **curved manifold** that is only locally linear or Euclidean `(Slides 33–34)`.
* **t-Distributed Stochastic Neighbor Embedding (t-SNE):**
  * *Global vs. Local Structure:* While PCA preserves global variance, it can introduce local inconsistencies (forcing far-away points into artificial proximity). In contrast, t-SNE explicitly prioritizes and preserves **local structure**, ensuring that very similar high-dimensional data points remain clustered close together in low-dimensional space `(Slide 35)`.
  * *Perplexity Parameter:* A critical hyperparameter in t-SNE that controls the trade-off between global and local structure preservation `(Slide 36)`:
    * **Lower Perplexity:** Emphasizes fine-grained **local structure** (roughly conceptualized as the number of close neighbors each point is evaluated against) `(Slide 36)`.
    * **Higher Perplexity:** Shifts focus toward broader **global structure** `(Slide 36)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Principal Component (PC)** | A synthetic orthogonal variable formed by a linear combination of original numeric predictor variables, calculated to minimize redundancy and maximize explained variance `(Slides 8, 10, 19)`. |
| **Loadings (Weights)** | The scaling coefficients applied to original predictor variables that determine their relative contribution and orientation within a principal component `(Slides 8–10)`. |
| **Scree Plot** | A diagnostic plot of eigenvalues ordered by magnitude, used to visualize variance explained per component and identify the "elbow" cutoff for dimensionality reduction `(Slides 8, 15, 17, 20)`. |
| **Covariance Matrix** | A square matrix detailing the pairwise covariance values between all numerical feature dimensions, serving as the mathematical foundation for eigenvalue decomposition in PCA `(Slide 12)`. |
| **Eigenvalues & Eigenvectors** | Solutions to the matrix equation derived from the covariance matrix; eigenvectors define the directional axes of maximum variance (principal components), and eigenvalues quantify the magnitude of variance captured along each axis `(Slide 12)`. |
| **SNP (Single Nucleotide Polymorphism)** | A genetic locus where DNA nucleotide bases vary across individuals (appearing in $\ge 1\%$ of the population), utilized in high-dimensional genomic ancestry analyses `(Slide 25)`. |
| **Manifold Learning** | A non-linear dimensionality reduction framework operating on the assumption that high-dimensional data resides on locally Euclidean, curved lower-dimensional manifolds `(Slides 33–34)`. |
| **t-SNE (t-Distributed Stochastic Neighbor Embedding)** | A non-linear dimensionality reduction technique optimized for preserving local neighborhood relationships among high-dimensional data points rather than global linear variance `(Slides 35–36)`. |
| **Perplexity** | A critical t-SNE hyperparameter that regulates the balance between local and global structure preservation by determining the effective number of nearest neighbors considered for each point `(Slide 36)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw High-Dimensional Dataset (Numeric Features / SNPs)"] --> B{"Choose Dimensionality Reduction Paradigm"}
    
    B -->|"Linear Global Structure"| C["Principal Component Analysis (PCA)"]
    B -->|"Non-Linear Curved Manifold"| D["Manifold Learning (t-SNE)"]
    
    C --> C1["Step 1: Center Data (Zero Mean)"]
    C1 --> C2["Step 2: Compute Covariance Matrix"]
    C2 --> C3["Step 3: Extract Eigenvectors & Eigenvalues"]
    C3 --> C4["Step 4: Scree Plot & Elbow Selection"]
    C4 --> C5["Step 5: Project Data onto Top PCs (Z1, Z2)"]
    
    D --> D1["Preserve Local Neighborhood Structure"]
    D1 --> D2["Tune Perplexity Parameter"]
    D2 --> D3["Low Perplexity: Local Clusters"]
    D2 --> D4["High Perplexity: Global Layout"]
    
    C5 --> E["Outputs: EDA Insights & Downstream Model Features"]
    D3 --> E
    D4 --> E

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
    style D fill:#bfb,stroke:#333,stroke-width:2px
    style E fill:#ff9,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

While conceptual derivations were emphasized, PCA relies on linear algebraic transformations. For a set of centered predictor variables $X$, the first principal component $Z_1$ is formulated as a linear combination:

$$Z_1 = w_{1,1}X_1 + w_{1,2}X_2 + \dots + w_{1,p}X_p = \sum_{j=1}^{p} w_{1,j}X_j$$

Subject to the normalization constraint that the sum of squared weights equals one ($\sum w_{1,j}^2 = 1$), the weights (loadings) $w_1$ are optimized to maximize the variance of $Z_1$:

$$\operatorname{Var}(Z_1) = \operatorname{Var}(w_1^T X) = w_1^T \Sigma w_1$$

Where $\Sigma$ represents the covariance matrix of the predictor dataset $X$, and the optimal weight vector $w_1$ corresponds to the **eigenvector** associated with the largest **eigenvalue** of $\Sigma$ `(Slides 10, 12, 13)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Purpose of Dimensionality Reduction
> Which of the following best describes the primary goals of utilizing dimensionality reduction in data science workflows?
> A) To increase the number of features so that linear regression models have higher complexity.
> B) To compress quantitative data into a manageable subset of variables for EDA visualization and interpretable model inputs.
> C) To eliminate the need for data cleaning and centering.
> D) To convert categorical text labels directly into genetic SNPs.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Dimensionality reduction compresses high-dimensional quantitative data into fewer variables. This reduced set facilitates exploratory data analysis (EDA) to uncover underlying patterns and provides compact feature inputs for regression or classification models without inflating model complexity `(Slides 4, 6)`. Option A is incorrect because DR *reduces*, not increases, variables. Option C is incorrect because data centering is a prerequisite step for PCA `(Slide 12)`. Option D is nonsensical.

---

> [!question] Drill 2: Interpreting PCA Loadings and Scree Plots
> In a PCA analysis of stock market data, what do the **loadings** and the **scree plot** represent, respectively?
> A) Loadings represent the percentage of missing values; scree plots represent outliers.
> B) Loadings represent the weights that transform predictors into components; scree plots show the variance explained by each component.
> C) Loadings represent the eigenvalues of non-linear manifolds; scree plots represent t-SNE perplexity.
> D) Loadings represent the number of data points; scree plots represent the covariance matrix.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Loadings are the quantitative weights that define the linear combination of original predictor variables forming each principal component. A scree plot graphs the eigenvalues (variance explained) for each sequential component to help researchers decide how many PCs to retain via the elbow method `(Slides 8, 15, 17)`.

---

> [!question] Drill 3: Genetic Variance Case Study
> In the landmark European genetics study analyzing 1,387 individuals across 500,000 SNPs, what did the projection of individuals onto the top principal components (PC1 and PC2) primarily reflect?
> A) Random economic fluctuations in stock prices.
> B) Nutritional dietary habits regarding fresh potato consumption in Northern Ireland.
> C) The geographic location (East-West and North-South axes) of where the European samples originated.
> D) The perplexity parameter in a t-SNE manifold learning model.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C**
> > **Explanation:** Projecting the SNP genetic variation data onto principal components successfully reconstructed a geographic map of Europe, where PC1 captured East-West genetic variation and PC2 captured North-South variation `(Slides 26–28)`. Options A, B, and D refer to completely different case studies and algorithms covered in the lecture.

---

> [!question] Drill 4: PCA vs. t-SNE and Perplexity
> Why might a data scientist choose to use **t-SNE** instead of standard **PCA**, and what role does **perplexity** play?
> A) PCA is non-linear and preserves local structure, whereas t-SNE is linear and preserves global variance; perplexity controls data centering.
> B) PCA finds global linear structure and can distort local neighborhoods, whereas t-SNE preserves non-linear local structure; perplexity trades off local versus global neighbor representation.
> C) t-SNE eliminates the need for computing covariance matrices by dropping all eigenvalues.
> D) Perplexity determines the exact number of SNPs present in a European cohort.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** PCA is a linear global dimensionality reduction technique that can lead to local inconsistencies. t-SNE is designed for non-linear manifolds to preserve local neighborhood structure. The perplexity parameter acts as a tuning knob that governs how much weight is placed on local versus global structure (acting roughly as the number of close neighbors considered) `(Slides 33–36)`.