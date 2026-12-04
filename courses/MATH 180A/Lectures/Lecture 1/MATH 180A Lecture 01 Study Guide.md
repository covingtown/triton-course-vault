# MATH 180A — Lecture 1: Probability Axioms & Combinatorics

---

> [!abstract] Executive Summary & Scope
> Covers sample spaces $\Omega$, event algebras, Kolmogorov axioms, permutations, combinations, and uniform probability spaces.

---

## 1. Key Terminology & Core Mechanisms

| Term / Concept | Definition & Key Mechanism |
| :--- | :--- |
| **[[Probability Theory]]** | Mathematical formalization of random experiments, sample spaces, and events. |
| **Kolmogorov Axioms** | Non-negativity $P(A) \ge 0$, normalization $P(\Omega) = 1$, and countable additivity. |
| **Combinations $\binom{n}{k}$** | Number of ways to choose $k$ items from $n$ without regard to order. |

---

## 2. Structural Architecture & Systems Dynamics

```mermaid
flowchart TD
    SampleSpace["Sample Space Ω"] --> EventA["Event A ⊆ Ω"]
    SampleSpace --> EventB["Event B ⊆ Ω"]
    EventA --> Intersection["A ∩ B"]
    EventB --> Union["A ∪ B"]
```

---

## 3. High-Yield Conceptual & Theoretical Takeaways

> [!info] Inclusion-Exclusion Principle
> $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.

---

## 4. Quantitative & Mathematical Formalism

> [!note] Combination & Permutation Equations
         > $$\binom{n}{k} = \frac{n!}{k!(n-k)!}, \quad P(n, k) = \frac{n!}{(n-k)!}$$

---

## 5. High-Yield Conceptual & Exam Drills

> [!question] Drill 1: Combinatorics
         > **Question:** How many ways can a committee of 3 be chosen from 10 people?
         > > [!faq]- Click to reveal solution
         > > **Answer:** $\binom{10}{3} = \frac{10 \times 9 \times 8}{3 \times 2 \times 1} = 120$.
