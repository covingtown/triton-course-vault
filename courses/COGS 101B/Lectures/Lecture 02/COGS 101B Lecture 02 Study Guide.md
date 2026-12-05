# COGS 101B Lecture 02: History & Modern Approaches to Studying the Mind

## What this lecture is about

Can the mind be studied scientifically when you can't observe it directly? The history of psychology answers this in three moves: early studies said yes, behaviorism said no, and the cognitive revolution said yes again, with better tools ([[COGS 101B Lecture 02 Slides.pdf#page=4|S4]]). You learn why behaviorism lost its grip, what the new methods and models looked like, and the logic of inferring hidden mental causes from visible effects ([[COGS 101B Lecture 02 Slides.pdf#page=21|S21]]). The final topic is the distinction between implicit and explicit memory ([[COGS 101B Lecture 02 Slides.pdf#page=31|S31]]).

## Marr's levels of analysis

Marr's three levels of analysis are ([[COGS 101B Lecture 02 Slides.pdf#page=3|S3]]):

| Level | Question it asks |
| --- | --- |
| Level 1: Computational theory | What is the problem being solved? ([[COGS 101B Lecture 02 Slides.pdf#page=3\|S3]]) |
| Level 2: Representation and algorithm | What are the steps and representations used to solve it? ([[COGS 101B Lecture 02 Slides.pdf#page=3\|S3]]) |
| Level 3: Hardware implementation | How are these steps implemented in physical or biological hardware? ([[COGS 101B Lecture 02 Slides.pdf#page=3\|S3]]) |

The running example is solving a Rubik's cube. The problem (solve the cube) is Level 1. Two different step-by-step solution methods, the Fredericks method and the Zz method, are Level 2: they solve the same problem with different steps. A physical or electronic cube is Level 3 ([[COGS 101B Lecture 02 Slides.pdf#page=3|S3]]).

> [!example] Worked example
> Pepper hears her stomach growl, identifies that she is hungry, checks the kitchen to see what she has, and uses the pantry ingredients to make a PB&J sandwich. The question asks which of Marr's levels of analysis the step of going to see what she had available is most similar to ([[COGS 101B Lecture 02 Slides.pdf#page=2|S2]]). No answer is given.

## A brief history: can we study the mind?

Each era carries a yes or a no ([[COGS 101B Lecture 02 Slides.pdf#page=4|S4]]).

### Yes, we can: early studies

**Ebbinghaus (1885)** ran the first quantitative measure of memory. He asked what the time course of forgetting is, and memorized nonsense syllables (for example DXJ). The lasting lesson is that memory can be quantified, and behavior can be used to describe the operations of the mind ([[COGS 101B Lecture 02 Slides.pdf#page=5|S5]]).

**Introspection (late 1800s, Wilhelm Wundt)** means observing your own thoughts, focusing on conscious mental events. *Analytical introspection* required meticulous training in how to describe and record mental experiences ([[COGS 101B Lecture 02 Slides.pdf#page=6|S6]]).

- Contribution: an attempt to study behavior in a controlled environment, which generated the first psychology labs and students ([[COGS 101B Lecture 02 Slides.pdf#page=6|S6]]).
- Problem 1: some thoughts are unconscious ([[COGS 101B Lecture 02 Slides.pdf#page=6|S6]]).
- Problem 2: there is no way to objectively test claims based on introspection. Is my subjective experience of a headache stronger than yours? ([[COGS 101B Lecture 02 Slides.pdf#page=6|S6]])

### No, we can't: behaviorism

**Behaviorism (early to mid 1900s, John B. Watson)** responded to the problems with introspection by advocating abandoning the study of the mind ([[COGS 101B Lecture 02 Slides.pdf#page=7|S7]]). Observable behavior, not mental processes, should be the main focus. Stimuli and behaviors can be objectively observed, but the mind is a black box. So behaviorists limited their vocabulary to observable terms (stimulus, response) and banned vague intermediate mental constructs such as thoughts and concepts ([[COGS 101B Lecture 02 Slides.pdf#page=7|S7]]).

Two kinds of learning were studied this way:

> [!definition] Classical conditioning
> A neutral stimulus paired with a stimulus that elicits a response causes the neutral stimulus to elicit a response. It is learning by developing implicit associations between events ([[COGS 101B Lecture 02 Slides.pdf#page=8|S8]]).

A four-panel diagram shows the standard dog example ([[COGS 101B Lecture 02 Slides.pdf#page=8|S8]]):

```mermaid
flowchart LR
    A["1. Before conditioning: Food (unconditioned stimulus) → Salivation (unconditioned response)"]
    B["2. Before conditioning: Bell (neutral stimulus) → No salivation (no conditioned response)"]
    C["3. During conditioning: Bell + Food → Salivation (unconditioned response)"]
    D["4. After conditioning: Bell (conditioned stimulus) → Salivation (conditioned response)"]
    A --> B --> C --> D
```

([[COGS 101B Lecture 02 Slides.pdf#page=8|S8]])

> [!definition] Operant conditioning
> Focuses on how behavior is strengthened by the presentation of positive reinforcers (for example food), or by the withdrawal of punishment (for example shock). In short, how behavior is shaped by reward and punishment ([[COGS 101B Lecture 02 Slides.pdf#page=9|S9]]).

> [!figure] Photos: Skinner's pigeon work and Walden Two
> A pigeon in a testing box, the "pigeon project" apparatus with a pigeon inside a nose-cone-like chamber, and the cover of B.F. Skinner's *Walden Two*. These illustrate the behaviorist side of the story under the heading "No, we can't study mental processes!" ([[COGS 101B Lecture 02 Slides.pdf#page=10|S10]])

### Yes again: the cognitive revolution

Three things spurred the cognitive revolution ([[COGS 101B Lecture 02 Slides.pdf#page=11|S11]]):

1. Behavior is often best explained by positing rich internal states (Tolman, 1948; Chomsky, 1959). ([[COGS 101B Lecture 02 Slides.pdf#page=11|S11]])
2. The digital computer.
3. New methods and approaches: the case study of Shepard and Meltzer (1971), and cognitive models. ([[COGS 101B Lecture 02 Slides.pdf#page=11|S11]])

#### 1. Rich internal states

**Tolman's maze (1948).** Rats explored a plus-shaped maze with four ends labeled A, B, C and D ([[COGS 101B Lecture 02 Slides.pdf#page=12|S12]]).

> [!figure] Diagram: Tolman's plus-shaped maze with ends A, B, C, D
> A top-down plus-shaped maze. A rat starts at the bottom end (A) and explores, with a dashed arrow tracing its path through the center and out toward the ends labeled B, C and D ([[COGS 101B Lecture 02 Slides.pdf#page=12|S12]]). A second view has three panels: (a) explore maze, (b) turn right for food, where the rat starts at A and food is at B, and (c) turn left for food, where the rat starts at C and food is still at B ([[COGS 101B Lecture 02 Slides.pdf#page=14|S14]]).

The three-panel figure shows the rat going to the food at B from C, which is a left turn ([[COGS 101B Lecture 02 Slides.pdf#page=14|S14]]). Tolman proposed that the rat had formed a **cognitive map**, a concept of the maze's layout inside the rat's mind ([[COGS 101B Lecture 02 Slides.pdf#page=14|S14]]).

> [!definition] Cognitive map
> A concept of the maze's layout inside the rat's mind ([[COGS 101B Lecture 02 Slides.pdf#page=14|S14]]).

**Chomsky (1959).** B.F. Skinner held that language is learned through operant conditioning (reinforcement). Noam Chomsky published a scathing review of Skinner's *Verbal Behavior* ([[COGS 101B Lecture 02 Slides.pdf#page=15|S15]]). His point: kids produce all sorts of speech they never hear and are never rewarded for ("I braked it", "I'm putting you in jail, mommy"). That led psychologists to reconsider whether language, and other complex behavior, can be explained by operant conditioning ([[COGS 101B Lecture 02 Slides.pdf#page=15|S15]]).

#### 2. The digital computer

The computer suggested new ways of thinking about the mind. The **information processing approach** traces sequences of mental operations involved in cognition ([[COGS 101B Lecture 02 Slides.pdf#page=17|S17]]). Donald Broadbent (1958) proposed the first flow diagram for the mind, to represent how attention might work. It is shown beside a flow diagram for computers ([[COGS 101B Lecture 02 Slides.pdf#page=17|S17]]):

```mermaid
flowchart LR
    subgraph Computer["flow diagrams for computers"]
        direction LR
        I1[Input] --> IP[Input processor] --> MU[Memory unit] --> AU[Arithmetic unit] --> O1[Output]
    end
    subgraph Mind["Broadbent (1958)"]
        direction LR
        I2[Input] --> F[Filter] --> D[Detector] --> TM[To memory]
    end
```

([[COGS 101B Lecture 02 Slides.pdf#page=17|S17]])

#### 3. New methods: Shepard and Meltzer (1971)

Participants see two block figures and decide: same or different? ([[COGS 101B Lecture 02 Slides.pdf#page=19|S19]])

> [!figure] Drawings: two block figures to compare
> Two three-dimensional figures built from connected cubes, one shown in a flat orientation and one rotated, with the caption "SAME OR DIFFERENT?" ([[COGS 101B Lecture 02 Slides.pdf#page=19|S19]])

The result: people are slower to respond the further the two figures are rotated from each other, and the relationship is perfectly linear ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]]).

> [!figure] Line graph: reaction time against angle of rotation
> The x-axis is angle of rotation (degrees), from 0 to 180. The y-axis is mean reaction time. Points rise steadily with angle along a straight line, labeled "Depth pairs" ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]]). Both axes are numbered; the data points are unlabeled.

The takeaways ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]]):

- Manipulating mental images takes time ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]]). Whether this reflects a change in the physical representation is left as a question.
- It gives a **quantitative measure of mental imagery**, a case study of how mental events can be studied scientifically. ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]])
- Compare this with introspection, which offers descriptions such as "clear" or "fuzzy". ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]])

#### The transcendental method

Cognitive science rests on two key ideas ([[COGS 101B Lecture 02 Slides.pdf#page=21|S21]]):

- We MUST study the mental world to understand behavior.
- We cannot study the mental world directly.

The way out is the transcendental method.

> [!definition] Transcendental method
> A type of theorizing in which the investigator first observes the effects of a process and then asks: what must the process have been to bring about these effects? It is "inference to the best explanation": reasoning backwards from observations to infer the cause ([[COGS 101B Lecture 02 Slides.pdf#page=21|S21]]).

You observe effects from unobservable causes, so you infer from the visible to the invisible. Two analogies are a detective solving a crime and a physicist studying electrons ([[COGS 101B Lecture 02 Slides.pdf#page=21|S21]]). Shepard and Meltzer fit this pattern: the observable effect is reaction time, and from it you infer the unobservable mental process (manipulating mental images takes time) ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]], [[COGS 101B Lecture 02 Slides.pdf#page=21|S21]]).

#### Cognitive models

> [!definition] Cognitive models
> Representations of structures or processes that help us visualize or explain the structure or process. Models are not identical to what they represent ([[COGS 101B Lecture 02 Slides.pdf#page=23|S23]]).

"Essentially, all models are wrong, but some are useful" (George Box) ([[COGS 101B Lecture 02 Slides.pdf#page=23|S23]]). Models come in two kinds.

**Structure models** show the parts of a system. Three examples are a plastic model of the brain illustrating the locations of different brain structures, a model of the visual system representing the connections between structures, and a model of the pain matrix. Most are designed to represent the structures involved in a specific function ([[COGS 101B Lecture 02 Slides.pdf#page=24|S24]]).

> [!figure] Images: three structure models
> A plastic brain model with colored regions, a dense wiring-style diagram of connections between structures in the visual system, and a cutaway brain labeled with the pain matrix structures (S1, ACC, PFC, Thalamus, Insula, Amygdala, Hippocampus) ([[COGS 101B Lecture 02 Slides.pdf#page=24|S24]]).

**Process models** represent the processes involved in cognitive mechanisms, with boxes usually representing specific processes and arrows indicating connections between them. They attempt to make complicated systems easier to understand and provide a starting point for research ([[COGS 101B Lecture 02 Slides.pdf#page=25|S25]]). The example is the operation of memory (Atkinson & Shiffrin, 1968):

```mermaid
flowchart LR
    In[Input] --> SM[Sensory memory] --> STM["Short-term memory"]
    STM --> Out[Output]
    STM --> LTM["Long-term memory"]
    LTM --> STM
    STM -- "Rehearsal: A control process" --> STM
```

([[COGS 101B Lecture 02 Slides.pdf#page=25|S25]])

> [!warning] Common confusion
> Introspection and the transcendental method both deal with mental life, but they are different. Introspection relies on a person reporting their own experience, which cannot be objectively tested ([[COGS 101B Lecture 02 Slides.pdf#page=6|S6]]). The transcendental method infers the hidden cause from observed effects ([[COGS 101B Lecture 02 Slides.pdf#page=21|S21]]), such as reaction times ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]]).

> [!example] Worked example
> Josh wonders why he can never remember the names of new acquaintances, and analyzes his own mental behaviors and feelings about meeting new people. The question asks how to classify his attempt: the transcendental method, introspection, cognitive psychology or behaviorism ([[COGS 101B Lecture 02 Slides.pdf#page=26|S26]]). No answer is given. The next retrieval-practice question asks who would disagree with the validity of this approach: a behaviorist, a cognitive psychologist, both, or neither ([[COGS 101B Lecture 02 Slides.pdf#page=27|S27]]). No answer is given.

## Implicit learning and memory

**What is learning?** Learning has several definitions, each with a caveat ([[COGS 101B Lecture 02 Slides.pdf#page=29|S29]]):

- "Profiting from experience", but it is not always adaptive (for example phobias) ([[COGS 101B Lecture 02 Slides.pdf#page=29|S29]]).
- "Any behavioral change based on experience", but sometimes performance changes are not obvious ([[COGS 101B Lecture 02 Slides.pdf#page=29|S29]]).
- Storage of information in memory as a consequence of experience.

> [!definition] Long-term memory
> A system assumed to underpin the capacity to store information over long periods of time ([[COGS 101B Lecture 02 Slides.pdf#page=30|S30]]).

Long-term memory splits into two branches ([[COGS 101B Lecture 02 Slides.pdf#page=31|S31]]):

| | Explicit (declarative) memory | Implicit (nondeclarative) memory |
| --- | --- | --- |
| Definition | Memory that is open to intentional retrieval ([[COGS 101B Lecture 02 Slides.pdf#page=31\|S31]]) | Retrieval of information from long-term memory through performance rather than explicit conscious recall or recognition ([[COGS 101B Lecture 02 Slides.pdf#page=31\|S31]]) |
| Example given | Personal events, facts ([[COGS 101B Lecture 02 Slides.pdf#page=31\|S31]]) | No example is given beyond the definition. The discussion question asks you to supply examples ([[COGS 101B Lecture 02 Slides.pdf#page=32\|S32]]) |

Classical conditioning is described as learning by developing *implicit* associations between events ([[COGS 101B Lecture 02 Slides.pdf#page=8|S8]]).

## Know for the exam

- [ ] Name Marr's three levels, state the question each asks, and classify a step in an everyday problem as one of them ([[COGS 101B Lecture 02 Slides.pdf#page=3|S3]], [[COGS 101B Lecture 02 Slides.pdf#page=2|S2]])
- [ ] Describe Ebbinghaus's contribution (1885) and why it mattered ([[COGS 101B Lecture 02 Slides.pdf#page=5|S5]])
- [ ] Explain introspection, its contribution and its two problems ([[COGS 101B Lecture 02 Slides.pdf#page=6|S6]])
- [ ] Explain why behaviorism rejected the study of the mind, and define classical and operant conditioning ([[COGS 101B Lecture 02 Slides.pdf#page=7|S7]], [[COGS 101B Lecture 02 Slides.pdf#page=8|S8]], [[COGS 101B Lecture 02 Slides.pdf#page=9|S9]])
- [ ] List the three things that spurred the cognitive revolution ([[COGS 101B Lecture 02 Slides.pdf#page=11|S11]])
- [ ] Explain Tolman's maze and the cognitive map, and say what a simple operant-conditioning theory would predict ([[COGS 101B Lecture 02 Slides.pdf#page=13|S13]], [[COGS 101B Lecture 02 Slides.pdf#page=14|S14]])
- [ ] Explain Chomsky's critique of Skinner's account of language ([[COGS 101B Lecture 02 Slides.pdf#page=15|S15]])
- [ ] Define the information processing approach and describe Broadbent's flow diagram ([[COGS 101B Lecture 02 Slides.pdf#page=17|S17]])
- [ ] Describe the Shepard and Meltzer result and what it shows about studying mental events ([[COGS 101B Lecture 02 Slides.pdf#page=20|S20]])
- [ ] Define the transcendental method (inference to the best explanation) and give the two analogies ([[COGS 101B Lecture 02 Slides.pdf#page=21|S21]])
- [ ] Define cognitive models and distinguish structure models from process models ([[COGS 101B Lecture 02 Slides.pdf#page=23|S23]], [[COGS 101B Lecture 02 Slides.pdf#page=24|S24]], [[COGS 101B Lecture 02 Slides.pdf#page=25|S25]])
- [ ] Define learning, long-term memory, explicit memory and implicit memory, and give examples of each memory type ([[COGS 101B Lecture 02 Slides.pdf#page=29|S29]], [[COGS 101B Lecture 02 Slides.pdf#page=31|S31]], [[COGS 101B Lecture 02 Slides.pdf#page=32|S32]])
