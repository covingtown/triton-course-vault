# COGS 108 — Lecture 14: Natural Language Processing (NLP) & Text Analysis

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture introduces foundational Natural Language Processing (NLP) techniques applied to real-world textual data science questions—specifically tracking how pop music lyrics evolved across five years (2017–2021) using Spotify and Genius data. Students learn the full NLP pipeline from raw text preprocessing (tokenization, stop-word removal, stemming, and lemmatization) to Exploratory Data Analysis (EDA) metrics like lexical diversity and density. The core methodological focus centers on two powerful quantitative tools: **Sentiment Analysis** (programmatically inferring emotional content via sentiment lexicons like the NRC lexicon) and **Term Frequency-Inverse Document Frequency (TF-IDF)**, which isolates uniquely important words within specific documents by dampening the weight of ubiquitous terms.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Text Analysis & Project Scope
- **Motivating Questions & Applications:** Text analysis allows data scientists to investigate authorship attribution (e.g., verifying J.K. Rowling as Robert Galbraith), historical literary themes, stylistic differences in political tweets (Trump vs. staffers), narrative structures in novels (e.g., *The Hobbit*), vocabulary sizes in hip-hop, and gender imbalances in movie dialogue lines `(Slides 2–3)`.
- **Project Ideation Domain:** Common text-processing projects include spam detection, hate speech detection, predictive text (Gmail-style), automatic article summarization (TL;DR), social media trend summarization, plagiarism detection in code repositories, and document similarity checks (e.g., preventing duplicate Campuswire questions) `(Slide 3)`.
- **Case Study Objective:** Investigating how pop music lyrics changed over a five-year span (2017–2021) utilizing top song charts from February (Spotify) and lyrics scraped from Genius.com `(Slides 4–6)`. 
  - Corpus size breakdown: 2017 ($n=152$), 2018 ($n=139$), 2019 ($n=127$), 2020 ($n=137$), 2021 ($n=134$) `(Slide 6)`.
- **Investigative Questions:** Researchers ask whether total word count, uniqueness, diversity, or density changes over time; what words are most common or uniquely characteristic of each year; what sentiments songs convey; and how bigrams or $N$-grams behave `(Slides 7, 40)`.

### Text Preprocessing & Linguistic Transformations
- **Tokenization:** The foundational process of taking a corpus of text and splitting it into smaller meaningful units (tokens) such as individual words, bigrams, or $N$-grams `(Slides 13, 41)`.
- **Stop-Word Removal:** Filtering out extremely common words (e.g., "a", "the", "of", "to") that carry minimal analytical or semantic value `(Slide 13)`.
- **Stemming vs. Lemmatization:** Both techniques identify the root form of a token (e.g., *jumping*, *jumped*, *jumps* share the root *jump*), but differ in execution `(Slide 14)`:
  - **Stemmers:** Word-focused and cruder rule-based algorithms.
  - **Lemmatizers:** Context-aware algorithms that account for parts of speech and semantics. For example, handling the polyseme *jumper* differently depending on regional/contextual usage (e.g., a type of dress in the US vs. a sweater in the UK, or an athletic long jumper) `(Slide 14)`.

### Exploratory Data Analysis (EDA) Metrics in Text
- **Lexical Diversity:** Represents the proportion or count of *unique* words utilized within a song or document `(Slide 9)`.
- **Lexical Density:** Serves as an indicator of word repetition and information load within the text `(Slide 9)`.

### Sentiment Analysis
- **Definition:** The computational process of programmatically inferring the emotional content of text by breaking text down into individual words or word combinations and comparing them against a **sentiment lexicon** (a dataset classifying words by emotional valence/category) `(Slide 11)`.
- **Lexicon Examples:** The **NRC Sentiment Lexicon**, which maps words to emotional categories `(Slide 12)`.
- **Core Methodological Limitations:** 
  - **Context, Homonyms, Pragmatics, and Parts of Speech:** Sarcasm, irony, or complex syntactic structures can flip sentiment. For example: *"The idea behind the movie was great, but it could have been better"* contains positive and negative components that challenge naive classification `(Slides 20–21)`. Lexical examples like *"Dude!"* or *"So bad!"* depend heavily on informal pragmatic context `(Slide 21)`.
  - **Lexicon Coverage & Slang Drift:** Standard lexicons fail when confronted with rapidly evolving cultural slang, colloquialisms, or temporal shifts in vocabulary (e.g., *Mid*, *Shade*) `(Slide 22)`.

### Term Frequency-Inverse Document Frequency (TF-IDF)
- **Core Purpose:** Given a corpus of documents, TF-IDF identifies which words are *uniquely important* to each specific document `(Slide 23)`.
- **Mathematical Mechanics:**
  - **Term Frequency (TF):** Measures how frequently a given word occurs within a specific document `(Slide 24)`.
  - **Inverse Document Frequency (IDF):** Measures how important a word is across the entire corpus by applying a logarithmic function ($\log(x)$) `(Slide 24)`.
  - **Weight Adjustment:** The $\log(x)$ transformation dampens and decreases the weight assigned to ubiquitous, highly common words across the corpus, while amplifying and increasing the weight assigned to rare, informative words `(Slides 24–26, 34)`.
- **Optimization Goal:** Finding words that are sufficiently common within a specific text to be meaningful, but rare enough across the broader corpus to be distinctive `(Slide 26)`.

### The Big Picture NLP Pipeline
1. **Identify the Problem:** Define analytical objectives, which dictate downstream modeling choices `(Slide 41)`.
2. **Clean & Preprocess:** Execute linguistic transformations including tokenization, lemmatization, stemming, and stop-word removal `(Slide 41)`.
3. **Optional Advanced Linguistic Steps:** Part-of-speech (POS) tagging and Named Entity Recognition (NER) `(Slide 41)`.
4. **Exploratory Data Analysis (EDA):** Compute descriptive statistics and measurements such as lexical diversity, lexical density, sentiment scores, and TF-IDF weights `(Slide 41)`.
5. **Representation Transformation:** Convert text into quantitative structures like Bag-of-Words (BoW) or dense vector embeddings `(Slide 41)`.
6. **Machine Learning / Algorithmic Modeling:** Train supervised or unsupervised ML systems to accomplish specific predictive tasks (e.g., spam detection) `(Slide 41)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Tokenization** | The computational process of splitting a continuous corpus of text into discrete, meaningful linguistic units (tokens) such as words, bigrams, or $N$-grams to enable downstream quantitative analysis `(Slide 13)`. |
| **Stop Words** | Extremely common linguistic terms (e.g., "a", "the", "of", "to") that carry negligible semantic information and are routinely filtered out during text preprocessing `(Slide 13)`. |
| **Stemming** | A crude, word-focused rule-based procedure that strips suffixes to reduce inflectional forms to a common root word (e.g., *jumped* $\rightarrow$ *jump*) without analyzing syntactic context `(Slide 14)`. |
| **Lemmatization** | An advanced linguistic normalization procedure that identifies the base dictionary root (lemma) of a word by analyzing parts of speech and sentence context to disambiguate polysemous terms `(Slide 14)`. |
| **Lexical Diversity** | An EDA metric quantifying the ratio or absolute count of unique vocabulary words utilized within a distinct textual document or song `(Slide 9)`. |
| **Lexical Density** | An EDA metric measuring the information load of a text by calculating the ratio of content-bearing words relative to total word count, serving as an indicator of word repetition `(Slide 9)`. |
| **Sentiment Analysis** | A computational technique that infers emotional valence and content by tokenizing text and cross-referencing words against predefined sentiment lexicons `(Slides 11–12)`. |
| **Sentiment Lexicon** | A curated reference dataset mapping individual words to specific emotional categories or valence scores (e.g., the NRC Lexicon) `(Slides 11–12)`. |
| **Term Frequency (TF)** | A quantitative metric measuring the raw or normalized frequency with which a specific term appears within an individual document `(Slides 24, 34)`. |
| **Inverse Document Frequency (IDF)** | A logarithmic scaling metric ($\log(x)$) that measures a term's specificity across a corpus by decreasing the weight of frequent words and increasing the weight of rare words `(Slides 24, 34)`. |
| **TF-IDF** | A composite statistical metric multiplying Term Frequency by Inverse Document Frequency to isolate words that are uniquely important and characteristic of individual documents within a broader corpus `(Slides 23–26)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Text Corpus (e.g., Genius Lyrics)"] --> B["Tokenization & Stop-Word Removal"]
    B --> C["Linguistic Normalization"]
    C --> D1["Stemming (Crude Root Extraction)"]
    C --> D2["Lemmatization (Context-Aware Root Extraction)"]
    
    B --> E["Exploratory Data Analysis (EDA)"]
    E --> F1["Lexical Diversity (Unique Words)"]
    E --> F2["Lexical Density (Repetition / Info Load)"]
    
    B --> G["Feature Extraction & Modeling"]
    G --> H["Sentiment Analysis (Lexicon Cross-Reference)"]
    G --> I["TF-IDF Analysis (TF * IDF Weighting)"]
    
    I --> J["Isolate Unique Document-Specific Keywords Across Years"]
    H --> K["Track Emotional Trajectories Over Time"]
```

---

## 4. Quantitative & Statistical Formalism

While deep mathematical derivations are detailed conceptually in slides, the foundational operations governing TF-IDF involve:

- **Term Frequency (TF):**
  $$\text{TF}(t, d) = \frac{f_{t,d}}{\sum_{t' \in d} f_{t',d}}$$
  *(Where $f_{t,d}$ is the raw count of term $t$ in document $d$)*

- **Inverse Document Frequency (IDF):**
  $$\text{IDF}(t, D) = \log\left(\frac{|D|}{|\{d \in D : t \in d\}|}\right)$$
  *(Where $|D|$ is total documents, and the denominator is the number of documents containing term $t$)*

- **Composite TF-IDF Weight:**
  $$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \text{IDF}(t, D)$$
  *(Logarithmic scaling dampens high-frequency corpus-wide terms while elevating rare, highly distinctive words)* `(Slides 24, 34)`

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Preprocessing & Lemmatization
> A data scientist is preprocessing a corpus of lyrics containing the word "jumper" used across different songs in both American and British contexts. Which preprocessing technique is best suited to handle this token correctly based on sentence context, and why?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **Lemmatization** is superior here. While both stemmers and lemmatizers extract root forms, **lemmatizers** take into account syntactic context, part-of-speech tags, and regional/semantic differences (e.g., distinguishing whether "jumper" refers to a piece of clothing or an athletic long jumper), whereas stemmers rely on crude suffix-stripping rules without contextual awareness `(Slide 14)`.

---

> [!question] Drill 2: Sentiment Analysis Limitations
> Consider the sentence: *"The idea behind the movie was great, but it could have been better."* Why might a standard lexicon-based sentiment analysis fail to classify this sentence accurately?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Lexicon-based sentiment analysis breaks text down into individual words and sums or compares their isolated emotional valence. This sentence contains both positive valence words ("great") and concessive/negative framing ("could have been better"). Standard sentiment analysis struggles with syntax, pragmatics, and complex clause structures, frequently missing how negations, modifiers, and multi-part clauses alter the overall holistic meaning `(Slides 20–21)`.

---

> [!question] Drill 3: TF-IDF Mathematical Mechanics
> In the calculation of TF-IDF, what is the specific mathematical function applied to the Inverse Document Frequency component, and what is its precise effect on common versus rare words across a corpus?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The logarithmic function ($\log(x)$) is applied. Its precise effect is to **decrease** (dampen) the statistical weight assigned to extremely common words that appear across many documents in the corpus (like stop words or ubiquitous filler), while **increasing** the weight assigned to rare words that appear in very few documents, thereby isolating uniquely defining terms for each document `(Slide 24, 34)`.