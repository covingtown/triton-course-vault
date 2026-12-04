# COGS 108 — Lecture 13: Model Assessment Metrics

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the foundational frameworks of model assessment and selection within machine learning and data science pipelines. It addresses the mathematical and conceptual differences between continuous and categorical variable prediction errors, details the severe limitations of standard accuracy metrics under class imbalance, and breaks down the components of the confusion matrix (TP, FP, FN, TN) along with derived performance metrics (Accuracy, Recall/Sensitivity, Specificity, Precision/PPV, and ROC-AUC). Finally, the lecture analyzes model selection strategies, hyperparameter tuning ($k$-NN, SVM, decision trees), the dangers of data leakage, and the fundamental tradeoff between model complexity, dataset size, and generalization performance.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Continuous Variable Prediction & Error Mechanics
- **Squared Error Formulation**: Used in continuous variable prediction. It is computationally simpler and maintains the same units as the target variable $y$ `(Slides 4–5)`.
- **Outlier Sensitivity**: A small number of outliers can lead to a massive increase in squared errors, even when all other predictions are highly accurate `(Slides 4–5)`.
- **Alternative Weighting**: If the objective is to prioritize the majority of typical errors while downweighting or ignoring extreme outliers, alternative loss formulations or robust metrics must be considered `(Slide 6)`.

### Categorical Variable Prediction & The Failure of Accuracy
- **Class Imbalance Trap**: Standard accuracy can severely mislead model evaluation when classes are heavily imbalanced `(Slide 8)`. 
- **Cancer Detection Paradigm**: Consider a population where 1 in 1,000 individuals actually has cancer (0.1% base rate). If a naive prediction algorithm misdiagnoses 1% of healthy people, the math dictates that for every 1 true positive patient correctly identified, the algorithm falsely tells 10 healthy individuals they are sick `(Slide 8)`.
- **Confusion Matrix Architecture**: To resolve the blind spots of accuracy, classification performance is mapped across a $2 \times 2$ contingency table comparing predicted versus actual categorical outcomes `(Slides 9–14)`:
  - **True Positive (TP)**: Model predicts positive; actual outcome is positive `(Slide 9)`.
  - **False Positive (FP)**: Model predicts positive; actual outcome is negative `(Slide 9)`.
  - **False Negative (FN)**: Model predicts negative; actual outcome is positive `(Slide 9)`.
  - **True Negative (TN)**: Model predicts negative; actual outcome is negative `(Slide 9)`.

### Derived Classification Metrics
- **Accuracy**: The overall percentage of instances predicted correctly: $\frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}}$ `(Slide 13)`.
- **Recall (Sensitivity)**: Of all actual positive cases, what percentage were correctly predicted to be positive? $\frac{\text{TP}}{\text{TP} + \text{FN}}$ `(Slide 13)`.
- **Specificity**: Of all actual negative cases, what percentage were correctly predicted to be negative? $\frac{\text{TN}}{\text{TN} + \text{FP}}$ `(Slide 13)`.
- **Precision (Positive Predictive Value - PPV)**: Of all instances predicted to be positive, what percentage were actually positive? $\frac{\text{TP}}{\text{TP} + \text{FP}}$ `(Slide 13)`.
- **Receiver Operating Characteristic (ROC-AUC)**: Evaluates trade-offs across classification thresholds, yielding a score ranging from 0 to 1, where a random classifier yields an AUC of 0.5 on balanced data `(Slide 15)`.

### Model Selection, Hyperparameters, and Overfitting
- **Core Objective**: The primary goal in model selection is to **prevent overfitting** `(Slide 16)`.
- **Search Space Components**: Model selection encompasses choosing algorithm types ($k$-NN, linear SVM, neural networks), hyperparameter values, and feature subsets `(Slide 17)`:
  - **$k$-NN Hyperparameter $k$**: Values like $k = 1, 3, 5, 7, 9, 11\dots$ Selected based on dataset dimensions. For example, 300 samples with 10 categories dictates a small $k$, whereas 300,000 samples with 2 categories permits a large $k$ `(Slides 18)`.
  - **SVM Hyperparameter $C$**: Regularization values like $C \in \{0.0001, 0.001, 0.01, 0.1, 1, 10, 100, 1000, 10000\}$. Noisy problems require soft $C$ values ($C < 1$) `(Slide 18)`.
  - **Decision Tree Hyperparameter $\text{max\_depth}$**: Depths like $2, 3, 4, 5, 6, 7\dots$ Note that the number of tree nodes scales exponentially ($2^{\text{max\_depth}}$), representing an exponential progression in complexity `(Slide 18)`.
- **Real-World Impact of Overfitting**: Flawed modeling procedures and careless validation can lead to high error rates in deployed systems (e.g., automated AI systems misclassifying patients in nursing home settings), compounding technical failure with severe ethical consequences `(Slide 19)`.
- **Dataset Size vs. Model Complexity Rules**:
  - **Bigger Datasets + Simpler Models** $\rightarrow$ Optimal generalization and reduced variance `(Slide 20)`.
  - **Smaller Datasets + Complex Models** $\rightarrow$ Extreme risk of overfitting and poor out-of-sample performance `(Slide 23)`.

### Data Partitioning & Information Leakage
- **Information Leakage**: Strict prohibition against leaking information from the training or model selection process into the final test set `(Slide 22)`.
- **Resource Allocation Trade-offs**: Real-world constraints often mean limited data must be split across training, validation, and test sets `(Slide 22)`:
  - **Low Training Data**: Results in poor model fit and high bias `(Slide 22)`.
  - **Low Validation Data**: Results in poor selection of models, features, and hyperparameters `(Slide 22)`.
  - **Low Test Data**: Results in high variance and an unreliable estimate of true generalization performance `(Slide 22)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Squared Error** | A continuous prediction error metric computed as $(y - \hat{y})^2$. It is computationally simple and maintains the units of $y$, but is disproportionately sensitive to extreme outliers. |
| **Class Imbalance** | A classification scenario where one target category heavily outnumbers the other (e.g., 999 healthy vs. 1 sick patient), rendering raw accuracy uninformative. |
| **Confusion Matrix** | A $2 \times 2$ tabular contingency matrix cross-classifying binary predictions against actual ground-truth labels across True Positives, False Positives, False Negatives, and True Negatives. |
| **Recall (Sensitivity)** | The proportion of actual positive instances correctly identified by the model, calculated as $\frac{\text{TP}}{\text{TP} + \text{FN}}$. |
| **Precision (PPV)** | The proportion of predicted positive instances that are truly positive, calculated as $\frac{\text{TP}}{\text{TP} + \text{FP}}$. |
| **Specificity** | The proportion of actual negative instances correctly identified by the model, calculated as $\frac{\text{TN}}{\text{TN} + \text{FP}}$. |
| **ROC-AUC** | A threshold-independent evaluation metric ranging from 0 to 1 measuring discrimination capacity, where a random classifier yields 0.5 on balanced data. |
| **Hyperparameter** | Model configuration variables set prior to training (e.g., $k$ in $k$-NN, $C$ in SVM, $\text{max\_depth}$ in decision trees) tuned via validation datasets. |
| **Information Leakage** | The methodological error of exposing training or model selection procedures to test-set information, leading to overly optimistic generalization estimates. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Dataset"] --> B["Data Partitioning"]
    B -->|"Training Set"| C["Model Fitting & Algorithm Selection"]
    B -->|"Validation Set"| D["Hyperparameter Tuning & Feature Selection"]
    C --> E["Trained Model Candidate"]
    D --> E
    E -->|"Unseen Test Set"| F["Final Assessment & Generalization Metric"]
    
    subgraph "Selection Tradeoffs"
        G["Bigger Datasets"] --> H["Simpler Models"]
        I["Smaller Datasets"] --> J["Complex Models Risk Overfitting"]
    end
```

---

## 4. Quantitative & Statistical Formalism

- **Squared Error (Continuous Prediction)**:
  $$\text{SE} = (y - \hat{y})^2$$

- **Accuracy (Categorical Prediction)**:
  $$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}}$$

- **Recall / Sensitivity**:
  $$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$

- **Precision / Positive Predictive Value (PPV)**:
  $$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$$

- **Specificity**:
  $$\text{Specificity} = \frac{\text{TN}}{\text{TN} + \text{FP}}$$

- **Decision Tree Complexity Growth**:
  $$\text{Number of Nodes} \propto 2^{\text{max\_depth}}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Continuous Error Outlier Sensitivity
> > [!abstract] Question
> > Why might a data scientist choose an alternative to Squared Error when evaluating a continuous variable prediction model on a dataset with extreme outliers?
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** Squared Error squares prediction residuals $((y - \hat{y})^2)$, which disproportionately magnifies the penalty for large errors. Even if a model predicts all typical data points with high accuracy, a tiny fraction of extreme outliers will dominate the overall error score. If the objective is to optimize performance for the majority of standard instances rather than being skewed by anomalous noise, alternative loss formulations should be used.

---

> [!question] Drill 2: The Fallacy of Accuracy Under Class Imbalance
> > [!abstract] Question
> > In a medical screening dataset where 1 in 1,000 patients has a rare disease (0.1% positive class), a naive classifier achieves 99% accuracy by predicting "healthy" for every single patient. Explain why this metric is misleading using confusion matrix mechanics.
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** Raw accuracy is defined as $\frac{\text{TP} + \text{TN}}{\text{Total}}$. Because 999 out of 1,000 patients are healthy, a model predicting all negatives achieves 999 TNs and 0 TPs, yielding an accuracy of $\frac{0 + 999}{1000} = 99.9\%$. However, its **Recall** (Sensitivity) is $0\%$, meaning it fails to catch a single actual disease case. Relying on accuracy masks complete catastrophic failure on the minority class due to severe class imbalance.

---

> [!question] Drill 3: Precision vs. Recall Trade-off Mechanics
> > [!abstract] Question
> > Define Precision and Recall mathematically using Confusion Matrix components, and explain what happens to each if a model's classification threshold is adjusted to predict "positive" much more frequently.
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** 
> > > - **Precision (PPV)** = $\frac{\text{TP}}{\text{TP} + \text{FP}}$
> > > - **Recall (Sensitivity)** = $\frac{\text{TP}}{\text{TP} + \text{FN}}$
> > > 
> > > If the model predicts "positive" more frequently, it will capture more actual positives (increasing $\text{TP}$ and decreasing $\text{FN}$, thereby raising **Recall**). However, it will also flag more false alarms (drastically increasing $\text{FP}$), which decreases **Precision**.

---

> [!question] Drill 4: Hyperparameter Tuning and Overfitting Risk
> > [!abstract] Question
> > When tuning a decision tree's `max_depth` hyperparameter on a small dataset, why does increasing the depth from 3 to 7 drastically increase the risk of overfitting?
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** The number of nodes in a decision tree scales exponentially with depth according to $2^{\text{max\_depth}}$. Moving from depth 3 ($2^3 = 8$ potential terminal leaves) to depth 7 ($2^7 = 128$ potential leaves) exponentially increases model complexity. On a small dataset, this high capacity allows the tree to memorize idiosyncratic noise and peculiarities specific to that exact training sample rather than learning generalizable population patterns.