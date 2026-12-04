# COGS 150 — Lecture 02: Language Modeling

> [!abstract] Executive Summary & Scope
> This study guide establishes a rigorous, textbook-grade foundation in statistical language modeling, covering $N$-gram architectures, parameter estimation via Maximum Likelihood Estimation (MLE), chain rule decomposition, log-probability transformation to prevent underflow, intrinsic and extrinsic evaluation frameworks (Perplexity), data splitting and contamination control, and smoothing/generalization mechanics (Laplace smoothing, back-off, interpolation, and Kneser-Ney). Grounded in Ben Bergen's COGS 150 lecture slides and Jurafsky & Martin (2026, Chapter 3), this document provides complete theoretical frameworks, formal mathematical derivations, comparative taxonomies, and exam-ready active recall drills.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Language Modeling (Slides 12–16)
* **Definition of a Language Model (LM):** A machine learning model that assigns a probability to a word or sequence of words, typically in some context and order `(Slides 13–15; Jurafsky & Martin Ch 3, p. 1)`.
  * *Probabilistic Distribution:* Gives a probability distribution over possible next words $P(w_t | w_{1:t-1})$ or assigns an aggregate joint probability to an entire sentence $P(w_{1:n})$ `(Jurafsky & Martin Ch 3, p. 1)`.
  * *Context Sensitivity:* The same words in different orders (e.g., *"I saw three people standing on the sidewalk"* vs. *"three standing I people sidewalk the saw on"*) or different final words in identical contexts (e.g., *"Please turn your homework in"* vs. *"Please turn your homework refrigerator"*) demonstrate that language models must evaluate structural likelihood based on distributional context `(Slide 13; Jurafsky & Martin Ch 3, p. 1)`.
* **Core Commonalities:**
  1. *Language:* Operating over symbolic tokens (words, subwords, or characters) `(Slide 14)`.
  2. *Probabilities:* Relying on probability theory to quantify linguistic expectations `(Slide 14)`.
  3. *Order:* Capturing the temporal unfolding of linguistic sequences over time `(Slide 16)`.
* **Motivations for Language Modeling (Slide 17):**
  * *Theoretical:* Helps cognitive scientists understand human language representation, syntax, meaning, and statistical learning.
  * *Applied / Downstream:* Powers auto-correct, speech recognition, machine translation, assistive technologies (Augmentative and Alternative Communication, AAC), and large language models (LLMs) `(Slide 17; Jurafsky & Martin Ch 3, p. 1)`.

### Taxonomic Landscape of Language Models (Slides 18–19)
* **Statistical Language Models:** Rely on frequency counts and probability distributions over explicit token sequences ($N$-gram models) `(Slides 18–19)`.
* **Neural Models:** Parameterize probability distributions via continuous representations and neural network architectures, transitioning from Recurrent Neural Networks (RNNs) to Transformers (e.g., ChatGPT) `(Slides 18–19; Jurafsky & Martin Ch 3, p. 2)`.

### Unigram and Bigram Models (Slides 20–50)
* **Approach #1: Unigram Models (Slides 21–26):**
  * *Mechanics:* Treats each word as completely independent. The probability of a word $w_t$ is simply its relative frequency (unconditional probability) in a corpus `(Slide 21)`:
    $$P(w_t) = \frac{count(w_t)}{\text{Size of corpus}}$$
  * *Joint Sequence Probability:* The probability of an entire sequence $w_{1:n}$ in a unigram model is the product of individual unigram probabilities `(Slide 26)`:
    $$P(w_{1:n}) = \prod_{k=1}^{n} P(w_k)$$
  * *Limitations:* Unigram models fail because they completely ignore context; the same word is not equally likely in all positions, and word order is disregarded `(Slides 24, 26)`.
* **Approach #2: Bigram Models (Slides 27–50):**
  * *Mechanics:* Conditions the probability of a given word $w_t$ on the *immediately preceding* word $w_{t-1}$ (a 2-gram model) `(Slide 27; Jurafsky & Martin Ch 3, p. 2)`:
    $$P(w_t | w_{t-1}) = \frac{C(w_{t-1} w_t)}{C(w_{t-1})}$$
  * *The Markov Assumption:* The foundational statistical assumption that the probability of a word depends only on the preceding $N-1$ words, allowing us to approximate long histories by looking only at a fixed local window `(Slide 38; Jurafsky & Martin Ch 3, p. 3)`:
    $$P(w_n | w_{1:n-1}) \approx P(w_n | w_{n-1})$$
  * *Special Boundary Tokens:* Introduction of special markers `<s>` (start of sequence) and `</s>` (end of sequence) `(Slides 39–42)`. The end symbol is strictly required to make the bigram grammar a true probability distribution; without it, sentence probabilities would sum to one per sentence length rather than across all complete sentences `(Jurafsky & Martin Ch 3, p. 4)`.
  * *The Chain Rule of Probability:* Decomposes the joint probability of an entire sequence into a product of conditional probabilities `(Slides 42–43; Jurafsky & Martin Ch 3, pp. 2–3)`:
    $$P(w_{1:n}) = P(w_1) \prod_{k=2}^{n} P(w_k | w_1^{k-1}) \approx P(w_1 | \langle s \rangle) \prod_{k=2}^{n} P(w_k | w_{k-1})$$
  * *Numerical Underflow & Log Probabilities:* Multiplying many fractional probabilities together yields numbers so small that standard computer floating-point representations underflow to zero `(Slide 44; Jurafsky & Martin Ch 3, p. 6)`. **Solution:** Compute and store values in log space (using natural logarithms, $\ln$), where multiplication becomes addition `(Slide 44; Jurafsky & Martin Ch 3, p. 6)`:
    $$\log(p_1 \times p_2 \times p_3 \times p_4) = \log p_1 + \log p_2 + \log p_3 + \log p_4$$
    To convert back to linear probability when reporting:
    $$\exp(\sum_{i} \log p_i)$$
  * *Text Generation:* Bigram models can generate text by treating the probability distribution as transitions in a directed graph, sampling successive words according to their conditional transition probabilities `(Slides 46–49)`.

### Generalizing to N-gram Models (Slides 51–58)
* **General $N$-gram Equation:** Conditions the probability of word $w_t$ on the preceding $N-1$ words `(Slide 51; Jurafsky & Martin Ch 3, p. 4)`:
  $$P(w_t | w_{t-N+1 : t-1}) = \frac{C(w_{t-N+1 : t-1} w_t)}{C(w_{t-N+1 : t-1})}$$
* **The Trade-off of Increasing $N$ (Slides 53–58; Jurafsky & Martin Ch 3, pp. 6–7):**
  * *Advantages:* More accurate predictions, better capture of local syntactic structure, and improved handling of intermediate context.
  * *Disadvantages:* **Data sparsity** (as $N$ increases, the number of possible $N$-grams grows exponentially, making it highly probable that a valid test sequence was never observed in training), memory consumption, and poor generalization to unseen combinations.
  * *Long-Distance Dependencies:* Even larger $N$-grams struggle with unbounded structural dependencies (e.g., subject-verb agreement across relative clauses: *"The dog that you are watching for your sisters \_\_\_\_ (eat/eats)"*) `(Slide 58)`.

### Evaluating Language Models (Slides 59–72; Jurafsky & Martin Ch 3, pp. 7–9)
* **Extrinsic vs. Intrinsic Evaluation:**
  * *Extrinsic Evaluation:* End-to-end evaluation embedding the LM into a downstream task (e.g., speech recognition or machine translation) and measuring task accuracy. This is the gold standard but computationally expensive `(Jurafsky & Martin Ch 3, p. 7)`.
  * *Intrinsic Evaluation:* Evaluating model quality independently of any application by measuring how well the model predicts held-out text data `(Jurafsky & Martin Ch 3, p. 7)`.
* **Perplexity (PP):** The standard intrinsic evaluation metric. Defined as the inverse probability of the test set, normalized by the number of words $N$ (using the geometric mean / $N$-th root) `(Slides 61–66; Jurafsky & Martin Ch 3, p. 9)`:
  $$\text{Perplexity}(W) = P(w_1 w_2 \dots w_N)^{-\frac{1}{N}} = \sqrt[N]{\frac{1}{P(w_1, w_2, \dots, w_N)}} = \exp \left( -\frac{1}{N} \sum_{i=1}^{N} \log P(w_i | w_1 \dots w_{i-1}) \right)$$
  * *Interpretation:* A lower perplexity indicates a better language model because it means the model is less "surprised" by (assigns higher probability to) actual observed text sequences `(Slide 64; Jurafsky & Martin Ch 3, p. 9)`.
* **Data Splits and Contamination Control (Slides 68–70; Jurafsky & Martin Ch 3, pp. 7–8):**
  * *Training Set:* Used to learn model parameters (counts/probabilities).
  * *Development Set (Devset):* Used during model development to tune hyperparameters and evaluate iterative changes without biasing the final evaluation.
  * *Test Set:* A strictly held-out corpus with zero overlap with training data, used exclusively for final unbiased evaluation.
  * *Data Contamination:* Testing an LM on data it was trained on results in artificially inflated probabilities and invalid perplexity metrics `(Slides 68–69; Jurafsky & Martin Ch 3, p. 8)`.

### Generalization, Zeros, and Smoothing (Slides 73–88)
* **The Problem of Zeros:** Limited training corpora result in unobserved valid sequences, yielding conditional probabilities of zero $P(w|c) = 0$. In log space, $\log(0) = -\infty$, which breaks probability calculations and causes test set probabilities to collapse to zero `(Slides 75–77)`.
* **Out-of-Vocabulary (OOV) Words:** Words appearing in the test set that never appeared in the training vocabulary `(Slides 77–79)`:
  * *Solution:* Define a fixed vocabulary $V$, map all non-vocabulary words to a special unknown token symbol (`<unk>`), and estimate $P(\langle \text{unk} \rangle)$ like any normal word `(Slide 79)`.
* **Smoothing Techniques:** Removing probability mass from frequent events and redistributing it to unseen or rare events `(Slides 81–87)`:
  1. *Laplace (Add-1) Smoothing:* Adds $1$ to every $N$-gram count and normalizes by the vocabulary size $|V|$ to eliminate zeros `(Slides 81–83)`:
     $$P_{Laplace}(w_n | w_{n-1}) = \frac{C(w_{n-1} w_n) + 1}{C(w_{n-1}) + |V|}$$
  2. *Back-off:* If a higher-order $N$-gram probability is zero ($P(w_n | w_{n-2} w_{n-1}) = 0$), "back off" to lower-order contexts (e.g., bigram or unigram) `(Slide 86)`.
  3. *Interpolation:* Linearly combine estimates from unigram, bigram, and trigram models using weighting parameters $\lambda$ that sum to 1 `(Slide 86)`:
     $$P_{interp}(w_n | w_{n-2} w_{n-1}) = \lambda_3 P(w_n | w_{n-2} w_{n-1}) + \lambda_2 P(w_n | w_{n-1}) + \lambda_1 P(w_n)$$
  4. *Kneser-Ney Smoothing:* Modifies lower-order unigram probabilities based on how many different contexts a word appears in (continuation probability), providing state-of-the-art smoothing for traditional $N$-gram models `(Slide 86)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Language Model (LM)** | A probabilistic machine learning model that assigns a probability distribution over upcoming words $P(w_t \| w_{1:t-1})$ or computes the joint probability of an entire word sequence $W = w_{1:n}$. |
| **$N$-gram** | A contiguous sequence of $N$ items (words or tokens) from a text corpus. A 2-gram is a bigram, and a 3-gram is a trigram `(Jurafsky & Martin Ch 3, p. 2)`. |
| **Markov Assumption** | The statistical approximation that the conditional probability of a future word depends only on the preceding $N-1$ words rather than the entire historical context: $P(w_n \| w_{1:n-1}) \approx P(w_n \| w_{n-N+1:n-1})$ `(Jurafsky & Martin Ch 3, p. 3)`. |
| **Maximum Likelihood Estimation (MLE)** | Parameter estimation method where relative frequency counts from a training corpus are normalized by dividing the joint count by the prefix count: $P(w_n \| w_{n-1}) = \frac{C(w_{n-1} w_n)}{C(w_{n-1})}$ `(Jurafsky & Martin Ch 3, p. 4)`. |
| **Chain Rule of Probability** | Mathematical decomposition allowing the joint probability of a sequence to be expressed as the product of conditional probabilities: $P(w_{1:n}) = \prod_{k=1}^{n} P(w_k \| w_{1:k-1})$ `(Jurafsky & Martin Ch 3, pp. 2–3)`. |
| **Numerical Underflow** | Computer science limitation where repeated multiplication of fractional probabilities results in numbers too small to represent, resolved by summing log probabilities `(Jurafsky & Martin Ch 3, p. 6)`. |
| **Perplexity (PP)** | The standard intrinsic evaluation metric defined as the inverse probability of a test set, normalized by sequence length $N$: $\text{Perplexity}(W) = P(w_1 \dots w_N)^{-\frac{1}{N}}$. Lower values indicate superior predictive performance `(Jurafsky & Martin Ch 3, p. 9)`. |
| **Data Contamination** | The methodological error of including test data within the training set, resulting in artificially inflated probabilities and invalid perplexity evaluations `(Jurafsky & Martin Ch 3, p. 8)`. |
| **Out-of-Vocabulary (OOV)** | Words encountered in test or evaluation data that were never observed in the training corpus vocabulary, assigned a default unknown token symbol (`<unk>`) `(Slide 78)`. |
| **Laplace Smoothing** | A smoothing technique that adds a constant $k$ (typically $1$) to all $N$-gram counts and adjusts the denominator by the vocabulary size $|V|$ to eliminate zero probabilities `(Slide 81)`. |
| **Back-off Smoothing** | A hierarchical smoothing strategy that resorts to lower-order $N$-gram models (e.g., bigram or unigram) when higher-order conditional probabilities evaluate to zero `(Slide 86)`. |
| **Interpolation Smoothing** | A smoothing technique that combines probability estimates from unigram, bigram, and trigram models using linear interpolation weights that sum to 1 `(Slide 86)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Original Text Corpus"] --> B["Data Splitting Pipeline"]
    B --> C["Training Set"]
    B --> D["Development Set Devset"]
    B --> E["Testing Set Held-out"]
    
    C --> F["Parameter Estimation MLE"]
    F --> G["Raw N-Gram Counts C(w_n-1 w_n)"]
    G --> H["Normalization by Prefix C(w_n-1)"]
    
    H --> I["Zero Probability / Sparsity Issue"]
    I --> J["Smoothing Mechanics"]
    J --> J1["Laplace Add-k Smoothing"]
    J --> J2["Back-off Hierarchical Fallback"]
    J --> J3["Linear Interpolation"]
    
    E --> K["Intrinsic Evaluation via Perplexity"]
    J1 & J2 & J3 --> K
    K --> L["Final Log-Probability & PP Score Calculation"]
```

---

## 4. Quantitative & Statistical Formalism

### 1. Unigram Probability
$$P(w_t) = \frac{C(w_t)}{\sum_{w \in V} C(w)} = \frac{C(w_t)}{\text{Size of Corpus}}$$

### 2. Bigram Conditional Probability (MLE)
$$P(w_t | w_{t-1}) = \frac{C(w_{t-1} w_t)}{C(w_{t-1})}$$

### 3. General $N$-gram Conditional Probability (MLE)
$$P(w_n | w_{n-N+1 : n-1}) = \frac{C(w_{n-N+1 : n-1} w_n)}{C(w_{n-N+1 : n-1})}$$

### 4. Chain Rule for Word Sequences
$$P(w_{1:n}) = \prod_{k=1}^{n} P(w_k | w_1^{k-1}) \approx \prod_{k=1}^{n} P(w_k | w_{k-N+1 : k-1})$$

### 5. Log-Probability Transformation
$$\log P(w_{1:n}) \approx \sum_{k=1}^{n} \log P(w_k | w_{k-N+1 : k-1})$$

### 6. Perplexity (PP)
$$\text{Perplexity}(W) = P(w_1 w_2 \dots w_N)^{-\frac{1}{N}} = \left( \prod_{i=1}^{N} P(w_i | w_1 \dots w_{i-1}) \right)^{-\frac{1}{N}}$$

### 7. Laplace (Add-1) Smoothing Formulation
$$P_{Laplace}(w_n | w_{n-1}) = \frac{C(w_{n-1} w_n) + 1}{C(w_{n-1}) + |V|}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Bigram Probability Calculation
> Given a training corpus where the word `"homework"` appears $350,000$ times, and the bigram `"homework in"` appears $6,000$ times, while the bigram `"homework refrigerator"` appears $30$ times. What is the bigram conditional probability $P(\text{"in"} \mid \text{"homework"})$ under Maximum Likelihood Estimation?
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > Using the MLE bigram formula:
> > $$P(w_t | w_{t-1}) = \frac{C(w_{t-1} w_t)}{C(w_{t-1})}$$
> > Substitute the given corpus counts:
> > $$P(\text{"in"} \mid \text{"homework"}) = \frac{C(\text{"homework in"})}{C(\text{"homework vectorized"}) or C(\text{"homework"})}$$
> > $$P(\text{"in"} \mid \text{"homework"}) = \frac{6,000}{350,000} \approx 0.017 \text{ (or } 1.7\% \text{)}$$
> > *Explanation:* The numerator is the joint frequency of the bigram, and the denominator is the unigram count of the conditioning history word.

---

> [!question] Drill 2: Perplexity Interpretation
> Model A achieves a perplexity of $45$ on a held-out test set, whereas Model B achieves a perplexity of $120$ on the exact same test set. Which model is superior, and what does this metric signify regarding model uncertainty?
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > **Model A is superior.** 
> > *Explanation:* Perplexity measures the inverse probability of the test set normalized by word count. A lower perplexity score indicates that the language model assigns higher probabilities to the actual observed test sequences. Conceptually, Model B is more "perplexed" (surprised and uncertain) when encountering the test data than Model A.

---

> [!question] Drill 3: The Necessity of End-of-Sentence Tokens
> Why must language models incorporate a special end-of-sequence token (`</s>`) during training and probability estimation?
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > Without an end-of-sequence token, the sentence probabilities of all valid sentences would not sum to 1 globally. Instead, the sentence probabilities would sum to 1 *only within groups of identical sentence lengths*, resulting in an infinite set of probability distributions defined per sentence length rather than a valid probability distribution over all possible text sequences.

---

> [!question] Drill 4: Addressing Zero Probabilities via Laplace Smoothing
> Suppose a bigram model encounters a bigram with a zero count $C(w_{n-1} w_n) = 0$ in training. If the vocabulary size is $|V| = 10,000$, the conditioning word count is $C(w_{n-1}) = 50$, and Laplace (Add-1) smoothing is applied, calculate the smoothed conditional probability $P_{Laplace}(w_n \mid w_{n-1})$.
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > Using the Laplace smoothing formula:
> > $$P_{Laplace}(w_n | w_{n-1}) = \frac{C(w_{n-1} w_n) + 1}{C(w_{n-1}) + |V|}$$
> > Substitute the values:
> > $$P_{Laplace}(w_n | w_{n-1}) = \frac{0 + 1}{50 + 10,000} = \frac{1}{10,050} \approx 0.0000995$$
> > *Explanation:* Laplace smoothing adds 1 to the numerator to eliminate zero probabilities and adds the vocabulary size $|V|$ to the denominator to properly renormalize the probability distribution across all possible vocabulary items.