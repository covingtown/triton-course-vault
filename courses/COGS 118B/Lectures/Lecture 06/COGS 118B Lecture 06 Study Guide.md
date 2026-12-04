# COGS 118B — Lecture 06: Hierarchical Clustering

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture introduces **Hierarchical Clustering**, an unsupervised learning framework that constructs a nested set of clusters organized as a hierarchical tree, visually represented via a **dendrogram**. Unlike flat partitioning algorithms (e.g., $k$-means), hierarchical clustering does not require a pre-specified number of clusters ($k$); instead, the desired granularity is obtained by "cutting" the dendrogram at an appropriate threshold level. The module covers the fundamental dichotomy between **Agglomerative (Bottom-Up)** and **Divisive (Top-Down)** approaches, details proximity matrix updates during intermediate merging steps, and evaluates structural linkage criteria—including **MIN (Single-Link)**, **MAX (Complete-Link)**, **Group Average**, **Centroid Distance**, and **Ward's Method** (which minimizes squared error).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations and Core Representation (Slides 1–4)
* **Definition and Output**: Hierarchical clustering produces a set of nested clusters organized as a hierarchical tree structure `(Slides 1–2)`.
* **Dendrogram Visualization**: 
  * Defined as a tree-like diagram that records the chronological sequences of cluster merges (in agglomerative clustering) or splits (in divisive clustering) `(Slide 2)`.
  * The vertical or horizontal axis encodes distance/dissimilarity thresholds at which merges or splits occur `(Slide 2)`.
* **Major Strengths**:
  * **No Pre-specified $k$**: Does not require assuming any particular number of clusters beforehand `(Slide 4)`.
  * **Arbitrary Resolution**: Any desired number of clusters can be obtained post-hoc by "cutting" the dendrogram at the proper hierarchical level `(Slide 4)`.
  * **Taxonomic Alignment**: Naturally corresponds to meaningful biological and scientific taxonomies, such as animal kingdoms and phylogeny reconstructions `(Slide 4)`.

### Algorithmic Taxonomies: Agglomerative vs. Divisive (Slides 5, 24)
* **Agglomerative (Bottom-Up) Approach**:
  * *Initialization*: Start with each individual data point treated as its own singleton cluster, along with a pairwise proximity matrix `(Slides 5, 7, 24)`.
  * *Iteration*: At each successive step, merge the closest pair of clusters until only a single all-inclusive cluster (or $k$ clusters) remains `(Slides 5, 24)`.
* **Divisive (Top-Down) Approach**:
  * *Initialization*: Start with one all-inclusive cluster containing all data points `(Slides 5, 24)`.
  * *Iteration*: At each successive step, recursively split a cluster until each cluster contains exactly one point (or until $k$ clusters are reached) `(Slides 5, 24)`.

### Iterative Execution and Proximity Matrix Updates (Slides 7–10)
* **Starting Situation**:
  * Bottom-up execution begins with $N$ individual points ($p_1, p_2, \dots, p_N$) and an initial $N \times N$ proximity matrix `(Slide 7)`.
* **Intermediate Situations**:
  * After executing several merging steps, the system contains a mixed set of clusters ($C_1, C_2, C_3, C_4, C_5$) alongside remaining individual points `(Slide 8)`.
  * To progress, the algorithm identifies the two closest active clusters—for example, $C_2$ and $C_5$ `(Slide 9)`.
* **Post-Merge Matrix Update**:
  * Upon merging $C_2$ and $C_5$ into a single combined entity ($C_2 \cup C_5$), the central algorithmic challenge is updating the proximity matrix to reflect distances between the new compound cluster and all remaining clusters/points `(Slide 10)`.

### Inter-Cluster Similarity and Linkage Criteria (Slides 15–20)
* **Overview of Linkage Methods**: Inter-cluster distance or similarity can be operationalized through several distinct criteria `(Slides 15–19)`:
  1. **MIN (Single-Link)**: Defines inter-cluster similarity as the minimum distance between any single pair of points drawn from separate clusters.
  2. **MAX (Complete-Link)**: Defines inter-cluster similarity as the maximum distance between any single pair of points drawn from separate clusters.
  3. **Group Average**: Computes the average pairwise distance between all possible pairs of points across the two clusters.
  4. **Distance Between Centroids**: Measures the Euclidean or metric distance between the geometric center (centroid) of each cluster.
  5. **Objective Function-Driven Methods**: Optimizes specific global criteria, such as variance reduction.
  6. **Ward’s Method**: An objective-function approach that merges clusters based on minimizing the total within-cluster squared error (analogous to $k$-means variance minimization) `(Slides 15–20)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Hierarchical Clustering** | An unsupervised clustering framework generating a nested sequence of partitions, represented as a tree of clusters `(Slides 1–2)`. |
| **Dendrogram** | A tree-like diagram tracking the step-by-step sequence of cluster merges (agglomerative) or splits (divisive) mapped against proximity values `(Slide 2)`. |
| **Agglomerative Clustering** | A bottom-up algorithm initializing each point as a singleton cluster and iteratively merging the closest cluster pairs until termination `(Slides 5, 24)`. |
| **Divisive Clustering** | A top-down algorithm initializing all data points in a single cluster and iteratively splitting clusters until singleton points or $k$ clusters are reached `(Slides 5, 24)`. |
| **Proximity Matrix** | A pairwise distance or similarity matrix updated dynamically at each algorithmic step to reflect distances between active clusters and remaining points `(Slides 7–10)`. |
| **MIN (Single-Link)** | Inter-cluster distance metric defined as the shortest distance between any two points in separate clusters `(Slides 15–19)`. |
| **MAX (Complete-Link)** | Inter-cluster distance metric defined as the greatest distance between any two points in separate clusters `(Slides 15–19)`. |
| **Group Average** | Inter-cluster distance metric calculated as the mean distance across all cross-cluster point pairs `(Slides 15–19)`. |
| **Centroid Distance** | Inter-cluster distance measured directly between the mean vectors (centroids) of two respective clusters `(Slides 15–19)`. |
| **Ward’s Method** | An objective-function-driven agglomerative linkage technique that merges clusters to minimize the increase in total within-cluster squared error `(Slides 15–20)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Hierarchical Clustering Framework"] --> B["Agglomerative (Bottom-Up)"]
    A --> C["Divisive (Top-Down)"]
    
    B --> D["Initialize: N Singleton Clusters & Proximity Matrix"]
    D --> E["Identify Closest Pair of Clusters"]
    E --> F["Merge Closest Clusters"]
    F --> G["Update Proximity Matrix"]
    G --> H{"Target Reached? (1 or k clusters)"}
    H -- "No" --> E
    H -- "Yes" --> I["Output Final Dendrogram"]

    C --> J["Initialize: Single All-Inclusive Cluster"]
    J --> K["Select Cluster to Split"]
    K --> L["Partition Cluster Elements"]
    L --> M{"Target Reached? (N or k clusters)"}
    M -- "No" --> K
    M -- "Yes" --> I

    subgraph Linkage["Criteria"]
        N["MIN (Single-Link)"]
        O["MAX (Complete-Link)"]
        P["Group Average"]
        Q["Centroid Distance"]
        R["Ward's Method (Squared Error)"]
    end
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While general principles of squared error minimization and distance metrics govern linkage choices such as Ward's method `(Slides 15–20)`, explicit mathematical equations were not formally typeset in the provided slide text corpus.)*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Core Mechanics of Agglomerative Clustering
> What is the primary operational difference between the initialization step of agglomerative hierarchical clustering versus divisive hierarchical clustering?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Agglomerative clustering is a bottom-up approach that initializes by treating every individual data point as its own separate singleton cluster and relies on an initial pairwise proximity matrix `(Slides 5, 7, 24)`. Conversely, divisive clustering is a top-down approach that initializes by grouping all data points into a single, all-inclusive root cluster before recursively splitting them `(Slides 5, 24)`.

---

> [!question] Drill 2: Flexibility of Dendrogram Cuts
> Why is hierarchical clustering considered advantageous when the true underlying number of clusters $k$ in a dataset is unknown prior to analysis?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Hierarchical clustering does not require the user to pre-specify a fixed number of clusters $k$ during algorithm execution `(Slide 4)`. Instead, the algorithm generates a full dendrogram representing all nested granularities, allowing the analyst to extract any desired number of clusters post-hoc simply by "cutting" the dendrogram at the appropriate height or distance threshold `(Slide 4)`.