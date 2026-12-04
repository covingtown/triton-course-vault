# COGS 150 — Lecture 01: LLMs and Cognitive Science & History of Neural Networks

> [!abstract] Executive Summary & Scope
> This study guide synthesizes the foundational concepts introduced in COGS 150 Lecture 01 and Krogh (2008), establishing the intersection of Large Language Models (LLMs), cognitive science, and artificial neural networks. An LLM is defined as a multi-layered neural network with billions or trillions of parameters trained on massive text corpora using next-token or masked-token prediction paradigms `(Slides 14, 16)`. The curriculum traces historical paradigms of the mind—from behaviorism (stimulus-response associations) to cognitivism (mental representations and rules) `(Slides 37–40)`—and maps David Marr’s four levels of analysis to cognitive systems `(Slide 42)`. Furthermore, the guide details the historical arc of artificial neural networks: starting with the McCulloch-Pitts binary threshold neuron (1943) `(Slides 44–66)`, Frank Rosenblatt's Perceptron and the introduction of learning rules `(Slides 69–81)`, Minsky and Papert's discovery of the XOR non-linear separability limitation leading to AI Winter #1 `(Slides 83–105)`, and the eventual rescue of connectionism via multi-layer feed-forward architectures, backpropagation algorithms, and deep learning `(Slides 106–117; Krogh 2008)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Large Language Models & Cognitive Science
- **Definition & Mechanics of a Language Model**: 
  - A language model is formally defined as a probabilistic model of language that assigns mathematical probabilities to words or sequences of words `(Slides 7–8)`. Given a specific linguistic context $c$ (e.g., *"She likes her coffee with cream and ____"*), the model calculates the probability $P(w|c)$ of upcoming candidate words $w$ (e.g., *sugar*, *salt*, *mercury*, *happen*) `(Slides 8–12)`.
  - Simple implementation via $n$-gram frequency counting divides the frequency of a word occurring in a specific context by the overall frequency of that context `(Slides 9–13)`.
- **Definition of a Large Language Model (LLM)**: 
  - An LLM is a large artificial neural network trained on vast text datasets (often trillions of words) using parameters numbering in the billions or trillions to predict upcoming or masked tokens `(Slides 14–18)`.
  - Structural anatomy consists of multiple sequential layers containing computational units ("neurons" or nodes), interconnected by weighted directed edges ("weights" or parameters) `(Slides 19–21)`.
- **Autoregressive Prediction Power & Societal Impact**: 
  - Although LLMs function fundamentally as advanced auto-complete engines, next-token prediction scales to solve complex non-linguistic tasks spanning the labor market, scientific discovery, creativity, and security `(Slides 24–26)`.
  - Probing the "black box" of LLMs mirrors cognitive science research on human and animal minds, utilizing behavioral and internalist approaches across psychology, philosophy, neuroscience, and anthropology `(Slides 27–28)`.

### Historical Paradigms of the Mind & Levels of Analysis
- **Behaviorism**: 
  - Dominant prior to introspectionism/cognitivism, behaviorism emphasizes observable behavior and learned stimulus-response associations (e.g., classical conditioning with Pavlovian dogs or operant conditioning with Skinnerian rats) `(Slides 37–38)`.
  - Core insight: Generating correct behavioral outputs depends entirely on structured "training data" and environmental rewards.
- **Cognitivism**: 
  - Emerging in the mid-1950s, cognitivism challenged behaviorism through three key arguments: (1) understanding the mind requires studying internal *mental representations* and states, not just overt behavior; (2) much of human cognition (e.g., language acquisition) relies on innate architecture rather than pure statistical learning (*nature vs. nurture*); and (3) learned associations alone cannot account for the novelty, creativity, and adaptivity of human thought `(Slides 39–40)`.
- **David Marr’s Four Levels of Analysis (1980)**: 
  - Any cognitive process must be examined across distinct explanatory tiers `(Slide 42)`:
    1. *Computational level*: What is the system computing, and what are the logical goals?
    2. *Representational level*: What specific formal representations and algorithms mediate inputs and outputs?
    3. *Implementational level*: How is the algorithm physically instantiated in hardware or biological neural tissue?
    4. *Evolutionary level*: How did the system increase biological fitness and what selective pressures shaped it?

### History of Artificial Neural Networks: From McCulloch-Pitts to Perceptrons
- **The McCulloch-Pitts Artificial Neuron (1943)**: 
  - Developed by Warren McCulloch and Walter Pitts as a proof-of-concept demonstrating that biological neural "all-or-none" firing properties can analogize to logical operations `(Slides 44–52; Krogh 2008)`.
  - Architecture aggregates binary inputs $x_i$, sums them, and evaluates whether the total exceeds an absolute threshold $t$ to output a binary 1 or 0 `(Slides 53–58; Krogh 2008)`:
    - *OR Gate*: Fires if $\sum x_i \geq 1$ `(Slides 54–58)`.
    - *AND Gate*: Fires if all inputs equal 1, meaning $\sum x_i \geq N$ (where $N$ is total inputs) `(Slides 59–61)`.
    - *NOT Gate*: Multiplies input by a weight of $-1$ against a threshold `(Slides 62–66)`.
  - *Major Limitation*: Weights and thresholds were entirely hard-coded rather than dynamically learned from experience `(Slide 67)`.
- **Hebbian Learning & Perceptrons (1957)**: 
  - Donald Hebb formulated synaptic plasticity ("Cells that fire together, wire together"), establishing that experience can update connection weights `(Slide 68; Krogh 2008)`.
  - Frank Rosenblatt proposed the **Perceptron**, combining the McCulloch-Pitts threshold unit with an iterative learning mechanism driven by prediction errors `(Slides 69–81; Krogh 2008)`.
  - Perceptron computational steps: (1) Multiply each input $x_i$ by its weight $w_i$; (2) Sum the products $\sum w_i x_i$; (3) Add a bias term $b$; (4) Pass the aggregate sum through an activation function $g(\cdot)$ `(Slides 70–73; Krogh 2008)`.

### The AI Winters: XOR Limitations, Hidden Layers, and Backpropagation
- **The XOR Problem and AI Winter #1**: 
  - In 1969, Marvin Minsky and Seymour Papert published *Perceptrons*, proving mathematically that single-layer perceptrons are incapable of solving non-linearly separable logical functions such as the **Exclusive-OR (XOR)** operation `(Slides 83–105; Krogh 2008)`.
  - Geometrically, linearly separable functions (AND, OR) can be partitioned in input space by a single straight line (hyperplane) `(Slides 95–97; Krogh 2008)`. XOR data points require two intersecting lines, rendering single-layer perceptrons structurally blind to non-linear boundaries `(Slides 98–104)`.
  - This placed an upper bound on single-layer capabilities, causing research funding and interest to collapse—the first "AI Winter" `(Slide 105)`.
- **Hidden Layers & Backpropagation (1980s Resurgence)**: 
  - The theoretical solution to non-linear separability involved inserting intermediate **hidden layers** between input and output layers, scaling parameters to model complex decision surfaces `(Slides 107–110; Krogh 2008)`:
    - A standard multi-layer perceptron (feed-forward network) comprises an input layer (performing no computation), one or more hidden layers, and an output layer `(Krogh 2008)`.
  - Training multi-layer networks required the invention of **backpropagation** (popularized by Rumelhart, Hinton, and Williams in 1986) `(Slides 111–113; Krogh 2008)`:
    1. *Forward Pass*: Input data propagates forward through network weights to generate a prediction $y'$ `(Slide 111)`.
    2. *Error Computation*: Calculate total squared error between predicted outputs and target values `(Slides 112–113; Krogh 2008)`.
    3. *Backward Pass*: Propagate the error signal backward through the network using calculus (gradient descent) to quantify each weight's contribution to the error `(Slides 113–115; Krogh 2008)`.
    4. *Weight Update*: Adjust weights iteratively to minimize total error `(Slide 113)`.
- **AI Winter #2 & Modern Deep Learning**: 
  - Despite backpropagation, computational constraints, limited datasets, and competition from Support Vector Machines (SVMs) led to a second AI winter in the late 1980s/1990s `(Slides 114–115)`.
  - The modern deep learning era ignited around 2000s–2012 due to hardware expansion, massive datasets, and algorithmic refinements, culminating in ImageNet (2012), Word2Vec (2013), Transformers/Attention (2017–2018), and ChatGPT (2022) `(Slides 116–117)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Language Model** | A probabilistic model of language that assigns mathematical probabilities $P(w\|c)$ to words or word sequences based on preceding linguistic context $c$ `(Slides 7–8)`. |
| **$N$-gram Language Model** | A simple probabilistic model that calculates word likelihood by dividing the corpus frequency of a target word in a specific local context by the overall frequency of that context `(Slides 9–13)`. |
| **Large Language Model (LLM)** | A deep neural network comprising billions or trillions of parameters, trained on massive text corpora (trillions of words) using next-token or masked-token prediction paradigms `(Slides 14–16)`. |
| **Behaviorism** | A scientific paradigm emphasizing observable behavior and learned stimulus-response associations driven by environmental training data and reward contingencies `(Slides 37–38)`. |
| **Cognitivism** | A scientific paradigm emerging in the 1950s asserting that understanding the mind requires studying internal mental representations, states, and innate rules rather than overt behavior alone `(Slides 39–40)`. |
| **McCulloch-Pitts Neuron** | A simplified mathematical model of a biological neuron (1943) that aggregates binary inputs and fires a binary 1 if the weighted sum exceeds a fixed threshold $t$ `(Slides 44–52; Krogh 2008)`. |
| **Perceptron** | A single-layer neural network proposed by Frank Rosenblatt that extends the McCulloch-Pitts neuron by introducing an iterative learning rule to update weights based on prediction errors `(Slides 69–81; Krogh 2008)`. |
| **Hyperplane** | A decision boundary in input space defined by points where the total weighted input equals the activation threshold (a line in 2D dimensions, a plane in 3D) `(Krogh 2008)`. |
| **Linear Separability** | A property of classification problems where distinct classes can be completely separated by a single linear hyperplane; non-separable problems require multi-layer architectures `(Krogh 2008)`. |
| **Exclusive-OR (XOR)** | A canonical non-linearly separable logical function where output is 1 if exactly one input is 1, and 0 otherwise; impossible for single-layer perceptrons to solve `(Slides 88–104; Krogh 2008)`. |
| **Feed-Forward Network** | A multi-layer perceptron containing an input layer, one or more hidden layers, and an output layer, where information flows strictly forward without recurrent loops `(Slides 107–110; Krogh 2008)`. |
| **Backpropagation** | A numerical optimization technique utilizing gradient descent and calculus to propagate error signals backward through network layers, updating weights to minimize total squared error `(Slides 111–113; Krogh 2008)`. |
| **Over-fitting** | A modeling failure where a network possesses excessive free parameters relative to training examples, fitting noise perfectly while generalizing poorly to independent test data `(Krogh 2008)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Input Layer (x1, x2, ..., xN)"] -->|"Forward Pass & Weight Multiplication (wi xi)"| B["Hidden Layer (Threshold Units / Hyperplanes)"]
    B -->|"Partial Classifications & Feature Assembly"| C["Output Layer (Activation Function / Sigmoid)"]
    C -->|"Prediction Generation (y') vs Target (y)"| D["Error Computation (Sum of Squared Differences)"]
    D -->|"Backward Pass via Gradient Descent (Backpropagation)"| E["Weight & Threshold Optimization"]
    E -->|"Iterative Weight Updates"| B
```

---

## 4. Quantitative & Statistical Formalism

- **McCulloch-Pitts & Threshold Unit Aggregation**:
  $$\text{Net Input} = \sum_{i=1}^{N} w_i x_i = w_1 x_1 + w_2 x_2 + \dots + w_N x_N$$
  The output $y$ is governed by a step transfer function $g(\cdot)$ evaluated against a threshold $t$:
  $$y = g\left( \sum_{i=1}^{N} w_i x_i - t \right)$$
  where $g(\text{arg}) = 1$ if $\text{arg} \geq 0$, and $0$ otherwise `(Krogh 2008)`.

- **Perceptron Summation with Bias Term**:
  $$z = \left( \sum_{i=1}^{N} x_i w_i \right) + b$$
  where $x_i$ represents input features, $w_i$ represents connection weights, and $b$ represents an adjustable bias term governing activation propensity `(Slides 70–73)`.

- **Total Network Error Function**:
  $$\text{Error} = \sum_{m} \left( y^{(m)} - \hat{y}^{(m)} \right)^2$$
  where $y^{(m)}$ is the desired target output for training example $m$, and $\hat{y}^{(m)}$ is the actual continuous or binary output generated by the neural network `(Krogh 2008)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Probabilistic Language Modeling
> > [!abstract] Question
> > Given an $n$-gram language model evaluating the context *"She likes her coffee with cream and ____"*, how does the model mathematically determine the probability assigned to the candidate word *sugar*?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The $n$-gram model scans a text corpus to calculate the frequency with which the target word ($w_i$) appears immediately following the specific context ($c$). It then divides this frequency by the total number of times context $c$ appears overall in the corpus:
> > $$P(w_i|c) = \frac{\text{Count}(\text{Context } c \text{ followed by } w_i)}{\text{Count}(\text{Context } c \text{ overall})}$$
> > For instance, if *"cream and sugar"* occurs 90 times out of 100 occurrences of *"cream and ..."*, the assigned probability $P(\text{sugar}|\text{cream and}) = 0.90$ `(Slides 9–12)`.

---

> [!question] Drill 2: Historical Paradigm Shifts in Cognitive Science
> > [!abstract] Question
> > Contrast Behaviorism and Cognitivism regarding their core assumptions about what constitutes a cognitive system and how language is acquired.
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Behaviorism** posits that cognition is reducible to observable behavior and learned stimulus-response associations forged through environmental training data and reinforcement contingencies. It rejects unobservable internal mental states `(Slides 37–38)`.
> > - **Cognitivism** (emerging in the 1950s) argues that overt behavior cannot be understood without studying internal *mental representations* and rules. Furthermore, cognitivists maintain that language and complex knowledge cannot be learned purely from statistical training data (nurture), but require innate cognitive structures and generative mechanisms (nature) `(Slides 39–40)`.

---

> [!question] Drill 3: Neural Network Architectures & Logical Operators
> > [!abstract] Question
> > Explain why a single-layer McCulloch-Pitts neuron or Perceptron can successfully implement an OR gate but fails completely when tasked with implementing an Exclusive-OR (XOR) gate.
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > An OR gate is **linearly separable**, meaning that in a 2D or 3D input space, the positive output instances (class 1) can be cleanly separated from negative output instances (class 0) by drawing a single straight line or hyperplane `(Slides 95–97; Krogh 2008)`. 
> > Conversely, the **XOR function** is **non-linearly separable**. When plotted on a coordinate grid, the opposing classes occupy diagonal quadrants that cannot be partitioned by any single straight line without misclassifying data points `(Slides 98–104; Krogh 2008)`. Because a single-layer perceptron can only establish one linear decision boundary, it cannot solve XOR unless intermediate hidden layers are introduced `(Slides 107–110; Krogh 2008)`.

---

> [!question] Drill 4: Backpropagation Mechanics
> > [!abstract] Question
> > Describe the four core conceptual steps involved in training a multi-layer feed-forward neural network using the backpropagation algorithm.
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **Forward Pass**: Given an initial configuration of weights and an input vector, data flows forward through the network layers to generate a prediction $y'$ `(Slide 111)`.
> > 2. **Error Computation**: The network compares the generated prediction against the target ground truth value to calculate the total squared error `(Slides 111–113; Krogh 2008)`.
> > 3. **Backward Pass**: The error signal is propagated backward through the network using calculus (gradient descent) to determine how much each individual weight and threshold contributed to the total error (`"how much each weight mattered"`) `(Slides 112–113; Krogh 2008)`.
> > 4. **Weight Update**: Connection weights are iteratively adjusted in the direction that minimizes the error function `(Slide 113)`.