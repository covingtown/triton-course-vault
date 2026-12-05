# COGS 101B Lecture 04: Observational Learning, Statistical Learning, and Pattern Recognition

## What this lecture is about

Behaviorism treated learning as stimulus-response links built automatically from the frequency and outcome of events, and ignored the mind ([[COGS 101B Lecture 04 Slides.pdf#page=4|S2.4]]). That account falls short: people learn without performing, act on expectations, learn rules, and learn by watching others ([[COGS 101B Lecture 04 Slides.pdf#page=5|S2.5]]). It then turns to how we recognize patterns, from template theory through geons and face modules to feature nets ([[COGS 101B Lecture 04 Slides.pdf#page=21|S2.21]]), which are applied to reading words ([[COGS 101B Lecture 04 Slides.pdf#page=44|S2.44]]). It ends with statistical learning, the idea that infants must break speech into word-like units ([[COGS 101B Lecture 04 Slides.pdf#page=48|S2.48]]), and tracking which syllables follow which is one way to find the boundaries ([[COGS 101B Lecture 04 Slides.pdf#page=53|S2.53]]).

## Warm-up: classical conditioning in Little Albert

Watson and Raynor sounded a gong, which Albert was naturally afraid of, at the exact same time they showed him a fluffy bunny. Albert came to fear the bunny alone ([[COGS 101B Lecture 04 Slides.pdf#page=2|S2.2]]). Map the example onto the vocabulary:

- The gong is the unconditioned stimulus (US); the bunny becomes the conditioned stimulus (CS) ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=1|S1.1]]).
- Presenting both at the same moment is a simultaneous temporal arrangement ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=1|S1.1]]).
- Fear of a rat and a fur coat is stimulus generalization ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=1|S1.1]]).

## From behaviorism to the cognitive view

The two camps disagree on what learning is. Behaviorism, from 1913 to the 1950s, held that mental events are hidden and unscientific, so only observable S-R relationships count. The cognitive revolution, from the 1950s on, held that explaining complex behavior requires studying the mind ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=1|S1.1]]).

| Strict behaviorist perspective | Cognitive perspective |
| --- | --- |
| Only stimulus-response relationships can be discussed, not the mind ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) | To understand behavior, it is essential to talk about the mind ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) |
| Learning consists entirely of S-R relationships, formed automatically ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) | People are more complicated ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) |
| Causal learning is simple associative learning: storing the frequency of events and their outcomes ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) | Reinforcement is information about relations between actions and consequences, but it does not compel behavior ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) |
| (no counterpart) | Theories and expectations dominate observations and shape how we infer causation ([[COGS 101B Lecture 04 Slides.pdf#page=4\|S2.4]]) |

A timeline anchors the shift ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=1|S1.1]]):

| Period / Paradigm | Core assumption | Key milestones and figures |
| --- | --- | --- |
| Early Mind Studies (Late 1800s) | Mental events can and should be studied scientifically. | 1879: Wundt (1st Psychology Lab); 1885: Ebbinghaus (Forgetting Curve); 1890: James (Principles of Psychology) |
| Behaviorism (1913 – 1950s) | Mental events are hidden and unscientific. Focus strictly on observable Stimulus-Response (S-R) relationships. Learning occurs automatically via frequency & outcome association. | 1913: Watson (Behaviorist Manifesto); 1936: Skinner (Operant Conditioning); 1957: Skinner (Verbal Behavior) |
| Cognitive Revolution (1950s – Present) | To explain complex behavior, studying the mind is essential. Reinforcement acts as information (not direct compulsion). Expectations, rules, and internal models dominate observations. | 1948: Tolman (Cognitive Maps); 1953: Cherry (Dichotic Listening/Attention); 1956: Dartmouth & MIT Conferences; 1957/1959: Chomsky's Critique of Skinner; 1967: Neisser (1st Cognitive Psychology book); 1979: 1st CogSci Society Meeting (UCSD) |

## Four observations behaviorism cannot explain

### 1. Learning is not the same as performance

Not everything learned shows up in behavior right away. Learning is usually inferred from performance, but you cannot infer the absence of learning from the absence of performance ([[COGS 101B Lecture 04 Slides.pdf#page=6|S2.6]]). The notes give the example "I actually know more commands than I respond to": knowledge can sit unexpressed until motivation or demand brings it out ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=2|S1.2]]).

### 2. Expectations drive choice

In the training task, participants chose between two cards and picked a card and its correct reward value. The task was secretly set up so that they never guessed correctly on some high-reward trials. At test, high-value cards that had never been rewarded were chosen over lower-value cards that had been rewarded ([[COGS 101B Lecture 04 Slides.pdf#page=7|S2.7]]).

> [!definition]
> **Expectancy hypothesis** (Estes, 1969): the tendency for behavior to occur in a given situation is a function of the individual's expectations, not necessarily which behaviors have been reinforced in the past. ([[COGS 101B Lecture 04 Slides.pdf#page=7|S2.7]])

> [!figure] Diagram: the four cards in the expectancy task
> Two blue cards are labeled 7 or 9, and 7, beside the tag "Actually rewarded less". Two red cards are labeled 4 or 6, and 4, beside the tag "Actually rewarded more". The point: the cards that were actually rewarded less carried the higher values, and people still chose them at test. ([[COGS 101B Lecture 04 Slides.pdf#page=7|S2.7]])

### 3. People learn rules, not just associations

Participants learned the more complex rule but often failed to learn the simple rule (Levine, 1971). People learn the rules tied to the hypotheses they evaluate, not just associations ([[COGS 101B Lecture 04 Slides.pdf#page=9|S2.9]]). Passively accumulating associative strength would favor the simple rule; testing hypotheses does not ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=2|S1.2]]).

> [!figure] Stimulus grid: complex rules vs. simple rules
> The stimulus grid has a "Complex Rules" block with Yes and No columns showing a large triangle, a small triangle, a small circle and a large circle, and a "Simple Rules" block with Yes (a red circle) and No (a white circle). It shows the kind of items sorted under a complex rule and under a simple rule. ([[COGS 101B Lecture 04 Slides.pdf#page=9|S2.9]])

### 4. Observational learning

> [!definition]
> **Observational learning**: learning by observing events and their consequences. ([[COGS 101B Lecture 04 Slides.pdf#page=11|S2.11]])

In Herbert & Harsh (1944), a model cat did 30 learning trials. Observer cats then solved the puzzle faster, and their speed increased with how many trials they watched ([[COGS 101B Lecture 04 Slides.pdf#page=11|S2.11]]). Imitation is a major source of learning in children too ([[COGS 101B Lecture 04 Slides.pdf#page=11|S2.11]]).

## Social learning theory

Behaviorists explained observational learning away as "vicarious reinforcement" and "vicarious punishment." Bandura's Social Cognitive Theory instead says people learn from each other through observation, imitation and modeling, and it is "cognitive" because it brings in attention, memory, mental representation, and motivation ([[COGS 101B Lecture 04 Slides.pdf#page=12|S2.12]]).

**Bobo doll experiments (Bandura, 1961).** 72 children were split into 24 who saw an aggressive role model, 24 who saw a non-aggressive role model, and a 24-child control group with no model ([[COGS 101B Lecture 04 Slides.pdf#page=13|S2.13]]). The procedure: watch the model, a "mild aggression arousal," then observation with the Bobo doll ([[COGS 101B Lecture 04 Slides.pdf#page=13|S2.13]]). Children who observed the aggressive model showed aggressive behavior toward the doll ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=2|S1.2]]).

```mermaid
flowchart TD
    A["72 children"] --> B["24 Aggressive role model"]
    A --> C["24 Non-aggressive role model"]
    A --> D["24 Control group, no model"]
```
([[COGS 101B Lecture 04 Slides.pdf#page=13|S2.13]])

> [!warning] Common confusion
> Imitation of a model is not evidence that violent play causes real violence. There are no causal studies to date finding that video games lead to real aggression ([[COGS 101B Lecture 04 Slides.pdf#page=14|S2.14]]).

### Over-imitation and generalized imitation

> [!definition]
> **Over-imitation**: children have a tendency to imitate irrelevant actions. It appears to be uniquely human and increases with age (for example 12 months to 5 years). ([[COGS 101B Lecture 04 Slides.pdf#page=15|S2.15]])

Why would children copy actions that do nothing? This is posed as a discussion question ([[COGS 101B Lecture 04 Slides.pdf#page=16|S2.16]]). The answer in the notes: over-imitation allows rapid acquisition of "opaque cultural behaviors," customs or tools whose cause-and-effect link is not obvious ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=2|S1.2]]). This ties to Flynn & Smith (2012) ([[COGS 101B Lecture 04 Slides.pdf#page=18|S2.18]]).

> [!figure] Photos: a bottle puzzle with an adult demonstrator
> A glass bottle with a small object inside sits beside a flexible tube-like tool. The adult model holds the tool near the bottle in two panels, (a) and (b). It illustrates the kind of task used to show children copying actions. ([[COGS 101B Lecture 04 Slides.pdf#page=15|S2.15]])

> [!definition]
> **Generalized imitation**: imitation itself is rewarded (Baer & Sherman, 1964). Children praised for imitating some of a puppet's behaviors went on to imitate behaviors that were never directly rewarded. ([[COGS 101B Lecture 04 Slides.pdf#page=17|S2.17]])

## Pattern recognition: how do we identify objects?

Proposed explanations fall in two groups ([[COGS 101B Lecture 04 Slides.pdf#page=21|S2.21]]):

- More abstract: top-down processing, unconscious inference, and Bayesian inference.
- More specific models: template theory, recognition by components, modules, and feature nets.

### Template theory

> [!definition]
> **Template theory**: we have templates for every object. Like a lock and key, if an A falls on the filled detectors (and not the empty ones), we perceive an A. ([[COGS 101B Lecture 04 Slides.pdf#page=24|S2.24]])

The problem is scale: we would need so many templates that we would "run out of brain before we ran out of letters" ([[COGS 101B Lecture 04 Slides.pdf#page=24|S2.24]]). The proposed patch is to store a few angles and mentally rotate an object until it matches (Hayward & Williams, 2000) ([[COGS 101B Lecture 04 Slides.pdf#page=25|S2.25]]).

> [!figure] Photos: why one template per object does not scale
> A red letter A has a grid of filled and empty cells placed beside it, linked by dashed lines. Beside it is a scatter of As in many fonts, sizes and styles, and four views of a dinosaur from different angles. Together they show how many variants a single object produces. ([[COGS 101B Lecture 04 Slides.pdf#page=24|S2.24]])

### Recognition by components (RBC)

> [!definition]
> **Recognition by components** (Biederman, 1987): objects are recognized by identifying their component parts, called **geons**. All objects can be constructed from about 40 geons, which are view-point invariant. ([[COGS 101B Lecture 04 Slides.pdf#page=27|S2.27]])

The choice of shapes only seems arbitrary. It rests on "non-accidental" properties, meaning the shapes can be recognized most easily from most perspectives ([[COGS 101B Lecture 04 Slides.pdf#page=28|S2.28]]). This is how geons answer template theory's problem: a small stock of viewpoint-invariant parts replaces an unbounded stock of per-angle templates ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]).

> [!figure] Drawings: geons and the objects built from them
> Panel A shows five numbered geons (a brick-like wedge, a box, a cylinder, a cone-like shape, a curved tube). Panel B shows everyday objects, each labeled with the numbers of the geons it is built from. ([[COGS 101B Lecture 04 Slides.pdf#page=27|S2.27]])

### Viewpoint dependence

- **Viewpoint dependent**: how fast you recognize an object does depend on the angle you view it from.
- **Viewpoint independent**: how fast you recognize an object does not depend on the viewing angle. ([[COGS 101B Lecture 04 Slides.pdf#page=29|S2.29]])

Template theory and mental rotation predict viewpoint dependence. Recognition by components predicts viewpoint independence ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=4|S1.4]]). Asked which theory predicts viewpoint dependence, the answer is B, template theory, not recognition by components ([[COGS 101B Lecture 04 Slides.pdf#page=29|S2.29]], [[COGS 101B Lecture 04 OneNote Notes.pdf#page=4|S1.4]]).

### Modules: face perception

The modularity of mind holds that the brain is built from neural structures (modules) with distinct functions. Jerry Fodor argued in his 1983 book that modules are specialized and may operate only on certain kinds of input ([[COGS 101B Lecture 04 Slides.pdf#page=33|S2.33]]). Faces fit this picture in two ways:

- They seem to be processed mostly by one specialized part of the brain, and that specialization can selectively break, a condition called **prosopagnosia** ([[COGS 101B Lecture 04 Slides.pdf#page=34|S2.34]]). The notes name the region as the fusiform face area (FFA) ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=3|S1.3]]).
- Face recognition depends strongly on orientation ([[COGS 101B Lecture 04 Slides.pdf#page=35|S2.35]]). This is the face inversion effect: much more orientation-dependent than object recognition ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=3|S1.3]]).

> [!figure] Photos: upside-down and upright faces
> Each of several faces is shown both inverted and upright to demonstrate how strongly face perception depends on orientation. ([[COGS 101B Lecture 04 Slides.pdf#page=35|S2.35]])

> [!figure] Brain diagram and imaging panels: the face-processing region
> A labeled side view of the brain marks areas for evaluation of attractiveness, awareness of gaze direction, initial processing, emotional reactions and basic face processing (FFA). Scans with signal-change traces compare faces vs. objects and intact vs. scrambled faces. ([[COGS 101B Lecture 04 Slides.pdf#page=34|S2.34]])

### Feature nets and the word-superiority effect

A discussion question asks: shown the word ANIMAL, are letters identified first, the word first, or both at once, and how would you test it? ([[COGS 101B Lecture 04 Slides.pdf#page=37|S2.37]])

> [!definition]
> **Word-superiority effect**: letters within a word are processed more rapidly than single letters. ([[COGS 101B Lecture 04 Slides.pdf#page=38|S2.38]])

The test compares a target letter K shown inside FORK, alone as K, and inside RFOK ([[COGS 101B Lecture 04 Slides.pdf#page=38|S2.38]]).

> [!figure] Bar chart: percent correct for single letters vs. entire words
> Two bars compare "Single letters" and "Entire words" on percent correct, with the entire-words bar higher. No bar values are printed. ([[COGS 101B Lecture 04 Slides.pdf#page=38|S2.38]])

Non-words also produce the effect if they follow standard spelling patterns (KLANE) but not if they break them (JBKRT). **Well-formedness** is how probable a letter string is in English (for example "FI" vs. "HX") ([[COGS 101B Lecture 04 Slides.pdf#page=39|S2.39]]). Printed results for the same kind of task:

| Condition | Say |
| --- | --- |
| Letter only | 60% |
| Letter in Nonword (KLANE) | 65% |
| Letter in Word (PLANE) | 80% |

([[COGS 101B Lecture 04 Slides.pdf#page=39|S2.39]])

Frequent words and primed words are also recognized more easily ("CAKE" is a high-frequency word, "LADEL" a low-frequency one) ([[COGS 101B Lecture 04 Slides.pdf#page=40|S2.40]]).

> [!figure] Bar chart: percent recognition by frequency and priming
> Four bars show percent recognition for high-frequency words ("CAKE") and low-frequency words ("LADEL"), each unprimed and primed. Primed bars are higher than unprimed ones, and the largest gap is for low-frequency words. No values are printed. ([[COGS 101B Lecture 04 Slides.pdf#page=40|S2.40]])

**Feature nets** explain these effects with a hierarchy of detectors ([[COGS 101B Lecture 04 Slides.pdf#page=41|S2.41]]):

```mermaid
flowchart BT
    A["Stimulus input"] --> B["Feature detectors"]
    B --> C["Letter detectors"]
    C --> D["Bigram detectors"]
    D --> E["Word detectors"]
```
([[COGS 101B Lecture 04 Slides.pdf#page=41|S2.41]])

> [!definition]
> - **Response threshold**: when it is reached, the detector sends a signal to the other detectors it is connected to.
> - **Activation level**: the current "energy level" of a detector; it determines how much more input is needed for the detector to fire.
> - **Bigram detectors**: respond whenever a specific letter pair is in view.
>
> ([[COGS 101B Lecture 04 Slides.pdf#page=44|S2.44]])

Frequency, priming and well-formedness all work through activation level. High-frequency words, recently primed words and common letter combinations have high activation, so they need less input to reach threshold ([[COGS 101B Lecture 04 Slides.pdf#page=44|S2.44]]). KLANE beats JBKRT because its frequent bigrams (KL, AN) start with high activation, lowering the threshold needed to recognize the letters ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]).

**Worked example: CORN with an ambiguous O.** Only the lower curve of the O is visible. CO is the most frequent combination and has the highest activation among the letter-pair candidates, so it "wins" and you see CORN ([[COGS 101B Lecture 04 Slides.pdf#page=41|S2.41]]).

A discussion question asks what is perceived if the string is "CQRN" and only the lower curve of the Q is detected (options CORN, CQRN, CURN, CSRN). Activation arrows are drawn but no answer is given ([[COGS 101B Lecture 04 Slides.pdf#page=42|S2.42]], [[COGS 101B Lecture 04 Slides.pdf#page=43|S2.43]]). Not explained in lecture.

> [!figure] Network diagram: feature net reading CORN
> Layers from top to bottom: word detectors (CORN), bigram detectors (CO, CU, CQ, CS), letter detectors (C, O, U, Q, S), feature detectors (curves and lines), and stimulus input (C O R N). Arrows run upward; the C letter detector is highlighted. ([[COGS 101B Lecture 04 Slides.pdf#page=41|S2.41]])

> [!definition]
> **Distributed representation**: no one node represents or stores the content. The content is a pattern of simultaneous activity within a network, and the same nodes take part in other patterns too. ([[COGS 101B Lecture 04 Slides.pdf#page=45|S2.45]])

Connections between detectors are of two kinds: **excitatory** connections let one detector activate its neighbors, and **inhibitory** connections deactivate them. Information flows in both directions ([[COGS 101B Lecture 04 Slides.pdf#page=45|S2.45]]).

### Comparing the four specific models

| Model | Core idea | Key properties or limits |
| --- | --- | --- |
| Template theory | Match input to stored templates, like a lock and key ([[COGS 101B Lecture 04 Slides.pdf#page=24\|S2.24]]) | Too many templates needed; mental rotation proposed as a fix ([[COGS 101B Lecture 04 Slides.pdf#page=25\|S2.25]]) |
| Recognition by components | Objects identified by ~40 geons ([[COGS 101B Lecture 04 Slides.pdf#page=27\|S2.27]]) | Viewpoint invariant; non-accidental properties ([[COGS 101B Lecture 04 Slides.pdf#page=28\|S2.28]]) |
| Modules | Domain-specific specialized structures (Fodor, 1983) ([[COGS 101B Lecture 04 Slides.pdf#page=33\|S2.33]]) | Prosopagnosia; strong orientation dependence for faces ([[COGS 101B Lecture 04 Slides.pdf#page=34\|S2.34]], [[COGS 101B Lecture 04 Slides.pdf#page=35\|S2.35]]) |
| Feature nets | Layered network: Features → Letters → Bigrams → Words; detectors fire when reaching a response threshold ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=3\|S1.3]]) | Explains word-superiority, frequency effects, and repetition priming via activation levels; uses distributed representations ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=3\|S1.3]]). Well-formedness also works through activation ([[COGS 101B Lecture 04 Slides.pdf#page=44\|S2.44]]) |

## Statistical learning

The world is full of regularities, such as in visual scenes and natural language. The question is how we take advantage of them ([[COGS 101B Lecture 04 Slides.pdf#page=47|S2.47]]).

> [!definition]
> **Statistical learning**: learning mechanisms that facilitate the detection of structures and patterns in the world. ([[COGS 101B Lecture 04 Slides.pdf#page=47|S2.47]])

It was first demonstrated in language acquisition. Infants must break the speech stream into word-like units, which is a hard problem if you do not know the words in advance ([[COGS 101B Lecture 04 Slides.pdf#page=48|S2.48]]).

### Saffran, Aslin, & Newport (1996)

**Training.** Babies listened to a speech stream of an artificial language: 4 "words" of 3 syllables each, monotone, with no acoustic indicators of word boundaries ([[COGS 101B Lecture 04 Slides.pdf#page=52|S2.52]]). The artificial words are bulado, bigoku, datiba and tadupa ([[COGS 101B Lecture 04 Slides.pdf#page=52|S2.52]]). Listening lasted 2 minutes ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=4|S1.4]]).

**What the babies could use.** Some syllables are more likely to precede others (called "translational probabilities") ([[COGS 101B Lecture 04 Slides.pdf#page=53|S2.53]]). Within a word, each syllable follows the last with p = 1.0. Across a word boundary the probability drops to p = 0.33 ([[COGS 101B Lecture 04 Slides.pdf#page=53|S2.53]]).

```mermaid
flowchart LR
    bu -- "p = 1.0" --> la
    la -- "p = 1.0" --> do
    do -- "p = 0.33" --> bi
    bi -- "p = 1.0" --> go
    go -- "p = 1.0" --> ku
```
([[COGS 101B Lecture 04 Slides.pdf#page=53|S2.53]])

The transitional probability of syllable Y following syllable X is ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]])

$$P(Y \mid X) = \frac{\text{Frequency of } XY}{\text{Frequency of } X}$$ ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]])

where $P(Y \mid X)$ is the probability that Y follows X, Frequency of $XY$ is how often the pair XY occurs, and Frequency of $X$ is how often X occurs ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]). The notes' rendering of this formula is garbled; the form above is its evident intent. Because there are no pauses or pitch cues, statistical transitional probabilities are the only available cue for word boundaries ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]).

**Test.** 16 syllable combinations were played, and the measure was **preferential looking**: babies look at novel stimuli (here, at speakers). They looked longer at the "non-words" ([[COGS 101B Lecture 04 Slides.pdf#page=54|S2.54]]).

| Experiment | Familiar items: mean listening time (s) | Novel items: mean listening time (s) | Matched-pairs t test |
| --- | --- | --- | --- |
| 1 | 7.97 (SE = 0.41) | 8.85 (SE = 0.45) | t(23) = 2.3, P < 0.04 |
| 2 | 6.77 (SE = 0.44) | 7.60 (SE = 0.42) | t(23) = 2.4, P < 0.03 |

([[COGS 101B Lecture 04 Slides.pdf#page=54|S2.54]])

Detecting these statistical regularities is one potential mechanism for how infants learn to draw boundaries in speech streams ([[COGS 101B Lecture 04 Slides.pdf#page=55|S2.55]]).

> [!warning] Common confusion
> The notes list different example words (bidaku, padoti, golabu, tupiro) and give the cross-boundary example as ku to pa ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=4|S1.4]], [[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]). The deck uses bulado, bigoku, datiba, tadupa, with do to bi marked p = 0.33 ([[COGS 101B Lecture 04 Slides.pdf#page=53|S2.53]]). The numbers (1.0 within words, 0.33 across) agree; the example syllables differ between the two files.

> [!figure] Photo: a baby watching speakers during the test
> An infant faces a speaker during preferential looking. ([[COGS 101B Lecture 04 Slides.pdf#page=54|S2.54]])

## Know for the exam

- [ ] Contrast the strict behaviorist and cognitive perspectives on learning ([[COGS 101B Lecture 04 Slides.pdf#page=4|S2.4]]).
- [ ] Give the four observations that need richer explanations: learning vs. performance, expectations, rule learning, observational learning ([[COGS 101B Lecture 04 Slides.pdf#page=5|S2.5]]).
- [ ] State the expectancy hypothesis (Estes, 1969) and the card-task result ([[COGS 101B Lecture 04 Slides.pdf#page=7|S2.7]]).
- [ ] Describe Levine (1971): complex rules learned, simple rules often missed ([[COGS 101B Lecture 04 Slides.pdf#page=9|S2.9]]).
- [ ] Describe Herbert & Harsh (1944) and Bandura's Bobo doll design (72 children, three groups) ([[COGS 101B Lecture 04 Slides.pdf#page=11|S2.11]], [[COGS 101B Lecture 04 Slides.pdf#page=13|S2.13]]).
- [ ] Explain why media-violence findings do not show that violent play causes real violence ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=2|S1.2]], [[COGS 101B Lecture 04 Slides.pdf#page=14|S2.14]]).
- [ ] Define over-imitation and generalized imitation, and say why over-imitation might help ([[COGS 101B Lecture 04 Slides.pdf#page=15|S2.15]], [[COGS 101B Lecture 04 Slides.pdf#page=17|S2.17]], [[COGS 101B Lecture 04 OneNote Notes.pdf#page=2|S1.2]]).
- [ ] Explain template theory's main problem and how geons (recognition by components) address it ([[COGS 101B Lecture 04 Slides.pdf#page=24|S2.24]], [[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]).
- [ ] Say which theories predict viewpoint dependence and independence ([[COGS 101B Lecture 04 OneNote Notes.pdf#page=4|S1.4]]).
- [ ] Give the two lines of evidence for a face module: prosopagnosia and orientation dependence ([[COGS 101B Lecture 04 Slides.pdf#page=34|S2.34]], [[COGS 101B Lecture 04 Slides.pdf#page=35|S2.35]]).
- [ ] Explain the word-superiority effect, well-formedness, frequency and priming with feature nets (activation level, response threshold, bigram detectors) ([[COGS 101B Lecture 04 Slides.pdf#page=44|S2.44]], [[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]).
- [ ] Define distributed representation, excitatory and inhibitory connections ([[COGS 101B Lecture 04 Slides.pdf#page=45|S2.45]]).
- [ ] Explain the Saffran, Aslin & Newport (1996) design, transitional probabilities (1.0 within words, 0.33 across) and the preferential-looking result, and why the monotone stream rules out pauses and stress as cues ([[COGS 101B Lecture 04 Slides.pdf#page=53|S2.53]], [[COGS 101B Lecture 04 Slides.pdf#page=54|S2.54]], [[COGS 101B Lecture 04 OneNote Notes.pdf#page=5|S1.5]]).
