# COGS 150 Lecture 03: From Embeddings to Transformers and beyond

## What this lecture is about

N-gram models treat every word as an unrelated symbol, so they can't see that "cat" and "kitten" behave alike. The fix comes in stages. First, words become vectors learned from the company they keep (word2vec). Next, those vectors feed a neural language model that predicts the next word. Then attention lets the model look back at the words that matter, and the Transformer packages attention, feed-forward layers and position information ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=119|S119]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=95|S95]]) into the architecture ChatGPT uses under the hood ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=132|S132]]).

## Why N-gram models need better representations

N-gram models have two limits. The architectural limit: N is fixed, so a small N misses long-distance relationships and a large N runs into data sparsity. The representational limit: N-grams work on specific word tokens, so "cat" ≠ "kitten" ≠ "cats", and the model can't generalize about types of words. Smoothing helps with sparsity, but more flexible models are much more powerful. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=5|S5]]

The representational limit is the one that word vectors attack. "The quick brown fox jumps over the lazy dog" and "The fast brown fox leaps over the sleepy dog" are different strings to an N-gram model, though the swapped words have similar meanings. "My cat needs to be fed" and "My dog needs to be fed" differ the same way: cats and dogs are different but share some properties. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=6|S6]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=7|S7]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=8|S8]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=9|S9]]

So instead of the word itself, use a representation of the word. Three goals: capture something about the meaning of a word; capture similarities across different words; achieve both in a scalable way, with minimal "hard-coding". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=10|S10]]

## Vector semantics

**Lexical semantics** is the field that studies the meanings (semantics) of words (lexemes). There are many ways to think about "meaning": senses (e.g. "mouse"), synonymy (car/automobile, couch/sofa), similarity (cat/dog, muscle/bone) and connotation (Osgood, 1957). Osgood suggested representing words as points in space, an important step toward vector semantics. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=12|S12]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=13|S13]]

> [!figure] Two-axis plot: words placed by valence and arousal
> A pair of axes labeled Valence and Arousal with the words "happy", "cub", "despair", "fine" and "mediocre" scattered around them. It illustrates the idea of placing words as points in a space; points in such a space are called word vectors. ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=14|S14]])

> [!definition]
> **Vector semantics**: a word is represented by a vector, an array of numbers that places the word in some N-dimensional space. Words with similar meanings should be "nearby" in space. ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=16|S16]])

Proximity in space reflects similarity in meaning, which delivers goal #2. Because vectors are numbers, they can also be manipulated and transformed. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=15|S15]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=16|S16]] A map analogy makes the idea concrete: Washington DC at [38.9, 77] and New York at [40.7, 74] are close because their numbers are close. Language models do the same in an imaginary "word space", but with hundreds or even thousands of dimensions rather than two. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=3&selection=64,28,65,8|Lee-2026 PDF p. 3]] %%q: words with more similar meanings are placed closer together%%

The open question is where the vectors come from. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=16|S16]]

### The distributional hypothesis

> [!definition]
> **Distributional hypothesis**: the similarity in meaning between two words can be derived from the similarity in contexts in which they appear. "You shall know a word by the company it keeps." (Firth, 1957) ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=18|S18]])

An invented word makes the point. "A gub lives in trees", "How sharp are a gub's claws?", "A gub primarily hunts at night", and "I try to avoid walking alone at night, because some gubs have been sighted here" together let you infer what a gub is, from context alone. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=18|S18]]

Putting it together: represent words as points in space (this captures similarity and relatedness), words that are similar occur in similar contexts, so word vectors can be learned from how words distribute. These insights are foundational to modern LLMs. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=19|S19]]

## Count-based vectors: the naive approach

A **co-occurrence matrix** represents how often words occur in different contexts. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=20|S20]]

**Term-document matrix.** Each row is a word, each column a Shakespeare play (the "corpus"), and each cell the number of times the word appears in that play. A word's vector is its row, so the documents are the dimensions of the vector space. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=20|S20]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=21|S21]]

| | As You Like It | Twelfth Night | Julius Caesar | Henry IV |
| --- | --- | --- | --- | --- |
| battle | 1 | 0 | 7 | 13 |
| good | 114 | 80 | 62 | 89 |
| fool | 36 | 58 | 1 | 4 |
| wit | 20 | 15 | 2 | 3 |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=20|S20]])

You can also represent documents as vectors of words in theory; this is common in information retrieval (like search). [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=22|S22]]

**Term-term matrix.** Each cell counts how often a word co-occurs with another word in the corpus. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=23|S23]]

| | result | data | pie | … |
| --- | --- | --- | --- | --- |
| cherry | 9 | 8 | 442 | … |
| info | 378 | 3982 | 5 | … |
| digital | 85 | 1683 | 5 | … |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=23|S23]])

**Dimensions.** With N words and M documents, a term-document word vector has M dimensions (one per document) and a term-term word vector has N dimensions (one per word). [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=25|S25]]

### Comparing vectors: dot product and cosine

The **dot product** (or "inner product") quantifies the similarity of two vectors v and w:

$$\text{dot product}(\mathbf{v},\mathbf{w}) = \mathbf{v}\cdot\mathbf{w} = \sum_{i=1}^{N} v_i w_i = v_1 w_1 + v_2 w_2 + \dots + v_N w_N$$
where v and w are the two vectors and N is the number of dimensions. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=27|S27]] If v and w have large values in the same dimensions, the dot product is high. If they have zeros in different dimensions (they are "orthogonal"), it is low. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=27|S27]]

The catch: raw dot product also scales with the size of each vector. To control for vector length, use the **normalized dot product**, equivalent to the cosine of the angle between the vectors:

$$\text{cosine}(\mathbf{v},\mathbf{w}) = \frac{\mathbf{v}\cdot\mathbf{w}}{|\mathbf{v}||\mathbf{w}|} = \frac{\sum_{i=1}^{N} v_i w_i}{\sqrt{\sum_{i=1}^{N} v_i^2}\sqrt{\sum_{i=1}^{N} w_i^2}}$$
The denominator divides the dot product by $\sqrt{\sum_{i=1}^{N} v_i^2}$ and $\sqrt{\sum_{i=1}^{N} w_i^2}$, which controls for the length of the vectors. Identical vectors have a cosine similarity of 1. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=28|S28]]

> [!figure] Vector diagram: cherry, digital and information in a two-dimension space
> Arrows for "cherry", "digital" and "information" drawn on axes labeled Dimension 1: 'pie' and Dimension 2: 'computer'. "Cherry" points up the 'pie' axis, while "digital" and "information" lie along the 'computer' axis, with an angle marked between vectors. ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=28|S28]])

Count-based vectors are useful: they represent word meaning, can be learned from how words distribute (across documents or with other words), can be compared with cosine similarity, and can be inputs to machine learning models. But they are "sparse": lots of dimensions, lots of zeros. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=29|S29]]

## Word embeddings and word2vec

A **word embedding** is a short, dense vector, where "dense" means most dimensions are non-zero. In NLP and ML, dense vectors usually work better than sparse ones: it is easier to fit a classifier to 300-D embeddings than 100000-D vectors; dense vectors seem to capture synonymy and word similarity better; and forcing words into fewer dimensions means each dimension carries more information. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=30|S30]] The word2vec package (2013) learns word embeddings. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=30|S30]] The concept took off with Google's word2vec project in 2013, trained on millions of Google News documents. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=3&selection=92,0,92,65|Lee-2026 PDF p. 3]] %%q: Researchers have been experimenting with word vectors for decades%%

### Skip-gram with negative sampling (SGNS)

Instead of counting how often two words co-occur, SGNS trains a classifier to predict whether a given word will occur in context c. "Will 'jam' appear?" has the answer Yes with the context "apricot" and No with the context "education". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=31|S31]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=32|S32]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=33|S33]]

The key insight is **self-supervision**: the structure of language is its own training signal, so no hand-labeled data is needed. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=34|S34]]

**Step 1: the classifier.** The goal is a classifier that gives $P(+|w,c)$, the probability that context c is an actual context of word w. Two words are likely to co-occur if they have similar embeddings (a high dot product), so the classifier bases its probability on the similarity of the embeddings of w and c. That requires an embedding for every word in the vocabulary. A key issue is context window size: how many words to include as "context". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=35|S35]]

**Step 2: learning.**

1. Gather training examples of (w, c) pairs that do and don't co-occur. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=36|S36]]
2. Initialize random embeddings for each word in the vocabulary. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=36|S36]]
3. Iteratively update the embeddings so positive (+|w,c) pairs get closer and negative (-|w,c) pairs get farther apart. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=36|S36]]
4. Stop when further improvements reach diminishing returns. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=37|S37]]

The algorithm technically learns two embeddings per word: **W** (the word as target) and **C** (the word as context). When the process finishes, W is the final matrix of dense embeddings. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=36|S36]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=37|S37]]

> [!figure] Diagram: the skip-gram neural network
> A small network: a one-hot input vector (all 0s except a single 1) feeds a hidden layer of linear neurons (labeled 300 neurons), which feeds an output layer of softmax neurons, one per vocabulary word, giving the probability that a randomly chosen nearby word is that word. ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=38|S38]]; [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=39|S39]])

The details: word2vec uses a simple neural network. The input uses **one-hot encoding**, a vector of length V (the vocabulary size) that is all 0s except for a single 1. The output has a neuron for each possible vocabulary word and learns a probability distribution over them; the **soft-max** function transforms a vector of real numbers into a vector of probabilities. Weights from the input to the hidden layer are adjusted according to the accuracy of predictions. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=38|S38]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=39|S39]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=40|S40]]

- **Skip-gram**: the goal is to predict context from a word.
- **SGNS**: turns skip-gram into a binary classification task.
- Learning uses **stochastic gradient descent (SGD)**: keep changing embeddings until the loss (error) is minimized. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=41|S41]]

> [!warning] Common confusion
> The dimensions of an embedding do not "represent" anything you can name. They are not directly interpretable. ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=42|S42]])

### What embeddings are good for

word2vec produces **dense, static embeddings**: one vector per word, fixed once learned. They support measuring word similarity, finding word analogies and tracking change over time. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=43|S43]]

> [!figure] Three small diagrams: similarity, analogy, change over time
> Cosine distance between two item vectors, a parallelogram linking apple:tree with grape:vine, and the path of "broadcast" through neighbors such as sow/seed/scatter (1850s), newspapers/television/radio (1900s) and bbc (1990s). ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=43|S43]])

An analogy example: take the vector for biggest, subtract big, add small, and the closest word is smallest. Other captured relationships include Paris is to France as Berlin is to Germany, and man is to woman as king is to queen. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=4&selection=13,0,19,5|Lee-2026 PDF p. 4]] %%q: biggest, subtracted big, and added small%%

Embeddings often encode **societal biases**: the vectors for "woman" and "nurse" are often more similar than "woman" and "doctor", and detecting and de-biasing embeddings is a major NLP topic. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=44|S44]] In some models, doctor minus man plus woman yields nurse. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=5&selection=7,0,19,5|Lee-2026 PDF p. 5]] %%q: doctor minus man plus woman yields nurse%%

Static embeddings are not the end of the story. More modern models such as BERT or ChatGPT use embeddings that are **contextualized**. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=45|S45]] Why that matters: the same word can mean different things. When a word has two unrelated meanings (bank) linguists call them homonyms; two closely related meanings (magazine) are polysemy. LLMs represent the same word with different vectors depending on context, and use more similar vectors for polysemous meanings than for homonymous ones. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=5&selection=104,0,107,21|Lee-2026 PDF p. 5]] %%q: When a word has two unrelated meanings, as with bank, linguists call them%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=6&selection=0,0,0,76|Lee-2026 PDF p. 6]] %%q: LLMs like ChatGPT are able to represent the same word with different vectors%%

## Embeddings in feed-forward neural language models

A **feedforward neural network** is one in which each unit connects only "forward" to units in the next layer. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=48|S48]]

A **feed-forward neural language model** uses such a network to assign probabilities to word $w_t$ using representations of the previous words. Like an N-gram model, it predicts $w_t$ from context; unlike an N-gram model, it uses embeddings of the context words rather than the words themselves. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=49|S49]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=50|S50]] So for "I have to make sure to feed the cat", a model using embeddings should recognize that "dog" could also occur in this context, even if it never saw that sentence. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=51|S51]]

| | Advantages vs. N-grams | Disadvantages vs. N-grams |
| --- | --- | --- |
| | Can handle longer histories; better generalization; more accurate | More energy/time to train; more complex, less interpretable |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=52|S52]])

### Following "And thanks for all the ____"

To simplify, assume the context is just the previous three words. This is like a 4-gram model, with $p(w_t)$ based on the previous three words, but a neural network structures the problem. It is a **fixed context window**: we decide ahead of time how many words to include. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=54|S54]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=55|S55]]

1. **One-hot encode** each context word. "for" is the 35th word in the vocabulary V, "all" the 992nd and "the" the 451st. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=57|S57]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=58|S58]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=59|S59]]
2. **Multiply each one-hot encoding by the embedding matrix E.** These embeddings are learned, as in word2vec, and are denser (shorter and more informative) than the one-hot encodings. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=60|S60]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=62|S62]]
3. **Combine the embeddings, then multiply by learned weights** to get hidden layer activations. These hidden units are learned "representations" of the immediate context that help with prediction. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=63|S63]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=65|S65]]
4. **Multiply the hidden layer by weight matrix U and apply softmax** to get a probability distribution over the next word. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=66|S66]]

```mermaid
flowchart LR
    X["x: input layer, one-hot vectors"] -->|E| EM["e: embedding layer"]
    EM -->|W| H["h: hidden layer"]
    H -->|U| Y["y: output layer, softmax"]
    Y --> P["p(aardvark|...) ... p(fish|...) ... p(zebra|...)"]
```

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=66|S66]])

The shape of each stage:

| Stage | Symbol | Shape |
| --- | --- | --- |
| input layer (one-hot vectors) | x | \|V\|×3 |
| embedding matrix | E | d×\|V\| |
| embedding layer | e | 3d×1 |
| weights, embedding to hidden | W | d_h×3d |
| hidden layer | h | d_h×1 |
| weights, hidden to output | U | \|V\|×d_h |
| output layer (softmax) | y | \|V\|×1 |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=66|S66]])

All of these weights are learned, so they are updated to make better and better predictions. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=67|S67]] Embeddings are sometimes pre-trained (e.g. with word2vec) and "frozen", and sometimes learned in the course of language modeling. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=73|S73]]

### Training a feed-forward language model

Training learns parameters ("weights") that make predictions $Y'$ as close as possible to actual values $Y$ ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=68|S68]]). First, define a **loss function**. When there is only a single "right answer", use the negative log likelihood assigned to the true answer (cross-entropy):

$$L_{CE}(\hat{\mathbf{y}},\mathbf{y}) = -\log \hat{\mathbf{y}}_c$$
Here $\hat{\mathbf{y}}$ is the output, $\mathbf{y}$ is the true answer, and $\hat{\mathbf{y}}_c$ is the probability assigned to the correct one. Higher probability on the true answer gives lower loss; lower probability gives higher loss. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=68|S68]] In "And thanks for all the fish", a "good" model should have assigned 100% probability to "fish". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=69|S69]]

Parameters are then updated to minimize this loss. Because neural networks have many parameters, this requires **error back-propagation** ("backprop"). [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=70|S70]]

**Why backprop.** With a single-layer network, gradient descent is straightforward: calculate the derivative of the loss, multiply by a learning rate, and update toward the minimum. In a multi-layer ("deep") network that would only update the last layer, so the loss must be propagated through each layer. Each layer can be viewed as a function, so the loss propagates by the chain rule (a series of partial derivatives). [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=71|S71]]

In practice, training is a forward pass (check whether the output is right) followed by a backward pass in which backpropagation "walks backwards" through the network to estimate how much to change each weight. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=19&selection=3,0,3,31|Lee-2026 PDF p. 19]] %%q: tightening and loosening valves%% Models start with random weights (175 billion of them in the largest GPT-3) and gradually adjust as they see hundreds of billions of words. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=17&selection=14,0,14,73|Lee-2026 PDF p. 17]] %%q: A key innovation of LLMs is that they don’t need explicitly labeled data.%%

Training is also complicated because learning the parameters of a multi-layer model is a **non-convex optimization problem**, so "best practices" help: [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=72|S72]]

| Practice | What it does |
| --- | --- |
| Stochastic gradient descent | Update parameters using small "batches" rather than the entire dataset |
| Initialization techniques | Initialize weights to small, random numbers |
| Dropout | Randomly "drop" some units during training, a kind of regularization |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=72|S72]])

## Attention

**Attention** is a mechanism that, metaphorically, allows an LLM to "focus" (or "attend") on specific elements in a sequence. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=75|S75]]

Why it is needed: accurate predictions often depend on words from a while ago. In "Check the program log and find out whether it ran please" versus "Check the battery log and find out whether it ran down please", what follows "whether it ran" depends on "program" or "battery" far back in the sequence. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=76|S76]] Attention also helps identify relationships between elements, as in "The animal didn't cross the street because it was tired", where the model must connect "it" to the right word. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=78|S78]]

### Dot-product attention

Attention is a way to represent the model's current state in a single fixed-length vector by focusing on what is most relevant. **Dot-product attention** implements "relevance" as embedding similarity: the dot product between every pair of words is used to build a custom, context-dependent vector. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=81|S81]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=82|S82]]

Worked on "The cat sat on ___", with "on" as the current word. Each word (V1 to V4) is represented by an embedding, and the dot product captures embedding similarity. The made-up dot-product values are then soft-maxed into a probability distribution, which gives the attention weights: [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=84|S84]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=85|S85]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=86|S86]]

| | Word | dot product | after soft-max |
| --- | --- | --- | --- |
| V1 | The | .2 | .2 |
| V2 | cat | .1 | .18 |
| V3 | sat | .1 | .18 |
| V4 | on | 1 | .44 |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=87|S87]])

The soft-max function is $\sigma(x)_j = \frac{e^{x_j}}{\sum_k e^{x_k}}$. The example numbers are made up for illustration. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=87|S87]] Each attention weight represents the "relevance" of V_n to "on". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=87|S87]]

The weights then build the new context vector as a weighted average over all hidden states:

$$\mathbf{c}_i = \sum_j \alpha_{ij}\,\mathbf{h}_j^{e}$$
Here $\alpha_{ij}$ are the attention weights (labeled Global align weights) and $\mathbf{h}_j^{e}$ are the hidden states they weight. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=88|S88]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=89|S89]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=92|S92]] Predictions are now weighted by different elements of the sequence depending on their relevance. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=92|S92]]

```mermaid
flowchart LR
    A["Hidden states"] --> B["Compute attention weights"]
    B --> C["Use attention weights to create new context vector"]
    C --> D["Predictions weighted by relevance"]
```

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=89|S89]]; [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=90|S90]]; [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=91|S91]]; [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=92|S92]])

The dot product is still a coarse measure of attention. In theory this can be done at each layer of a network, and "we can do better". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=93|S93]]

## Transformers

The **Transformer** is a neural network architecture that uses multi-head self-attention. Its four ingredients: a fixed context window, self-attention, multiple attention "heads" (multi-head self-attention) and positional embeddings. The fixed context window is why you hear about the "context window size" of models like ChatGPT and Claude. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=95|S95]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=96|S96]]

### Self-attention: match-making for words

In **self-attention**, the relevance of each word to each other word is calculated in context and shared, informing the model's predictions. Three roles: [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=98|S98]]

| Role | What it is |
| --- | --- |
| Query (Q) | Representation of the current word, used to score against all other words in the sequence |
| Key (K) | Labels for the other words, which we "match" against in our search |
| Value (V) | The "content" of each word, weighed by attention scores |

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=98|S98]])

Take "A robot must obey the orders given it…", looking for words relevant to "it". The key for each word is like a label on a folder in a filing cabinet, and the values are the contents of those folders. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=100|S100]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=101|S101]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=102|S102]] Concretely, each word makes a checklist describing what it is looking for (the query vector) and one describing its own characteristics (the key vector). The network compares each key to each query with a dot product to find the best match, then transfers information from the word that produced the key to the word that produced the query. In the sentence about John and his bank, the query for "his" might effectively ask for a noun describing a male person, which matches the key for "John". [[Timothy B. Lee (2026) LLMs Explained.pdf#page=10&selection=19,0,19,76|Lee-2026 PDF p. 10]] %%q: You can think of the attention mechanism as a matchmaking service for words.%%

Steps:

1. Multiply the query by the key vector for each pair to get attention scores, then normalize and soft-max them into a probability distribution. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=103|S103]]
2. Multiply (and sum) the attention scores by the value vectors. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=104|S104]]
3. The result is the new contextualized embedding for "it". [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=105|S105]]

In an **auto-regressive** model, attention scores are computed between each word $w_t$ and every word before it in the context window; attention is prevented from "looking ahead" at future words. The process is **quadratic** in compute time: the dot product must be computed between every pair of tokens in the input. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=106|S106]]

### A closer look at X3

To compute self-attention for X3 (three words, X1 to X3): [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=107|S107]]

1. For each word, compute key, query and value vectors. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=108|S108]]
2. Compute the relevance of X1, X2 and X3 to X3. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=109|S109]]
3. Soft-max these to get attention scores. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=113|S113]]
4. Use the attention scores to weigh the value vectors. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=114|S114]]
5. The result is a new embedding Y3, which "folds in" the relevant information from X1 and X2 into X3. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=115|S115]]

```mermaid
flowchart BT
    X["x1, x2, x3"] --> G["Generate key, query, value vectors"]
    G --> C["Key/Query comparisons"]
    C --> S["Softmax"]
    S --> W["Weight and sum value vectors"]
    W --> Y["y3: output vector"]
```

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=117|S117]])

**Where Q, K, V come from.** During training the model also learns weight matrices $\mathbf{W^Q}$, $\mathbf{W^K}$ and $\mathbf{W^V}$, which multiply the input X ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=117|S117]]):

$$\mathbf{Q} = \mathbf{X}\mathbf{W^Q};\quad \mathbf{K} = \mathbf{X}\mathbf{W^K};\quad \mathbf{V} = \mathbf{X}\mathbf{W^V}$$
They are learned like standard weights, by iteratively updating through back-propagation. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=117|S117]]

### The Transformer block

A Transformer "block" contains a self-attention layer, feed-forward layers, residual connections and normalizing layers. Self-attention computes new, context-dependent representations for each token. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=119|S119]]

- **Residual connection**: projects directly from a lower layer to a higher layer without passing through the intermediate layer. Implemented by adding a layer's input to its output before passing it forward, e.g. "dog" + Self-Attention("dog"). [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=120|S120]]
- **Layer normalization**: keeps the values of a hidden layer within a range that facilitates gradient-based training, similar to a z-score. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=121|S121]]
- **Feed-forward network (FFN)**: the vectors are then passed to it. In GPT-2 and GPT-3 the FFN has two layers. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=122|S122]]

> [!figure] Diagram: GPT-3's feed-forward network
> A two-layer network with an input word vector (12,288 values), a hidden layer (49,152 neurons), an output layer (12,288 neurons) and an output word vector (12,288 values). ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=122|S122]])

```mermaid
flowchart BT
    I["x1 x2 x3 ... xn"] --> SA["Self-Attention Layer"]
    SA -->|"residual connection"| LN1["Layer Normalize"]
    LN1 --> FF["Feedforward Layer"]
    FF -->|"residual connection"| LN2["Layer Normalize"]
    LN2 --> O["yn"]
```

([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=123|S123]])

A block is also called a **decoder block**, and models like GPT-2 and GPT-3 have many of them: GPT-2 "small" has 12 layers (blocks) while GPT-2 "XL" has 48. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=123|S123]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=125|S125]]

### Multi-head attention

In **multi-head attention**, each layer has multiple attention "heads", each with its own learnable weights for producing queries, keys and values. Each head might learn to track a different kind of relationship. The over-simplified example: one head tracks syntax, another proper names, another events. What heads actually do is a topic for later, under probing and mechanistic interpretability. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=127|S127]]

### Positional embeddings

Attention alone doesn't say where each token sits, so Transformers use **positional embeddings** to track order. Input embeddings are combined with embeddings specific to each position in a sequence. To learn them, start with random embeddings for each position (1, 2, 3, …). Once learned, add the positional embeddings to the word embeddings: the composite embeddings reflect both the word and its position. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=128|S128]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=129|S129]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=130|S130]]

> [!figure] Diagram: composite embeddings for "Janet will back the bill"
> Each word's embedding is added to a position embedding (1 to 5) to give a composite embedding, which enters the stack of Transformer blocks. ([[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=130|S130]])

### Where this leaves you

Transformers are very complicated systems and there is still a lot to learn about why the architecture works; one practical benefit is that, so far, they are relatively easy to train. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=131|S131]] ChatGPT uses a Transformer model (plus some other stuff). GPT stands for Generative Pre-trained Transformer; what "pre-trained" means comes later. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=132|S132]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=133|S133]]

## Reading: what the layers do in a real LLM

Each Transformer layer works in two steps: in the attention step, words "look around" for other words with relevant context and share information; in the feed-forward step, each word "thinks about" the information gathered and tries to predict the next word. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=9&selection=47,0,50,56|Lee-2026 PDF p. 9]] %%q: In the attention step, words “look around” for other words that have relevant%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=10&selection=2,0,5,50|Lee-2026 PDF p. 10]] %%q: In the feed-forward step, each word “thinks about” information gathered in%%

- **Hidden state**: the new vectors a layer passes on, which add context (such as which words are verbs, what "bank" or "his" refers to). The largest GPT-3 has 96 layers and 12,288-dimensional word vectors, which work as "scratch space" for notes about each word's context. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=8&selection=15,35,15,82|Lee-2026 PDF p. 8]] %%q: These new vectors, known as a hidden state, are%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=9&selection=4,0,4,72|Lee-2026 PDF p. 9]] %%q: dimensions—that is, each word is represented by a list of 12,288 numbers%%
- **Heads in parallel**: each attention layer has several heads, each focusing on a different task (pronouns to nouns, homonym meanings, two-word phrases). The largest GPT-3 has 96 layers with 96 heads each, so 9,216 attention operations per predicted word. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=11&selection=12,0,12,81|Lee-2026 PDF p. 11]] %%q: The largest version of GPT-3 has 96 layers with 96 attention heads each, so GPT-3%%
- **A real circuit**: for the Mary and John prompt, GPT-2 predicted "Mary", using nine attention heads in three groups: Name Mover Heads, Subject Inhibition Heads and Duplicate Token Heads. Even so, a full explanation of that one prediction is far away. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=12&selection=8,0,8,24|Lee-2026 PDF p. 12]] %%q: Subject Inhibition Heads%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=12&selection=46,0,46,69|Lee-2026 PDF p. 12]] %%q: In short, these nine attention heads enabled GPT-2 to figure out that%%
- **Feed-forward layers**: they analyze each word in isolation, with no information exchanged between words at that stage, but can use what attention already copied in. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=13&selection=12,6,12,61|Lee-2026 PDF p. 13]] %%q: No information is exchanged between words at this stage%% Neurons in the hidden layer match patterns, and patterns get more abstract in later layers: early layers match specific words, later layers match phrases in broader semantic categories. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=14&selection=27,0,27,73|Lee-2026 PDF p. 14]] %%q: A neuron in layer 1 matched sequences of words ending with “substitutes.”%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=15&selection=1,0,1,84|Lee-2026 PDF p. 15]] %%q: to match specific words, whereas later layers matched phrases that fell into broader%%
- **Division of labor**: attention heads retrieve information from earlier words in a prompt, while feed-forward layers let the model "remember" information that is not in the prompt, so they act like a database of what was learned in training. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=16&selection=78,0,78,43|Lee-2026 PDF p. 16]] %%q: This division of labor holds more generally%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=17&selection=0,0,0,48|Lee-2026 PDF p. 17]] %%q: “remember” information that’s not in the prompt.%%

## Reading: scale and what it might mean

GPT-3 was trained on a corpus of roughly 500 billion words. Model size grew from GPT-1 (2018, 768-dimensional vectors, 12 layers, 117 million parameters) to GPT-3 (2020, 12,288-dimensional vectors, 96 layers, 175 billion parameters). [[Timothy B. Lee (2026) LLMs Explained.pdf#page=19&selection=34,17,34,82|Lee-2026 PDF p. 19]] %%q: GPT-3 was trained on a corpus of approximately 500 billion words.%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=20&selection=4,0,4,77|Lee-2026 PDF p. 20]] %%q: OpenAI’s first LLM, GPT-1, was released in 2018. It used 768-dimensional word%% Theory-of-mind results for LLMs are contested: some read them as evidence of emergent reasoning, others suggest task confounds (a clever-Hans effect), and some call LLMs "stochastic parrots". [[Timothy B. Lee (2026) LLMs Explained.pdf#page=22&selection=18,0,18,63|Lee-2026 PDF p. 22]] %%q: successful performance is attributable to confounds in the task%% [[Timothy B. Lee (2026) LLMs Explained.pdf#page=24&selection=0,0,2,31|Lee-2026 PDF p. 24]] %%q: insist that language models are “stochastic parrots” that merely repeat increasingly%%

## Know for the exam

- [ ] Explain the two limitations of N-gram models (architectural and representational) and how a word representation addresses the second. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=5|S5]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=10|S10]]
- [ ] State the distributional hypothesis and use it to explain how word vectors can be learned. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=18|S18]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=19|S19]]
- [ ] Contrast sparse count-based vectors (term-document and term-term matrices) with dense embeddings; give the dimensionality of each count-based type. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=25|S25]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=30|S30]]
- [ ] Compute and interpret dot product and cosine similarity, and say why cosine normalizes for length. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=27|S27]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=28|S28]]
- [ ] Describe how SGNS learns embeddings: positive and negative (w, c) pairs, self-supervision, the W and C embeddings, one-hot input, softmax output, SGD. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=34|S34]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=36|S36]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=41|S41]]
- [ ] Say what embeddings are used for, why they can encode bias, and how contextualized embeddings differ from static ones. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=43|S43]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=44|S44]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=45|S45]]
- [ ] Walk through a feed-forward language model from one-hot inputs through E, the hidden layer and U with softmax, and explain its advantages and disadvantages against N-grams. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=52|S52]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=66|S66]]
- [ ] Write and interpret the cross-entropy loss, and explain why multi-layer networks need backprop. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=68|S68]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=71|S71]]
- [ ] Explain attention, then dot-product attention with the weights and weighted-average steps. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=75|S75]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=87|S87]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=92|S92]]
- [ ] Define query, key and value, and describe self-attention step by step, including where Q, K and V come from. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=98|S98]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=115|S115]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=117|S117]]
- [ ] Name the parts of a Transformer block (self-attention, feed-forward, residual connections, layer normalization) and what each does. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=119|S119]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=120|S120]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=121|S121]]
- [ ] Explain multi-head attention and positional embeddings, and why Transformers have a fixed context window. [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=96|S96]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=127|S127]] [[COGS 150 Lecture 03 Slides - Embeddings to Transformers.pdf#page=130|S130]]
- [ ] Explain the division of labor between attention heads and feed-forward layers. [[Timothy B. Lee (2026) LLMs Explained.pdf#page=16&selection=78,0,78,43|Lee-2026 PDF p. 16]] %%q: This division of labor holds more generally%%
