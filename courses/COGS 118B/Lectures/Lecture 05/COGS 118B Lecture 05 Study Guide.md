# COGS 118B — Lecture 05: Clustering and K-Means

> [!abstract] Executive Summary & Scope
> This study guide provides a comprehensive examination of unsupervised learning through data clustering, focusing specifically on partition-based algorithms and the foundational $K$-means algorithm. It covers the core mathematical and operational mechanics of clustering, distance metrics, cost functions, time complexity, centroid initialization dependencies, and inherent algorithmic limitations regarding non-globular shapes, varying cluster sizes, densities, and outliers. All principles are strictly grounded in the source lecture slides.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Clustering & Taxonomy of Clusterings (Slides 1–7)
* **The Unsupervised Setting (Slides 1–4):**
  * Clustering transitions machine learning from supervised settings (where data points possess explicit class labels or target colors) to unsupervised settings where an algorithm observes raw, unlabeled data and must infer underlying structural organization `(Slides 1)`.
  * The fundamental notion of a "cluster" is inherently ambiguous and dependent on the analytical lens applied to the data. For instance, the same spatial distribution of points can be interpreted validly as six clusters, two clusters, or four clusters depending on resolution and criteria `(Slides 4)`.
* **Partitional vs. Hierarchical Clustering (Slides 5–7):**
  * **Partitional Clustering:** A division of data objects into non-overlapping subsets (clusters) such that each individual data object belongs to **exactly one** subset `(Slides 5)`. This includes standard partition approaches and distribution clustering.
  * **Hierarchical Clustering:** A set of nested clusters organized as a hierarchical tree structure, visualizable via a traditional or non-traditional dendrogram that depicts nested relationships among points ($p_1, p_2, p_3, p_4$) across successive merging or splitting thresholds `(Slides 5, 7)`.

### Overview of Clustering Algorithms & K-Means Foundations (Slides 8–16)
* **Algorithmic Landscape (Slide 8):**
  * Major algorithmic families include $K$-means, Expectation-Maximization (EM-Algorithm), Hierarchical clustering, Density-based clustering, Spectral Clustering (Graph-based), and Shared Nearest Neighbor Clustering (SNN) `(Slides 8)`. 
  * Course coverage focuses on core partitions like $K$-means and EM, omitting density, spectral, and SNN methods `(Slides 8)`.
* **K-Means Cost Function & Mechanics (Slides 13–16):**
  * The $K$-means cost function governs cluster formation and directly determines the geometric shape of the resulting clusters `(Slides 13)`.
  * **Centroid Definition:** The centroid is typically calculated as the arithmetic mean of all data points assigned to that cluster `(Slides 13)`.
  * **Distance & Closeness Metrics:** "Closeness" between data points and centroids is quantified via mathematical distance or similarity metrics, including Euclidean distance, cosine similarity, and correlation coefficients `(Slides 13)`.
  * **Algorithmic Core:** $K$-means is a partitional clustering approach where each cluster associates with a center point (centroid), points are assigned to the closest centroid, and the number of clusters $K$ **must be specified** a priori `(Slides 14)`.
  * **Initialization & Convergence:** Initial centroids are often chosen randomly, meaning produced clusters vary across independent runs. The algorithm converges for common similarity measures, with the vast majority of convergence occurring during the initial few iterations `(Slides 16)`.
  * **Stopping Conditions & Complexity:** Execution frequently stops when relatively few points change cluster assignments between iterations `(Slides 16)`. The computational time complexity is formally expressed as $\mathcal{O}(n \cdot K \cdot I \cdot d)$, where $n$ is the number of data points, $K$ is the number of clusters, $I$ is the number of iterations, and $d$ is the number of attributes/dimensions `(Slides 16)`.

### Step-by-Step Execution, Initialization Sensitivity, and Solutions (Slides 18–33)
* **Algorithmic Procedure (Slide 23):**
  1. Decide on a value for $K$.
  2. Initialize the $K$ cluster centers (randomly, if necessary).
  3. Determine class memberships of the $N$ objects by assigning them to the nearest cluster center.
  4. Re-estimate the $K$ cluster centers by assuming the computed memberships are correct.
  5. Check termination: If **none** of the $N$ objects changed membership in the last iteration, exit. Otherwise, return to Step 3 `(Slides 23)`.
* **Initialization Sensitivity & Trajectory Divergence (Slides 18–22, 29–32):**
  * Choice of initial centroids drastically dictates whether the algorithm reaches an **optimal clustering** or a **sub-optimal clustering** (trapped in local minima) `(Slides 18)`.
  * Tracing iterations (e.g., Iterations 1 through 6) demonstrates how poor initial placement can distort final cluster boundaries, especially in complex multi-cluster datasets (e.g., 10-cluster examples where starting centroids are improperly split or combined within true cluster pairs) `(Slides 19–22, 29–32)`.
* **Mitigation Strategies for Initialization Problems (Slide 33):**
  * *Multiple random runs:* Run the algorithm repeatedly, though statistical probability is not guaranteed to favor finding the global optimum.
  * *Hierarchical sampling:* Sample the dataset and apply hierarchical clustering to determine intelligent initial centroids.
  * *Over-selection:* Select more than $K$ initial centroids initially, then filter down to the most widely separated subset.
  * *Post-processing* and *Bisecting K-means*: Utilizing specialized divisive approaches (Bisecting $K$-means) that are substantially less susceptible to poor random initialization `(Slides 33)`.

### Limitations and Overcoming K-Means Failures (Slides 34–38)
* **Structural Failure Modes (Slide 34):**
  * $K$-means encounters severe optimization failures when true underlying clusters exhibit differing **sizes**, differing **densities**, or **non-globular (non-convex) shapes** `(Slides 34)`.
  * The algorithm is highly sensitive to noise and outliers, which pull mean-based centroids away from true cluster centers `(Slides 34)`.
* **Visualizing Failures & Corrections (Slides 36–38):**
  * *Non-globular shapes:* $K$-means forces linear Voronoi-like partitioning, failing when clusters wrap around each other or form complex manifolds `(Slides 36)`.
  * *Differing sizes:* Centroid means skew toward larger or denser groupings, misclassifying boundary points of smaller valid clusters `(Slides 37)`.
  * Advanced adjustments or alternative formulations are required to overcome these geometric limitations `(Slides 38)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Partitional Clustering** | A division of data objects into non-overlapping subsets (clusters) such that each data object resides in **exactly one** subset, encompassing distribution clustering `(Slides 5)`. |
| **Hierarchical Clustering** | A set of nested clusters organized hierarchically into a tree structure, visually evaluated through traditional or non-traditional dendrograms showing nested point relationships `(Slides 5, 7)`. |
| **Centroid** | The center point of a cluster, typically computed as the arithmetic mean vector of all data points assigned to that specific cluster subset `(Slides 13)`. |
| **K-Means Cost Function** | An optimization objective function measuring the within-cluster dispersion or cost for cluster set $S$, dictating the geometric shape and compactness of resulting clusters `(Slides 13)`. |
| **Time Complexity ($\mathcal{O}(n K I d)$)** | The computational scaling metric for $K$-means where $n$ is total points, $K$ is cluster count, $I$ is iteration count, and $d$ is the number of attributes/features `(Slides 16)`. |
| **Bisecting K-Means** | A modified hierarchical variant of $K$-means that splits clusters iteratively, providing greater robustness against poor random centroid initialization `(Slides 33)`. |
| **Non-Globular Shape Limitation** | An algorithmic failure mode where $K$-means fails to correctly partition data whose true clusters form non-convex, elongated, or intertwined spatial geometries `(Slides 34, 36)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Unlabeled Dataset"] --> B["Specify Number of Clusters K"]
    B --> C["Initialize K Centroids (Randomly or via Sampling)"]
    C --> D["Step 3: Assign N Objects to Nearest Centroid (Euclidean / Cosine / Correlation)"]
    D --> E["Step 4: Re-estimate K Centroids as Cluster Means"]
    E --> F{"Check Stopping Condition: Did any points change membership?"}
    F -- "Yes (Points Changed)" --> D
    F -- "No (Convergence Reached)" --> G["Final Partitional Clustering Output"]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style G fill:#bbf,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

* **K-Means Time Complexity Formulation:**
  $$\mathcal{O}(n \cdot K \cdot I \cdot d)$$
  * Where:
    * $n = \text{number of data points}$
    * $K = \text{number of clusters}$
    * $I = \text{number of iterations until convergence}$
    * $d = \text{number of attributes (dimensions)}$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Algorithmic Stopping Condition and Complexity
> In $K$-means clustering, what defines the standard termination criterion, and how do the parameters $n, K, I,$ and $d$ interact within its computational complexity formula?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > The standard termination condition occurs when **none of the $N$ objects change their cluster membership** in the most recent iteration (or when relatively few points change clusters). 
> > The time complexity is expressed as $\mathcal{O}(n \cdot K \cdot I \cdot d)$, where $n$ represents the total number of data points, $K$ is the specified number of clusters, $I$ is the total number of iterations performed prior to convergence, and $d$ is the dimensionality (number of attributes) of each data point.

---

> [!question] Drill 2: Initialization Sensitivity and Local Minima
> Why does $K$-means frequently produce varying cluster configurations across independent runs, and what mathematical/geometric phenomenon causes this?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > $K$-means relies on initial centroids that are often chosen randomly. Because the cost function is non-convex, different initial centroid placements can trap the iterative optimization process in **sub-optimal local minima** rather than reaching the optimal global clustering. This results in widely varying cluster outputs from one run to another unless advanced initialization methods (like hierarchical sampling or bisecting) are employed.

---

> [!question] Drill 3: Limitations in Data Geometry and Distribution
> Under what structural data conditions does standard $K$-means fail to yield valid clusters, and why does this failure occur?
>
> > [!faq]- Click.to reveal solution
> > **Answer:** 
> > $K$-means fails when clusters exhibit differing **sizes**, differing **densities**, or **non-globular (non-convex) shapes**, as well as when the data contains significant **outliers**. 
> > This failure occurs because $K$-means relies on Euclidean distance to mean-based centroids, which inherently enforces convex, spherical Voronoi partitions that cannot wrap around complex manifolds, nor can they appropriately balance boundaries when cluster densities or point counts vary wildly.