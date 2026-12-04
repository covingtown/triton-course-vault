# MATH 180A — Lecture 2: Conditional Probability & Bayes' Theorem

---

> [!abstract] Executive Summary & Scope
> Details conditional probability $P(A \mid B)$, law of total probability, [[Bayes' Theorem]], and event independence.

---

## 1. Key Terminology & Core Mechanisms

| Term / Concept | Definition & Key Mechanism |
| :--- | :--- |
| **Conditional Probability** | Likelihood of event $A$ given event $B$ has occurred: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$. |
| **[[Bayes' Theorem]]** | Updating prior beliefs based on evidence: $P(B \mid A) = \frac{P(A \mid B) P(B)}{P(A)}$. |
| **Independent Events** | Two events where occurrence of $B$ does not alter probability of $A$: $P(A \cap B) = P(A) P(B)$. |

---

## 2. Structural Architecture & Systems Dynamics

```mermaid
flowchart LR
    Prior["Prior Probability P(B)"] --> Evidence["Observe Evidence A"]
    Evidence --> BayesRule["Apply Bayes' Theorem"]
    BayesRule --> Posterior["Posterior Probability P(B|A)"]
```

---

## 3. High-Yield Conceptual & Theoretical Takeaways

> [!info] Law of Total Probability
> For a partition $B_1, \dots, B_k$ of $\Omega$: $P(A) = \sum_{i=1}^k P(A \mid B_i) P(B_i)$.

---

## 4. Quantitative & Mathematical Formalism

> [!note] Bayes' Formula
         > $$P(B_j \mid A) = \frac{P(A \mid B_j) P(B_j)}{\sum_{i=1}^k P(A \mid B_i) P(B_i)}$$

---

## 5. High-Yield Conceptual & Exam Drills

> [!question] Drill 1: [[Bayes' Theorem]]
         > **Question:** A disease afflicts 1% of the population. A test has 95% sensitivity and 90% specificity. If a patient tests positive, what is the probability they have the disease?
         > > [!faq]- Click to reveal solution
         > > **Answer:** $P(D \mid +) = \frac{0.95 \times 0.01}{(0.95 \times 0.01) + (0.10 \times 0.99)} = \frac{0.0095}{0.0095 + 0.099} \approx 8.75\%$.
