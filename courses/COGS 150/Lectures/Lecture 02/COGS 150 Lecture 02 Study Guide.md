# COGS 150 Lecture 02: Language Modeling

## What this lecture is about

A language model assigns probabilities to words and to sequences of words, and n-gram models are the simplest way to build one: count how often words follow other words in a corpus and turn the counts into probabilities ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=13|S13]]). You build up from unigrams to bigrams to general N-grams, see how to generate text and score whole sentences, and learn how models are evaluated with perplexity on held-out data. The second half is about what goes wrong when a model meets words or word sequences it never saw in training, and the smoothing methods that repair it ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=77|S77]]).

## What a language model is

A language model assigns a probability to a word or a sequence of words, typically in some context and order ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=13|S13]]). Two contrasts show what that means. The same words in different orders get different probabilities: "I saw three people standing on the sidewalk" should beat a scrambled version. The same context with a different final word does too: "Please turn your homework in." should beat "Please turn your homework refrigerator." A language model should be able to work out which words and word sequences are most likely ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=13|S13]]). A language model, put formally, assigns a probability to each possible next word ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=1&selection=61,36,65,26|Jurafsky-2026 p. 1]] %%q: More formally, a language model assigns a probability to each possible next word%%).

Many ways of building a language model share three ingredients ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=16|S16]]):

- **Language:** the model deals with words (or characters).
- **Probabilities:** it relies on probability theory.
- **Order:** language unfolds over time.

The title slide's toy example shows the idea: after "This is", the model sends probability .75 to "good" and .25 to "bad" ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=14|S14]]).

```mermaid
flowchart LR
    A["This"] -->|1| B["is"]
    B -->|.75| C["good"]
    B -->|.25| D["bad"]
```

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=14|S14]])

### Why bother

There are theoretical and applied motivations. Theoretically, language models help us understand language and cognition by asking what can be learned from the statistics of language: grammar, meaning, reasoning ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=17|S17]]). Practically, they serve downstream tasks such as auto-correct, speech recognition, machine translation and assistive technology ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=17|S17]]).

### Where n-grams sit

All approaches to language modeling revolve around statistical learning. N-gram models are one family of statistical language models; "neural" models are another family, containing RNNs and Transformers, with ChatGPT inside the Transformers ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=18|S18]]). Today's focus is the n-gram family ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=19|S19]]).

```mermaid
flowchart TB
    subgraph SLM["Statistical language models"]
        NG["n-gram models"]
        subgraph NEU["neural models"]
            RNN["RNNs"]
            subgraph TR["Transformers"]
                CG["ChatGPT"]
            end
        end
    end
```

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=18|S18]])

## Unigrams: the simplest model

In a unigram model, the probability of a word $w_t$ is simply the probability of that word occurring in isolation, that is, its relative frequency. It is the simplest and least successful approach to language modeling ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=21|S21]]).

To score the last word of "Please turn your homework in." or "Please turn your homework over.", count how often the word occurs and divide by how many words there are in total ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=22|S22]]):

$$P(\text{"}in\text{"}) = \frac{count(\text{"}in\text{"})}{Size\ of\ corpus}$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=22|S22]]

Here $count("in")$ is how often "in" occurs and $Size\ of\ corpus$ is how many words there are in total. A corpus is a large body of text, for example all of Wikipedia ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=22|S22]]).

The flaw is that neither $P(\text{"}in\text{"})$ nor $P(\text{"}over\text{"})$ takes context into account ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=24|S24]]). Scoring a whole sequence makes the problem sharper, because a unigram model treats each word as independent, so the sequence probability is a plain product ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=26|S26]]):

$$P(w_{1:n}) = p(w_1) * \cdots * p(w_n)$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=26|S26]]

Here $w_{1:n}$ is the word sequence from the first word to the $n$th and $p(w_i)$ is the unigram probability of each word. Unigram models aren't very good because the same word isn't always equally likely ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=26|S26]]).

## Bigrams: condition on the previous word

A bigram (2-gram) model conditions the probability of a word $w_t$ on the preceding word $w_{t-1}$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=27|S27]]). Take "Please turn your homework ____." and ask how likely "in" is versus "refrigerator" right here ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=27|S27]]).

The general bigram estimate is a ratio of counts ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=38|S38]]):

$$P(w_t|w_{t-1}) = \frac{C(w_{t-1}w_t)}{C(w_{t-1})}$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=38|S38]]

Here $C(w_{t-1}w_t)$ is the number of times the two-word sequence occurs in the corpus, and $C(w_{t-1})$ is the number of times the preceding word occurs ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=38|S38]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=30|S30]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=31|S31]]). This is a conditional probability ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=28|S28]]).

Why is the denominator the count of the previous word? Out of all the times "homework" appears, the ratio asks what percentage are followed by "in" ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=32|S32]]). Formally, divide the bigram count by the sum of bigram counts sharing the same first word, which equals that word's unigram count ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=4&selection=125,17,126,34|Jurafsky-2026 p. 4]] %%q: normalizing means dividing by some total count so that the resulting probabilities fall between 0 and 1%%).

Why condition on "homework in" and not the whole phrase "please turn your homework in"? A bigram model only cares about the immediately preceding word ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=30|S30]]). That is the **Markov assumption**: knowing only $w_{t-1}$, we can make pretty good predictions about $w_t$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=38|S38]]). The motivation is that any particular long context might never have occurred before, so the history is approximated by just the last few words ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=3&selection=173,31,178,5|Jurafsky-2026 p. 3]] %%q: we can approximate the history by just the last few words%%).

> [!definition] Markov assumption
> The probability of the next word is predicted from only the preceding word (for a bigram model), not from the whole history ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=38|S38]]). Stated plainly, it is the assumption that the probability of a word depends only on the previous word ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=3&selection=263,0,263,79|Jurafsky-2026 p. 3]] %%q: The assumption that the probability of a word depends only on the previous word%%).

### Worked example: "in" versus "refrigerator"

Counts for the two bigrams come from a corpus; the example uses roughly 350M occurrences of "homework" ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=34|S34]]).

| Step | "in" | "refrigerator" |
| --- | --- | --- |
| Count of the bigram, C("homework in") or C("homework refrigerator") | ~6M | 0.03M |
| Count of "homework" | ~350M | ~350M |
| Probability | .017 | .0001 |

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=34|S34]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=36|S36]])

Read that as: out of all the words that could occur, "in" is about 1.7% likely after "homework" ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=34|S34]]). Set side by side, the bigram model puts "in" at 1.7% and "refrigerator" at .01%, making "in" about 170x more likely than "refrigerator" here ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=37|S37]]).

### Start and end symbols

To train on a corpus, mark where each sequence starts and ends with special characters, <s> and </s>. Some words are especially likely at the start or end, and the markers will be important for measuring the probability of an entire sequence ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=40|S40]]). The mini-corpus is a very small corpus of three sentences ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=40|S40]]):

```
<s> I am Sam </s>
<s> Sam I am </s>
<s> I do not like green eggs and ham </s>
```

Counting from it gives part of a simple bigram model "trained" on a very small corpus ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41|S41]]):

| Probability | Value |
| --- | --- |
| $P(\text{I}\mid\text{<s>})$ = 2/3 | .67 [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41\|S41]] |
| $P(\text{Sam}\mid\text{<s>})$ = 1/3 | .33 [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41\|S41]] |
| $P(\text{am}\mid\text{I})$ = 2/3 | .67 [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41\|S41]] |
| $P(\text{</s>}\mid\text{Sam})$ = 1/2 | 0.5 [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41\|S41]] |
| $P(\text{Sam}\mid\text{am})$ = 1/2 | .5 [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41\|S41]] |
| $P(\text{do}\mid\text{I})$ = 1/3 | .33 [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41\|S41]] |

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=41|S41]])

### Probability of a whole sequence

Using the chain rule, the probability of an entire sequence decomposes into a product ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=43|S43]]):

$$P(w_{1:n}) = P(w_1)P(w_2|w_1)P(w_3|w_{1:2})\ldots P(w_n|w_{1:n-1}) = \prod_{k=1}^{n} P(w_k|w_{1:k-1})$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=43|S43]]

Here $w_{1:n}$ is the word sequence, $P(w_k|w_{1:k-1})$ is the probability of the $k$th word given all the words before it, and the big product runs $k$ from 1 to $n$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=43|S43]]). The chain rule alone doesn't help much, because we can't count what follows every long string; the Markov assumption is what makes each factor computable ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=3&selection=166,0,166,56|Jurafsky-2026 p. 3]] %%q: any particular context might have never occurred before!%%).

> [!example] Worked example
> Score <s> I am Sam </s> with the bigram probabilities above. Multiply one factor per word: $P(\text{<s>}) * P(\text{I}\mid\text{<s>}) * P(\text{am}\mid\text{I}) * P(\text{Sam}\mid\text{am}) * P(\text{</s>}\mid\text{Sam})$, which is 1 * 0.67 * 0.67 * 0.5 * 0.5 = 0.11 ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=43|S43]]).

### Log probabilities

In practice, models add log probabilities instead of multiplying raw ones, because the product of raw probabilities tends to be very small and causes underflow on computers ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=44|S44]]). Adding in log space is equivalent to multiplying in linear space ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=6&selection=340,23,341,54|Jurafsky-2026 p. 6]] %%q: Adding in log space is equivalent to multiplying in linear space, so we combine log probabilities by adding them.%%).

A reminder of how the log behaves ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]]):

- log of $x>1$ is positive, and increases more slowly than $x$. [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]]
- log of $x<1$ is negative. [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]]
- log of $x=1$ is 0. [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]]
- log approaches $-\infty$ as $x$ approaches 0. [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]]

> [!figure] Line plot: the log curve
> A curve that crosses zero at $x=1$, rises slowly for larger $x$, and plunges steeply toward negative values as $x$ shrinks toward 0. ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]])

The last fact matters later, when a zero probability turns into an infinitely negative log ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=76|S76]]).

### Generating text from a bigram model

A 2-gram model can also generate text: picture moving through a graph, choosing each next word by the edge probabilities ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=46|S46]]).

```mermaid
flowchart LR
    S["#lt;s#gt;"] -->|.67| I1["I"]
    S -->|.33| Sam["Sam"]
    I1 -->|.67| am["am"]
    I1 -->|.33| do["do"]
    Sam -->|.5| I2["I"]
    Sam -->|.5| E["#lt;/s#gt;"]
```

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=46|S46]])

Any walk through this graph is just one possible path ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=49|S49]]).

### Strengths and limits of bigrams

The key question is how far back is far enough. A bigram model is pretty simple to build and interpret, but looking only at the preceding word doesn't always work well, because sometimes you need more context ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=50|S50]]).

## Generalizing to N-grams

An N-gram model conditions the probability of word $w_t$ on the preceding $N-1$ words, so it models the probability of sequences of size $N$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]]).

$$P(w_t|w_{t-1}) = \frac{C(w_{t-1}w_t)}{C(w_{t-1})} \quad \text{(bigram)}$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]]

$$P(w_t|w_{t-N+1:t-1}) = \frac{C(w_{t-N+1:t-1}w_t)}{C(w_{t-N+1:t-1})} \quad \text{(N-gram)}$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]]

The subscript $t-N+1:t-1$ spans the words from the one $N-1$ words behind the current word up to the word just before it, and $w_t$ is the current word ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=52|S52]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]]).

An n-gram is a sequence of n words: a bigram has two, a trigram three ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]], [[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=2&selection=18,16,22,5|Jurafsky-2026 p. 2]] %%q: An n-gram is a sequence of n words%%). With a trigram model, the first words of a sentence need two start pseudo-words ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=7&selection=46,0,46,31|Jurafsky-2026 p. 7]] %%q: we use two pseudo-words for the first trigram%%).

### Trade-offs of a larger N

| Larger N helps | Larger N hurts |
| --- | --- |
| More accurate predictions | Data sparsity |
| Better handling of long-distance dependencies | Issues with generalization |
| | Requires more memory |

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=53|S53]])

**More accurate predictions.** As N increases, the model has more context, so it should predict the next word better. In the limit, an LM would just recreate the exact sentences it has seen ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=55|S55]]). That is the same thing that leads to data sparsity.

**Data sparsity.** As N increases, there are many more possible sequences of length N, so a specific sequence is less likely to have been observed before. Data sparsity occurs when an N-gram model must evaluate a sequence it hasn't observed. An 18-word sentence such as the "Today in COGS 150 ..." example is unlikely to have been observed exactly ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=57|S57]]).

**Long-distance dependencies.** Take "The dog that you are watching for your sisters ____ (eat/eats)". The question is how big N needs to be to correctly predict the relative probabilities of the next words ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=58|S58]]).

> [!warning] Common confusion
> The letter N has two uses. In an N-gram model it is the size of the sequence ($N-1$ words of context) ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]]). In the perplexity formula it is the number of words in the sequence ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=64|S64]]), and in the Laplace formula it is the unnamed $N$ in the denominator ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=83|S83]]). Check which one a formula means.

## Evaluating language models

A language model assigns probabilities to sequences of words, so the key insight is that a good language model should assign higher probabilities to actual sequences of words. A good LM should give the real sentence ("I saw three people standing on the sidewalk") higher probability than the scrambled one ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=60|S60]]).

### Perplexity

Perplexity is the inverse probability an LM assigns to sequences of words, normalized by the number of words, and it is used to evaluate LMs ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=64|S64]]).

$$\text{perplexity}(W) = P(w_1w_2\ldots w_N)^{-\frac{1}{N}} = \sqrt[N]{\frac{1}{P(w_1w_2\ldots w_N)}}$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=64|S64]]

Here $W$ is the evaluation sequence, $w_1 \ldots w_N$ are its words, $P(w_1w_2\ldots w_N)$ is the probability the LM assigns to the whole sequence (the product of the probabilities of its words), and $N$ is the number of words ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=64|S64]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=61|S61]]). Build it in three moves: take the product of the probabilities assigned to each word, take the inverse of that product, then normalize by $N$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=63|S63]]).

A better LM has lower perplexity. A better LM assigns higher probability to actual sequences, and so its inverse probability, the perplexity, is lower. A worse LM is more "perplexed" (confused) by actual sequences of words ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=64|S64]]). The higher the probability of the word sequence, the lower the perplexity ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=9&selection=169,46,170,35|Jurafsky-2026 p. 9]] %%q: the higher the probability of the word sequence, the lower the perplexity.%%).

Normalizing by $N$ matters because raw probability shrinks as the text gets longer, so a per-word metric lets you compare across texts of different lengths ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=63|S63]], [[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=9&selection=34,48,35,27|Jurafsky-2026 p. 9]] %%q: the probability of a test set gets smaller the longer the text%%).

**Perplexity and N.** Usually more context (larger N) gives better predictions and lower perplexity, so a trigram model is usually better than a unigram model. The exception is when N is so large that it causes problems with generalization ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=66|S66]]).

### Training and testing

Which sequences should you evaluate on? Train the LM on one part of a corpus, then test it on another part it hasn't seen. The two parts must not overlap. If an LM is tested on data it was trained on, its performance may be artificially high, which is called **data contamination** ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=68|S68]]).

```mermaid
flowchart TB
    A["Original corpus"] --> B["Training set"]
    A --> C["Testing set"]
```

No overlap between the two sets ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=68|S68]]).

The training set is used to learn the probabilities for an N-gram model. The test set is used to evaluate whether that model generalizes well ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=69|S69]]). For some purposes you might also carve out a validation set to tune hyperparameters ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=69|S69]]). Test sentences that leak into the training corpus get an artificially high probability ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=8&selection=71,61,72,25|Jurafsky-2026 p. 8]] %%q: we will mistakenly assign it an artificially high probability when it occurs in the test set%%). Testing again and again after each change tunes the model to the test set, so use a development set for that and run the test set once or very few times ([[Jurafsky & Martin (2026) Ch 3 N-Grams.pdf#page=8&selection=92,8,93,5|Jurafsky-2026 p. 8]] %%q: we only want to run our model on the test set once, or a very few number of times%%).

So the evaluation recipe is: measure perplexity (lower is better), fit the LM on a training set and evaluate it on a test set. The same principle applies to other machine learning models ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=70|S70]]).

> [!definition] Entropy
> A measure of information: the number of bits of information needed to encode a particular language decision, like picking a word ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=71|S71]]).

## Zeros: when the model meets the unseen

Any language model depends in part on its training corpus, and any corpus is limited: it won't contain every possible combination of words ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=73|S73]]). This is where the problem of generalization comes in ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=72|S72]]).

> [!example] Worked example
> In the Wall Street Journal corpus, the words seen after "denied the" are allegations (4), speculation (2), rumors (1) and report (1), eight in all, so the conditional probabilities are 4/8, 2/8, 1/8 and 1/8. Words never seen there (loan, offer, claim, opportunity) each have count 0, so each gets conditional probability 0 ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=73|S73]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=74|S74]]).

| Word after "denied the" | Count | Conditional probability |
| --- | --- | --- |
| allegations | 4 | P(allegations \| denied the) = 4/8 |
| speculation | 2 | P(speculation \| denied the) = 2/8 |
| rumors | 1 | P(rumors \| denied the) = 1/8 |
| report | 1 | P(report \| denied the) = 1/8 |
| loan, offer, claim, opportunity | 0 | 0 |

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=74|S74]])

Why are zeros a problem? If any word in the test set is assigned 0%, the probability of the entire test set becomes 0, and you can't divide by zero when computing perplexity. Log probabilities fail too, since log(0) = $-\infty$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=76|S76]]). Having zeros messes up lots of things for the model, so we need a way to deal with words and sequences we haven't seen ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=77|S77]]).

There are two sources of zeros ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=77|S77]]): sequences that never occurred in training, and out-of-vocabulary words that weren't seen at all.

### Unknown words

Some words, especially rare ones, may by chance occur only in the test set. These are out of vocabulary (OOV) words. If an LM hasn't observed a word before, p(word) = 0. A common fix is to replace them with an unknown word symbol, <unk> ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=78|S78]]). The approach has three steps ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=79|S79]]):

1. Set your vocabulary in advance ("V").
2. Convert any words not in V to <unk>.
3. Estimate p(<unk>) like any normal word.

The size of the vocabulary determines LM perplexity, so you can only compare LMs with an equivalent $|V|$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=79|S79]]).

### Known word, unseen context: smoothing

Another case is a word we know that has never been seen in a particular context $c$, so $p(w|c) = 0$ ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=81|S81]]). The common solution is **smoothing**: removing probability from more frequent events and re-assigning it to events we haven't seen ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=81|S81]]).

The simplest approach is Laplace smoothing, which adds one to each possible N-gram. It is illustrated here with the unigram case ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=81|S81]]):

$$P(w_i) = \frac{c_i}{N} \longrightarrow P_{\text{Laplace}}(w_i) = \frac{c_i + 1}{N + V}$$ [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=81|S81]]

Here $V$ is the size of the vocabulary; $c_i$ and $N$ are not defined on the slides ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=83|S83]]). Why add $V$ to the denominator? Because 1 is added to each word in the vocabulary, the total count has to grow by the size of the vocabulary ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=83|S83]]). Often this results in too much smoothing, so there is a range of other techniques ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=84|S84]]).

The goal of every smoothing method is to redistribute probability to rare or unseen events ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86|S86]]):

| Technique | How it works |
| --- | --- |
| Laplace smoothing | Add some parameter $k$ to each N-gram count; a larger $k$ redistributes more probability mass [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86\|S86]] |
| Back-off | If $p(w\|c)=0$, "back off" to a context that is known, e.g. if the trigram isn't known, look at the bigram probability [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86\|S86]] |
| Interpolation | Combine estimates from unigram, bigram, etc., using some weight parameter to combine probabilities from multiple N-gram models [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86\|S86]] |
| Kneser-Ney | Modify probabilities using contextual information; updates are based on how often "w" appears in different contexts [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86\|S86]] |

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86|S86]])

Predicting the next word starts to seem pretty complicated ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=87|S87]]).

## Summary and what comes next

- A language model (LM) assigns probabilities to sequences of words.
- An N-gram LM assigns probabilities to a word given the previous N - 1 words.
- LMs are evaluated using perplexity: fit on a training set, evaluate on a test set ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=88|S88]]).
- Larger N tends to give more accurate predictions but can cause data sparsity ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=88|S88]]).
- Various smoothing techniques deal with unknown words or unknown sequences.

([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=88|S88]])

Lab 1 on n-gram models comes next, and the next lecture covers Transformers, attention, fine tuning and RLHF ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=92|S92]]). Distributional semantics, vector semantics and word embeddings are also listed as topics for the course meeting; they are not developed here ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=2|S2]]).

## Know for the exam

- [ ] Define a language model and give the two contrasts that show what it should do: word order and the final word in a fixed context ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=13|S13]]).
- [ ] Place n-gram models in the taxonomy of statistical, neural, RNN and Transformer models ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=18|S18]]).
- [ ] Compute a unigram probability and explain why unigrams ignore context ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=22|S22]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=24|S24]]).
- [ ] Compute a bigram probability from counts and state the Markov assumption ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=38|S38]]).
- [ ] Explain why <s> and </s> are added, and compute a sentence probability with the chain rule, as in the 0.11 example ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=43|S43]]).
- [ ] Explain why log probabilities are used (underflow) and recall the log facts ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=44|S44]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=45|S45]]).
- [ ] Write the N-gram estimate and list the advantages and disadvantages of larger N ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=51|S51]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=53|S53]]).
- [ ] Define perplexity, say why lower is better, and relate it to N ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=64|S64]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=66|S66]]).
- [ ] Explain training versus test sets and data contamination ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=68|S68]]).
- [ ] Explain why zeros and OOV words break a model, and how <unk> handles OOV words ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=76|S76]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=79|S79]]).
- [ ] Apply Laplace smoothing, explain the $+V$, and distinguish Laplace, back-off, interpolation and Kneser-Ney ([[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=83|S83]], [[COGS 150 Lecture 02 Slides - Language Modeling.pdf#page=86|S86]]).
