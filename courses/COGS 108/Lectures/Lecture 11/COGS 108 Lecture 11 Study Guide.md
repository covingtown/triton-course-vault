# COGS 108 — Lecture 11: Machine Learning Overview

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational mechanics of Machine Learning (ML) within data science, contrasting predictive analysis with traditional statistical modeling. While statistical approaches prioritize parameter interpretability and how accurately a model reflects underlying data generation processes, ML approaches prioritize predictive accuracy on unseen data. The core ML recipe requires disciplined **data partitioning** (training, validation, and test sets), rigorous **feature selection** to isolate predictive variables from noise, and careful **model selection** (balancing hyper-parameters and feature subsets). The curriculum surveys two primary learning paradigms—**Supervised Learning** (predicting continuous values via regression or categorical classes via classification) and **Unsupervised Learning** (clustering and dimensionality reduction)—while detailing specific algorithmic architectures including K-Nearest Neighbors (KNN), Support Vector Machines (SVMs) with hard/soft margins and kernel tricks, Logistic Regression, and Decision Trees (Slides 1–36).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Predictive Analysis vs. Statistical Modeling & The ML Recipe
- **Core Definitions & Applied Example:**
  - **Predictive Analysis:** Uses currently available data to generate accurate predictions about future outcomes `(Slides 3–4)`. 
  - **Applied Domain Example:** Detecting credit card fraud by evaluating transaction time, location, and price `(Slide 3)`. Robert Hecht-Neilsen and colleagues pioneered foundational neural network and predictive architectures (such as HNC) `(Slide 3)`.
  - **Methodological Contrast:** Machine learning prioritizes future predictive generalizability (`train -> data -> model -> predict`), whereas traditional statistical approaches prioritize models that accurately reflect the underlying generative process of the system rather than strictly maximizing predictive performance `(Slide 4)`.
- **The Standard ML Pipeline (The Recipe):**
  - The standard engineering workflow requires five sequential stages: `Data Partitioning`, `Feature Selection`, `Model Selection`, `Model Training`, and `Model Assessment` `(Slide 7)`.

### Data Partitioning Architecture & Validation Strategies
- **Three-Way Data Splitting:**
  - **Training Set (50%–80% of total data):** The primary data subset used to build, fit, and train the model `(Slides 9, 12)`.
  - **Validation Set (10%–25% of total data):** Used to fine-tune model hyper-parameters, perform feature selection, and evaluate different model variants to increase prediction accuracy `(Slides 10, 12)`.
  - **Test Set (10%–25% of total data):** Kept strictly isolated during training and hyper-parameter tuning to provide an unbiased final assessment of generalization performance on truly unseen data `(Slides 9, 10, 12)`.
- **Hyper-Parameter Tuning & Model Selection Protocol:**
  - Imagine training an ML model governed by a hyper-parameter $k$ (e.g., in KNN) taking integer values from 1 to 4 `(Slide 11)`.
  - Models for each $k$ value are trained on the training set and evaluated on the validation set. The model maximizing validation performance is selected `(Slide 11)`.
  - To prevent data leakage while maximizing utilization, the selected hyper-parameter is retrained on the combined `training set + validation set`, and final generalization is evaluated exclusively on the test set `(Slide 11)`.
- **Cross-Validation (Low-Data Regimes):**
  - When total data volume is severely limited, standard splitting leaves insufficient training samples. **Cross-validation** utilizes hold-out subsets iteratively, using the mean of the hold-out set performances to estimate true test or validation error without wasting scarce data `(Slide 13)`.

### Feature Selection Mechanics
- **Signal vs. Noise Distinction:**
  - Feature selection identifies and retains variables that exhibit genuine predictive relationships with the target outcome while stripping away irrelevant noise dimensions `(Slides 14–17)`.
  - *Example:* Elephant height data is irrelevant and non-predictive for forecasting US elections, whereas previous election outcomes, voting district demographics, and voter information are highly predictive `(Slides 15–16)`.
- **Correlation vs. Causation:**
  - Variables selected for accurate prediction exploit mathematical associations and statistical regularities between features and targets, but do **not** imply direct causal mechanisms `(Slide 18)`.
- **Combinatorial Feature Selection:**
  - Automated feature selection evaluates different subsets of data columns ($C$, e.g., $C = [1,2], [1,3], [1,4]$) against a validation set, selects the optimal feature subset, and retrains on combined training/validation data before final test assessment `(Slide 19)`.

### Machine Learning Paradigms: Supervised vs. Unsupervised
- **Fundamental Taxonomy:**
  - **Supervised Learning:** The algorithm is provided with labeled examples (`X` paired with ground truth `Y`); the computer learns to map inputs to outputs and classify based on internal properties `(Slide 21)`.
    - **Continuous Variable Prediction (Regression):** Predicting numerical, continuous quantities (e.g., housing prices, temperatures) `(Slides 22–24)`.
    - **Categorical Variable Prediction (Classification):** Predicting discrete class labels or categories (e.g., spam vs. ham, fraud vs. legitimate) `(Slide 22)`.
  - **Unsupervised Learning:** The algorithm receives unlabeled data and must independently discover inherent structures, groupings, or compressed representations.
    - **Clustering:** Grouping unlabelled data into categorical buckets based on feature similarity `(Slide 23)`.
    - **Dimensionality Reduction (Dim Red):** Projecting high-dimensional continuous data into lower-dimensional spaces while preserving variance `(Slide 23)`.

### Model Fitting: Overfitting, Underfitting, and Generalization
- **Model Fit Spectrum:**
  - **Underfitting:** The model is overly simplistic, failing to capture underlying patterns in the training data, leading to high training and test error `(Slide 26)`.
  - **Overfitting:** The model memorizes training data noise and idiosyncratic fluctuations, capturing spurious patterns that fail to generalize to validation and test data `(Slide 26)`.
  - **Best Fit:** Balances model complexity and generalization error, capturing true signal while smoothing over noise `(Slide 26)`.

### Supervised Algorithmic Architectures
- **K-Nearest Neighbors (KNN):**
  - Non-parametric, instance-based learning algorithm that classifies a query point based on the majority vote (classification) or mean value (regression) of its $K$ closest training examples in feature space `(Slide 27)`.
- **Support Vector Machines (SVM):**
  - **Core Objective:** Find the optimal hyperplane that separates classes while maximizing the geometric margin $M$ between support vectors `(Slide 29)`.
  - **Hyperplane Equations:** Defined by $w^T x = 0$ (decision boundary), bounded by margin hyperplanes $w^T x = +1$ and $w^T x = -1$ `(Slide 29)`.
  - **Hard vs. Soft Margins:** Hard margin SVMs strictly prohibit training errors (requires linear separability), whereas soft margin SVMs permit a controlled degree of misclassification to maintain a wider generalizable margin `(Slide 30)`.
  - **Non-Linear Mapping & Kernels:** When data is not linearly separable in input space, a mapping function $\phi(x)$ or polynomial/RBF kernel projects data into higher-dimensional spaces where linear separation becomes possible (e.g., $\phi(x) = [x_1, x_2, x_1 \cdot x_2 + x_1^2 \cdot x_2^2]$) `(Slides 31–32)`.
- **Logistic Regression:**
  - A linear classification algorithm that applies the logistic (sigmoid) function to output a probability score bounded between 0 and 1 for binary class membership `(Slide 33)`.
- **Linear vs. Non-Linear Classifiers Comparison:**
  - **Linear Classifiers (Lower complexity, lower overfitting risk, lower expressive power):** Logistic Regression, Linear Kernel SVM `(Slide 34)`.
  - **Non-Linear Classifiers (Higher complexity, higher overfitting risk, higher expressive power):** K-Nearest Neighbors, RBF Kernel SVM `(Slide 34)`.
- **Decision Trees:**
  - Hierarchical tree structures that recursively partition feature space into rectangular regions based on feature threshold rules, yielding intuitive categorical or continuous predictions `(Slide 35)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Predictive Analysis** | An ML approach using currently available data to train models that forecast future outcomes, prioritizing predictive accuracy over mechanistic interpretation `(Slides 3–4)`. |
| **Data Partitioning** | The systematic splitting of dataset into training (50-80%), validation (10-25%), and test (10-25%) subsets to build models, tune hyper-parameters, and assess generalization `(Slides 9–12)`. |
| **Validation Set** | An isolated data subset used iteratively during model selection and hyper-parameter tuning to optimize feature subsets and model configurations before final testing `(Slides 10, 12)`. |
| **Test Set** | A pristine data subset held out until the final model is fully locked down, used exclusively to evaluate true out-of-sample generalization error `(Slides 9, 12)`. |
| **Cross-Validation** | An iterative evaluation technique used in low-data regimes where data is partitioned repeatedly (hold-out sets), using mean performance to estimate validation/test error `(Slide 13)`. |
| **Feature Selection** | The algorithmic process of identifying and retaining informative variables while removing noisy or irrelevant columns (e.g., rejecting elephant height for election forecasting) `(Slides 14–17)`. |
| **Supervised Learning** | A machine learning paradigm where algorithms learn a mapping function from paired input features ($X$) to ground-truth labels ($Y$) for regression or classification `(Slide 21)`. |
| **Unsupervised Learning** | A machine learning paradigm where algorithms process unlabelled data to discover hidden structure, grouping items via clustering or projecting data via dimensionality reduction `(Slide 23)`. |
| **Overfitting** | A failure mode where a model captures idiosyncratic noise and sampling peculiarities in the training data, resulting in poor generalization on unseen test data `(Slide 26)`. |
| **Underfitting** | A failure mode where an overly simplistic model fails to capture underlying data structures, yielding high error rates across both training and test sets `(Slide 26)`. |
| **Support Vector Machine (SVM)** | A supervised classifier that identifies a decision boundary maximizing the margin $M$ between support data points, utilizing hyperplanes and kernel functions for linear/non-linear separation `(Slides 29–32)`. |
| **Kernel Trick** | A mathematical technique (e.g., polynomial or RBF kernels) mapping lower-dimensional non-linear input data into higher-dimensional feature spaces where linear separation is feasible `(Slides 31–32, 34)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["All Available Data"] --> B["Data Partitioning"]
    B -->|"50-80%"| C["Training Set"]
    B -->|"10-25%"| D["Validation Set"]
    B -->|"10-25%"| E["Test Set (Isolated)"]
    
    C --> F["Feature Selection & Model Training"]
    D -->|"Hyper-parameter Tuning & Model Selection"| F
    
    F -->|"Optimal Model Config"| G["Retrain on Training + Validation Data"]
    E -->|"Unbiased Final Evaluation"| H["Generalization Assessment"]
    G --> H
    
    H --> I{"Model Paradigm Selection"}
    I -->|"Labeled Data"| J["Supervised Learning"]
    I -->|"Unlabeled Data"| K["Unsupervised Learning"]
    
    J -->|"Continuous Target"| L["Regression (e.g., Linear, Continuous)"]
    J -->|"Categorical Target"| M["Classification (e.g., KNN, SVM, Logistic, Decision Trees)"]
    
    K -->|"Categorical Grouping"| N["Clustering"]
    K -->|"Continuous Compression"| O["Dimensionality Reduction"]
```

---

## 4. Quantitative & Statistical Formalism

- **Support Vector Machine Margin & Hyperplane Equations:**
  - Decision Boundary Hyperplane:
    $$w^T x = 0$$
  - Positive Margin Boundary:
    $$w^T x = +1$$
  - Negative Margin Boundary:
    $$w^T x = -1$$
    *(where $w$ represents the weight vector normal to the hyperplane and $x$ represents feature vectors of support data points maximizing margin $M$) `(Slide 29)`.*

- **Polynomial Kernel Mapping Function:**
  - General feature space transformation mapping input vectors $x$ into higher-dimensional representations:
    $$\phi(x) = [x_1, x_2, x_1 \cdot x_2 + x_1^2 \cdot x_2^2]$$
    *(allowing linear classifiers to separate complex, non-linear distributions)* `(Slide 31)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Data Partitioning and Leakage Prevention
> A data science team trains an SVM classifier with a hyper-parameter $k$ using all available data to tune the model, and then evaluates final test accuracy on that same dataset. What fundamental methodological error has been committed, and how does proper data partitioning resolve it?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The team committed data leakage by evaluating model performance on the same data used for training and hyper-parameter tuning. This results in overly optimistic performance estimates because the model has memorized specifics of the evaluation data. 
> > 
> > Proper resolution requires strict **data partitioning**: splitting data into a **Training Set** (50–80%) to build models, a **Validation Set** (10–25%) to select hyper-parameters, and a pristine **Test Set** (10–25%) held out entirely until the final model is locked down to evaluate true generalization `(Slides 9–12)`.

---

> [!question] Drill 2: Feature Selection Logic
> A researcher working on political forecasting includes "average daily elephant height per county" as a predictor variable in their machine learning model. After training, the model performs poorly. Based on lecture principles, why did this happen, and what role does feature selection play?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Elephant height data is entirely non-predictive noise regarding US elections `(Slide 15)`. Including irrelevant features increases model complexity and susceptibility to overfitting. **Feature selection** is the critical pipeline step that determines which variables possess genuine predictive relationships with the target outcome and strips away non-informative noise dimensions before training `(Slides 14–17)`.

---

> [!question] Drill 3: Supervised vs. Unsupervised Learning Taxonomy
> A data scientist receives an unlabelled dataset containing millions of customer web-browsing logs and is asked to segment the users into distinct behavioral cohorts without predefined target labels. Which machine learning paradigm and specific sub-approach should be deployed?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The data scientist must deploy an **Unsupervised Learning** approach, specifically **Clustering** `(Slide 23)`. Because the data lacks ground-truth categorical labels ($Y$), supervised methods cannot be used; instead, unsupervised clustering algorithms discover inherent similarities and groupings based strictly on feature properties within the unlabelled data `(Slides 21, 23)`.

---

> [!question] Drill 4: Linear vs. Non-Linear Classifiers
> Compare Logistic Regression and K-Nearest Neighbors (KNN) in terms of model complexity, overfitting risk, and expressive power based on classifier types.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Logistic Regression** is a **Linear Classifier** characterized by lower model complexity, lower risk of overfitting, and lower expressive power (it can only separate classes using a linear decision boundary) `(Slide 34)`.
> > - **K-Nearest Neighbors (KNN)** is a **Non-Linear Classifier** characterized by higher model complexity, higher risk of overfitting, and higher expressive power (it can carve complex, highly non-linear decision boundaries around localized data points) `(Slide 34)`.