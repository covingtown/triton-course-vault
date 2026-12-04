# COGS 108 — Lecture 06: Data Collection and Sampling

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational methodologies of data science practice: **descriptive analysis**, **statistical sampling theory**, **Exploratory Data Analysis (EDA)**, and **geospatial data representation**. We examine how descriptive statistics summarize large datasets to match human cognitive limits, the critical role of representative sampling to avoid severe generalization errors ("garbage in, garbage out"), and the dangers of unstratified confounding variables. Furthermore, the module explores Tukey's EDA principles, non-parametric inspection techniques, Anscombe's quartet analogues, and geospatial cartography principles (choropleths, cartograms, vector vs. raster data, and Geopandas vector geometry).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Descriptive Analysis & Statistical Foundations
* **Definition of Descriptive Analysis**: The primary objective is to understand the components of a dataset, describe their characteristics, and articulate those findings clearly to stakeholders `(Slides 2–3)`.
* **Example Application**: Analyzing YouTube comments to determine whether language sentiment leans positive (great, awesome, nice) versus negative (bad, stupid, lame) `(Slide 3)`.
* **Statistics Definition**: The mathematical and scientific discipline dealing with the collection, classification, analysis, and interpretation of numerical facts and data `(Slide 4)`.
* **Sample Statistic**: A quantitative metric computed directly from a sample subset (e.g., tallying positive vs. negative words in a 1-million comment sample drawn from the 2.13 billion total YouTube comments from Q2 2020) `(Slides 5–6)`.
* **Population vs. Sample**: The population represents the entirety of the target group (e.g., all 2.13 billion YouTube comments), whereas the sample represents the accessible subset from which data is collected `(Slide 6)`.

### Sampling Best Practices & Pitfalls
* **Core Sampling Rules** `(Slides 7–8)`:
  1. *Define the population explicitly* at the outset of the project.
  2. *Ensure sample representativeness*: If data is collected non-randomly or exhibits systematic bias, researchers must refrain from generalizing findings back to the entire population.
  3. *Avoid sampling artifacts*: For instance, sampling exclusively from gun-magazine subscribers to measure national gun attitudes, or sampling Facebook users to infer general television preferences, introduces catastrophic selection bias.
* **The "Garbage In, Garbage Out" Maxim**: Determining whether collected data can genuinely answer the research question must happen at project inception `(Slide 9)`.

### The Core Dimensions of Descriptive Analysis
Descriptive statistics are routinely published in academic papers as "Table 1" `(Slide 17)`, stratified across core demographic variables like age, sex, and race `(Slide 18)`:
1. **Size**: Tracking observation counts (rows) and variable counts (columns) `(Slide 12)`.
2. **Missingness**: Quantifying missing observations per variable and investigating the underlying missingness mechanism (e.g., Missing Completely at Random vs. Missing Not at Random) `(Slide 13)`.
3. **Shape**: Examining underlying data distributions; certain statistical tests require specific distributional properties (e.g., normality) `(Slide 14)`.
4. **Central Tendency**: Calculating mean, median, and mode to establish typical values `(Slide 15)`.
5. **Variability**: Measuring spread (variance, standard deviation, interquartile range) to complement central tendency `(Slide 16)`.

### Stratification & Confounding Mechanics
* **Impact of Confounding Variables**: Unstratified data can completely invert apparent medical or behavioral outcomes `(Slide 19)`. 
* **Empirical Demonstration**: In a sample of 400 patients with index vertebral fractures, unstratified analysis suggested that *vertebroplasty* dramatically increased subsequent fracture risk `(Slide 19)`. However, stratifying by initial confounding risk factors (specifically, *smoking status*, which differed vastly between treatment groups despite similar initial age and weight) revealed that the true risk of re-fracture was equivalent within groups `(Slides 20–21)`.
* **Cognitive Utility**: As I.J. Good (1983) noted: *"We must suppress some of the truth to communicate the truth... techniques of descriptive statistics are designed to match the salient features of the data set to human cognitive abilities"* `(Slide 22)`.

### Exploratory Data Analysis (EDA) & John Tukey's Principles
* **Historical Context**: John Tukey (1915–2000) pioneered modern Exploratory Data Analysis, invented the box plot, co-developed the Fast Fourier Transform (FFT), Tukey's HSD test, and coined computing terms such as "bit" and "software" `(Slide 24)`.
* **Core Objectives of EDA** `(Slide 25)`:
  * Understand intrinsic data properties.
  * Discover hidden patterns and anomalies.
  * Generate and frame empirical hypotheses.
  * Suggest appropriate modeling strategies.
  * Check assumptions via rigorous sanity checks.
  * Communicate results effectively.
* **General EDA Principles** `(Slide 27)`:
  1. Generate plots and tables to visualize bivariate and multivariate relationships.
  2. Prefer non-parametric methods that do not assume specific distributions unless distributional assumptions have been explicitly verified.
  3. Iteratively transform variables and generate supplementary visualizations.
* **Autodesk's Modern Anscombe's Quartet**: Demonstrates that identical summary statistics (means, variances, correlations) can mask radically different underlying data shapes and distributions `(Slide 23, Slide 28)`.

### Dimensionality & Univariate/Bivariate Approaches
* **Univariate Exploration**: Evaluating single variables using histograms, density plots, and bar plots `(Slide 29)`.
* **Bivariate Exploration**: Analyzing pairwise relationships using boxplots, scatterplots, and grouped bar plots `(Slide 29)`.
* **Dimensionality Reduction**: Projecting high-dimensional data into lower-dimensional spaces via techniques such as Principal Component Analysis (PCA), Independent Component Analysis (ICA), and Clustering algorithms `(Slide 29)`.

### Geospatial Analysis & Spatial Statistics
* **Tobler's First Law of Geography**: *"Everything is related to everything else, but near things are more related than distant things." (Space > Time)* — Tobler (1979) `(Slide 35)`.
* **Purpose of Geographic Inquiry**: Examining relationships between geographic features collectively to describe real-world phenomena `(Slide 36)`.
* **Choropleth Map Best Practices** `(Slides 37–41)`:
  * Use light color gradients for low values and dark color gradients for high values `(Slide 37)`.
  * *Always normalize statistics* (divide raw counts by total population or geographic area) to avoid the classic population-bias trap where maps reflect population density rather than phenomenon incidence `(Slide 38)`.
  * Consider the smallest analytical unit possible (e.g., county or tract level rather than state level) `(Slides 39–40)`.
  * *Cartograms vs. Choropleths*: Choropleths answer *"How much area was affected?"*, whereas cartograms (where region size/tiles scale with population) answer *"How many people were affected?"* `(Slides 41–43)`.

### Geospatial Data Representation & Geopandas
* **Vector Data**: Represents the world using discrete geometric primitives: **Points**, **Lines**, and **Polygons** `(Slide 45)`.
* **Raster Data**: Represents the world as a continuous surface encoded by a regular grid, analogous to digital image pixels `(Slide 45)`.
* **Coordinate Reference Systems (CRS)**: Mathematical models defining how spatial data aligns with the real world, divided into *Geographic Coordinate Systems* (3D spherical coordinates) and *Projected Coordinate Systems* (2D flat map projections) `(Slide 47)`.
* **Geopandas Architecture**: 
  * Extends Pandas dataframes to support geospatial data operations `(Slide 47)`.
  * Utilizes the `shapely` library to manage vector geometries (`POINT`, `LINE`, `POLYGON`) `(Slide 47)`.
  * Reads and writes standard spatial file formats including shapefiles and GeoJSON `(Slide 47)`.
  * Enables complex spatial joins, spatial overlays (e.g., calculating which urban regions fall within 1 km of a grocery store), and multi-level regional aggregation `(Slide 48)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Descriptive Analysis** | Analytical approach aimed at understanding dataset components, characterizing metrics, and communicating findings; executed by calculating summary statistics across YouTube comments or patient cohorts `(Slides 2–3)`. |
| **Population** | The total set of all possible observational units of interest (e.g., all 2.13 billion YouTube comments removed in Q2 2020); forms the theoretical target of generalization `(Slide 6)`. |
| **Sample** | A subset of observational units drawn from the broader population (e.g., 1 million randomly sampled YouTube comments); used to compute sample statistics `(Slides 5–6)`. |
| **Stratification** | The process of dividing a sample into distinct subgroups or strata based on confounding covariates (e.g., stratification by smoking status) to control for confounding and unmask true underlying relationships `(Slides 18–21)`. |
| **Exploratory Data Analysis (EDA)** | Philosophy and toolset established by John Tukey focusing on direct raw data inspection, pattern discovery, non-parametric visualization, hypothesis generation, and assumption checking without rigid a priori confirmatory constraints `(Slides 24–28)`. |
| **Univariate Analysis** | Statistical and graphical examination of a single variable in isolation (e.g., histograms, density plots, bar plots) to establish distribution shape and central tendency `(Slide 29)`. |
| **Bivariate Analysis** | Analytical examination of the statistical relationship between two distinct variables using scatterplots, grouped boxplots, or correlation matrices `(Slide 29)`. |
| **Dimensionality Reduction** | Mathematical projection of high-dimensional multivariate data into lower-dimensional coordinate spaces using algorithms like PCA, ICA, or clustering `(Slide 29)`. |
| **Tobler's First Law** | Spatial autocorrelation principle stating that nearby objects exhibit stronger statistical relatedness than distant objects (`Space > Time`) `(Slide 35)`. |
| **Choropleth Map** | Thematic map utilizing color gradients to represent statistical data aggregated over geographic regions; requires normalization by population or area to prevent misleading visual artifacts `(Slides 37–38)`. |
| **Cartogram** | Specialized map variant where geographic region sizes are distorted or represented as uniform tiles proportional to a demographic variable (e.g., human population) rather than land area `(Slides 41–42)`. |
| **Vector Data** | Geospatial data structure representing real-world features using discrete geometric primitives: Points, Lines, and Polygons `(Slide 45)`. |
| **Raster Data** | Geospatial data structure representing continuous surfaces via a grid of cells or pixels, similar to digital photographs `(Slide 45)`. |
| **Coordinate Reference Systems (CRS)** | Formal mathematical frameworks (Geographic vs. Projected) mapping spatial data coordinates to physical locations on Earth `(Slide 47)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Target Population (e.g., 2.13B YouTube Comments)"] -->|"Sampling Protocol"| B["Sample Dataset (e.g., 1M Random Comments)"]
    B --> C["Exploratory Data Analysis (EDA)"]
    
    C --> D["Univariate Inspection (Size, Missingness, Shape, Central Tendency, Variability)"]
    C --> E["Bivariate & Multivariate Relationships (Scatterplots, Boxplots)"]
    C --> F["Dimensionality Reduction (PCA, ICA, Clustering)"]
    C --> G["Geospatial Analysis (Vector & Raster Processing)"]

    D --> H["Stratification & Confounding Control"]
    E --> H
    
    H --> I["Statistical Modeling & Inference"]
    
    subgraph "Geospatial Pipeline (Geopandas)"
        G --> J["Define CRS (Geographic vs Projected)"]
        J --> K["Process Geometries (Points, Lines, Polygons via Shapely)"]
        K --> L["Spatial Joins & Overlays (Choropleths & Cartograms)"]
    end
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While Lecture 06 emphasizes conceptual frameworks, descriptive summaries, and spatial mechanics over rigorous algebraic derivations, standard descriptive metrics discussed across slides utilize standard statistical formulations.)*

* **Sample Mean ($\bar{x}$)**:
  $$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$$
  *Where $n$ represents sample size and $x_i$ represents individual observations across variables.*

* **Tobler's First Law Conceptual Relationship**:
  $$\text{Similarity}(i, j) \propto \frac{1}{\text{Distance}(i, j)}$$
  *Formalizing that spatial interaction and statistical correlation between spatial units $i$ and $j$ decay as geographical distance increases.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Sampling Rigor & Generalization
> A researcher wants to understand the political attitudes of voters across the United States. They obtain phone numbers by randomly dialing landlines across all 50 states between 1:00 PM and 4:00 PM on Tuesday afternoons. Based on Lecture 06 sampling principles, what is the primary methodological vulnerability of this data collection strategy?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The primary vulnerability is **sampling bias and lack of representativeness**. Sampling exclusively via landlines during daytime hours on a weekday systematically excludes younger demographics, employed individuals, and households utilizing mobile-only telephony. According to Lecture 06 guidelines (`Slides 7–8`), when data collection fails to sample randomly and representatively across the entire population, researchers must not generalize their results back to the entire population. This violates the rule: *"Collect data from a sample that is representative of your population."*

---

> [!question] Drill 2: Confounding Variables & Stratification
> In a clinical dataset examining patient recovery times following surgical intervention, an unstratified comparison indicates that Procedure A has a significantly higher complication rate than Procedure B. However, upon further inspection, patient age and baseline health severity differ drastically between the two treatment cohorts. What analytical step must be performed to accurately assess the efficacy of Procedure A versus Procedure B?
>
> > [!faq]- Click to reveal solution
> > **Answer:** You must **stratify the results** by the confounding variables (age and baseline health severity), exactly as demonstrated in the clinical vertebral fracture example (`Slides 19–21`). Unstratified observational data can lead to Simpson's-like paradoxes where confounding covariates mask or invert the true relationship between variables. Stratifying results by risk factors ensures that comparisons are made within equivalent subgroups, revealing the true effect within groups.

---

> [!question] Drill 3: Geospatial Mapping & Normalization
> A data scientist creates a choropleth map of a state showing total COVID-19 cases by county. The map uses a dark red gradient for counties with more than 50,000 cases and a light yellow gradient for counties with fewer than 1,000 cases. When presented to stakeholders, viewers incorrectly conclude that rural counties performed exceptionally well compared to densely populated urban centers. What fundamental mapping error was committed here?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The data scientist **failed to normalize the statistic** by population or geographic area (`Slide 38`). Raw case counts naturally scale with population size; densely populated urban counties will inherently record higher absolute case numbers than sparsely populated rural counties. To accurately visualize regional incidence without population bias, the statistic must be normalized (e.g., cases per 100,000 residents), or alternatively, a cartogram should be used where region sizes reflect population density `(Slides 41–42)`.