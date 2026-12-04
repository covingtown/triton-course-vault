# COGS 118B — Lecture 01: Introduction to Machine Learning

> [!abstract] Executive Summary & Scope
> This lecture establishes the foundational framework for machine learning (ML) within cognitive science and artificial intelligence, drawing from an interdisciplinary intersection of linear algebra, statistics, probability theory, graph theory, information theory, computer science, game theory, analytical geometry, and domain expertise `(Slides 8)`. It formally defines machine learning through the metric of performance improvement via experience `(Slides 7)`. The curriculum is bifurcated into two foundational paradigms: **Supervised (Discriminant) Models** for classifying data on tasks humans can execute manually, and **Unsupervised (Generative) Models** for understanding data, detecting anomalies, and extracting hidden structures `(Slides 11, 14)`. Key methodological pillars introduced include Maximum Likelihood Estimation (MLE), the Expectation-Maximization (EM) algorithm, K-Means and Hierarchical Clustering, Principal Component Analysis (PCA), Bayesian networks, and optimization techniques such as Gradient Descent and Genetic Algorithms `(Slides 3, 4, 15, 23)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations and Definition of Machine Learning
* **Operational Definition of Learning**: A system or agent is classified as learning if and only if it improves its operational performance metric as a function of acquired experience `(Slides 7)`.
* **The Interdisciplinary Ecosystem**: Machine learning does not exist in a vacuum; it sits at the synthesis of multiple mathematical and computational disciplines `(Slides 8)`:
  * *Linear Algebra & Analytical Geometry*: Representing multidimensional data, transformations, and vector spaces.
  * *Probability & Statistics / Information Theory*: Managing uncertainty, quantifying entropy, modeling distributions, and parameter estimation.
  * *Graph Theory & Computer Science*: Structuring relational data (e.g., Bayesian networks) and implementing efficient algorithms.
  * *Game Theory & Domain Expertise*: Providing optimization frameworks and framing real-world constraints.

### Core Paradigms: Discriminative vs. Generative Models
* **Supervised Learning (Discriminant Models)** `(Slides 11, 14)`:
  * *Target Tasks*: Automation of tasks that humans can execute natively (e.g., manual labeling, classification), designed to save labor and increase throughput.
  * *Empirical Examples*: Binary and multi-class classification (e.g., spam filtering into "Spam" vs. "Not Spam", identifying spoken languages from acoustic streams, facial expression recognition, and biological species classification based on physical morphometric features).
  * *Exemplar Protocol*: Utilizing a database of 20,000 human-labeled handwritten digit images to train an automated classifier that maps pixel matrices to numeric class labels `(Slides 17, 18)`.
* **Unsupervised Learning (Generative Models)** `(Slides 11, 14)`:
  * *Target Tasks*: Discovery of hidden structural properties in data that humans cannot readily perceive or process manually (e.g., generating new insights, modeling underlying data distributions).
  * *Empirical Examples*: Anomaly detection, calculating the joint or conditional probability of complex real-world scenarios, predicting future outcomes, and imputing missing data.
  * *Exemplar Protocol*: Leveraging the same 20,000 handwritten digit images without supervision to model the underlying generative distribution, enabling the system to synthesize (regenerate) novel, prototypical instances of digits (e.g., generating synthetic matrices of a digit '2' or '5') `(Slides 19, 20)`.

### Applied Domains and Case Studies
* **Agricultural Automation**: 
  * *Blue River Technologies*: Employing real-time machine vision and discriminative models to differentiate agricultural crop plant saplings from weed species for targeted herbicide application `(Slides 9, 10)`.
  * *Root AI*: Utilizing computer vision and robotic manipulation to identify and selectively pick ripe tomatoes based on visual ripeness features `(Slides 10)`.
* **Industrial & Cognitive Applications**: Speaker and language identification from acoustic streams, customer lifetime value (CLV) evaluation, video stream object recognition, medical disease diagnosis from symptom vectors, and stock portfolio adjustment via sentiment analysis and clustering `(Slides 9)`.

### Probabilistic Modeling and Bayesian Frameworks
* **Naïve Bayes and Tabular Data**: Demonstrated via structured tabular datasets (e.g., the canonical "Fishing Data" containing categorical and numerical predictors such as Outlook, Water Temperature, Pollutants in Water, Wind, and the binary target Fish Present) `(Slides 21)`.
* **Bayesian Networks**: 
  * *Definition*: Probabilistic graphical models that represent a set of random variables and their conditional dependencies via a Directed Acyclic Graph (DAG) paired with conditional probability tables (CPTs) `(Slides 23, 24)`.
  * *Workflow*: Constructing qualitative network topology using expert domain knowledge (e.g., modeling causal pathways among *Temperature*, *Depth*, *Light*, *Food Source*, *Corals*, and *Fish Present*) and subsequently learning/refining exact parameters `(Slides 23)`.
  * *Inference*: Answering complex query probabilities, such as determining $P(\text{Fish Present} \mid \text{Shallow}, \text{Cold}, \text{Corals})$ `(Slides 23)`. Applied across specialized diagnostic domains, such as Liver Disorder Diagnostic Bayesian Networks `(Slides 25)`.
* **Philosophical Foundations: Bayesian vs. Frequentist**:
  * *Frequentist Paradigm*: Emphasizes objective probability as limiting relative frequencies; famously aligned with Sherlock Holmes' dictum: *"I have no data yet. It is a capital mistake to theorize before one has data"* `(Slides 26)`.
  * *Bayesian Paradigm*: Incorporates subjective prior beliefs updated iteratively with observed data via Bayes' theorem; aligned with modern data-society perspectives where intuition and prior structuring compound in value amid massive data streams `(Slides 26)`.
* **Evolution of Probabilistic Architectures**: Complex Bayesian networks have largely been supplemented or replaced in high-dimensional tasks by deep learning algorithms, though foundational principles persist in unsupervised modeling and latent variable techniques like the Expectation-Maximization (EM) algorithm `(Slides 27)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Machine Learning** | An algorithmic system is said to learn if its operational performance metric improves as a direct function of accumulated experience `(Slides 7)`. |
| **Supervised Learning (Discriminant Models)** | Modeling conditional probability distributions $P(Y \mid X)$ to map input features $X$ to discrete or continuous labels $Y$, automating tasks humans can perform manually (e.g., classification, spam filtering) `(Slides 11, 14)`. |
| **Unsupervised Learning (Generative Models)** | Modeling joint probability distributions $P(X)$ or underlying data generation processes without human-provided labels, facilitating anomaly detection, data imputation, and synthetic generation `(Slides 11, 14)`. |
| **Gradient Descent** | An iterative first-order optimization algorithm utilized to locate the local or global minimum of an objective loss function by taking steps proportional to the negative of the gradient `(Slides 15)`. |
| **Genetic Algorithms** | Metaheuristic optimization techniques inspired by natural selection, utilizing evolutionary operators such as mutation, crossover, and selection to iteratively improve candidate solutions `(Slides 15)`. |
| **Bayesian Network** | A probabilistic graphical model comprising a Directed Acyclic Graph (DAG) representing conditional independencies among random variables, coupled with explicit Conditional Probability Tables (CPTs) `(Slides 23, 24)`. |
| **Expectation-Maximization (EM) Algorithm** | An iterative optimization method used to find maximum likelihood or maximum a posteriori (MAP) estimates of parameters in probabilistic models involving unobserved latent variables `(Slides 3, 27)`. |
| **Principal Component Analysis (PCA)** | An unsupervised linear dimensionality reduction technique that transforms correlated variables into a smaller set of orthogonal axes (principal components) that maximize variance `(Slides 3, 4)`. |
| **K-Means Clustering** | An iterative unsupervised partitioning algorithm that divides $n$ observations into $K$ clusters in which each observation belongs to the cluster with the nearest mean (centroid) `(Slides 3, 4)`. |
| **Hierarchical Clustering** | An unsupervised clustering algorithm that builds a hierarchy of clusters either via an agglomerative (bottom-up) or divisive (top-down) linkage trajectory `(Slides 3, 4)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Input Data"] --> B["Machine Learning Architecture"]
    B --> C["Supervised Learning / Discriminant Models"]
    B --> D["Unsupervised Learning / Generative Models"]
    
    C --> C1["Tasks Humans Can Do Manually"]
    C1 --> C2["Classification & Labeling"]
    C1 --> C3["Examples: Spam Filters, Digit Classifiers, Speech Recognition"]
    
    D --> D1["Tasks Beyond Direct Human Execution"]
    D1 --> D2["Understanding & Generation"]
    D1 --> D3["Examples: Synthetic Data Generation, Anomaly Detection, Clustering"]
    
    E["Optimization & Mathematical Engines"] --> E1["Gradient Descent"]
    E --> E2["Genetic Algorithms"]
    E --> E3["Expectation-Maximization Algorithm"]
    E --> E4["Bayesian Networks & MLE"]
```

---

## 4. Quantitative & Statistical Formalism

*No explicit mathematical equations or statistical formulas were presented on the slides for Lecture 01; mathematical mechanics (such as Maximum Likelihood Estimation, Bayesian updating rules, and EM derivations) are scheduled for subsequent lectures in the curriculum.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Defining Machine Learning
> According to the foundational definitions introduced in Lecture 01, under what precise condition is a computational system classified as "learning"?
>
> > [!faq]- Click to reveal solution
> > **Answer:** A system is classified as learning if and only if it **improves its performance with experience** `(Slides 7)`. This operational definition serves as the core criterion distinguishing adaptive computational models from static, hard-coded software routines.

---

> [!question] Drill 2: Supervised vs. Unsupervised Taxonomy
> An engineer is designing an automated system to scan historical financial transaction logs and flag rare, previously unseen patterns of fraudulent activity without any prior human-labeled examples of fraud. Which broad machine learning category does this task fall under, and what is its formal classification?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This task falls under **Unsupervised Learning (Generative Models)** `(Slides 11, 14)`. Specifically, detecting anomalies and finding hidden structures in unlabeled data represents the "Understanding Data" paradigm, contrasting with supervised discriminative models which require human-labeled training targets for tasks humans can perform manually.

---

> [!question] Drill 3: Bayesian Networks and Structural Mechanics
> A researcher is building a diagnostic decision support system for liver disorders. They map out causal relationships among physiological variables using expert knowledge and populate the network with conditional probability tables. What are the two core components that constitute a complete Bayesian Network?
>
> > [!faq]- Click to reveal solution
> > **Answer:** A complete Bayesian Network consists of **the Graph** (a Directed Acyclic Graph representing qualitative conditional dependencies) and **the Probability Tables (Conditional Probability Tables / CPTs)** containing the quantitative parameters for the nodes `(Slides 23, 24)`.