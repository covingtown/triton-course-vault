# COGS 14B — Lecture 06: Probability

> [!abstract] Executive Summary & Scope
> This lecture establishes the foundational principles of probability as they apply to cognitive science and statistics. It covers the mathematical formulation of probability, random selection mechanics, the equivalence of probability and proportion, and the calculation of probabilities using discrete counts, card decks, and distributional areas. Special emphasis is placed on formal notation, the bounds of probability values ($0 \le p(A) \le 1$), the strict prohibition of percentage notation in homework computations, and the transition from discrete frequency sums to continuous distributional representations.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Probability & Random Selection
- **Definition of Probability**: The probability of a specific event $A$, denoted as $p(A)$, is calculated as the ratio of the number of outcomes corresponding to event $A$ to the total number of possible outcomes `(Slides 2–3)`:
  $$p(A) = \frac{\text{Number of A outcomes}}{\text{Number of possible outcomes}}$$
- **Random Selection**: Defined as a sampling process where each individual or element in the target population has an equal, non-zero chance of being selected `(Slide 4)`.
- **Numerical Boundaries**: Probability values are strictly bounded between $0$ and $1$, inclusive ($0 \le p(A) \le 1$) `(Slide 12)`.
  - A probability of $0$ indicates an impossible event.
  - A probability of $1$ indicates a certain event.
- **Notation Rule**: Probabilities must be expressed as proportions or decimals (e.g., $0.20$), not as percentages. The slide deck explicitly mandates: *"Percent is NOT the same as a Probability. Never use percent on homework"* `(Slide 12)`.
- **Proportional Equivalence**: Probability is fundamentally the same mathematical concept as proportion `(Slide 17)`. Furthermore, probability can be conceptualized geometrically as an area ratio `(Slide 18)`:
  $$p(A) = \frac{\text{Area of A outcomes}}{\text{Total Area of Distribution}}$$

### Applied Probability Examples: Urns, Cards, and Distributions
- **Urn and Marble Problems**: Given an aggregate population of $50$ total marbles comprising $40$ white marbles and $10$ blue marbles, the probability of randomly selecting a blue marble is `(Slides 2, 5–6)`:
  $$p(\text{Blue Marble}) = \frac{10}{50} = 0.20 = 20\% \text{ (Conceptual percentage, use $0.20$ formally)}$$
- **Standard Card Deck Problems** (`(Slides 8, 10, 13–16, 19)`):
  - Standard deck contains $52$ total cards across $4$ suits (Spades, Hearts, Diamonds, Clubs), with $13$ cards per suit.
  - **Probability of a specific card**: $p(\text{Ace of Spades}) = \frac{1}{52}$ `(Slide 8)`.
  - **Probability of a suit**: $p(\text{Any Spade}) = \frac{13}{52} = \frac{1}{4}$ `(Slide 10)`.
  - **Probability of inequality thresholds**: $p(\text{Card} > 5)$ requires summing all valid card outcomes greater than $5$ across the deck. With $9$ valid ranks per suit ($6, 7, 8, 9, 10, \text{Jack}, \text{Queen}, \text{King}, \text{Ace}$) across $4$ suits, there are $9 \times 4 = 36$ qualifying cards `(Slides 13–16)`:
    $$p(\text{Card} > 5) = \frac{36}{52} = 0.692$$
  - **Probability of bounded ranges**: $p(2 < \text{Card} < 5)$ includes cards strictly between $2$ and $5$ (i.e., ranks $3$ and $4$). Across $4$ suits, this yields $2 \times 4 = 8$ cards `(Slide 19)`:
    $$p(2 < \text{Card} < 5) = \frac{8}{52} = 0.154$$
- **Frequency Distribution Summation**: For grouped frequency data where scores exceed arbitrary thresholds, $p(X > 60)$ is calculated by summing the frequencies of all outcomes greater than $60$ and dividing by the total sample size $N$ `(Slides 20–21)`:
  $$p(X > 60) = \frac{5 + 11 + 7 + 2}{35} = \frac{25}{35} = 0.714$$
- **Large-Sample & Distributional Estimation**: For large datasets (e.g., $N = 100,000$), calculating $p(X > 110)$ involves summing the tail frequencies exceeding $110$ divided by the total population $N$ `(Slides 22–26)`:
  $$p(X > 110) = \frac{25,291}{100,000} = 0.253$$
  This empirical approximation paves the way for continuous probability density functions and **The Normal Distribution** `(Slide 26)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Probability ($p(A)$)** | The quantitative likelihood of an event $A$ occurring, calculated as the ratio of the number of outcomes classified as event $A$ divided by the total number of possible outcomes in the sample space. |
| **Random Selection** | A sampling technique where every individual member of a defined population has an equal, independent probability of being chosen for the sample. |
| **Probability Bounds** | The mathematical constraint that all probability values must lie between $0$ (impossibility) and $1$ (certainty), formally expressed as $0 \le p(A) \le 1$. |
| **Proportion** | A part-to-whole relationship that is mathematically identical to probability, representing the relative frequency of a specific subset within a total population. |
| **Area Probability** | A geometric extension of probability where $p(A)$ is computed as the proportional area of target outcomes divided by the total area under a distribution curve. |
| **Standard Deck ($N=52$)** | A standard empirical gaming set comprising $52$ unique cards divided equally into $4$ suits ($13$ cards per suit), frequently used to demonstrate discrete probability calculations. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Total Sample Space / Population"] --> B["Random Selection Protocol"]
    B --> C["Define Target Event A"]
    C --> D{"Measurement Domain"}
    D -->|"Discrete Counts"| E["p(A) = Number of A Outcomes / Total Possible Outcomes"]
    D -->|"Area / Continuous"| F["p(A) = Area of A Outcomes / Total Area of Distribution"]
    E --> G["Verify Bounds: 0 <= p(A) <= 1"]
    F --> G
    G --> H["Express as Decimal / Proportion (NEVER Percent)"]
```

---

## 4. Quantitative & Statistical Formalism

- **Basic Probability Rule**:
  $$p(A) = \frac{\text{Number of A outcomes}}{\text{Number of possible outcomes}}$$

- **Geometric / Area Probability Rule**:
  $$p(A) = \frac{\text{Area of A outcomes}}{\text{Total Area of Distribution}}$$

- **Probability Boundary Constraints**:
  $$0 \le p(A) \le 1$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Probability Bounds and Notation
> A student calculates the probability of a cognitive priming effect as $1.25$ and writes their final homework answer as $25\%$. Based on lecture rules, what errors has the student committed?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The student committed two critical errors:
> > 1. **Violation of Probability Bounds:** A probability $p(A)$ can never exceed $1.0$ (or be less than $0$). The value $1.25$ is mathematically impossible for a probability.
> > 2. **Violation of Formatting Rules:** The lecture explicitly states that percentages must never be used on homework (`"Never use percent on homework"`). Probabilities must be expressed as decimals or proportions (e.g., $0.25$).

> [!question] Drill 2: Card Deck Probability Calculation
> What is the exact probability of randomly drawing a card greater than $5$ from a standard $52$-card deck? Show your fractional and decimal steps.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Identify valid card ranks greater than $5$: $6, 7, 8, 9, 10, \text{Jack}, \text{Queen}, \text{King}, \text{Ace}$ ($9$ ranks per suit).
> > 2. Multiply by the number of suits ($4$ suits): $9 \times 4 = 36$ qualifying outcomes.
> > 3. Divide by the total number of possible outcomes ($52$ cards):
> >    $$p(\text{Card} > 5) = \frac{36}{52} = 0.692$$

> [!question] Drill 3: Frequency Distribution Probability
> Given a frequency distribution where the total number of observations is $N = 35$, and the frequencies for scores greater than $60$ are $5, 11, 7,$ and $2$, what is $p(X > 60)$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Sum the frequencies of the target outcomes: $5 + 11 + 7 + 2 = 25$.
> > 2. Divide by the total number of possible outcomes ($N = 35$):
> >    $$p(X > 60) = \frac{25}{35} = 0.714$$