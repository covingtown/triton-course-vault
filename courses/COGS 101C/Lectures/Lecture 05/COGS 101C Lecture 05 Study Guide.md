# COGS 101C — Lecture 05: Syntax

> [!abstract] Executive Summary & Scope
> This lecture explores **syntax**, the formal study of how words and phrases combine to construct sentences `(Slides 1–2)`. It bridges the gap between individual morphemes and sentence-level meaning by examining **syntactic categories (parts of speech)** `(Slides 4–5, 13–14)`, **constituency** and empirical tests for it `(Slides 7–12)`, and **phrase structure rules** that govern hierarchical tree representations `(Slides 15–20)`. The lecture also covers **structural ambiguity** (high vs. low attachment) `(Slides 22–29)`, the cognitive distinction between **competence and performance** `(Slides 31–32)`, descriptive versus prescriptive **grammaticality** `(Slides 33–34)`, core syntactic properties like **co-occurrence and word order** `(Slides 35–39)`, and fundamental linguistic design features including **compositionality and recursion** `(Slides 40–42)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Syntax and Lexical Categories
*   **Hierarchical Linguistic Units**: Language builds upward from phonemes (contrastive sounds) to morphemes (smallest meaningful units) to words, and finally to sentences via syntax `(Slide 2)`.
*   **Syntactic Categories (Parts of Speech)**: Categories dictate how words behave distributionally within phrases `(Slide 5)`:
    *   **Nouns (N)**: Entities, objects, or concepts (e.g., *cat, cup, justice, society, unicorn*).
    *   **Determiners (Det)**: Specifiers of nominal expressions (e.g., *the, a, his, her, that, all, eight*).
    *   **Prepositions (P)**: Relational markers indicating space, time, or direction (e.g., *on, to, in, between, under, behind*).
    *   **Adjectives (Adj)**: Modifiers attributing qualities (e.g., *stinky, green, smooth, funny, silly*).
    *   **Verbs (V)**: Actions, states, or processes (e.g., *sleep, go, walk, give, pay, write, read*).
    *   **Adverbs (Adv)**: Modifiers of verbs, adjectives, or other adverbs (e.g., *quickly, spitefully, tomorrow*).

### Constituency and Empirical Testing
*   **Constituent Definition**: A grouping of words that forms a discrete, coherent syntactic unit within a sentence `(Slide 7)`.
*   **The Question Test**: 
    *   *Mechanism*: Formulate a wh-question about a sentence; any string of words that can naturally stand alone as the direct answer forms a valid constituent `(Slide 9)`.
    *   *Example*: For "The cat was sleeping on the desk," asking "Where was the cat sleeping?" yields "On the desk" (a valid constituent, specifically a Prepositional Phrase). Asking "On the" fails because no natural question isolates that string `(Slide 9)`.
*   **Pro-Form Substitution Test**:
    *   *Mechanism*: Replace a candidate string with a pro-form (a word class that substitutes for a full syntactic category). If the resulting sentence is grammatical, the tested string is a constituent `(Slide 10)`.
    *   *Diagnostic Pro-Forms*:
        *   **Noun Phrases (NP)**: Replace with pronouns (*he, she, it, they*). E.g., *"The cat"* $\rightarrow$ *"She was sleeping on the desk"* `(Slide 10, 11)`.
        *   **Verb Phrases (VP)**: Replace with *"does too"* or *"do so"*. E.g., *"John likes the girl, and he does too"* `(Slide 11, 12)`.
        *   **Prepositional Phrases (PP)**: Replace with locative/directional pro-forms like *"there"*. E.g., *"The cat was sleeping on the desk"* $\rightarrow$ *"The cat was sleeping there"* `(Slide 10, 11)`.
    *   *Ungrammaticality Asterisk (`*`)*: Marks strings that fail tests, proving they lack constituent status (e.g., `*The cat was sleeping there desk`) `(Slide 10, 12)`.

### Phrase Structure Rules and Hierarchical Trees
*   **Phrase Structure Notation**: Abbreviated syntactic labels include Sentence ($S$), Noun Phrase ($NP$), Verb Phrase ($VP$), Determiner ($Det$), Preposition ($P$), Prepositional Phrase ($PP$), Noun ($N$), and Verb ($V$) `(Slide 14)`.
*   **Core Phrase Structure Rules**: Rules take the generative form $X \rightarrow Y_1 \ldots Y_n$, where parentheses denote optional elements `(Slide 16, 43)`:
    *   $S \rightarrow NP \space VP$ `(Slide 16)`
    *   $NP \rightarrow (Det) \space N \space (PP)$ `(Slide 16)`
    *   $VP \rightarrow V \space (NP) \space (PP)$ `(Slide 16)`
    *   $PP \rightarrow P \space NP$ `(Slide 16)`
*   **Hierarchical Structure**: Except for the root node ($S$), every entity in a phrase structure tree is subordinate to exactly one higher-level entity, enabling recursive embeddings of smaller units into larger phrases `(Slide 20)`.

### Structural Ambiguity
*   **Definition**: Occurs when an identical linear sequence of words permits multiple syntactic tree structures due to varying possibilities of constituent embedding or attachment `(Slide 22)`.
*   **Attachment Ambiguity Case Study**: *"The boy watched the girl with binoculars"* `(Slide 23–29)`:
    *   **High Attachment (VP Attachment)**: The prepositional phrase (*with binoculars*) attaches directly to the higher $VP$ node. *Interpretation*: The boy used binoculars as an instrument to perform the watching action `(Slide 27, 29)`.
    *   **Low Attachment (NP Attachment)**: The prepositional phrase attaches inside the lower $NP$ node (*the girl with binoculars*). *Interpretation*: The girl is characterized as possessing or carrying the binoculars `(Slide 27, 29)`.

### Linguistic Competence, Performance, and Grammaticality
*   **Competence vs. Performance** `(Slide 31–32)`:
    *   **Competence**: The implicit, subconscious mental knowledge native speakers possess regarding the grammar and rules of their language.
    *   **Performance**: Actual linguistic output in real-time conversation, which can be noisy, hesitant, or error-prone (analogous to knowing how to walk vs. occasionally tripping).
*   **Descriptive vs. Prescriptive Grammar** `(Slide 34)`:
    *   **Descriptive Grammar**: Empirical analysis of how a language is actually used by native speakers (the primary focus of linguistic science).
    *   **Prescriptive Grammar**: Institutional, normative rules taught in classrooms dictating how people *should* speak (e.g., "do not end a sentence with a preposition").
*   **Syntactic Properties Regulating Well-Formedness** `(Slide 35)`:
    *   **Co-occurrence**: Requirements dictating which expressions must or may combine (e.g., transitive verbs like *devour* require an NP object, whereas intransitive verbs like *sleep* or *dance* do not; hence `*Sally devoured` is ungrammatical) `(Slide 36)`.
    *   **Word Order**: Linear sequencing rules governing phrase categories. While English is strict **SVO** (Subject-Verb-Object, ~35% of languages), others use **SOV** (Korean/Turkish, ~44%) or **VSO** (Arabic/Irish, ~19%) `(Slide 37–38)`. Word order rules can also flex via topicalization (e.g., *"Apples, I like"*) or in morphologically rich languages like Hungarian `(Slide 39)`.

### Form, Meaning, Compositionality, and Recursion
*   **Independence of Syntax and Meaning**: Syntactic well-formedness does not require semantic coherence, famously demonstrated by Noam Chomsky's sentence *"Colorless green ideas sleep furiously"*, which is syntactically well-formed despite lacking plausible meaning `(Slide 40)`.
*   **Compositionality**: The principle that the meaning of a complex expression is systematically determined by the meanings of its syntactic constituents and the combinatorial rules applied to them `(Slide 41)`.
*   **Recursion**: The repeated sequential embedding of a linguistic category within another category of the same type (e.g., embedding clauses infinitely via complementizers: *"I know that you know that he knows..."*), enabling the generation of infinite sentences from finite lexicons `(Slide 42)`.
*   **Adjective Ordering Constraints**: Native speakers implicitly obey strict universal or language-specific ordering hierarchies for multiple adjectives (Quantity $\rightarrow$ Quality/Opinion $\rightarrow$ Size $\rightarrow$ Age $\rightarrow$ Shape $\rightarrow$ Color $\rightarrow$ Proper Adjective $\rightarrow$ Purpose/Qualifier), sounding ungrammatical or "maniacal" if violated (e.g., green great dragons cannot exist) `(Slide 44)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Syntax** | The scientific study of how sentences are constructed from words and phrases, and how linguistic expressions combine to form larger expressions `(Slide 2)`. |
| **Constituent** | A grouping of words that forms a discrete, coherent syntactic unit within a sentence, verified via constituency tests `(Slide 7)`. |
| **Pro-Form** | A word that can replace a syntactic constituent of a specific category (e.g., pronouns like *it* for noun phrases, *do so* for verb phrases, *there* for prepositional phrases) `(Slide 10)`. |
| **Phrase Structure Rule** | A descriptive generative rule of the form $X \rightarrow Y_1 \ldots Y_n$ specifying the immediate syntactic constituents ($Y_1 \ldots Y_n$) for a parent category ($X$) `(Slide 16, 43)`. |
| **Structural Ambiguity** | A condition where a single linear string of words corresponds to multiple distinct phrase structure trees, yielding multiple semantic interpretations `(Slide 22)`. |
| **High Attachment** | A structural configuration in ambiguity where a modifier phrase (e.g., $PP$) attaches to a higher phrasal node ($VP$), modifying the overarching action `(Slide 29)`. |
| **Low Attachment** | A structural configuration in ambiguity where a modifier phrase attaches to a lower internal node (e.g., $NP$), modifying the immediate nominal constituent `(Slide 29)`. |
| **Linguistic Competence** | The implicit, subconscious mental knowledge native speakers possess concerning the grammatical rules and system of their native language `(Slide 31)`. |
| **Linguistic Performance** | The observable, real-time actual production and comprehension of language by speakers, which can be affected by cognitive slips or noise `(Slide 32)`. |
| **Descriptive Grammar** | An empirical account of how a language is actually structured and used by its native speaker population, distinct from prescriptive rules `(Slide 34)`. |
| **Co-occurrence** | A syntactic property determining which expressions must or may co-occur based on subcategorization frames (e.g., transitive vs. intransitive verb requirements) `(Slide 35, 36)`. |
| **Compositionality** | The foundational principle that the semantic interpretation of a complex phrasal expression is a direct function of its constituent meanings and combination rules `(Slide 41)`. |
| **Recursion** | The repeated embedding of a syntactic structure inside another structure of the same type, allowing the generation of infinitely long grammatical sentences `(Slide 42)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    S["Sentence (S)"] --> NP_Subj["Noun Phrase (NP)"]
    S --> VP["Verb Phrase (VP)"]
    
    NP_Subj --> Det1["Determiner (Det: 'the')"]
    NP_Subj --> N1["Noun (N: 'boy')"]
    
    VP --> V["Verb (V: 'watched')"]
    VP --> NP_Obj["Noun Phrase (NP)"]
    
    NP_Obj --> Det2["Determiner (Det: 'the')"]
    NP_Obj --> N2["Noun (N: 'girl')"]
    
    %% Ambiguity Branching for PP Attachment
    VP -.->|"Low Attachment (NP Node)"| PP_Low["Prepositional Phrase (PP)"]
    PP_Low --> P_Low["Preposition (P: 'with')"]
    PP_Low --> NP_Low["Noun Phrase (NP: 'binoculars')"]
    
    VP -.->|"High Attachment (VP Node)"| PP_High["Prepositional Phrase (PP)"]
    PP_High --> P_High["Preposition (P: 'with')"]
    PP_High --> NP_High["Noun Phrase (NP: 'binoculars')"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: Formal generative syntax utilizes context-free grammar rewrite rules rather than continuous mathematical equations. The primary formalisms in this lecture are structural rewrite rules and linear typological distributions)* `(Slide 16, 38)`:

*   **General Phrase Structure Rewrite Rule**:
    $$\mathbf{X \rightarrow Y_1 Y_2 \ldots Y_n}$$
    Where $\mathbf{X}$ is a parent syntactic category and $\mathbf{Y_1 \ldots Y_n}$ represents its immediate ordered child constituents `(Slide 43)`.

*   **Global Cross-Linguistic Word Order Typology Proportions**:
    $$\sum_{i} \text{Typology}_i = \text{SOV } (44\%) + \text{SVO } (35\%) + \text{VSO } (19\%) + \text{Others } (\approx 2\%) = 100\%$$
    Reflecting empirical language typology distributions across known human languages `(Slide 38)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Constituency Identification via Pro-Forms
> In the sentence *"Alex was planning to see the entire Lord of the Rings Trilogy this coming Saturday,"* a researcher wants to prove that *"the entire Lord of the Rings Trilogy"* forms a single constituent. Which empirical test and substitution best demonstrate this?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The **Pro-Form Substitution Test** (specifically pronoun/pro-NP replacement). 
> > *Explanation*: Replacing the candidate string with the pronoun *"it"* yields the grammatical sentence *"Sam was planning to see it too."* Because the substitution preserves grammaticality without altering the core structural slot of the object noun phrase, *"the entire Lord of the Rings Trilogy"* is empirically proven to be a discrete constituent `(Slide 10, 12)`.

---

> [!question] Drill 2: Transitivity and Co-occurrence Violations
> Consider the sentences: 
> (A) *"Sally devoured an apple."* 
> (B) `*Sally devoured.` 
> Why is sentence (B) considered ungrammatical by native speakers despite *devour* and *eat* sharing highly similar semantic meanings?
>
> > [!faq]- Click to reveal solution
> > **Answer:** A violation of **co-occurrence requirements (subcategorization)** based on syntactic transitivity.
> > *Explanation*: While the verb *eat* is optionally transitive/intransitive (permitting both *"Sally ate"* and *"Sally ate an apple"*), the verb *devour* is strictly a **transitive verb**. Transitive verbs possess a syntactic property requiring them to co-occur with a direct object Noun Phrase. Omitting this required complement violates the co-occurrence rules of English syntax, yielding an ungrammatical string marked with an asterisk `(Slide 36)`.

---

> [!question] Drill 3: Structural Ambiguity and Attachment Sites
> During sentence processing of *"The boy watched the girl with binoculars,"* a reader interprets the sentence as meaning the girl was carrying the binoculars. What type of syntactic attachment does this represent, and where does the Prepositional Phrase attach in the phrase structure tree?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Low Attachment** (Noun Phrase attachment).
> > *Explanation*: In low attachment, the Prepositional Phrase (*with binoculars*) attaches directly inside the lower object **Noun Phrase ($NP$)** node alongside *"the girl"*, rather than to the higher **Verb Phrase ($VP$)** node. This structurally modifies the nominal entity (*the girl*) rather than the verb's action (*watched*), producing the interpretation that the girl possesses the binoculars `(Slide 27, 29)`.

---

> [!question] Drill 4: Competence vs. Performance in Syntax
> If a native English speaker stumbles, pauses, or accidentally repeats a phrase mid-sentence during an emotional public speech, does this mean their underlying syntactic competence is flawed? Explain using linguistic definitions.
>
> > [!faq]- Click to reveal solution
> > **Answer:** No, it reflects a temporary limitation in **performance**, not a deficit in **competence**.
> > *Explanation*: **Competence** refers to the native speaker's implicit, abstract mental knowledge of the rules and grammar of their language. **Performance** refers to the actual, real-time physical execution of speech, which is prone to cognitive noise, fatigue, stress, and physiological interruptions. Just as knowing how to walk does not prevent someone from occasionally tripping, a performance error does not imply a lack of underlying linguistic competence `(Slide 31, 32)`.