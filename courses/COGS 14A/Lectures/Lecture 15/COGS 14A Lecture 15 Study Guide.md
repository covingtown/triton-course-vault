# COGS 14A — Lecture 15: Measures for Comparing Groups & Scales of Measurement

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational statistical mechanics for empirical measurement, descriptive statistics, and group comparisons in cognitive science. We examine how sample statistics estimate unobserved population parameters under random sampling error, and how measurement scales dictate valid statistical operations. The curriculum progresses from qualitative scales (Nominal, Ordinal) to quantitative scales (Interval, Ratio), contrasting discrete versus continuous data types. Finally, we introduce descriptive measures of central tendency (Mean, Median) and outline the core experimental logic of evaluating whether observed group differences reflect genuine experimental manipulations, random sampling error, or confounding variables `(Slides 1–36)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Measurement and Sampling
- **Population vs. Sample Dynamics**: In empirical research, we aim to characterize population parameters (e.g., a population of 2.4 million adults in San Diego with an average IQ of 100 and a 48%/52% male/female split) but can only measure finite subsets called samples `(Slide 4)`.
- **Random Sampling Error**: Due to random sampling error, sample statistics (e.g., Sample 1: Average IQ 103, 43% male; Sample 2: Average IQ 105, 48% male) will almost never exactly match population parameters nor will they match each other `(Slide 4)`.
- **Normal Distribution**: In the entire population, the average IQ score is 100 by definition, with approximately 95% of the population falling between 70 and 130 in a normal distribution `(Slide 5)`.
- **Properties of Natural Distributions**: Many natural measurement distributions share key characteristics: they are symmetric, have means, medians, and modes of roughly equal value, and resemble bell-shaped curves `(Slide 6)`. Examples include human heights and weights, plant/animal physical characteristics, operationalized psychological constructs, and measurement errors `(Slide 6)`.
- **Mathematical Model of the Normal Curve**: The idealized normal curve specifies the relative frequency of scores in a population via a mathematical equation `(Slide 7)`. While infinite normal curves exist sharing identical bell shapes and symmetry (where mean = median = mode), they vary only in location ($\mu$) and dispersion ($\sigma$) `(Slide 7)`.
- **Experimental Logic & Group Comparisons**: Experiments compare two samples treated with different levels of an independent variable (e.g., placebo vs. smart drug) to assess effects on a dependent variable (e.g., IQ score) `(Slide 8)`. Observed differences must be evaluated to determine if they stem from (1) the independent variable, (2) random sampling error, or (3) confounding variables, requiring valid statistical tests to establish statistical significance `(Slides 8–9)`.

### Scales of Measurement
- **Constraint on Statistical Tests**: Valid statistical comparisons between samples depend strictly on the form and nature of measurements—specifically, their scale or level `(Slide 10)`.
- **Qualitative (Categorical) Scales**:
  - **Nominal Measures**: Labels or categories classifying qualitative data representing differences in kind `(Slides 10–11)`. Examples: place of birth, favorite food, political affiliation, blood type, eye color, cultural group, academic major, gender, favorite sport `(Slides 11, 23–24)`.
  - **Ordinal Measures**: Qualitative categories organized in an ordered/ranked sequence representing differences in degree or magnitude, though intervals between values are not directly comparable `(Slides 12, 15)`. Examples: clothing sizes, competition results, letter grades, freshman/sophomore/junior/senior status, position in line at a cashier `(Slides 12, 15, 23–24)`.
- **Quantitative (Numerical) Scales**:
  - **Interval Measures**: Ordered categories forming intervals of equal size, allowing quantitative comparisons of amounts, but featuring an **arbitrary zero point** that does not indicate the complete absence of the construct `(Slides 13, 15)`. Examples: 12-hour clock time, GPA, temperature in Fahrenheit or Celsius, calendar date `(Slides 13, 15, 23–24)`.
  - **Ratio Measures**: Ordered categories with equal intervals and a **true zero** point allowing measurement of the total absolute amount of something present `(Slides 14–15)`. Examples: distance, weight, income, temperature in Kelvin, cooking time for pasta, reaction time, car speed, age, Olympic medals `(Slides 14–15, 23–24)`.
- **Methodological Nuance on Rating Scales**: Psychological rating scales (e.g., 1–10 happiness scales, depression indices, preferences) are generally treated as ordinal data because extreme ratings (e.g., 9 vs 10) may not equal middle intervals (e.g., 5 vs 6), though some standardized tests like IQ are treated as interval data `(Slides 20–22)`. Note that most standard statistical tests do not require distinguishing between interval and ratio data `(Slide 22)`.

### Data Types: Discrete vs. Continuous
- **Discrete Data**: Consists of isolated numbers or categories with no intermediate values between neighboring categories (e.g., number of siblings, children, vocabulary size, political party) `(Slide 25)`.
- **Continuous Data**: Possesses potentially infinite intermediate values between any two observed points; finer measurement yields higher precision (e.g., height, weight, reaction time, temperature, interest rates, batting averages) `(Slide 25)`.

### Descriptive Statistics: Measures of Central Tendency
- **Purpose**: Descriptive statistics summarize sample data (estimating population parameters) using central tendency (what most data look like) and dispersion/variability (how data vary) `(Slides 27, 30)`.
- **Arithmetic Mean ($\mu$ vs. $\bar{X}$)**:
  - Calculated as the sum of all score values divided by the total number of scores ($\sum X / N$) `(Slide 31)`.
  - Utilizes every score, making it the most sensitive measure of central tendency and the standard for parametric statistical analyses `(Slide 31)`.
  - Appropriate exclusively for interval and ratio scale data; invalid for nominal or ordinal data `(Slide 31)`.
  - Highly vulnerable to outliers, which pull the mean in the direction of extreme values `(Slide 31)`.
  - Notation: Population mean parameter is $\mu$ (mu); sample mean statistic is $\bar{X}$ ("x-bar", frequently denoted as $M$ in publications) `(Slide 32)`.
- **Median**:
  - The middle value when observations are ordered from least to greatest, dividing the distribution such that exactly 50% of observations fall at or below that value `(Slide 33)`.
  - Appropriate for ordinal, interval, and ratio scale data; invalid for nominal data `(Slide 33)`.
  - Robust against outliers; preferred over the mean when extreme values skew the distribution `(Slides 33–35)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Population Parameter** | Numerical characteristic describing an entire target population (e.g., population mean $\mu = 100$), estimated via sample statistics but rarely measured directly due to logistical constraints `(Slide 4)`. |
| **Sample Statistic** | Numerical summary calculated from a finite subset (sample) of a population (e.g., sample mean $\bar{X}$), which estimates population parameters but diverges due to random sampling error `(Slide 4)`. |
| **Normal Distribution** | A symmetric, bell-shaped theoretical probability distribution where the mean, median, and mode are equal, and approximately 95% of scores fall within $\pm 2$ standard deviations of the mean `(Slides 5–7)`. |
| **Nominal Scale** | Qualitative measurement scale where discrete categories represent differences in kind without numerical properties or intrinsic ordering (e.g., blood type, eye color, political party) `(Slides 10–11)`. |
| **Ordinal Scale** | Qualitative measurement scale where categories possess an ordered sequence reflecting differences in magnitude or degree, but with unequal or unmeasurable intervals between ranks (e.g., letter grades, clothing sizes) `(Slides 12, 15)`. |
| **Interval Scale** | Quantitative measurement scale featuring equal-sized intervals between adjacent units and ordered categories, but possessing an arbitrary zero point that does not represent the total absence of the attribute (e.g., Fahrenheit temperature) `(Slides 13, 15)`. |
| **Ratio Scale** | Quantitative measurement scale possessing equal intervals, ordered categories, and an absolute **true zero** point that permits statements about proportional amounts and total absolute quantities (e.g., reaction time, distance, Kelvin temperature) `(Slides 14–15)`. |
| **Discrete Data** | Quantitative data restricted to isolated, distinct numerical values or categories with no intermediate values existing between adjacent units (e.g., number of children, siblings) `(Slide 25)`. |
| **Continuous Data** | Quantitative data capable of taking on an infinite number of intermediate values along a continuum between any two points, limited only by measurement precision (e.g., reaction time, weight) `(Slide 25)`. |
| **Arithmetic Mean ($\bar{X}$ / $\mu$)** | The sum of all observed scores divided by the total number of scores ($N$), serving as the most sensitive measure of central tendency for interval/ratio data, though vulnerable to skewing by outliers `(Slides 31–32)`. |
| **Median** | The exact middle score in a distribution ordered from least to greatest, dividing the dataset into two equal halves (50% above, 50% below), immune to distortion from extreme outlier values `(Slides 33–35)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Empirical Data Collection"] --> B{"Data Type Classification"}
    
    B -->|"Qualitative (Categorical)"| C{"Ordering Present?"}
    B -->|"Quantitative (Numerical)"| D{"True Zero Point?"}
    
    C -->|"No (Differences in Kind)"| E["Nominal Scale\n(e.g., Gender, Blood Type)"]
    C -->|"Yes (Ranked Sequence)"| F["Ordinal Scale\n(e.g., Letter Grades, Finishes)"]
    
    D -->|"No (Arbitrary Zero)"| G["Interval Scale\n(e.g., Fahrenheit, GPA)"]
    D -->|"Yes (Absolute Zero)"| H["Ratio Scale\n(e.g., Reaction Time, Mass)"]
    
    E --> I["Allowed Statistics:\nFrequencies, Modes"]
    F --> J["Allowed Statistics:\nMedians, Percentiles, Rank-Order"]
    G --> K["Allowed Statistics:\nMeans, Variances, Parametric Tests"]
    H --> L["Allowed Statistics:\nGeometric Means, Coefficients of Variation, Parametric Tests"]
```

---

## 4. Quantitative & Statistical Formalism

- **Arithmetic Mean Formula (Sample)**:
  $$\bar{X} = \frac{\sum_{i=1}^{N} X_i}{N}$$
  *Where $\sum X_i$ represents the summation of all individual score values in the sample, and $N$ represents the total sample size `(Slide 31)`.*

- **Arithmetic Mean Formula (Population)**:
  $$\mu = \frac{\sum_{i=1}^{N} X_i}{N}$$
  *Where $\mu$ represents the population parameter for central tendency `(Slide 32)`.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Scales of Measurement Identification
> You design an experiment measuring participants' reaction times (in milliseconds) across three distinct stress conditions: high, medium, and low stress. 
> 1. What is the level of measurement for the **dependent variable** (reaction time)?
> 2. What is the level of measurement for the **independent variable** (stress conditions)?
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > 1. **Dependent Variable (Reaction Time): Ratio scale.** Time has equal intervals and an absolute true zero point (0 ms represents a complete absence of elapsed time), allowing proportional comparisons (e.g., 400 ms is twice as slow as 200 ms) `(Slides 14, 17)`.
> > 2. **Independent Variable (Stress Conditions - High/Medium/Low): Ordinal scale.** The conditions form an ordered sequence representing increasing magnitudes of stress, but the exact quantitative intervals of stress between "low-medium" and "medium-high" are not mathematically guaranteed to be equal `(Slides 19)`.

---

> [!question] Drill 2: Selecting Measures of Central Tendency Under Skew
> A cognitive science research team records household annual incomes in a sample of graduates. Due to several high-earning software engineers, the income distribution is severely right-skewed, with the mean income calculated at $\$106,270$. Which measure of central tendency—the mean or the median—provides a more representative reflection of the "typical" graduate's income, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **The median is more representative.** 
> > *Explanation:* The arithmetic mean uses every score and is highly sensitive to extreme values (outliers). In a right-skewed distribution, a few extremely high earners artificially inflate ("pull") the mean upward, making it higher than the vast majority of scores. The median identifies the exact middle score (50th percentile) and remains unaffected by extreme outlier magnitudes, thereby providing a more accurate representation of the central tendency for skewed quantitative data `(Slides 31, 33–35)`.