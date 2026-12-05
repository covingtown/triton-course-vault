# COGS 101B Lecture 02: History & Modern Approaches to Studying the Mind

## What this lecture is about

Cognitive psychology has to study something nobody can observe directly: the mind. Marr's three levels come first, as a way to analyze any system, and the field's history then swings between optimism and skepticism about studying it ([[COGS 101B Lecture 02 Slides.pdf#page=4|S2.4]]). Learning and implicit versus explicit memory close it out.

## Marr's levels of analysis

Complex computational systems, including the human mind and brain ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]), can be analyzed at three levels, and each asks a different question ([[COGS 101B Lecture 02 Slides.pdf#page=3|S2.3]]):

| Level | Question | Rubik's Cube | Sandwich example |
| --- | --- | --- | --- |
| Level 1: Computational theory | What is the problem being solved? | Solve the scrambled cube | Pepper recognizes she is hungry and needs to make a PB&J ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1\|S1.1]]) |
| Level 2: Representation and algorithm | What are the steps and representations used to solve it? | Choice of method, e.g. Fredericks vs. ZZ ([[COGS 101B Lecture 02 Slides.pdf#page=3\|S2.3]]) | Checking the pantry for ingredients and deciding the assembly steps ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1\|S1.1]]) |
| Level 3: Hardware implementation | How are these steps implemented in physical or biological hardware? | The physical cube and the hands or robot arms | Motor execution, brain signals, muscle movement ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1\|S1.1]]) |

Understanding one level does not remove the need for the others ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]).

> [!warning] Common confusion
> Checking the pantry is Level 2: it is part of working out the step-by-step assembly process. Level 1 is the goal (satisfy hunger); Level 3 is the muscle movement and brain signals doing it ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]). Option D on the poll reads "Marr's levels of analysis are for science, not for sandwiches" ([[COGS 101B Lecture 02 Slides.pdf#page=2|S2.2]]).

## A brief history: early studies, behaviorism, cognitive revolution

The history runs in three phases: early studies say we can study the mind, behaviorism says we can't, and the cognitive revolution says we can again ([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]], [[COGS 101B Lecture 02 Slides.pdf#page=7|S2.7]], [[COGS 101B Lecture 02 Slides.pdf#page=11|S2.11]]). Before them, in the early 1800s, the dominant view was that mental events are hidden in an inaccessible mind and cannot be studied scientifically ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]).

### Early studies (late 1800s): "Yes, we can"

**Ebbinghaus (1885)** ran the first quantitative measure of memory, asking what the time course of forgetting is. He memorized nonsense syllables such as DXJ ([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]]). Nonsense syllables avoid prior meaning, so earlier associations don't contaminate the result ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]]). His lasting point is that memory can be quantified and that behavior can describe the operations of the mind ([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]]).

His measure is savings: how much less time relearning takes than the original learning ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]]).

$$\text{Savings} = \text{Initial Time to Learn} - \text{Time to Relearn}$$ ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]])

$$\text{Percent Savings} = \frac{\text{Initial Time} - \text{Relearning Time}}{\text{Initial Time}} \times 100\%$$ ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]])

Initial Time to Learn is the time the first learning took, and Time to Relearn is the time to learn the same material again later ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]]). No separate symbols are defined for these terms.

With an initial learning time of 1,000 sec, the numbers are:

| Delay | Relearning time (sec) | Savings (sec) |
| --- | --- | --- |
| 19 minutes | 400 | 600 |
| 1 day | 650 | 350 |
| 6 days | 730 | 270 |

([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]]) At 19 minutes, savings are 600 of 1,000 sec, about 60% ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]]). Forgetting is not linear: savings fall steeply in the first hours, then flatten into a slow decline over days ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]]).

> [!figure] Line chart: percent savings against time
> Percent savings starts near 60 at 19 minutes and drops sharply through 1 hour, 8.75 hours, 1 day and 2 days, then declines slowly through 6 days to about 20 at 31 days. The point is the steep early drop followed by a long, shallow tail. ([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]])

**Wundt (late 1800s)** used introspection: observing your own thoughts, with a focus on conscious mental events. Analytical introspection added meticulous training in how to describe and record mental experience ([[COGS 101B Lecture 02 Slides.pdf#page=6|S2.6]]). Its contribution was an attempt to study behavior in a controlled environment, which produced the first psychology labs and students ([[COGS 101B Lecture 02 Slides.pdf#page=6|S2.6]]). Wundt's lab, at Leipzig, dates to 1879 ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]).

Introspection has two problems ([[COGS 101B Lecture 02 Slides.pdf#page=6|S2.6]]):
- Some thoughts are unconscious, so they can't be introspected.
- Claims can't be tested objectively. Is my subjective experience of a headache stronger than yours? No one can check ([[COGS 101B Lecture 02 Slides.pdf#page=6|S2.6]]).

Results also varied widely across individuals and laboratories ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]]).

### Behaviorism (early to mid 1900s): "No, we can't"

Watson noticed the problems with introspection and advocated abandoning the study of the mind. Only observable behavior, not mental processes, should be studied ([[COGS 101B Lecture 02 Slides.pdf#page=7|S2.7]]). Stimuli and behaviors are objectively observable; the mind is a black box. So behaviorism limits its vocabulary to observable terms (stimulus, response) and allows no vague intermediate mental constructs such as thoughts or concepts ([[COGS 101B Lecture 02 Slides.pdf#page=7|S2.7]]).

Two forms of learning dominated:

> [!definition]
> **Classical conditioning**: a neutral stimulus paired with a stimulus that elicits a response comes to elicit a response itself, for example learning by developing implicit associations between events ([[COGS 101B Lecture 02 Slides.pdf#page=8|S2.8]]). Pavlov is the associated name ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]).

> [!definition]
> **Operant conditioning**: behavior is strengthened by the presentation of positive reinforcers (e.g. food) or withdrawal of punishment (e.g. shock). In short, behavior is shaped by reward and punishment ([[COGS 101B Lecture 02 Slides.pdf#page=9|S2.9]]). Skinner is the associated name ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]]).

Skinner also argued that language is learned through operant conditioning, that is, reinforcement ([[COGS 101B Lecture 02 Slides.pdf#page=15|S2.15]]).

### The cognitive revolution (mid 1950s onward): "Yes, we can study mental processes"

Three things spurred it ([[COGS 101B Lecture 02 Slides.pdf#page=11|S2.11]]):
1. Behavior is often best explained by positing rich internal states (Tolman 1948, Chomsky 1959).
2. The digital computer.
3. New methods and approaches: the Shepard and Metzler case study (1971) and cognitive models.

| Paradigm | Core view | Key examples |
| --- | --- | --- |
| Behaviorism | The mind is a black box; limit vocabulary to stimuli and responses | Classical conditioning, operant conditioning, Thorndike's puzzle box ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=3\|S1.3]]) |
| Cognitive revolution | Behavior is best explained by positing rich internal mental states, inferred from observable behavior | Tolman's maze, Chomsky's review, Shepard and Metzler ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=3\|S1.3]]) |

## Trigger 1: rich internal states

### Tolman's maze (1948)

A rat explores a plus-shaped maze with arms A, B, C and D. It is then placed at A and rewarded with food at B when it turns right ([[COGS 101B Lecture 02 Slides.pdf#page=12|S2.12]], [[COGS 101B Lecture 02 Slides.pdf#page=14|S2.14]]). The key test is placing the rat at C.

- A simple operant account predicts the rat learned the motor response "turn right". From C, turning right leads to D ([[COGS 101B Lecture 02 Slides.pdf#page=13|S2.13]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=3|S1.3]]).
- What the rat actually did: it went to B, turning left from C ([[COGS 101B Lecture 02 Slides.pdf#page=14|S2.14]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=3|S1.3]]).

Tolman concluded that the rat had formed a **cognitive map**, a concept of the maze's layout inside its mind ([[COGS 101B Lecture 02 Slides.pdf#page=14|S2.14]]).

> [!figure] Diagram: Tolman's maze in three panels
> A plus-shaped maze with arms labeled A (bottom), B (right), C (top) and D (left). Panel (a): the rat explores the maze. Panel (b): the rat starts at A and turns right to reach food at B. Panel (c): the rat starts at C and turns left to reach the food at B. ([[COGS 101B Lecture 02 Slides.pdf#page=14|S2.14]])

> [!warning] Common confusion
> Starting at C, the operant prediction is D, and the rat actually went to B ([[COGS 101B Lecture 02 Slides.pdf#page=13|S2.13]], [[COGS 101B Lecture 02 Slides.pdf#page=14|S2.14]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=3|S1.3]]).

### Chomsky's review of Skinner (1959)

Skinner claimed language is learned through operant conditioning. Chomsky wrote a scathing review of *Verbal Behavior* ([[COGS 101B Lecture 02 Slides.pdf#page=15|S2.15]]). Children produce speech they never hear and are never rewarded for ("I braked it", "I'm putting you in jail, mommy") ([[COGS 101B Lecture 02 Slides.pdf#page=15|S2.15]]). This led psychologists to reconsider whether language, and other complex behavior, can be explained by operant conditioning ([[COGS 101B Lecture 02 Slides.pdf#page=15|S2.15]]).

## Trigger 2: the digital computer

The computer suggested new ways of thinking about the mind. The **information processing approach** traces the sequences of mental operations involved in cognition ([[COGS 101B Lecture 02 Slides.pdf#page=17|S2.17]]). Broadbent (1958) proposed the first flow diagram for the mind, representing how attention might work ([[COGS 101B Lecture 02 Slides.pdf#page=17|S2.17]]).

```mermaid
flowchart LR
    I1[Input] --> IP[Input processor] --> M[Memory unit] --> A[Arithmetic unit] --> O1[Output]
```
Flow diagram for computers ([[COGS 101B Lecture 02 Slides.pdf#page=17|S2.17]])

```mermaid
flowchart LR
    I2[Input] --> F[Filter] --> D[Detector] --> TM[To memory]
```
Broadbent's flow diagram of attention ([[COGS 101B Lecture 02 Slides.pdf#page=17|S2.17]])

The parallel is the point: a computer passes information through stages, and so can a model of attention.

## Trigger 3: new methods

### Shepard and Metzler (1971): mental rotation

Participants see two block figures and decide "same or different?" ([[COGS 101B Lecture 02 Slides.pdf#page=19|S2.19]]). People respond more slowly the further the two figures are rotated from each other, and the relationship is perfectly linear ([[COGS 101B Lecture 02 Slides.pdf#page=20|S2.20]]). So manipulating mental images takes time ([[COGS 101B Lecture 02 Slides.pdf#page=20|S2.20]]).

This gives a quantitative measure of mental imagery and shows how mental events can be studied scientifically. Compare it with introspection, which could only report that an image feels "clear" or "fuzzy" ([[COGS 101B Lecture 02 Slides.pdf#page=20|S2.20]]).

> [!figure] Scatterplot with fitted line: reaction time against angle of rotation (depth pairs)
> Mean reaction time rises along a straight line as the angle of rotation increases from 0 to 180 degrees, from roughly 1 to roughly 4 on the vertical axis. ([[COGS 101B Lecture 02 Slides.pdf#page=20|S2.20]])

### The transcendental method

Two key ideas in cognitive science: we MUST study the mental world to understand behavior, and we cannot study the mental world directly ([[COGS 101B Lecture 02 Slides.pdf#page=21|S2.21]]). The way out is the transcendental method.

> [!definition]
> **Transcendental method**: a type of theorizing in which the investigator first observes the effects of a process and then asks what the process must have been to bring about those effects. Also called "inference to the best explanation" ([[COGS 101B Lecture 02 Slides.pdf#page=21|S2.21]]).

It means reasoning backwards from observable effects to unobservable causes, from the visible to the invisible. Examples: a detective solving a crime and a physicist studying electrons ([[COGS 101B Lecture 02 Slides.pdf#page=21|S2.21]]).

### Cognitive models

**Cognitive models** are representations of structures or processes that help us visualize or explain them. They are not identical to the real thing: "Essentially, all models are wrong, but some are useful" (George Box) ([[COGS 101B Lecture 02 Slides.pdf#page=23|S2.23]]).

| Kind | What it represents | Examples |
| --- | --- | --- |
| Structure models | Structures and the connections between them | A plastic brain model showing locations of brain structures; a model of the visual system showing connections; a pain-matrix model of structures involved in a specific function ([[COGS 101B Lecture 02 Slides.pdf#page=24\|S2.24]]) |
| Process models | Processes, with boxes for specific processes and arrows for connections between them | Atkinson and Shiffrin's model of memory ([[COGS 101B Lecture 02 Slides.pdf#page=25\|S2.25]]) |

> [!figure] Diagram: three structure models
> A plastic brain model with regions in different colors; a dense wiring diagram of the visual system; and a brain cross-section labeling the pain matrix (S1, ACC, thalamus, insula, PFC, amygdala, hippocampus). ([[COGS 101B Lecture 02 Slides.pdf#page=24|S2.24]])

Process models aim to make complicated systems easier to understand and give research a starting point ([[COGS 101B Lecture 02 Slides.pdf#page=25|S2.25]]).

```mermaid
flowchart LR
    In[Input] --> SM[Sensory memory] --> STM[Short-term memory] --> OUT[Output]
    STM -- rehearsal --> STM
    STM --> LTM[Long-term memory]
    LTM --> STM
```
Atkinson and Shiffrin's operation of memory, 1968; rehearsal is a control process ([[COGS 101B Lecture 02 Slides.pdf#page=25|S2.25]])

## Retrieval practice: Josh and the names

Josh can never remember new acquaintances' names, so he analyzes his own mental behaviors and feelings about meeting people ([[COGS 101B Lecture 02 Slides.pdf#page=26|S2.26]]). That is **introspection**, not the transcendental method, cognitive psychology or behaviorism ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=6|S1.6]]). The person who would disagree with its validity is a **behaviorist**, because subjective experience can't be objectively verified ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=6|S1.6]]).

## Implicit learning and memory

Three ways to define learning ([[COGS 101B Lecture 02 Slides.pdf#page=29|S2.29]]):
- "Profiting from experience", though it is not always adaptive (e.g. phobias).
- "Any behavioral change based on experience", though some changes are not obvious in performance.
- Storage of information in memory as a consequence of experience.

Long-term memory splits into two kinds ([[COGS 101B Lecture 02 Slides.pdf#page=31|S2.31]]):

| | Explicit (declarative) | Implicit (nondeclarative) |
| --- | --- | --- |
| Definition | Memory open to intentional retrieval | Retrieval of information from long-term memory through performance rather than explicit conscious recall or recognition |
| Examples | Personal events, facts ([[COGS 101B Lecture 02 Slides.pdf#page=31\|S2.31]]); first day of college, Paris is the capital of France ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=5\|S1.5]]) | Riding a bike, typing, classical conditioning, priming ([[COGS 101B Lecture 02 OneNote Notes.pdf#page=5\|S1.5]]) |

Long-term memory is the system assumed to underpin the capacity to store information over long periods ([[COGS 101B Lecture 02 Slides.pdf#page=30|S2.30]]).

## Know for the exam

- [ ] Name Marr's three levels and say what question each asks; place a described step (e.g. checking the pantry) at the right level ([[COGS 101B Lecture 02 Slides.pdf#page=3|S2.3]], [[COGS 101B Lecture 02 Slides.pdf#page=2|S2.2]])
- [ ] Tell the three phases of the history apart and name who is tied to each (Ebbinghaus, Wundt; Watson, Skinner; Tolman, Chomsky, Broadbent, Shepard and Metzler) ([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=1|S1.1]], [[COGS 101B Lecture 02 Slides.pdf#page=17|S2.17]], [[COGS 101B Lecture 02 Slides.pdf#page=6|S2.6]], [[COGS 101B Lecture 02 Slides.pdf#page=7|S2.7]], [[COGS 101B Lecture 02 Slides.pdf#page=11|S2.11]])
- [ ] Explain Ebbinghaus's method and what his result showed, and compute savings ([[COGS 101B Lecture 02 Slides.pdf#page=5|S2.5]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=2|S1.2]])
- [ ] State the two problems with introspection ([[COGS 101B Lecture 02 Slides.pdf#page=6|S2.6]])
- [ ] Define classical and operant conditioning ([[COGS 101B Lecture 02 Slides.pdf#page=8|S2.8]], [[COGS 101B Lecture 02 Slides.pdf#page=9|S2.9]])
- [ ] Describe Tolman's maze, the operant prediction from start point C, the actual result, and what a cognitive map is ([[COGS 101B Lecture 02 Slides.pdf#page=13|S2.13]], [[COGS 101B Lecture 02 Slides.pdf#page=14|S2.14]])
- [ ] Explain Chomsky's argument against Skinner's account of language ([[COGS 101B Lecture 02 Slides.pdf#page=15|S2.15]])
- [ ] Define the information processing approach and describe Broadbent's flow diagram ([[COGS 101B Lecture 02 Slides.pdf#page=17|S2.17]])
- [ ] Explain Shepard and Metzler's result and why it beats introspection ([[COGS 101B Lecture 02 Slides.pdf#page=20|S2.20]])
- [ ] Define the transcendental method with an example ([[COGS 101B Lecture 02 Slides.pdf#page=21|S2.21]])
- [ ] Distinguish structure models from process models with an example of each ([[COGS 101B Lecture 02 Slides.pdf#page=24|S2.24]], [[COGS 101B Lecture 02 Slides.pdf#page=25|S2.25]])
- [ ] Classify an attempt as introspection and say who would reject it ([[COGS 101B Lecture 02 Slides.pdf#page=26|S2.26]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=6|S1.6]])
- [ ] Define explicit and implicit memory and give an example of each ([[COGS 101B Lecture 02 Slides.pdf#page=31|S2.31]], [[COGS 101B Lecture 02 OneNote Notes.pdf#page=5|S1.5]])
