# COGS 108 Lecture 14: NLP Text Analysis

## What this lecture is about

Some questions can only be answered by analyzing text, such as which themes are common in 19th century literature, or whether there is a gender imbalance in who gets to say lines in the movies ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=2|S2]]). This lecture works through one example question, "How has pop music changed in the last five years?", to teach the basics of sentiment analysis and TF-IDF ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=4|S4]]). Along the way you learn how raw text is cleaned and split into pieces, what each method can and can't tell you, and where the methods sit in the whole text-analysis workflow ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=41|S41]]).

## The data and the questions

To say how pop music has changed, you need lyrics for the most popular songs of each year ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=5|S5]]). The data are the top songs from February music charts, 2017 to 2021. Song data come from Spotify and lyrics from genius.com ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=6|S6]]).

| Year | Songs |
| --- | --- |
| 2017 | 152 |
| 2018 | 139 |
| 2019 | 127 |
| 2020 | 137 |
| 2021 | 134 |

([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=6|S6]])

The one big question breaks into ten smaller ones ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=7|S7]]), and each belongs to a method ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=40|S40]]):

| Method | Questions |
| --- | --- |
| EDA | 1. Does the total number of words change over time? 2. Does uniqueness change over time? 3. Does the diversity or density change? |
| TF-IDF | 4. What words are most common? 5. What words are most unique to each year? |
| Sentiment analysis | 6. What sentiment do songs convey most frequently? 7. Has sentiment changed over time? 8. What are the sentiment of the #1 songs? 9. What words contribute to the sentiment of these #1 songs? 10. What about bigrams? N-grams? |

([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=40|S40]])

## Exploring the lyrics first (EDA)

Before any fancy method, look at the basic shape of the text. A histogram of the number of words per song, one panel per year, shows each year's distribution of song length.

> [!figure] Histograms: number of words per song, by year
> Five side-by-side histograms (2017 to 2021) of song length in words, with the x-axis running from 0 to 1500. Most songs in every year cluster at a few hundred words, with a thin tail of much longer songs. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=8|S8]])

Two further measures describe the word choice in a song ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=9|S9]]):

> [!definition]
> **Lexical diversity** represents how many unique words are used in a song. **Lexical density** is an indicator of word repetition. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=9|S9]])

> [!figure] Box plots: lexical diversity and lexical density by year
> Two panels of box plots, one box per year from 2017 to 2021. In the diversity panel the median line is highest in 2017 and 2018 and slightly lower from 2019 to 2021, with outlier songs well above the boxes each year. In the density panel the five boxes sit at similar heights, with the medians close to the 0.50 tick in every year. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=9|S9]])

## Sentiment analysis

**Sentiment analysis** programmatically infers the emotional content of text ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=11|S11]]). The recipe has two steps: break the text down into individual words or combinations of words, then compare them to a sentiment lexicon ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=11|S11]]).

```mermaid
flowchart LR
    A["Text data"] --> B["Break down into individual or combination of words"]
    B <--> C["Compare to a sentiment lexicon"]
```

([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=11|S11]])

> [!definition]
> A **sentiment lexicon** is a dataset containing words classified by their sentiment. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=11|S11]])

The example lexicon is the "NRC" lexicon. One word can appear on several rows, once per sentiment it is tagged with. The first rows (the lexicon has 27,304 more rows beyond these) look like this ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=12|S12]]):

| word | sentiment | lexicon |
| --- | --- | --- |
| abacus | trust | nrc |
| abandon | fear | nrc |
| abandon | negative | nrc |
| abandon | sadness | nrc |
| abandoned | anger | nrc |
| abandoned | fear | nrc |
| abandoned | negative | nrc |
| abandoned | sadness | nrc |
| abandonment | anger | nrc |
| abandonment | fear | nrc |

### Preparing text: tokens, stop words, stems

Before you can match words to a lexicon, the text is cleaned and split ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=13|S13]]).

> [!definition]
> A **token** is a meaningful unit of text, and it is what you use for analysis. **Tokenization** takes a corpus of text and splits it into tokens (words, bigrams, etc.). **Stop words** are words not helpful for analysis: extremely common words such as "a", "the", "of", "to". They are typically removed from analysis. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=13|S13]])

**Stemming or lemmatization** identifies the root of each token: jumping, jumped, jumps and jump all have the same root, "jump" ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=14|S14]]). Where it gets tricky is "jumper". Stemmers and lemmatizers do the same job, but stemmers are word-focused and cruder, while lemmatizers try to take context into account. So a lemmatizer can stem "jumper" differently in "I love my new jumper" (in the US a kind of dress, in the UK a sweater) than in "Shane is a long jumper" ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=14|S14]]).

> [!warning] Common confusion
> Stemming and lemmatization are not two different goals. Both find a token's root. The difference is method: a stemmer works on the word alone, a lemmatizer uses context. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=14|S14]])

### Sentiment of the top songs, year by year

Counting the lexicon words in each year's lyrics gives the number of words per sentiment.

> [!figure] Grouped bar chart: word count per sentiment, by year
> Ten sentiment categories on the x-axis (surprise, disgust, anticipation, trust, sadness, joy, fear, anger, positive, negative) with one bar per year, 2017 to 2021, in word counts. "Negative" has the tallest bars in every year. Counts for most categories fall from 2017 to 2021. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=15|S15]])

The raw counts mix two things: how much sentiment there is and how many words there are. Showing frequency puts every year on the same footing.

> [!figure] Grouped bar chart: sentiment frequency by year
> The same ten categories, now on a frequency axis from 0.00 to about 0.20. "Negative" is still highest in every year, with 2018 the tallest bar. "Positive" and "anger" come next, and "anger" is above "positive" in 2019. In this version the differences between years are much smaller than in the raw counts. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=16|S16]])

> [!figure] Line chart: change in sentiment over time
> One line per sentiment, 2017 to 2021, with "positive" highlighted in red. "Negative" sits at the top throughout, peaking just above the 0.20 tick in 2018. "Positive" starts at about 0.16 in 2017, dips to its lowest in 2019, and climbs back to about 0.15 by 2021. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=17|S17]])

The same method works for one song: "Driver's License" ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=18|S18]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=19|S19]]).

> [!figure] Horizontal bar chart: sentiment word count for "Driver's License"
> Ten horizontal bars on a "Word Count" axis running from 0 to about 11, longest at the top and shortest at the bottom. The sentiment labels beside the bars are hidden by a dark box, so the figure does not show which sentiment each bar belongs to. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=18|S18]])

### Limits of sentiment analysis

A lexicon scores single words, so it misses what a sentence means as a whole. Sentiment analysis fails in two families of ways.

1. **Context, homonyms, pragmatics and parts of speech.** "Dude!" and "So bad!" are the examples given of text whose sentiment depends on context, not on the words alone ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=21|S21]]).
2. **A lexicon not up to the task, and lexicon-specific results.** "Mid" and "Shade" are the examples of words a lexicon may not be up to handling; the results are lexicon specific ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=22|S22]]).

> [!warning] Common confusion
> A sentiment score is only as good as the lexicon behind it. Results are lexicon specific. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=22|S22]])

## TF-IDF: finding the words unique to each document

Counting the most frequent words only goes so far. TF-IDF addresses a different problem: given a corpus of documents, figure out which words are uniquely important to each document ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=23|S23]]). Here each year's lyrics is a document ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=26|S26]]).

### What raw term frequency shows

Term frequency (TF) is how frequently a word occurs in a document ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=24|S24]]). In the top 200 songs of each year, the ten most-used words are nearly the same lists, led by "yeah" and "expletive":

| Rank | 2017 | 2018 | 2019 | 2020 | 2021 |
| --- | --- | --- | --- | --- | --- |
| 1 | expletive | expletive | yeah | yeah | expletive |
| 2 | yeah | yeah | expletive | expletive | yeah |
| 3 | love | wanna | love | love | wanna |
| 4 | wanna | gang | ayy | uh | love |
| 5 | baby | love | wanna | ooh | ooh |
| 6 | low | ooh | uh | wanna | time |
| 7 | time | baby | time | time | feel |
| 8 | nah | ayy | mind | ayy | ody |
| 9 | feel | walk | baby | em | world |
| 10 | girl | time | thunder | baby | mind |

([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=27|S27]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=28|S28]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=29|S29]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=30|S30]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=31|S31]])

Word clouds show the same thing, with "yeah" dominating each year, so term frequency can only tell us so much ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=32|S32]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=33|S33]]).

> [!figure] Word clouds: most frequent words in each year's lyrics
> Word clouds for 2017, 2018, 2019, 2020 and 2021, with word size showing frequency. "yeah" is by far the largest word in every cloud. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=32|S32]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=33|S33]])

### The TF-IDF idea

Common words tell you little about what makes one document different from the others. TF-IDF fixes this by decreasing the weight of commonly used words and increasing the weight of words that are not used very much in a collection of documents ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=24|S24]]). It is the frequency of a term adjusted for how rarely it is used ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]]). Put another way, it looks for words that are important (that is, common) in a text, but not too common across the corpus ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=26|S26]]).

The inverse document frequency piece is:

$$idf(\text{term}) = \ln\left(\frac{n_{\text{documents}}}{n_{\text{documents containing term}}}\right)$$ ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=24|S24]])

- $n_{\text{documents}}$ corresponds to $N$, the total number of documents. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])
- $n_{\text{documents containing term}}$ corresponds to $df_x$, the number of documents containing $x$. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])

The full TF-IDF weight, in the second notation ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]]):

$$w_{x,y} = tf_{x,y} \times \log\left(\frac{N}{df_x}\right)$$ ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])

- $w_{x,y}$ is the TF-IDF weight of term $x$ within document $y$. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])
- $tf_{x,y}$ is the frequency of $x$ in $y$. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])
- $df_x$ is the number of documents containing $x$. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])
- $N$ is the total number of documents. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])

Both slides sit next to a plot of $\log(x)$. The curve is 0 at $x = 1$, grows slowly above 1 and plunges below 0 as $x$ approaches 0 ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]]). The first formula is printed with $\ln$ and the second with $\log$.

> [!example] Worked example
> Apply the formula. A word that appears in every document has $N / df_x = 1$, and $\log(1) = 0$, so its weight is 0 no matter how often it occurs. A word that appears in just one document of the five years has $N / df_x = 5$, a positive log, so its frequency is boosted. This is why "yeah", which is near the top of every year's frequency list, cannot top a TF-IDF list. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=27|S27]] to [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=31|S31]])

### What TF-IDF found in the lyrics

Applying TF-IDF to each year's lyrics turns up words that are special to a year ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=36|S36]]). The top words per year, in the slide's order:

| Rank | 2017 | 2018 | 2019 | 2020 | 2021 |
| --- | --- | --- | --- | --- | --- |
| 1 | witcha | stir | poom | yummy | reminds |
| 2 | trapper | havana | baila | watermelon | watermelon |
| 3 | panda | icon | ruin | heartless | celebrate |
| 4 | twiddling | dura | thunder | physical | levitating |
| 5 | thumbs | thunder | stylist | totally | bish |
| 6 | skiddly | twisting | hurrah | quake | 1021 |
| 7 | sacrifices | grinding | drrat | sexo | summers |
| 8 | sooner | arriba | thun | crashing | beer |
| 9 | | | | clearing | |

> [!figure] Bar charts: top TF-IDF words by year
> Five panels, one per year, each with horizontal bars of TF-IDF values (eight bars per panel, nine in 2020), with values reaching about 0.0012. Years differ in their top words, and the words are unusual ones rather than everyday words like "yeah". A word can appear in two years, for example "watermelon" in 2020 and 2021, and "thunder" in 2018 and 2019. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=36|S36]])

A high TF-IDF word is worth reading in context. "yummy", the top 2020 word, is shown highlighted in lines from three different songs ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=37|S37]]).

> [!figure] Screenshot: lyric lines containing "yummy"
> Three song excerpts (all from 2019) with the word "yummy" highlighted in each line, so you can see how the word is used in context. ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=37|S37]])

## Putting it together: the text-analysis workflow

The ten questions map onto methods ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=40|S40]], see the table above) and gives a general recipe ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=41|S41]]):

```mermaid
flowchart TD
    A["Identify the problem you are trying to solve"] --> B["Clean and preprocess the data"]
    B --> C["Linguistic transformations: tokenization, lemmatization, stemming, remove stop words; optional part of speech tagging, named entity recognition"]
    C --> D["EDA"]
    D --> E["Optional: calculate measurements and statistics, e.g. diversity, density, sentiment, TF-IDF"]
    E --> F["Optional: transform representation: bag of words, vector embeddings"]
    F --> G["Optional: train a ML system or write an algorithm to accomplish a task, e.g. detect spam"]
```

([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=41|S41]])

What you want to answer suggests the approaches you use at each step ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=41|S41]]). Other project ideas that use the same toolkit: spam detection, hate speech detection, predictive text, article summaries, plagiarism detection and document similarity ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=3|S3]]).

## Know for the exam

- [ ] Describe the example question and its data: top songs from Feb music charts 2017-2021, from Spotify and genius.com ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=6|S6]])
- [ ] Sort the ten questions into EDA, TF-IDF and sentiment analysis ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=40|S40]])
- [ ] Define lexical diversity and lexical density ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=9|S9]])
- [ ] Explain how sentiment analysis works: tokenize, then compare to a sentiment lexicon ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=11|S11]])
- [ ] Define token, tokenization, stop word, stemming and lemmatization, and say how a stemmer differs from a lemmatizer ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=13|S13]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=14|S14]])
- [ ] Name the limitations of sentiment analysis: context, homonyms, pragmatics, parts of speech, and lexicon-specific results ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=21|S21]], [[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=22|S22]])
- [ ] Explain why term frequency alone is not enough, and what TF-IDF does to common and rare words ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=24|S24]])
- [ ] Write and interpret the TF-IDF formula, with every symbol defined ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=25|S25]])
- [ ] Read a TF-IDF plot and say which words are most unique to a year ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=36|S36]])
- [ ] List the steps of the text-analysis workflow ([[COGS 108 Lecture 14 Slides - NLP Text Analysis.pdf#page=41|S41]])
