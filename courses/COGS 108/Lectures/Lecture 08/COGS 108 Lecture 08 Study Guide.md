# COGS 108 — Lecture 08: Correlation and Regression

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the formal foundations of statistical association, correlation, and linear regression models within data science workflows. It contrasts different methodologies for evaluating relationships between variables, detailing Ordinary Least Squares (OLS) regression mechanics, parameter estimation, standard error, confidence intervals, and p-values. Furthermore, the curriculum addresses the core statistical assumptions required for valid linear modeling and explores methodological hazards such as confounding variables and Simpson's paradox (stratification effects) `(Slides 1–55)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Association, Correlation, and Regression Taxonomies
* **Core Analytical Categories:** Data analysis workflows evaluate associations between variables through four primary methodological branches `(Slides 1–2)`:
  * **Comparison of Means / Association:** Evaluates differences or relationships using Pearson correlation, Spearman correlation, or chi-square tests `(Slide 2)`.
  * **Difference in Means Between Variables:** Evaluates group differences via t-tests and Analysis of Variance (ANOVA) `(Slide 2)`.
  * **Regression:** Determines whether a change in one variable predicts a change in another (e.g., simple linear regression, multiple regression) `(Slide 2)`.
  * **Non-Parametric Tests:** Applied when parametric assumptions fail (e.g., Wilcoxon rank-sum test, Wilcoxon sign-rank test, sign test) `(Slide 2)`.
* **Linear Regression Mechanics:** Models the relationship between an independent variable ($x$) and a dependent variable ($y$) by fitting a mathematical model (best-fitting line) to the data space `(Slides 3–8)`:
  * **Mathematical Formulation:** Models generate predicted values $\hat{y} = f(x)$ to represent empirical situations `(Slides 7–8)`.
  * **Effect Size ($\beta$):** The magnitude of the relationship is quantified by the slope of the regression line ($\beta$) `(Slides 12–14)`:
    * $\beta = 0$ indicates no linear relationship `(Slide 13)`.
    * Positive $\beta$ indicates that increases in $x$ correspond to increases in $y$ `(Slide 14)`.
    * Negative $\beta$ indicates that increases in $x$ correspond to decreases in $y$ `(Slide 14)`.

### Ordinary Least Squares (OLS) Algorithm & Alternatives
* **Ordinary Least Squares (OLS) Properties:** OLS is a prominent regression algorithm with specific constraints `(Slide 6)`:
  * Minimizes the Residual Sum of Squares (RSS): 
    $$\text{RSS} = \sum_{k=1}^{n} (f(x_k) - y_k)^2$$ `(Slide 6)`
  * **Vertical Residuals:** OLS residuals are strictly **vertical** ($y$-axis deviations), which mathematically implies that $x$ is designated to predict $y$ `(Slide 6)`.
  * **Squared Penalty:** Residuals are squared, meaning extreme outliers exert a disproportionately large influence on the model fit `(Slide 6)`:
    * Contrasts with **Total Least Squares (TLS)**, which utilizes perpendicular distances instead of vertical offsets `(Slide 6)`.
    * Contrasts with **Least Absolute Deviations (LAD / $L_1$ loss)**, which substitutes absolute values for squared residuals to minimize outlier sensitivity `(Slide 6)`.

### Statistical Inference: Standard Error, Confidence Intervals, and p-values
* **Standard Error of the Estimate:** 
  * Quantifies the uncertainty around the regression estimate; standard error ($\text{SE}$) is calculated as standard deviation divided by the square root of sample size ($\text{SE} = \frac{SD}{\sqrt{n}}$) `(Slide 10)`:
    $$\text{SE} = \frac{\sigma}{\sqrt{n}}$$
  * The closer data points cluster around the regression line, the smaller the standard error and the higher the certainty in the estimate `(Slide 10)`.
  * Standard error is expressed in the exact units of the $y$-axis `(Slide 19)`.
* **Confidence Intervals:** 
  * The 95% confidence interval is calculated as $\beta \pm 1.96 \times \text{SE}$ `(Slide 19, 22)`.
  * Represents a range of values calculated from sample statistics containing the true population parameter with a specified probability `(Slide 21)`.
* **p-values:** 
  * Defined as the probability of obtaining observed results (or more extreme results) by chance alone, taking into account both the effect size ($\beta$) and standard error ($\text{SE}$) `(Slide 20)`.
  * A threshold of $p < 0.05$ indicates statistical significance, confirmed when the 95% confidence interval excludes zero (or equivalently, when the confidence interval does not encompass a horizontal slope line) `(Slide 22)`.

### Assumptions of Linear Regression
* **Core Assumptions:** Valid inference using linear regression requires satisfying five central assumptions `(Slides 23, 37)`:
  1. **Linear Relationship:** The true underlying relationship between variables must be linear; non-linear patterns (such as quadratic temperature changes over time) violate this requirement `(Slides 23–24)`.
  2. **Multivariate Normality:** Error terms and joint distributions must follow a multivariate normal probability distribution `(Slides 23, 25)`.
  3. **No Multicollinearity:** Independent variables in multiple regression must not be excessively correlated with one another `(Slides 23, 28)`.
  4. **No Autocorrelation:** Observations must be independent of one another; autocorrelation occurs when sequential data points depend on prior states (e.g., daily financial stock price returns calculated as $\ln(\text{price}_t / \text{price}_{t-1})$) `(Slides 23, 29)`.
  5. **Homoscedasticity:** Variance of residuals must be constant across all levels of the independent variable; heteroscedasticity occurs when dispersion increases or decreases systematically across the $x$-axis `(Slides 23, 30)`.

### Confounding Variables and Stratification
* **Confounding Biases:** 
  * Occurs when an unmeasured third variable influences both the independent and dependent variables, generating spurious associations (e.g., shoe size correlating with literacy due to the confounding effect of age) `(Slides 46–50)`.
  * Example: Observed increases in crime rates alongside increased popsicle sales are confounded by an external variable: **temperature** `(Slide 51)`.
  * Ignoring confounders leads to incorrect scientific conclusions; researchers must plan ahead or control for confounders within multivariate models `(Slide 52)`.
* **Stratification:** 
  * Subdividing data samples to control for confounding factors `(Slides 53–55)`.
  * Empirical medical case studies demonstrate that unstratified patient outcomes can suggest adverse treatment efficacy (e.g., vertebroplasty appearing worse for subsequent vertebral fractures), whereas stratifying by baseline risk factors (such as smoking status) reveals true equivalence in re-fracture risk `(Slides 53–55)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Ordinary Least Squares (OLS)** | A regression algorithm that minimizes the Residual Sum of Squares (RSS) using vertical distance residuals. Outliers heavily influence the model due to squared error penalties `(Slide 6)`. |
| **Residual Sum of Squares (RSS)** | The sum of squared vertical differences between empirical data points ($y_k$) and model predictions ($f(x_k)$): $\text{RSS} = \sum_{k=1}^{n} (f(x_k) - y_k)^2$ `(Slide 6)`. |
| **Effect Size ($\beta$)** | The slope of the regression line quantifying the magnitude of change in the dependent variable per unit change in the independent variable `(Slides 12–14, 16)`. |
| **Standard Error (SE)** | The standard deviation of an estimate divided by the square root of sample size ($\text{SE} = \frac{SD}{\sqrt{n}}$). Quantifies estimation uncertainty in the units of the $y$-axis `(Slides 10, 19)`. |
| **Confidence Interval (95% CI)** | A range of values ($\beta \pm 1.96 \times \text{SE}$) derived from sample statistics expected to capture the true population parameter at a 95% probability level `(Slides 19, 21–22)`. |
| **p-value** | The probability of observing empirical results as or more extreme than recorded, assuming the null hypothesis is true, calculated using effect size and standard error `(Slide 20)`. |
| **Multicollinearity** | A regression assumption violation where independent variables in a multiple regression model exhibit excessive inter-correlation `(Slide 28)`. |
| **Autocorrelation** | A violation occurring when sequential observations are not statistically independent of one another, commonly observed in time-series and financial data `(Slide 29)`. |
| **Homoscedasticity** | The assumption that residual variance is uniform across all values of the independent variable. Heteroscedasticity displays unequal spread `(Slide 30)`. |
| **Confounding Variable** | An extraneous third variable that correlates with both the independent and dependent variables, creating false causal or associative inferences `(Slides 49–51)`. |
| **Stratification** | The partitioning of a sample into distinct subgroups or strata to control for confounding variables and reveal true underlying effects `(Slides 53–55)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Statistical Analysis Selection"] --> B["Comparison / Difference in Means"]
    A --> C["Non-Parametric Tests"]
    A --> D["Regression Modeling"]
    
    D --> E["Simple Linear Regression"]
    D --> F["Multiple Linear Regression"]
    
    E --> G["Model Fitting via OLS"]
    G --> H["Minimize Vertical RSS"]
    H --> I["Evaluate Effect Size Beta & Standard Error"]
    
    I --> J{"Verify Model Assumptions"}
    J -->|"Linearity & Normality Met"| K["Calculate p-values & 95% Confidence Intervals"]
    J -->|"Violations Present"| L["Address Multicollinearity, Autocorrelation, Heteroscedasticity"]
    
    K --> M["Check for Confounding Variables"]
    M -->|"Confounders Detected"| N["Apply Stratification or Multivariate Controls"]
```

---

## 4. Quantitative & Statistical Formalism

* **Ordinary Least Squares Residual Sum of Squares (RSS):**
  $$\text{RSS} = \sum_{k=1}^{n} (f(x_k) - y_k)^2$$ `(Slide 6)`

* **Standard Error of the Estimate:**
  $$\text{SE} = \frac{\sigma}{\sqrt{n}}$$ `(Slide 10)`

* **95% Confidence Interval Calculation:**
  $$\text{CI}_{95\%} = \beta \pm 1.96 \times \text{SE}$$ `(Slides 19, 22)`

* **Log Return Autocorrelation Formula:**
  $$\text{Return}_t = \ln\left(\frac{\text{price}_t}{\text{price}_{t-1}}\right)$$ `(Slide 29)`

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: OLS Regression Mechanics
> In Ordinary Least Squares (OLS) regression, why do residuals use vertical distance rather than perpendicular distance, and what is the consequence of squaring these residuals?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > OLS uses vertical distance ($y$-axis deviation) exclusively, which mathematically implies that the independent variable ($x$) is designated to predict the dependent variable ($y$). Squaring the residuals penalizes larger errors disproportionately, meaning that outliers exert a massive influence on the final placement of the best-fitting regression line `(Slide 6)`.

---

> [!question] Drill 2: Interpreting Effect Size and Standard Error
> A researcher fits a linear regression model examining Poverty Percentage ($x$) and Birth Rate ($y$). The regression yields an effect size $\beta = 2.03$ with a standard error $\text{SE} = 0.3$. What is the direct interpretation of $\beta$, and how is statistical confidence evaluated?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Effect Size Interpretation:** For every 1% increase in Poverty Percentage, the birth rate is expected to increase by 2.03 units `(Slide 17)`.
> > * **Confidence Evaluation:** Confidence is evaluated using the standard error and the 95% confidence interval ($\beta \pm 1.96 \times \text{SE} \rightarrow 2.03 \pm 0.3 \times 1.96$). Because the resulting confidence interval does not span zero, and $p = 0.00074 < 0.05$, the relationship is statistically significant `(Slide 19, 22)`.

---

> [!question] Drill 3: Regression Assumptions & Violations
> Which of the following conditions violates the core assumptions required for standard linear regression?
> A) Residual variance remains constant across all values of the independent variable.
> B) Daily stock prices exhibit high dependency on the previous day's closing price.
> C) The relationship between $x$ and $y$ forms a straight line.
> D) Error terms follow a multivariate normal distribution.
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > **Correct Option:** **B**
> > **Explanation:** Option B describes *autocorrelation* (observations are not independent of one another), which directly violates regression assumption #4 `(Slide 23, 29)`. Options A, C, and D describe homoscedasticity, linearity, and multivariate normality—all of which are valid requirements, not violations `(Slide 23)`.

---

> [!question] Drill 4: Confounding and Stratification
> An observational dataset indicates a strong positive correlation between increased ice cream sales and higher rates of drowning incidents. What statistical mechanism explains this relationship, and how can researchers resolve it?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > This is driven by a **confounding variable**—specifically, ambient temperature (summer weather). Temperature drives both increased ice cream consumption and higher rates of swimming (leading to drowning). Researchers can resolve this by planning ahead, incorporating temperature as a covariate in a multiple regression model, or using **stratification** to analyze data within specific temperature strata `(Slides 52–55)`.