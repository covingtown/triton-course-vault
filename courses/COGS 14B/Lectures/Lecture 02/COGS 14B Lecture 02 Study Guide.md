# COGS 14B — Lecture 02: Frequency Distributions & Visual Displays of Data

> [!abstract] Executive Summary & Scope
> This study guide provides a comprehensive, 100% source-grounded active recall framework covering frequency distributions and visual data displays from COGS 14B Lecture 02. The material is synthesized from two core lecture slide decks: *Frequency Distributions* and *Visual Displays*. It details the empirical mechanics of organizing raw quantitative data into ungrouped and grouped frequency distribution tables and graphs, reviews the complete taxonomy of data visualization charts (bar charts, line charts, scatter plots, and box plots) matched to specific levels of measurement (nominal, ordinal, interval, ratio), and analyzes the structural methods and pitfalls of data representation, including truncation and volume distortion.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Frequency Distributions & Tables `(Frequency Distributions Slides 1–60)`
*   **Definition & Purpose:** Frequency distributions are graphical or tabular displays of the frequencies ($f$) of particular outcomes in a dataset. When displaying continuous data, these graphs are frequently termed histograms `(Frequency Distributions Slides 3)`.
*   **Raw Scores:** Individual values of each observation in a sample (e.g., individual student heights) `(Frequency Distributions Slides 26)`.
*   **Ungrouped Frequency Distribution Tables:**
    *   *Step 1:* List all values found in the data, including values for which the frequency is $0$ `(Frequency Distributions Slides 8–10)`.
    *   *Step 2:* Enter the absolute frequency ($f$) of each value by counting occurrences `(Frequency Distributions Slides 11–13)`.
    *   *Step 3:* Calculate proportions ($p$) by dividing each frequency by the total sample size ($N$), formatted as $p = \frac{f}{N}$ `(Frequency Distributions Slides 14–16)`.
*   **Grouped Frequency Distribution Tables:**
    *   *Application Context:* Necessary when datasets span large ranges (e.g., city populations across thousands of units) making ungrouped tables excessively long `(Frequency Distributions Slides 29–32)`.
    *   *Four Cardinal Rules for Class Intervals:*
        1. The table should contain approximately 10 intervals `(Frequency Distributions Slides 33–34)`.
        2. Class interval width should be a simple, easily interpretable number `(Frequency Distributions Slides 33–34)`.
        3. The bottom score in each class interval should be a multiple of that interval width `(Frequency Distributions Slides 33–34)`.
        4. All intervals must be of identical width `(Frequency Distributions Slides 33–34)`.
    *   *Algorithmic Determination:* 
        1. Compute the range: $\text{Maximum} - \text{Minimum}$ `(Frequency Distributions Slides 36)`.
        2. Split the range into the desired number of intervals (~10): $\frac{\text{Range}}{10}$ `(Frequency Distributions Slides 36)`.
        3. Balance rules 1 and 2 to select a clean interval width (e.g., selecting a width of 400 when raw calculation yields 409.96 per interval) `(Frequency Distributions Slides 36)`.
    *   *Methodological Trade-off:* Grouping raw scores into binned ranges (e.g., collapsing individual heights into 2-unit bins) constitutes a **destructive transformation**, as precise individual raw values are permanently lost in favor of aggregate interval counts `(Frequency Distributions Slides 58)`.

### Graphical Displays & Data Visualization `(Visual Displays Slides 1–100)`
*   **Foundational Scale Review:** Data visualization choices depend directly on the level of measurement (nominal, ordinal, interval, ratio) `(Visual Displays Slides 3–4, 100)`:
    *   *Nominal Scale:* Categories with different names and no intrinsic ordering (e.g., gender, political ideology, brand of shirt, college major) `(Visual Displays Slides 4)`.
    *   *Ordinal Scale:* Categories that can be justifiably organized in an ordered sequence (e.g., finishing place in a race, clothing sizes S/M/L, Olympic medals, letter grades) `(Visual Displays Slides 4)`.
    *   *Interval & Ratio Scales:* Ordered categories forming intervals of identical size; ratio scales possess a true, meaningful zero point (e.g., distance, weight, temperature) `(Visual Displays Slides 4)`.
*   **Taxonomy of Visualization Charts:**
    *   **Bar Charts:** Bar length is proportional to the measured quantity (e.g., mean) on the y-axis. *Best used when:* The x-axis variable is discrete and nominal (qualitative) while the y-axis variable is quantitative. Additional nominal variables can be represented by coloring individual bars `(Visual Displays Slides 18–21)`.
    *   **Line Charts:** Height of the line/point is proportional to the measured quantity on the y-axis. *Best used when:* The x-axis variable is continuous and interval/ratio (quantitative) and the y-axis is quantitative. Frequently deployed when the x-axis represents time (e.g., monthly climate or seasonal ratings) `(Visual Displays Slides 29–30, 41–42)`.
    *   **Scatter Plots:** Point coordinates in $(X, Y)$ space represent values measured on two distinct continuous variables. *Best used when:* Both x-axis and y-axis variables are continuous and interval/ratio, allowing the visualization of entire bivariate datasets. Additional variables can be encoded via point color (nominal), point size (quantitative), or point shape (nominal) `(Visual Displays Slides 45, 76–79)`.
    *   **Box Plots:** Displays the y-axis variable distributed across quartiles, where the central box represents the middle 50% (spanning from the 25th percentile to the 75th percentile). *Best used when:* The x-axis variable is nominal (or discrete) and the y-axis variable is continuous. Box plots provide significantly more distributional information than standard bar plots (displaying medians, ranges, and variance) `(Visual Displays Slides 82–91)`.
*   **Misleading Graph Mechanics:**
    *   *Volume Tricks:* Adding visual volume (such as bar width) to a 2D bar plot artificially exaggerates group differences. *Correction:* Bars must always maintain equal width `(Visual Displays Slides 94–95)`.
    *   *Axis Truncation Tricks:* Omitting the lower end of the y-axis (failing to start at zero) exaggerates relative differences between groups. *Correction:* Start the y-axis at zero or explicitly indicate a visual break in the axis (though non-zero axes are acceptable for highlighting high-frequency fluctuations like stock markets if clearly labeled) `(Visual Displays Slides 96–99)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Raw Score** | The individual, unaggregated value of each direct observation in a dataset (e.g., a specific student's height) `(Frequency Distributions Slides 26)`. |
| **Frequency ($f$)** | The absolute count of how many times a particular value or category outcome occurs within a dataset `(Frequency Distributions Slides 3, 26)`. |
| **Proportion ($p$)** | The relative frequency calculated by taking an individual absolute frequency and dividing it by the total sample size: $p = \frac{f}{N}$ `(Frequency Distributions Slides 14)`. |
| **Class Interval** | A grouped range of continuous values used in grouped frequency distributions instead of individual specific values, adhering to rules of uniform width and multiple-of-width boundaries `(Frequency Distributions Slides 31–33)`. |
| **Destructive Transformation** | The operational loss of precise raw data points when continuous or discrete values are binned into grouped class intervals `(Frequency Distributions Slides 58)`. |
| **Nominal Scale** | A qualitative level of measurement consisting of discrete categories with different names and zero intrinsic ordering (e.g., gender, college major) `(Visual Displays Slides 4, 20)`. |
| **Ordinal Scale** | A level of measurement consisting of categories that can be logically organized into an ordered sequence (e.g., clothing sizes S/M/L, letter grades) `(Visual Displays Slides 4)`. |
| **Interval / Ratio Scale** | Quantitative scales with equal-sized intervals between categories, where ratio scales additionally possess a true, meaningful zero point (e.g., temperature, weight, distance) `(Visual Displays Slides 4)`. |
| **Bar Chart** | A graphical display where bar length is proportional to a quantitative y-axis value, best suited for nominal x-axis categories `(Visual Displays Slides 20)`. |
| **Line Chart** | A graphical display where line height represents quantitative values across a continuous quantitative x-axis (frequently representing time) `(Visual Displays Slides 29)`. |
| **Scatter Plot** | A bivariate graphical display where $(X, Y)$ coordinate points represent paired continuous measurements across two variables `(Visual Displays Slides 45, 76)`. |
| **Box Plot** | A distributional display representing a continuous y-axis variable across quartiles, where the central box encapsulates the middle 50% (25th to 75th percentiles) across nominal x-axis groups `(Visual Displays Slides 82–84)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Quantitative Dataset"] --> B{"Data Type & Measurement Scale"}
    
    B -->|"Discrete / Nominal X-Axis <br/> Quantitative Y-Axis"| C["Bar Chart"]
    B -->|"Continuous / Quantitative X-Axis <br/> (e.g., Time) & Quantitative Y"| D["Line Chart"]
    B -->|"Bivariate Continuous <br/> Interval/Ratio X & Y Variables"| E["Scatter Plot"]
    B -->|"Nominal X-Axis <br/> Continuous Quartile Y-Axis"| F["Box Plot"]
    
    C --> G["Check for Misleading Elements: <br/> Ensure Equal Bar Widths & Non-Truncated Axes"]
    D --> G
    E --> G
    F --> G
```

---

## 4. Quantitative & Statistical Formalism

*   **Proportion Calculation:**
    $$p = \frac{f}{N}$$
    *Where $f$ represents the absolute frequency of a specific outcome and $N$ represents the total sample size.*

*   **Class Interval Range Determination:**
    $$\text{Range} = \text{Maximum Value} - \text{Minimum Value}$$
    $$\text{Approximate Interval Width} = \frac{\text{Range}}{\text{Desired Number of Intervals (~10)}}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Chart Selection for Seasonal Data
> A researcher has collected data on people’s liking for different fruits (apples, oranges, pineapples) across different months of the year. She wants to graph the changes in average rating for each fruit across these months. What type of chart is most appropriate?
> A. A bar chart
> B. A line chart
> C. Either a line chart or bar chart
>
> > [!faq]- Click to reveal solution
> > **Answer:** B. A line chart
> > **Explanation:** Line charts are best used when the x-axis variable is continuous and quantitative (such as time/months) and the y-axis is quantitative, allowing the visualization of changes and trends across sequential time points. Bar charts are preferred when the x-axis is purely nominal and unordered.

---

> [!question] Drill 2: Grouped Frequency Distributions and Data Loss
> A researcher decides to convert a detailed dataset of 100 student exam scores into a grouped frequency distribution table with 5 class intervals instead of keeping raw individual scores. What statistical term describes this methodological operation, and what is its primary consequence?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This operation is known as a **destructive transformation**.
> > **Explanation:** Grouping raw scores into binned ranges is termed destructive because the precise underlying raw values of each observation are permanently lost in favor of aggregate interval counts.

---

> [!question] Drill 3: Identifying Misleading Graph Mechanics
> A company publishes a bar chart showing a massive visual difference in quarterly profits between Product A and Product B. Upon closer inspection, the bars have drastically different widths (Product A's bar is three times wider than Product B's), and the y-axis starts at $500,000 instead of $0. What specific visualization flaws are present here?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The graph suffers from both a **volume trick** and an **axis truncation trick**.
> > **Explanation:** Varying bar widths add artificial visual volume that exaggerates group differences (bars must always be of equal width). Furthermore, omitting the lower end of the y-axis (not starting at zero) visually distorts the relative magnitude of the difference between the two products.