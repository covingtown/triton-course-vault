# COGS 101C Lecture 03: Phonology

## What this lecture is about

Phonetics describes the physical speech sounds of all human language, while phonology asks how the sounds of one language are organized and how they interact ([[COGS 101C Lecture 03 Slides.pdf#page=3|S3]]). Each language uses only a subset of all possible sounds to make words, so each has its own inventory ([[COGS 101C Lecture 03 Slides.pdf#page=4|S4]]). By the end you should be able to define phone and phoneme, find minimal pairs, recognize complementary distribution, explain categorical perception and define phonotactic constraints ([[COGS 101C Lecture 03 Slides.pdf#page=51|S51]]).

## Phones and phonemes

A **phoneme** is the smallest unit of speech that leads to meaningful contrasts between words in a language, and it is a mental category ([[COGS 101C Lecture 03 Slides.pdf#page=5|S5]]). Two sounds are phonemes if they occur in the same position and change the meaning of the word: *tank* and *dank* differ only in /t/ versus /d/, so /t/ and /d/ are distinct phonemes in English ([[COGS 101C Lecture 03 Slides.pdf#page=5|S5]]).

> [!definition] Phone vs. phoneme
> Slashes mark phonemes, e.g. /t/, the MENTAL representation or category. Brackets mark phones, e.g. [t], the actual PHYSICAL sound being made, how it is literally pronounced ([[COGS 101C Lecture 03 Slides.pdf#page=7|S7]]).
> *Contrastive* sounds can be used to differentiate words in a language; *noncontrastive* sounds cannot ([[COGS 101C Lecture 03 Slides.pdf#page=7|S7]]).

### Minimal pairs

To find out which sounds are phonemes, look for **minimal pairs**: two or more words identical except for one phoneme in the same position in each word ([[COGS 101C Lecture 03 Slides.pdf#page=6|S6]]). *pain*, *bane* and *main* show that /p/, /b/ and /m/ are distinct phonemes in English ([[COGS 101C Lecture 03 Slides.pdf#page=6|S6]]). Ignore the spelling and think about how the word sounds ([[COGS 101C Lecture 03 Slides.pdf#page=6|S6]]).

### Allophones

Allophones are different pronunciations of the same phoneme. They do not create meaning differences, so they are noncontrastive, and there are no minimal pairs for them ([[COGS 101C Lecture 03 Slides.pdf#page=12|S12]]). Think of capital and lower-case letters: "Apple" and "apple" are the same word because "A" and "a" are the same letter. Superman and Clark Kent is another analogy ([[COGS 101C Lecture 03 Slides.pdf#page=12|S12]]).

The same two sounds can be one phoneme in one language and two in another ([[COGS 101C Lecture 03 Slides.pdf#page=9|S9]]).

**Korean [l] and [r].** In these words [l] appears at the end of the word and [r] between vowels ([[COGS 101C Lecture 03 Slides.pdf#page=9|S9]]).

| citation form | nominative case | gloss |
| --- | --- | --- |
| 불 bul [pul] | 불이 buri [puɾi] | 'fire' |
| 말 mal [mal] | 말이 mari [maɾi] | 'horse' |
| 달 dal [tal] | 달이 dari [taɾi] | 'moon' |

([[COGS 101C Lecture 03 Slides.pdf#page=9|S9]])

Korean treats [l] and [r] as allophones of one phoneme /l/, while English treats /l/ and /r/ as separate phonemes ([[COGS 101C Lecture 03 Slides.pdf#page=9|S9]]).

```mermaid
flowchart TD
  K["Korean: /l/"] --> K1["[l]"]
  K["Korean: /l/"] --> K2["[r]"]
  E1["English: /l/"] --> E3["[l]"]
  E2["English: /r/"] --> E4["[r]"]
```

([[COGS 101C Lecture 03 Slides.pdf#page=9|S9]]: one phoneme with two allophones in Korean, two separate phonemes in English)

**Hindi [p] and [pʰ].** Here the situation flips.

| Hindi | gloss |
| --- | --- |
| फल phal [pʰəl] | 'fruit' |
| पल pal [pəl] | 'moment' |
| बल bal [bəl] | 'strength' |

([[COGS 101C Lecture 03 Slides.pdf#page=11|S11]])

English treats [p] and [pʰ] as allophones of one phoneme /p/, while Hindi has separate phonemes /p/ and /pʰ/ ([[COGS 101C Lecture 03 Slides.pdf#page=11|S11]]). [pʰəl] and [pəl] form a minimal pair in Hindi ([[COGS 101C Lecture 03 Slides.pdf#page=11|S11]]).

```mermaid
flowchart TD
  E["English: /p/"] --> E1["[p]"]
  E["English: /p/"] --> E2["[pʰ]"]
  H1["Hindi: /p/"] --> H3["[p]"]
  H2["Hindi: /pʰ/"] --> H4["[pʰ]"]
```

([[COGS 101C Lecture 03 Slides.pdf#page=11|S11]])

## Contrastive vs. complementary distribution

Two sounds are either in **contrastive distribution** (their use distinguishes word meanings, so they are phones of separate phonemes) or in **complementary distribution** (never found in the same phonetic environment, and predictable from the context, so they are allophones of the same phoneme) ([[COGS 101C Lecture 03 Slides.pdf#page=13|S13]]).

| | Contrastive distribution | Complementary distribution |
| --- | --- | --- |
| Sounds occur | in the same environment, and swapping them changes the word | never in the same phonetic environment ([[COGS 101C Lecture 03 Slides.pdf#page=13\|S13]]) |
| Predictable from context? | no | yes |
| What we say | "They are phones of separate phonemes" ([[COGS 101C Lecture 03 Slides.pdf#page=13\|S13]]) | "They are allophones of the same phoneme" ([[COGS 101C Lecture 03 Slides.pdf#page=13\|S13]]) |

([[COGS 101C Lecture 03 Slides.pdf#page=13|S13]])

### Solving a phonology problem

1. Read the instructions: which sounds are you investigating?
2. Look over the dataset for minimal pairs.
3. If you find minimal pairs, the sounds are in contrastive distribution and are phones of separate phonemes. You are done ([[COGS 101C Lecture 03 Slides.pdf#page=14|S14]]).

What to do without minimal pairs is posed as an open question ([[COGS 101C Lecture 03 Slides.pdf#page=14|S14]]); the English plural below is the worked case.

A practice problem asks about Spanish [d] and [ð]: decide whether they are allophones of one phoneme or of separate phonemes, name the distribution type, state a rule if they are in complementary distribution, and give minimal pairs if they are separate phonemes ([[COGS 101C Lecture 03 Slides.pdf#page=15|S15]]). The dataset and its answer are not given.

## Environments and phonological rules: the English plural

Adding the plural to an English noun means adding the phoneme /s/, but it is not always pronounced the same ([[COGS 101C Lecture 03 Slides.pdf#page=16|S16]]):

| [s] | [z] | [əz] |
| --- | --- | --- |
| cats [kats] | dogs [dɒgz] | glasses [glasəz] |
| hats [hats] | dads [dadz] | mazes [maɪzəz] |
| weeks [wiks] | webs [wɛbz] | places [plasəz] |
| cheeks [tʃiks] | fans [fanz] | slices [slaɪsəz] |
| briefs [brifs] | bells [bɛlz] | blazes [bleɪzəz] |
| chiefs [tʃifs] | jars [jɒrz] | wishes [wɪʃəz] |
| months [mənθs] | bags [bagz] | edges [ɛdʒəz] |

([[COGS 101C Lecture 03 Slides.pdf#page=17|S17]])

To see why, list each phone's **phonetic environment**: the sounds before and after it. The convention is a blank ___ for the sound in question with the adjacent sounds written around it, and # marks a word boundary, the start or end of the word ([[COGS 101C Lecture 03 Slides.pdf#page=18|S18]]).

| Plural pronounced | Environments (word-final sound before the plural) |
| --- | --- |
| [s] | t_# (cats, hats), k_# (weeks, cheeks), f_# (briefs, chiefs), θ_# (months) |
| [z] | g_# (dogs, bags), d_# (dads), b_# (webs), n_# (fans), l_# (bells), r_# (jars) |
| [əz] | s_# (glasses, places, slices), z_# (mazes, blazes), ʃ_# (wishes), ʒ_# (edges) |

([[COGS 101C Lecture 03 Slides.pdf#page=18|S18]])

The environment predicts the pronunciation ([[COGS 101C Lecture 03 Slides.pdf#page=19|S19]]):

1. Pronounce [s] if the word ends in (f, k, t, or θ)
2. Pronounce [z] if the word ends in (b, d, g, n, l, or r)
3. Pronounce [əz] if the word ends in (s, z, ʃ, or ʒ)

These are conventionally written as rules ([[COGS 101C Lecture 03 Slides.pdf#page=19|S19]]):

$$/s/ \rightarrow [s] \;/\; (f, k, t, \theta)\ \_\_\_\ \#$$ ([[COGS 101C Lecture 03 Slides.pdf#page=19|S19]])
$$/s/ \rightarrow [z] \;/\; (b, d, g, n, l, r)\ \_\_\_\ \#$$ ([[COGS 101C Lecture 03 Slides.pdf#page=19|S19]])
$$/s/ \rightarrow [əz] \;/\; (s, z, ʃ)\ \_\_\_\ \#$$ ([[COGS 101C Lecture 03 Slides.pdf#page=19|S19]])

Read each rule as: the phoneme (/s/) becomes (→) the allophone ([s], [z] or [əz]) in the environment (/) of the preceding sound(s), a BLANK SPACE for the sound itself, and the following sound(s); # is a word boundary ([[COGS 101C Lecture 03 Slides.pdf#page=19|S19]]).

### Generalizing with natural classes

Listing every phone is clumsy. Rules are made as general as possible by defining the environment in terms of **natural classes**, phonemes that share features, which shows the overall pattern in how people pronounce phonemes and words. To find natural classes, look at the rows and columns of the IPA chart ([[COGS 101C Lecture 03 Slides.pdf#page=20|S20]]). The final set of rules for the English plural ([[COGS 101C Lecture 03 Slides.pdf#page=21|S21]]):

1. Pronounce [s] if the word ends in a voiceless sound: /s/ → [s] / Voiceless Sound ___ #
2. Pronounce [z] if the word ends in a voiced sound: /s/ → [z] / Voiced Sound ___ #
3. Pronounce [əz] if the word ends in [s] or [z] or [ʃ] or [ʒ]: /s/ → [əz] / (Post)Alveolar Fricative ___ # ([[COGS 101C Lecture 03 Slides.pdf#page=21|S21]])

The general template is: /phoneme/ becomes [allophone] in-the-environment between *description of preceding sound* __blank__ *description of following sound* ([[COGS 101C Lecture 03 Slides.pdf#page=21|S21]]).

## Types of phonological rules

Phonology has five types of rule ([[COGS 101C Lecture 03 Slides.pdf#page=22|S22]]).

| Type | What happens | Example |
| --- | --- | --- |
| Assimilation | a phoneme becomes more similar to neighboring phonemes | English plural voicing; *impossible* [ɪm] vs. *indeed* [ɪn] ([[COGS 101C Lecture 03 Slides.pdf#page=23\|S23]]) |
| Dissimilation | a phoneme becomes less similar than neighboring phonemes | Greek /epta/ pronounced [efta] ([[COGS 101C Lecture 03 Slides.pdf#page=24\|S24]]) |
| Aspiration | voiceless stops become aspirated at the beginning of a stressed syllable in English | pat [pʰæt], top [tʰap] ([[COGS 101C Lecture 03 Slides.pdf#page=25\|S25]]) |
| Deletion | phonemes are removed | English /h/ may be deleted in unstressed syllables ([[COGS 101C Lecture 03 Slides.pdf#page=26\|S26]]) |
| Insertion | a phoneme is inserted between other phonemes | dance /dæns/ → [dænts] ([[COGS 101C Lecture 03 Slides.pdf#page=27\|S27]]) |

**Assimilation.** The English plural rule assimilates the voicing of the sound that preceded it, which is why it is called voicing assimilation. The nasal in the prefix *in-* assimilates the place of the sound after it ([[COGS 101C Lecture 03 Slides.pdf#page=23|S23]]):

$$/n/ \rightarrow [m] \;/\; \_\_\_\ \text{Bilabial Consonant}$$ ([[COGS 101C Lecture 03 Slides.pdf#page=23|S23]])
$$/n/ \rightarrow [n] \;/\; \_\_\_\ \text{Alveolar Consonant}$$ ([[COGS 101C Lecture 03 Slides.pdf#page=23|S23]])

There can also be manner assimilation ([[COGS 101C Lecture 03 Slides.pdf#page=23|S23]]); no example is given.

**Dissimilation.** In Greek, stops become fricatives when followed by other stops: /epta/ is pronounced [efta] and /ktizma/ is pronounced [xtizma] ([[COGS 101C Lecture 03 Slides.pdf#page=24|S24]]). The general rule is:

$$\text{Stop} \rightarrow \text{Fricative} \;/\; \_\_\_\ \text{Stop}$$ ([[COGS 101C Lecture 03 Slides.pdf#page=24|S24]])

Specific cases are /p/ → [f] / ___t and /k/ → [x] / ___t ([[COGS 101C Lecture 03 Slides.pdf#page=24|S24]]).

**Aspiration.** Stop consonants are sometimes breathy (aspirated) near the end of pronouncing them. In English, voiceless stops become aspirated at the beginning of a stressed syllable ([[COGS 101C Lecture 03 Slides.pdf#page=25|S25]]). *stop* appears as an example word with no transcription given ([[COGS 101C Lecture 03 Slides.pdf#page=25|S25]]).

**Deletion.** "He handed her his hat" could be pronounced "He handed 'er 'is 'at", [hi hændəd r̩ ɪz æt] ([[COGS 101C Lecture 03 Slides.pdf#page=26|S26]]).

**Insertion.** Insertion usually occurs when neighboring sounds are very similar and hard to say back-to-back. If a nasal is followed by a voiceless fricative, a voiceless stop with the same place of articulation as the nasal is inserted between them: dance /dæns/ → [dænts] and strength /stɹɛŋθ/ → [stɹɛŋkθ] ([[COGS 101C Lecture 03 Slides.pdf#page=27|S27]]).

$$\emptyset \rightarrow \text{Voiceless Stop} \;/\; \text{Nasal}\ \_\_\_\ \text{Voiceless Fricative}$$ ([[COGS 101C Lecture 03 Slides.pdf#page=27|S27]])



## Perceiving phonemes

Contrast is essential for language to work, which links back to "discreteness" as a design feature. Humans can make an infinite number of phones that vary continuously, and languages turn this continuous variety into a set of discrete elements, the phonemes. Speakers learn to pay attention to the contrasts that matter in their native language (phonemes) and ignore the ones that don't (allophones) ([[COGS 101C Lecture 03 Slides.pdf#page=28|S28]]).

The phoneme is a "platonic ideal" of a speech sound, written with slashes. The ways speakers actually pronounce it, the physical things in the world, are allophones, and a speaker's voice, pitch and accent also shape the actual pronunciation. So production is highly variable, yet we perceive speech sounds easily ([[COGS 101C Lecture 03 Slides.pdf#page=29|S29]]).

> [!definition] Categorical perception
> People perceive entities differently after learning to categorize them: differences within categories are compressed, and differences across categories are expanded. Items along a continuum are perceived as more or less similar than they really are, because of how they are categorized ([[COGS 101C Lecture 03 Slides.pdf#page=30|S30]]).

Speakers have categorical perception of the phonemes of their native language, and literally lose the ability to hear allophonic variation. A newborn can perceive differences between all phones and loses that ability while specializing in the native language ([[COGS 101C Lecture 03 Slides.pdf#page=30|S30]]). Language development is covered later in the course.

### The VOT evidence

The voiced/voiceless distinction between stops lies in the precise timing of when the vocal folds start vibrating, the **voice onset time (VOT)**. [g] and [k] differ only in voicing, and [k] has a longer VOT: with a hand on your throat, vibration takes longer to feel for [ka] than for [ga] ([[COGS 101C Lecture 03 Slides.pdf#page=31|S31]]).

Experiment: synthesize velar stops with varying VOTs (10, 20, 30, 40 or 50 ms, followed by the same vowel) and ask listeners whether they heard [ga] or [ka]. The question is whether intermediate VOTs sound like /g/, /k/ or something in between ([[COGS 101C Lecture 03 Slides.pdf#page=32|S32]]).

> [!figure] Waveforms and spectrograms: stops at 0, 30 and 60 ms VOT
> Three waveforms (a, b, c) with matching spectrograms, labelled 0ms VOT, 30ms VOT and 60ms VOT, illustrate the stimuli that differ only in VOT. ([[COGS 101C Lecture 03 Slides.pdf#page=32|S32]])

Two competing predictions are drawn as identification curves, with VOT in milliseconds from 0 to 60 on the horizontal axis and /g/-identification in % on the vertical axis ([[COGS 101C Lecture 03 Slides.pdf#page=35|S35]]).

> [!figure] Line graphs: continuous vs. categorical perception in an identification task
> Continuous perception: /g/-identification falls in a straight line from 100% at 0 ms VOT to 0% at 60 ms. Categorical perception: identification stays at 100% ("ga") over the first stretch of the axis, drops steeply between roughly the 20 and 40 ms ticks, then stays near 0% ("ka") out to 60 ms (bend positions read from the graph). *Schematic sketch, not real data.* ([[COGS 101C Lecture 03 Slides.pdf#page=35|S35]])

The bad-bat demo plays sounds along a continuum between BAD and BAT, then plays pairs of adjacent sounds and asks whether the two in each pair are the same or different ([[COGS 101C Lecture 03 Slides.pdf#page=36|S36]]). The demo's answers for the ten pairs are ([[COGS 101C Lecture 03 Slides.pdf#page=37|S37]]):

| Pair | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Answer | Same | Same | Different | Different | Same | Different | Different | Same | Same | Different |

The identification curve from the demo has a steep drop between two plateaus, with the **phonemic boundary / category boundary** at the steep part ([[COGS 101C Lecture 03 Slides.pdf#page=38|S38]]).

> [!figure] Line graph: percent identification as /b/ against VOT (ms)
> The horizontal axis runs from 10 to 40 ms VOT and the vertical axis from 0 to 100% identification as /b/. Identification stays high ("sounds like /b/") at short VOTs, falls steeply around 20 to 30 ms, and stays low ("sounds like /p/") at longer VOTs. A dashed vertical line marks the phonemic boundary / category boundary. ([[COGS 101C Lecture 03 Slides.pdf#page=38|S38]])

Other thoughts: other animal species also perceive speech sounds categorically (chinchillas, Kuhl & Miller, 1976), and we perceive other continuous stimuli categorically too, such as color ([[COGS 101C Lecture 03 Slides.pdf#page=39|S39]]).

> [!warning] Common confusion
> Phones vary continuously (like VOT), but phonemes are discrete categories. Allophones are different physical pronunciations of one phoneme, and speakers of the language cannot easily hear the difference. Phonemes vary across languages ([[COGS 101C Lecture 03 Slides.pdf#page=40|S40]]).

Takeaways: phonemes are discrete categories of speech sounds in our minds; speech sounds are actually continuous in their features, but languages carve up that continuous space differently; allophones of a phoneme occur in predictable environments; and speech is messy and continuous but largely perceived as tidy and categorical ([[COGS 101C Lecture 03 Slides.pdf#page=40|S40]]).

## Phonotactics

**Phonotactics** are the rules on how phones can be combined with each other. **Phonotactic constraints** say what sound sequences are possible, and not possible, in a given language. For example, the velar nasal [ŋ] ("ng") only happens at the end of syllables in English ([[COGS 101C Lecture 03 Slides.pdf#page=42|S42]]). The constraints come from examining which sequences occur and which don't, and native speakers agree strongly about which combinations COULD be words in their language ([[COGS 101C Lecture 03 Slides.pdf#page=42|S42]]).

The question is which of Timp, Flezk, Rog, Beh, Mbotto, Spink, Psore and Bod could be words in English ([[COGS 101C Lecture 03 Slides.pdf#page=43|S43]]).

> [!figure] Bar chart: "Sounds like English" ratings for eight words
> The bars for bod, timp, rog and spink are tall (shaded); the bars for beh, psore, flezk and mbotto (hatched) are shorter, with mbotto the lowest. The vertical axis runs from 0 to 5; the bars carry no value labels. ([[COGS 101C Lecture 03 Slides.pdf#page=44|S44]])

### English syllable types

In the table, the example words (a, at, ask; no, not, ramp) show each pattern, where V stands for a vowel position and C for a consonant position ([[COGS 101C Lecture 03 Slides.pdf#page=45|S45]]).

| V-initial | CV | CCV | CCCV |
| --- | --- | --- | --- |
| V: a | CV: no | CCV: flew | CCCV: spree |
| VC: at | CVC: not | CCVC: flute | CCCVC: spleen |
| VCC: ask | CVCC: ramp | CCVCC: flutes | CCCVCC: strength |
| VCCC: asked | CVCCC: ramps | CCVCCC: crafts | CCCVCCC: strengths |

([[COGS 101C Lecture 03 Slides.pdf#page=45|S45]])

English allows up to 3 consonants in an onset or coda, but there are rules about which ones work ([[COGS 101C Lecture 03 Slides.pdf#page=46|S46]]):

- In CC onsets, the first C must be a stop or a fricative and the second C a liquid or glide (flew, crafts). ([[COGS 101C Lecture 03 Slides.pdf#page=46|S46]])
- In CCC onsets, the first C must be [s], the second a voiceless stop and the third a liquid or glide (strengths). ([[COGS 101C Lecture 03 Slides.pdf#page=46|S46]])
- Some sounds only occur in codas: [ŋ] can only happen in coda position (king). ([[COGS 101C Lecture 03 Slides.pdf#page=46|S46]])

These rules explain why some of the non-words sounded wrong: *mbotto (mb is not a possible onset), *psore (ps is not a possible onset), *flezk (zk is not a possible coda) ([[COGS 101C Lecture 03 Slides.pdf#page=47|S47]]).

### Other languages

| Korean | Japanese | Hawaiian |
| --- | --- | --- |
| V | V | V |
| CV | CV | CV |
| CVC | CVC (this coda has to be a nasal) | |
| VCC | | |
| CVCC | | |

([[COGS 101C Lecture 03 Slides.pdf#page=48|S48]]). Some Korean dialects do not allow CC clusters, for example [ilk ta] or [ik ta] "to read" ([[COGS 101C Lecture 03 Slides.pdf#page=48|S48]]).

Consonant clusters differ too. Polish allows up to 5 or 6 in a row (CCCCC, CCCCCC, e.g. /zvzgl/, /mpstf/, /ntʂzvj/), and Georgian 6+ (e.g. /gvprtskvni/, /mts'vrtneli/, "trainer") ([[COGS 101C Lecture 03 Slides.pdf#page=49|S49]]).

### Phonotactics and foreign accents

Spanish does not allow [s] to precede a stop as an onset. Speakers internalize their native phonotactics and often struggle to change them in a second language, so native Spanish speakers often pronounce English words like *string* with an "e" in front (*estring*) ([[COGS 101C Lecture 03 Slides.pdf#page=50|S50]]).

## Know for the exam

- [ ] Define the terms phone and phoneme and explain how they are conceptually different ([[COGS 101C Lecture 03 Slides.pdf#page=51|S51]])
- [ ] Identify minimal pairs from a dataset and describe what the presence of minimal pairs in a language demonstrates about its phonemic inventory ([[COGS 101C Lecture 03 Slides.pdf#page=51|S51]])
- [ ] Identify phones that are in complementary distribution from a dataset and explain what this distribution demonstrates about a language's phonemic inventory ([[COGS 101C Lecture 03 Slides.pdf#page=51|S51]])
- [ ] Understand what the categorical perception of speech is and how it relates to phonemes ([[COGS 101C Lecture 03 Slides.pdf#page=51|S51]])
- [ ] Define phonotactic constraints ([[COGS 101C Lecture 03 Slides.pdf#page=51|S51]])
- [ ] Name the five types of phonological rule ([[COGS 101C Lecture 03 Slides.pdf#page=22|S22]])
