# CSE 21 Lecture 01: Iterative Algorithms

## What this lecture is about

An algorithm is a method for solving a problem on a computer, and you judge it on two things: whether it is correct and how long it takes ([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]]). Two tools cover both. Loop invariants prove that an iterative algorithm is correct, and Big O, Big Omega and Big Theta describe how its running time grows with the input size ([[CSE21 1 Iterative Algorithms.pdf#page=10|S10]], [[CSE21 1 Iterative Algorithms.pdf#page=28|S28]]). You then apply both to a family of examples: Minsort, Bubble Sort, Insertion Sort, Linear Search, Binary Search, the Summing Triple problem and the Intersection problem ([[CSE21 1 Iterative Algorithms.pdf#page=1|S1]]).

## The four questions for any algorithm

Four questions are answered in order ([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]]).

```mermaid
flowchart TD
    A["1. Problem specification: What problem are we solving?"] --> B["2. Algorithm description: How do we solve the problem?"]
    B --> C["3. Proof of correctness: Why do these steps solve the problem?"]
    C --> D["4. Time analysis: When do we get an answer?"]
```

([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]])

An algorithm must be **effective**, meaning it gives a correct answer and terminates. It should also be **efficient**, which is what the time analysis measures ([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]]).

> [!definition] Algorithmic problem and problem instance
> An algorithmic problem is defined by an input domain and an output specification. For example, the input domain is $n$ integers and the output specification is the minimum of the $n$ integers. A problem with the input filled in is a problem instance, such as $n=8$, A[1]=29, A[2]=25, A[3]=3, A[4]=49, A[5]=9, A[6]=37, A[7]=21, A[8]=43 ([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]]).

## Sorting and Minsort

**Problem specification.** Given an array A[1], A[2], ..., A[n], rearrange the values in A so that A[1] < A[2] < A[3] < ... < A[n]. A can hold any elements that have an underlying total order, not just integers ([[CSE21 1 Iterative Algorithms.pdf#page=5|S5]]).

**Algorithm description.** In round $k$, Minsort finds the minimum of the elements at positions $k..n$ ($n-k+1$ numbers) together with its position, then swaps that minimum into position $k$ ([[CSE21 1 Iterative Algorithms.pdf#page=7|S7]], [[CSE21 1 Iterative Algorithms.pdf#page=8|S8]]).

```
Begin.
1. For k ← 1 To n-1
2.    min ← A[k]
3.    index ← k
4.    For j ← k+1 To n
5.       If A[j] < min Then
6.          min ← A[j]
7.          index ← j
8.    A[index] ← A[k]
9.    A[k] ← min
End.
```

([[CSE21 1 Iterative Algorithms.pdf#page=8|S8]])

Lines 2 to 7 find the minimum and its position. Lines 8 and 9 swap it into place ([[CSE21 1 Iterative Algorithms.pdf#page=8|S8]]). Here is the run on the array 49, 29, 3, 25, with the sorted prefix growing by one each round:

| | A[1] | A[2] | A[3] | A[4] |
| --- | --- | --- | --- | --- |
| start | 49 | 29 | 3 | 25 |
| k=1 | 3 | 29 | 49 | 25 |
| k=2 | 3 | 25 | 49 | 29 |
| k=3 | 3 | 25 | 29 | 49 |

([[CSE21 1 Iterative Algorithms.pdf#page=8|S8]])

### Why Minsort is correct: loop invariants

> [!definition] Loop invariant
> A loop invariant is a property that remains true each time a loop is executed. To prove an iterative algorithm correct, you identify a loop invariant that implies that when the loop is finished, the algorithm has found a solution to the problem ([[CSE21 1 Iterative Algorithms.pdf#page=10|S10]]).

The proof has the shape of an induction on the number of times through the loop ([[CSE21 1 Iterative Algorithms.pdf#page=12|S12]]):

1. **Base case:** $k=0$, before the loop. ([[CSE21 1 Iterative Algorithms.pdf#page=12|S12]])
2. **Induction hypothesis:** the invariant holds after $k-1$ times through the loop.
3. **Induction step:** show that the invariant holds after $k$ times through the loop. ([[CSE21 1 Iterative Algorithms.pdf#page=12|S12]])
4. **Termination:** after $k=n-1$ runs. ([[CSE21 1 Iterative Algorithms.pdf#page=12|S12]])

For Minsort the invariant is: after the $k$th time through the outer for-loop, the first $k$ positions A[1] through A[k] contain the $k$ smallest array elements in order ([[CSE21 1 Iterative Algorithms.pdf#page=11|S11]]). To argue it, split the array into small numbers (all sorted) and big numbers (all unsorted), where every big number is greater than every small number ([[CSE21 1 Iterative Algorithms.pdf#page=13|S13]]).

> [!example] Worked example: proving the Minsort invariant
> **Base ($k=0$).** Before the outer loop is entered, all numbers are big numbers, so the whole array A[1..n] is unsorted ([[CSE21 1 Iterative Algorithms.pdf#page=14|S14]]).
>
> **Hypothesis.** Assume the invariant holds for iteration $k-1$: A[1..k-1] holds the small numbers in sorted order, and A[k..n] holds the big numbers ([[CSE21 1 Iterative Algorithms.pdf#page=15|S15]]).
>
> **Step.** Lines 2-3 set min to the first big number (at position A[k]) and index to its position. The inner loop (lines 4 to 7) runs $j$ from $k+1$ to $n$, and whenever A[j] is smaller than the current min, it becomes the new min and its position is stored in index. Lines 8 and 9 swap min (at position index) with the number at position $k$, which moves min to the front of the big numbers ([[CSE21 1 Iterative Algorithms.pdf#page=16|S16]]).
> Because min is the smallest of the big numbers, it is smaller than all big numbers. Because all big numbers exceed all small numbers, min is also larger than all small numbers. The set of big numbers shrinks by 1 and the set of small numbers grows by 1, so with the hypothesis, A[1..k] is sorted ([[CSE21 1 Iterative Algorithms.pdf#page=17|S17]]).
>
> **Termination.** After $k=n-1$ runs, A[1]..A[n-1] are small numbers and sorted, and A[n] is the only remaining big number. So the whole array is sorted ([[CSE21 1 Iterative Algorithms.pdf#page=18|S18]]).

## Time complexity

You count the steps an algorithm needs in the **worst case**, which is a problem instance that forces the largest possible number of single steps. This worst-case time complexity measures the resource running time; other resources are space or energy. Average-case and best-case analysis are other kinds of analysis ([[CSE21 1 Iterative Algorithms.pdf#page=20|S20]]).

The real running time of each step depends on hardware (CPU, cache) and software (programming language, compiler). So you only care about the order of magnitude, for example a statement that the running time grows at most quadratically with the input size ([[CSE21 1 Iterative Algorithms.pdf#page=20|S20]]).

### The hierarchy of running times

From fastest-growing to slowest-growing ([[CSE21 1 Iterative Algorithms.pdf#page=21|S21]]):

| Class | Name |
| --- | --- |
| $O(n!)$ | factorial [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(2^n)$ | exponential [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(n^k)$ | polynomial [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(n^2)$ | quadratic [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(n \log n)$ | log-linear [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(n)$ | linear [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(\log n)$ | logarithmic [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |
| $O(1)$ | constant [[CSE21 1 Iterative Algorithms.pdf#page=21\|S21]] |

([[CSE21 1 Iterative Algorithms.pdf#page=21|S21]])

Knapsack, Partition, Bin Packing, Scheduling and Graph Coloring take (at least) exponential time. Sorting, Linear Search, Merging and Binary Search take (at most) polynomial time ([[CSE21 1 Iterative Algorithms.pdf#page=21|S21]]).

> [!figure] Line chart: growth curves for $n!$, $2^n$, $n^2$, $n \log n$, $n$, $\log n$ and $1$
> Seven labeled curves on a vertical axis that runs from 1 to 4096 (doubling at each tick) against $n$ from 2 to 8. The curve for $n!$ climbs steepest, then $2^n$, then $n^2$, with $n \log n$, $n$, $\log n$ and the flat line at 1 below them. The chart prints no data values. ([[CSE21 1 Iterative Algorithms.pdf#page=21|S21]])

### Why exponential time is hopeless

Suppose a problem with input size $n=20$ can be solved by exploring all $2^n$ solution possibilities in 1 microsecond ($10^{-6}$ seconds). How long does it take as $n$ grows? ([[CSE21 1 Iterative Algorithms.pdf#page=22|S22]])

| $n$ | 25 | 30 | 40 | 50 | 55 | 60 | 70 | 75 | 100 [[CSE21 1 Iterative Algorithms.pdf#page=22\|S22]] |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2^n$ | 32 micro-seconds | 1 milli-second | 1 second | 17 minutes | 9.5 hours | 305 hours | 35 years | 1.142 years | $10^{28}$ years [[CSE21 1 Iterative Algorithms.pdf#page=22\|S22]] |

([[CSE21 1 Iterative Algorithms.pdf#page=22|S22]])

For comparison, the age of the universe is 13.8 billion years $= 13.8 \cdot 10^9$ years, and the table's frame quotes Frontier (US Department of Energy) at $1.194 \cdot 10^{18}$ Flops (06/2023) ([[CSE21 1 Iterative Algorithms.pdf#page=22|S22]]). The $n = 75$ column reads "1.142 years" as printed.

### What to do with hard problems

You use **heuristics** or **approximation algorithms** ([[CSE21 1 Iterative Algorithms.pdf#page=23|S23]]). The heuristics named for NP-complete problems are ([[CSE21 1 Iterative Algorithms.pdf#page=25|S25]]):

| Heuristic | Idea |
| --- | --- |
| Simulated Annealing | probabilistically decide whether to move to a new solution or stay with the current one |
| Tabu Search | make it hard to return to a previous solution |
| Ant Algorithms | iteratively move towards a more complete intermediate solution |
| Cuttlefish Algorithm | mimics the mechanism of color changing behaviour of the cuttlefish to find global optimal solution |
| Compact Genetic Algorithm | uses a vector to hold the probability of including each component in the next solution |
| Variable Neighborhood Search | look in the neighborhood of a solution and get out of it from time to time |

([[CSE21 1 Iterative Algorithms.pdf#page=25|S25]])

An approximation algorithm ([[CSE21 1 Iterative Algorithms.pdf#page=23|S23]]) is judged by its **worst-case performance ratio** (also called the competitive ratio). For a minimization problem, with $A(I)$ the approximate solution and $OPT(I)$ the optimal solution for problem instance $I$:

$$A(I) \leq c \cdot OPT(I) + d$$ ([[CSE21 1 Iterative Algorithms.pdf#page=23|S23]])

The goal is to minimize $c$ and $d$ so that the approximate solution for any instance is as close as possible to the optimal one, which makes this a worst-case analysis ([[CSE21 1 Iterative Algorithms.pdf#page=23|S23]]).

Examples of results of this form, for scheduling, are shown with $B$ resources ([[CSE21 1 Iterative Algorithms.pdf#page=24|S24]]):

- For $B=2$: $C^{LS}_{max} \leq \frac{4}{3} C^{*}_{max} + 1$, and the bound is tight. ([[CSE21 1 Iterative Algorithms.pdf#page=24|S24]])
- For $B \geq 3$: $C^{LS}_{max} \leq \left(2 - \frac{1}{B-1}\right) C^{*}_{max} + \frac{B}{B-1}$, and the bound is tight. ([[CSE21 1 Iterative Algorithms.pdf#page=24|S24]])
- For the LPT algorithm: $C^{LPT}_{max} \leq C^{*}_{max}\left(2 - \frac{2}{B}\right) + 1$. ([[CSE21 1 Iterative Algorithms.pdf#page=24|S24]])

Here LS is List Scheduling, compared against optimal non-preemptive scheduling. The symbols $C_{max}$ and $C^{*}_{max}$ are not defined ([[CSE21 1 Iterative Algorithms.pdf#page=24|S24]]).

## Big O and its relatives

> [!definition] Big O
> For functions $f(n) : \mathbb{N} \to \mathbb{R}, g(n) : \mathbb{N} \to \mathbb{R}$, we say $f(n) \in O(g(n))$ ("$f(n)$ is big $O$ of $g(n)$") to mean there are constants $C$ and $k$ such that
> $$|f(n)| \leq C|g(n)|$$
> for all $n \geq k$. ([[CSE21 1 Iterative Algorithms.pdf#page=27|S27]])

$C$ and $k$ are the two constants whose existence you must show; they are called **witnesses** in the examples ([[CSE21 1 Iterative Algorithms.pdf#page=35|S35]]). Big O is an upper bound ([[CSE21 1 Iterative Algorithms.pdf#page=28|S28]]).

> [!definition] Big Omega and Big Theta
> $f(n) \in \Omega(g(n))$ means $g(n) \in O(f(n))$. Big $\Omega$ is a lower bound.
>
> $f(n) \in \Theta(g(n))$ means $f(n) \in O(g(n))$ and $g(n) \in O(f(n))$. Big $\Theta$ is a tight bound. ([[CSE21 1 Iterative Algorithms.pdf#page=28|S28]])

So to show a bound is tight, show it is both an upper and a lower bound ([[CSE21 1 Iterative Algorithms.pdf#page=28|S28]]).

> [!example] Worked example: constants for $3n^2+2n$ (S27 question)
> The question asks which constants prove that $f(n) = 3n^2+2n$ is big $O$ of $g(n) = n^2$, among A. $C = 1/3$, $k = 2$; B. $C = 5$, $k = 1$; C. $C = 10$, $k = 2$; D. None: $f(n)$ isn't big $O$ of $g(n)$ ([[CSE21 1 Iterative Algorithms.pdf#page=27|S27]]). No answer is marked.

> [!figure] Grid: which statements are true for $f(n)=4n^3+17n^2+46$
> A five-row grid with rows $\leq$, $<$, $=$, $\geq$, $>$ (that is, $O$, $o$, $\Theta$, $\Omega$, $\omega$) and columns $n^2$, $n^3$, $n^4$. The highlighted entries are $O(n^3)$, $O(n^4)$, $\Theta(n^3)$, $\Omega(n^2)$, $\Omega(n^3)$, $o(n^4)$ and $\omega(n^2)$. Neither $o$ and $\omega$ nor the colored outlines are defined. ([[CSE21 1 Iterative Algorithms.pdf#page=29|S29]])

Read the grid like this: $f$ is $\Theta(n^3)$, so it is at most $n^3$ and at least $n^3$ (in the big-O and big-$\Omega$ sense), and it is also bounded above by $n^4$ and below by $n^2$ ([[CSE21 1 Iterative Algorithms.pdf#page=29|S29]]).

### Dropping constants

A constant is a number that does not change as the input grows. So 7 is a constant, and so is "the time taken by a compare operation". "The time taken to run one pass of BubbleSort" is not a constant, because it grows with the input array ([[CSE21 1 Iterative Algorithms.pdf#page=30|S30]]).

### Three ways to decide whether $f(n) \in O(g(n))$

1. **Look for constants $C$ and $k$** directly from the definition ([[CSE21 1 Iterative Algorithms.pdf#page=31|S31]]).
2. **Use properties** ([[CSE21 1 Iterative Algorithms.pdf#page=31|S31]]):

| Property | Rule |
| --- | --- |
| Domination | If f(n) <= g(n) for all n then f(n) is big-O of g(n). |
| Transitivity | If f(n) is big-O of g(n), and g(n) is big-O of h(n), then f(n) is big-O of h(n). |
| Additivity/ Multiplicativity | If f(n) is big-O of g(n), and if h(n) is nonnegative, then f(n) * h(n) is big-O of g(n) * h(n) ... where * is either addition or multiplication. |
| Sum is maximum | f(n)+g(n) is big-O of the max(f(n), g(n)) |
| Ignoring constants | For any constant c, cf(n) is big-O of f(n). |

([[CSE21 1 Iterative Algorithms.pdf#page=31|S31]])

3. **The limit method.** Consider $\lim_{n\to\infty} \frac{f(n)}{g(n)}$ ([[CSE21 1 Iterative Algorithms.pdf#page=31|S31]]):

| Limit | Meaning |
| --- | --- |
| exists and is 0 | $f(n)$ grows strictly slower than $g(n)$ [[CSE21 1 Iterative Algorithms.pdf#page=31\|S31]] |
| exists and is a constant $c > 0$ | $f(n)$, $g(n)$ grow at the same rate [[CSE21 1 Iterative Algorithms.pdf#page=31\|S31]] |
| tends to infinity | $f(n)$ grows strictly faster than $g(n)$ [[CSE21 1 Iterative Algorithms.pdf#page=31\|S31]] |
| does not exist for a different reason | use another approach |

([[CSE21 1 Iterative Algorithms.pdf#page=31|S31]])

In practice (reference: Rosen pp. 210-213) you look at the terms one by one, drop constants, and keep only the maximum ([[CSE21 1 Iterative Algorithms.pdf#page=32|S32]]).

### Five worked examples

Throughout these examples, $\log n = \log_2 n$ ([[CSE21 1 Iterative Algorithms.pdf#page=39|S39]]).

> [!example] Worked example 1: $f(n) = n^2 + 2n + 1$ is $O(n^2)$
> For $n \geq 1$: $n^2 + 2n + 1 \leq n^2 + 2n^2 + n^2 \leq 4n^2$. Justified witnesses: $k = 1$, $C = 4$ ([[CSE21 1 Iterative Algorithms.pdf#page=35|S35]]).

> [!figure] Plot: $4n^2$, $n^2+2n+1$ and $n^2$
> Three curves drawn from the origin out to $n=2$. $4n^2$ and $n^2+2n+1$ meet at the point $n = 1$ (height 4), and past that point $4n^2$ stays above $n^2+2n+1$. The caption reads $n^2+2n+1 \leq 4n^2$ for $n \geq 1$. ([[CSE21 1 Iterative Algorithms.pdf#page=35|S35]])

> [!example] Worked example 2: $f(n) = 7n^2$ is $O(n^3)$
> For $n \geq 1$: $7n^2 \leq 7n^3$. Justified witnesses: $k = 1$, $C = 7$ ([[CSE21 1 Iterative Algorithms.pdf#page=37|S37]]).

> [!example] Worked example 3: $f(n) = n^2 \log n + 3n^2 + 3n$ is $O(n^2 \log n)$
> For $n \geq 2$: $n^2 \log n + 3n^2 + 3n \leq n^2 \log n + 3n^2 \log n + 3n^2 \log n \leq 7n^2 \log n$. Justified witnesses: $k = 2$, $C = 7$ ([[CSE21 1 Iterative Algorithms.pdf#page=39|S39]]).

> [!example] Worked example 4: $f(n) = n!$ is $O(n^n)$
> For $n \geq 1$: $n \cdot (n-1) \cdot (n-2) \cdot \ldots \cdot 2 \cdot 1 \leq n \cdot n \cdot n \cdot \ldots \cdot n \cdot n \leq n^n$. Justified witnesses: $k = 1$, $C = 1$. This implies that $f(n) = \log n!$ is big $O(n \log n)$ ([[CSE21 1 Iterative Algorithms.pdf#page=41|S41]]).

> [!example] Worked example 5: the sum of the first $n$ natural numbers
> $1 + 2 + \ldots + n-1 + n = n(n+1)/2$. The question asks you to rewrite this in order notation: A. $O(n)$, B. $O(n(n+1))$, C. $O(n^2)$, D. $O(1/2)$, E. none of the above ([[CSE21 1 Iterative Algorithms.pdf#page=42|S42]]). Two working proofs are given ([[CSE21 1 Iterative Algorithms.pdf#page=43|S43]]).
>
> **C.** $1 + 2 + \ldots + n-1 + n = n(n+1)/2 \leq n + n + \ldots + n + n$ (for $n \geq 1$) $\leq n^2$. Witnesses: $k = 1$, $C = 1$.
>
> **B.** $n(n+1)/2 \leq n(n+1)$ (for $n \geq 1$). Witnesses: $k = 1$, $C = 1$ ([[CSE21 1 Iterative Algorithms.pdf#page=43|S43]]).

> [!warning] Common confusion: Big O is only an upper bound
> Big O is an upper bound, not the exact amount of time. The bound is sometimes not tight, so a smaller upper bound can also be true. Example 5 shows it: both $O(n^2)$ and $O(n(n+1))$ are valid for the same sum ([[CSE21 1 Iterative Algorithms.pdf#page=44|S44]], [[CSE21 1 Iterative Algorithms.pdf#page=43|S43]]).

## Minsort: time analysis

To determine how long a sorting algorithm takes, you typically count the number of comparisons of array entries ([[CSE21 1 Iterative Algorithms.pdf#page=47|S47]]). The open question is the maximum number of times a pair of array values might be compared, in the worst, best and average case ([[CSE21 1 Iterative Algorithms.pdf#page=48|S48]]).

**Exact count.** For each value of $k$, Minsort compares $(n-k)$ pairs of elements: ([[CSE21 1 Iterative Algorithms.pdf#page=47|S47]])

$$(n-1) + (n-2) + \ldots + (1) = \frac{n(n-1)}{2}$$ ([[CSE21 1 Iterative Algorithms.pdf#page=47|S47]])

([[CSE21 1 Iterative Algorithms.pdf#page=47|S47]])

### Upper bound by working inside out

The pseudocode analyzed here uses $i$, $m$ and $j$ instead of the earlier listing's variable names (index and the outer counter) ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]]):

```
MinSort(a1, a2, ..., an: real numbers with n>=2 )
1 for i := 1 to n-1
2    m := i
3    for j:= i+1 to n
4       if ( aj < am ) then m := j
5    interchange ai and am
```

([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]])

Work from the inside loop out to the main algorithm ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]]):

1. Line 4 is a fixed number of basic operations: 1 comparison and at most 1 assignment, so it is $O(1)$. ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]])
2. Line 3 is a loop with the constant-time line 4 inside. It repeats $n-i$ times, from 1 comparison (when $j=n$, $i=n-1$) to $n-1$ comparisons (when $j=2$, $i=1$). So the worst case is $O(n)$. ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]])
3. Lines 2 and 5 are constant time, so the body of the for-loop in line 1 takes $O(1+n+1) = O(n)$ in total. ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]])
4. Line 1 is a loop whose body is $O(n)$ and which repeats $n-1$ times. ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]])
5. So the whole algorithm is $O(n^2)$. ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]])

### Lower bound, so the bound is tight

$O$ is an upper bound and is not always tight. To check whether a smaller upper bound exists, you do not need to find the worst-case input or an exact formula. You only need to show that Minsort needs at least $\Omega(n^2)$ comparisons ([[CSE21 1 Iterative Algorithms.pdf#page=50|S50]]):

1. Look at the first $n/2$ times the loop in line 3 runs. Then $i \leq n/2$, so $n-i \geq n/2$. ([[CSE21 1 Iterative Algorithms.pdf#page=50|S50]])
2. So the loop runs at least $n/2 \times n/2 = n^2/4$ times in total. This is $\Omega(n^2)$. ([[CSE21 1 Iterative Algorithms.pdf#page=50|S50]])
3. The time is both $O(n^2)$ and $\Omega(n^2)$, so the analysis is tight and the time is printed as $\Phi(n^2)$. ([[CSE21 1 Iterative Algorithms.pdf#page=50|S50]])

(The printed symbol $\Phi$ is read as $\Theta$, a tight bound. [[CSE21 1 Iterative Algorithms.pdf#page=50|S50]])

## Bubble Sort

**Idea.** Compare the first two numbers, and if the first is bigger, keep comparing it to the next number until you find a larger one. Repeat until the array is sorted ([[CSE21 1 Iterative Algorithms.pdf#page=52|S52]]).

```
Bubble Sort
Begin.
1. for k := 1 to n-1
2.    for j := 1 to n-k
3.       if A[j] > A[j+1] then
4.          interchange A[j] and A[j+1]
End.
```

([[CSE21 1 Iterative Algorithms.pdf#page=52|S52]])

Trace on 49, 29, 3, 25. Each row is the array after a swap: ([[CSE21 1 Iterative Algorithms.pdf#page=52|S52]])

| round | A[1] | A[2] | A[3] | A[4] |
| --- | --- | --- | --- | --- |
| k=1 | 49 | 29 | 3 | 25 |
| | 29 | 49 | 3 | 25 |
| | 29 | 3 | 49 | 25 |
| | 29 | 3 | 25 | 49 |
| k=2 | 29 | 3 | 25 | |
| | 3 | 29 | 25 | |
| | 3 | 25 | 29 | |
| k=3 | 3 | 25 | | |

([[CSE21 1 Iterative Algorithms.pdf#page=52|S52]])

Two exercises are set: find a loop invariant that implies correctness, and prove it ([[CSE21 1 Iterative Algorithms.pdf#page=52|S52]]).

**Loop invariant.** After the $k$th iteration through the outer for-loop, the last $k$ positions A[n-k+1] .. A[n] contain the $k$ largest array elements in sorted order. Now the small numbers are the unsorted ones and the big numbers are the sorted ones, with every big number greater than every small number ([[CSE21 1 Iterative Algorithms.pdf#page=53|S53]]).

- **Base ($k=0$):** all numbers are small numbers, so they are unsorted ([[CSE21 1 Iterative Algorithms.pdf#page=53|S53]]).
- **Hypothesis:** the invariant holds for iteration $k-1$ ([[CSE21 1 Iterative Algorithms.pdf#page=53|S53]]).
- **Step:** the inner loop (lines 2-4) compares the pairs $(1,2), (2,3), \ldots, (n-k, n-k+1)$ and interchanges them so that the larger element of a pair always ends up further to the right. As a result A[n-k+1] contains the largest number (max) of the first $n-k+1$ numbers. max is larger than all small numbers and smaller than all big numbers. The small set shrinks by 1 and the big set grows by 1, so the last $k$ numbers A[n-k+1..n] are sorted ([[CSE21 1 Iterative Algorithms.pdf#page=54|S54]]).
- **Termination:** after $k=n-1$ runs, A[2]..A[n] are big numbers and sorted, and A[1] is the only remaining small number, so the whole array is sorted ([[CSE21 1 Iterative Algorithms.pdf#page=54|S54]]).

## Insertion Sort

**Idea.** Take an element of A and find where it belongs relative to the elements before it. Shift everything back to make room and put the element in its proper place. Then do the same for the next element ([[CSE21 1 Iterative Algorithms.pdf#page=56|S56]]).

```
Insertion Sort
Begin.
1. for j:=2 to n
2.    m:=A[j];
3.    i:=1;
4.    while m>A[i]
5.       i:=i+1;
6.    for k:=0 to j-i-1
7.       A[j-k]:=A[j-k-1];
8.    A[i]:=m;
End.
```

([[CSE21 1 Iterative Algorithms.pdf#page=56|S56]])

Lines 3 to 5 find the position $i$ where $m$ belongs. Lines 6 and 7 shift the elements A[i] .. A[j-1] one position to the right. Line 8 inserts $m$ at A[i] ([[CSE21 1 Iterative Algorithms.pdf#page=58|S58]]). Trace on 49, 29, 3, 25:

| | A[1] | A[2] | A[3] | A[4] |
| --- | --- | --- | --- | --- |
| start | 49 | 29 | 3 | 25 |
| j=2 | 29 | 49 | 3 | 25 |
| j=3 | 3 | 29 | 49 | 25 |
| j=4 | 3 | 25 | 29 | 49 |

([[CSE21 1 Iterative Algorithms.pdf#page=56|S56]])

**Loop invariant.** After the $l$th iteration through the outer for-loop, the first $l+1$ positions A[1] .. A[l+1] are sorted with respect to the first $l+1$ elements of the input ([[CSE21 1 Iterative Algorithms.pdf#page=57|S57]]).

- **Base ($l=0$):** only the first number is sorted with respect to the first element of the original array; all other numbers are unsorted ([[CSE21 1 Iterative Algorithms.pdf#page=57|S57]]).
- **Hypothesis:** the invariant holds for iteration $l-1$ ([[CSE21 1 Iterative Algorithms.pdf#page=57|S57]]).
- **Step:** during the $l$th run, the number $m$ at position $l+1$ is moved to its correct position among the first $l+1$ elements of the original array. The while loop runs until either $i=j$ (in which case $m=A[i]$) or it meets the first $i < j$ such that $m \leq A[i]$. The unsorted set shrinks by 1 and the sorted set grows by 1 ([[CSE21 1 Iterative Algorithms.pdf#page=58|S58]]).
- **Termination:** after $n-1$ runs A[1]..A[n] are all sorted ([[CSE21 1 Iterative Algorithms.pdf#page=58|S58]]).

## Searching: Linear Search

**Problem.** Given an array A[1], A[2], ..., A[n] and a target value $x$, find an index $j$ where $x = A[j]$, or determine that no such index exists because $x$ is not in the array ([[CSE21 1 Iterative Algorithms.pdf#page=60|S60]]).

**Idea.** Search through the array one index at a time, asking "Is this my target value?" at each position. If yes, return the position where you found it. Otherwise return 0 ([[CSE21 1 Iterative Algorithms.pdf#page=61|S61]]).

```
1 for (k=1..n)
2    if (A[k]==x) return k;
3 return 0;
```

([[CSE21 1 Iterative Algorithms.pdf#page=61|S61]])

Linear Search is correct: it returns the first location $k$ of the target $x$ in the array, or 0 if the target is not present ([[CSE21 1 Iterative Algorithms.pdf#page=61|S61]]).

**Loop invariant.** After the $k$th run through the for-loop, Linear Search either returns a nonzero position $k$ (if A[k]=x), or continues to the next iteration (if A[k]!=x and k<=n-1). If it returns 0, then there is no position $k$ for which A[k]=x ([[CSE21 1 Iterative Algorithms.pdf#page=62|S62]]).

- **Base ($k=0$):** before the loop, clearly $x$ has not been detected.
- **Step:** if there is a $k$th run, $x$ was not detected in the first $k-1$ runs (hypothesis). In the $k$th run, either A[k]=x and the algorithm returns $k$, or not and the loop continues (if k<=n-1) or ends (if k=n). ([[CSE21 1 Iterative Algorithms.pdf#page=62|S62]])
- **Termination:** if $k=n$ and A[n] is not equal to $x$, the algorithm returns 0. In all other cases $x$ has been detected and the correct position is returned ([[CSE21 1 Iterative Algorithms.pdf#page=62|S62]]).

> [!warning] Common confusion: this proof needs a case distinction
> Linear Search is a special example because the for-loop can be broken out of by `return`, so you split into cases. Such a break-out is not the regular case ([[CSE21 1 Iterative Algorithms.pdf#page=62|S62]]).

### Linear Search: counting probes

The time depends on the number of **probes**, the entries you have to retrieve and compare to $x$ ([[CSE21 1 Iterative Algorithms.pdf#page=64|S64]]). For an array of $n$ elements ([[CSE21 1 Iterative Algorithms.pdf#page=65|S65]]):

| Case | When | Probes |
| --- | --- | --- |
| Worst | the target is the last element in the array or not present at all | $n$ [[CSE21 1 Iterative Algorithms.pdf#page=65\|S65]] |
| Best | the target is the first element in the array | 1 |
| Average | you expect to search about half of the array until you find the target | about $n/2$ [[CSE21 1 Iterative Algorithms.pdf#page=65\|S65]] |

([[CSE21 1 Iterative Algorithms.pdf#page=65|S65]])

The exercise asks which position of $x$ makes Linear Search take longest, with options first element, last element or somewhere in the middle. The answer is the last element ([[CSE21 1 Iterative Algorithms.pdf#page=63|S63]], [[CSE21 1 Iterative Algorithms.pdf#page=65|S65]]).

## Searching: Binary Search

Binary Search needs a sorted array ([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]]). Start from the pile-of-alphabetized-papers idea ([[CSE21 1 Iterative Algorithms.pdf#page=67|S67]]). Suppose you probe A at position $m$. What do you learn?

| Outcome | What it tells you |
| --- | --- |
| $x = A[m]$ | we are done [[CSE21 1 Iterative Algorithms.pdf#page=67\|S67]] |
| $x < A[m]$ | if $x$ is in the array, its position is before $m$; $m-1$ positions remain to be checked [[CSE21 1 Iterative Algorithms.pdf#page=67\|S67]] |
| $x > A[m]$ | if $x$ is in the array, its position is after $m$; $n-m$ positions remain to be checked [[CSE21 1 Iterative Algorithms.pdf#page=67\|S67]] |

([[CSE21 1 Iterative Algorithms.pdf#page=67|S67]])

Probing near an end is wasteful. With 100 elements, probing at position 5 most likely leaves the target in the second half, so you search 95 entries in the worst case ([[CSE21 1 Iterative Algorithms.pdf#page=67|S67]]). To make the worst case as favorable as possible, probe in the middle: when searching the subarray A[i], ..., A[j], probe at index

$$\left\lfloor \frac{i+j}{2} \right\rfloor$$ ([[CSE21 1 Iterative Algorithms.pdf#page=67|S67]])

where $i$ and $j$ are the ends of the subarray ([[CSE21 1 Iterative Algorithms.pdf#page=67|S67]]).

```
int BinarySearch(int A[1..n] (a sorted integer array), int x)
1. i:=1;
2. j:=n;
3. while (i <= j)
4.    m := (i+j) / 2;
5.    if (x = A[m]) return m;
6.    if (x > A[m]) i:=m+1;
7.    if (x < A[m]) j:=m-1;
8. return 0;
```

([[CSE21 1 Iterative Algorithms.pdf#page=68|S68]])

Probe in the middle, decide which half to search next, and continue until the target is found or you can be sure it is not in the array. Return the location of the target, or 0 if it is not there ([[CSE21 1 Iterative Algorithms.pdf#page=68|S68]]).

**Correctness.** The loop invariant: after the $k$th run through the while-loop, Binary Search either returns a nonzero position $m$, or continues to the next iteration. If it returns 0, then there is no position $m$ for which A[m]=x ([[CSE21 1 Iterative Algorithms.pdf#page=69|S69]]).

- **Base ($k=0$):** before the while-loop, clearly $x$ has not been detected. ([[CSE21 1 Iterative Algorithms.pdf#page=69|S69]])
- **Step:** in lines 4..7 the algorithm probes $m=(i+j)/2$. If $x=A[m]$ it returns $m$. If $x > A[m]$, $i$ becomes $m+1$ (all elements at smaller indices must be smaller than $x$). If $x < A[m]$, $j$ becomes $m-1$ (all elements at larger indices must be larger than $x$).
- **Termination:** if $i=j$ and A[i]=A[j] is not equal to $x$, the algorithm returns 0. In all other cases $x$ has been detected and the right position is returned ([[CSE21 1 Iterative Algorithms.pdf#page=69|S69]]).

### Binary Search: counting comparisons

With each comparison, the subarray you are searching shrinks to at most half its previous size. How many comparisons $w$ make sure the search has terminated, that is, make the subarray size at most 1? ([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])

1. $\frac{n}{2^w} \leq 1$ ([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])
2. $n \leq 2^w$ ([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])
3. $\log_2(n) \leq w$ ([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])
4. $w = \lfloor \log_2(n) + 1 \rfloor$ ([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])

([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])

A tree for $n = 15$ has root 8 as the best case (1 comparison) and its bottom row as the worst case ($\lfloor \log_2(n) + 1 \rfloor$ comparisons): ([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])

```mermaid
flowchart TD
    n8((8)) --> n4((4))
    n8 --> n12((12))
    n4 --> n2((2))
    n4 --> n6((6))
    n12 --> n10((10))
    n12 --> n14((14))
    n2 --> n1((1))
    n2 --> n3((3))
    n6 --> n5((5))
    n6 --> n7((7))
    n10 --> n9((9))
    n10 --> n11((11))
    n14 --> n13((13))
    n14 --> n15((15))
```

([[CSE21 1 Iterative Algorithms.pdf#page=70|S70]])

### Linear Search versus Binary Search

| | Linear Search | Binary Search |
| --- | --- | --- |
| Best Case | 1 | 1 |
| Worst Case | $n$ | $\lfloor \log_2(n) + 1 \rfloor$ [[CSE21 1 Iterative Algorithms.pdf#page=71\|S71]] |
| Average Case | $(n+1) / 2$ | $\lfloor \log_2(n) \rfloor + 2 - 2^{\lfloor \log_2(n) \rfloor + 1} / (n+1)$ [[CSE21 1 Iterative Algorithms.pdf#page=71\|S71]] |

([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]])

Whether Binary Search is really faster depends on the array being sorted. When Linear Search is lucky it uses 1 comparison, while Binary Search could use about $\log n$ comparisons for a certain input ([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]]).

Because you have to sort first to use Binary Search, the worst case for searching for several elements changes the picture ([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]]):

| we search for ... | Linear Search | Binary Search |
| --- | --- | --- |
| ... 1 element | $O(n)$ | $O(n \log n) + O(\log n) = O(n \log n)$ [[CSE21 1 Iterative Algorithms.pdf#page=71\|S71]] |
| ... $n$ elements | $O(n^2)$ | $O(n \log n) + O(n \log n) = O(n \log n)$ [[CSE21 1 Iterative Algorithms.pdf#page=71\|S71]] |
| ... $n^2$ elements | $O(n^3)$ | $O(n \log n) + O(n^2 \log n) = O(n^2 \log n)$ [[CSE21 1 Iterative Algorithms.pdf#page=71\|S71]] |

([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]])

For one element, Linear Search wins. For $n$ or $n^2$ elements, the one-time cost of sorting is repaid, and Binary Search wins (the table color-codes the better entry in each row) ([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]]).

## Summing Triple: how order notation separates major from minor gains

Order notation distinguishes small improvements in algorithm design from major gains, and you use it to design better algorithms ([[CSE21 1 Iterative Algorithms.pdf#page=73|S73]]).

> [!definition] Summing Triple
> Input: an array A[1,...,n] of integers. A Summing Triple is a list of three indices $1 \leq i, j, k \leq n$ so that $A[i] + A[j] = A[k]$. The problem asks: is there a Summing Triple? Example: A[1,2,3,4] = [3,-6,5,8]. A[1] + A[3] = A[4], so 1, 3, 4 are a Summing Triple ([[CSE21 1 Iterative Algorithms.pdf#page=74|S74]]).

### Version 1: brute force, $\Theta(n^3)$

```
SummingTriple(A[1..n])
1 for(i:=1..n)
2 {
3   for(j:=1..n)
4   {
5     for(k:=1..n)
6     {
7       if(A[i]+A[j] == A[k]) return(true);
8     } // for(k:=1..n)
9   } // for(j:=1..n)
10 } // for(i:=1..n)
11 return(false);
```

([[CSE21 1 Iterative Algorithms.pdf#page=75|S75]])

Three nested loops, each making at most $n$ iterations, give $n^3$ total operations. Therefore $T(n) \in O(n^3)$ ($n^3$ exactly) ([[CSE21 1 Iterative Algorithms.pdf#page=76|S76]]).

### Version 2: eliminate redundancy, still $\Theta(n^3)$

Version 1 checks every pair $i$, $j$ twice, in both orders, which is wasteful because A[1]+A[3]=A[3]+A[1]. Starting the $j$-loop at $i$ (`for(j:=i..n)`) removes about half the work. But a constant factor of 1/2 does not change the order, so $T(n) \in O(n^3)$ still, with $(n^3+n^2)/2$ exactly ([[CSE21 1 Iterative Algorithms.pdf#page=77|S77]]).

**Is the $O(n^3)$ bound tight?** Show a matching lower bound ([[CSE21 1 Iterative Algorithms.pdf#page=78|S78]], [[CSE21 1 Iterative Algorithms.pdf#page=79|S79]], [[CSE21 1 Iterative Algorithms.pdf#page=80|S80]]):

1. The innermost $k$-loop takes $n$ steps, and each step takes at least some constant time $\Omega(1)$, so the inside loop takes $\Omega(n)$ each time. ([[CSE21 1 Iterative Algorithms.pdf#page=78|S78]])
2. The number of passes through the $j$-loop depends on $i$. But for $i = 1..n/2$, the $j$-loop runs at least $n/2$ times. So the inside $k$-loop is executed at least $n/2 \times n/2 = n^2/4$ times, each taking $\Omega(n)$. ([[CSE21 1 Iterative Algorithms.pdf#page=79|S79]], [[CSE21 1 Iterative Algorithms.pdf#page=80|S80]])
3. The total time is $\Omega(n^3)$. Since the algorithm is both $O(n^3)$ and $\Omega(n^3)$, its time is $\Theta(n^3)$, and the original analysis was tight. ([[CSE21 1 Iterative Algorithms.pdf#page=79|S79]], [[CSE21 1 Iterative Algorithms.pdf#page=80|S80]])

### Version 3: replace the innermost loop by Linear Search (sorted input)

The innermost loop becomes a LinearSearch for A[i]+A[j] in A[1..n]. This does not change the algorithm, but this different viewpoint suggests a possibility for improvement ([[CSE21 1 Iterative Algorithms.pdf#page=81|S81]]).

```
SortedSummingTriple(A[1..n]: sorted array of integers)
1 for(i:=1..n)
2 {
3   for(j:=i..n)
4   {
5     if (LinearSearch(A,A[i]+A[j])) return(true);
6   } // for(j:=i..n)
7 } // for(i:=1..n)
8 return(false);
```

([[CSE21 1 Iterative Algorithms.pdf#page=81|S81]])

Linear Search takes $\Theta(n)$ time and there are two nested loops with at most $n$ iterations each, so the total time is $\Theta(n^3)$ ([[CSE21 1 Iterative Algorithms.pdf#page=81|S81]]).

### Version 4: Binary Search, $\Theta(n^2 \log n)$

Swap in Binary Search (line 5 becomes `if (BinarySearch(A,A[i]+A[j]) return(true);`). Binary Search takes $\Theta(\log n)$ time and the two nested loops have at most $n$ iterations each, so the total time is $\Theta(n^2 \log n)$ ([[CSE21 1 Iterative Algorithms.pdf#page=82|S82]]).

### Version 5: sort first

You cannot assume A is sorted, but you can ensure it is. So run Bubblesort first and then the sorted version ([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]]):

```
SummingTriple (A[1..n]: array of integers)
1 Bubblesort(A);                        → Θ(n^2)
2 return(SortedSummingTriple(A));       → Θ(n^2 log n)
                                        → Θ(n^2 + n^2 log n) = Θ(n^2 log n) "<" Θ(n^3)
```

([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]])

The takeaways ([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]]):

- This is an asymptotically strictly better algorithm than the brute-force start.
- A faster sorting procedure will not improve the asymptotic running time, since $\Theta(n^2 + n^2 \log n) = \Theta(n^2 \log n)$. ([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]])
- The currently best algorithms for Summing Triple take $\Theta(n^2)$ time. ([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]])
- Whether a better algorithm than $\Theta(n^2)$ exists is unknown and subject of active research. ([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]])

| Version | Idea | Time |
| --- | --- | --- |
| 1 | three nested loops | $\Theta(n^3)$ [[CSE21 1 Iterative Algorithms.pdf#page=76\|S76]] [[CSE21 1 Iterative Algorithms.pdf#page=80\|S80]] |
| 2 | $j$ starts at $i$ | $\Theta(n^3)$ [[CSE21 1 Iterative Algorithms.pdf#page=77\|S77]] [[CSE21 1 Iterative Algorithms.pdf#page=80\|S80]] |
| 3 | sorted array, Linear Search for the sum | $\Theta(n^3)$ [[CSE21 1 Iterative Algorithms.pdf#page=81\|S81]] |
| 4 | sorted array, Binary Search for the sum | $\Theta(n^2 \log n)$ [[CSE21 1 Iterative Algorithms.pdf#page=82\|S82]] |
| 5 | Bubblesort, then Binary Search version | $\Theta(n^2 \log n)$ [[CSE21 1 Iterative Algorithms.pdf#page=83\|S83]] |

([[CSE21 1 Iterative Algorithms.pdf#page=76|S76]], [[CSE21 1 Iterative Algorithms.pdf#page=77|S77]], [[CSE21 1 Iterative Algorithms.pdf#page=81|S81]], [[CSE21 1 Iterative Algorithms.pdf#page=82|S82]], [[CSE21 1 Iterative Algorithms.pdf#page=83|S83]])

> [!warning] Common confusion: constant factors versus real gains
> Cutting the work in half (Version 2) leaves the order unchanged. Changing the order from $n^3$ to $n^2 \log n$ (Version 4) is a major gain. That difference is what order notation is for ([[CSE21 1 Iterative Algorithms.pdf#page=77|S77]], [[CSE21 1 Iterative Algorithms.pdf#page=82|S82]], [[CSE21 1 Iterative Algorithms.pdf#page=73|S73]]).

## Intersection problem

**Problem.** Given two sorted arrays A[1..n] and B[1..n], determine if they intersect, that is, whether there are $i$, $j$ such that A[i] = B[j] ([[CSE21 1 Iterative Algorithms.pdf#page=85|S85]]).

```
Intersect(A[1..n], B[1..n])
1 i:=1;
2 for(j:=1..n)
3 {
4   while(B[j] > A[i] and i <= n) i++;
5   if( i > n ) return(false);
6   if( B[j] == A[i] ) return(true);
7 }
8 return(false);
```

([[CSE21 1 Iterative Algorithms.pdf#page=86|S86]])

The loop advances $i$ in A while B[j] is larger, then checks for equality. Two traces: on A = 1 2 5 and B = 3 4 5, and on A = 3 4 5 and B = 1 2 5 ([[CSE21 1 Iterative Algorithms.pdf#page=85|S85]]):

| A: 1 2 5, B: 3 4 5 | A: 3 4 5, B: 1 2 5 |
| --- | --- |
| 3 > 1? yes | 1 > 3? no |
| 3 > 2? yes | 2 > 3? no |
| 3 > 5? no | 5 > 3? yes |
| 4 > 5? no | 5 > 4? yes |
| 5 > 5? no | 5 > 5? no |
| 5 = 5? yes | 5 = 5? yes |

([[CSE21 1 Iterative Algorithms.pdf#page=85|S85]])

**Naive upper bound.** In the worst case the inside while-loop can run $n$ times and the outside for-loop has $n$ iterations, so the upper bound is $O(n^2)$ ([[CSE21 1 Iterative Algorithms.pdf#page=86|S86]]). The lower bound is $\Omega(n)$ ([[CSE21 1 Iterative Algorithms.pdf#page=86|S86]]).

**Why it is actually linear.** Since B[j] $\geq$ B[j-1], the search for the next B[j] can start where the search for B[j-1] left off. Since A[i] $\geq$ A[i-1], the same holds for A. So the inside while-loop runs at most $n$ times in total across the whole algorithm, and after that it is not run at all. The algorithm also terminates in three other ways: when $i$ reaches $n+1$ (returns false, line 5), when $j$ reaches $n+1$ (returns false, line 8), or as soon as some B[j]=A[i] (line 6). The tight running time is therefore $\Theta(n)$ ([[CSE21 1 Iterative Algorithms.pdf#page=87|S87]]).

> [!warning] Common confusion: nested loops do not always mean $n^2$
> Two nested loops that each go up to $n$ give the upper bound $O(n^2)$, but if the inner loop's total work across all outer iterations is at most $n$, the true time is $\Theta(n)$ ([[CSE21 1 Iterative Algorithms.pdf#page=86|S86]], [[CSE21 1 Iterative Algorithms.pdf#page=87|S87]]).

## Know for the exam

- [ ] State the four steps for studying an algorithm: problem specification, algorithm description, proof of correctness, time analysis ([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]]).
- [ ] Say what makes an algorithm effective (correct and terminates) versus efficient ([[CSE21 1 Iterative Algorithms.pdf#page=3|S3]]).
- [ ] State what a loop invariant is, and prove one with base case, induction hypothesis, induction step and termination ([[CSE21 1 Iterative Algorithms.pdf#page=10|S10]], [[CSE21 1 Iterative Algorithms.pdf#page=12|S12]]).
- [ ] Give and prove the loop invariants for Minsort, Bubble Sort, Insertion Sort, Linear Search and Binary Search ([[CSE21 1 Iterative Algorithms.pdf#page=11|S11]], [[CSE21 1 Iterative Algorithms.pdf#page=53|S53]], [[CSE21 1 Iterative Algorithms.pdf#page=57|S57]], [[CSE21 1 Iterative Algorithms.pdf#page=62|S62]], [[CSE21 1 Iterative Algorithms.pdf#page=69|S69]]).
- [ ] Write the definitions of $O$, $\Omega$ and $\Theta$, and find witnesses $C$ and $k$ for a given $f$ and $g$ ([[CSE21 1 Iterative Algorithms.pdf#page=27|S27]], [[CSE21 1 Iterative Algorithms.pdf#page=28|S28]], [[CSE21 1 Iterative Algorithms.pdf#page=35|S35]]).
- [ ] Decide $f(n) \in O(g(n))$ using constants, the properties (domination, transitivity, additivity/multiplicativity, sum is maximum, ignoring constants), or the limit method ([[CSE21 1 Iterative Algorithms.pdf#page=31|S31]]).
- [ ] Order the standard running-time classes from $O(1)$ up to $O(n!)$, and explain why exponential time becomes impractical as $n$ grows ([[CSE21 1 Iterative Algorithms.pdf#page=21|S21]], [[CSE21 1 Iterative Algorithms.pdf#page=22|S22]]).
- [ ] Analyze a loop-based algorithm by working from the inside out, and show a bound is tight by proving both $O$ and $\Omega$ (Minsort: $O(n^2)$ and $\Omega(n^2)$; Summing Triple: $\Theta(n^3)$) ([[CSE21 1 Iterative Algorithms.pdf#page=49|S49]], [[CSE21 1 Iterative Algorithms.pdf#page=50|S50]], [[CSE21 1 Iterative Algorithms.pdf#page=80|S80]]).
- [ ] Give best, worst and average probe counts for Linear Search and Binary Search, and derive $\lfloor \log_2(n) + 1 \rfloor$ ([[CSE21 1 Iterative Algorithms.pdf#page=65|S65]], [[CSE21 1 Iterative Algorithms.pdf#page=70|S70]], [[CSE21 1 Iterative Algorithms.pdf#page=71|S71]]).
- [ ] Compare searching for 1, $n$ and $n^2$ elements with Linear Search versus sort-then-Binary-Search ([[CSE21 1 Iterative Algorithms.pdf#page=71|S71]]).
- [ ] Trace the five Summing Triple versions and their running times, and explain why a faster sort does not help ([[CSE21 1 Iterative Algorithms.pdf#page=83|S83]]).
- [ ] Explain why Intersect is $\Theta(n)$ even though it has a nested loop ([[CSE21 1 Iterative Algorithms.pdf#page=87|S87]]).
- [ ] State the worst-case performance ratio $A(I) \leq c \cdot OPT(I) + d$ and what minimizing $c$ and $d$ means ([[CSE21 1 Iterative Algorithms.pdf#page=23|S23]]).
