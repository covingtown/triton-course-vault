# COGS 14A — Lecture 16: More Measures & Correlational Data

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture bridges descriptive statistics and correlational research methodologies. It systematically examines measures of central tendency (median, mode, and their sensitivities), measures of dispersion (range and standard deviation), and bivariate relationships via Karl Pearson's correlation coefficient ($r$). Furthermore, it contrasts observational correlational designs with true experimental methodologies, detailing critical empirical vulnerabilities such as the third-variable problem, spurious correlations, and Simpson's Paradox.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Descriptive Statistics & Central Tendency
- **Purpose of Sample Statistics**: Before comparing groups, researchers must compute sample statistics to estimate unknown population parameters. The choice of statistic depends strictly on the measurement scale (nominal, ordinal, interval, or ratio) `(Slides 3–4)`.
- **Median vs. Mean**: The median represents the middle score when data are ordered. It is uniquely valuable when distributions are heavily skewed by extreme values (outliers), whereas the mean is highly sensitive because it incorporates every data point in its calculation `(Slides 5–6, 13–14)`.
- **Distribution Skewness**: Skew occurs when extreme values elongate one tail of a distribution `(Slide 7)`:
  - *Positively skewed (right-skewed)*: The tail extends toward higher positive values.
  - *Negatively skewed (left-skewed)*: The tail extends toward lower values. From a student's perspective on an exam, a negative skew is advantageous because most individuals score high while low scores pull the mean down `(Slides 7–9)`.
- **Mode**: The value or category with the greatest frequency `(Slide 10)`:
  - Appropriate across all measurement scales (nominal, ordinal, interval, ratio) and acts as the *only* measure of central tendency usable for nominal data.
  - Completely unaffected by outliers.
  - Can be *bimodal* or multimodal, signaling that the sample may be drawn from more than one underlying population (e.g., first-year lawyers' salaries) `(Slides 10–12)`.

### Measures of Dispersion & Variability
- **Dispersion Overview**: Quantifies how "spread out" sample data are around the center `(Slide 15)`:
- **Range**: The (exclusive) difference between maximum and minimum observed values ($\text{Max} - \text{Min}$) `(Slides 16–18)`:
  - *Limitations*: Derived from only two extreme observations, ignores the majority of data points, fails to replicate reliably across samples, scales upward with sample size due to higher probability of capturing extremes, and displays extreme sensitivity to outliers.
- **Standard Deviation ($s$ for samples, $\sigma$ for populations)**: The most critical measure of variability `(Slides 19–21)`:
  - Defined as the typical (standard) distance that scores deviate from the mean.
  - Utilizes *all* observations to quantify spread.
  - Essential for inferential statistics, allowing sample variance to estimate unknown population variance.

### Group Comparisons & Statistical Testing
- **Group Comparison Logic**: To determine if group differences reflect true experimental effects rather than random chance, researchers evaluate the ratio of between-group variability to within-group variability `(Slides 22–23)`:
  $$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of Independent Variable} + \text{Error}}{\text{Error}}$$
  - *Error term* encompasses sampling error, measurement error, and nuisance variables. Nuisance variables inflate within-group variability.
- **Statistical Tests by Scale**:
  - *Qualitative data*: Chi-squared ($\chi^2$) for nominal data; Mann-Whitney U or Wilcoxon rank-sum for ordinal data `(Slide 24)`.
  - *Quantitative data (interval/ratio)*: Student's t-test compares two sample means; Fisher's F-test (ANOVA) compares three or more sample means. Quantitative tests offer higher statistical power, minimizing Type II errors (misses) `(Slide 24)`.

### Measures of Relationships & Bivariate Data
- **Correlational Data**: Observational designs examining relationships between two quantitative variables without direct manipulation of an independent variable `(Slides 25–27)`:
  - *Bivariate Data*: Each observation pairs two measurements ($X$ and $Y$) from a single unit of analysis (e.g., hours slept and GPA, stress and cortisol, income and happiness).
- **Directional Relationships**:
  - *Positive Relationship*: As $X$ increases, $Y$ tends to increase `(Slide 29)`.
  - *Negative Relationship*: As $X$ increases, $Y$ tends to decrease `(Slide 29)`.
  - *No Relationship*: Absence of systematic co-variation between variables `(Slide 29)`.
- **Karl Pearson's Correlation Coefficient ($r$)**: A standardized metric ranging from $-1.00$ to $+1.00$ quantifying the strength and direction of a linear relationship between interval or ratio variables `(Slides 30–31)`:
  - Measures the degree to which $X$ and $Y$ vary together relative to how they vary separately.
  - Spearman's rho ($\rho$) is substituted when data are measured on an ordinal scale `(Slide 30)`.
- **Simple Linear Regression**: The "line of best fit" minimizing squared distances of points from the line `(Slide 32)`:
  - Permits *interpolation* (predicting points within the observed data range safely) and *extrapolation* (predicting outside the observed range, which carries higher risk) `(Slide 32)`.
- **Multivariate Data & Multiple Correlation**: Evaluates relationships involving more than two variables `(Slide 35)`:
  - Multiple correlation coefficient ranges from $0.0$ to $1.00$, measuring predictive strength without directional sign.
  - Multiple regression analysis provides the specific direction and relative contribution of each predictor variable.

### Observational Pitfalls & Experimental Control
- **Strengths of Correlational Studies**: Essential for studying immutable subject variables (age, sex, ethnicity, IQ) and investigating topics where experimental manipulation is unethical (tumors, early nutrition) or impractical `(Slide 36)`.
- **Weaknesses of Correlational Studies**: Incapable of establishing causal inferences due to susceptibility to confounding variables and the *third-variable problem* `(Slides 36–38)`:
  - *Spurious Relationships*: Coincidental statistical associations driven by unmeasured third variables (e.g., positive correlation between ice cream sales and murder rates driven by ambient temperature; imported lemons and highway fatalities) `(Slides 37–38)`.
- **Simpson's Paradox**: An empirical phenomenon where an apparent statistical relationship within an aggregated dataset reverses or disappears when the data are disaggregated into distinct subpopulations `(Slides 39–40)` (e.g., negative height-mass correlation in combined athletes transforms into strong positive correlations within specific sports like sumo wrestling or volleyball).
- **Correlations vs. Experiments**: Experiments manipulate independent variables directly to isolate causal mechanisms under tight controls, whereas correlational studies are restricted to observational description and hypothesis generation `(Slide 41)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Median** | The middle score in an ordered distribution; used instead of the mean when extreme values skew the dataset. |
| **Mode** | The most frequently occurring value or category in a distribution; usable across nominal, ordinal, interval, and ratio scales. |
| **Positive Skew** | A non-normal distribution where extreme high values elongate the right tail, pulling the mean above the median. |
| **Negative Skew** | A non-normal distribution where extreme low values elongate the left tail, pulling the mean below the median. |
| **Exclusive Range** | The difference between the maximum and minimum observed values in a sample ($\text{Max} - \text{Min}$). |
| **Standard Deviation** | The typical or average distance that individual scores deviate from the distribution mean, utilizing all data points. |
| **Bivariate Data** | A dataset where each observational unit contains measurements of two distinct quantitative variables ($X$ and $Y$). |
| **Pearson's Correlation ($r$)** | A parametric coefficient ranging from $-1.00$ to $+1.00$ measuring the direction and linear strength of bivariate co-variation. |
| **Simple Linear Regression** | The mathematical line of best fit that minimizes point distances, enabling data interpolation and extrapolation. |
| **Multiple Correlation** | A statistical method assessing the predictive strength of two or more predictor variables on a single criterion variable. |
| **Subject Variable** | An immutable participant attribute (e.g., sex, ethnicity, age, medical history) that cannot be experimentally manipulated. |
| **Third-Variable Problem** | A methodological confound where an unmeasured extraneous variable drives co-variation between two observed variables. |
| **Spurious Relationship** | A mathematical association between two variables that is entirely coincidental or driven by an unacknowledged third factor. |
| **Simpson's Paradox** | A statistical reversal phenomenon where aggregated population trends invert when data are separated by subpopulations. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Statistical Data Analysis"] --> B["Descriptive Statistics"]
    A --> C["Relational & Inferential Statistics"]

    B --> D["Measures of Central Tendency"]
    B --> E["Measures of Dispersion"]

    D --> D1["Mode (Nominal/All Scales)"]
    D --> D2["Median (Ordinal/Interval/Ratio, Skew-Resistant)"]
    D --> D3["Mean (Interval/Ratio, Highly Sensitive)"]

    E --> E1["Range (Max minus Min, Sample-Size Dependent)"]
    E --> E2["Standard Deviation (Average Distance from Mean)"]

    C --> F["Bivariate & Multivariate Correlation"]
    C --> G["Group Comparison Tests"]

    F --> F1["Pearson's r (Linear Interval/Ratio Data)"]
    F --> F2["Spearman's rho (Ordinal Data)"]
    F --> F3["Multiple Regression (Multivariate Prediction)"]

    G --> G1["Qualitative (Chi-Squared, Mann-Whitney U)"]
    G --> G2["Quantitative (Student's t-test, ANOVA F-test)"]
```

---

## 4. Quantitative & Statistical Formalism

- **Exclusive Range Calculation**:
  $$\text{Range} = X_{\max} - X_{\min}$$
  *(Where $X_{\max}$ and $X_{\min}$ represent the maximum and minimum observed values in the sample distribution).*

- **Group Comparison Variability Ratio**:
  $$\frac{\text{Between-Group Variability}}{\text{Within-Group Variability}} = \frac{\text{Effect of IV} + \text{Error}}{\text{Error}}$$
  *(Where Error includes sampling error, measurement error, and nuisance variables).*

- **Pearson's Correlation Conceptual Ratio**:
  $$r \approx \frac{\text{Degree to which } X \text{ and } Y \text{ vary together}}{\text{Random variability of } X \text{ and } Y} = \frac{\text{Covariance}(X, Y)}{\text{Variability}(X) \cdot \text{Variability}(Y)}$$
  *(Bounded strictly within the mathematical interval $[-1.00, +1.00]$).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Central Tendency Sensitivity
> Which measure of central tendency is considered the most sensitive to raw data values, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The **Mean** is the most sensitive measure of central tendency because its mathematical calculation incorporates *every single data point* collected in the sample. By contrast, the median relies on the middle rank, and the mode relies solely on category frequencies.

---

> [!question] Drill 2: Evaluating Correlation Coefficients
> A researcher calculates four Pearson correlation coefficients in a cognitive psychology study: $A = +0.67$, $B = -0.39$, $C = +0.25$, and $D = -0.76$. Which correlation coefficient indicates the strongest relationship between the two variables?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **D ($r = -0.76$)** represents the strongest relationship. 
> > *Explanation:* The absolute value ($|-0.76| = 0.76$) determines the *strength* of the association, which is larger than $0.67$, $0.39$, and $0.25$. The negative sign merely indicates the *direction* of the relationship (inverse co-variation), not its magnitude.

---

> [!question] Drill 3: Methodological Confounding & Simpson's Paradox
> An investigator combines data from sumo wrestlers and volleyball players, finding an unexpected negative correlation ($r = -0.77$) between height and mass. However, when analyzed separately, both sports show strong positive correlations. What statistical phenomenon explains this reversal?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Simpson's Paradox**.
> > *Explanation:* Simpson's paradox occurs when an apparent statistical relationship within an aggregated dataset reverses or disappears entirely when the data are disaggregated along another variable (in this case, athletic discipline/sport). Combining distinct populations can generate misleading aggregate trends due to underlying group differences.