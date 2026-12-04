# CSE 21 — Lecture 01: Iterative Algorithms & Correctness

> [!abstract] Executive Summary & Scope
> This study guide establishes a rigorous, textbook-grade foundation in iterative algorithm design, asymptotic complexity analysis, formal correctness proofs via loop invariants, and algorithmic refinement. Grounded entirely in the assigned lecture corpus (Slides 1–87), this document covers the mechanics of fundamental sorting and searching algorithms (Minsort, Bubble Sort, Insertion Sort, Linear Search, Binary Search), advanced algorithmic transformations (Summing Triple, Two-Pointer Intersection), and asymptotic taxonomy ($\mathcal{O}, \Omega, \Theta, o, \omega$). Every concept is paired with formal definitions, empirical proofs, and exam-ready active recall drills.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Algorithmic Problem Solving & Specification (Slides 1–4)
- **Algorithmic Requirements:** An algorithm is a precise sequence of effective steps designed to solve a computational problem. To be valid, an algorithm must be **well-defined**, **terminate** on all valid inputs, and produce the **correct result** (Slides 1–4).
- **Four Pillars of Algorithmic Analysis:**
  1. **Problem Specification:** Precise definition of the input domain (e.g., $n$ integers) and output specification (e.g., minimum element, sorted order). A problem with a concrete input assigned is a *problem instance* (e.g., $n=8, A = [29, 25, 3, 49, 9, 37, 21, 43]$) (Slides 2–3).
  2. **Algorithm Description:** The step-by-step procedure or pseudocode execution flow (Slides 3–4).
  3. **Proof of Correctness:** Mathematical demonstration (via loop invariants and induction) establishing why the algorithm successfully solves the problem (Slide 3).
  4. **Time Analysis:** Evaluating computational resource consumption (running time) as a function of input size $n$ (Slide 3).
- **Sorting Problem Definition:** Given an array $A[1], A[2], \dots, A[n]$ containing elements with an underlying total order (typically integers), rearrange $A$ such that $A[1] < A[2] < \dots < A[n]$ (Slide 4).

### Iterative Sorting Algorithms: Mechanics & Correctness (Slides 5–18, 51–58)
- **Minsort (Selection Sort) Mechanics (Slides 5–8):** Iterates $k$ from $1$ to $n-1$. In each outer iteration, it selects the minimum element in the unsorted suffix $A[k \dots n]$ and swaps it with $A[k]$ (Slides 5–8).
  - **Loop Invariant:** After the $k^{\text{th}}$ iteration of the outer loop, the first $k$ positions $A[1 \dots k]$ contain the $k$ smallest array elements in sorted order (Slides 10–11).
  - **Induction Proof Structure:** 
    - *Base Case ($k=0$):* Before entering the loop, all elements are unsorted "big numbers" strictly greater than an empty set of sorted "small numbers" (Slides 13–14).
    - *Induction Hypothesis:* Assume the invariant holds after $k-1$ iterations (Slides 12, 15).
    - *Inductive Step:* Lines 2–7 identify the exact minimum of the remaining big numbers in $A[k \dots n]$. Lines 8–9 swap this minimum into position $k$. Because this element is smaller than all remaining big numbers and larger than all previous small numbers, the sorted prefix expands by 1 while preserving sorted order (Slides 16–17).
    - *Termination:* After $k=n-1$ iterations, $A[1 \dots n-1]$ contain the smallest $n-1$ elements sorted, leaving $A[n]$ as the maximum element. The array is fully sorted (Slide 18).
- **Bubble Sort Mechanics & Correctness (Slides 51–54):** Compares adjacent pairs $(A[j], A[j+1])$ for $j = 1$ to $n-k$, swapping them if $A[j] > A[j+1]$ so larger elements "bubble" to the right (Slides 51–52).
  - **Loop Invariant:** After the $k^{\text{th}}$ iteration of the outer loop, the last $k$ positions $A[n-k+1 \dots n]$ contain the $k$ largest array elements in sorted order (Slide 53).
  - **Termination:** After $n-1$ iterations, the last $n-1$ positions hold the largest elements in order, leaving $A[1]$ in place (Slide 54).
- **Insertion Sort Mechanics & Correctness (Slides 55–58):** Iterates $j$ from $2$ to $n$, taking element $m = A[j]$, scanning the sorted prefix $A[1 \dots j-1]$ to find insertion index $i$, shifting elements right, and inserting $m$ at $A[i]$ (Slides 56–58).
  - **Loop Invariant:** After the $(j-1)^{\text{th}}$ iteration, the prefix $A[1 \dots j]$ consists of the original input elements from $A[1 \dots j]$ arranged in sorted order (Slide 57).

### Asymptotic Analysis & Big O Family (Slides 19–44)
- **Worst-Case vs. Average-Case Complexity:** Worst-case analysis measures resource expenditure on the most demanding problem instance of size $n$, independent of hardware/compiler fluctuations (Slides 19–20, 26).
- **Asymptotic Families Formal Definitions (Slides 27–28):**
  - **Big $\mathcal{O}$ (Upper Bound):** $f(n) \in \mathcal{O}(g(n))$ if $\exists$ constants $C > 0, k \ge 1$ such that $|f(n)| \le C|g(n)|$ for all $n \ge k$ (Slide 27).
  - **Big $\Omega$ (Lower Bound):** $f(n) \in \Omega(g(n))$ if $g(n) \in \mathcal{O}(f(n))$ (Slide 28).
  - **Big $\Theta$ (Tight Bound):** $f(n) \in \Theta(g(n))$ if $f(n) \in \mathcal{O}(g(n))$ and $f(n) \in \Omega(g(n))$ (Slide 28).
  - **Little $o$ (Strict Upper Bound):** $f(n) \in o(g(n))$ if $\lim_{n \to \infty} \frac{f(n)}{g(n)} = 0$ (Slide 31).
  - **Little $\omega$ (Strict Lower Bound):** $f(n) \in \omega(g(n))$ if $\lim_{n \to \infty} \frac{f(n)}{g(n)} = \infty$ (Slide 29).
- **Computation Techniques for Big $\mathcal{O}$ (Slide 31):**
  1. **Witness Method:** Explicitly find constants $C$ and $k$.
  2. **Domination & Algebraic Rules:** Drop additive constants, multiplicative constants, and non-dominant polynomial terms. Polynomials are governed strictly by their leading term (Theorem 4, Slide 33).
  3. **Limit Method:** Evaluate $\lim_{n \to \infty} \frac{f(n)}{g(n)}$. A limit of $0$ implies $f \in o(g)$, a finite constant $c > 0$ implies $f \in \Theta(g)$, and $\infty$ implies $f \in \omega(g)$ (Slide 31).

### Searching Algorithms & Time Complexity (Slides 59–71)
- **Linear Search:** Scans an unsorted array sequentially. Worst-case and average-case require $\mathcal{O}(n)$ probes (target at end or absent), while best-case requires $\mathcal{O}(1)$ probes (target at index 1) (Slides 61–65).
- **Binary Search:** Operates on a sorted array by probing the midpoint $m = \lfloor (i+j)/2 \rfloor$ and halving the search space (Slides 67–68).
  - **Worst-Case Comparisons Derivation:** The search space shrinks from $n$ to $\le 1$ after $w$ probes where $n / 2^w \le 1 \implies 2^w \ge n \implies w = \lceil \log_2 n \rceil$ (Slide 70). Total worst-case comparisons = $\lceil \log_2 n + 1 \rceil \in \mathcal{O}(\log n)$ (Slides 70–71).

### Algorithmic Refinement & Case Studies (Slides 72–87)
- **Summing Triple Problem:** Given array $A[1 \dots n]$, determine if $\exists 1 \le i, j, k \le n$ such that $A[i] + A[j] = A[k]$ (Slide 74).
  - **Brute-Force:** Three nested loops yield $T(n) \in \mathcal{O}(n^3)$ (Slides 75–76).
  - **Sorted + Binary Search Refinement:** Sort $A$ using Bubblesort in $\mathcal{O}(n^2)$, then iterate over all pairs $(i, j)$ and use Binary Search to check if $A[i]+A[j]$ exists in $A$ in $\mathcal{O}(\log n)$ time. Total time: $\mathcal{O}(n^2 + n^2 \log n) = \mathcal{O}(n^2 \log n)$, which is asymptotically strictly faster than $\mathcal{O}(n^3)$ (Slides 82–83).
- **Two-Pointer Array Intersection Problem:** Given two sorted arrays $A[1 \dots n]$ and $B[1 \dots n]$, determine if they intersect ($A[i] = B[j]$) (Slides 85–87).
  - **Apparent vs. Tight Bound:** An outer loop over $j$ and inner while-loop over $i$ appears to be $\mathcal{O}(n^2)$. However, because both arrays are sorted, pointer $i$ only moves **forward** monotonically across the entire algorithm execution. Pointer $i$ is incremented at most $n$ times total across all iterations of $j$. Thus, the tight running time is $\Theta(n)$ linear time (Slides 86–87).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Problem Instance** | A specific algorithmic problem coupled with concrete inputs (e.g., $n=8, A = [29, 25, 3, 49, 9, 37, 21, 43]$), serving as the operational target for execution and analysis. |
| **Loop Invariant** | A formal mathematical property $P(k)$ proven by induction that remains true before and after each iteration $k$ of a loop, used to establish algorithm correctness upon termination. |
| **Asymptotic Upper Bound ($\mathcal{O}$)** | Formalized by $f(n) \in \mathcal{O}(g(n))$ when $\exists C > 0, k \ge 1$ such that $|f(n)| \le C|g(n)|$ for all $n \ge k$, bounding function growth from above. |
| **Asymptotic Lower Bound ($\Omega$)** | Formalized by $f(n) \in \Omega(g(n))$ when $g(n) \in \mathcal{O}(f(n))$, establishing that $f(n)$ grows at least as fast as $g(n)$ for large $n$. |
| **Asymptotic Tight Bound ($\Theta$)** | Formalized by $f(n) \in \Theta(g(n))$ when $f(n) \in \mathcal{O}(g(n))$ and $f(n) \in \Omega(g(n))$, indicating exact asymptotic growth rate matching. |
| **Minsort (Selection Sort)** | An iterative sorting algorithm that repeatedly scans the unsorted suffix $A[k \dots n]$ for the minimum element, swaps it into position $A[k]$, and achieves a tight time complexity of $\Theta(n^2)$. |
| **Bubble Sort** | An iterative sorting algorithm that compares adjacent array elements $(A[j], A[j+1])$ and swaps out-of-order pairs so larger elements bubble rightward, running in $\Theta(n^2)$ time. |
| **Insertion Sort** | An iterative sorting algorithm that inserts each element $A[j]$ into its correct sorted position within the preceding prefix $A[1 \dots j-1]$, achieving $\mathcal{O}(n)$ best-case and $\mathcal{O}(n^2)$ worst-case time. |
| **Binary Search** | A logarithmic search algorithm operating on a sorted array that probes the midpoint $m = \lfloor(i+j)/2\rfloor$ and halves the search space in each iteration, requiring $\lceil \log_2 n + 1 \rceil$ worst-case comparisons. |
| **Two-Pointer Intersection** | An algorithmic technique for two sorted arrays $A$ and $B$ that advances pointers conditionally without backtracking, reducing intersection detection from naive $\mathcal{O}(n^2)$ to tight $\Theta(n)$ time. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Algorithmic Problem Specification"] --> B{"Is Input Array Sorted?"}
    B -->|"No"| C["Apply Sorting Prerequisite"]
    B -->|"Yes"| D["Direct Search / Analysis Execution"]
    
    C --> C1["Minsort / Selection Sort O(n2)"]
    C --> C2["Bubble Sort O(n2)"]
    C --> C3["Insertion Sort O(n2 worst)"]
    
    D --> D1["Binary Search O(log n)"]
    D --> D2["Two-Pointer Array Intersection Theta(n)"]
    
    C3 --> E["Algorithmic Refinement Engine"]
    C1 --> E
    D1 --> E
    
    E --> F["Summing Triple Refinement: Sort O(n log n) + Binary Search O(n2 log n)"]
    F --> G["Optimal Asymptotic Solution Achieved"]
```

---

## 4. Quantitative & Statistical Formalism

- **Sum of First $n$ Natural Numbers:**
  $$\sum_{i=1}^{n} i = \frac{n(n+1)}{2} = \frac{n^2 + n}{2} \in \Theta(n^2)$$

- **Minsort Comparison Count (Nested Loop Summation):**
  $$\sum_{k=1}^{n-1} (n - k) = (n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2} \in \Theta(n^2)$$

- **Binary Search Worst-Case Comparison Bound:**
  $$\text{Comparisons} = \lceil \log_2 n + 1 \rceil \in \mathcal{O}(\log n)$$

- **Limit Method for Asymptotic Growth Rate:**
  $$L = \lim_{n \to \infty} \frac{f(n)}{g(n)}$$
  - If $L = 0 \implies f(n) \in o(g(n))$
  - If $L = c > 0$ (constant) $\implies f(n) \in \Theta(g(n))$
  - If $L = \infty \implies f(n) \in \omega(g(n))$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Big $\mathcal{O}$ Witness Derivation
> Prove that $f(n) = 3n^2 + 2n \in \mathcal{O}(n^2)$ by identifying explicit witness constants $C$ and $k$.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > To prove $3n^2 + 2n \in \mathcal{O}(n^2)$, we must find constants $C > 0$ and $k \ge 1$ such that $|3n^2 + 2n| \le C|n^2|$ for all $n \ge k$.
> > For all $n \ge 1$, we have $2n \le 2n^2$. Therefore:
> > $$3n^2 + 2n \le 3n^2 + 2n^2 = 5n^2$$
> > Thus, valid witness constants are **$C = 5$** and **$k = 1$** (or $C = 10, k = 2$).

---

> [!question] Drill 2: Minsort Correctness Loop Invariant
> State the precise loop invariant for Minsort (Selection Sort) and explain how the inductive step maintains it when processing element $A[k]$.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Loop Invariant:** After the $k^{\text{th}}$ iteration of the outer loop, the first $k$ positions $A[1 \dots k]$ contain the $k$ smallest array elements in sorted order.
> > - **Inductive Step Mechanics:** Assuming the invariant holds for $k-1$, the algorithm inspects the remaining unsorted big numbers in $A[k \dots n]$, finds the absolute minimum (let's call it $\min$ at position $\text{index}$), and swaps it into $A[k]$. Because this $\min$ is smaller than all remaining big numbers and (by the induction hypothesis) greater than or equal to the sorted elements in $A[1 \dots k-1]$, placing it at position $k$ extends the sorted prefix to length $k$ while preserving sorted order.

---

> [!question] Drill 3: Binary Search Complexity Analysis
> Why does Binary Search require $\mathcal{O}(\log n)$ time in the worst case, and what precondition must be satisfied on the input array?
>
> > [!faq]- Confirm solution details
> > **Answer:** 
> > - **Precondition:** The input array $A[1 \dots n]$ **must be sorted** in ascending order. Without a total order, probing the midpoint yields no logical discard rule for the left or right subsegments.
> > - **$\mathcal{O}(\log n)$ Derivation:** In each comparison, Binary Search checks the midpoint $m$ and discards exactly half of the remaining search space. Starting with $n$ elements, after $w$ probes the remaining subarray size is at most $\frac{n}{2^w}$. Setting $\frac{n}{2^w} \le 1$ yields $2^w \ge n \implies w = \lceil \log_2 n \rceil$. Including the final equality check gives $\lceil \log_2 n + 1 \rceil$ comparisons, which is $\mathcal{O}(\log n)$.

---

> [!question] Drill 4: Two-Pointer Intersection Complexity Trap
> Consider the Intersection algorithm taking two sorted arrays $A[1 \dots n]$ and $B[1 \dots n]$ with an outer loop over $j$ and an inner `while` loop advancing $i$. Why is the time complexity $\Theta(n)$ rather than the naive upper bound of $\mathcal{O}(n^2)$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Naive Appearance:** Because there is a `for` loop running $n$ times containing a `while` loop that can theoretically run $n$ times, an initial superficial analysis suggests an upper bound of $\mathcal{O}(n^2)$.
> > - **Tight Bound Mechanics ($\Theta(n)$):** Because both arrays $A$ and $B$ are sorted, pointer $i$ **never backtracks**. As the outer loop advances $j$ from $1$ to $n$, pointer $i$ only moves forward monotonically across the elements of $A$. Across the entire execution of the algorithm, $i$ is incremented at most $n$ times total. Thus, the total number of inner loop operations combined across all outer loop iterations is bounded by $n$, yielding a tight linear running time of $\Theta(n)$.