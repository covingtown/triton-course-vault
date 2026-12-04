# COGS 108 — Lecture 12: Classification Algorithms

> [!abstract] Executive Summary & Scope
> This lecture study guide covers machine learning paradigms focusing on classification algorithms, linear versus non-linear decision boundaries, decision trees, unsupervised learning techniques (clustering and dimensionality reduction), deep learning architectures (CNNs and Transformers), and precise machine learning terminology definitions `(Slides 1–32)`. Administrative details have been stripped in accordance with source-grounded active-recall mandates.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Supervised Classification & Regression Fundamentals
- **Prediction Framework**: Machine learning tasks are categorized based on target data types and supervision. Predicting continuous outcomes utilizes regression, whereas categorical target variables require classification `(Slides 2, 20)`.
- **Model Tuning & Evaluation**: Model performance balances underfitting and overfitting during training and validation `(Slide 4)`.

### Classification Algorithms
- **K-Nearest Neighbors (KNN)**: A non-linear instance-based algorithm that classifies data points based on the majority vote of their $k$ nearest neighbors in the feature space `(Slides 5, 12)`.
- **Support Vector Machines (SVM)**: 
  - **Mechanics**: Algorithms that find the optimal hyperplane maximizing the margin $M$ between support data points of different classes `(Slide 7)`.
  - **Formulations**: Divided into **Hard margin** (strictly separating data without allowance for misclassification) and **Soft margin** (permitting a degree of training error for better generalization) `(Slide 8)`.
  - **Kernels**: Linear kernels versus non-linear kernels like the polynomial kernel $\phi(x) = [x_1, x_2, x_1 \cdot x_2 + x_1^2 \cdot x_2^2]$ and Radial Basis Function (RBF) kernels, which project data into higher-dimensional spaces to separate non-linear boundaries `(Slides 7, 9, 10, 12)`.
- **Logistic Regression**: A linear classification algorithm that models the probability of a discrete outcome using a logistic (sigmoid) function `(Slides 11, 12)`.
- **Linear vs. Non-Linear Classifiers**:
  - **Linear Classifiers** (e.g., Logistic Regression, Linear Kernel SVM): Exhibit lower model complexity, lower risk of overfitting, and lower representational power `(Slide 12)`.
  - **Non-Linear Classifiers** (e.g., K-Nearest Neighbors, RBF Kernel SVM): Exhibit higher model complexity, greater risk of overfitting, and higher representational power `(Slide 12)`.

### Decision Trees
- **Human Interpretability**: Decision trees provide transparent machine learning models where each node represents an if-then statement acting as a decision boundary perpendicular to one data axis `(Slide 13)`.
- **Tree Construction**: Nodes are arranged in a hierarchical tree structure determined by an exhaustive search algorithm that tests splits to minimize node impurity after the split `(Slide 13)`.

### Unsupervised Learning
- **Core Divisions**: Divided into **Clustering** for categorical variables and **Dimensionality Reduction** for continuous variables `(Slide 15)`.
- **Dimensionality Reduction Pitfalls**: Modern algorithms (such as t-SNE and UMAP) incorporate hyperparameters that can create illusory patterns or obscure genuine structure if misconfigured `(Slide 17)`.

### Neural Networks & Deep Learning
- **Convolutional Neural Networks (CNNs)**: Specialized deep learning architectures used for computer vision tasks (e.g., object detection, face recognition, style transfer) that automatically learn features, circumventing the need for manual feature engineering `(Slides 24, 26, 27, 28)`.
- **Transformers**: Advanced sequence-modeling architectures utilizing self-attention mechanisms, heavily applied in modern natural language processing and multimodal AI `(Slides 29, 30, 31)`.
- **Training Efficiency**: Much of modern deep learning success relies on semi-supervised pre-training tricks (e.g., masked language modeling like BERT) to bypass the need for massive hand-labeled datasets `(Slide 31)`.

### Machine Learning Terminology Breakdown
- **Model Definition**: Defined strictly as the combination of the algorithm and its hyperparameters `(Slide 32)`.
- **Algorithm vs. Solver**: An algorithm is the mathematical formulation to solve a problem given training data, whereas a solver is the software implementation or numerical approximation of that math `(Slide 32)`.
- **Hyperparameters vs. Parameters**: Hyperparameters are configuration knobs and dials set prior to training that affect how the algorithm learns; parameters are the learned numerical values resulting from optimization on training data `(Slide 32)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **K-Nearest Neighbors (KNN)** | A non-linear instance-based classifier that categorizes a query point based on the majority class label among its $k$ closest neighbors in the feature space `(Slides 5, 12)`. |
| **Support Vector Machine (SVM)** | A classifier that constructs a separating hyperplane maximizing the margin $M$ between support data points of distinct classes, supporting both linear and non-linear kernels `(Slides 7, 8, 9, 10, 12)`. |
| **Polynomial Kernel** | A non-linear mapping function $\phi(x) = [x_1, x_2, x_1 \cdot x_2 + x_1^2 \cdot x_2^2]$ used in SVMs to project low-dimensional features into a higher-dimensional space for linear separation `(Slide 9)`. |
| **Decision Tree** | A human-interpretable machine learning model consisting of hierarchical nodes that execute if-then rules, constructed via exhaustive search algorithms minimizing post-split node impurity `(Slide 13)`. |
| **Dimensionality Reduction** | An unsupervised learning technique applied to continuous variables to project high-dimensional data into lower dimensions, subject to hyperparameter distortions `(Slides 15, 17)`. |
| **Clustering** | An unsupervised learning technique designed to group unlabelled observations based on categorical variables or feature similarity `(Slide 15)`. |
| **Convolutional Neural Network (CNN)** | A deep learning architecture specialized for image and video processing that extracts hierarchical spatial features automatically, eliminating manual feature extraction `(Slides 24, 27)`. |
| **Transformer** | A deep learning architecture leveraging self-attention mechanisms to process sequential and contextual data, underpinning modern language and multimodal models `(Slides 29, 30)`. |
| **Hyperparameters** | Configuration knobs and structural dials set before training that dictate how an algorithm learns; distinct from learned model parameters `(Slide 32)`. |
| **Parameters** | The optimized numerical values (weights and biases) generated as a direct solution to the training optimization problem `(Slide 32)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Machine Learning Frameworks"] --> B["Supervised Learning"]
    A --> C["Unsupervised Learning"]
    
    B --> D["Classification"]
    B --> E["Regression"]
    
    D --> F["Linear Classifiers"]
    D --> G["Non-Linear Classifiers"]
    
    F --> F1["Logistic Regression"]
    F --> F2["Linear Kernel SVM"]
    
    G --> G1["K-Nearest Neighbors"]
    G --> G2["RBF Kernel SVM"]
    G --> G3["Decision Trees"]
    
    C --> H["Clustering (Categorical)"]
    C --> I["Dimensionality Reduction (Continuous)"]
    
    I --> I1["t-SNE / UMAP"]
    
    A --> J["Deep Learning Architectures"]
    J --> J1["Convolutional Neural Networks (CNNs)"]
    J --> J2["Transformers"]
```

---

## 4. Quantitative & Statistical Formalism

- **Support Vector Machine Margin Geometry**:
  $$\mathbf{w}^T \mathbf{x} = +1$$
  $$\mathbf{w}^T \mathbf{x} = 0$$
  $$\mathbf{w}^T \mathbf{x} = -1$$
  *(Where $\mathbf{w}$ represents the normal vector to the hyperplane, $\mathbf{x}$ represents input feature vectors, and the margins are defined by planes at $+1$ and $-1$ relative to the decision boundary $\mathbf{w}^T \mathbf{x} = 0$)* `(Slide 7)`

- **Polynomial Kernel Mapping**:
  $$\phi(\mathbf{x}) = [x_1, x_2, x_1 \cdot x_2 + x_1^2 \cdot x_2^2]$$
  *(Where input features $x_1, x_2$ are mapped into a higher-order polynomial feature space)* `(Slide 9)`

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Machine Learning Paradigm Selection
> You are tasked with building a model to predict a person's emotional state from an facial image. Which machine learning approach and task type best describes this problem?
> 
> A. Supervised, Regression  
> B. Supervised, Classification  
> C. Unsupervised, Dimensionality reduction  
> D. Unsupervised, Clustering  
> 
> > [!faq]- Click to reveal solution
> > **Answer:** B. Supervised, Classification
> > **Explanation:** Predicting discrete categories (such as distinct emotion labels: happy, sad, angry) from image inputs using labeled data requires a supervised classification approach `(Slides 20, 27, 28)`. Regression predicts continuous numerical values, whereas unsupervised methods do not utilize target labels.

---

> [!question] Drill 2: Hyperparameters vs. Parameters
> During model training, what is the fundamental distinction between hyperparameters and parameters?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Hyperparameters are configuration knobs and dials set prior to training that dictate how an algorithm learns (including the choice of solver), whereas parameters are the optimized numerical values resulting from solving the training optimization problem on the data `(Slide 32)`.

---

> [!question] Drill 3: Decision Tree Construction
> How do decision trees determine where to place splits across data axes, and why are they considered advantageous in terms of interpretability?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Decision trees determine splits by performing an exhaustive search across data axes for the threshold that minimizes node impurity after the split. They are human-interpretable because each node represents an explicit if-then statement visualizable as a decision boundary perpendicular to a data axis `(Slide 13)`.

---

> [!question] Drill 4: Linear vs. Non-Linear Classifiers
> Compare linear classifiers and non-linear classifiers regarding model complexity and overfitting risk.
> 
> > [!faq]- Click to broader solution
> > **Answer:** Linear classifiers (e.g., logistic regression, linear kernel SVMs) possess lower model complexity, lower representational power, and a reduced risk of overfitting. Conversely, non-linear classifiers (e.g., K-nearest neighbors, RBF kernel SVMs) possess higher complexity, greater representational power, and an increased risk of overfitting `(Slide 12)`.