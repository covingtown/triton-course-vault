# COGS 118B Lecture 06: Hierarchical Clustering

## What this lecture is about

Hierarchical clustering builds a nested set of clusters, organized as a tree, instead of one flat partition ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]). The tree is drawn as a dendrogram, which records the sequence of merges or splits ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]). The main design question is how to measure the similarity between two clusters, and the answer (MIN, MAX, group average, centroid distance or Ward's method) changes the clusters you get ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=15|S15]], [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=22|S22]]).

## The idea: nested clusters and the dendrogram

Hierarchical clustering produces a set of nested clusters organized as a hierarchical tree ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]). The picture of nested circles and the picture of the tree are two views of the same result: each circle that contains smaller circles corresponds to a branch point in the tree ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=1|S1]]).

> [!figure] Diagrams: nested clusters and their dendrograms
> Two panels pair a drawing of points p1 to p4 with the dendrogram for it. In the "traditional" version, p2 and p3 are enclosed together, then p4 joins them, and finally p1 joins to make the whole set. In the "non-traditional" version, p1 and p2 form one cluster, p3 and p4 form another, and the two join at the top. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=1|S1]])

A dendrogram is a tree-like diagram that records the sequences of merges or splits ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]). The leaves along the bottom are the individual points. The vertical axis is a scale from 0 to 0.2 ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]).

> [!figure] Dendrogram: six points and the matching nested-cluster plot
> The dendrogram has leaves in the order 1, 3, 2, 5, 4, 6 and a vertical axis running from 0 to 0.2 in steps of 0.05. Next to it, the same six points are drawn with nested loops: 1 and 3 together, 2 and 5 together, and 4 joined to the 2-5 group, then 6 outside. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]])

### Reading a dendrogram by cutting it

You choose the number of clusters after the tree is built, by drawing a horizontal line across the dendrogram. The number of branches the line crosses is the number of clusters. In the six-point example, a line at a given height crosses four branches and leaves four clusters, with the distance between merges marked on the vertical axis ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]). A handwritten margin note contrasts 5 clusters with 3 ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=1|S1]]).

> [!figure] Hand-drawn dendrogram built from the six points
> A sketched tree over the points 1, 3, 2, 5, 4, 6. Points 1 and 3 join first; 2 and 5 join; that pair then merges with 4; finally everything merges with 6. A blue double arrow marks the vertical gap between the 2-5 merge and the merge with 4, and a drawn cluster around 4, 2 and 5 marks the distance being measured. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=3|S3]])

> [!figure] Dendrogram and cluster picture with cut positions marked
> An 11-point example (leaves 3, 4, 1, 2, 9, 10, 7, 8 and others) is drawn as a tree beside nested circles of the same points. Red vertical marks and the numbers 5, 11 and 6 label branches at different heights. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=21|S21]])

## Strengths

- You do not have to assume any particular number of clusters ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=4|S4]]).
- Any desired number of clusters can be obtained by cutting the dendrogram at the proper level ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=4|S4]]).
- The clusters may correspond to meaningful taxonomies, for example in the biological sciences (the animal kingdom, phylogeny reconstruction) ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=4|S4]]).

## Two directions: agglomerative and divisive

There are two main types of hierarchical clustering ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=5|S5]]).

| Type | Start | Each step | Stop |
|---|---|---|---|
| Agglomerative (bottom-up) | The points as individual clusters | Merge the closest pair of clusters | Until only one cluster (or k clusters) is left |
| Divisive (top-down) | One all-inclusive cluster | Split a cluster | Until each cluster contains a point (or there are k clusters) |

([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=5\|S5]])

> [!figure] Diagram: bottom-up versus top-down on five points
> Five points p, q, r, s, t sit at the leaves of a tree; the root is {p, q, r, s, t}. The tree splits into {p, q} and {r, s, t}, and {r, s, t} splits into r and {s, t}. An upward arrow labeled Agglomerative (Bottom-Up) runs beside the tree and a downward arrow labeled Divisive (Top-Down) runs on the other side. A stack of four small panels on the left shows the same points being grouped step by step. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=24|S24]])

```mermaid
flowchart TD
    A["p, q, r, s, t"] --> B["p, q"]
    A --> C["r, s, t"]
    B --> p
    B --> q
    C --> r
    C --> D["s, t"]
    D --> s
    D --> t
```

([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=24|S24]])



## The agglomerative procedure

1. **Start.** Every point is its own cluster, and you have a proximity matrix ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=7|S7]]). A handwritten note marks the data as an $n \times d$ matrix, and the proximity matrix as $n \times n$ and symmetric ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=7|S7]]).
2. **Intermediate situation.** After some merging steps you have some clusters, for example C1 to C5 ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=8|S8]]).
3. **Merge.** Merge the two closest clusters (C2 and C5 in the example, circled with a dotted ellipse) ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=9|S9]]).
4. **Update.** After merging, the question is how to update the proximity matrix ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=10|S10]]). The new cluster C2 U C5 needs a distance to C1, C3 and C4, and that depends on how you define inter-cluster similarity ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=10|S10]]).
5. **Repeat** until one cluster (or k clusters) is left ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=5|S5]]).

> [!figure] Diagram: clusters before and after the merge of C2 and C5
> Gray blobs labeled C1, C2 U C5, C3 and C4 sit above a row of points p1, p2, p3, p4, ..., p9, p10, p11, p12. Hand-drawn dendrograms on the points show the merge history. Handwritten notes ask whether C1 is closer to C3 or to C2 U C5, and list three ways to compare clusters: combine the points of the clusters, use the distance between centroids, or imagine going from one circle to another. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=10|S10]])

## How to define inter-cluster similarity

Everything hinges on this step. The options are ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=15|S15]]): MIN, MAX, group average, distance between centroids, and other methods driven by an objective function, with Ward's method (which uses squared error) as the example ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=15|S15]]).

| Method | What it measures between two clusters | Slide |
|---|---|---|
| MIN | The link between the two closest points, one from each cluster | [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=16\|S16]] |
| MAX | The link between the two farthest points, one from each cluster | [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=17\|S17]] |
| Group average | All pairs of points, one from each cluster, are connected (and averaged) | [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=18\|S18]] |
| Distance between centroids | The line between the two cluster centroids (marked x) | [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=19\|S19]] |
| Ward's method | How much the squared error rises on merging (below) | [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20\|S20]] |

> [!figure] Diagram: the MIN link between two cluster blobs
> Two outlined blobs, each with several dots; a single yellow line joins the closest pair of points across the gap. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=16|S16]])

> [!figure] Diagram: the MAX link between two cluster blobs
> The same two blobs; a single yellow line joins the farthest pair of points, one on the far left of the first blob and one on the far right of the second. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=17|S17]])

> [!figure] Diagram: group average links between two cluster blobs
> The same two blobs, now with a dense set of yellow lines joining every point in one blob to every point in the other. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=18|S18]])

> [!figure] Diagram: distance between centroids
> The same two blobs, with a red x marking the centroid of each and one yellow line joining the two centroids. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=19|S19]])

A handwritten note beside these methods labels the group-average case the "communication network" picture, with lines running between all pairs of points ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=12|S12]]).

### Ward's distance

Ward's method says that the distance between two clusters, $A$ and $B$, is how much the sum of squares will increase when we merge them ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20|S20]]):

$$\Delta(A,B) = \sum_{i \in A \cup B} \|\vec{x}_i - \vec{m}_{A \cup B}\|^2 - \sum_{i \in A} \|\vec{x}_i - \vec{m}_A\|^2 - \sum_{i \in B} \|\vec{x}_i - \vec{m}_B\|^2$$ ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20|S20]])

$$= \frac{n_A n_B}{n_A + n_B} \|\vec{m}_A - \vec{m}_B\|^2$$ ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20|S20]])

A handwritten note gives the left-hand side as $\text{Cost}(A+B) - \text{Cost}(A) - \text{Cost}(B)$ ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20|S20]]).

The cost of a cluster is the sum of squared distances from its points to the cluster mean: $\sum_{x \in S} (x - \mu_S)^2$ ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=12|S12]]). The comparison is written $\text{Cost}(x) + \text{Cost}(y) < \text{Cost}(x+y)$ ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=13|S13]]). Ward's distance is how much the sum of squares increases when two clusters are merged ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20|S20]]). The same idea is also written as a ratio, $\dfrac{\text{Cost}(z+x)}{\text{Cost}(z)+\text{Cost}(x)}$, the factor by which the cost went up by combining x and z ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=13|S13]]). Ward's distance is the linkage method for the distance between clusters ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=13|S13]]).

> [!figure] Handwritten notes: cost of a cluster and Ward's idea
> A drawing of nested clusters in red, green and blue next to the formulas above. A list on the right names Min, Max, Centroids and Average, with "Min" pointing to "MAPS" and "Average" labeled "communication network". Below it, three sketches show clusters A, B and C with lines of different colors for different linkages. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=12|S12]])

## How the linkage changes the result

The same data clustered with four linkages gives different partitions ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=22|S22]]).

> [!figure] Scatterplot grid: single, average, complete and Ward linkage on three datasets
> Twelve panels in three rows and four columns. The columns are Single Linkage, Average Linkage, Complete Linkage and Ward Linkage, and each panel is labeled with a run time (.02s for single linkage, .04s to .06s for the others). Row 1 is two concentric rings: single linkage separates the inner ring from the outer ring, while average, complete and Ward linkage cut both rings into halves. Row 2 is two interleaved crescents: single linkage separates them correctly, and the others do not cleanly. Row 3 is three blobs of different sizes: single linkage fails to split the large group, and Ward linkage splits it into three groups. Hand-drawn circles mark single linkage in rows 1 and 2 and the Ward column in rows 1 and 2, and a box marks Ward linkage in row 3, and single linkage is labeled "min" and complete linkage "max". ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=22|S22]])

What to take from it: single linkage separates the rings and the crescents, and Ward linkage splits the blobs into three groups ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=22|S22]]). Single linkage was the fastest in these runs ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=22|S22]]).

## Examples from the lecture

> [!figure] Heatmap: annual temperature anomalies in Australian locations, 1961-2018
> A grid of colored cells, one row per location and one column per year, with a dendrogram on the left side that groups the rows. Blue cells are below the 1961-1990 average and red cells above. Handwritten marks note that 1961 to 2018 runs along the columns, the records are for different cities, and that clusters of rows (circled) group cities with similar patterns. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=6|S6]])

> [!figure] Heatmap: gene-expression matrix clustered on both axes
> A matrix with a dendrogram along the top and another along the left side. Handwritten labels mark the top dendrogram as grouping individuals and the left dendrogram as grouping genes. Red and blue show the level of differential expression. Clustering rows and columns together is the use shown. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=14|S14]])

> [!figure] Software screenshot: hierarchical clustering window on a population of animals
> A hierarchical-clustering tool with a Linkage drop-down set to "Complete linkage", a dendrogram colored by cluster, and a cutoff line near 3.0 on the distance axis. The leaves are labeled by animal type (mammal, reptile, invertebrate, fish, amphibian, bird) and the colored groups largely follow those types. Handwritten notes read "3 strategies" and sketches three curve shapes beside it. ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=23|S23]])

The output of a hierarchical algorithm is the dendrogram, an upside-down tree ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=21|S21]]).

## Know for the exam

- [ ] Define hierarchical clustering and a dendrogram ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=2|S2]]).
- [ ] State the strengths of hierarchical clustering, including no fixed number of clusters and cutting at the proper level ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=4|S4]]).
- [ ] Contrast agglomerative (bottom-up) with divisive (top-down) clustering ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=5|S5]], [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=24|S24]]).
- [ ] Walk through the agglomerative steps: proximity matrix, merge the closest pair, update the matrix ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=7|S7]], [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=9|S9]], [[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=10|S10]]).
- [ ] Describe MIN, MAX, group average, centroid distance and Ward's method ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=15|S15]]).
- [ ] Write Ward's distance as the rise in sum of squares on merging and as $\frac{n_A n_B}{n_A + n_B} \|\vec{m}_A - \vec{m}_B\|^2$ ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=20|S20]]).
- [ ] Say how the choice of linkage changes the clusters on rings, crescents and blobs ([[COGS 118B Lecture 06 Slides - Hierarchical Clustering.pdf#page=22|S22]]).
