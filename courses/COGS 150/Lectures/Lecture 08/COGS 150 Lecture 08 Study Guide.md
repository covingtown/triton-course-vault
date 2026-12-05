# COGS 150 Lecture 08: Philosophical Issues in AI

## What this lecture is about

LLMs sound impressive, but whether they actually think, understand or are conscious belongs to philosophy of mind, a branch of philosophy that is part of cognitive science [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=4|S4]]. The first question is whether behavior alone can settle the matter (the Turing Test and four objections to it); the second is what evidence for consciousness could even look like. The rest covers how to assess LLM abilities well, through benchmarks, human tests and tests tailored to how LLMs are built [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=72|S72]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=115|S115]].

## The Turing Test

Alan Turing proposed the test in 1950 as a method for determining a machine's ability to exhibit intelligent behavior [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=6|S6]]. Three parties take part: "C" (the interrogator) carries on a dialogue with "A" (a computer) and "B" (a person), and C must determine which is the computer [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=6|S6]].

```mermaid
flowchart TD
    A["A (a computer)"] --> C["C (the interrogator)"]
    B["B (a person)"] --> C
    C --> Q["Which one is the computer?"]
```
[[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=6|S6]]

Turing set a concrete bar: the machine passes if an average interrogator has no more than a 70 per cent chance of making the right identification after five minutes of questioning [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=7|S7]]. In the summary form: can the interrogator answer with a >70% success rate within 5 minutes? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=6|S6]] Turing thought the original question, "Can machines think?", too meaningless to deserve discussion, and expected that by the end of the century people would speak of machines thinking without expecting to be contradicted [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=7|S7]].

> [!warning] Common confusion
> Turing's bar is that an average interrogator has no more than a 70 per cent chance of the right identification after five minutes [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=7|S7]]. Do not mix it up with the ">30%" figure in the wrap-up, which is stated separately [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=41|S41]].

### Turing's own list of objections

Turing considered nine objections to the idea that machines could think, and you should be ready to say which you find most and least convincing [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8|S8]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=9|S9]].

| Objection | Content |
| --- | --- |
| Theological | God only allowed humans to think [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| "Heads in the sand" | Thinking machines is too stressful [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| Math | No logical system can be perfectly consistent and complete [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| Consciousness | Thinking requires conscious experience [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| Abilities | A machine will never do "X" (humor, kindness, etc.) [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| Creativity | A machine will never produce anything original [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| Continuity | The nervous system has continuity a machine doesn't have [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| Informality of behavior | Humans can't be described by "rules" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |
| ESP | Telepathy could affect internal validity of the test [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=8\|S8]] |

### Turing on learning machines

Turing also considered learning. Instead of starting with an "adult" human mind, start with a child: equip the machine with sensory apparatus, use rewards and punishments, let changes be induced rather than programmed directly, and introduce a random element into learning [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=10|S10]]. Modern counterparts to ask about: multimodal models, RLHF, implicit feature learning and stochastic gradient descent [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=11|S11]]. The pairings are posed as questions, not answered.

### Have LLMs passed it?

Jones and Bergen ran randomized, controlled, preregistered three-party Turing tests: participants chatted for 5 minutes with another human participant and one AI system at the same time, then judged which partner was the human [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=674,0,692,11|Jones-2026-8 PDF p. 1]] %%q: Participants had 5 min conversations simultaneously with another human participant%%. A system's win rate is the proportion of the time the interrogator selected the AI as the human [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=3&selection=669,0,697,5|Jones-2026-8 PDF p. 3]] %%q: We define a system's win rate as the proportion of the time that an interrogator selected the AI model%%.

When prompted to adopt a humanlike persona, GPT-4.5 was judged to be the human 73% of the time, significantly more often than interrogators selected the real human; LLaMa-3.1 with the same prompt was judged human 56% of the time [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=736,0,756,4|Jones-2026-8 PDF p. 1]] %%q: GPT-4.5 was judged to be the human 73% of the time%%. Without the persona prompt the same models did significantly worse (38% and 36%), and ELIZA and GPT-4o, the baselines, scored 23% and 21% [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=834,0,858,4|Jones-2026-8 PDF p. 1]] %%q: Without these prompts, however, the same models performed significantly worse (38% and 36%)%%. In sum, both LLaMA and GPT-4.5 reached at least 50% success, which far surpasses Turing's criterion; GPT-4.5 also exceeds human performance [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=12|S12]].

> [!figure] Bar chart with dot plot: win rates for each AI witness
> Horizontal bars give each AI witness's win rate (0% to 100%) with a dashed line at 50%, separately for undergraduates and for Prolific participants. Witnesses are ELIZA, GPT-4o-NO-PERSONA, GPT-4.5-NO-PERSONA, LLAMA-NO-PERSONA, LLAMA-PERSONA and GPT-4.5-PERSONA. The two PERSONA bars are the longest, and GPT-4.5-PERSONA is the longest in both groups. A second panel plots interrogators' confidence in each verdict. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=12|S12]]

Two points about how to read this. The persona prompt matters: the passing results came from models prompted to act humanlike, not from the bare models [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=444,5,470,2|Jones-2026-8 PDF p. 1]] %%q: when suitably prompted—three current AI systems achieve a pass rate of at least 50%%%. And the interrogators' reasoning focused more on stylistic and socio-emotional aspects of human behavior than on more traditional notions of intelligence [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=958,0,978,8|Jones-2026-8 PDF p. 1]] %%q: Interrogators' reasoning focused more on stylistic and socio-emotional aspects of human behavior%%. That raises the question the paper itself flags: how effective the test is as a measure of intelligence [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=550,0,574,7|Jones-2026-8 PDF p. 1]] %%q: while also raising questions about how effective the test is as a measure%%.

## Is behavior all there is?

A common objection to the Turing Test is that apparently intelligent behavior does not entail thinking [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=14|S14]]. Four arguments make the case [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=15|S15]].

### The Chinese Room

John Searle devised the thought experiment to show that "understanding" may depend on more than mere symbol manipulation [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=16|S16]]. Three replies are named [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=17|S17]]:

- the "systems reply": the room understands
- the "robot reply": give it a body
- the "connectionist reply": give it a brain

> [!figure] Cartoon: a person inside a box handling symbols between two people outside
> A person stands inside a closed room with a large book and a bin of symbols, passing messages out through slots to people on either side. It illustrates the structure of the thought experiment. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=16|S16]]

You should be able to explain the basic structure of the thought experiment yourself [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=16|S16]]. Not explained in words beyond the cartoon.

### "Blockheads"

Ned Block's 1981 paper criticizes a purely behavioral view of cognition and understanding [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=19|S19]]. Identical input/output behavior does not mean identical mechanisms mediating that input/output [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=19|S19]]. The "neo-Turing Test" view supposes that intelligence is producing sensible responses. But a simple system built by a "very lage and clever team…with a very large grant" could use a list of pre-programmed responses that appear sensible, answering questions by looking them up in a look-up table. That is a "Blockhead" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=19|S19]]. The conclusion is that intelligence depends on the mechanisms by which a system generates a response, not just on the response itself, a position called Psychologism [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=19|S19]].

Is GPT-4.5 a Blockhead? Both sides are laid out [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=20|S20]]:

| Against | For |
| --- | --- |
| GPT-4.5 is not pre-programmed: it learns from data [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=20\|S20]] | GPT-4.5 may simply "memorize" much of its training data [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=20\|S20]] |
| Responses are not fixed, and it can generate novel outputs [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=20\|S20]] | Data contamination can make an LLM appear more impressive than it is [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=20\|S20]] |

### The symbol grounding problem

Imagine learning a second language when all you have is a dictionary in that language [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=22|S22]]. The example is Spanish: to understand "gato" you must know the meaning of the words that define it, and one of them, "felino", has its own definition that points back to "gato" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=23|S23]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=24|S24]]. The exercise becomes circular: definitions point to other definitions, which point back to the original definitions [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=26|S26]].

This is essentially the situation LLMs are in [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=27|S27]]. They learn by tracking distributional patterns in text corpora and, with lots of training, produce sensible-sounding text. But their "symbols" (or "vectors") are not grounded in the real world; they just refer to each other [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=28|S28]]. Questions left open for discussion [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=28|S28]]:

- Is there any sense in which LLMs trained on text alone "understand"?
- Would sensorimotor data, as Turing proposed, constitute understanding? If not, what kind of grounding is necessary?
- Is grounding in language a kind of indirect grounding?

### The octopus test

Bender and Koller's thought experiment runs as a story [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=30|S30]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=31|S31]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=32|S32]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=33|S33]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=35|S35]].

```mermaid
flowchart TD
    S1["A and B are stranded on two islands and pass messages in English by telegraph"]
    S2["An octopus intercepts their messages"]
    S3["Over time it gets good at predicting how B will respond to A, and vice versa, without knowing what each word refers to"]
    S4["It severs the cable and inserts itself into the conversation"]
    S5["A describes a new coconut catapult and wants B to test the design"]
    S6["Will the octopus fool A into thinking it understands?"]
    S1 --> S2 --> S3 --> S4 --> S5 --> S6
```
[[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=30|S30]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=31|S31]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=32|S32]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=33|S33]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=35|S35]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=36|S36]]

The octopus has no idea what a coconut is, but it does know which words co-occur with it [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=36|S36]]. That is the situation of a model trained on text alone: good at the form of the conversation, with no access to what the words refer to. How does this compare with the Chinese Room? Do you find it convincing? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=37|S37]]

## The duck test and the intentional stance

Skeptics emphasize that there is more to thought, understanding and intelligence than behavior. Others follow a "duck test" heuristic: if it walks and quacks like a duck, it's probably a duck [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=38|S38]].

Daniel Dennett's intentional stance gives that view a method. To predict an object's behavior, treat it as a rational agent, work out the beliefs it ought to have given its place in the world and its purpose, then the desires it ought to have, and predict that it will act to further its goals in light of its beliefs [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=39|S39]]. The upshot: if a thing's behavior is best explained by attributing consciousness, intentionality and so on to it, then to all intents and purposes it has those properties [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=39|S39]].

The Blockhead-style objection to this: take a conscious Bob and a robot copy, Rob. Both are best explained by attributing mental capacities, yet surely only Bob truly has them [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=40|S40]]. Dennett's rejoinder is to deny the premise. The robot is metaphysically impossible, because if something acts in all ways conscious it necessarily is: consciousness is defined in terms of behavioral capacity, not ineffable qualia [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=40|S40]].

The two camps [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=41|S41]]:

| Camp | Understanding is… |
| --- | --- |
| "Duck testers" | behavior consistent with understanding [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=41\|S41]] |
| "Axiomatic rejecters" | architecture or mechanism consistent with understanding [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=41\|S41]] |

There is no right answer to where you stand [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=41|S41]].

## Are LLMs conscious?

In 2022 a Google engineer, Blake Lemoine, claimed Google's LLM was sentient. Google's team replied that there was no evidence LaMDA was sentient and lots of evidence against it [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=46|S46]]. What would that evidence look like, how would we know, and why would it matter? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=47|S47]]

### The hard problem

The "hard problem" of consciousness is the question of why humans and other beings have subjective experience, or qualia [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=48|S48]]. You can imagine a perfectly capable cognitive system that walks, talks and perceives but is not conscious. So why and how would such a system (humans, for example) be conscious, and why does matter give rise to qualia? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=48|S48]] This ties to "What is it like to be a bat?" so what could a benchmark for consciousness be, and how do we know animals are conscious, let alone an LLM? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=49|S49]].

### Why it matters

Consciousness could matter for aspects of cognition such as reasoning, self-reflection and decision-making, and it matters morally [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=50|S50]]. If LLMs are moral patients, how we treat them matters. If they are moral agents, they are responsible for their own decisions, legally and ethically [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=50|S50]]. The answers can also inform whether we should create conscious AI [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=50|S50]].

### Evidence for consciousness (Chalmers, 2023)

Chalmers considers three kinds of evidence [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=51|S51]], each with a limitation:

| Evidence | Question | Problem |
| --- | --- | --- |
| Self-report | Does the LLM report that it is conscious? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=51\|S51]] | It is not hard to get a chatbot to say "I am sentient", or to say the reverse [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=52\|S52]] |
| "Seems conscious" | Does the LLM seem sentient to people? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=51\|S51]] | People probably overestimate (ELIZA) and underestimate (many animals) consciousness [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=53\|S53]] |
| Ability | Is the LLM generally intelligent? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=51\|S51]] | How to measure it and avoid moving the goalposts; it also still doesn't solve the hard problem [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=54\|S54]] |

### Reasons to doubt it

For those reluctant to accept the possibility, there are several lines of argument [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=55|S55]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=57|S57]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=63|S63]]:

| Argument | Claim |
| --- | --- |
| Biology | LLMs lack carbon-based biology [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=55\|S55]] |
| Embodiment | LLMs are disembodied [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=55\|S55]] |
| Self-model | LLMs lack self-models [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=55\|S55]] |
| Recurrence | Transformers are feed-forward [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=57\|S57]] |
| Global workspace | LLMs don't seem to have one [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=57\|S57]] |
| Unified agency | LLMs are multitude? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=63\|S63]] |

Recurrence and global workspace are both based on dominant theories of consciousness [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=58|S58]]. Each gets a response:

- **Recurrence.** Integrated information theory (IIT) emphasizes recurrence: feedback loops matter for integrating information, so a purely feedforward model like a transformer would not be conscious. Many people disagree with IIT, since it implies that a large enough connection of logic gates would be conscious. If it is right, a recurrent model might be a better candidate [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=60|S60]].
- **Global workspace.** Global workspace theory (GWT) says consciousness involves a limited-capacity central clearing-house, and whatever makes it into it is part of consciousness. LLMs arguably lack one, but future ones might have it: a multimodal LLM's interface between modalities might be its seat [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=62|S62]].
- **Unified agency.** LLMs can take on many personas, as prompt engineering shows, while consciousness arguably requires a unifying experience, a core "us" that persists as we change from day to day. Counterargument one: is that necessary? People with dissociative identity disorder seem to have multiple "selves" yet are conscious. Counterargument two: maybe we could build it, since LLMs can simulate agents [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=65|S65]].

Chalmers notes counterexamples to most of these arguments, such as multimodal LLMs and "LLM agents", and they may be more convincing taken as a whole, much like "what is language" debates. The major challenge is that there is no clear scientific understanding of consciousness, or even consensus on what it means to study it [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=67|S67]].

## Assessing LLM claims: validity

Any claim can be evaluated along four validities [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=70|S70]]:

| Validity | Question |
| --- | --- |
| Construct | Am I measuring this variable correctly? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=70\|S70]] |
| External | Do these results generalize? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=70\|S70]] |
| Statistical | Are the statistical conclusions accurate? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=70\|S70]] |
| Internal | Is the study free of confounds? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=70\|S70]] |

For LLMs the focus is construct validity and external validity [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=71|S71]], and the guiding question is what the appropriate way to assess LLM capacities is [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=72|S72]].

> [!definition] Construct validity
> How well a variable is operationalized. Some conceptual variables are easy to define and measure, like income. Others are much harder: happiness, productivity, empathy, intelligence, consciousness [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=73|S73]].

The worked example is the claim "4 in 10 people text while driving" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=75|S75]].

> [!example] Worked example: operationalizing "texting while driving"
> Three distinct operationalizations [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=75|S75]], each with a weakness:
> 1. Ask in a survey, "Do you ever text while driving?" People may not admit to texting while driving [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=77|S77]].
> 2. Use cameras to count how many people are on their phones. The result depends on where the cameras are placed (see also external validity) [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=78|S78]].
> 3. Use cell phone data to count how often the phone is used on the road. It may overestimate, since people text as passengers, etc. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=79|S79]]

The same applies to claims about LLMs. Whether they can or cannot learn grammar, understand language, reason, be intelligent or be conscious are all claims that must be operationalized [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=80|S80]].

## Benchmarks

> [!definition] Benchmark
> A combination of datasets and some metric of performance, conceptualized as representing at least one task or ability [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=81|S81]].

GLUE (Generalized Language Understanding Evaluation) is the example: the ability "language understanding" is measured by the benchmark GLUE, which consists of several tasks, each scored with a metric. Models got too good at GLUE, so researchers created SuperGLUE [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=81|S81]].

```mermaid
flowchart LR
    AB["Ability: Language understanding"] --> BM["Benchmark: GLUE"]
    BM --> TK["Tasks"]
    TK --> MT["Metric"]
```
[[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=81|S81]]

A broader ability can split into narrower ones. Social reasoning has Pragmatic reasoning and Theory of Mind under it, and pragmatic reasoning is measured by indirect request comprehension, metaphor comprehension and humor comprehension tasks [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=83|S83]].

```mermaid
flowchart LR
    SR["Social reasoning"] --> PR["Ability #1: Pragmatic reasoning"]
    SR --> TM["Ability #2: Theory of Mind"]
    PR --> T1["Indirect request comprehension"]
    PR --> T2["Metaphor comprehension"]
    PR --> T3["Humor comprehension"]
```
[[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=83|S83]]

In general most abilities cannot be measured directly, so a benchmark operationalizes an ability through various tasks [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=85|S85]]. That makes it fair to ask what problems come with relying on a benchmark [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=85|S85]].

### The critique: the "Everything in the world" test

Raji et al. (2022) focus on benchmarks of general capacities and ask whether any compilation of tasks can encompass the complexity of the real world [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=86|S86]]. They are skeptical that a collection of tasks can ever index a general ability like "Vision" or "Language Understanding" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=87|S87]]. Their critiques fall under three headings [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=88|S88]]:

| Critique | Point |
| --- | --- |
| Limited task design | Tasks are somewhat arbitrary [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=89\|S89]], and tasks conflate abilities [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=90\|S90]] |
| Out-of-context data | Data has limited scope [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=91\|S91]] |
| Inappropriate use | Results in "SOTA" chasing and redirects the attention of the field [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=92\|S92]] |

The arbitrariness point is illustrated with GLUE: its tasks neither systematically map out a range of linguistic skills (lacking in particular any exploration of pragmatics or the proper handling of negation) nor present a truly varied range of ways to deploy linguistic knowledge [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=89|S89]].

### Alternatives

Raji et al. mention four alternatives to current benchmarking practices [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=94|S94]]:

| Alternative | What it involves |
| --- | --- |
| Audits and adversarial testing | Design tests to probe "failure modes" ("red-teaming"); audit models for bias, etc. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=95\|S95]] |
| More detailed analysis of output | For example, analyze the pattern of errors in a system [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=96\|S96]] |
| Data/model ablation | "Knock out" parts of the model or training data to determine the effect on performance [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=97\|S97]] |
| Analysis of model properties | Energy usage, memory requirements, stability to small perturbations [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=98\|S98]] |

Another approach adapts human tests to study LLMs [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=99|S99]].

## Using human tests to study LLMs

Cognitive scientists have spent decades honing tasks to study human cognition, and some have already been repurposed for other organisms such as non-human primates. Maybe they can be used for LLMs too [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=100|S100]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=101|S101]].

| Advantages | Disadvantages |
| --- | --- |
| Human tests are already vetted to measure the construct in humans [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=103\|S103]] | LLMs could have seen the test during training [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=103\|S103]] |
| Human tests were specifically developed to assess mechanism, not "accuracy" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=103\|S103]] | Human tests were developed for humans and may not measure the same construct in LLMs [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=103\|S103]] |

> [!definition] Data contamination
> Part or all of the data a model is tested on was observed during training [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=106|S106]].

If an LLM is trained on a specific version of the False Belief Task, high performance on that task at test time is unimpressive. LLMs are very large and can memorize text from their training data [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=106|S106]]. Solutions: construct new stimuli, check the training data, and use tests for contamination [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=106|S106]].

### More than one way to peel an orange

Even if humans and LLMs show the same behavior on a task, they may solve it by different mechanisms. This is the differential construct validity argument [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=108|S108]]. For example, humans might solve the False Belief Task using Theory of Mind while LLMs use a heuristic or shortcut that hasn't been identified yet [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=108|S108]]. Two ways to deal with it: manipulate stimuli to test for possible shortcuts, in humans too, and try to interpret what the LLM does "under the hood" [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=109|S109]].

> [!figure] Diagram and plot: a cognitive benchmark built from human experiments (CogBench)
> Left: seven psychology experiments are translated into text instructions for LLMs, with a probabilistic reasoning question about drawing a red ball from an urn as the sample. Right: a regression-coefficient plot of model properties; the highlighted row, number of parameters, is marked significant, and the other properties (use of RLHF, open source, dataset size, context length, conversational, code) sit near zero. The point is that such benchmarks can explore the effect of different model properties on psychometric performance. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=110|S110]]

### Embers of auto-regression

McCoy et al. (2023) suggest developing tests tailored to what LLMs are designed to do [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=111|S111]]. Because LLMs are predictive models, their performance should be sensitive to task frequency and input frequency [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=111|S111]]. They find LLMs perform better on more common versions of a task [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=112|S112]], and that this holds across a wide array of tasks [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=113|S113]]. They perform better for more frequent tasks and more frequent inputs. This is probably true of humans too. The point is to test systems in ways that account for what they were trained to do [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=114|S114]].

> [!figure] Bar chart: decoding accuracy on rare and common shift ciphers, GPT-3.5 and GPT-4
> Two panels (GPT-3.5, GPT-4) compare decoding accuracy for rot-2 and rot-13. Rot-13 is higher in both, and the note beside the chart says rot-13 is about 60 times more common than rot-2 in Internet text. A cipher example shows GPT-4 correct on a shift of 13 and wrong on a shift of 12. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=112|S112]]

> [!figure] Grouped bar charts: rare vs. common versions across seven tasks
> Accuracy for rare and common versions of seven tasks (shift cipher encoding and decoding, Pig Latin encoding and decoding, acronyms, linear function, sorting), for GPT-3.5 and GPT-4. The common version is higher in every panel shown. [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=113|S113]]

## Know for the exam

- [ ] Describe the Turing Test setup (interrogator, computer, person) and Turing's criterion: no more than a 70% chance of a right identification after 5 minutes [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=6|S6]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=7|S7]].
- [ ] State the main result of the three-party Turing test: persona-prompted GPT-4.5 judged human 73% of the time, LLaMa-3.1 56%, and the unprompted models and baselines lower [[Jones & Bergen (2026) Three-Party Turing Test.pdf#page=1&selection=736,0,756,4|Jones-2026-8 PDF p. 1]] %%q: GPT-4.5 was judged to be the human 73% of the time%%.
- [ ] Explain the objection that behavior does not entail thinking, using the Chinese Room, Blockheads, symbol grounding and the octopus test [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=14|S14]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=15|S15]].
- [ ] Contrast "duck testers" with "axiomatic rejecters", and explain the intentional stance [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=39|S39]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=41|S41]].
- [ ] Define the hard problem of consciousness and explain why consciousness matters morally [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=48|S48]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=50|S50]].
- [ ] Give Chalmers's three kinds of evidence and the reasons to doubt that LLMs are conscious, with a response to each of recurrence, global workspace and unified agency [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=51|S51]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=60|S60]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=62|S62]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=65|S65]].
- [ ] Name the four validities and define construct validity with an operationalization example [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=70|S70]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=73|S73]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=75|S75]].
- [ ] Define a benchmark and state three critiques and the alternatives from Raji et al. (2022) [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=81|S81]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=88|S88]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=94|S94]].
- [ ] Weigh the pros and cons of human tests, define data contamination and the differential construct validity argument [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=103|S103]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=106|S106]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=108|S108]].
- [ ] Explain the "embers of auto-regression" prediction and what McCoy et al. found [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=111|S111]] [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=114|S114]].
- [ ] Apply the take-home question to any claim about LLMs: did the researchers measure what they say they measured? [[COGS 150 Lecture 08 Slides - Philosophical Issues in AI.pdf#page=115|S115]]
