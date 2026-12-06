# COGS 108 Lecture 10: Dimensionality Reduction PCA

## What this lecture is about

Dimensionality reduction takes data with many numeric variables and boils it down to a smaller set of variables that still carries the main patterns ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=3|S3]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=4|S4]]). Principal component analysis (PCA) is the main method: it builds new variables as weighted combinations of the old ones, ordered by how much variability they capture ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=9|S9]]). The aim is to know what a principal component is, how to decide how many to keep, and how to read the results through two case studies, UK diets and European genetics. The topic closes with PCA's limits and two non-linear alternatives, manifold learning and t-SNE ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=32|S32]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=33|S33]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=35|S35]]).

## Why reduce dimensions

Dimensionality reduction reduces quantitative data to a manageable set of quantitative variables, which can reveal underlying patterns or serve as inputs to a model such as regression or classification ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=4|S4]]). It is used two ways ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=6|S6]]):

- **Like EDA for wide datasets.** Gain insight and see how the variables relate to one another.
- **As a feature transformation.** Feed the new variables into a model or predictor. Fewer variables means less data needed and easier learning or modeling.

Dimensionality reduction sits alongside the other EDA tools: univariate views (histogram, density plot, bar plot) look at one variable, bivariate views (boxplot, scatterplot, grouped bar plot) at two, and dimensionality reduction (PCA, ICA, clustering) projects high-dimensional data into a lower-dimensional space ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=7|S7]]).

Use cases ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=5|S5]]):

| Setting | Data | Goal |
|---|---|---|
| Industrial monitoring | Thousands of sensors, reduced to a few features so an interpretable model can be built | Predict process failure from sensors |
| Diet around the world | Amount of foods eaten among populations | Identify diet similarity among populations |
| Genetic ancestry | Genetic variation | Determine ancestral origins and learn about our genetic history |

## Principal components and loadings

> [!definition]
> **Principal component (PC):** a linear combination of the predictor variables. **Loadings** (also called weights): the weights that transform the predictors into components. **Screeplot:** the variance explained by each component ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=8|S8]]).

The goal is to combine many numeric predictors into a smaller set of variables, each a weighted linear combination of the originals. This smaller set "explains" most of the variability of the full set while using many fewer dimensions. The loadings show the relative contribution of each original variable to each new PC ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=9|S9]]).

### The two-variable case

With two variables, X<sub>1</sub> and X<sub>2</sub>, there are two principal components Z<sub>i</sub> (i = 1 or 2):

$$Z_i = w_{i,1}X_1 + w_{i,2}X_2$$ [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=10|S10]]

Here w<sub>i,1</sub> and w<sub>i,2</sub> are the weightings (loadings) that transform the original variables into principal components. Z<sub>1</sub> is the first principal component (PC1), the linear combination that best explains the total variance ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=10|S10]]).

> [!figure] Scatterplot: Chevron (CVX) against ExxonMobil (XOM) stock returns
> A cloud of dots runs from lower left to upper right inside an ellipse, with CVX on the horizontal axis and XOM on the vertical. PC1 and PC2 are the dotted lines on the plot. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=11|S11]])

PC1 is the linear combination that best explains the total variance ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=10|S10]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=11|S11]]).

### The recipe

PCA follows five steps ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=12|S12]]):

```mermaid
flowchart TD
    A["1. Center the data"] --> B["2. Compute covariance matrix"]
    B --> C["3. Compute eigenvectors and eigenvalues of covariance matrix"]
    C --> D["4. (Optional) subset eigenvectors by picking the m largest eigenvalues"]
    D --> E["5. Project datapoints into PCs by multiplying with eigenvectors"]
```
([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=12|S12]])

### Beyond two variables

PCA is most useful for high-dimensional data, so the idea extends to many predictors ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=13|S13]]):

1. Combine all predictors in a linear combination.
2. Assign weights that optimize the collection of the covariation to the first PC (Z<sub>1</sub>), which maximizes the percent of total variance explained.
3. Repeat step 2 to generate a new predictor Z<sub>2</sub> (the second PC) with different weights. By definition Z<sub>1</sub> and Z<sub>2</sub> are uncorrelated. Continue until you have as many PCs as original predictors.
4. Retain as many components as are needed to account for most of the variance.

So p predictors give p PCs, and you then keep only the first few ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=13|S13]]).

## Worked example: S&P 500 stocks

The data are 5648 days (1993-2015) of returns for 517 stocks, one column per stock, one row per day. The example focuses on 16 top companies ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=14|S14]]).

> [!figure] Table: daily returns in the S&P 500 data
> A spreadsheet of daily return values with one row per date (starting 1/29/93) and one column per stock ticker (ADS, CA, MSFT, RHT, CTSH, CSC, EMC, IBM and others). Many early cells are 0. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=14|S14]])

### How many components? The screeplot

> [!figure] Bar chart: screeplot for a PCA of top stocks from the S&P 500
> Ten bars, Comp.1 to Comp.10, with eigenvalues on the vertical axis. Comp.1 is far taller than the rest (a little above 3.0), Comp.2 is about 1.0, and the bars shrink steadily to near zero by Comp.10. No values are printed on the bars. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=15|S15]])

The shape is the lesson. A good screeplot has a sharp reduction in the size of the eigenvalues, like a cliff, with the smaller eigenvalues forming "rubble" (scree is loose stones lying at the base of a cliff). When the eigenvalues drop dramatically, an additional component adds relatively little to the information already extracted ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=15|S15]]).

Four ways to choose how many PCs to keep ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=17|S17]]):

| Option | Rule |
|---|---|
| 1 | Look at the screeplot for the elbow |
| 2 | Percent of variance explained (for example 80%) |
| 3 | Inspect loadings for an intuitive interpretation |
| 4 | Cross-validation |

### Reading the loadings

> [!figure] Bar charts: loadings of PCs 1-5 for 16 stocks
> Five stacked panels (Comp.1 to Comp.5), each with one bar per stock (AAPL, AXP, COP, COST, CSCO, CVX, HD, INTC, JPM, MSFT, SLB, TGT, USB, WFC, WMT, XOM). Comp.1 bars are all negative. In Comp.2 about ten stocks have sizable bars, positive and negative. In Comp.3 to Comp.5 a few stocks stand out with large bars while most are near zero. No values are printed. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=16|S16]])

Each PC gets an interpretation from which stocks carry large loadings ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=16|S16]]):

| PC | Interpretation |
|---|---|
| PC1 | Overall stock market trend |
| PC2 | Price change of energy stocks |
| PC3 | Movements of Apple and CostCo |
| PC4 | Movements of Schlumberger to other stocks |
| PC5 | Financial companies |

## Plots for reading PCA output

Three plots recur in PCA analysis ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=20|S20]]):

- **Plot of the top PCs** (PC1 against PC2): can reveal groupings within your data.
- **Screeplot:** helps identify how many PCs to consider. Look for the elbow.
- **Loadings plot:** shows how much weight each variable has on each PC. In the worked example, NPC2 and CHIT1 strongly influence PC1, while GBA and LCAT have more say in PC2.

> [!figure] Three plots: PC1 vs PC2 scatter, screeplot and loadings plot
> The scatterplot plots points in three colors (Groups 1 to 3 of a four-group legend), which separate along PC1 and PC2. The screeplot is a line of eigenvalue against number of PCs (1 to 10) that drops steeply and then flattens. The loadings plot draws one arrow per variable from the origin in PC1-PC2 space, labeled with names such as NPC2, CHIT1, GBA and LCAT. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=20|S20]])

## Key ideas of PCA

1. PCs are linear combinations of the predictor variables, so PCA works on numeric data only.
2. They are calculated to minimize correlation between components, which minimizes redundancy.
3. A limited number of components will typically explain most of the variance in the outcome variable.
4. A limited set of PCs can be used in place of the original predictors, which is the dimensionality reduction.

([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=19|S19]])

## Case study: diet in the UK

The data: 17 foods across 4 countries ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=21|S21]]).

| Food | England | N Ireland | Scotland | Wales |
|---|---|---|---|---|
| Alcoholic drinks | 375 | 135 | 458 | 475 |
| Beverages | 57 | 47 | 53 | 73 |
| Carcase meat | 245 | 267 | 242 | 227 |
| Cereals | 1472 | 1494 | 1462 | 1582 |
| Cheese | 105 | 66 | 103 | 103 |
| Confectionery | 54 | 41 | 62 | 64 |
| Fats and oils | 193 | 209 | 184 | 235 |
| Fish | 147 | 93 | 122 | 160 |
| Fresh fruit | 1102 | 674 | 957 | 1137 |
| Fresh potatoes | 720 | 1033 | 566 | 874 |
| Fresh Veg | 253 | 143 | 171 | 265 |
| Other meat | 685 | 586 | 750 | 803 |
| Other Veg | 488 | 355 | 418 | 570 |
| Processed potatoes | 198 | 187 | 220 | 203 |
| Processed Veg | 360 | 334 | 337 | 365 |
| Soft drinks | 1374 | 1506 | 1572 | 1256 |
| Sugars | 156 | 139 | 147 | 175 |

([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=21|S21]])

Four columns of 17 numbers are hard to compare by eye. PCA on this table puts each country on a PC1 axis and a PC2 axis.

> [!figure] Scatterplot and number line: UK countries on PC1 and PC2
> On the PC1 axis (about -300 to 500), Wales, England and Scotland sit close together on the negative side, and N Ireland is far out near the right end. The PC1-PC2 scatterplot shows the same: N Ireland far to the right, the other three clustered on the left, spread vertically along PC2. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=22|S22]])

PC1 already shows that Northern Ireland is distinct. Going back to the raw data explains why: Northern Ireland eats far more fresh potatoes and far fewer fresh fruits, cheese and fish, which reflects real-world geography ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=22|S22]]). In the table above, the fresh potatoes row (1033 for N Ireland against 720, 566 and 874) and the fresh fruit row (674 against 1102, 957 and 1137) show it ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=21|S21]]).

## Case study: genetics and geography

The data: 1,387 Europeans by 500,000 SNPs ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=24|S24]]).

> [!definition]
> **SNP (single nucleotide polymorphism):** a position in one's DNA that varies between individuals, appearing in at least 1% of the population. DNA is made of four bases (G, C, T, A). SNPs come from normal human variation; some contribute to disease, but many are just differences between humans. Companies like 23andMe and Ancestry.com use them ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=25|S25]]).

The analysis ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=26|S26]]):

1. Measure genotype at 500,000 positions (SNPs) along the genome in 1387 European individuals.
2. Calculate PCs from the 500,000 SNPs.
3. Plot PC1 and PC2, one point per individual.
4. Compare to the map of Europe.

> [!figure] Scatterplot: PC1 and PC2 of European genotypes, with a map of Europe
> Individuals are plotted as country codes, with larger circles marking each country's center, and a small colored map of Europe sits in the corner. The arrangement of country labels in PC space resembles the map: Iberia (ES, PT) at one end, the British Isles (IE, GB) at another, Italy and Turkey toward the opposite side. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=27|S27]])

PCA on the SNP data reflects the geographic location of where samples came from ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=27|S27]]). PC1 is East-West and PC2 is North-South ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=28|S28]]).

> [!figure] Scatterplot and line plot: Swiss language groups and genetic correlation by distance
> Panel b plots individuals in PC1-PC2 space (east-west across, north-south up), with French-, German- and Italian-speaking Swiss and French, German and Italian samples falling in different regions. Panel c plots median genetic correlation against geographic distance between populations (0 to 3,000+ km), with a fitted curve that declines as distance grows. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=28|S28]])

Plotting just PC1 and PC2 for 500,000 SNPs across 1,387 individuals gives a picture that matches the map of Europe ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=26|S26]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=27|S27]]).

## Pros and cons of PCA

| Pros | Cons |
|---|---|
| Helps compress data; reduced storage space | May lead to some amount of data loss |
| Reduces computation time | Finds linear relationships between variables, which is sometimes not enough |
| Helps remove redundant features (if any) | Fails in cases where mean and covariance are not enough to define datasets |
| Identifies outliers in the data | May not know how many principal components to keep |
| | Highly affected by outliers in the data |

([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=32|S32]])

## Beyond linear: manifold learning and t-SNE

PCA is linear. **Manifold learning** is an approach to dimensionality reduction where the problem is only locally linear/Euclidean. Its algorithms rest on the idea that the dimensionality of many data sets is only artificially high if you allow curved manifolds ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=33|S33]]). The standard example is the Swiss roll dataset, a rolled-up sheet whose "idealized" form is a flat 2D manifold ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=33|S33]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=34|S34]]).

> [!figure] Photo: a Swiss roll cake
> A rolled sponge cake used as a picture of the Swiss roll dataset: a flat sheet curled into a spiral. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=33|S33]])

**t-distributed Stochastic Neighbor Embedding (t-SNE)** contrasts with PCA ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=35|S35]]):

- PCA tries to find a global structure. That can cause local inconsistencies in a subspace: far away points can become nearest neighbors.
- t-SNE tries to preserve local structure. For high-dimensional data on or near a low-dimensional, non-linear manifold, it is usually more important to keep very similar datapoints close together in the low-dimensional representation, which is typically not possible with a linear mapping.

> [!figure] Scatterplots: PCA and t-SNE of the Swiss roll dataset
> The PCA plot shows the roll as a spiral, with points colored along the roll. The t-SNE plot breaks the data into pieces that stay colored in order, so neighbors stay together. ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=35|S35]])

t-SNE has a critical parameter you choose, **perplexity**. It explicitly trades off how much we care about global structure against local structure. Think of it roughly as the number of "close neighbors" a data point should have on average. Lower perplexity favors local structure, higher perplexity favors global structure ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=36|S36]]).

> [!warning] Common confusion
> t-SNE plots can sometimes be mysterious or misleading, and different runs may give different results. Exploring how t-SNE behaves in simple cases teaches how to use it more effectively ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=37|S37]]).

## Know for the exam

- [ ] Define dimensionality reduction and give two ways to use it: EDA for wide datasets, and as a feature transformation for a model ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=3|S3]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=6|S6]]).
- [ ] Define principal component, loadings and screeplot ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=8|S8]]).
- [ ] Write the two-variable PC formula $Z_i = w_{i,1}X_1 + w_{i,2}X_2$ and say what each symbol is ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=10|S10]]).
- [ ] List the five PCA steps, from centering to projecting ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=12|S12]]).
- [ ] Explain why Z<sub>1</sub> and Z<sub>2</sub> are uncorrelated and how many PCs there are for p predictors ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=13|S13]]).
- [ ] Name four ways to choose how many PCs to keep ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=17|S17]]).
- [ ] Read a screeplot (look for the elbow) and interpret loadings ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=15|S15]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=16|S16]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=20|S20]]).
- [ ] State PCA's key ideas, including numeric data only ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=19|S19]]).
- [ ] Explain what PCA showed for UK diets and for European SNP data ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=22|S22]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=27|S27]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=28|S28]]).
- [ ] Give PCA's pros and cons ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=32|S32]]).
- [ ] Contrast PCA (global, linear) with manifold learning and t-SNE (local structure), and say what perplexity does ([[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=33|S33]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=35|S35]], [[COGS 108 Lecture 10 Slides - Dimensionality Reduction PCA.pdf#page=36|S36]]).
