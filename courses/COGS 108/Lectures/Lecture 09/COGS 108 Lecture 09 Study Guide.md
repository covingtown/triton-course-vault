# COGS 108 — Lecture 09: Statistical Inference III (Non-Parametric Tests & Geospatial Statistics)

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture moves beyond standard parametric pairwise testing (such as Student's t-tests) into non-parametric statistics, data transformations, and geospatial statistical inference. When data violate normality assumptions (e.g., multimodal weight distributions across dog breeds or heavily skewed metrics), researchers can employ rank transformations (Wilcoxon rank-sum / Mann-Whitney U test), cumulative distribution comparisons (Kolmogorov-Smirnov test), or variance-stabilizing mathematical transforms (log-transforms). Furthermore, the lecture covers spatial point pattern analysis, contrasting density-based methods (Global, Quadrat, and Kernel Density; Poisson Point Processes) with distance-based methods (Average Nearest Neighbor analysis), and explains how to construct empirical null distributions via Monte Carlo simulations.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Beyond Pairwise Testing & Non-Parametric Statistics (Slides 2–7)
- **Limitations of Parametric Tests:** Standard parametric tests (like t-tests and ANOVA) assume underlying normal distributions. Real-world data—such as dog weights pooled across various breeds—frequently reflect multimodal or heavily skewed distributions rather than a single normal curve `(Slides 2–3)`.
- **Rank Transformation Mechanics:** When distributions are non-normal or ordinal, quantitative data can be converted into rank distributions (ordering values from lowest to middle to highest). Ordinal data represents categorical variables with a natural order (e.g., movie reviews, Likert scales) lacking a clear quantitative interval interpretation `(Slides 4–6)`.
- **Trade-offs of Non-Parametric Approaches:** Rank-based tests avoid strict distributional assumptions but result in a loss of statistical power compared to parametric tests. Alternative transformations (like the log-transform, e.g., `log_data = np.log(data+1)`) can force normality onto skewed continuous data, allowing researchers to retain normal distribution assumptions `(Slides 13–14)`.

### Non-Parametric Hypothesis Testing (Slides 8–12, 15)
- **Wilcoxon Rank-Sum / Mann-Whitney U Test:** 
  - *Purpose:* Determines whether two independent samples were drawn from populations with the same distribution, testing medians without requiring normality `(Slide 8)`.
  - *Assumptions:* Observations within each group are independent; response variables are ordinal `(Slide 8)`.
  - *Hypotheses:* Null hypothesis ($H_0$) states that the population distributions are equal; alternative hypothesis ($H_a$) states they are not equal `(Slide 8)`. Alternatively, $H_0$ posits low and high scores are evenly distributed across groups, while $H_a$ posits uneven distribution ($U \le 2$) `(Slide 12)`.
  - *Empirical Steps:* Combine episodes/scores from both groups, sort and rank them, resort the ranks back into separate sample groups (e.g., placebo vs. treatment), and calculate the test statistic $U$ `(Slides 9–12)`. Complete separation yields minimum $U$, while heavy overlap yields larger $U$. We reject the null hypothesis if $U$ is small `(Slide 12)`.
- **Kolmogorov-Smirnov (KS) Test:** Compares empirical cumulative distribution functions (CDFs) to determine whether a single sample is drawn from a given distribution, or whether two independent samples are drawn from the same distribution. The test statistic evaluates the maximum vertical difference between the compared CDFs `(Slide 15)`.

### Geospatial Statistical Inference & Point Patterns (Slides 16–25)
- **Null Distributions in Space:** Geospatial inference compares observed point patterns against an independent random process (IRP), also known as complete spatial randomness (CSR) `(Slide 16)`.
- **Assumptions of Complete Spatial Randomness (CSR):**
  1. *First-Order Effect:* Any event (point) has an equal probability of occurring at any location within the study region `(Slide 16)`.
  2. *Second-Order Effect:* The location of one event is independent of the location of any other event `(Slide 16)`.
- **Density-Based Methods (How points distribute relative to space):**
  - *Global Point Density:* Ratio of observed points to the total surface area of the study region `(Slide 19)`.
  - *Quadrat Density (Local):* Surface is partitioned into sub-regions (quadrats), and point density is calculated per quadrat. Note: Measurement is sensitive to quadrat number/shape, suffering from the Modifiable Areal Unit Problem (MAUP) `(Slide 20)`.
  - *Kernel Density (Local):* Point density is calculated within sliding windows (kernel size). Less susceptible to MAUP than quadrats, though kernel size still influences estimates `(Slides 21–22)`.
- **Poisson Point Process Modeling:** Models spatial intensity $\lambda(i)$ at location $i$ using covariates:
  - Base intensity parameter $\alpha$ ($e^\alpha$ represents base intensity when covariates equal zero).
  - Multiplier parameter $\beta$ ($e^\beta$ represents the multiplicative factor by which intensity increases or decreases per 1-unit increase in the covariate) `(Slide 23)`.
  - *Empirical Example:* Starbucks locations relative to population density in Massachusetts yielded $\alpha = -18.966$ ($e^{-18.966} = 5.80 \times 10^{-9}$ cafes/m²) and $\beta = 0.00017$ ($e^{0.00017} = 1.00017$) `(Slides 25–26)`.

### Monte Carlo Simulations & Distance-Based Methods (Slides 27–34)
- **Testing for CSR via Monte Carlo:** To test whether spatial distributions (e.g., Walmart stores in MA) result from CSR ($H_0$) versus non-random clustering ($H_a$) `(Slide 27)`:
  1. Postulate the null hypothesis process (CSR) `(Slides 28–29)`.
  2. Simulate many realizations of the postulated process and compute a summary statistic (e.g., mean distance to nearest neighbor) for each realization `(Slides 28–29)`.
  3. Compare the real observed data statistic to the generated empirical null distribution to assess probability (`p-value`) `(Slides 28–29, 31)`.
- **Distance-Based Methods (Average Nearest Neighbor - ANN):** Measures how points are distributed relative to one another `(Slide 30)`. 
  - *P-value Calculation:* Computed using the formula $p = \frac{\text{number of more extreme simulations} + 1}{\text{total simulations} + 1}$ `(Slide 31)`.
  - *Higher-Order Nearest Neighbors:* Researchers are not limited to 1st-order nearest neighbor distance; plotting ANN values across increasing neighbor orders (1st closest, 2nd closest, etc.) offers deep insight into underlying spatial relationships, though study space boundaries affect these measures `(Slides 33–34)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Ordinal Data** | Categorical variables where the variables possess a natural order (e.g., movie reviews, survey rankings) but lack a clear numerical or quantitative interval interpretation. |
| **Rank Transformation** | The process of converting quantitative numerical data into ordinal ranks (from lowest to middle to highest), enabling non-parametric testing when data fail parametric assumptions. |
| **Wilcoxon Rank-Sum Test (Mann-Whitney U)** | A non-parametric test evaluating whether two independent samples are drawn from populations with identical distributions by comparing the sum of ranks. The null hypothesis is rejected when the test statistic $U$ is small. |
| **Kolmogorov-Smirnov (KS) Test** | A non-parametric test comparing cumulative distribution functions (CDFs) to determine if a sample matches a theoretical distribution or if two samples derive from the same distribution, based on the maximum vertical divergence between CDFs. |
| **Complete Spatial Randomness (CSR)** | A spatial null model (Independent Random Process / IRP) defined by two core conditions: equal event probability across space (1st-order effect) and spatial independence between event locations (2nd-order effect). |
| **Modifiable Areal Unit Problem (MAUP)** | A source of statistical bias occurring when point densities are aggregated into arbitrary geographic sub-units (such as quadrats), altering measurement estimates based on zone shape and scale. |
| **Poisson Point Process** | A spatial density-based regression model estimating event intensity $\lambda(i)$ at location $i$ using baseline intensity ($e^\alpha$) and covariate multipliers ($e^\beta$). |
| **Monte Carlo Simulation** | An empirical resampling and simulation technique used to generate custom null distributions by repeatedly drawing random realizations under a null hypothesis and comparing observed data against them. |
| **Average Nearest Neighbor (ANN)** | A distance-based spatial metric quantifying how point features are distributed relative to one another by measuring distances to adjacent neighbors across various neighbor orders. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Spatial Data Analysis Protocol"] --> B{"Primary Analytical Goal"}
    
    B -->|"Density & Space Relationship"| C["Density-Based Methods"]
    B -->|"Inter-Point Distance"| D["Distance-Based Methods"]
    
    C --> C1["Global Point Density"]
    C --> C2["Quadrat Density (Local) -- Sensitive to MAUP"]
    C --> C3["Kernel Density (Local) -- Sliding Window Kernel"]
    C --> C4["Poisson Point Process Model -- Modeling Intensity via Alpha & Beta"]
    
    D --> D1["Average Nearest Neighbor (ANN)"]
    D --> D2["Higher-Order Nearest Neighbors (1st, 2nd, Nth order)"]
    
    C4 --> E["Monte Carlo Simulation Workflow"]
    D1 --> E
    
    E --> E1["1. Postulate Null Hypothesis Process (CSR / IRP)"]
    E1 --> E2["2. Simulate Many Realizations & Compute Test Statistic"]
    E2 --> E3["3. Calculate Empirical P-value: p = (Extreme + 1) / (Simulations + 1)"]
```

---

## 4. Quantitative & Statistical Formalism

- **Logarithmic Data Transformation:**
  $$\text{log\_data} = \ln(\text{data} + 1)$$
  *(Used to force normality on right-skewed continuous data while handling zero values via the $+1$ offset).*

- **Poisson Point Process Intensity Model:**
  $$\lambda(i) = e^{\alpha + \beta x_i}$$
  *Where:*
  - $\lambda(i)$ is the modeled spatial intensity at location $i$.
  - $e^\alpha$ is the base intensity when the spatial covariate equals zero.
  - $e^\beta$ is the multiplicative factor by which intensity changes for every 1-unit increase in the covariate.

- **Monte Carlo Empirical P-Value Calculation:**
  $$p = \frac{\sum(\text{simulated statistics } \ge \text{ observed statistic}) + 1}{N_{\text{simulations}} + 1}$$
  *Where $N_{\text{simulations}}$ represents the total number of Monte Carlo realizations generated under the null hypothesis.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Non-Parametric vs. Parametric Tests
> Under what primary conditions should a researcher choose the Wilcoxon rank-sum (Mann-Whitney U) test over a standard Student's t-test, and what is the primary statistical trade-off?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > A researcher should choose the Wilcoxon rank-sum test when the data are ordinal or when the underlying population distributions violate normality assumptions (e.g., heavily skewed or multimodal data). The primary statistical trade-off is that while non-parametric tests do not require strict distributional assumptions, they suffer from a **loss of statistical power** compared to parametric tests like Student's t-test when normality holds.

---

> [!question] Drill 2: Assumptions of Complete Spatial Randomness (CSR)
> Explain the two fundamental conditions required for an independent random process (IRP) to exhibit complete spatial randomness (CSR) in geospatial analysis.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **First-Order Effect (Equal Probability):** Any event (point) has an equal probability of occurring at any location within the study region (homogeneous intensity across space).
> > 2. **Second-Order Effect (Spatial Independence):** The location of one event is completely independent of the location of any other event (no spatial clustering or dispersion forces acting between points).

---

> [!question] Drill 3: Interpreting Spatial Histograms and Monte Carlo P-values
> In a spatial point pattern analysis testing whether Walmart store locations in Massachusetts follow Complete Spatial Randomness (CSR), a researcher generates a histogram of Average Nearest Neighbor (ANN) values from 1,000 simulations. What does this histogram represent, and how is the empirical p-value calculated if 319 simulated ANN values are more extreme than the observed data?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Histogram Meaning:** The histogram represents the **empirical null distribution** of the Average Nearest Neighbor (ANN) metric generated under the null hypothesis of Complete Spatial Randomness (CSR).
> > - **P-value Calculation:** Using the Monte Carlo formula $p = \frac{\text{more extreme} + 1}{\text{total simulations} + 1}$, the calculation is:
> >   $$p = \frac{319 + 1}{1000 + 1} = \frac{320}{1001} \approx 0.32$$
> >   Because $p = 0.32$ is well above standard significance thresholds ($\alpha = 0.05$), we fail to reject the null hypothesis of CSR.