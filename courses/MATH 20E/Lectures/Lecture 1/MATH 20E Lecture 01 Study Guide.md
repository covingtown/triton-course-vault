# MATH 20E — Lecture 1: Vector Fields, Line Integrals & Green's Theorem

---

> [!abstract] Executive Summary & Scope
> Covers multivariable vector fields, path integrals, conservative vector fields, gradient fields, and Green's Theorem in $\mathbb{R}^2$.

---

## 1. Key Terminology & Core Mechanisms

| Term / Concept | Definition & Key Mechanism |
| :--- | :--- |
| **[[Vector Calculus]]** | Branch of [[Mathematics]] analyzing multivariable vector fields and differential operators. |
| **Gradient Vector Field** | Vector field $\mathbf{F} = \nabla f$ representing maximum direction of scalar field change. |
| **Green's Theorem** | Relates line integral along simple closed curve $C$ to double integral over enclosed region $D$. |

---

## 2. Structural Architecture & Systems Dynamics

```mermaid
flowchart LR
    LineIntegral["Line Integral ∮_C F · dr"] --> GreensTheorem["Apply Green's Theorem"]
    GreensTheorem --> DoubleIntegral["Double Integral ∬_D (∂N/∂x - ∂M/∂y) dA"]
```

---

## 3. High-Yield Conceptual & Theoretical Takeaways

> [!info] Fundamental Theorem of Line Integrals
> For conservative vector field $\mathbf{F} = \nabla f$: $\int_C \mathbf{F} \cdot d\mathbf{r} = f(\mathbf{r}(b)) - f(\mathbf{r}(a))$.

---

## 4. Quantitative & Mathematical Formalism

> [!note] Green's Theorem Statement
         > $$\oint_C (M\,dx + N\,dy) = \iint_D \left( \frac{\partial N}{\partial x} - \frac{\partial M}{\partial y} \right) dA$$

---

## 5. High-Yield Conceptual & Exam Drills

> [!question] Drill 1: Conservative Fields
         > **Question:** What condition guarantees a 2D vector field $\mathbf{F} = (M, N)$ is conservative on a simply connected domain?
         > > [!faq]- Click to reveal solution
         > > **Answer:** $\frac{\partial N}{\partial x} = \frac{\partial M}{\partial y}$.
