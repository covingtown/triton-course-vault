# COGS 14B — Lecture 04: Describing Distributions & Central Tendency

> [!abstract] Executive Summary & Scope
> This lecture explores quantitative metrics for describing distributions through measures of central tendency: the **Mean**, **Median**, and **Mode**. We examine population versus sample notation, summation calculus, the physical center of mass interpretation of the arithmetic mean, positional rules for calculating the median across odd and even sample sizes, frequency-based mode identification, and decision rules for selecting the optimal measure of central tendency based on measurement scales and distributional skewness (Slides 1–41).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Central Tendency & Intuitive Middle
- **Visualizing the Middle**: Initial polling tasks demonstrate that identifying "the middle" of a distribution depends entirely on mathematical criteria (Slides 2–3).
- **Core Triad**: The three primary measures of central tendency are the **Mean**, **Median**, and **Mode** (Slide 4).

### The Mean: Notation and Calculation
- **Parameter vs. Statistic**:
  - Population Mean: Symbolized by the Greek letter $\mu$ (pronounced "mew") (Slide 5).
  - Sample Mean: Symbolized by $M$ or $\bar{X}$ ("X bar") (Slide 5).
- **Population Formula**: Calculated as the sum of all scores divided by the total number of scores in the population (Slides 6–7).
- **Summation Notation ($\sum$)**: Instructs the researcher to "take the sum of" specified values (Slides 8, 18).
- **Index Number and Working Tables**:
  - Utilizing index values ($i$) mapped to scores ($X$) for rigorous mathematical tracking (Slides 10–15). For example, given a dataset where $i \in \{1, 2, 3, 4\}$ and $X \in \{8, 6, 7, 9\}$, summation operations aggregate individual data points systematically (Slides 10–14).
  - Check your understanding exercises reinforce the summation of specific indexed variables (e.g., $X_1 = 0, X_2 = 3, X_3 = 8, X_4 = 3$, yielding a sum of $14$) (Slides 16–17).

### The Mean as Center of Mass
- **Visualizing the Mean**: For a distribution of scores such as $2, 2, 6, 10$, the sum is $20$, and the mean is $20 / 4 = 5$ (Slide 21).
- **Signed Distances**: 
  - Calculating deviations from the mean ($X - \bar{X}$) yields signed distances. For $2, 2, 6, 10$ with $\bar{X} = 5$:
    - $2 - 5 = -3$
    - $2 - 5 = -3$
    - $6 - 5 = +1$
    - $10 - 5 = +5$
  - Summing the signed distances: $(-3) + (-3) + (+1) + (+5) = 0$ (Slide 22).
- **Physical Interpretation**: The mean acts as the **center of mass** (balance point) of a distribution; it is the exact location where the sum of all signed deviations equals zero (Slide 22).

### The Median: Positional Division
- **Definition**: The median is the score that divides a distribution such that 50% of individuals fall at or below that value (Slide 24).
- **Key Characteristics**:
  - Based on the *number of observations*, not physical mass or distance (Slide 24).
  - Appropriate for **ordinal**, **interval**, or **ratio** scale data; **not valid for nominal data** (Slide 24).
- **Computational Rules**:
  - **Odd Number of Scores**:
    1. Order scores from lowest to highest (Slide 27).
    2. Identify median position via index $i = \frac{N + 1}{2}$ (Slides 26–27). For example, with $N = 5$ scores ($1, 5, 6, 8, 8$), $i = \frac{5 + 1}{2} = 3$, meaning the median is the 3rd score ($6$) (Slide 26).
  - **Even Number of Scores**:
    1. Order scores from lowest to highest (Slide 28).
    2. Identify middle positions via $i = \frac{N}{2}$ and $i = \frac{N}{2} + 1$ (Slide 28). For example, with $N = 6$ scores ($1, 5, 6, 8, 8, 11$), $\frac{6}{2} = 3$ and $\frac{6}{2} + 1 = 4$, making the median the mean of the 3rd and 4th scores ($6$ and $8$), resulting in $\frac{6 + 8}{2} = 7$ (Slides 28–30).

### The Mode: Frequency Maximization
- **Definition**: The mode is the score or category that possesses the **greatest frequency** ($f$) within the dataset (Slides 32, 34).
- **Scale Applicability**: Appropriate for **all measurement scales** (nominal, ordinal, interval, ratio) (Slide 32).
- **Distributional Variations**: Can feature single peaks (unimodal), dual peaks (**bimodal distribution**, Slide 35), or multiple peaks. Real-world examples include counting "Pets my Friends Have" (Slide 36).

### Measure Selection Criteria and Skewness Effects
- **Decision Matrix**:
  - **Mean**: Use for interval/ratio data by default unless substantial reasons dictate otherwise (Slide 37, 41).
  - **Median**: Use for ordinal data, or when interval/ratio data are **highly skewed** or contain extreme outliers (Slide 37, 41).
  - **Mode**: Use for nominal data, or when the most common score is the most meaningful descriptor (Slide 37, 41).
- **Impact of Skewness on the Mean**:
  - Because the mean incorporates the exact numerical value of *every* observation, it is highly sensitive to extreme observations (outliers) and is "dragged out" in the direction of the skew (Slide 39).
  - In heavily skewed distributions, the mean may fall in a region with zero actual observations, failing to describe the typical dataset center effectively (Slide 40).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Population Mean ($\mu$)** | The arithmetic average of an entire population, calculated by summing all population scores ($\sum X$) and dividing by the total population size ($N$). |
| **Sample Mean ($M$ or $\bar{X}$)** | The arithmetic average of a subset (sample) drawn from a population, calculated by summing sample scores and dividing by sample size ($n$). |
| **Summation Notation ($\sum$)** | A mathematical operator directing the researcher to sum a sequence of indexed numerical values. |
| **Center of Mass** | The mechanical property of the arithmetic mean where the sum of all signed deviations of scores from the mean equals zero ($\sum (X - \bar{X}) = 0$). |
| **Median** | The positional score dividing a rank-ordered distribution such that exactly 50% of observations fall at or below that value; appropriate for ordinal, interval, and ratio data. |
| **Mode** | The category or score with the highest absolute frequency ($f$) in a dataset; the only measure of central tendency valid for nominal data. |
| **Bimodal Distribution** | A frequency distribution exhibiting two distinct modal peaks of high frequency. |
| **Distributional Skew** | Asymmetry in a frequency distribution that pulls the arithmetic mean toward the tail, necessitating the use of the median as a robust measure of central tendency. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Dataset / Variable Scale"] --> B{"Measurement Scale"}
    B -->|"Nominal Scale"| C["The Mode Only"]
    B -->|"Ordinal Scale"| D["The Median or Mode"]
    B -->|"Interval / Ratio Scale"| E{"Distribution Shape"}
    E -->|"Symmetrical / Unskewed"| F["The Mean (Standard Choice)"]
    E -->|"Highly Skewed / Outliers Present"| G["The Median (Robust Center)"]
    E -->|"Multi-peaked Frequency"| H["The Mode (Bimodal / Multimodal)"]
```

---

## 4. Quantitative & Statistical Formalism

- **Population Mean Formula**:
  $$\mu = \frac{\sum_{i=1}^{N} X_i}{N}$$

- **Sample Mean Formula**:
  $$\bar{X} = \frac{\sum_{i=1}^{n} X_i}{n}$$

- **Center of Mass (Zero-Sum Deviation Property)**:
  $$\sum_{i=1}^{n} (X_i - \bar{X}) = 0$$

- **Median Index Formulas**:
  - *Odd $N$*: 
    $$i = \frac{N + 1}{2}$$
  - *Even $N$*: 
    $$\text{Median} = \frac{X_{(N/2)} + X_{(N/2) + 1}}{2}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Center of Mass Property
> A researcher calculates the mean of a sample of reaction time scores to be $\bar{X} = 450\text{ ms}$. If four specific participants have raw scores of $420$, $440$, $460$, and $480$, what is the sum of their signed deviations from the mean, $\sum (X - \bar{X})$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The sum of the signed deviations is **0**.
> > *Explanation:* By mathematical definition, the arithmetic mean acts as the center of mass for any distribution. The sum of all signed distances from the mean ($\sum (X - \bar{X})$) is always exactly zero, regardless of the specific values or sample size.

> [!question] Drill 2: Calculating the Median for Even $N$
> Given the following ordered set of ratio-scale test scores ($N = 6$): $\{12, 15, 22, 28, 35, 40\}$, compute the median.
>
> > [!faq]- Click to reveal solution
> > **Answer:** The median is **25**.
> > *Explanation:* Because $N = 6$ is even, we locate the two middle positions using $i = \frac{N}{2} = \frac{6}{2} = 3$ and $i = \frac{N}{2} + 1 = 4$. The 3rd score is $22$ and the 4th score is $28$. Taking the mean of these two middle numbers yields $\frac{22 + 28}{2} = \frac{50}{2} = 25$.

> [!question] Drill 3: Measure Selection under Skewness
> A cognitive psychology experiment measures household income and reaction time on a highly skewed cognitive task featuring extreme outlier participants. Which measure of central tendency is most appropriate, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The **Median** is the most appropriate measure.
> > *Explanation:* When interval or ratio data are highly skewed or contain extreme outliers, the arithmetic mean is heavily influenced ("dragged out") in the direction of the tail and may fall in a region with few or zero observations. The median is robust against extreme scores because it is based on positional frequency (50th percentile) rather than exact numerical values and total mass.