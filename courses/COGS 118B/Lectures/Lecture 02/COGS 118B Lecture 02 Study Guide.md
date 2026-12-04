# COGS 118B — Lecture 02: Probability and Stats

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational probabilistic and statistical framework necessary for cognitive modeling and machine learning in COGS 118B. It introduces random variables ($X$) as formal mathematical objects representing uncertain real-world quantities, contrasting discrete countable outcomes with continuous uncountable spaces. The curriculum covers foundational axioms of probability, including the union rule for mutually exclusive and overlapping events, independence assumptions, and key theoretical distributions (Normal, Poisson, Uniform, and Binomial) alongside their governing parameters and algebraic formulas. Mastery of these quantitative structures is essential for evaluating statistical hypotheses, calculating expected risks, and formalizing behavioral or cognitive datasets.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Random Variables & Probabilistic Intuition
- **Definition of a Random Variable ($X$):** A variable whose value is subject to variations due to chance. When dealing with random variables, deterministic predictions are impossible; the optimal inferential response is probabilistic: *"There is $p$ probability that the value of $X$ will be $x$, or the value of $X$ will be between $a$ and $b$"* `(Slides 7, 22)`.
- **Real-World Applications:** Random variables model uncertain phenomena across cognitive science and data science, including stock prices (e.g., Apple Inc.), political outcomes (e.g., senate seats), academic grades, and everyday events (e.g., marshmallows in rocky road ice cream) `(Slides 23)`.
- **Contextual Conditioning:** Evaluating a random variable requires domain knowledge. For example:
  - $X$ as a single die throw or the sum of a pair of dice establishes finite discrete sample spaces `(Slides 8–9)`.
  - $X$ as human height at UCSD in inches or travel time in seconds from Price Center introduces continuous physical measurement spaces `(Slides 10, 21)`.
- **Core Misconceptions (Memory Checks):** 
  - If event $A$ and event $B$ are independent, $P(A \cap B) = P(A)P(B)$, **not** $0$ (which applies exclusively to mutually exclusive events where $P(A \cap B) = 0$). Thus, the independence statement is **False** `(Slide 6)`.
  - A variable distributed according to a Normal distribution extends across real numbers from $-\infty$ to $+\infty$, meaning it **can** take negative values (e.g., temperature anomalies, deviations from a mean). Thus, the statement is **True** `(Slide 6)`.

### Two Fundamental Categories of Random Variables
- **Classification Taxonomy:** Probability computations depend on whether the random variable's sample space is discrete or continuous `(Slide 27)`:
  1. **Discrete Random Variables:** $X$ has a countable and finite number of possible outcomes (e.g., die rolls, coin flips, student counts).
  2. **Continuous Random Variables:** $X$ has an infinite or uncountable number of outcomes (e.g., precise physical measurements, temporal durations, spatial coordinates).

### Axioms of Probability & Discrete Computations
- **Discrete Empirical Example:** Calculating the probability of hitting a "red" outcome on a roulette table with 18 red slots out of 38 total numbers yields $\frac{18}{38} \approx 0.474$ `(Slide 28)`.
- **Set Theory & Probability Rules:**
  - **General Union Rule:** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ `(Slide 29)`.
  - **Mutually Exclusive Rule:** If events $A$ and $B$ are mutually exclusive ($A \cap B = \emptyset$), the joint intersection probability is zero, simplifying the union to: $P(A \cup B) = P(A) + P(B)$ `(Slide 29)`.
- **Continuous Sample Spaces:** Characterized by real numbers over intervals (e.g., $[0, \infty)$). Events represent continuous intervals or specific precision points, such as a person's exact age (e.g., 2 years 6 months), being greater than 21, or falling between 18 and 20 years old `(Slide 30)`.

### Parametric Probability Distributions
Beyond direct counting, probabilities are computed by defining the underlying theoretical distribution of $X$ `(Slide 31)`:

1. **Normal (Gaussian) Distribution:**
   - *Conceptual Basis:* Describes variables that cluster symmetrically around a central mean. Found in adult male heights, molecular velocities in ideal gases, and physical measurement errors `(Slide 34)`.
   - *Parameters:* Mean ($\mu$) and Variance ($\sigma^2$) `(Slide 35)`.

2. **Poisson Distribution:**
   - *Conceptual Basis:* Models the number of discrete events occurring in a fixed interval of time or space, assuming events occur independently at a constant average rate. Examples include phone calls to a call center per minute, web server access rates, or monthly car accidents `(Slide 36)`.
   - *Parameter:* Rate / Mean ($\lambda$) `(Slide 37)`.

3. **Continuous Uniform Distribution:**
   - *Conceptual Basis:* Assigns equal probability density to any outcome within a bounded interval $[a, b]$. Applied in random number generation, lottery drawings, card selection, or waiting times at a bus stop `(Slide 38)`.
   - *Parameters:* Lower boundary ($a$) and upper boundary ($b$) `(Slide 39)`.

4. **Binomial Distribution:**
   - *Conceptual Basis:* Counts the number of successes in $n$ independent yes/no (Bernoulli) trials. Examples include flipping a coin $n$ times and counting heads, or rolling a die 10 times and counting the number of fours `(Slide 40)`.
   - *Parameters:* Number of trials ($n$) and probability of success on each trial ($p$) `(Slide 41)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Random Variable ($X$)** | A formal mathematical object representing the outcome of a stochastic process whose exact value is uncertain, requiring probabilistic bounds ($P(a \le X \le b)$) rather than deterministic point estimates `(Slides 7, 22)`. |
| **Discrete Random Variable** | A random variable characterized by a countable and finite set of distinct possible outcomes (e.g., dice rolls, student attendance counts) `(Slide 27)`. |
| **Continuous Random Variable** | A random variable characterized by an infinite, uncountable set of possible outcomes spanning continuous real-number intervals (e.g., height in inches, time in seconds) `(Slides 10, 21, 27)`. |
| **Mutually Exclusive Events** | Two events $A$ and $B$ whose intersection is empty ($A \cap B = \emptyset$), causing the joint probability $P(A \cap B) = 0$ and reducing the union rule to simple addition: $P(A \cup B) = P(A) + P(B)$ `(Slide 29)`. |
| **Normal Distribution** | A continuous symmetric bell-shaped probability distribution parameterized by mean ($\mu$) and variance ($\sigma^2$), modeling natural clustering around a central tendency `(Slides 34–35)`. |
| **Poisson Distribution** | A discrete probability distribution parameterized by mean rate ($\lambda$), modeling the count of independent events occurring within a fixed temporal or spatial interval `(Slides 36–37)`. |
| **Continuous Uniform Distribution** | A continuous probability distribution parameterized by boundaries $a$ and $b$ where every sub-interval of equal length within $[a, b]$ has an identical probability of occurrence `(Slides 38–39)`. |
| **Binomial Distribution** | A discrete probability distribution parameterized by trial count $n$ and success probability $p$, quantifying the exact number of successes across $n$ independent binary experiments `(Slides 40–41)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Stochastic Process / Real-World Phenomenon"] --> B["Define Random Variable X"]
    B --> C{"Sample Space Type?"}
    
    C -->|"Countable & Finite"| D["Discrete Probability Space"]
    C -->|"Infinite / Uncountable"| E["Continuous Probability Space"]
    
    D --> F["Discrete Distributions"]
    F --> F1["Binomial Distribution: n trials, p success probability"]
    F --> F2["Poisson Distribution: Rate parameter lambda"]
    
    E --> G["Continuous Distributions"]
    G --> G1["Normal Distribution: Mean mu, Variance sigma squared"]
    G --> G2["Uniform Distribution: Bounded interval a to b"]
    
    D --> H["Set Operations & Axioms"]
    H --> H1["General Union: P(A union B) = P(A) + P(B) - P(A intersect B)"]
    H --> H2["Mutually Exclusive: P(A intersect B) = 0"]
```

---

## 4. Quantitative & Statistical Formalism

### Probability Axioms & Set Union
$$\begin{aligned}
P(A \cup B) &= P(A) + P(B) - P(A \cap B) \\
P(A \cup B) &= P(A) + P(B) \quad \text{if } A \text{ and } B \text{ are mutually exclusive}
\end{aligned}$$

### Normal (Gaussian) Probability Density Function
$$f(x) = \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}$$
*Where:*
- $\mu = \text{mean parameter}$
- $\sigma^2 = \text{variance parameter}$ ($\sigma$ is standard deviation)

### Poisson Probability Mass Function
$$f(n) = \frac{\lambda^n e^{-\lambda}}{n!}$$
*Where:*
- $\lambda = \text{expected event rate (mean)}$
- $n = \text{number of occurrences}$

### Continuous Uniform Probability Density Function
$$f(c < x < d) = \begin{cases} \frac{d - c}{b - a} & \text{for } a \le x \le b \\ 0 & \text{for } x < a \text{ or } x > b \end{cases}$$
*Where:*
- $a, b = \text{lower and upper boundaries of the support interval}$

### Binomial Probability Mass Function
$$f(k) = \binom{n}{k} p^k (1-p)^{n-k}$$
*Where:*
- $n = \text{number of independent trials}$
- $p = \text{probability of success on each trial}$
- $k = \text{number of successful outcomes}$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Independence vs. Mutually Exclusive Events
> If event $A$ and event $B$ are independent, what is the mathematical implication for their joint probability $P(A \cap B)$, and how does this contrast with mutually exclusive events?
>
> > [!faq]- Click to reveal solution
> > **Answer:** If $A$ and $B$ are independent, the joint probability is defined as the product of their individual probabilities: $P(A \cap B) = P(A)P(B)$ (not zero, unless one of the probabilities is zero). In contrast, if $A$ and $B$ are mutually exclusive, they cannot occur simultaneously, meaning their intersection is empty and their joint probability is strictly zero: $P(A \cap B) = 0$, which simplifies their union to $P(A \cup B) = P(A) + P(B)$.

> [!question] Drill 2: Selecting the Appropriate Distribution
> A cognitive researcher is recording the number of times a participant presses a response keyboard button during a fixed 60-second trial window, where button presses occur independently at a steady average rate. Which theoretical probability distribution best models this count data, and what is its governing parameter?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The **Poisson Distribution** is the correct model `(Slide 36)`. It is specifically designed to describe the number of discrete events occurring in a fixed time or space interval assuming independence. Its governing parameter is $\lambda$ (lambda), representing the mean event rate `(Slide 37)`.

> [!question] Drill 3: Continuous Variable Boundaries
> A researcher measures the exact reaction time of participants. Reaction time is modeled as a continuous uniform distribution bounded between $a = 200$ milliseconds and $b = 800$ milliseconds. Using the continuous uniform probability density function, what is the probability density for a reaction time falling between $c = 300$ and $d = 500$ ms?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Using the continuous uniform formula $f(c < x < d) = \frac{d - c}{b - a}$ for values within $[a, b]$ `(Slide 39)`:
> > - $d - c = 500 - 300 = 200$
> > - $b - a = 800 - 200 = 600$
> > - $f(300 < x < 500) = \frac{200}{600} = \frac{1}{3} \approx 0.333$.