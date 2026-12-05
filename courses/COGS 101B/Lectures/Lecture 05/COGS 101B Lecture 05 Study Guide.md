# COGS 101B Lecture 05: Attention 1

## What this lecture is about

Attention is the set of processes that make an identical stimulus get processed in different ways, and its main job is selecting which perceptual information gets through ([[COGS 101B Lecture 05 Slides.pdf#page=8|S8]] [[COGS 101B Lecture 05 Slides.pdf#page=9|S9]]). It first finishes statistical learning, then asks what attention is for. It shows how surprisingly selective attention is (change blindness, inattentional blindness, attentional blink), compares classic models of where selection happens (early versus late, and perceptual load), and ends with the spotlight metaphor and how context tells you where to look.

## Finishing statistical learning

Statistical learning is a learning mechanism that helps detect structures, patterns and regularities in the world ([[COGS 101B Lecture 05 Slides.pdf#page=6|S6]]). It has been observed in infants in many domains, including vision ([[COGS 101B Lecture 05 Slides.pdf#page=4|S4]]).

> [!figure] Diagram and bar chart: statistical learning of shape sequences in infants (Kirkham, 2002)
> A time arrow carries a series of shapes with transition probabilities between neighbors: p = 1.0 for three of the transitions and p = .33 for two others. A bar chart of mean looking time (s) for familiar and novel items is shown for 2-month-olds, 5-month-olds and 8-month-olds. ([[COGS 101B Lecture 05 Slides.pdf#page=4|S4]])

Statistical learning is likely a response to all structured input, and likely a **domain-general learning mechanism** ([[COGS 101B Lecture 05 Slides.pdf#page=5|S5]]).

> [!definition]
> A domain-general learning mechanism is the idea that humans are born with mechanisms in the brain that exist to support and guide learning on a broad level, regardless of the type of information being learned (as opposed to domain-specific). ([[COGS 101B Lecture 05 Slides.pdf#page=5|S5]])

Still debated: what types of information are tracked and why, and whether we have a predisposition (nature versus nurture) to extract some statistical structures and not others ([[COGS 101B Lecture 05 Slides.pdf#page=5|S5]]).

> [!warning] Common confusion
> Statistical learning and pattern recognition are different. Pattern recognition is the cognitive process of matching information from a stimulus with (statistical) information from memory. Statistical learning is the learning mechanism that facilitates detecting the structures, patterns and regularities in the first place. ([[COGS 101B Lecture 05 Slides.pdf#page=6|S6]])

## What is attention?

Subjectively, William James described attention as "the taking possession by the mind, in clear and vivid form, of one out of what seem several simultaneously possible objects or trains of thought," implying withdrawal from some things in order to deal effectively with others ([[COGS 101B Lecture 05 Slides.pdf#page=8|S8]]). Empirically, attention is a wide range of phenomena in which an identical stimulus is processed in different ways ([[COGS 101B Lecture 05 Slides.pdf#page=8|S8]]).

What attention is for ([[COGS 101B Lecture 05 Slides.pdf#page=9|S9]]):

- Selecting relevant perceptual information, which enhances certain perceptual information.
- Perceiving a coherent world (feature binding).
- Sustaining behavior, and selecting appropriate actions.

## Selecting relevant perceptual information

### The cocktail party effect and dichotic listening

The **cocktail party effect** is the ability to selectively attend to particular auditory input while filtering out a range of other stimuli (Cherry, 1953) ([[COGS 101B Lecture 05 Slides.pdf#page=10|S10]]). The puzzle: what happens if someone near you says your name? ([[COGS 101B Lecture 05 Slides.pdf#page=10|S10]])

Cherry's method was **dichotic listening**: participants wore headphones and heard one input in the left ear and a different input in the right ear. They were told to attend to one (the attended channel), ignore the other (the unattended channel), and shadow (repeat) the attended channel ([[COGS 101B Lecture 05 Slides.pdf#page=11|S11]]).

Participants shadow effectively but report remarkably little from the unattended channel, for example when it carries gibberish or Czech ([[COGS 101B Lecture 05 Slides.pdf#page=12|S12]]). The pattern of what gets through is specific ([[COGS 101B Lecture 05 Slides.pdf#page=43|S43]]):

| Unattended ear | Noticed? |
| --- | --- |
| Low-level features: non-speech sounds (clicks, buzzing), robotic versus human voice, gender of speaking voice | Aware [[COGS 101B Lecture 05 Slides.pdf#page=43\|S43]] |
| High-level features: semantics (meaning of message), syntax (sentence versus random words), language (English versus Czech) | Unaware [[COGS 101B Lecture 05 Slides.pdf#page=43\|S43]] |

### Why we select

**Selective attention** is directing awareness to relevant stimuli while ignoring irrelevant stimuli in the environment ([[COGS 101B Lecture 05 Slides.pdf#page=13|S13]]). We "pay" attention because capacity is limited: in vision, the information coming down the optic nerve is estimated at 10^8 to 10^9 bits per second (C. Koch, 2004), far more than the brain can fully process and assimilate into conscious experience ([[COGS 101B Lecture 05 Slides.pdf#page=13|S13]]). Selection turns out to be surprisingly strong, as three phenomena show ([[COGS 101B Lecture 05 Slides.pdf#page=14|S14]]).

### Change blindness

**Change blindness** is the inability to detect changes in a scene that you are looking directly at ([[COGS 101B Lecture 05 Slides.pdf#page=21|S21]]). In the demonstration, two images switch back and forth in rapid succession while you keep your eyes on the center of the screen (covert attention), and you try to spot the difference ([[COGS 101B Lecture 05 Slides.pdf#page=15|S15]] [[COGS 101B Lecture 05 Slides.pdf#page=17|S17]] [[COGS 101B Lecture 05 Slides.pdf#page=18|S18]] [[COGS 101B Lecture 05 Slides.pdf#page=20|S20]]).

The lesson: even if information is perceptually available, you need attention to be aware of it ([[COGS 101B Lecture 05 Slides.pdf#page=21|S21]]). This produces the "illusion of memory": we think we perceive more of our world than we actually do (Levins & Simons, 1997) ([[COGS 101B Lecture 05 Slides.pdf#page=24|S24]]). Film continuity changes (Oceans 11, Aladdin, Ferris Bueller's Day Off, Harry Potter) are used to test how many changes you notice ([[COGS 101B Lecture 05 Slides.pdf#page=23|S23]] [[COGS 101B Lecture 05 Slides.pdf#page=25|S25]] [[COGS 101B Lecture 05 Slides.pdf#page=26|S26]] [[COGS 101B Lecture 05 Slides.pdf#page=27|S27]] [[COGS 101B Lecture 05 Slides.pdf#page=28|S28]]). The "Door" study (Simons & Levin, 1998) is a further video example ([[COGS 101B Lecture 05 Slides.pdf#page=57|S57]]).

### Inattentional blindness

**Inattentional blindness** means people fail to see what they are not expecting ([[COGS 101B Lecture 05 Slides.pdf#page=29|S29]] [[COGS 101B Lecture 05 Slides.pdf#page=30|S30]]).

> [!figure] Photo: stills from a video of people passing basketballs with a person in a gorilla suit walking through
> Three video frames show people in white and dark shirts passing basketballs in front of elevators; in the middle frame a person in a dark gorilla suit stands among them. The scene illustrates failing to see an unexpected event. ([[COGS 101B Lecture 05 Slides.pdf#page=30|S30]])

A real-world case: in 1995 Boston police officer Kenny Conley, chasing a shooting suspect, ran past a brutal assault by other cops on an undercover cop. Conley claimed he saw nothing, though it was night with plenty of streetlights. Jurors did not believe him and convicted him of perjury and obstruction of justice ([[COGS 101B Lecture 05 Slides.pdf#page=32|S32]]).

An experiment tested this (Chabris et al., 2011). Subjects ran behind an experimenter, counting how many times he touched his head: with both hands (high-load), with either hand (medium-load), or no counting (low-load). A staged fight took place 8 meters off the path, visible for ~15 seconds ([[COGS 101B Lecture 05 Slides.pdf#page=33|S33]]). The harder the task, the fewer noticed the fight:

| Load condition | Noticed the fight |
| --- | --- |
| Low-load (no counting) | 72% |
| Medium-load (either hand) | 56% |
| High-load (both hands) | 42% |

Source: [[COGS 101B Lecture 05 Slides.pdf#page=33\|S33]]

Hyman et al. (2010) interviewed subjects after they walked through a quad where a clown on a unicycle was present. They were first asked a general question (anything unusual?) and then asked specifically whether they saw the clown ([[COGS 101B Lecture 05 Slides.pdf#page=34|S34]]).

| Question | Cell phone user (%) | Single (%) | Music player (%) | Pair (%) |
| --- | --- | --- | --- | --- |
| General question | 8.3 | 32.1 | 32.1 | 57.1 |
| Did you see the clown? | 25.0 | 51.3 | 60.7 | 71.4 |

Source: [[COGS 101B Lecture 05 Slides.pdf#page=34\|S34]]

Cell phone users reported the clown least often, and pairs most often, under both questions ([[COGS 101B Lecture 05 Slides.pdf#page=34|S34]]).

### Attentional blink

In the task, you must remember the identity of the letter in red and search for the presence of an "X" among the letters shown ([[COGS 101B Lecture 05 Slides.pdf#page=35|S35]] [[COGS 101B Lecture 05 Slides.pdf#page=36|S36]]). **Attentional blink**: the second of two targets cannot be detected or identified when it appears close in time to the first ([[COGS 101B Lecture 05 Slides.pdf#page=37|S37]]). So attention is selective not only spatially but also across time ([[COGS 101B Lecture 05 Slides.pdf#page=38|S38]]).

> [!figure] Schematic and line plot: attentional blink
> A stream of letters (s, m in red, d, f, x, z, p) is marked with T1 (the red letter) and T2 (the x), with time running along an arrow. A curve plots the probability of getting T2 correct, given T1 correct, against frames (100 ms each): it starts high, dips well below the high level to near chance performance at a few frames after T1, and recovers. A second plot of class results (n=191) shows percentage identified against distance between targets (1, 3, 7, no second target): the first-target line rises after distance 1 and then stays level, while the second-target line drops sharply at distance 3 and partly recovers at 7. The points carry no printed values. ([[COGS 101B Lecture 05 Slides.pdf#page=37|S37]])

## Classic models of selective attention

The key question: how do people ignore distracting stimuli when they are trying to focus on a task? Much debate concerns **when** irrelevant information is filtered out ([[COGS 101B Lecture 05 Slides.pdf#page=40|S40]] [[COGS 101B Lecture 05 Slides.pdf#page=42|S42]]).

**Bottleneck models** hold that we cannot consciously attend to all the sensory information available, so the flow of information is restricted ([[COGS 101B Lecture 05 Slides.pdf#page=41|S41]]).

### Broadbent's filter model

Broadbent's filter model lets information through based on specific physical characteristics such as rate of speaking, pitch and accent ([[COGS 101B Lecture 05 Slides.pdf#page=44|S44]]).

```mermaid
flowchart LR
    A["Inputs: attended message, unattended message"] --> B["Sensory Store"]
    B --> C["Selective Filter (based on physical properties, e.g., pitch, loudness)"]
    C --> D["Higher Level Processing"]
    D --> E["Working Memory"]
```

The diagram labels the point between the selective filter and higher-level processing as the **bottleneck**, and notes the unattended message is completely blocked at the filter ([[COGS 101B Lecture 05 Slides.pdf#page=44|S44]]).

**Problem:** some semantic information gets through. Listeners hear their own name about 1/3 of the time (Moray, 1959), and listeners often report coherent sentences combined from words from both streams (Wederburn, 1960) ([[COGS 101B Lecture 05 Slides.pdf#page=46|S46]]).

### Treisman's attenuation model

Broadbent's and Treisman's models are both **early selection models**: the filter eliminates (or attenuates) before processing for meaning ([[COGS 101B Lecture 05 Slides.pdf#page=47|S47]]). In Treisman's version the filter is an attenuating one, and a hierarchy of analyzers follows it ([[COGS 101B Lecture 05 Slides.pdf#page=47|S47]]).

```mermaid
flowchart LR
    A["Inputs: attended message, unattended message"] --> B["Sensory Store"]
    B --> C["Attenuating Filter (based on physical properties, e.g., pitch, loudness)"]
    C --> D["Hierarchy of Analyzers"]
    D --> E["Working Memory"]
```

[[COGS 101B Lecture 05 Slides.pdf#page=47|S47]]

> [!figure] Bar chart: signal strength needed to activate words in the attenuation model
> A bar chart with signal strength needed to activate on the vertical axis (Low to High) compares three words. Own name needs the lowest signal strength, rutabaga the highest, and boat is in between. No numeric values are printed. ([[COGS 101B Lecture 05 Slides.pdf#page=47|S47]])

### Another problem: the ambiguous word

In MacKay (1973), the attended channel carries "They were throwing stones at the bank," while the unattended channel carries either "River, stream, forest, water" or "Money, wealth, financial" ([[COGS 101B Lecture 05 Slides.pdf#page=48|S48]] [[COGS 101B Lecture 05 Slides.pdf#page=49|S49]]). **Problem:** the meaning of the ambiguous word is biased toward the unattended channel ([[COGS 101B Lecture 05 Slides.pdf#page=49|S49]]).

### Early versus late selection

| | Early selection | Late selection |
| --- | --- | --- |
| Claim | Attended input is privileged from the start, so unattended input receives little (or no) analysis (it is never perceived) [[COGS 101B Lecture 05 Slides.pdf#page=50\|S50]] | All input receives relatively complete analysis and selection occurs after analysis [[COGS 101B Lecture 05 Slides.pdf#page=50\|S50]] |
| Where selection ends up | Before processing for meaning [[COGS 101B Lecture 05 Slides.pdf#page=47\|S47]] | Just before conscious awareness, or it makes it to consciousness but is quickly forgotten [[COGS 101B Lecture 05 Slides.pdf#page=50\|S50]] |

Source: [[COGS 101B Lecture 05 Slides.pdf#page=50\|S50]]

Which is it? Each hypothesis seems to capture part of the truth, and newer theories inadvertently resolve this, though much is still debated ([[COGS 101B Lecture 05 Slides.pdf#page=52|S52]]). A discussion question asks which theory is most consistent with researchers who claim that observers in the "double-dutch" video and "plus sign study" literally fail to perceive anything unusual ([[COGS 101B Lecture 05 Slides.pdf#page=51|S51]]). Under early selection, unattended input is never perceived ([[COGS 101B Lecture 05 Slides.pdf#page=50|S50]]).

## Perceptual load theory

The **Perceptual Load Theory of Attention** (Lavie & Tsal, 1994) says attentional resources are limited in capacity. Task-relevant stimuli are processed first, then task-irrelevant stimuli, until all attentional resources are used up ([[COGS 101B Lecture 05 Slides.pdf#page=53|S53]]). It is a flexible allocation of a limited resource ([[COGS 101B Lecture 05 Slides.pdf#page=54|S54]]).

> [!definition]
> Processing capacity is the amount of information that people can process (limited). Perceptual load describes the task: low-load tasks are easy, high-load tasks are hard. ([[COGS 101B Lecture 05 Slides.pdf#page=54|S54]])

> [!figure] Diagram: remaining perceptual capacity under low-load and high-load tasks
> Two circles are shown. In the low-load circle, the primary task fills only the bottom part, leaving remaining perceptual capacity. In the high-load circle, the primary task fills the whole circle, so no perceptual capacity remains. ([[COGS 101B Lecture 05 Slides.pdf#page=54|S54]])

The experiment (Foster & Lavie, 2008): indicate whether an "X" or "N" is present. Response slows more for easy tasks when a task-irrelevant stimulus appears ([[COGS 101B Lecture 05 Slides.pdf#page=55|S55]]). The RT (msec) axis is numbered, but the bars carry no printed values.

> [!figure] Bar charts: reaction time on easy versus hard letter search, without and with an irrelevant distractor
> Chart (a) shows RT for the easy and hard tasks; the hard task has the higher bar. Chart (b) adds an irrelevant picture and shows an extra RT increase on the easy task and a smaller increase on the hard task. The bars carry no printed values. ([[COGS 101B Lecture 05 Slides.pdf#page=55|S55]])

The explanation: in the easy task, resources remain to process the task-irrelevant stimulus, so it gets processed and slows down responding. In the harder task no resources remain, so irrelevant stimuli cannot be processed and have little effect on performance ([[COGS 101B Lecture 05 Slides.pdf#page=56|S56]]).

This also connects to the Chabris example: low-load runners noticed the fight most often ([[COGS 101B Lecture 05 Slides.pdf#page=33|S33]]). A discussion question applies the theory to who would notice a change in the lost stranger (a question left unresolved) ([[COGS 101B Lecture 05 Slides.pdf#page=58|S58]]).

## The spotlight metaphor

Spatial attention has been compared to a spotlight beam that can "shine" anywhere in the visual field ([[COGS 101B Lecture 05 Slides.pdf#page=60|S60]]). The open question: how do we decide where to shine it? ([[COGS 101B Lecture 05 Slides.pdf#page=62|S62]])

> [!figure] Diagram: spotlight metaphor of conscious attention
> A model figure shows a "Conscious spotlight" with experiential attention and linguistic representations, fed by sensory input from the environment and body and by backstage memories, with behavioral and linguistic outputs to a public audience. ([[COGS 101B Lecture 05 Slides.pdf#page=60|S60]])

- **Pop out** (visual capture): when a unique target is present among homogeneous distractors, it captures attention in a bottom-up fashion, and everything is analyzed in "parallel" ([[COGS 101B Lecture 05 Slides.pdf#page=63|S63]]).
- **Serial search**: often bottom-up cues are too numerous to be useful, so you shine the beam on one object and then the next until you find what you are looking for ([[COGS 101B Lecture 05 Slides.pdf#page=65|S65]]).

> [!figure] Search displays: finding the vertical red bar
> In the first display, a single red vertical bar sits among green vertical and horizontal bars, so it pops out. In the second, red and green crossed bars are scattered, and the target requires checking items one by one. ([[COGS 101B Lecture 05 Slides.pdf#page=63|S63]] [[COGS 101B Lecture 05 Slides.pdf#page=65|S65]])

## Contextual cueing

**Contextual cueing**: context constrains where objects are in a scene. We are sensitive to the statistical regularities in the environment, which helps us decide where to look implicitly (Chun, 2000) ([[COGS 101B Lecture 05 Slides.pdf#page=67|S67]]).

- Context guides eye movements: they are selectively deployed in a redundant manner to regions of likely interest (here faces) ([[COGS 101B Lecture 05 Slides.pdf#page=68|S68]]).
- A **schema** is a cognitive framework or concept that helps organize and interpret information (for example, which items are likely to be in a kitchen or an office). Schemas may help us form internal "saliency maps" to guide attention to the right place ([[COGS 101B Lecture 05 Slides.pdf#page=69|S69]]).
- Kitchen context facilitates identification of an appropriate object, compared to a visually similar object (Palmer, 1975) ([[COGS 101B Lecture 05 Slides.pdf#page=70|S70]]).
- Objects that violate positional constraints are harder to detect ([[COGS 101B Lecture 05 Slides.pdf#page=71|S71]]).

> [!figure] Eye-movement trace over a painting
> A painting of people in a room is paired with a line trace of eye movements that cluster around the faces. ([[COGS 101B Lecture 05 Slides.pdf#page=68|S68]])

> [!figure] Line drawing: kitchen scene with three candidate objects
> A kitchen counter scene (toaster, utensils, cutting board, cheese, butter, jar) is shown beside three ambiguous objects (a loaf of bread, a mailbox-like shape, a round lid), illustrating context aiding identification. ([[COGS 101B Lecture 05 Slides.pdf#page=70|S70]])

## Know for the exam

- [ ] Define attention subjectively (William James) and empirically ([[COGS 101B Lecture 05 Slides.pdf#page=8|S8]]).
- [ ] List what attention is for ([[COGS 101B Lecture 05 Slides.pdf#page=9|S9]]).
- [ ] Describe the cocktail party effect, dichotic listening and shadowing, and the results ([[COGS 101B Lecture 05 Slides.pdf#page=10|S10]] [[COGS 101B Lecture 05 Slides.pdf#page=11|S11]] [[COGS 101B Lecture 05 Slides.pdf#page=12|S12]]).
- [ ] Say which unattended-ear features participants notice and which they miss ([[COGS 101B Lecture 05 Slides.pdf#page=43|S43]]).
- [ ] Define selective attention and explain why capacity limits make it necessary ([[COGS 101B Lecture 05 Slides.pdf#page=13|S13]]).
- [ ] Define and distinguish change blindness, inattentional blindness and attentional blink, with an example of each ([[COGS 101B Lecture 05 Slides.pdf#page=21|S21]] [[COGS 101B Lecture 05 Slides.pdf#page=29|S29]] [[COGS 101B Lecture 05 Slides.pdf#page=37|S37]]).
- [ ] Explain the Chabris et al. load results and the Hyman et al. clown results ([[COGS 101B Lecture 05 Slides.pdf#page=33|S33]] [[COGS 101B Lecture 05 Slides.pdf#page=34|S34]]).
- [ ] Compare early and late selection and give the problems for Broadbent's model ([[COGS 101B Lecture 05 Slides.pdf#page=44|S44]] [[COGS 101B Lecture 05 Slides.pdf#page=46|S46]] [[COGS 101B Lecture 05 Slides.pdf#page=49|S49]] [[COGS 101B Lecture 05 Slides.pdf#page=50|S50]]).
- [ ] Explain perceptual load theory and why the easy task shows more distractor interference ([[COGS 101B Lecture 05 Slides.pdf#page=53|S53]] [[COGS 101B Lecture 05 Slides.pdf#page=55|S55]] [[COGS 101B Lecture 05 Slides.pdf#page=56|S56]]).
- [ ] Contrast domain-general with domain-specific learning, and statistical learning with pattern recognition ([[COGS 101B Lecture 05 Slides.pdf#page=5|S5]] [[COGS 101B Lecture 05 Slides.pdf#page=6|S6]]).
- [ ] Define pop out versus serial search, contextual cueing and schema ([[COGS 101B Lecture 05 Slides.pdf#page=63|S63]] [[COGS 101B Lecture 05 Slides.pdf#page=65|S65]] [[COGS 101B Lecture 05 Slides.pdf#page=67|S67]] [[COGS 101B Lecture 05 Slides.pdf#page=69|S69]]).
