# COGS 118B — Lecture 03: Linear Algebra

> [!abstract] Executive Summary & Scope
> This lecture establishes the foundational principles of linear algebra as an essential multidimensional extension of standard univariate algebra. It contrasts scalar-based number lines with vector spaces and matrix transformations, covering core geometric and algebraic operations: scalar multiplication, vector addition, matrix-vector multiplication, rotation transformations, matrix-matrix multiplication, and dot product projections. Finally, it introduces spectral properties via eigenvalues and eigenvectors, which characterize invariant scaling directions under linear transformations.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### "Normal" vs. Multidimensional Algebra
- **High School Algebra Foundations**: 
  - Restricted to numbers ($1, 2, 3, 0, -42, -7.23, 593$), variables ($a, b, c, x, y, z$), and fundamental operations ($+, -, \times, /$) `(Slides 2–3)`.
  - Operates primarily on scalars (e.g., variable $a$ representing a real number constrained to a one-dimensional number line) `(Slides 4–5)`.
  - Transformations of scalars (e.g., $5a, \frac{a}{3}, a+5, a-2, a^2$) stretch, shift, or scale values along that single dimension `(Slides 4–6)`.
- **Multidimensional Limitations & Extension**: 
  - The primary limitation of standard algebra is its single-dimension constraint `(Slide 7)`.
  - Cognitive science and machine learning applications require calculations across complete 2D, 3D, or $d$-dimensional spaces `(Slide 7)`.
  - Linear algebra generalizes these operations to vectors and matrices, enabling arbitrary geometric distortions and transformations across higher dimensions `(Slides 8–10)`.

### Vectors, Matrices, and Linear Transformations
- **Representational Syntax**: 
  - **Vectors**: Ordered arrays of numbers represented as column vectors (e.g., $\begin{bmatrix} 1 \\ 6 \\ 3 \end{bmatrix}$) or row vectors (e.g., $[1, 6, 3]$) `(Slide 8)`.
  - **Matrices**: Two-dimensional rectangular arrays of numbers capable of mapping input vector spaces to output vector spaces `(Slide 8)`.
- **Fundamental Transformation Mechanics**: 
  - **Matrix-Vector Multiplication**: A vector $v$ is transformed into a new vector $v'$ via a matrix transformation $M$ such that $v' = Mv$ `(Slide 11)`.
  - **Scalar Multiplication**: Scaling a vector by a scalar constant multiplies each component independently (e.g., $v' = 3v$) `(Slide 12)`.
  - **Vector Addition**: Combining two vectors $v$ and $w$ results in component-wise addition: $v' = v + w$ `(Slide 13)`.
  - **Identity Transformation**: Multiplying a vector by the identity matrix $I$ leaves the vector unchanged ($v' = Iv = v$) `(Slide 15)`.

### Geometric Transformations: Rotation & Distortion
- **Rotation Transformations**: 
  - A 2D rotation matrix rotates a vector $\begin{bmatrix} x \\ y \end{bmatrix}$ by an angle $\theta$ around the origin `(Slides 16, 19)`:
    $$M = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$
  - The resulting transformed vector coordinates are $x' = x\cos\theta - y\sin\theta$ and $y' = x\sin\theta + y\cos\theta$ `(Slide 16)`.
- **Transformation Sensitivity & Context Dependence**: 
  - Applying the exact same transformation matrix $M$ to different vectors yields distinct geometric outcomes (e.g., transforming vector $v$ vs. vector $w$ produces completely different output vectors $v'$ and $w'$) `(Slides 20–21)`.

### Eigenvalues and Eigenvectors
- **Core Concept**: 
  - For a given square matrix $M$, an **eigenvector** $e$ is a non-zero vector whose direction remains unchanged (or is strictly inverted) when $M$ is applied, being scaled only by a scalar factor known as the **eigenvalue** `(Slides 24–26)`:
    $$Me = \lambda e$$
  - The slide examples demonstrate specific vectors maintaining their directional span while being scaled by integer eigenvalues (e.g., eigenvalue of 2 or 3) `(Slides 24–25)`.

### Matrix Multiplication and Dot Products
- **Matrix-Matrix Multiplication**: 
  - Defined by the dot product of rows from the first matrix and columns from the second matrix `(Slides 27–28)`.
  - Requires the inner dimensions of the matrices to match (multiplying an $(m \times n)$ matrix by an $(n \times p)$ matrix yields an $(m \times p)$ matrix).
- **Dot Products and Projections**: 
  - The dot product between two vectors multiplies corresponding components and sums the results `(Slide 29)`.
  - Geometrically, the dot product represents a vector **projection**: $a \cdot b = \|a\| \|b\| \cos\theta$, where vector projection of $a$ onto $b$ is formulated as $(a \cdot b) * \left(\frac{b}{\|b\|}\right)$ `(Slides 30–31)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Scalar** | A single numerical value residing on a one-dimensional number line, subject to standard arithmetic operations. |
| **Vector** | An ordered $d$-tuple of numbers representing a point or directional magnitude in a multidimensional coordinate space. |
| **Matrix** | A rectangular array of numbers that encodes a linear transformation mapping input vectors to output vectors. |
| **Identity Matrix ($I$)** | A square matrix with ones on the main diagonal and zeros elsewhere, leaving any multiplied vector completely unchanged ($Iv = v$). |
| **Rotation Matrix** | A square orthogonal matrix parameterized by angle $\theta$ that rotates vector coordinates around the origin without altering vector magnitude. |
| **Eigenvector** | A non-zero vector $e$ whose spatial direction is preserved under linear transformation by matrix $M$, satisfying $Me = \lambda e$. |
| **Eigenvalue ($\lambda$)** | The scalar factor by which an eigenvector is scaled or stretched during a linear matrix transformation. |
| **Dot Product** | An algebraic operation taking two equal-length sequences of numbers and returning a single scalar by summing component-wise products. |
| **Vector Projection** | The orthogonal projection of a vector $a$ onto a target vector $b$, calculated via scalar dot product scaling along the unit direction of $b$. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Input Vector v"] --> B["Linear Transformation M"]
    B --> C{"{"Transformation Type"}}
    C -->|"Identity Matrix I"| D["Unchanged Vector v' = v"]
    C -->|"Scalar Multiplication"| E["Uniform Magnitude Scaling v' = cv"]
    C -->|"Rotation Matrix"| F["Angular Coordinate Rotation v' = Mv"]
    C -->|"General Matrix M"| G["Arbitrary Multidimensional Distortion v' = Mv"]
    G --> H["Spectral Analysis"]
    H -->|"Eigenvector e & Eigenvalue lambda"| I["Invariant Direction Scaling Me = lambda e"]
```

---

## 4. Quantitative & Statistical Formalism

- **Matrix-Vector Transformation**:
  $$v' = Mv$$

- **2D Rotation Transformation Matrix**:
  $$M = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \quad \begin{aligned} x' &= x\cos\theta - y\sin\theta \\ y' &= x\sin\theta + y\cos\theta \end{aligned}$$

- **Eigenvalue Equation**:
  $$Me = \lambda e$$

- **Dot Product & Geometric Projection**:
  $$a \cdot b = \|a\| \|b\| \cos\theta$$
  $$\text{Projection of } a \text{ onto } b = (a \cdot b) \cdot \left(\frac{b}{\|b\|}\right)$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Dimensional Constraints
> What is the primary conceptual limitation of "normal" high-school algebra that necessitates the adoption of linear algebra in cognitive science and machine learning modeling?
>
> > [!faq]- Click to reveal solution
> > **Answer:** High-school algebra is strictly restricted to a single dimension (a one-dimensional number line for variables like $a$). Multidimensional modeling (such as neural network weights, multi-feature cognitive spaces, and high-dimensional representations) requires linear algebra to perform calculations, transformations, and projections across 2D, 3D, and $d$-dimensional spaces.

---

> [!question] Drill 2: Rotation Mechanics
> If a 2D vector $v = \begin{bmatrix} 4 \\ 2 \end{bmatrix}$ is multiplied by a rotation matrix $M$ where $\theta = \frac{\pi}{3}$, what algebraic operations comprise the calculation of the new vector $v'$?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The rotation transformation applies the trigonometric rotation matrix $M = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ to the vector $v$. The resulting coordinates are computed via linear combinations of the original coordinates: $x' = x\cos\theta - y\sin\theta$ and $y' = x\sin\theta + y\cos\theta$. For $\theta = \frac{\pi}{3}$, the matrix entries evaluate to decimal approximations (e.g., $\cos(\frac{\pi}{3}) = 0.5$, $\sin(\frac{\pi}{3}) \approx 0.86$), which multiply against the input components.

---

> [!question] Drill 3: Eigenvalues and Eigenvectors
> Define the empirical relationship between a matrix $M$, an eigenvector $e$, and an eigenvalue $\lambda$ during a linear transformation.
>
> > [!faq]- Click to reveal solution
> > **Answer:** An eigenvector $e$ is a special input vector for which the linear transformation $M$ does not change its spatial direction. Instead, multiplying the eigenvector by the matrix results in a scaled version of the exact same vector: $Me = \lambda e$. The scalar multiplier $\lambda$ is the eigenvalue, representing the magnitude factor by which the eigenvector is stretched or compressed along its invariant axis.

---

> [!question] Drill 4: Geometric Projections
> How does the algebraic dot product relate to the geometric concept of vector projection?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The dot product between two vectors $a$ and $b$ is algebraically defined as the sum of component-wise products, and geometrically defined as $a \cdot b = \|a\| \|b\| \cos\theta$. To compute the vector projection of $a$ onto $b$, the dot product is scaled by the unit vector of $b$, formulated as $(a \cdot b) * \left(\frac{b}{\|b\|}\right)$, which determines the exact vector shadow or component of $a$ lying in the direction of $b$.