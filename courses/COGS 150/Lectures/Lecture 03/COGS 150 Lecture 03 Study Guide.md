# COGS 150 — Lecture 03: From Embeddings to Transformers

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide synthesizes the theoretical and empirical evolution from static distributional word vectors to contextualized Transformer architectures, drawing strictly from the COGS 150 Lecture 03 slide decks and Timothy B. Lee & Sean Trott's (2026) foundational primer *"LLMs Explained"*. 
> 
> The core progression moves from the representational failures of rigid N-gram models to **vector semantics** and the **distributional hypothesis** ("you shall know a word by the company it keeps" — Firth, 1957). It details the mathematical and algorithmic shift from sparse co-occurrence matrices to dense, low-dimensional static embeddings via **word2vec** (Skip-Gram with Negative Sampling, SGNS). It then examines neural language models (NLMs), feed-forward architectures, and the breakthrough mechanics of **attention**, culminating in multi-head **Transformer blocks** comprising Query-Key-Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) dot-product attention, residual connections, layer normalization, positional embeddings, and feed-forward pattern matching.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### A. Limitations of N-Gram Models & The Necessity of Vector Representations
* **Architectural Limitations of N-Grams (`Slides 5–7`):** N-gram models rely on a fixed context window size ($N$). When $N$ is small, the model struggles fundamentally with long-distance syntactic and semantic relationships. When $N$ is large, the model experiences extreme data sparsity, as countless plausible word combinations never appear in the training corpus. Although smoothing techniques alleviate sparsity, rigid N-gram architectures remain inherently unscalable and inflexible.
* **Representational Limitations (`Slides 5–11`):** Traditional N-grams treat words as discrete, atomic tokens (e.g., `"cat"` $\neq$ `"kitten"` $\neq$ `"cats"`), completely failing to capture semantic generalizations across word types or morphological variants. Lexical similarity is ignored; processing `"The quick brown fox jumps over the lazy dog"` shares zero token overlap with `"The fast brown fox leaps over the sleepy dog"` despite near-identical propositional meaning.
* **Core Representational Goals (`Slide 10`):** To build powerful language models, representations must:
  1. Capture the intrinsic meaning of individual words.
  2. Quantify semantic similarities and distances across different words.
  3. Achieve goals 1 and 2 in a scalable manner with minimal manual hard-coding.

### B. Historical Foundations of Vector Semantics
* **Lexical Semantics & Osgood's Space (`Slides 12–14`):** Originating in lexical semantics (the study of word lexeme meanings), Charles Osgood (1957) pioneered representing word connotations as points in a multidimensional psychological space defined by dimensions such as *Valence* (despair vs. happy) and *Arousal* (fine vs. mediocre).
* **The Distributional Hypothesis (`Slide 18`):** J.R. Firth's (1957) famous dictum—*"You shall know a word by the company it keeps"*—states that the semantic similarity between two words corresponds directly to the similarity of the linguistic contexts in which they appear. For instance, encountering sentences like *"A gub lives in trees"*, *"How sharp are a gub's claws?"*, and *"A gub primarily hunts at night"* allows an observer to infer that a `"gub"` is an arboreal, nocturnal predatory animal without ever seeing a physical specimen.

### C. Co-Occurrence Matrices & Sparse Vector Semantics
* **Term-Document vs. Term-Term Matrices (`Slides 20–25`):** 
  * A *term-document matrix* tallies how often target words occur across different documents (e.g., Shakespearean plays like *As You Like It* vs. *Julius Caesar*), yielding vectors of dimension $M$ (where $M$ is the number of documents).
  * A *term-term matrix* tallies how often target words co-occur with other vocabulary words within a local context window, yielding high-dimensional, sparse vectors of dimension $N$ (where $N$ is vocabulary size $V$).
* **Cosine Similarity (`Slides 27–28`):** To quantify vector alignment, raw dot products scale with vector magnitude. Consequently, models utilize normalized dot products—equivalent to the **cosine of the angle between vectors** ($\cos(\theta)$)—where identical vectors yield a similarity of $1$, orthogonal vectors yield $0$, and proportional vectors capture semantic proximity.

### D. Word Embeddings: The word2vec Revolution (2013)
* **Sparse vs. Dense Vectors (`Slide 30`):** Traditional co-occurrence vectors are high-dimensional and *sparse* (mostly zeros). In 2013, Google introduced **word2vec**, producing *dense* word embeddings (typically 300 dimensions) where most values are non-zero. Dense vectors pack richer semantic information per dimension, dramatically reducing computational overhead when fitting downstream classifiers.
* **Skip-Gram with Negative Sampling (SGNS) (`Slides 31–34`):** Instead of counting static co-occurrences, SGNS trains a binary logistic classifier to predict whether a target word $w$ will appear in a specific context $c$. 
  * *Positive Example:* Predicting that `"jam"` appears in the context of `"apricot"`.
  * *Negative Example:* Predicting that `"jam"` appears in the context of `"education"`.
* **Self-Supervised Architecture (`Slides 35–42`):** SGNS leverages the sequential structure of language as its own training signal (self-supervision), eliminating human labeling. The network learns two sets of vectors: target word vectors ($W$) and context word vectors ($C$). Using one-hot input encodings of size $V$, weights project onto a hidden layer, and a softmax function yields probability distributions updated via **Stochastic Gradient Descent (SGD)** to minimize classification error.
* **Static Embeddings & Limitations (`Lee Primer pp. 3–5`):** Word2vec embeddings support striking linear vector analogies via vector arithmetic (e.g., $\text{vector}(\text{"biggest"}) - \text{vector}(\text{"big"}) + \text{vector}(\text{"small"})$ yields $\text{vector}(\text{"smallest"})$; $\text{vector}(\text{"Paris"}) - \text{vector}(\text{"France"}) + \text{vector}(\text{"Germany"})$ yields $\text{vector}(\text{"Berlin"})$). However, static embeddings suffer from a fatal flaw: **polysemy and homonymy**. A static word2vec vector merges all meanings of `"bank"` (financial institution vs. river embankment) into a single coordinate point.

### E. Feed-Forward Neural Language Models (NLMs)
* **Architecture & Context Windows (`Slides 48–57`):** Feed-forward NLMs process fixed context windows of previous tokens (analogous to $N$-gram models but structured via neural layers). One-hot encodings of context words are multiplied by a shared embedding matrix $E$ to generate dense embeddings.
* **Hidden Layers & Backpropagation (`Slides 63–71`):** Concatenated or combined embeddings are multiplied by learned weight matrices to activate hidden layers representing contextual features. The output layer applies a softmax function over vocabulary logits to generate a probability distribution $Y'$ over the next token $w_t$. Training minimizes **cross-entropy loss** (negative log-likelihood of the true target word) using **error backpropagation**, propagating gradient errors across multiple hidden layers via the chain rule.
* **Optimization Challenges (`Slide 72`):** Training multi-layer NLMs is a non-convex optimization problem requiring stochastic gradient descent over mini-batches, careful weight initialization, and **dropout regularization** (randomly zeroing units during training).

### F. The Advent of Attention
* **The Long-Distance Dependency Problem (`Slides 75–80`):** Feed-forward models with fixed context windows fail when syntactic or semantic resolution requires looking far back in a sequence (e.g., resolving the pronoun antecedent in *"Check the program log and find out whether it ran please"* vs. *"Check the battery log and find out whether it ran down please"*).
* **Dot-Product Attention Mechanics (`Slides 81–93`):** Dot-product attention computes the inner product between query vectors and all context hidden states. These raw scores are normalized via softmax to generate **attention weights** (representing token-to-token relevance). Computing a weighted sum of hidden states yields a dynamic, context-dependent representation.

### G. Transformers and Multi-Head Self-Attention
* **The Transformer Architecture (`Slides 95–97`):** Introduced by Vaswani et al. (2017) at Google, Transformers eliminate recurrent connections entirely in favor of parallelized **multi-head self-attention**, fixed context windows, residual connections, layer normalization, and positional embeddings.
* **Query, Key, Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanics (`Slides 98–105`, `Lee Primer pp. 9–10`):** 
  * **Query ($\mathbf{Q}$):** A vector representation of the current token used to probe the sequence ("What am I looking for?").
  * **Key ($\mathbf{K}$):** A vector label for every token in the sequence functioning like a filing cabinet folder label ("What do I contain?").
  * **Value ($\mathbf{V}$):** The actual content vector of each token, transferred to the querying token when attention scores peak.
  * Attention scores are computed as $\text{softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}}\right)$, multiplying the resulting probability weights by $\mathbf{V}$ to generate a fully contextualized token embedding.
* **Quadratic Computational Complexity (`Slide 106`):** Computing pairwise dot products between all tokens in a context window results in $O(N^2)$ computational complexity. In auto-regressive models (like GPT), causal masking prevents attention heads from attending to future tokens.
* **The Transformer Block (`Slides 119–125`):** Each decoder block stacks:
  1. Multi-head self-attention layers.
  2. **Residual connections** (adding a layer's input directly to its output, preventing gradient vanishing: $x + \text{Layer}(x)$).
  3. **Layer normalization** (normalizing hidden activations across features, akin to z-scoring).
  4. **Position-wise feed-forward networks (FFNs)**.
* **Model Scaling (`Slides 123–125`, `Lee Primer pp. 19–20`):** GPT-2 Small utilizes 12 layers, GPT-2 XL utilizes 48 layers, and GPT-3 uses 96 layers with 12,288-dimensional word vectors and 175 billion total parameters.
* **Multi-Head Attention (`Slide 127`):** Each attention layer features multiple parallel "heads" with independent learnable weight matrices ($\mathbf{W}^Q, \mathbf{W}^K, \mathbf{W}^V$), allowing different heads to specialize in distinct linguistic relations (e.g., syntax, coreference, proper nouns).
* **Positional Embeddings (`Slides 128–130`):** Because self-attention is permutation-invariant (treating inputs as an unordered set), Transformers inject learnable or sinusoidal **positional embeddings** directly into input token embeddings to preserve word order.

### H. Mechanistic Interpretability & Division of Labor in Transformers
* **Attention Heads as Information Routers (`Lee Primer pp. 11–12`):** Research by Redwood Research on GPT-2 demonstrated that specific multi-head circuits perform precise sub-computations. For example, predicting the pronoun completion in *"When Mary and John went to the store, John gave a drink to..."* involves *Name Mover Heads* (copying target names), *Subject Inhibition Heads* (blocking duplicate names), and *Duplicate Token Heads*.
* **Feed-Forward Layers as Memorized Knowledge Bases (`Lee Primer pp. 13–16`):** While attention heads dynamically *retrieve* information from earlier in the prompt, FFN layers act as associative memory banks. Research from Tel Aviv University and Brown University revealed that FFN neurons perform pattern matching (e.g., recognizing television shows or military bases) and vector arithmetic transformations (e.g., adding a vector that maps a country to its capital: $\text{Poland} + \text{Capital-Vector} = \text{Warsaw}$).
* **Emergent Capabilities & Scale (`Lee Primer pp. 19–24`):** Following power-law scaling laws, larger models spontaneously exhibit complex cognitive phenomena, such as Theory-of-Mind inference (e.g., false-belief tasks) and abstract code generation (e.g., drawing and modifying unicorns in TiKZ), purely as a byproduct of optimizing next-token prediction over massive corpora.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Distributional Hypothesis** | The linguistic principle (Firth, 1957) stating that words occurring in similar linguistic contexts tend to have similar meanings. Empirically operationalized by scanning massive text corpora to build co-occurrence statistics and vector representations. |
| **Word Embedding** | A dense, low-dimensional continuous vector (typically 300 to 12,288 dimensions) representing a word's semantic properties in continuous space. Empirically learned via neural network objectives like SGNS or language modeling, where spatial proximity reflects semantic similarity. |
| **word2vec (SGNS)** | An efficient word embedding algorithm utilizing Skip-Gram with Negative Sampling. Empirically trains a binary logistic classifier via stochastic gradient descent to distinguish between true target-context word pairs and artificially corrupted negative samples. |
| **Polysemy vs. Homonymy** | *Polysemy* describes words with multiple related meanings (e.g., a physical magazine vs. a publishing organization). *Homonymy* describes words with completely unrelated meanings sharing identical surface forms (e.g., financial bank vs. river bank). Contextual embeddings resolve both. |
| **Cosine Similarity** | A metric quantifying the semantic angle between two vectors $v$ and $w$, calculated as the dot product divided by the product of their L2 norms. Bounded between $-1$ and $1$ (with $1$ indicating identical semantic direction). |
| **Feed-Forward NLM** | A neural language model that assigns probabilities to a target word $w_t$ using hidden representations of preceding context tokens. Employs shared embedding matrices, hidden activation layers, softmax output layers, and backpropagation. |
| **Cross-Entropy Loss** | An objective loss function measuring the divergence between predicted probability distributions $Y'$ and true categorical targets $Y$. In next-token prediction, it equals the negative log-likelihood assigned to the true target token. |
| **Self-Attention** | A mechanism enabling every token in a sequence to dynamically compute relevance scores against all preceding tokens. Empirically implemented via Query, Key, and Value dot products, generating context-dependent token representations. |
| **Query, Key, Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$)** | Linear projections of input token embeddings in Transformer attention heads. Queries represent the active search vector ("What am I looking for?"), Keys label contextual targets ("What do I contain?"), and Values store content transferred upon high dot-product matches. |
| **Transformer Block** | The foundational neural module in modern LLMs, stacking multi-head self-attention layers, position-wise feed-forward networks, residual connection bypasses, and layer normalization steps. |
| **Residual Connection** | A structural bypass in neural networks that adds a layer's unmodified input directly to its output ($x + \text{Layer}(x)$). Empirically prevents vanishing gradients in deep networks by establishing direct gradient flow highways. |
| **Positional Embedding** | Learnable or fixed vectors added directly to input token embeddings to encode sequential token order, compensating for the inherent permutation invariance of self-attention. |
| **Attention Head** | An independent sub-component within a multi-head attention layer possessing its own learnable $\mathbf{W}^Q, \mathbf{W}^K, \mathbf{W}^V$ weight matrices. Empirically specializes in distinct linguistic sub-tasks (e.g., coreference resolution, syntax tracking). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Text Corpus"] -->|"Tokenization & One-Hot Encoding"| B["Input Embedding Layer"]
    B -->|"Token + Positional Embeddings"| C["Transformer Block 1"]
    
    subgraph CB["Transformer Block Stack (1 to 96 Layers)"]
        C --> D["Multi-Head Self-Attention Layer"]
        D -->|"Query-Key-Value Dot Products"| E["Attention Weights & Contextual Mixing"]
        E --> F["Residual Connection & Layer Normalization"]
        F --> G["Position-Wise Feed-Forward Network (FFN)"]
        G -->|"Pattern Matching & Knowledge Retrieval"| H["Residual Connection & Layer Normalization"]
    H -->|"Hidden State Output"| C
    end

    CB --> I["Final Layer Hidden State"]
    I --> J["Linear Projection & Softmax Layer"]
    J --> K["Next-Token Probability Distribution"]
    K -->|"Cross-Entropy Loss & Backpropagation"| L["Parameter Optimization via SGD"]
```

---

## 4. Quantitative & Statistical Formalism

### A. Cosine Similarity Formula
Given two word vectors $\mathbf{v}$ and $\mathbf{w}$ in an $N$-dimensional vector space, their cosine similarity is calculated as:
$$\text{Similarity}(\mathbf{v}, \mathbf{w}) = \cos(\theta) = \frac{\mathbf{v} \cdot \mathbf{w}}{\|\mathbf{v}\| \|\mathbf{w}\|} = \frac{\sum_{i=1}^{N} v_i w_i}{\sqrt{\sum_{i=1}^{N} v_i^2} \sqrt{\sum_{i=1}^{N} w_i^2}}$$

### B. Scaled Dot-Product Attention Equation
Within Transformer self-attention layers, given query matrix $\mathbf{Q}$, key matrix $\mathbf{K}$, and value matrix $\mathbf{V}$, where $d_k$ represents the dimensionality of the key vectors, the attention output is computed as:
$$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}}\right)\mathbf{V}$$

### C. Cross-Entropy Loss (Negative Log-Likelihood)
For a next-token prediction task where the true target word corresponds to one-hot class $y$ and the model outputs predicted probabilities $\hat{y}$ across vocabulary size $V$, the loss function is defined as:
$$\mathcal{L} = -\sum_{i=1}^{V} y_i \log(\hat{y}_i) = -\log(\hat{y}_{\text{true}})$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Distributional Hypothesis & Word Vectors
> According to the distributional hypothesis (Firth, 1957) and vector semantics covered in lecture, how do word embeddings capture semantic similarity, and what is the primary structural limitation of static word2vec embeddings compared to modern Transformer embeddings?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The distributional hypothesis posits that words occurring in similar linguistic contexts share similar meanings. Vector semantics operationalizes this by representing words as numerical vectors in a continuous multi-dimensional space, where spatial proximity (measured via cosine similarity) reflects semantic relatedness. 
> > 
> > *Primary Limitation:* Static embeddings (like word2vec) assign a **single, static vector** to each word token regardless of context. Consequently, they fail to represent polysemy and homonymy (e.g., assigning the exact same vector to `"bank"` as a financial institution versus a river embankment). Modern Transformer embeddings overcome this limitation by generating *contextualized* representations dynamically shaped by surrounding tokens via attention mechanisms.

---

> [!question] Drill 2: Transformer Attention Mechanics ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$)
> Explain the distinct operational roles of Query ($\mathbf{Q}$), Key ($\mathbf{K}$), and Value ($\mathbf{V}$) vectors during the self-attention step within a Transformer block, and explain why dividing by $\sqrt{d_k}$ is mathematically necessary.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Query ($\mathbf{Q}$):** Represents the active token searching the sequence ("What information am I looking for right now?").
> > * **Key ($\mathbf{K}$):** Acts as a label or index for every token in the context window ("What semantic category or descriptor do I contain?"). Dot products between $\mathbf{Q}$ and $\mathbf{K}$ yield raw compatibility scores.
> > * **Value ($\mathbf{V}$):** Represents the actual underlying content of each token. Once attention weights are normalized via softmax, they multiply the $\mathbf{V}$ vectors to pass relevant contextual information into the querying token's new representation.
> > * **Scaling Factor ($\sqrt{d_k}$):** As dimensionality $d_k$ grows large, dot products grow large in magnitude, pushing the softmax function into regions with extremely small gradients. Dividing by $\sqrt{d_k}$ scales variance back, stabilizing gradient flow during backpropagation.

---

> [!question] Drill 3: Division of Labor — Attention Heads vs. Feed-Forward Layers
> Contrast the functional division of labor between attention heads and feed-forward network (FFN) layers in a Transformer model during next-token prediction.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Attention Heads:** Function primarily as **information routers and retrieval engines**. They look across different positions in the input prompt, establishing relational links (such as coreference resolution between pronouns and nouns, or tracking subject-verb dependencies) and copying relevant context vectors from earlier in the sequence into the current token's representation.
> > * **Feed-Forward Layers:** Act primarily as **associative memory databases and pattern matchers**. FFN layers operate on each token vector *independently* (exchanging no direct information across tokens at that stage). They perform pattern matching on specific semantic phrases (e.g., recognizing television shows or historical time ranges) and execute internal vector arithmetic (such as mapping country vectors to their capitals) using weights learned from training data.