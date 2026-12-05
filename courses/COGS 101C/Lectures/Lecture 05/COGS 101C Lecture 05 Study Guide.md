# COGS 101C Lecture 5: Syntax

## What this lecture is about

Syntax is the study of how sentences are constructed from words and phrases, and how expressions combine to form larger expressions ([[COGS 101C Lecture 05 Slides.pdf#page=2|S2]]). You learn to find a sentence's parts with constituency tests, to describe how they fit together with phrase structure rules and trees, and to see how one string of words can have two structures and so two meanings. The second half steps back to ask what a speaker knows about their language: competence, grammaticality judgments, co-occurrence, word order, compositionality and recursion ([[COGS 101C Lecture 05 Slides.pdf#page=31|S31]] [[COGS 101C Lecture 05 Slides.pdf#page=34|S34]] [[COGS 101C Lecture 05 Slides.pdf#page=35|S35]] [[COGS 101C Lecture 05 Slides.pdf#page=41|S41]] [[COGS 101C Lecture 05 Slides.pdf#page=42|S42]]).

## From sounds to sentences

Phonemes are sounds that distinguish meanings within a language, and they combine to make morphemes. Morphemes are the smallest units of language that carry meaning, and they combine to make words. Syntax sits one level up: it studies how words and phrases combine into sentences ([[COGS 101C Lecture 05 Slides.pdf#page=2|S2]]).

## Syntactic categories

Every word belongs to a syntactic category (also called a lexical category or part of speech) ([[COGS 101C Lecture 05 Slides.pdf#page=5|S5]]).

| Category | Examples |
| --- | --- |
| Nouns | cat, cup, justice, society, unicorn |
| Determiners | the, a, his, her, that, all, eight |
| Prepositions | on, to, in, between, under, behind |
| Adjectives | stinky, green, smooth, funny, silly |
| Verbs | sleep, go, walk, give, pay, write, read |
| Adverbs | quickly, spitefully, tomorrow |

([[COGS 101C Lecture 05 Slides.pdf#page=5\|S5]])

For the tree work here you only need four word-level categories: noun, verb, determiner and preposition. Adjectives and adverbs are set aside ([[COGS 101C Lecture 05 Slides.pdf#page=13|S13]]). The labels used in linguistics are N, V, Det and P for the words, and S, NP, VP and PP (sentence, noun phrase, verb phrase, prepositional phrase) for the phrases ([[COGS 101C Lecture 05 Slides.pdf#page=14|S14]]).

In "the cat likes the girl", the words are labeled determiner, noun, verb, determiner, noun ([[COGS 101C Lecture 05 Slides.pdf#page=4|S4]]).

## Constituency

A sentence is made up of discrete parts. A **constituent** is a grouping of words that forms a discrete, coherent syntactic unit ([[COGS 101C Lecture 05 Slides.pdf#page=7|S7]]). The question is how to tell which groups of words count. Two tests answer it ([[COGS 101C Lecture 05 Slides.pdf#page=8|S8]]).

### The question test

Ask a question about the sentence. A group of words is a constituent if it could be the answer ([[COGS 101C Lecture 05 Slides.pdf#page=9|S9]]).

> [!example] Worked example
> Sentence: *The cat was sleeping on the desk.*
> - Q: Where was the cat sleeping? A: On the desk.
> - Q: What was the cat doing? A: Sleeping on the desk.
> - Q: Who was sleeping on the desk? A: The cat.
>
> No question can be answered with just "on the", so "on the" is NOT a constituent. ([[COGS 101C Lecture 05 Slides.pdf#page=9|S9]])

### The pro-form substitution test

A **pro-form** is a word that can replace a syntactic constituent. To test a group of words, replace it with a pro-form. If the result is grammatical, the group is a constituent ([[COGS 101C Lecture 05 Slides.pdf#page=10|S10]]). Pronouns (he, him, it, they) are pro-forms, and other pro-forms replace other category types: do, do so, such, be, have, there, then ([[COGS 101C Lecture 05 Slides.pdf#page=10|S10]]).

Each phrase type has its own natural pro-form ([[COGS 101C Lecture 05 Slides.pdf#page=11|S11]]):

| Phrase type | Replace it with | Example |
| --- | --- | --- |
| Noun phrase | a pronoun (he, she, it) | "He likes the girl"; "The boy likes her" | [[COGS 101C Lecture 05 Slides.pdf#page=11\|S11]]
| Verb phrase | "does too" or "do so" | "John likes the girl, and he does too" | [[COGS 101C Lecture 05 Slides.pdf#page=11\|S11]]
| Prepositional phrase | "there" | "The cat was sleeping there" |

([[COGS 101C Lecture 05 Slides.pdf#page=11\|S11]])

> [!example] Worked example
> Sentence: *The cat was sleeping on the desk.*
> - "the cat" becomes "She was sleeping on the desk": a constituent.
> - "on the desk" becomes "The cat was sleeping there": a constituent.
> - "on the" becomes "*The cat was sleeping there desk": ungrammatical, so not a constituent. ([[COGS 101C Lecture 05 Slides.pdf#page=10|S10]])
>
> The asterisk marks an ungrammatical sentence. ([[COGS 101C Lecture 05 Slides.pdf#page=10|S10]])

The same method shows how much a pronoun can swallow ([[COGS 101C Lecture 05 Slides.pdf#page=12|S12]]):

- "Alex was planning to see the entire Lord of the Rings Trilogy this coming Saturday. Sam was planning to see it too." ("it" replaces the whole trilogy phrase.) [[COGS 101C Lecture 05 Slides.pdf#page=12|S12]]
- "Jina wants to visit Paris. I managed to do so last summer." ("do so" replaces the verb phrase.) [[COGS 101C Lecture 05 Slides.pdf#page=12|S12]]
- "I looked for the key to the safe. *Jane looked for it to the safe, too." This is ungrammatical when "it" means "the key". [[COGS 101C Lecture 05 Slides.pdf#page=12|S12]]
- "I looked for the key to the safe. Jane looked for it, too." This is fine when "it" means "the key to the safe". [[COGS 101C Lecture 05 Slides.pdf#page=12|S12]]

([[COGS 101C Lecture 05 Slides.pdf#page=12|S12]])

## Phrase structure rules

Phrase structure rules are recipes for combining expressions of given categories. Their general form is "X → Y1 . . . Yn", where X is a syntactic category and Y1 . . . Yn is a sequence of categories: the immediate constituents of an expression of category X ([[COGS 101C Lecture 05 Slides.pdf#page=43|S43]]). Together with the lexicon, the rules are part of a descriptive grammar of a language ([[COGS 101C Lecture 05 Slides.pdf#page=43|S43]]).

The rule set ([[COGS 101C Lecture 05 Slides.pdf#page=16|S16]]), where parentheses mark optionality:

$$S \rightarrow NP\ VP$$ [[COGS 101C Lecture 05 Slides.pdf#page=16|S16]]
$$NP \rightarrow (det)\ N\ (PP)$$ [[COGS 101C Lecture 05 Slides.pdf#page=16|S16]]
$$VP \rightarrow V\ (NP)\ (PP)$$ [[COGS 101C Lecture 05 Slides.pdf#page=16|S16]]
$$PP \rightarrow P\ NP$$ [[COGS 101C Lecture 05 Slides.pdf#page=16|S16]]

Reading each rule in words, with an example ([[COGS 101C Lecture 05 Slides.pdf#page=17|S17]]):

| Rule | In words | Example |
| --- | --- | --- |
| S → NP VP | A sentence is a noun phrase and a verb phrase. | [The dog] [ate] | [[COGS 101C Lecture 05 Slides.pdf#page=17\|S17]]
| NP → (det) N (PP) | A noun phrase is an optional determiner, a noun, and an optional prepositional phrase. | [The dog], [John], [the key to the safe] | [[COGS 101C Lecture 05 Slides.pdf#page=17\|S17]]
| VP → V (NP) (PP) | A verb phrase is a verb and optionally a noun phrase or prepositional phrase. | [ate [the cake]] | [[COGS 101C Lecture 05 Slides.pdf#page=17\|S17]]
| PP → P NP | A prepositional phrase is a preposition and a noun phrase. | [in [the store]] | [[COGS 101C Lecture 05 Slides.pdf#page=17\|S17]]

([[COGS 101C Lecture 05 Slides.pdf#page=17\|S17]])

## Phrase structure trees

A phrase structure tree is a visual representation of how phrases are built within a descriptive grammar, given the lexicon and the rules ([[COGS 101C Lecture 05 Slides.pdf#page=43|S43]]). Start with "the cat likes the girl" drawn as nested boxes: S contains an NP (det "the", N "cat") and a VP; the VP contains the V "likes" and a second NP (det "the", N "girl") ([[COGS 101C Lecture 05 Slides.pdf#page=15|S15]]).

```mermaid
flowchart TD
    S --> NP1[NP]
    S --> VP
    NP1 --> det1[det]
    NP1 --> N1[N]
    det1 --> the1[the]
    N1 --> boy[boy]
    VP --> V
    VP --> NP2[NP]
    V --> likes
    NP2 --> det2[det]
    NP2 --> N2[N]
    det2 --> the2[the]
    N2 --> girl
```

Tree for "the boy likes the girl". ([[COGS 101C Lecture 05 Slides.pdf#page=19|S19]])

S splits into NP and VP, the NP splits into det and N, and the VP splits into V and a second NP ([[COGS 101C Lecture 05 Slides.pdf#page=18|S18]] [[COGS 101C Lecture 05 Slides.pdf#page=19|S19]]). The result is a hierarchical structure: an organizational structure where every entity, except one, is subordinate to a single other entity. The full sentence is at the top, and units break down into smaller units ([[COGS 101C Lecture 05 Slides.pdf#page=20|S20]]).

> [!example] Worked example
> To draw a tree, apply the rules S → NP VP, NP → (det) N and VP → V (NP). In-class activity: draw trees for "The dog chased the cat.", "John likes Mary." and "He dances." ([[COGS 101C Lecture 05 Slides.pdf#page=21|S21]])

## Structural ambiguity

The same linear order of words can have different structures, depending on where constituents are embedded. This creates ambiguity: multiple interpretations ([[COGS 101C Lecture 05 Slides.pdf#page=22|S22]]).

"The boy watched the girl with binoculars" has 2 possible interpretations: he used binoculars to watch her, or the girl was the one with binoculars ([[COGS 101C Lecture 05 Slides.pdf#page=24|S24]]). What differs between the two is where the prepositional phrase (PP → P NP, "with binoculars") attaches ([[COGS 101C Lecture 05 Slides.pdf#page=27|S27]] [[COGS 101C Lecture 05 Slides.pdf#page=28|S28]] [[COGS 101C Lecture 05 Slides.pdf#page=29|S29]]). Full rules are needed now, with the optional PP in both NP and VP ([[COGS 101C Lecture 05 Slides.pdf#page=26|S26]]).

```mermaid
flowchart TD
    subgraph A["Boy using binoculars (high attachment)"]
    S1[S] --> NPa[NP]
    NPa --> da[det: the]
    NPa --> na[N: boy]
    S1 --> VP1[VP]
    VP1 --> V1[V: watched]
    VP1 --> NPb[NP]
    NPb --> db[det: the]
    NPb --> nb[N: girl]
    VP1 --> PP1[PP]
    PP1 --> P1[P: with]
    PP1 --> NPe[NP]
    NPe --> ne[N: binoculars]
    end
    subgraph B["Girl with binoculars (low attachment)"]
    S2[S] --> NPc[NP]
    NPc --> dc[det: the]
    NPc --> nc[N: boy]
    S2 --> VP2[VP]
    VP2 --> V2[V: watched]
    VP2 --> NPd[NP]
    NPd --> detb[det: the]
    NPd --> Nb[N: girl]
    NPd --> PP2[PP]
    PP2 --> P2[P: with]
    PP2 --> NPf[NP]
    NPf --> nf[N: binoculars]
    end
```

Both trees for the boy-and-binoculars sentence. In each, the PP is P "with" plus an NP made of the N "binoculars". ([[COGS 101C Lecture 05 Slides.pdf#page=27|S27]] [[COGS 101C Lecture 05 Slides.pdf#page=28|S28]])

| Reading | PP attaches to | Name |
| --- | --- | --- |
| boy using binoculars | VP | HIGH ATTACHMENT |
| girl with binoculars | NP | LOW ATTACHMENT |

([[COGS 101C Lecture 05 Slides.pdf#page=29\|S29]])

> [!warning] Common confusion
> The two readings have the same words in the same order. What changes is only the attachment point of the PP: under the VP (the boy uses binoculars) or inside the object NP (the girl has binoculars). ([[COGS 101C Lecture 05 Slides.pdf#page=22|S22]] [[COGS 101C Lecture 05 Slides.pdf#page=29|S29]])

## What does a speaker know?

**Competence** is the implicit knowledge that native speakers have about the "rules" of grammar in their language ([[COGS 101C Lecture 05 Slides.pdf#page=31|S31]]). It includes ([[COGS 101C Lecture 05 Slides.pdf#page=31|S31]]):

- **The lexicon:** the collection of all the words you know, what functions they serve, what they refer to, how they are pronounced and how they are related to other words. [[COGS 101C Lecture 05 Slides.pdf#page=31|S31]]
- **A mental grammar:** all the rules you know about your language.

To a linguist, a grammar is a language system: the set of all the elements and rules (about phonetics, phonology, morphology, syntax and semantics) that make up a language. A rule is a statement of some pattern that occurs in language ([[COGS 101C Lecture 05 Slides.pdf#page=31|S31]]).

**Performance** is what people actually say. Real conversations can be messy, but that does not mean you don't know the language. You know how to walk, but sometimes you may trip ([[COGS 101C Lecture 05 Slides.pdf#page=32|S32]]).

> [!definition]
> Competence = implicit knowledge of the rules. Performance = what people actually produce. ([[COGS 101C Lecture 05 Slides.pdf#page=32|S32]])

### Grammaticality

Deciding which sentences are possible in English is a **grammaticality judgment**, and the study of syntax relies on the judgments of native speakers. A sentence is grammatical (well-formed) if it is a possible sentence of the language ([[COGS 101C Lecture 05 Slides.pdf#page=34|S34]]). ([[COGS 101C Lecture 05 Slides.pdf#page=33|S33]]).

> [!warning] Common confusion
> Syntax is descriptive, not prescriptive. Descriptive grammar is how language is actually used by its speakers, and it is what linguists care about. For example, English speakers find "Let's find out what it's made of" perfectly fine. Prescriptive grammar is what you were taught in grade school ("Don't end a sentence with a preposition!"). ([[COGS 101C Lecture 05 Slides.pdf#page=34|S34]])

Sentences are well-formed or not because of the syntactic properties of their expressions: co-occurrence and word order ([[COGS 101C Lecture 05 Slides.pdf#page=35|S35]]).

### Co-occurrence

Co-occurrence is the set of syntactic properties that determines which expressions may or must appear together in a sentence ([[COGS 101C Lecture 05 Slides.pdf#page=35|S35]]). Words with similar meanings can still have different requirements. Transitive verbs need an object (select, bring); intransitive verbs do not (dance, run) ([[COGS 101C Lecture 05 Slides.pdf#page=36|S36]]).

| Sentence | Verdict |
| --- | --- |
| a) Sally ate an apple. | unmarked |
| b) Sally devoured an apple. | transitive |
| c) Sally ate. | intransitive |
| d) *Sally devoured. | ungrammatical |

"Eat" and "devour" mean similar things but have different co-occurrence requirements ([[COGS 101C Lecture 05 Slides.pdf#page=36\|S36]]).

### Word order

Word order is the linear order in which words can occur in a phrase ([[COGS 101C Lecture 05 Slides.pdf#page=35|S35]]). Languages typically have rules about it ([[COGS 101C Lecture 05 Slides.pdf#page=37|S37]]):

- Sally walked. / *Walked Sally.
- Sally ate an apple. / *Sally an apple ate. / *Ate Sally an apple. / *Ate an apple Sally. [[COGS 101C Lecture 05 Slides.pdf#page=37|S37]]

([[COGS 101C Lecture 05 Slides.pdf#page=37|S37]])

Languages have subjects, verbs and objects, and most have a normal order ([[COGS 101C Lecture 05 Slides.pdf#page=38|S38]]):

| Order | Example languages | Share of languages |
| --- | --- | --- |
| SVO (Subject, Verb, Object) | English | about 35% |
| SOV (Subject, Object, Verb) | Korean, Turkish | about 44% |
| VSO (Verb, Subject, Object) | Arabic, Irish | about 19% |

([[COGS 101C Lecture 05 Slides.pdf#page=38\|S38]])

These categories are not absolute. Calling a language SVO characterizes a general pattern, and there are always exceptions, such as "Apples, I like. It's pears I can't stand." Some languages, especially those with rich morphology, have relatively free word order, for example Hungarian ([[COGS 101C Lecture 05 Slides.pdf#page=39|S39]]).

Adjectives in English also follow a fixed order, which native speakers know without being able to write it out ([[COGS 101C Lecture 05 Slides.pdf#page=44|S44]]):

1. Quantity/Number
2. Quality/Opinion
3. Size
4. Age
5. Shape
6. Color
7. Proper Adjective
8. Purpose/Qualifier

Size comes before color, so "green great dragons" cannot exist. This is more unconscious knowledge of rules ([[COGS 101C Lecture 05 Slides.pdf#page=44|S44]]).

## Form and meaning

Syntax is largely independent of meaning: it depends only on the syntactic properties of words. Grammatical sentences do not have to make sense. "Colorless green ideas sleep furiously." is syntactically well-formed, but "Green sleep colorless furiously ideas." is a mess ([[COGS 101C Lecture 05 Slides.pdf#page=40|S40]]). The independence is not total: structure can give rise to different meanings, so "the cat likes the girl" differs in meaning from "the girl likes the cat" ([[COGS 101C Lecture 05 Slides.pdf#page=40|S40]]).

## Compositionality and recursion

**Compositionality:** the meaning of a complex expression is determined by the meanings of its constituent expressions and the rules used to combine them. The form and meaning of a sentence are built up from smaller parts ([[COGS 101C Lecture 05 Slides.pdf#page=41|S41]]). Speakers do not memorize a huge number of sentences. Some underlying process must let them create infinite sentences from a finite set of words, which links compositionality to duality of patterning and productivity ([[COGS 101C Lecture 05 Slides.pdf#page=41|S41]]).

**Recursion:** the repeated sequential use of a particular type of linguistic element or grammatical structure. Constituents can be embedded within each other, so grammatical sentences could in theory be infinitely long ([[COGS 101C Lecture 05 Slides.pdf#page=42|S42]]):

- I know.
- I know that you know.
- I know that you know that he knows.
- I know that you know that he knows that she knows.
- I know that you know that he knows that she knows that they know. [[COGS 101C Lecture 05 Slides.pdf#page=42|S42]]

The phrase structure rules NP → (Det) N (PP) and PP → P NP appear under the Recursion heading ([[COGS 101C Lecture 05 Slides.pdf#page=42|S42]]).

## Know for the exam

- [ ] Define vocabulary terms from lecture ([[COGS 101C Lecture 05 Slides.pdf#page=46|S46]])
- [ ] Understand competence vs performance ([[COGS 101C Lecture 05 Slides.pdf#page=46|S46]] [[COGS 101C Lecture 05 Slides.pdf#page=32|S32]])
- [ ] Perform constituency tests ([[COGS 101C Lecture 05 Slides.pdf#page=46|S46]])
- [ ] Apply phrase structure rules by drawing trees ([[COGS 101C Lecture 05 Slides.pdf#page=46|S46]])
- [ ] Distinguish between phrase structure trees for ambiguous sentences ([[COGS 101C Lecture 05 Slides.pdf#page=46|S46]])
- [ ] Apply the question test and the pro-form test, and mark ungrammatical sentences with * ([[COGS 101C Lecture 05 Slides.pdf#page=9|S9]] [[COGS 101C Lecture 05 Slides.pdf#page=10|S10]] [[COGS 101C Lecture 05 Slides.pdf#page=11|S11]])
- [ ] Name N, V, Det, P, S, NP, VP and PP, and read the four phrase structure rules ([[COGS 101C Lecture 05 Slides.pdf#page=14|S14]] [[COGS 101C Lecture 05 Slides.pdf#page=16|S16]])
- [ ] Explain high versus low attachment of the PP "with binoculars" ([[COGS 101C Lecture 05 Slides.pdf#page=29|S29]])
- [ ] Tell descriptive from prescriptive grammar, and co-occurrence from word order ([[COGS 101C Lecture 05 Slides.pdf#page=34|S34]] [[COGS 101C Lecture 05 Slides.pdf#page=35|S35]])
- [ ] Define compositionality and recursion ([[COGS 101C Lecture 05 Slides.pdf#page=41|S41]] [[COGS 101C Lecture 05 Slides.pdf#page=42|S42]])
