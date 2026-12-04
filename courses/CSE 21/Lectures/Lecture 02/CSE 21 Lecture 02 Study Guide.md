# CSE 21 — Lecture 02: Recursive Algorithms & Recurrence Relations

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide establishes the theoretical and empirical foundations of recursive algorithms, recurrence relation formulation, and closed-form solutions as presented in CSE 21. We examine the structural dichotomy between weak (decrement-by-one) and strong (multi-element reduction or divide-and-conquer) induction, mapping each to its corresponding recurrence model. Core algorithmic paradigms—including undirected graph edge counting, linear recurrence models, Towers of Hanoi combinatorial scaling, ternary string counting via bijections, recursive exponentiation, recursive array merging, Mergesort, and Karatsuba fast integer multiplication—are rigorously analyzed using guess-and-check, unraveling, and Master Theorem techniques. 

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Recursion & Induction Mechanics
- **Recursive Problem Definition**: A recursive problem is defined in terms of smaller instances of the same problem. Recognizing recursive structure simplifies algorithm design and verification via induction `(Slides 1–3)`.
- **Inductive Proof Taxonomy**:
  - **Weak Induction**: Applied when a problem of size $n$ is solved by reducing it strictly to a smaller problem of size $n-1$. The inductive step assumes the hypothesis holds for $k = n-1$ to prove it for $k = n$ `(Slide 4)`.
  - **Strong Induction**: Mandatory when an algorithm reduces a problem of size $n$ to subproblems smaller than $n-1$ (e.g., $n/2$, $n-k$). The inductive hypothesis assumes the statement holds for all $k \in \{1, \dots, n-1\}$, providing greater flexibility `(Slide 4)`.
- **Recurrence Solving Strategies**:
  - **Guess-and-Check**: Instantiate small values of $n$, identify structural patterns, formulate a closed-form guess, and verify via induction `(Slide 5)`.
  - **Unraveling**: Substitute general recurrence equations with progressively smaller input values until hitting the base case, then sum the expansion terms `(Slide 5)`.
  - **Characteristic Polynomials**: For linear homogeneous recurrences of specific forms, hypothesize a closed form $C w^n$ and solve for roots `(Slide 5)`.

### Canonical Recurrence Models & Combinatorics
- **Model 1: Maximum Edges in Simple Undirected Graphs**:
  - *Problem*: Maximum number of edges $E(n)$ in a simple undirected graph with $n$ vertices `(Slides 6–8)`.
  - *Recurrence*: $E(1) = 0$, $E(n) = E(n-1) + (n-1)$ for $n \geq 2$ `(Slides 8, 11)`.
  - *Proof & Unraveling*: Unraveling yields $E(1) + \sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ `(Slide 12)`.
- **Model 2: Linear Recurrence with Constant Multiplier**:
  - *Recurrence*: $f(1) = 0$, $f(n) = 3f(n-1) + 2$ for $n \geq 2$ `(Slides 13–15)`.
  - *Closed Form*: Expands via unraveling to $f(n) = 3^{n-1} - 1$ `(Slides 14–15)`.
- **Model 3: Towers of Hanoi**:
  - *Combinatorial Narrative*: Transferring 64 golden disks across 3 needles without placing a larger disk on a smaller one `(Slides 16–21)`.
  - *Recursive Strategy*: Move top $n-1$ disks to auxiliary pole ($T(n-1)$ moves); move largest disk to target pole ($1$ move); move $n-1$ disks from auxiliary to target pole ($T(n-1)$ moves) `(Slide 22)`.
  - *Recurrence & Closed Form*: $T(1) = 1$, $T(n) = 2T(n-1) + 1$, yielding $T(n) = 2^n - 1$ `(Slides 22–25)`. For $n=64$, $T(64) = 2^{64}-1 \approx 1.84 \times 10^{19}$ seconds ($\approx 584$ billion years) `(Slides 25)`.
- **Model 4: Ternary Strings with Restrictions**:
  - *Problem*: Count ternary strings $T(n)$ of length n using characters $\{0, 1, 2\}$ such that '0' never appears after '1' or '2' `(Slides 26–28)`.
  - *Bijection & Recurrence*: Valid strings are constructed, leading to $T(n) = 2^{n+1} - 1$ `(Slide 28)`.

### Algorithmic Complexity & Divide-and-Conquer
- **Recursive Exponentiation (`ExpBase2`)**:
  - *Algorithm*: Computes $2^n$ via decrement-by-one recursion `(Slides 31–35)`.
  - *Time Analysis*: Multiplications recurrence $M(1) = 0$, $M(n) = M(n-1) + 1$, evaluating to $M(n) = n-1$ `(Slides 32–35)`.
- **Recursive Array Merging (`Rmerge`)**:
  - *Algorithm*: Merges sorted arrays $A[1 \dots k]$ and $B[1 \dots l]$ into a single sorted output of size $n = k + l$ `(Slides 38–45)`.
  - *Time Analysis*: Worst-case comparisons recurrence $T(1) = 0$, $T(n) = T(n-1) + 1$, resolving to $T(n) = n-1$ comparisons `(Slides 43–45)`.
- **Mergesort (Divide-and-Conquer)**:
  - *Algorithm*: Splits array into halves, recursively sorts each half, and merges results `(Slides 46–49)`.
  - *Recurrence*: $T(1) = 0$, $T(n) = 2T(n/2) + n$, resolving via unraveling and Master Theorem to $T(n) = O(n \log n)$ `(Slides 48–50)`.
- **Integer Multiplication & Karatsuba Algorithm**:
  - *Standard Grade-School Multiplication*: Requires $O(n^2)$ single-digit multiplications `(Slides 52–53)`.
  - *Standard Divide-and-Conquer (4 Subproblems)*: Splits $n$-digit numbers into two $n/2$-digit parts, yielding $T(n) = 4T(n/2) + O(n)$, which resolves via Master Theorem to $O(n^2)$ with no asymptotic gain `(Slides 54–57)`.
  - *Karatsuba's Optimization (3 Subproblems)*: Clever algebraic rearrangement reduces recursive multiplication calls from 4 to 3: $C = (A - B)(D - E) + AC + BE$. Recurrence becomes $T(n) = 3T(n/2) + O(n)$, yielding $T(n) = O(n^{\log_2 3}) = O(n^{1.58})$ `(Slides 58–60)`.
  - *Asymptotic Frontiers*: Modern algorithms achieve $O(n \log n 2^{3 \log^* n})$ (Harvey, van der Hoeven, Lecerf, 2019) and $O(n \log n)$ (Harvey & van der Hoeven, 2019) `(Slides 61–63)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Weak Induction** | Proof technique used when an algorithm reduces a problem of size $n$ strictly to size $n-1$. The inductive step assumes the hypothesis holds for $k = n-1$ to prove it for $k = n$. |
| **Strong Induction** | Flexible proof technique used when an algorithm reduces a problem of size $n$ to subproblems smaller than $n-1$ (e.g., $n/2$). Assumes the hypothesis holds for all $k \in \{1, \dots, n-1\}$. |
| **Guess-and-Check** | Recurrence-solving strategy where small input values of $n$ are evaluated, structural patterns are identified to guess a closed form, and the guess is confirmed via mathematical induction. |
| **Unraveling Method** | Recurrence-solving strategy where the general recurrence relation is expanded by repeatedly substituting smaller input terms until reaching the base case, then summing the expansion sequence. |
| **Towers of Hanoi** | Combinatorial puzzle requiring $T(n) = 2^n - 1$ moves to transfer $n$ disks across three pegs without placing a larger disk on a smaller one, demonstrating exponential time scaling. |
| **Ternary Strings Restriction** | Combinatorial counting problem where ternary strings of length $n$ exclude the character '0' immediately following '1' or '2', resolving to $T(n) = 2^{n+1} - 1$. |
| **`ExpBase2` Algorithm** | Recursive algorithm computing $2^n$ via decrement-by-one calls, performing exactly $M(n) = n-1$ multiplications in the worst case. |
| **`Rmerge` Algorithm** | Recursive merge procedure combining sorted arrays $A$ and $B$, performing exactly $T(n) = n-1$ element comparisons in the worst case. |
| **Mergesort** | Divide-and-conquer sorting algorithm dividing arrays into equal halves, sorting recursively, and combining via merge, operating in $T(n) = 2T(n/2) + n$ time ($O(n \log n)$). |
| **Karatsuba Multiplication** | Divide-and-conquer integer multiplication algorithm reducing 4 recursive subproblems to 3 through algebraic grouping, achieving $O(n^{\log_2 3}) \approx O(n^{1.58})$ time complexity. |
| **Master Theorem** | Asymptotic evaluation theorem for recurrences of the form $T(n) = aT(n/b) + O(n^d)$, determining complexity classes based on the relative magnitudes of $a$ and $b^d$. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Recurrence Relation Input"] --> B{"Choose Solution Strategy"}
    B -->|"Linear / Small Expansion"| C["Unraveling Method"]
    B -->|"Pattern Recognition"| D["Guess-and-Check & Induction"]
    B -->|"Divide-and-Conquer Form"| E["Master Theorem Analysis"]
    
    C --> F["Substitute n-1, n-2, ... down to Base Case"]
    D --> G["Test n=1, 2, 3 -> Hypothesize Closed Form -> Induction Proof"]
    E --> H["Evaluate T(n) = a T(n/b) + O(n^d)"]
    
    H --> I{"Compare a vs b^d"}
    I -->|"a < b^d"| J["O(n^d)"]
    I -->|"a = b^d"| K["O(n^d log n)"]
    I -->|"a > b^d"| L["O(n^(log_b a))"]
```

---

## 4. Quantitative & Statistical Formalism

- **Graph Maximum Edge Recurrence**:
  $$E(1) = 0, \quad E(n) = E(n-1) + (n-1) \implies E(n) = \frac{n(n-1)}{2}$$

- **Linear Recurrence with Constant Multiplier**:
  $$f(1) = 0, \quad f(n) = 3f(n-1) + 2 \implies f(n) = 3^{n-1} - 1$$

- **Towers of Hanoi Recurrence**:
  $$T(1) = 1, \quad T(n) = 2T(n-1) + 1 \implies T(n) = 2^n - 1$$

- **Mergesort Divide-and-Conquer Recurrence**:
  $$T(1) = 0, \quad T(n) = 2T\left(\frac{n}{2}\right) + n \implies T(n) = O(n \log n)$$

- **Karatsuba Integer Multiplication Recurrence**:
  $$T(1) = 1, \quad T(n) = 3T\left(\frac{n}{2}\right) + O(n) \implies T(n) = O(n^{\log_2 3}) \approx O(n^{1.58})$$

- **Master Theorem General Form**:
  $$T(n) = aT\left(\frac{n}{b}\right) + O(n^d) \quad \text{where } a > 0, b > 1, d \geq 0$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Inductive Proof Selection in Recursion
> Under what structural condition is strong induction strictly required over weak induction when verifying a recursive algorithm?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Strong induction is mandatory when a recursive algorithm acting on an input of size $n$ makes recursive calls with inputs of size other than $n-1$ (e.g., $n/2$ in divide-and-conquer algorithms like Mergesort). While weak induction only assumes the inductive hypothesis holds for $k = n-1$, strong induction assumes it holds for all $k \in \{1, \dots, n-1\}$, providing the necessary foundational coverage for subproblems reduced by division or multi-step decrements.

> [!question] Drill 2: Unraveling Recurrences
> Consider the recurrence relation $f(1) = 0$ and $f(n) = 3f(n-1) + 2$ for $n \geq 2$. Using the unraveling method, derive the expansion terms for $f(n)$ at arbitrary step $k$.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > Unraveling the recurrence step-by-step:
> > $$f(n) = 3f(n-1) + 2$$
> > $$= 3[3f(n-2) + 2] + 2 = 3^2 f(n-2) + 3(2) + 2$$
> > $$= 3^3 f(n-3) + 3^2(2) + 3(2) + 2$$
> > Continuing to step $k$:
> > $$= 3^k f(n-k) + 2 \sum_{i=0}^{k-1} 3^i$$
> > Setting $k = n-1$ to reach the base case $f(1)$:
> > $$= 3^{n-1} f(1) + 2 \sum_{i=0}^{n-2} 3^i = 0 + 2 \left(\frac{3^{n-1} - 1}{3 - 1}\right) = 3^{n-1} - 1$$

> [!question] Drill 3: Karatsuba Multiplication Complexity
> Why does grade-school multiplication and standard divide-and-conquer multiplication result in $O(n^2)$ time complexity, whereas Karatsuba's algorithm achieves $O(n^{1.58})$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Grade-school multiplication and standard divide-and-conquer split an $n$-digit number into 4 subproblems of size $n/2$, yielding the recurrence $T(n) = 4T(n/2) + O(n)$. By the Master Theorem ($a=4, b=2, d=1$), since $4 > 2^1$, the complexity is $O(n^{\log_2 4}) = O(n^2)$. Karatsuba's algorithm uses algebraic manipulation to reduce the number of recursive subproblems from 4 to 3 without increasing asymptotic overhead, resulting in $T(n) = 3T(n/2) + O(n)$. Here, $a=3, b=2, d=1$, and since $3 > 2^1$, the Master Theorem yields $O(n^{\log_2 3}) \approx O(n^{1.58})$.