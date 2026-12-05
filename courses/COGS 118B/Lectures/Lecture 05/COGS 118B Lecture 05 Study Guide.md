# COGS 118B Lecture 05: Clustering and K-Means

## What this lecture is about

Until now the data came with two colored classes. In clustering you only see the data, with no labels, and the job is to find groups ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=1|S1]]). Start with what a clustering is, then build the K-means algorithm around a cost function: how good a cluster is depends on how far its points sit from its center. Then see how K-means can go wrong (bad starting centers, odd cluster shapes, outliers) and how to pick the number of clusters from the cost curve.

## What a cluster is, and why it is ambiguous

Each row of a data table (a wine with its attributes) is a point in a space whose axes are the attributes, and a cluster is a group of points that sit close together in that space. The first questions to ask are what a cluster is and when data counts as clustered ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=1|S1]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=2|S2]]).

The same points can be grouped in different valid ways. One set of points can be read as two, four or six clusters depending on how you group them, so the notion of a cluster is ambiguous ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=4|S4]]).

> [!figure] Scatterplots: the same points grouped as two, four or six clusters
> The same small point set is shown with different marker shapes and colors, labeled "Two Clusters", "Four Clusters" and "Six Clusters", with the question "How many clusters?" beside the ungrouped version. Different groupings of the same points are all plausible. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=4|S4]])

## Types of clustering

A clustering is a set of clusters. Two kinds matter ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=5|S5]]):

| Kind | Definition |
| --- | --- |
| Partitional | A division of data objects into non-overlapping subsets (clusters) such that each data object is in exactly one subset ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=5\|S5]]) |
| Hierarchical | A set of nested clusters organized as a hierarchical tree ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=5\|S5]]) |

> [!figure] Scatterplot: original points and a partitional clustering
> Points on the left are divided on the right into separate, non-overlapping ovals, each point inside exactly one. K-means is the partitional method named here. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=6|S6]])

> [!figure] Diagrams: traditional and non-traditional hierarchical clustering with dendrograms
> Points p1 to p4 are enclosed in nested ovals, and the same grouping is drawn as a tree (dendrogram) with the points along the bottom. The "traditional" version nests p2, p3, p4 inside a larger group with p1. The "non-traditional" version pairs p1 with p2 and p3 with p4. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=7|S7]])

Algorithms listed are K-means, the EM algorithm and hierarchical clustering. Density-based clustering, spectral (graph-based) clustering and shared nearest neighbor clustering are named as methods the course will not do ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=8|S8]]). K-means is the one worked in detail.

## The cost of a cluster

To compare clusterings you need a number for how good a cluster is. The question posed is how to measure the cost, or goodness, of a cluster ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=9|S9]]).

The cost of a cluster is the sum of the distances of all its points from the cluster's mean, here the squared Euclidean distance ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=9|S9]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]):

$$\text{cost}(S) = \sum_{x \in S} \|x - \mu_S\|^2$$ [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]

Here $S$ is the cluster, $x$ is a point in $S$, and $\mu_S$ is the centroid of $S$. The centroid is (typically) the mean of the points in the cluster ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]). Tight clusters have a low cost, and clusters whose points are scattered are marked not so good ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]).

> [!definition] Cost and centroid
> The cost of cluster $S$ is the total squared distance of its points to its centroid $\mu_S$. A low cost means a good cluster; a high cost means a poor one ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]).

This cost determines the shape of the clusters you get. With Euclidean distance, the clusters that win are spherical ones ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]). "Closeness" can also be measured by cosine similarity, correlation and other measures ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]]).

The cost of a whole clustering with $k$ clusters adds up the cost of each cluster ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=39|S39]]):

$$\text{cost of clustering} = \sum_{S=1}^{k} \sum_{x \in S} \|x - \mu_S\|^2$$ [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]]

where $S$ runs over the $k$ clusters, $x$ over the points in cluster $S$, and $\mu_S$ is that cluster's center ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=34|S34]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]]).

## The K-means algorithm

K-means is a partitional method ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=14|S14]]):

- Each cluster is associated with a centroid (center point).
- Each point is assigned to the cluster with the closest centroid.
- The number of clusters, K, must be specified.
- The basic algorithm is very simple.

The steps ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=23|S23]]):

```mermaid
flowchart TD
    A["1. Decide on a value for k"] --> B["2. Initialize the k cluster centers (randomly, if necessary)"]
    B --> C["3. Decide the class memberships of the N objects by assigning them to the nearest cluster center"]
    C --> D["4. Re-estimate the k cluster centers, by assuming the memberships found above are correct"]
    D --> E{"5. Did none of the N objects change membership in the last iteration?"}
    E -- "No: goto 3" --> C
    E -- "Yes" --> F["Exit"]
```

([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=23|S23]])

In your own words: pick $k$ random points from the dataset as the centers (c1, c2, c3 for $k$ = 3), find the points closest to each center, call those sets S1, S2, S3, then recompute each center as the mean of its set, and repeat ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=12|S12]]). Step 3 amounts to computing each point's distance to the three centers and labeling it with the nearest one; step 4 recomputes each center as the mean of all points assigned to it ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=15|S15]]). If the means are the same as in the previous cycle, stop ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=15|S15]]).

A worked run is shown on a 2-D scatter with three centers $k_1$, $k_2$, $k_3$ and Euclidean distance, stepping from Step 1 to Step 5 ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=24|S24]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=25|S25]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=26|S26]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=27|S27]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=28|S28]]).

> [!figure] Scatterplot: K-means, Step 1 and Step 5
> At Step 1 the three centers $k_1$, $k_2$, $k_3$ sit at their starting spots among diamond-shaped points, and each point is grouped with the nearest center. By Step 5 the centers have moved to the middle of their groups and the points are colored by cluster. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=24|S24]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=28|S28]])

> [!warning] Common confusion
> K-means is not told which points belong together. You give it $k$ and it works out the groups by alternating two moves: assign points to the nearest center, then move each center to the mean of its points. Centers start at random points of the dataset ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=12|S12]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=23|S23]]).

### Details

- Initial centroids are often chosen randomly, so the clusters produced vary from one run to another ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]]).
- K-means will converge for most of the common similarity measures ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]]).
- Most of the convergence happens in the first few iterations. Often the stopping condition is changed to "Until relatively few points change clusters" ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]]).
- Complexity is $O(n \cdot K \cdot I \cdot d)$, where $n$ is the number of points, $K$ the number of clusters, $I$ the number of iterations and $d$ the number of attributes ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]]). Handwriting multiplies 1000 points by 5 clusters by 100 iterations by 1000 attributes, and notes that big-O notation is covered in CSE 101 and CSE 12 ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]]).

> [!definition] Big O complexity
> $O(n \cdot K \cdot I \cdot d)$ grows with the number of points, clusters, iterations and attributes ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]]).

## Why the starting centers matter

Because the start is random, two runs can end differently, one "optimal" and one "sub-optimal" ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=18|S18]]).

> [!figure] Scatterplots: optimal and sub-optimal K-means clusterings of the same points
> The original points form three groups (one large on top, two small on the bottom). The optimal clustering recovers those three groups. The sub-optimal clustering splits the large top group in two and leaves the two small bottom groups sharing one cluster, so the clusters do not match the three natural groups. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=18|S18]])

Six iterations are shown from a good start in which the centers settle on the three groups ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=19|S19]]), and from a poor start in which two centers begin inside the big top group and the algorithm settles on a worse answer ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=21|S21]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=22|S22]]).

> [!figure] Scatterplots: K-means over several iterations from two different starting points
> Each panel is one iteration on the same three-group data. In one run (Iteration 6) the three centers end up on the three groups. In the other run the centers begin inside the large top group and Iteration 5 shows that group split in two while the two small bottom groups share one cluster. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=19|S19]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=20|S20]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=21|S21]])

The same problem appears with ten clusters arranged in five pairs. Starting with two initial centroids in one cluster of each pair lets K-means find all ten ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=29|S29]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=30|S30]]). Starting with some pairs having three initial centroids while others have only one leaves some clusters merged and others split ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=31|S31]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=32|S32]]).

> [!figure] Scatterplots: ten clusters, two different starting setups, Iteration 4
> Ten clusters sit in two rows of five. With two initial centroids in one cluster of each pair, the Iteration 4 result matches the ten groups. With three initial centroids in some pairs and only one in others, the Iteration 4 result does not. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=29|S29]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=31|S31]])

### Fixes for the initial centroids problem

| Approach | Note |
| --- | --- |
| Multiple runs | Helps, but probability is not on your side ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=33\|S33]]) |
| Sample and use hierarchical clustering | Determines the initial centroids ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=33\|S33]]) |
| Select more than k initial centroids, then select among these | Select the most widely separated ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=33\|S33]]) |
| Postprocessing | Listed with no explanation ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=33\|S33]]) |
| Bisecting K-means | Not as susceptible to initialization issues ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=33\|S33]]) |

## Choosing k

The cost of $k$ clusters is $\sum_{S=1}^{k}\sum_{x\in S}\|x-\mu_S\|^2$ ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]]). Because K-means is random, you run it many times for each $k$ and keep the best run: the cost across runs bounces up and down, and the lowest point is the best run for that $k$ ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=39|S39]]).

Then ask what happens to that best cost as $k$ grows. When $k = n$ (every point is its own cluster) the cost is 0 ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=40|S40]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=41|S41]]). So the cost keeps dropping as $k$ increases.

Plot the minimum obtained cost for each $k$. The curve falls steeply, then flattens. The bend where it flattens is the "elbow", and the $k$ at the elbow is the one to choose ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=41|S41]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=42|S42]]).

> [!figure] Line plot: cost of a good clustering against k, with an elbow
> Cost falls steeply from $k$ = 1, then flattens out toward $k = n$. The bend is marked "elbow" at $k$ = 4, and a second sketch marks $k^*$ at the bend. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=40|S40]])

The same idea applies to a data table of patients (rows) against genes (columns, running G1 to G10,000), where a cost drop to a flat line at $k$ = 2 or 3 points to the number of groups ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=42|S42]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=45|S45]]). When the cost drops sharply from 1 to 2 clusters and then barely changes, the data has two groups ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=45|S45]]).

## Limitations of K-means

K-means has problems when clusters differ in ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=34|S34]]):

- sizes
- densities
- non-globular shapes

and when the data contains outliers ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=34|S34]]).

> [!figure] Scatterplots: K-means on non-globular shapes (2 clusters)
> The original points form two curved, interleaved bands. K-means with two clusters cuts through the bands and returns two round-ish blobs instead of the two curved groups. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=36|S36]])

> [!figure] Scatterplots: K-means on clusters of differing sizes (3 clusters)
> The original points are a small group, a large spread-out group and another small group. K-means with three clusters splits the large group instead, so the clusters it finds do not match the original ones. ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=37|S37]])

A handwritten note beside the figure, "EM densities?", ties the EM algorithm to differing densities ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=37|S37]]).

### Overcoming the limitations

One way around them is to use many more clusters than you want and then put the pieces back together. In the example, the original points show two big groups and two small ones. K-means with many more clusters breaks each into several small pieces, and the pieces are what the plot shows; how they are combined is not explained ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=38|S38]]). The handwriting beside it asks how the K-means algorithm works ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=38|S38]]).

### The distance you choose sets the cluster shape

Squared Euclidean distance, $\|x_1 - x_2\|^2$, makes K-means find "circular" clusters ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=44|S44]]). A cosine-based distance (inverse cosine of $x_1, x_2$) is sketched with points fanning out along a ray from the origin ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=44|S44]]). An absolute-value ($|x_1 - x_2|^1$) distance finds square clusters ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=44|S44]]). Mahalanobis distance finds circular and elliptical clusters "normalized" for different density ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=44|S44]]).

> [!warning] Common confusion
> "K-means finds clusters" is incomplete: it finds the clusters that suit its cost function. Squared Euclidean distance favors spherical clusters, so a long curved cluster gets cut ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=36|S36]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=44|S44]]).

## Know for the exam

- [ ] Say what clustering is and why "how many clusters?" is ambiguous ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=1|S1]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=4|S4]])
- [ ] Distinguish partitional from hierarchical clustering ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=5|S5]])
- [ ] Write the cost of a cluster, $\sum_{x \in S} \|x - \mu_S\|^2$, define each symbol, and add it up over $k$ clusters for the cost of a clustering ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=13|S13]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]])
- [ ] Run K-means by hand: choose $k$, initialize centers, assign to nearest center, recompute means, stop when no membership changes ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=23|S23]])
- [ ] State the complexity $O(n \cdot K \cdot I \cdot d)$ and what each letter means ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=16|S16]])
- [ ] Explain why random initialization changes the result, and list the fixes: multiple runs, hierarchical sampling, widely separated centers, postprocessing, bisecting K-means ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=18|S18]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=33|S33]])
- [ ] Choose $k$ by running K-means several times per $k$, keeping the minimum cost and finding the elbow ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=35|S35]] [[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=41|S41]])
- [ ] State the cost when $k = n$ (every point its own cluster) ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=40|S40]])
- [ ] List K-means limitations: sizes, densities, non-globular shapes, outliers ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=34|S34]])
- [ ] Say which cluster shape each distance (Euclidean, absolute value, Mahalanobis) tends to find ([[COGS 118B Lecture 05 Slides - Clustering and K-Means.pdf#page=44|S44]])
