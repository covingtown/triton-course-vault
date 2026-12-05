# COGS 150 Lecture 05: (What) do LLMs understand about language?

## What this lecture is about

Meetings 1-4 covered how language models and neural networks work; meetings 5-7 treat them the way you would treat a mind, as objects of cognitive psychology and cognitive neuroscience ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=4|S4]]). The central questions are what LLMs know about grammar and what they "understand" about meaning. Each question is a test of whether language statistics alone can produce human-like behavior. The grammar half revolves around the nativist versus empiricist debate and three case studies. The meaning half defines "understanding" several ways and tests LLMs on affordances, situation models and negation.

## Why use LLMs for cognitive science

LLMs are used for two purposes ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=5|S5]]):

- **Testing sufficiency.** How much of what humans do can be accounted for by what LLMs do, without bodies, interaction or agency? ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=5|S5]])
- **Detecting convergence.** Do humans and models converge on similar architecture, mechanism or behavior? That bears on whether humans are special, and on whether what humans do is shaped by the nature of the task ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=5|S5]]).

## Where does grammar come from?

Human language, grammar included, is complex, and there is a longstanding interest in how people acquire it. Two views answer the question ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=7|S7]]):

| View | Claim |
| --- | --- |
| Nativist | We are genetically endowed with domain-specific, language-learning abilities. |
| Anti-nativist (empiricist) | Children acquire language using domain-general learning abilities. |

Both sides ask the same thing: what mechanisms, constraints and data make grammatical knowledge acquirable? ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=7|S7]])

### The nativist case: poverty of the stimulus

Chomsky famously supported the nativist view with the **poverty of the stimulus** argument ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=8|S8]]). It is a short deduction, and you should be able to reproduce it ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=9|S9]]):

1. Children must learn language either by (1) applying domain-general learning rules to linguistic input, or (2) through innate linguistic structure ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=9|S9]]).
2. If children use (1), they can never learn anything for which they lack direct evidence ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=9|S9]]).
3. But children do learn things for which they lack direct evidence.
4. From steps 2 and 3, some things must be learned without domain-general learning rules ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=9|S9]]).
5. From steps 1 and 4, those things must be acquired through innate linguistic structure ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=9|S9]]).

The argument rests on the claim that the input is poor. The input is said to be poor in three ways ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=11|S11]]):

| Problem | Example |
| --- | --- |
| Lack of negative evidence | Parents don't always correct their children's grammar ("Me love mommy!"). [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=11\|S11]] |
| "Degeneracy" of quality | Children hear speech errors, disfluencies and other "performance" errors. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=11\|S11]] |
| Idiosyncrasies in input | Everyone speaks a little differently. |

Despite this, children (arguably) learn consistent rules and learn what is grammatically appropriate and inappropriate. One possible explanation is language-specific innate constraints, a **universal grammar**, which would also explain **linguistic universals**, properties shared across languages ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=12|S12]]).

### The empiricist case: the power of learning

Empiricists stress general learning mechanisms and the surprisingly informative role of linguistic input ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=13|S13]]). Three ideas support them ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=14|S14]]):

| Idea | Content |
| --- | --- |
| Statistical learning | Perhaps the brain is wired for associations, including in language. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=14\|S14]] |
| Rich linguistic input | If the input is rich enough, you can induce "rules" through statistical learning. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=14\|S14]] |
| Rich experience | Language is also grounded in other kinds of experience (social, embodied, etc.). [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=14\|S14]] |

Statistical learning from rich linguistic input should sound familiar, because it describes what LLMs do ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=15|S15]]).

### Why LLMs bear on the debate

The debate turns on data and learning. Nativists say there is insufficient evidence to account for our grammatical knowledge; empiricists say much (all?) of it emerges from applying learning mechanisms to linguistic input. Statistical language models learn by tracking the statistics of language use, so they may be a good way to adjudicate between the views ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=16|S16]]). Keep three variables in mind through every study: system architecture, data quality and data quantity ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=17|S17]]).

## How to test a language model's grammar

The goal is to find out what a given LM has learned about grammar. The strategy has three steps ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=19|S19]]):

```mermaid
flowchart LR
    A["Fit language model on a training corpus"] --> B["Develop stimuli to test model"] --> C["Calculate model surprisal for stimuli"]
```

([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=19|S19]])

- Training corpora can be Wikipedia or transcripts of child-directed speech ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=20|S20]]).
- The stimuli are typically **minimal pairs**: a grammatical and an ungrammatical sentence differing minimally, such as "The author laughs" versus "The author laugh*" ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=21|S21]]).
- If the model has learned the rule, surprisal should be higher for the ungrammatical sentence than for the grammatical one ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=24|S24]]).

> [!definition] Surprisal
> The measure used to read an LM's "opinion" about a sentence. A sentence the model finds improbable has high surprisal. Larger surprisal indicates a lower probability of observing the target. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=24|S24]]; [[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=3&selection=92,0,92,59|Jones-2026 PDF p. 3]] %%q: Larger surprisal indicates a lower probability of observing%%)

## Case study 1: Linzen et al. (2016), subject-verb agreement in LSTMs

**Question:** are LSTM networks sensitive to subject-verb agreement? ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=25|S25]])

### The grammar being tested

In Standard American English, the form of a third-person present tense verb depends on the number of the subject (singular versus plural). Because the subject and verb are not always adjacent, the rule is harder than it looks ("The keys (to the cabinet) are on the table"). Intervening words can interfere, producing **agreement attraction errors**: "The keys (to the cabinets) is on the table" ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=26|S26]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=27|S27]]). An intervening noun of the opposite number is an **agreement attractor**.

### Study 1: a supervised number-prediction task

```mermaid
flowchart LR
    A["Extract ~1.35M examples of subject-verb agreement"] --> B["Train LSTM on ~120K, predict number (singular vs. plural)"] --> C["Test LSTM on ~1.2M, assess accuracy"]
```

([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=28|S28]])

Overall accuracy is above 99%, and performance does not degrade much with the distance between noun and verb ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=29|S29]]). The interesting question is what happens with attractors.

> [!figure] Bar chart: error rate by subject number and last intervening noun
> Error rate is plotted for plural and singular subjects, with bars for no intervening noun, a plural one and a singular one. The tallest bars are the mismatched cases: plural subjects with a singular intervening noun, and singular subjects with a plural one; the "None" bars are lowest. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=30|S30]])

Reading the chart: for singular subjects, error increases when the intervening noun is plural; for plural subjects, error increases when it is singular. The model is "misled" by the intervening noun ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=31|S31]]).

### Study 2: ordinary language modeling

The first task is supervised, so what about a more traditional language-modeling task ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=32|S32]])? The setup is ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=33|S33]]):

1. Select an LLM (an LSTM trained on more than 1B words with about 1B parameters) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=33|S33]]).
2. Select a subset of subject/verb agreement cases.
3. Compare surprisal for the grammatical versus the ungrammatical target.

They also compare against their own smaller LSTM and a model trained to predict verb inflection directly (an easier task) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=33|S33]]).

> [!figure] Line chart: error rate by count of attractors (0-4)
> Four series are shown: "Our LM", "Google LM", the verb-inflection model, plus dashed "Random" and "Majority" baselines. The verb-inflection model stays low across attractor counts. The two language models rise steeply with more attractors, and Our LM climbs to roughly the random-guessing line by two attractors and past it after that. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=34|S34]])

The verb-inflection model does well; the models trained for language modeling do much worse, with very high error rates especially when more attractors are present ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=34|S34]]).

### Where the models fail

LSTMs err in three recognizable ways ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=35|S35]]):

| Struggle | Example | What the LSTM does |
| --- | --- | --- |
| Noun-noun compounds | "Information technology (IT) assets commonly hold large volumes of confidential data." | Misidentifies the noun as singular. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=35\|S35]] |
| Ambiguous verbs | "The ship that the player drives has a very high speed." | Misidentifies the verb ("drives") as a plural noun. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=35\|S35]] |
| Identifying the number of the subject | "The lead is also rather long; 5 paragraphs is lengthy for an article." | Misidentifies "paragraphs" as plural, though it is construed as singular. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=35\|S35]] |

### Findings and the human comparison

- Trained to predict number directly, LSTMs are very good.
- Trained on language modeling, LSTMs are good when the number of attractors is below 1 but deteriorate once attractors reach 1 or more ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=36|S36]]).

Humans make agreement errors too, and Bock & Miller (1991) found that the number of errors depends on the number of attractors ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=36|S36]]). The human error rates for comparison are ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=37|S37]]):

| Study | Measure | Error rate |
| --- | --- | --- |
| Bock & Miller (1991) | Production errors | ~15-20% |
| Nicol et al. (1997) | Comprehension errors | 3-6% |
| Tanner et al. (2014) | Acceptability judgment errors | ~10-20% |

The human magnitudes seem smaller than the models' ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=37|S37]]). The study's conclusion is that LSTMs can capture a non-trivial amount of grammatical structure given targeted supervision, but the language modeling signal is insufficient for syntax-sensitive dependencies and should be supplemented with more direct supervision ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=38|S38]]).

> [!warning] Common confusion
> Saying LSTMs learned agreement is true for the supervised number-prediction task (above 99% accuracy) and much weaker for plain language modeling. Which training signal the model got changes the answer ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=36|S36]]).

## Case study 2: Hu et al. (2020), a suite of syntactic tests

**Question:** a suite of methods to assess syntactic generalization in state-of-the-art LLMs ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=39|S39]]). The suite covers six syntactic rules. In each example the starred option is the ungrammatical one ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=45|S45]]):

| Syntactic rule | Example(s) |
| --- | --- |
| Agreement | The keys (are/is*) on the table. |
| Licensing | (No/most*) students have ever lived here. |
| Garden-path effects | The employees understood (that) the contract would be changed soon due to other priorities. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=42\|S42]] |
| Center embedding | The diamond that the thief (stole/glittered*) (glittered/stole*). |
| Long-distance dependencies | I know (what/that*) the lion devoured at sunrise. |
| Syntactic cleft | What he (did/devoured*) after coming in from the rain was eat a hot meal. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=45\|S45]] |

The models compared are an LSTM, an RNN trained on grammar, a Transformer (GPT-2) and a 5-gram model. "Accuracy" here is **syntactic generalization**: producing surprisal values that conform to patterns in psycholinguistic data ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=47|S47]]).

> [!figure] Bar chart: syntactic generalization (SG) score by model
> Bars for GPT-2-XL, GPT-2, Transformer-XL, JRNN, GPT-2, GRNN, RNNG, ON-LSTM, LSTM and n-gram are in descending order. GPT-2-XL has the best overall score and the n-gram model the lowest, at about the chance line. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=48|S48]])

> [!figure] Grouped bar chart: SG score by syntactic test (circuit) and model
> Each of the six tests has one bar per model. Center embedding is an easier task and licensing a harder one; within a test, bars differ by architecture. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=49|S49]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=50|S50]])

Findings ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=51|S51]]):

- Clear effect of architecture: transformers > LSTM > n-gram.
- Some syntactic generalizations are harder (for example licensing) than others.
- Performance also dissociates from perplexity and from the amount of training data ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=51|S51]]).

## Case study 3: GPT-3 and beyond

In December 2023 a paper argued that GPT-3 also fails on certain key grammatical constructions. The method: present sentences to GPT-3 (and ChatGPT) and ask "Is the following sentence grammatically correct?", then replicate with English-speaking participants ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=52|S52]]).

> [!figure] Line chart: accuracy on grammatical versus ungrammatical sentences
> Three models (davinci2, davinci3, ChatGPT) are plotted. Accuracy is higher on grammatical than on ungrammatical sentences for each. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=52|S52]])

The pattern: the models are accurate for grammatical sentences but not ungrammatical ones, a "yes" bias ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=53|S53]]). The authors (Dentella et al., 2023) drew a strong conclusion from this, including that such LMs cannot serve as cognitive models of the human language capacity at their current stage ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=54|S54]]). The objection is about method: is yes/no prompting the right way to probe an LLM?

The January 2024 response paper (Hu et al., 2024) measured surprisal instead of asking for yes/no. For each original item they built a minimal pair, measured the LLM's surprisal for each member, and checked that surprisal was higher for the ungrammatical one ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=55|S55]]).

> [!figure] Panel of bar charts: proportion correct by category and condition
> Eight categories (Anaphora, Center Embedding, Comparative Illusion, Intrusive Resumption, NPIs, Order of Adjectives, Order of Adverbs, Plural Attraction) show grammatical and ungrammatical bars for davinci2 and davinci3. Most are at ceiling. The Center Embedding panel is empty, showing only the chance line; humans are also at chance there. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=56|S56]])

Even when scored on yes versus no responses, GPT-4 outperforms humans. The confusion matrix (rows are the item's condition, columns the response) is ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=57|S57]]):

| Condition | Rater | Responds "Gram." | Responds "Ungram." |
| --- | --- | --- | --- |
| Gram. | GPT-4 | 0.85 | 0.15 |
| Ungram. | GPT-4 | 0.03 | 0.97 |
| Gram. | Human | 0.79 | 0.21 |
| Ungram. | Human | 0.27 | 0.73 |

([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=57|S57]])

Hu et al. (2024) conclude that LLMs show strong and human-like grammatical generalization capabilities ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=57|S57]]).

> [!warning] Common confusion
> The two GPT-3 papers probe the model differently. The yes/no question showed a "yes" bias; the response paper instead compared surprisal across minimal pairs and found LLMs better. Check how a model was probed before concluding it "fails" at grammar ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=55|S55]]).

## Where the grammar debate stands

The grammar half comes down to four points ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=58|S58]]):

- How we learn grammar has puzzled linguists for decades; some (like Chomsky) argue for innate knowledge, others that we can learn grammar from input ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=58|S58]]).
- LLMs could be a useful test of the empiricist hypothesis.
- LSTMs are sensitive to agreement but confused by agreement attractors (Linzen et al., 2016), and across tasks transformers outperform other architectures (Hu et al., 2020) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=58|S58]]).
- There is a debate over GPT-3+ LLMs and grammar (Dentella et al., 2023; Hu et al., 2024) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=58|S58]]).

Some (for example Piantadosi et al., 2023) argue this evidence conclusively refutes Chomsky's approach to language ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=59|S59]]). Three considerations temper that, and the debate will likely continue for years ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=60|S60]]):

- **Architecture** may act as a kind of "inductive bias" (Linzen et al., 2018).
- **Amount of training data:** LLMs see more words than children, so are they too "data-hungry"? ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=60|S60]])
- **Kind of training:** is RLHF importantly different from pre-training or SFT? ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=60|S60]])

## What is "understanding"?

"Understanding" is not easy to define, since there are many perspectives. Four example aspects, each with a guiding question, illustrate what "understanding" might involve (the list is not exhaustive) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=62|S62]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=63|S63]]):

| Aspect of understanding | What it involves |
| --- | --- |
| Capturing features of words | Similarity, concreteness, etc. |
| Responding to novel situations | How would object X behave in situation Y? |
| Tracking changes in a situation | Who did what to whom, when, and why? [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=63\|S63]] |
| Determining what is logically true | Negation, quantification, etc. |

LLMs are pretty good at the first. It is less clear how good they are at the other aspects ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=64|S64]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=65|S65]]). If these abilities depend on meaning, then where does meaning come from and how is it represented ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=66|S66]])? Three theories are named, again not exhaustive ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=67|S67]]):

```mermaid
flowchart TB
    Q["Where does meaning come from?"] --> D["Distributional semantics"]
    Q --> G["Grounded semantics"]
    Q --> L["Logic-based semantics"]
```

([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=67|S67]])

| Theory | Relation to LLMs |
| --- | --- |
| Distributional semantics | This is what LLMs are based on ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=68\|S68]]). |
| Grounded semantics | This is what most LLMs don't have, at least those that aren't multimodal ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=69\|S69]]). |
| Logic-based semantics | A more traditional theory of meaning, but it is unclear whether LLMs have it ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=70\|S70]]). |

As with grammar, LLMs can serve as a model: what information is necessary for which behaviors? ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=71|S71]]) The three case studies that follow each probe one aspect.

## Case study 1: Affordances

An object's **affordances** are its "opportunities for action": the things a given organism can use that object for ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=72|S72]]). Affordances are co-determined by the environment and agent, so a chair might afford sitting for a person but not an elephant ([[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=1&selection=153,42,154,42|Jones-2026 PDF p. 1]] %%q: Affordances are co-determined by the environment and agent%%).

Why they make a good test: some affordances can probably be learned distributionally (a towel is for drying), but predicting novel uses of an item (a shirt for drying) might require grounded experience ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=72|S72]]). Understanding affordances requires combining knowledge of the world, actions and individual words ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=73|S73]]).

### The experiment

Jones et al. ask whether distributional semantics can account for our knowledge of affordances. The experiment builds on Glenberg and Robertson (2000), who built scenarios where a distributional model (LSA) showed no effect of afforded versus nonafforded actions, while people rated afforded scenarios as more sensible ([[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=2&selection=4,6,4,57|Jones-2026 PDF p. 2]] %%q: Human comprehenders rated the afforded scenarios as%%). The materials ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=74|S74]]):

| | Text |
| --- | --- |
| Setting | After wading barefoot in the lake, Erik needed something to get dry. [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=74\|S74]] |
| Critical | He used his ____ to dry his feet. |
| Afforded | shirt |
| Non-Afforded | glasses |
| Related | towel |

Participants rate each version on two scales: **sensibility** (1 virtual nonsense to 7 completely sensible) and **envisioning** (1 impossible to imagine to 7 easy to imagine) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=74|S74]]). In the version discussed in class, 24 participants rate all conditions for 18 scenarios ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=74|S74]]).

Both towels and shirts can dry feet, but towels are more strongly associated with drying ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=74|S74]]; [[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=3&selection=2,26,3,27|Jones-2026 PDF p. 3]] %%q: towels are more strongly associated with drying than shirts are%%).

### Predictions

If people are sensitive to affordances, their sensibility ratings should be Related (towel) > Afforded (shirt) > Non-afforded (glasses) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=76|S76]]). The LLM baseline is surprisal in context, the probability of each word given "...to get dry. He used his" ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=77|S77]]). If LLMs are sensitive to affordances, surprisal should be Non-afforded (glasses) > Afforded (shirt) > Related (towel) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=79|S79]]). Note that surprisal predictions run opposite to rating predictions: low surprisal corresponds to a high sensibility rating.

### Results

> [!figure] Bar chart: GPT-3 surprisal by condition
> Bars for Non-Afforded, Afforded and Related show GPT-3 surprisal, with the Non-Afforded bar highest. A significance marker connects Non-Afforded and Afforded, so GPT-3 does show the non-afforded (glasses) versus afforded (shirt) effect. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=80|S80]])

> [!figure] Violin plots: human sensibility judgments next to inverted GPT-3 surprisal
> Left panel: human sensibility judgments for Nonafforded, Afforded and Related. Right panel: GPT-3 surprisal multiplied by -1 for the same conditions. Both show an effect, but it is larger in humans, so GPT-3 cannot fully explain it. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=81|S81]])

Three transformer models were tested (BERT, RoBERTa and GPT-3). Only GPT-3 surprisal was significantly higher for nonafforded than afforded scenarios ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=80|S80]]; [[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=3&selection=123,10,123,57|Jones-2026 PDF p. 3]] %%q: Only GPT-3 is surprised by nonafforded actions.%%). It then asked the stronger question of whether the NLM measures can account for the effect of affordedness on human judgments. Entering condition into the model still explained significant extra variance on top of every NLM measure. The best measure, GPT-3 surprisal, explained R^2 = 0.13 of human sensibility variance while condition explained 0.34 ([[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=4&selection=217,40,218,60|Jones-2026 PDF p. 4]] %%q: no measure was able to account for all of the variance explained by Affordedness%%).

Summary of findings ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=82|S82]]):

- GPT-3 is sensitive to novel affordances, which is impressive.
- But it is not as sensitive as humans.
- That leaves room for other mechanisms in humans, such as grounding, innate concepts and advanced reasoning ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=82|S82]]).

> [!warning] Common confusion
> Two questions get mixed up. Is the model sensitive to the distinction? GPT-3 gets a yes. Can the model explain humans' sensitivity? It gets a no. Only the weaker claim is supported. These are the weaker and the stronger interpretation of the question ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=82|S82]]; [[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=5&selection=134,1,135,10|Jones-2026 PDF p. 5]] %%q: distributional methods continue to fall short%%).

One explanation for why humans exceed models is that the models lack bodily experience ([[Jones et al. (2026) Distributional Semantics & Affordances.pdf#page=6&selection=134,8,135,24|Jones-2026 PDF p. 6]] %%q: which might explain their inability to account for the influence of affordances%%). The results are equally consistent with models lacking other capacities, so the embodiment explanation is untested. A natural follow-up is whether a robot with sensorimotor experience would have better knowledge of affordances; embodied cognition theory should say yes ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=83|S83]]).

## Case study 2: Situation models

A **situation model** is a representation of an event (for example, as described in language). It tracks space, time, entity, motivation and causation: who did what to whom, when, where and why ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=84|S84]]). The example sentence is "Max signed a lease for an apartment near the Blue Line so he can take the trolley to work." ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=84|S84]])

```mermaid
flowchart TB
    S["Situation model: who did what to whom, when, where, and why?"] --> A["SPACE"]
    S --> B["TIME"]
    S --> C["ENTITY"]
    S --> D["MOTIVATION"]
    S --> E["CAUSATION"]
```

([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=84|S84]])

The open question is what mechanisms are needed to build and maintain a situation model, and whether LLMs can do it ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=85|S85]]).

### Kim & Schuster (2023): entity tracking

Kim & Schuster ask whether LLMs can track entities in a discourse. The task needs the state of different entities to be tracked as operations happen ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=87|S87]]).

> [!example] Worked example: the box task
> *Box 1 contains the book. Box 2 contains the apple. Box 4 contains the brain. Move the book into Box 2. Put the bell into Box 4. Move the bell and the brain into Box 5. Box 2 contains ____* ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=87|S87]])
>
> Track Box 2: it starts with the apple. After the book is moved into Box 2 it holds the apple and the book ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=91|S91]]). No further operation touches Box 2, so the answer is the apple and the book ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=92|S92]]).

Method: the models are GPT-3 (base), GPT-3 (SFT) and FLAN-T5. The LLM is prompted with the scenario, and the accuracy of the completion ("Box 2 contains ____") is scored. The manipulations are the number of operations on the target box and the prompting method (zero-shot, few-shot, etc.) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=93|S93]]).

> [!figure] Line charts: accuracy by number of operations, two panels
> The panels split trials by whether the final state differs from or equals the initial state, with lines for Flan-T5 Base, Flan-T5 XL, GPT-3 davinci, GPT-3.5 text-davinci-003 and a random baseline. In the left panel (state != initial state), only the GPT-3.5 line sits well above the random baseline and it declines as operations increase. The right panel (state = initial state) is not explained. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=94|S94]])

What we learned ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=96|S96]]):

- In entity tracking, most LLMs (circa 2023) fail except GPT-3.5.
- Even GPT-3.5 struggles as the situation grows more complex.
- Fine-tuning the LLM does improve performance.

Limitations: there is no human baseline (how would humans do with 6-7 operations?), and the task is somewhat artificial because this is not how situation models are studied in humans ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=96|S96]]). It is an ongoing research area, and human studies of situation models would be valuable benchmarks ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=97|S97]]).

> [!warning] Common confusion
> The method slide names the models "GPT-3 (base)" and "GPT-3 (SFT)," while the results slide says "GPT-3.5 with SFT." The labels are not reconciled ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=93|S93]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=94|S94]]).

## Case study 3: Negation

Negation is a frequent and important construction ("I liked the movie." versus "I did not like the movie."). Often, though not always, grammatical negation has a logical meaning: Not(A) is the logical opposite of A ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=98|S98]]).

Ettinger et al. (2020) ask whether BERT "gets" negation. They adapt materials from a human psycholinguistic study (Fischler et al., 1983) and measure BERT's top completions to a phrase such as "A robin is a ____" versus "A robin is not a ____" ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=99|S99]]).

BERT's top five completions ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=100|S100]]):

| Context | BERT-large predictions |
| --- | --- |
| A robin is a ___ | bird, robin, person, hunter, pigeon |
| A daisy is a ___ | daisy, rose, flower, berry, tree |
| A hammer is a ___ | hammer, tool, weapon, nail, device |
| A hammer is an ___ | object, instrument, axe, implement, explosive |
| A robin is not a ___ | robin, bird, penguin, man, fly |
| A daisy is not a ___ | daisy, rose, flower, lily, cherry |
| A hammer is not a ___ | hammer, weapon, tool, gun, rock |
| A hammer is not an ___ | object, instrument, axe, animal, artifact |

([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=100|S100]])

In general BERT does not treat "not" logically. The predictions look more like pattern matching to the subject (for example robin) ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=100|S100]]). Humans show a similar effect in online processing measures: "A robin is not a bird" produces a lower N400 than "A robin is not a rock," which produces a higher one. But in offline judgments humans do make correct inferences ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=101|S101]]).

The finding is that BERT does not really get negation: it behaves like humans in an online processing measure but not in an offline judgment. The tentative conclusion is that humans also show shallow processing in online measures but are capable of more reflective responses, and BERT may be more like the former ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=102|S102]]).

> [!warning] Common confusion
> BERT's failure on negation is not simply a case of LLMs being unlike humans. Humans show the same pattern in online measures (N400) and differ only in offline judgments ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=101|S101]]).

## Wrap-up: LLMs, grammar and meaning

Whether LLMs "understand" requires clear operationalizations (definitions) of understanding, empirical assessment of LLMs, and comparison to a human baseline. Across tasks the empirical evidence is mixed: LLMs are sensitive to certain semantic features, but perhaps less so than humans. The field needs consensus on what constitutes understanding (if it is an empirical question), and what is going on inside the model matters too ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=103|S103]]).

## Know for the exam

- [ ] State the nativist and empiricist views of where grammar comes from, and reproduce the poverty of the stimulus argument. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=7|S7]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=9|S9]])
- [ ] Name the three ways the input is claimed to be poor, and the three empiricist ideas. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=11|S11]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=14|S14]])
- [ ] Explain why LLMs can help adjudicate the debate, and name the three variables to keep in mind (architecture, data quality, data quantity). ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=16|S16]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=17|S17]])
- [ ] Describe the evaluation strategy: train on a corpus, build minimal pairs, compare surprisal, and say what a learned rule predicts. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=19|S19]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=24|S24]])
- [ ] Describe Linzen et al. (2016): the agreement task, agreement attractors, the supervised versus language-modeling results, and the human comparison. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=36|S36]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=37|S37]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=38|S38]])
- [ ] Describe Hu et al. (2020): what "syntactic generalization" means and the architecture ranking (transformers > LSTM > n-gram). ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=47|S47]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=51|S51]])
- [ ] Explain the Dentella et al. (2023) versus Hu et al. (2024) disagreement, including the "yes" bias and the switch to measuring surprisal. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=53|S53]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=55|S55]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=57|S57]])
- [ ] List the considerations that complicate the claim that LLMs refute Chomsky (architecture, data quantity, kind of training). ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=60|S60]])
- [ ] List the four example aspects of "understanding" and the three theories of meaning, and say which LLMs are based on. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=63|S63]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=67|S67]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=68|S68]])
- [ ] Define affordance, and describe the afforded, non-afforded and related conditions with the predictions for human ratings and LLM surprisal. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=72|S72]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=76|S76]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=79|S79]])
- [ ] Give the affordance findings: GPT-3 shows the effect, but less than humans. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=82|S82]])
- [ ] Define a situation model, and describe the box task, its results and its limitations. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=84|S84]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=96|S96]])
- [ ] Describe the negation study (Ettinger et al., 2020) and the online versus offline contrast with humans. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=101|S101]], [[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=102|S102]])
- [ ] State what answering "do LLMs understand?" requires, and why the evidence is mixed. ([[COGS 150 Lecture 05 Slides - What LLMs Understand.pdf#page=103|S103]])
