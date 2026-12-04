# COGS 14B — Lecture 03: Shape and Skew

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the fundamental geometric properties of frequency distribution graphs in descriptive statistics, specifically focusing on distribution **shape**, **symmetry**, and **skewness** `(Slides 1–29)`. Mastery of these concepts requires understanding how graphical representations of data reveal underlying population or sample characteristics. A distribution is defined as **symmetric** if one half is a mirror image of the other across a central axis `(Slides 3–4)`. When distributions lack symmetry, they are **asymmetric** and exhibit **skew**, categorized empirically by the direction of their elongated "tails" `(Slides 15–26)`. **Positive skew** (skewed to the right) features a tail extending toward higher values, whereas **negative skew** (skewed to the left) features a tail extending toward lower values `(Slides 17–26)`. These visual descriptions are critical for selecting appropriate measures of central tendency and dispersion in subsequent statistical analyses.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Distribution Shape
* **Core Subject Matter**: Describing the visual and mathematical characteristics of frequency distribution graphs `(Slides 1–2)`.
* **Primary Dimensions**: The shape of a distribution is evaluated primarily through its symmetry and asymmetry, the latter of which encompasses skewness `(Slides 2–3, 16)`.

### Symmetry in Frequency Distributions
* **Definition of Symmetry**: A distribution is classified as symmetric if one side of the distribution can be exactly reflected onto the other side across an axis of symmetry `(Slides 3–4)`.
* **Visual Representation via Frequency Graphs**:
  * Frequency distribution graphs display the frequency ($f$) on the vertical axis against values or categories of a variable on the horizontal axis (e.g., "Cups of Coffee" or "Population of City (thousands)") `(Slides 5–11)`.
  * Visual inspection of un-grouped and grouped frequency distribution graphs allows researchers to evaluate whether data points balance evenly around a central midpoint `(Slides 5–11, 14–15)`.

### Asymmetry and Skewness
* **Categorization of Shape**: Distributions are broadly divided into two structural categories regarding symmetry:
  1. **Symmetric Distributions**: Mirror-image balance across the central axis `(Slides 15–16)`.
  2. **Asymmetric Distributions**: Lack of mirror-image balance, often characterized by a pronounced directional slant or skew `(Slides 15–16)`.
* **Directional Taxonomy of Skew**:
  * **Positive Skew (Skewed to the Right)**: Characterized visually by a "tail" that is dragged off to the right (toward higher numeric values on the horizontal axis) `(Slides 17–19, 26)`. Most scores are clustered on the left, with fewer extreme high scores pulling the tail outward.
  * **Negative Skew (Skewed to the Left)**: Characterized visually by a "tail" that is dragged off to the left (toward lower numeric values on the horizontal axis) `(Slides 21–23, 26)`. Most scores are clustered on the right, with fewer extreme low scores pulling the tail outward.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Symmetric Distribution** | A distribution configuration in which one side of the frequency graph can be exactly reflected onto the other side across a central vertical axis of symmetry `(Slides 3–4)`. |
| **Asymmetric Distribution** | A distribution configuration that lacks mirror-image symmetry across its central axis, indicating an uneven spread of frequencies across the measurement scale `(Slides 15–16)`. |
| **Skew** | A measure of the asymmetry of a probability or frequency distribution, determined by the relative position of the elongated tail relative to the bulk of the data `(Slides 16, 26)`. |
| **Positive Skew (Right-Skewed)** | An asymmetric distribution where the bulk of the scores are piled up on the lower end of the scale, and the graph features a pronounced "tail" dragged off to the right `(Slides 17–19, 26)`. |
| **Negative Skew (Left-Skewed)** | An asymmetric distribution where the bulk of the scores are piled up on the higher end of the scale, and the graph features a pronounced "tail" dragged off to the left `(Slides 21–23, 26)`. |
| **Frequency Distribution Graph** | A graphical representation plotting the frequency ($f$) of observations against score values or measurement categories (e.g., cups of coffee, city population) to reveal distributional shape `(Slides 5–11)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Frequency Distribution Graph"] --> B["Evaluate Symmetry"]
    B -->|"Left and right sides match perfectly"| C["Symmetric Distribution"]
    B -->|"Left and right sides do not match"| D["Asymmetric Distribution"]
    D -->|"Tail extends toward higher values"| E["Positive Skew (Skewed to the Right)"]
    D -->|"Tail extends toward lower values"| F["Negative Skew (Skewed to the Left)"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: No complex mathematical or statistical formulas were introduced in this introductory lecture; focus remains entirely on qualitative visual shape description and categorical skew classification across `Slides 1–29`.)*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Identifying Distribution Symmetry
> A researcher plots a frequency distribution of exam scores where the left half of the graph is an exact mirror image of the right half. How is this distribution formally classified?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Symmetric Distribution** `(Slides 3–4)`.
> > *Explanation:* By definition, a distribution is symmetric when one side of the distribution can be exactly reflected onto the other side across an axis of symmetry.

---

> [!question] Drill 2: Interpreting Positive Skew
> If a dataset representing household income shows a high concentration of low-to-moderate income households and a long, stretched-out tail of extremely high-income households, how is the distribution skewed?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Positively Skewed (Skewed to the right)** `(Slides 17–19, 26)`.
> > *Explanation:* A positive skew occurs when the "tail" of the distribution is dragged off to the right (toward higher values on the horizontal axis). The bulk of the scores reside on the left.

---

> [!question] Drill 3: Visualizing Negative Skew
> In a cognitive reaction time study, most participants perform very quickly with scores clustering on the right side of the measurement scale, while a few participants have extremely slow reaction times stretching the distribution toward the lower numeric values on the left. What shape does this graph exhibit?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Negatively Skewed (Skewed to the left)** `(Slides 21–23, 26)`.
> > *Explanation:* A negative skew is defined by a "tail" dragged off to the left (toward lower values), even though the primary cluster of high-frequency scores sits on the right side of the graph.