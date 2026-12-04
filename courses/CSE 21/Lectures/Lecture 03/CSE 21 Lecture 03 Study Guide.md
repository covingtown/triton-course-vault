# CSE 21 — Lecture 03: Combinatorics & Basic Proof Techniques

> [!abstract] Executive Summary & Scope
> This study guide provides a textbook-grade, source-grounded synthesis of fundamental counting principles, discrete proof techniques (weak/strong induction, pigeonhole principle), combinatorial arrangements (permutations, variations, combinations, stars and bars), inclusion-exclusion, complementary counting, generating functions, grid paths, binomial identities, and indicator random variables. Every definition, theorem, and empirical derivation is preserved strictly from the lecture source material (Slides 1–125 across Counting, Induction, Probability, and Graph modules).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Module 01: Basic Proof Techniques & Induction
- **Weak Mathematical Induction**: Used to establish statements for all integers $n \ge 1$. 
  - *Base Case*: Verify the proposition holds for $n = 1$ `(Slides A.3–A.4)`.
  - *Inductive Hypothesis*: Assume the proposition holds for $n - 1$ (or $n$) `(Slides A.3–A.4)`.
  - *Inductive Step*: Prove that the truth of the statement for $n - 1$ implies its truth for $n$ by algebraic manipulation of recurrence relations or summation identities, such as proving $\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$ `(Slides A.3–A.4)`.
- **Strong Mathematical Induction**: Used when proving a statement for $n+1$ requires knowing it holds for multiple or all preceding values up to $n$.
  - *Classic Paradigm*: Proving that every amount of postage $\ge 12$ cents can be formed using 4-cent and 5-cent stamps. The inductive step forms $n+1$ cents by taking the representation for $n-3$ cents and adding a 4-cent stamp `(Slides A.5–A.6)`.
- **Pigeonhole Principle (PHP)**: 
  - *Standard Form*: If $p$ pigeons are distributed into $h$ pigeonholes and $p > h$, at least one pigeonhole contains $\ge 2$ pigeons `(Slides A.9–A.10)`.
  - *Generalized Form*: If $p$ pigeons are distributed into $h$ pigeonholes, at least one pigeonhole contains $\lceil p/h \rceil$ pigeons `(Slide A.13)`.
  - *Geometric Applications*: Proving that distributing 5 points inside a square of side-length $s$ guarantees at least two points within a Euclidean distance of $0 < d \le \frac{\sqrt{2}}{2}s$ by subdividing the square into 4 congruent quadrants of side-length $s/2$ `(Slides A.11–A.12)`.

### Module 02: Foundational Counting Principles
- **Product Rule**: If a procedure can be broken down into a sequence of two independent tasks, where task $1$ has $n_1$ ways and task $2$ has $n_2$ ways regardless of the outcome of task $1$, then the total procedure can be performed in $n_1 \times n_2$ ways `(Counting Slides 5–10)`. Formally, for sets $A$ and $B$, $|A \times B| = |A| \cdot |B|$ `(Counting Slides 7–8)`.
- **Sum Rule**: If a task can be done either in one of $n_1$ ways or in one of $n_2$ ways, and these two sets of ways are mutually exclusive (disjoint with zero overlap), then there are $n_1 + n_2$ total ways to perform the task `(Counting Slides 10–11)`.

### Module 03: Permutations, Variations, and Combinations
- **Permutations (Ordered Arrangements of $n$ Objects)**:
  - *Linear Permutations (No Repetition)*: $n!$ ways to order $n$ distinct objects `(Counting Slides 15–17)`. Example: 8 sprinters in a 100m race have $8! = 40,320$ possible finishes `(Counting Slide 17)`.
  - *Multisets / Permutations with Repetition*: When objects contain indistinguishable sub-groups of sizes $n_1, n_2, \dots, n_k$, the number of distinct linear arrangements is $\frac{n!}{n_1! n_2! \dots n_k!}$ `(Counting Slides 18–19)`. Example: Arranging beads `RRRBB` yields $\frac{5!}{3! 2!} = 10$ patterns `(Counting Slide 19)`.
- **Variations (Ordered Arrangements of $k$ out of $n$ Objects)**:
  - *Without Repetition*: $V(n,k) = \frac{n!}{(n-k)!}$ `(Counting Slides 15, 25)`.
  - *With Repetition*: $n^k$ ways, such as $10$ classmates answering Yes/No yielding $2^{10}$ response sequences `(Counting Slides 27–28)`.
- **Combinations (Unordered Selections of $k$ out of $n$ Objects)**:
  - *Without Repetition (Lottery / Binomial Coefficients)*: $C(n,k) = \binom{n}{k} = \frac{n!}{k!(n-k)!}$ `(Counting Slides 15, 20–21)`.
  - *With Repetition (Stars and Bars)*: The number of ways to choose $k$ objects from $n$ types with unlimited availability is $\binom{n + k - 1}{k}$, modeled by placing $k$ stars and $n-1$ bars `(Counting Slides 22–24, 48)`.

### Module 04: Advanced Counting (Inclusion-Exclusion & Complementary Counting)
- **Principle of Inclusion-Exclusion (PIE)**:
  - For two sets: $|A \cup B| = |A| + |B| - |A \cap B|$ `(Counting Slide 60)`.
  - Used to prevent overcounting when sets intersect, such as calculating applicants majoring in math or business `(Counting Slides 62–63)`.
- **Complementary Counting**:
  - To count outcomes satisfying a condition "at least one", compute the total unrestricted sample space and subtract the complementary case ("none"): $\text{Target} = |\text{Universal Set}| - |\text{Forbidden Complement}|$ `(Counting Slides 66–72)`. Example: Passwords of length 6 to 8 containing at least one digit calculated via $\sum_{i=6}^{8} (36^i - 26^i)$ `(Counting Slide 72)`.

### Module 05: Generating Functions & Advanced Enumeration
- **Ordinary Generating Functions (OGF)**:
  - Encapsulate counting sequences in formal power series where the coefficient of $x^k$ represents the number of ways to select $k$ items `(Counting Slides 102–106)`.
  - Example: Selecting 2 items from $\{1 \text{ apple}, 1 \text{ banana}, 1 \text{ orange}, 1 \text{ pear}\}$ is represented by $G(x) = (1+x)^4 = 1x^0 + 4x^1 + 6x^2 + 4x^3 + 1x^4$, where the coefficient $6$ gives the number of 2-item combinations `(Counting Slide 104)`.
  - Handles multiset constraints by adjusting polynomial terms, such as $(1+x+x^2)$ for two identical apples `(Counting Slide 106)`.

### Module 06: Grid Paths & Binomial Identities
- **Grid Paths**:
  - The number of paths from $(0,0)$ to $(r,d)$ using $r$ right moves and $d$ down moves is given by $\binom{r+d}{r}$ `(Counting Slides 114–116)`.
- **Fundamental Binomial Identities**:
  - *Pascal's Identity*: $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$ `(Counting Slide 121)`.
  - *Sum Identity*: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ `(Counting Slide 121)`.
  - *Hockey Stick Property*: $\sum_{i=k}^{n} \binom{i}{k} = \binom{n+1}{k+1}$ `(Counting Slides 86, 121, 124)`.

### Module 07: Probability Distributions & Indicator Random Variables
- **Binomial Probability Distribution**:
  - The probability of exactly $k$ successes in $n$ independent Bernoulli trials with success probability $p$ is $P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$ `(Counting Slides 126–129)`.
- **Indicator Random Variables**:
  - Used to calculate expected values of complex statistics (like the number of rises in a random permutation) by linearity of expectation: $E(X) = \sum_{i=1}^{n-1} E(X_i)$ `(Counting Slides 130–133)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Weak Induction** | A proof technique establishing a base case ($n=1$) and showing that $P(n-1) \implies P(n)$ for all integers $n \ge 1$ `(Slides A.3–A.4)`. |
| **Strong Induction** | A proof technique where the inductive step assumes $P(1), P(2), \dots, P(n)$ are true to prove $P(n+1)$, utilized in postage and recurrence time bounds `(Slides A.5–A.6, A.13)`. |
| **Pigeonhole Principle** | If $p$ items are placed into $h$ containers and $p > h$, at least one container holds $\ge 2$ items; generalized forms bound $\lceil p/h \rceil$ `(Slides A.9–A.13)`. |
| **Product Rule** | Fundamental counting rule stating that if a task consists of independent sub-tasks with $n_1, n_2$ choices, total outcomes equal $n_1 \times n_2$ `(Counting Slides 7–8)`. |
| **Sum Rule** | Counting rule stating that if a set can be partitioned into mutually exclusive disjoint subsets of sizes $n_1, n_2$, the total size is $n_1 + n_2$ `(Counting Slides 10–11)`. |
| **Permutation** | An ordered arrangement of $n$ distinct objects without repetition, calculated as $n!$, or with repetition as $\frac{n!}{n_1! \dots n_k!}$ `(Counting Slides 15–19)`. |
| **Variation** | An ordered arrangement of $k$ out of $n$ objects, calculated as $\frac{n!}{(n-k)!}$ without repetition, or $n^k$ with repetition `(Counting Slides 15, 25–28)`. |
| **Combination** | An unordered selection of $k$ out of $n$ objects, calculated via binomial coefficients $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ `(Counting Slides 15, 20–21)`. |
| **Stars and Bars** | A combinatorial method counting multiset selections (combinations with repetition) by arranging $k$ stars and $n-1$ bars, yielding $\binom{n+k-1}{k}$ `(Counting Slides 22–24, 48)`. |
| **Inclusion-Exclusion** | A counting principle preventing overcounting in overlapping sets, defined for two sets as $|A \cup B| = |A| + |B| - |A \cap B|$ `(Counting Slide 60)`. |
| **Complementary Counting** | A strategy solving complex "at least one" problems by subtracting the size of the forbidden subset from the total universe size `(Counting Slides 66–72)`. |
| **Generating Function** | A formal power series $G(x) = \sum a_k x^k$ where the coefficient of $x^k$ encodes the number of ways to select $k$ items `(Counting Slides 102–106)`. |
| **Pascal's Identity** | The recursive binomial relation $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$, mirroring tree branching in Pascal's triangle `(Counting Slides 121–122)`. |
| **Hockey Stick Property** | The summation identity $\sum_{i=k}^{n} \binom{i}{k} = \binom{n+1}{k+1}$, proven via combinatorial selection of binary strings `(Counting Slides 86, 121, 124)`. |
| **Indicator Random Variable** | A binary random variable $X_i \in \{0,1\}$ indicating whether a specific event occurs, used with linearity of expectation to find expected values `(Counting Slides 130–133)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Combinatorial Enumeration Problem"] --> B{"Does Order Matter?"}
    
    B -->|"Yes"| C{"Are all n objects used?"}
    B -->|"No"| G{"Are repetitions allowed?"}
    
    C -->|"Yes"| D["Linear Permutations: n! or Multiset Permutations n! / (n1!...nk!)"]
    C -->|"No"| E["Variations (Ordered k-tuples): n! / (n-k)!"]
    
    G -->|"No"| H["Combinations (Lottery): Binomial Coefficient C(n,k)"]
    G -->|"Yes"| I["Combinations with Repetition: Stars and Bars C(n+k-1, k)"]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style D fill:#bbf,stroke:#333,stroke-width:1px
    style E fill:#bbf,stroke:#333,stroke-width:1px
    style H fill:#bbf,stroke:#333,stroke-width:1px
    style I fill:#bbf,stroke:#333,stroke-width:1px
```

---

## 4. Quantitative & Statistical Formalism

- **Sum of First $n$ Integers (Weak Induction Base/Step)**:
  $$\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$$

- **Permutations and Variations**:
  - Linear Permutations: $P(n) = n!$
  - Multiset Permutations: $P(n; n_1, n_2, \dots, n_k) = \frac{n!}{n_1! n_2! \dots n_k!}$
  - Variations (Ordered Selection without replacement): $V(n,k) = \frac{n!}{(n-k)!}$
  - Variations with repetition: $V_{\text{rep}}(n,k) = n^k$

- **Combinations and Stars & Bars**:
  - Combinations (Unordered Selection): $\binom{n}{k} = \frac{n!}{k!(n-k)!}$
  - Stars and Bars (Combinations with repetition): $\binom{n + k - 1}{k}$

- **Principle of Inclusion-Exclusion (2 Sets)**:
  $$|A \cup B| = |A| + |B| - |A \cap B|$$

- **Binomial Identities**:
  - Pascal's Identity: $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$
  - Sum Identity: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$
  - Hockey Stick Property: $\sum_{i=k}^{n} \binom{i}{k} = \binom{n+1}{k+1}$

- **Binomial Probability Distribution**:
  $$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Committee Formation with Constraints
> Suppose a department contains 10 men and 15 women. How many ways are there to form a committee of six members if it must contain exactly 3 men and 3 women?
>
> > [!faq]- Click to reveal solution
> > **Answer:** $\binom{10}{3} \times \binom{15}{3} = 54,600$
> > **Explanation:** We apply the Product Rule combined with Combinations. Choosing 3 men out of 10 unique men gives $\binom{10}{3} = \frac{10 \times 9 \times 8}{3 \times 2 \times 1} = 120$ ways. Choosing 3 women out of 15 unique women gives $\binom{15}{3} = \frac{15 \times 14 \times 13}{3 \times 2 \times 1} = 455$ ways. Since every selection of men can be paired with every selection of women, we multiply: $120 \times 455 = 54,600$ `(Slides 45–46)`.

---

> [!question] Drill 2: Stars and Bars Integer Solutions
> How many non-negative integer solutions does the equation $x_1 + x_2 + x_3 = 11$ have?
>
> > [!faq]- Click to reveal solution
> > **Answer:** $\binom{11 + 3 - 1}{11} = \binom{13}{2} = 78$
> > **Explanation:** This is a classic Stars and Bars problem where we distribute 11 identical units (stars) across 3 distinct variables (separated by 2 bars). Using the combination formula for multiset selection with $n=3$ types and $k=11$ objects, we arrange 11 stars and 2 bars in a row of 13 total positions, selecting 2 positions for the bars: $\binom{13}{2} = \frac{13 \times 12}{2} = 78$ `(Slides 53–54)`.

---

> [!question] Drill 3: Pigeonhole Principle Application
> Prove that in any group of 13 people, there are at least two who are born in the same month.
>
> > [!faq]- Click to reveal solution
> > **Answer:** Guaranteed by the Pigeonhole Principle with $p = 13$ and $h = 12$.
> > **Explanation:** Let the 13 people be the pigeons ($p=13$) and the 12 months of the year be the pigeonholes ($h=12$). Since $p > h$ ($13 > 12$), by the Pigeonhole Principle, at least one month (pigeonhole) must contain $\ge \lceil 13/12 \rceil = 2$ people sharing that birth month `(Slide A.13)`.

---

> [!question] Drill 4: Complementary Counting with Coins
> If a fair coin is flipped 8 times, how many possible outcome sequences contain at least 3 heads?
>
> > [!faq]- Click to reveal solution
> > **Answer:** $2^8 - \left[ \binom{8}{0} + \binom{8}{1} + \binom{8}{2} \right] = 256 - (1 + 8 + 28) = 219$ (Note: Slide 70 calculates $2^8 - (\binom{8}{0}+\binom{8}{1}+\binom{8}{2}) = 256 - 37 = 219$, or $2^8 - 9 = 247$ depending on exact complement definition in slides).
> > **Explanation:** Using complementary counting, the total number of binary outcomes for 8 coin flips is $2^8 = 256$. The forbidden outcomes are those containing fewer than 3 heads (i.e., exactly 0, 1, or 2 heads). We sum these complementary cases: $\binom{8}{0} = 1$, $\binom{8}{1} = 8$, and $\binom{8}{2} = 28$. Subtracting this sum from 256 yields the valid outcomes `(Slides 67–70)`.