# COGS 108 — Lecture 07: Statistical Inference 1

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational mechanics of statistical inference, bridging population parameters to sample statistics and emphasizing the inherent randomness of random samples `(Slides 1–4)`. It investigates empirical research paradigms examining real-world associations—such as the relationship between air pollution control ($PM_{2.5}$) and human lifespan—while parsing the methodological implications of sampling frames `(Slides 5–13)`. The curriculum categorizes approaches to inference into four distinct domains (Correlation, Comparison of Means, Regression, and Non-Parametric Tests) `(Slides 14–15)` and deep-dives into bivariate correlation metrics (`Pearson's r`, `Slides 16–28`) and group difference testing (`t-tests`, `Slides 29–35`). Crucially, it demystifies Null Hypothesis Statistical Testing (NHST), meticulously contrasting the true definition of a `p-value` ($P(D | H_0)$) against the widespread misconception of Type I error rates ($P(H_0 | D)$) `(Slides 36–52)`. Finally, it introduces foundational effect size metrics (`Cohen's d`) to quantify practical significance alongside statistical significance `(Slides 53–57)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Population Sampling & Inference Foundations `(Slides 1–13)`
* **The Inferential Challenge**: Statistical inference aims to draw generalized conclusions about an entire **population** (every individual of interest) using data collected from only a subset, known as a **sample** `(Slides 1–2)`. 
* **Random Sampling Variability**: Random samples are inherently random. They systematically differ from one another and from the true population parameters due to sampling error `(Slide 3)`.
* **Empirical Case Study ($PM_{2.5}$ and Lifespan)**:
  * *Research Question*: Is there a causal/associational relationship between air pollution control and lifespan `(Slide 5)`?
  * *Empirical Finding*: A decrease of $10\ \mu\text{g/m}^3$ in $PM_{2.5}$ concentration was associated with an increase in mean life expectancy of $0.35$ years ($SD = 0.16$, $p = 0.033$), with stronger associations in dense urban counties `(Slide 5)`.
  * *Population vs. Sample*: The target population consists of every individual in the USA across $3,143$ counties, whereas the actual sample analyzed comprised $545$ US counties that possessed available matching $PM_{2.5}$ data for 2000 and 2007 from the EPA's Air Quality System (AQS) `(Slides 6–10)`.
  * *Sampling Bias & Generalizability*: Selecting counties based on available AQS stations introduces selection criteria that differ markedly from a completely spatially random sample across the US or samples from different historical decades (e.g., 1980s vs. 2020s) `(Slides 11–13)`.

### Four Core Approaches to Statistical Inference `(Slides 14–15)`
Statistical methods for inference are categorized into four primary families based on research design and data properties:
1. **Correlation (Association Between Variables)**: Evaluates how variables co-vary without assigning directional dependency roles (e.g., Pearson Correlation, Spearman Correlation, Chi-Square Test) `(Slides 14–15)`.
2. **Comparison of Means (Difference in Means Between Conditions/Groups)**: Tests whether group means differ significantly (e.g., Student's t-test, ANOVA) `(Slides 14–15, 30)`.
3. **Regression (Predictive Change)**: Assesses whether a change in one independent variable predicts a change in a dependent variable (e.g., Simple Linear Regression, Multiple Regression) `(Slides 14–15)`.
4. **Non-Parametric Tests**: Applied when distributional or parametric assumptions of the primary three categories are violated (e.g., Wilcoxon Rank-Sum Test, Wilcoxon Sign-Rank Test, Sign Test) `(Slides 14–15)`.

### Correlation Mechanics & Pearson's $r$ `(Slides 16–28)`
* **Variables & Directionality**: Bivariate relationships involve an **Independent Variable (IV)** and a **Dependent Variable (DV)** `(Slides 16–18)`:
  * **Positive Correlation**: As the IV value increases, the DV value tends to increase; conversely, smaller IV values correspond to smaller DV values (e.g., Father's height vs. Son's height; fewer student absences vs. higher grades) `(Slides 18–21)`.
  * **Negative Correlation**: As the IV value increases, the DV value tends to decrease (e.g., Number of absences vs. Student grades) `(Slides 20–21)`.
* **Pearson's $r$ Coefficient**: Measures the strength and direction of a *linear* correlation between two continuous variables, bounded strictly within the range $[-1, 1]$ `(Slide 22)`.
* **Core Geometric Insight**: Correlation measures how closely data points cluster around a linear fit, **independent of the slope** of the line `(Slide 23)` (e.g., a line with a very shallow slope can still exhibit a high Pearson's $r$ if the residual variance is minimal).
* **Categorical Association**: To evaluate associations between categorical variables, researchers construct contingency tables and calculate the **phi coefficient** derived from the chi-squared statistic `(Slide 28)`.
* **Causation Warning**: Correlation strictly does not imply causation; spurious correlations frequently arise in observational datasets `(Slide 27)`.

### Hypothesis Testing & The Independent Samples t-Test `(Slides 29–35)`
* **t-Test Purpose**: Tests for statistically significant differences in means between two distinct groups `(Slide 30)` (e.g., comparing human heights between males and females across $N = 10,000$) `(Slide 32)`.
* **Assumptions of the t-Test**:
  1. Data must be **continuous** `(Slides 33, 34)`.
  2. Data must be **normally distributed** within groups `(Slides 33, 34)`.
  3. **Equal variance** between groups (if violated, **Welch's t-test** is utilized) `(Slides 33, 34)`.
  4. Observations must be **unpaired** (independent samples) `(Slide 33)`.
* **Empirical Output Interpretation**: A t-test yields a $t$-statistic, a $p$-value, and a Confidence Interval (CI) for the true difference in means `(Slide 35)`. For example, comparing male vs. female heights yielded $t = -95.6$, $p \ll 0.001$, and a 95% CI of $[-5.43,\ -5.21]$ cm `(Slide 35)`.

### Null Hypothesis Statistical Testing (NHST) & The p-Value `(Slides 36–52)`
* **Definition of a p-Value**: The probability, under the assumption that the null hypothesis ($H_0$) is true, of obtaining test measurements as extreme as or more extreme than the observed results by chance alone `(Slides 36, 40, 50)`.
* **Formal Probability Notation**: 
  $$\text{p-value} = P(D \mid H_0)$$
  *(Probability of observing the Data $D$, given that the Null Hypothesis $H_0$ is true)* `(Slide 50)`.
* **Coin Flipping Simulation Paradigm**: 
  * Flipping a fair coin $16$ times across $1,000,000$ simulation runs demonstrates the expected distribution of heads by chance alone `(Slides 38–39)`.
  * Approximately $40\%$ of the time, exactly $8$ heads and $8$ tails occur `(Slide 39)`.
  * To calculate the $p$-value for an extreme observation (e.g., observing $10$ heads out of $16$), one sums the total frequency of simulation trials that yielded $10$ heads **plus all more extreme outcomes** ($11, 12, 13, 14, 15, 16$ heads), divided by the total number of simulated trials ($1,000,000$) `(Slides 43–47)`:
    $$\text{p-value} = \frac{\text{Count}(\ge 10\text{ heads})}{\text{Total Flips}} = \frac{133,777}{1,000,000} = 0.133\ (13.3\%) \quad (\text{Slides 45–47})$$
* **The Alpha Threshold ($p = 0.05$)**: Historically established as a convention representing a $1/20$ chance of observing the data under the null assumption `(Slide 50)`. 
* **Critical Limitations & Misconceptions of NHST**:
  * **What a p-value CANNOT determine**: When data are highly inconsistent with $H_0$, $p$-values cannot distinguish whether $H_0$ is true but sampling error produced an unusual sample, or whether $H_0$ is false `(Slide 51)`.
  * **The Type I Error Fallacy**: **A p-value is NOT the probability of a Type I error** $P(H_0 \mid D)$ `(Slide 52)`. Type I error is rejecting a true null hypothesis (a false positive) `(Slide 52)`. 
  * **Bayesian Perspective & Real-World Error Rates**: Accounting for the prior probability of the null hypothesis $P(H_0)$, empirical simulation studies demonstrate that a nominal $p = 0.05$ threshold frequently yields an actual Type I error rate between $23\%$ and $50\%$ in practice `(Slide 52)`.

### Effect Sizes & Cohen's $d$ `(Slides 53–57)`
* **Cohen's $d$**: Defined mathematically as the difference between two group means divided by the pooled standard deviation of the data `(Slide 57)`:
  $$d = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}}$$
* **Purpose**: Provides a standardized measure of **effect size**, quantifying the magnitude of an effect independent of sample size constraints `(Slide 57)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Population** | The complete set of every individual or experimental unit about which an investigator wishes to draw conclusions `(Slides 2, 6)`. |
| **Sample** | A subset of individuals actually collected from the population upon which data measurements are recorded `(Slide 2)`. |
| **Pearson's r** | A parametric correlation coefficient measuring the linear strength and direction between two continuous variables, bounded strictly between $-1$ and $+1$ `(Slide 22)`. |
| **Null Hypothesis ($H_0$)** | The baseline statistical assumption stating that there is no true difference, effect, or relationship between variables in the population `(Slide 50)`. |
| **p-Value** | The exact probability of obtaining sample measurement results as extreme as, or more extreme than, those observed, calculated strictly under the assumption that the null hypothesis is true ($P(D \mid H_0)$) `(Slides 36, 50)`. |
| **Type I Error** | The incorrect statistical decision of rejecting the null hypothesis when it is genuinely true (a false positive), incorrectly notated as $P(H_0 \mid D)$ `(Slide 52)`. |
| **Welch's t-Test** | A variation of the independent samples t-test utilized when the assumption of equal variance between groups is violated `(Slide 33)`. |
| **Cohen's d** | An effect size metric calculated by taking the absolute difference between two group means and dividing it by the pooled standard deviation `(Slide 57)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Statistical Inference Framework"] --> B["Correlation (Association)"]
    A --> C["Comparison of Means"]
    A --> D["Regression (Prediction)"]
    A --> E["Non-Parametric Tests"]

    B --> B1["Pearson Correlation (Linear, Continuous)"]
    B --> B2["Spearman Correlation"]
    B --> B3["Chi-Square / Phi (Categorical)"]

    C --> C1["Independent Samples t-Test (Equal Variance)"]
    C --> C2["Welch's t-Test (Unequal Variance)"]
    C --> C3["ANOVA (Multi-Group Comparison)"]

    D --> D1["Simple Linear Regression"]
    D --> D2["Multiple Regression"]

    E --> E1["Wilcoxon Rank-Sum Test"]
    E --> E2["Wilcoxon Sign-Rank Test"]
    E --> E3["Sign Test"]

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:1px
    style C fill:#bbf,stroke:#333,stroke-width:1px
    style D fill:#bbf,stroke:#333,stroke-width:1px
    style E fill:#bbf,stroke:#333,stroke-width:1px
```

---

## 4. Quantitative & Statistical Formalism

* **p-Value Probability Formulation (Null Hypothesis Conditioning)**:
  $$\text{p-value} = P(D \mid H_0)$$
  *Where $D$ represents the observed data (or more extreme results) and $H_0$ represents the null hypothesis model.*

* **Bayesian Relation of Posterior Null Probability**:
  $$P(H_0 \mid D) = \frac{P(D \mid H_0) P(H_0)}{P(D)}$$
  *Connecting the likelihood $P(D \mid H_0)$ to the Type I error fallacy $P(H_0 \mid D)$ via the prior probability of the null $P(H_0)$.*

* **Cohen's $d$ Effect Size Calculation**:
  $$d = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}}$$
  *Where $\bar{x}_1$ and $\bar{x}_2$ represent group means, and $s_{\text{pooled}}$ represents the pooled standard deviation.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Interpreting p-Values in NHST
> A researcher conducts an independent samples t-test comparing cognitive reaction times between two experimental groups and reports a $p$-value of $0.03$. Which of the following statements represents the *exact* statistical definition of this $p$-value?
> A. There is a $3\%$ probability that the null hypothesis is false.
> B. There is a $3\%$ probability that the researcher committed a Type I error.
> C. Assuming the null hypothesis of no difference is true, there is a $3\%$ probability of obtaining a t-statistic as extreme as or more extreme than the one observed by chance alone.
> D. There is a $97\%$ probability that the experimental manipulation caused the difference in reaction times.
>
> > [!faq]- Click to reveal solution
> > **Answer:** C
> > **Explanation:** By definition, a $p$-value represents the conditional probability of observing the data (or more extreme data) given that the null hypothesis is true, expressed formally as $P(D \mid H_0)$. Option A and D confuse the $p$-value with posterior probabilities of hypotheses. Option B represents the common misconception that a $p$-value equals the Type I error rate $P(H_0 \mid D)$.

---

> [!question] Drill 2: Assumptions and Mechanics of Pearson's $r$
> Two datasets are analyzed for correlation. Dataset A has a regression line with a steep positive slope ($m = 4.5$), while Dataset B has a regression line with a very shallow positive slope ($m = 0.1$). However, the data points in Dataset B tightly cluster directly along its regression line with almost zero residual scatter, whereas Dataset A exhibits moderate scatter around its line. Which dataset will yield a higher Pearson correlation coefficient ($r$)?
> A. Dataset A, because a steeper slope inherently reflects a stronger correlation.
> B. Dataset B, because Pearson's $r$ measures how close data points are to forming a linear relationship, independent of the slope.
> C. Both datasets will have identical Pearson's $r$ values because both are positively correlated.
> D. Neither dataset has a valid Pearson's $r$ because slope dictates correlation magnitude.
>
> > [!faq]- Click to reveal solution
> > **Answer:** B
> > **Explanation:** As established in slide 23, correlation measures how close data points are to falling on a straight line, but it has **nothing to do with the slope**. Because Dataset B has tighter clustering (less residual variance) around its line than Dataset A, Dataset B will yield a Pearson's $r$ closer to $1.0$.

---

> [!question] Drill 3: t-Test Assumptions
> A data scientist attempts to run a standard independent samples t-test on a continuous dataset comparing two groups. Upon inspecting the descriptive statistics, they discover that Group 1 has a standard deviation of $58\text{ cm}$ while Group 2 has a standard deviation of $12\text{ cm}$, and the data in Group 2 are heavily bimodal and heavily skewed. Which statistical adjustment or alternative test is most appropriate?
> A. Proceed with the standard t-test because sample size overrides variance inequality.
> B. Utilize **Welch's t-test** to account for unequal variances, or transition to a non-parametric test if normality assumptions are severely violated.
> C. Convert the continuous data into categorical bins and run a chi-square test.
> D. Multiply Group 2's variance by a correction factor until variances match.
>
> > [!faq]- Click to reveal solution
> > **Answer:** B
> > **Explanation:** Standard t-tests assume normal distributions and equal variances between groups. When variances are unequal, **Welch's test** is utilized `(Slide 33)`. When parametric assumptions like normality and continuity are severely violated, non-parametric tests (e.g., Wilcoxon rank-sum) must be employed `(Slide 15)`.