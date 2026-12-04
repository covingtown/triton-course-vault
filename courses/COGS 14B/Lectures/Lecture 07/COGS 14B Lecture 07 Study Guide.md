# COGS 14B — Lecture 07: The Normal Distribution & Z-Scores

> [!abstract] Executive Summary & Scope
> This study guide provides a comprehensive, 100% source-grounded analysis of COGS 14B Lecture 07, covering the mathematical foundations and applied mechanics of the **Normal Distribution** (Gaussian Distribution), the **Z Distribution** (Unit Normal Distribution), **Z-score transformations**, **area-under-the-curve probability calculations**, **p-values (one-tailed and two-tailed)**, and the **normal approximation to the binomial distribution**. The text integrates material from three core slide decks (Normal Distribution, Z-Score Exercises, and Z-Scores Practice) spanning 81 source pages. Emphasis is placed on step-by-step probabilistic problem solving, standardization formulas, and empirical interpretation of continuous probability density functions.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Historical Origins & The Gaussian Form
- **Historical Attribution:** The normal distribution—famously known as the Gaussian Distribution—bears the name of Carl Friedrich Gauss and Pierre-Simon Laplace `(Normal Distribution Slides 1–3)`.
- **Mathematical Function:** The distribution is defined by the probability density function formula:
  $$\frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{(X-\mu)^2}{2\sigma^2}}$$
  where $\mu$ represents the population mean, $\sigma$ represents the population standard deviation, $\pi$ is the mathematical constant pi ($3.14159\dots$), and $e$ is Euler's number ($2.71828\dots$) `(Normal Distribution Slide 3)`.
- **Key Parameters:** The shape and location of any normal curve are entirely determined by two parameters:
  1. Mean ($\mu$): Determines the central tendency and location of the peak along the horizontal axis `(Normal Distribution Slide 3)`.
  2. Standard Deviation ($\sigma$): Determines the dispersion, spread, or width of the curve `(Normal Distribution Slide 3)`.

### The Z Distribution (Unit Normal Distribution)
- **Standardization:** To simplify probability calculations across distributions with varying means and standard deviations, raw scores ($X$) are converted into standardized scores ($z$) `(Normal Distribution Slide 4)`.
- **Parameters of the Unit Normal Distribution:** The Z distribution is a standardized normal distribution where the mean is fixed at $\mu = 0$ and the standard deviation is fixed at $\sigma = 1$ `(Normal Distribution Slide 4)`.
- **Total Area Under the Curve:** The total area under the probability density curve for any valid probability distribution (including the Z distribution) is exactly $1.00$ (or $100\%$) `(Normal Distribution Slides 5–6)`. Because the normal distribution is perfectly symmetrical:
  - Exactly $0.50$ ($50\%$) of the area lies above the mean ($z > 0$) `(Normal Distribution Slides 5–11)`.
  - Exactly $0.50$ ($50\%$) of the area lies below the mean ($z < 0$).
- **Empirical Proportions & Approximations:** Approximate proportions in standard deviation bands include:
  - Between $z = 0$ and $z = 1$, the proportion is approximately $0.34$ ($34\%$) `(Normal Distribution Slide 7)`.
  - Between $z = 1$ and $z = 2$, the proportion is approximately $0.14$ ($14\%$) `(Normal Distribution Slide 7)`.
  - In the tail beyond $z = 2$, the proportion is approximately $0.02$ ($2\%$) `(Normal Distribution Slide 7)`.
  - Total area between $z = -1$ and $z = 1$ equals $0.68$ ($68\%$) `(Normal Distribution Slide 12)`.

### Step-by-Step Protocols for Finding Area Under the Normal Curve
- **Protocol for Finding Area from Raw Scores or Z-Scores:**
  1. *Sketch distribution:* Draw the normal curve, labeling the mean ($\mu$) and standard deviation ($\sigma$) or $z = 0$ `(Normal Distribution Slide 15; Z-Score Exercises Slide 10; Z-Scores Practice Slide 13)`.
  2. *Shade area:* Shade in the exact region corresponding to the target probability or proportion `(Normal Distribution Slide 15; Z-Score Exercises Slide 10; Z-Scores Practice Slide 13)`.
  3. *Restate in terms of z:* Convert raw scores ($X$) into z-scores using the transformation formula:
     $$z_i = \frac{X_i - \mu}{\sigma}$$
     `(Normal Distribution Slide 15, 24; Z-Score Exercises Slide 10; Z-Scores Practice Slide 13)`.
  4. *Use Unit Normal Table:* Look up the corresponding proportions (body, tail, or between mean and $z$) from the Unit Normal Table to calculate the final probability `(Normal Distribution Slide 15–16; Z-Score Exercises Slide 10; Z-Scores Practice Slide 13)`.

### Core Transformation Formulas
- **Z-Score Formula (Raw to Z):**
  $$z_i = \frac{X_i - \mu}{\sigma}$$
  *(Example from source: For $\mu = 100$, $\sigma = 15$, and $X = 110$, $z = \frac{110 - 100}{15} = \frac{10}{15} = 0.667$) `(Normal Distribution Slides 23–24)`.*
- **Raw Score Formula (Z to Raw):**
  $$X_i = \mu + z_i\sigma$$
  *(Example from source: For $\mu = 100$, $\sigma = 15$, and $z = 0.84$, $X_i = 100 + 0.84(15) = 100 + 12.6 = 112.6$) `(Z-Score Exercises Slide 8)`.*

### P-Values and Extreme Scores
- **Definition of a P-Value:** A p-value is a way of describing how extreme a score is within a distribution. Specifically, it represents the proportion of the distribution that is *more extreme* than a given score `(Z-Score Exercises Slides 12, 14)`.
- **One-Tailed P-Value:** The proportion of the distribution more extreme in *one* specified tail (e.g., $p(X > 112.6)$ or $p(z > 0.84) = 0.20$) `(Z-Score Exercises Slides 12–13)`.
- **Two-Tailed P-Value:** The proportion of the distribution more extreme in *both* tails combined. For a symmetrical normal distribution, this is calculated by doubling the one-tailed p-value `(Z-Score Exercises Slides 14–15)`:
  $$\text{Two-Tailed P-Value} = 2 \times (\text{One-Tailed P-Value})$$
  *(Example from source: For $z = 0.84$, one-tailed tail proportion is $0.20$, so the two-tailed p-value is $0.20 + 0.20 = 0.40$) `(Z-Score Exercises Slide 15)`.*

### Normal Approximation to the Binomial Distribution
- **Application:** When dealing with discrete outcomes like coin flips (e.g., number of heads out of 100 coin flips), the binomial distribution can be approximated using a normal distribution when sample size is sufficiently large `(Z-Score Exercises Slides 16, 18)`.
- **Worked Example:** For 100 coin flips where expected mean is $\mu = 50$ heads and standard deviation is $\sigma = 5$ heads:
  - Finding the probability of getting 60 or more heads: $p(\text{Heads} > 60)$ `(Z-Score Exercises Slide 16)`.
  - Convert 60 to a z-score: $z = \frac{60 - 50}{5} = \frac{10}{5} = 2.0$.
  - One-tailed p-value for $z > 2.0$ is $0.0228$ `(Z-Score Exercises Slide 18)`.
  - Two-tailed p-value is $2 \times 0.0228 = 0.0456$ `(Z-Score Exercises Slide 18)`.
- **Critical Assumption Warning:** Proportions, z-scores, and probability lookups derived from the Unit Normal Table are **correct only for normally distributed data** `(Z-Score Exercises Slide 19; Z-Scores Practice Slide 31)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Normal Distribution** | A continuous, bell-shaped probability distribution defined mathematically by the mean ($\mu$) and standard deviation ($\sigma$), symmetric about its peak. |
| **Z Distribution (Unit Normal)** | A standardized normal distribution where $\mu = 0$ and $\sigma = 1$, allowing universal probability lookups across disparate datasets. |
| **Z-Score ($z_i$)** | A standardized metric representing the exact number of standard deviations a raw score ($X_i$) lies above ($\text{positive}$) or below ($\text{negative}$) the mean ($\mu$), calculated as $z_i = \frac{X_i - \mu}{\sigma}$. |
| **Raw Score ($X_i$)** | An original, unstandardized data point from a distribution, which can be recovered from a z-score using $X_i = \mu + z_i\sigma$. |
| **Unit Normal Table** | A statistical reference table providing the exact proportions of area under the standard normal curve corresponding to specific z-scores (broken into body, tail, and mean-to-z proportions). |
| **P-Value** | The proportion of a distribution that is more extreme than a given score, quantifying the rarity or extremity of an observed value. |
| **One-Tailed P-Value** | The proportion of a distribution located in a single, specified tail beyond an observed score (e.g., $p(z > z_{obs})$). |
| **Two-Tailed P-Value** | The combined proportion of a distribution located in both extreme tails beyond an observed score, calculated as twice the one-tailed p-value. |
| **Normal Approximation to the Binomial** | A statistical method using continuous normal distribution z-scores to approximate discrete binomial probabilities (such as coin flip outcomes) when parameters $\mu$ and $\sigma$ are known. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Score X_i"] -->|"Apply Standardization Formula: z = (X_i - mu) / sigma"| B["Z-Score (Unit Normal z)"]
    B -->|"Consult Unit Normal Table"| C["Identify Proportions"]
    C -->|"Body Proportion"| D["Cumulative Area from Tail to Point"]
    C -->|"Tail Proportion"| E["Extreme Probability p(z > z_crit)"]
    C -->|"Mean-to-Z Proportion"| F["Central Area Between Mean and Z"]
    
    G["Target Probability / Area"] -->|"Look up Z-boundary in Table"| H["Find Critical Z-Score"]
    H -->|"Apply Raw Score Formula: X_i = mu + z*sigma"| I["Recover Raw Score X_i"]
    
    E -->|"One-Tailed Extreme Proportion"| J["One-Tailed P-Value"]
    E -->|"Multiply by 2 for Both Tails"| K["Two-Tailed P-Value"]
```

---

## 4. Quantitative & Statistical Formalism

- **Gaussian Probability Density Function:**
  $$f(X) = \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{X - \mu}{\sigma}\right)^2}$$
  *(Defines the theoretical height of the normal curve at any raw score $X$ given mean $\mu$ and standard deviation $\sigma$.)*

- **Z-Score Transformation (Standardization):**
  $$z_i = \frac{X_i - \mu}{\sigma}$$
  *(Converts any raw observation $X_i$ into standard deviation units relative to the population mean and spread.)*

- **Raw Score Recovery Formula:**
  $$X_i = \mu + z_i\sigma$$
  *(Isolates and computes the original raw score from a given z-score, mean, and standard deviation.)*

- **Two-Tailed P-Value Calculation:**
  $$p_{\text{two-tailed}} = 2 \times p_{\text{one-tailed}}$$
  *(Combines tail probabilities symmetrically across both extremes of the distribution.)*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Z-Score Calculation and Probability
> Given a normal distribution of IQ scores with a mean $\mu = 100$ and standard deviation $\sigma = 15$, calculate the z-score for a raw score of $X = 110$ and determine whether the z-score is positive or negative and why.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Apply the z-score formula: $z = \frac{X - \mu}{\sigma} = \frac{110 - 100}{15} = \frac{10}{15} = 0.667$.
> > 2. **Explanation:** The z-score is **positive** ($+0.667$) because the raw score ($110$) is greater than the population mean ($100$). This indicates the score lies $0.667$ standard deviations *above* the mean `(Normal Distribution Slides 23–24)`.

---

> [!question] Drill 2: Converting Z-Score Back to Raw Score
> Suppose you are working with a normal distribution where $\mu = 100$ and $\sigma = 15$. You are given a target tail proportion where the critical z-score is $z = 0.84$. What is the corresponding raw score $X$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Apply the raw score recovery formula: $X_i = \mu + z_i\sigma$.
> > 2. Substitute the given values: $X_i = 100 + 0.84(15) = 100 + 12.6 = 112.6$.
> > 3. **Explanation:** A raw score of $112.6$ corresponds exactly to a z-score of $0.84$ in this distribution `(Z-Score Exercises Slide 8)`.

---

> [!question] Drill 3: One-Tailed vs. Two-Tailed P-Values
> An experimental result yields a standardized z-score of $z = 0.84$, which corresponds to a one-tailed tail proportion (p-value) of $0.20$. What is the two-tailed p-value for this score, and what does it conceptually represent?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Calculate the two-tailed p-value by doubling the one-tailed p-value: $2 \times 0.20 = 0.40$.
> > 2. **Explanation:** The one-tailed p-value ($0.20$) represents the proportion of the distribution more extreme in *one* tail ($z > 0.84$). The two-tailed p-value ($0.40$) represents the total proportion of the distribution more extreme in *both* tails combined ($z > 0.84$ or $z < -0.84$) `(Z-Score Exercises Slides 14–15)`.

---

> [!question] Drill 4: Normal Approximation to Binomial Coin Flips
> You flip a fair coin 100 times and obtain 60 heads. Given a binomial expected mean of $\mu = 50$ heads and a standard deviation of $\sigma = 5$ heads, what is the one-tailed p-value of obtaining 60 or more heads?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Convert the raw head count ($X = 60$) to a z-score: $z = \frac{60 - 50}{5} = \frac{10}{5} = 2.0$.
> > 2. Look up the tail proportion for $z = 2.0$ in the Unit Normal Table, which yields $0.0228$.
> > 3. **Explanation:** The one-tailed p-value is $0.0228$ ($2.28\%$), indicating that getting 60 or more heads out of 100 flips by chance is a relatively rare event (`p < 0.05`) `(Z-Score Exercises Slides 16, 18)`.

---

> [!question] Drill 5: Methodological Assumptions
> Can you safely use the Unit Normal Table and z-score proportions to calculate exact probabilities for any arbitrary dataset (e.g., heavily skewed reaction time data or bimodal attitude ratings)? Why or why not?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > **Answer:** **No.** 
> > **Explanation:** Proportions and probability lookups from the Unit Normal Table are **correct only for normally distributed data** `(Z-Score Exercises Slide 19; Z-Scores Practice Slide 31)`. If the underlying data violate normality (e.g., skewness or kurtosis), standard z-score table lookups will yield inaccurate probability estimates.