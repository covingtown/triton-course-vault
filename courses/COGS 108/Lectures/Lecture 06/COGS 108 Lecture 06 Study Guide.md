# COGS 108 Lecture 06: Exploratory Data Analysis (and map making!)

## What this lecture is about

Before you model anything, you describe your data and look at it. Descriptive analysis aims to understand the components of a data set, describe what they are, and explain that description to others ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=2|S2]]). Exploratory data analysis (EDA) goes further: you plot, probe and question the data to find patterns, check assumptions and decide what to do next ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=25|S25]]). The rest covers geospatial visualization: choropleths, cartograms and bubble maps ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=37|S37]]-[[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=43|S43]]), and Geopandas ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=47|S47]]).

## From population to sample

Statistics is the science that deals with the collection, classification, analysis and interpretation of numerical facts or data ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=4|S4]]). A statistic is a quantity computed from a sample ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=5|S5]]).

The running example is YouTube. The question is whether people's comments use more positive words (great, awesome, nice, useful) or negative words (bad, stupid, lame, awful). Answering it is a descriptive analysis: you calculate statistics about YouTube comments ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=3|S3]]). A random sample of comments gives you, for each one, the number of positive and negative words ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=5|S5]]).

You want to learn about the population (all comments on YouTube), but you can only collect data from a sample (the example is 1 million comments from 2020). Sampling takes you from the population to the sample, and inference carries what you learn back to the population ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=6|S6]]).

> [!definition]
> **Population** is everything you want to learn about; **sample** is the part you can actually collect; a **statistic** is a number computed from the sample ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=5|S5]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=6|S6]]).

Three practices keep the jump from sample to population honest ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=7|S7]]):

1. Always think about what your population is.
2. Collect data from a sample that is representative of your population.
3. If you have no choice but to work with a dataset that is biased or not collected randomly, do not generalize your results to the entire population.

For YouTube, that means sampling randomly across all comments, without getting more from one genre or one location than another ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=7|S7]]). Sampling from one channel, or from videos in a single language, would not describe all comments ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=8|S8]]).

> [!warning] Common confusion
> Two examples of bad sampling: surveying subscribers of a gun-related magazine to study Americans' attitudes toward owning guns, and randomly sampling Facebook users to learn what TV shows people like ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=8|S8]]).

The same logic holds for data you were handed. A poll asks which population could be generalized to from a survey collected from the class ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=10|S10]]). The answer options are not readable in the deck; the principle is to match the claim to the group that was actually sampled.

"Garbage in, garbage out": at the beginning of a project, decide whether the data you have will actually help answer the question ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=9|S9]]).

## Descriptive analysis: five things to know about a dataset

A descriptive analysis answers five questions about your data ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=11|S11]]):

```mermaid
flowchart TD
    A[Descriptive Analysis] --> B[Size]
    A --> C[Missingness]
    A --> D[Shape]
    A --> E[Central Tendency]
    A --> F[Variability]
```

([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=11|S11]])

| Aspect | What to find out |
| --- | --- |
| Size | How many observations (rows) and variables (columns) you have; always be aware of the size of your dataset ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=12\|S12]]) |
| Missingness | How many observations have missing data for the variables of interest, and why they are missing ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=13\|S13]]) |
| Shape | The distribution of each variable; certain statistical approaches can only be used with certain distributions ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=14\|S14]]) |
| Central tendency | The mean, median and/or mode, which give an idea of a typical value for your variable(s) of interest ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=15\|S15]]) |
| Variability | How spread out the values are; central tendency tells you part of the story and variability fills in the rest ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=16\|S16]]) |

### "Table 1" in a paper

Descriptive analyses are often included as "Table 1" in academic publications ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=17|S17]]). The example is a table of baseline characteristics of the patients, with one column per treatment group, with the group size in the header. The age rows give the shape (a count and percentage in each age band), the mean row gives the central tendency, and the plus-minus value after the mean gives the variability. The variables are stratified by Age, Sex and Race ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=18|S18]]).

An excerpt of that table ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=18|S18]]):

| Characteristic | Ranibizumab Monthly (N=301) | Bevacizumab Monthly (N=286) | Ranibizumab as Needed (N=298) | Bevacizumab as Needed (N=300) |
| --- | --- | --- | --- | --- |
| 50-59 yr | 2 (0.7) | 1 (0.3) | 6 (2.0) | 2 (0.7) |
| 60-69 yr | 33 (11.0) | 28 (9.8) | 31 (10.4) | 34 (11.3) |
| 70-79 yr | 102 (33.9) | 84 (29.4) | 115 (38.6) | 103 (34.3) |
| 80-89 yr | 142 (47.2) | 150 (52.4) | 126 (42.3) | 142 (47.3) |
| 90 yr or older | 22 (7.3) | 23 (8.0) | 20 (6.7) | 19 (6.3) |
| Mean, yr | 79.2±7.4 | 80.1±7.3 | 78.4±7.8 | 79.3±7.6 |
| Female | 183 (60.8) | 180 (62.9) | 185 (62.1) | 184 (61.3) |
| Male | 118 (39.2) | 106 (37.1) | 113 (37.9) | 116 (38.7) |
| White | 297 (98.7) | 281 (98.3) | 296 (99.3) | 294 (98.0) |
| Other | 4 (1.3) | 5 (1.7) | 2 (0.7) | 6 (2.0) |

Plus-minus values are means ±SD, and race was self-reported ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=18|S18]]).

### Stratification can change the story

Splitting results by a third variable (stratifying) can reverse a conclusion. The example compares vertebroplasty with conservative care in a sample of 400 patients with index vertebral fractures ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=19|S19]]).

Step 1, overall subsequent fractures ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=19|S19]]):

| Vertebroplasty | Conservative care | Relative risk (95% confidence interval) |
| --- | --- | --- |
| 30/200 (15%) | 15/200 (7.5%) | 2.0 (1.1-3.6) |

Taken at face value, vertebroplasty looks far worse for patients ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=19|S19]]).

Step 2, check the groups at the time of the initial fracture ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=20|S20]]):

| | Vertebroplasty N = 200 | Conservative care N = 200 |
| --- | --- | --- |
| Age, y, mean ± SD | 78.2 ± 4.1 | 79.0 ± 5.2 |
| Weight, kg, mean ± SD | 54.4 ± 2.3 | 53.9 ± 2.1 |
| Smoking status, No. (%) | 110 (55) | 16 (8) |

Age and weight are similar between groups, but smoking status differs vastly ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=20|S20]]).

Step 3, stratify the results by smoking ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=21|S21]]):

| | Smoke: Vertebroplasty | Smoke: Conservative | Smoke: RR (95% confidence interval) | No smoke: Vertebroplasty | No smoke: Conservative | No smoke: RR (95% confidence interval) |
| --- | --- | --- | --- | --- | --- | --- |
| | 23/110 (21%) | 3/16 (19%) | 1.1 (0.4, 3.3) | 7/90 (8%) | 12/184(7%) | 1.2 (0.5, 2.9) |

Within each smoking group the risk of re-fracture is now similar ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=21|S21]]).

### Summaries hide things

"We must suppress some of the truth to communicate the truth... the techniques of descriptive statistics are designed to match the salient features of the data set to human cognitive abilities" (I.J. Good, 1983) ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=22|S22]]). The cost of that suppression is shown by a modern version of Anscombe's Quartet: many very different scatterplots share the same summary statistics ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=23|S23]]).

> [!figure] Scatterplot grid: many different shapes, same summary statistics
> A dinosaur-shaped scatterplot sits above a grid of twelve scatterplots (blobs, parallel diagonal lines, a star, vertical and horizontal bars, an ellipse, concentric rings, an X, a grid of point clusters). The printed statistics are X Mean: 54.26, Y Mean: 47.83, X SD: 16.76, Y SD: 26.93, Corr.: -0.06; the whole set is a modern version of Anscombe's Quartet. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=23|S23]])

## Exploratory data analysis

John Tukey (1915-2000) was maybe the first person to be what we now call a data scientist. Among the things he did: the FFT, the box plot, HSD, and coining the terms bit and software. Pictured: the cover of Tukey's Exploratory Data Analysis, marked "From 1977" ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=24|S24]]).

EDA gets you ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=25|S25]]):

- Understanding of data properties
- Discovery of patterns (you get to play detective)
- Generation and framing of hypotheses
- Suggestions for modeling strategies
- Checks of assumptions (sanity checks)
- A way to communicate results (present the data)

> [!figure] Woodcut: people examining an elephant, labeled "The dataset" and "You"
> An old print of several people touching different parts of one elephant. An arrow labels the elephant "The dataset" and arrows point to the people labeled "You". ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=26|S26]])

The general principles of EDA ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=27|S27]]):

1. Generate plots and tables to explore relationships.
2. Prefer methods that do not assume a distribution, unless you have checked first that the data fit the assumption.
3. If necessary, transform variables and generate more plots and tables.

Start raw ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=28|S28]]):

- Examine the raw data in the most direct way you can reasonably do so.
- View a random sample of the data.
- Make plots, especially of subsets of variables and with dimensionality reduction.
- These steps help you see weirdness, missingness, outliers, and min/max/typical values.

### Three families of plots

To "get a feel for the data", understand the relationships between the variables in your dataset with three kinds of approach ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=29|S29]]):

| Approach | What it does | Examples |
| --- | --- | --- |
| Univariate | Understands a single variable | histogram, densityplot, barplot |
| Bivariate | Understands the relationship between 2 variables | boxplot, scatterplot, grouped barplot |
| Dimensionality reduction | Projects high-D data into a lower-D space | PCA, ICA, Clustering |

> [!figure] Box plots: total bill by day, split by lunch and dinner
> The code is `ax = sns.boxplot(x="day", y="total_bill", hue="time", data=tips, linewidth=2.5)`. The plot has one pair of boxes per day (Thur, Fri, Sat, Sun) coloured by Lunch or Dinner, with the median line, spread and individual outlier points visible for each group. It is an example of a bivariate plot: a numeric variable against a category, with a second category as colour. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=30|S30]])

> [!figure] Pair plot: four penguin measurements by species
> The code shown is `sns.pairplot(penguins, hue="species")`. It draws a 4 x 4 grid of bill_length_mm, bill_depth_mm, flipper_length_mm and body_mass_g. Off the diagonal are scatterplots of each pair of measurements; on the diagonal is a smoothed distribution of each measurement. The points and curves are coloured by species (Adelie, Chinstrap, Gentoo), and species form visibly separate clusters in many panels. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=31|S31]])

> [!figure] Scatterplots: a 3D S-curve flattened by PCA, t-SNE and multidimensional scaling
> A 3D point cloud in the shape of an S ("3D S-curve dataset") is shown above three 2D projections of it, titled PCA, T-distributed Stochastic Neighbor Embedding and Multidimensional scaling. Points are coloured along the curve, and each method lays the curve flat with a different look. The slide does not explain how each method works. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=32|S32]])

> [!figure] Scatterplot: MNIST digits projected to two dimensions with t-SNE
> Six sample handwritten digit images (7, 8, 1, 3, 4, 5) sit beside a scatterplot titled MNIST data T-SNE projection with axes comp-1 and comp-2. Points are coloured by digit 0 through 9, and most digits form their own cluster. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=33|S33]])

## Geospatial visualization as EDA

Maps are an EDA tool too ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=34|S34]]). The motivation is Tobler's first law: "Everything is related to everything else, but near things are more related than distant things" (Tobler 1979), with the note (Space > Time) ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=35|S35]]). In Clarke's words, the purpose of geographic inquiry is to examine relationships between geographic features collectively and to use the relationships to describe the real-world phenomena that map features represent (Clarke 2001) ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=36|S36]]).

> [!figure] Six maps of Alabama counties: a coastline and election results
> Under a title about how a coastline 100 million years ago influences modern election results in Alabama, six county maps are arranged in two rows: Cretaceous Sediments, Fertile Blackland Prairie Soil, Average Farm Size 1997, Slave Population 1860, Black population 2010, and Election Results 2020. Several of the maps show a band of shaded regions across the middle of the state. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=35|S35]])

### Choropleth maps

A choropleth map shades regions by a value. Choropleths are useful for visualizing clear regional patterns in the data ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=37|S37]]). Three rules follow from the examples.

**1. Light for low, dark for high.** Use light colors for low values and dark colors for high values ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=37|S37]]).

> [!figure] Choropleth maps: US state population, two colour scales
> Two maps of US states shaded by population. The one labeled NOT IDEAL has dark for low and light for high; the one labeled BETTER has light for low and dark for high, so large-population states such as California stand out as dark. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=37|S37]])

**2. Normalize.** If you do not normalize the statistic (divide by population or by area), choropleth maps can be misleading ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=38|S38]]).

> [!figure] Maps: raw counts and a comic on population maps
> On the left, three maps of California by county show charter enrollment, unemployment in absolute numbers and 2010 census total population; the same populous counties are darkest on each. On the right is an xkcd comic about geographic profile maps that are basically just population maps, with three nearly identical US maps, one for each of three different groups of people. Maps of raw counts mostly show where people live. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=38|S38]])

**3. Use the smallest unit possible, with exceptions.** Consider the smallest unit possible, but there are exceptions ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=39|S39]]). Sometimes summarizing at the state level is OK ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=40|S40]]).

> [!figure] Choropleth maps: US states against US counties
> The map labeled NOT IDEAL shades 50 states; the map labeled BETTER shades the same country by county, showing much finer regional detail. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=39|S39]])

> [!figure] Electoral map: 2024 results by state
> A state-level US map coloured blue or red with each state's electoral votes printed on it. The header shows Kamala Harris (Democrat) 226 and Donald Trump (Republican) 312, with the 270-to-win line. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=40|S40]])

### Cartograms and bubble maps

Choropleths answer "How much area was affected?" Cartograms answer "How many people were affected?" So consider a cartogram when you are displaying how many people were affected ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=41|S41]]).

- A cartogram of the 2024 presidential election shows more accurately how the populace is split, since the number of tiles reflects state populations ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=42|S42]]).
- A county-level bubble graph tells the full story more accurately, since the size of the bubbles reflects population while color shows the political split in that county ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=43|S43]]).

> [!figure] Cartogram: 2024 presidential election by state tiles
> A US map in which each state holds a block of small squares, blue or red, with more squares for states with larger populations (California and Texas have the biggest blocks). The header repeats 226 for Harris and 312 for Trump, with vote totals of 75,019,617 votes (48.4%) and 77,304,184 votes (49.9%). ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=42|S42]])

> [!figure] Bubble map: county-level popular vote margin
> A US map covered in translucent circles, one per county. Circle size is the relative size of the winning vote margin (as the legend reads) and colour is red or blue. Big blue circles appear in large cities and many small red circles cover large rural areas. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=43|S43]])

> [!figure] Choropleth against a bubble-style cartogram of the US
> The NOT IDEAL state choropleth, captioned as the answer to how much area was affected, sits beside a BETTER map in which each state is a circle, captioned as the answer to how many people were affected. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=41|S41]])

## Representing spatial data in code

A shape on a map is stored as one of two kinds of data ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=45|S45]]):

| Kind | What it is |
| --- | --- |
| Vector data | Points, lines, polygons |
| Raster data | Encodes the world as a continuous surface represented by a grid, such as the pixels of an image |

> [!figure] World map: Laskowski tri-optimal projection
> A screenshot of a notebook titled "Projection Transitions" with a drop-down set to "Laskowski tri-optimal", showing the world's continents as black shapes on a grid. The notebook interpolates smoothly between projections. ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=46|S46]])

Geopandas ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=47|S47]]):

- Extends pandas and adds support for geospatial data.
- Uses the shapely library to represent vector geometry (e.g., POINT, LINE, POLYGON).
- Writes and reads shape files, GeoJSON and other formats.
- Uses Coordinate Reference Systems (CRS) to represent how data aligns with the real world.
- Has different types of CRS: Geographic Coordinate Systems and Projected Coordinate Systems.

Geopandas skills ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=48|S48]]):

- Overlay spatial datasets, e.g. calculate what regions of Chicago are within 1km of a grocery store.
- Join dataframes on shape information.
- Aggregate across different subregions to get measurements at a more granular regional level.

Tutorials from the Geopandas site are listed for introduction, mapping, set operations and a gallery ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=49|S49]]).

A closing poll asks for the best approach to visualize how many people have been affected by COVID19 worldwide, with C Isarithmic Graph, D Bar Chart and E Scatterplot among the listed options ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=50|S50]]). The deck gives no answer. The cartogram slide ties "how many people were affected" to cartograms ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=41|S41]]).

## Housekeeping on the first slide

Upcoming due dates: Fri Jan 30 project review (1 per group) and discussion lab 3; Mon Feb 02 Quiz 4; Wed Feb 04 project proposal. Accept the repo invites from the email ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=1|S1]]).

## Know for the exam

- [ ] Define population, sample and statistic, and explain why the sample must be representative of the population ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=6|S6]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=7|S7]])
- [ ] Spot bad sampling and say what you may and may not generalize to ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=8|S8]])
- [ ] Name the five descriptive-analysis aspects: size, missingness, shape, central tendency, variability ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=11|S11]])
- [ ] Explain with the vertebroplasty example how stratifying changes a result ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=21|S21]])
- [ ] Explain why summary statistics alone can mislead ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=23|S23]])
- [ ] List what EDA gives you and its general principles ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=25|S25]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=27|S27]])
- [ ] Match univariate, bivariate and dimensionality-reduction approaches to example plots ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=29|S29]])
- [ ] Choose between a choropleth and a cartogram, and apply the choropleth rules: light-to-dark color, normalize, smallest unit ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=37|S37]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=38|S38]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=39|S39]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=41|S41]])
- [ ] Distinguish vector from raster data and say what Geopandas adds to pandas ([[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=45|S45]], [[COGS 108 Lecture 06 Slides - Data Collection and Sampling.pdf#page=47|S47]])
