# COGS 101B Lecture 05: Attention 1

## What this lecture is about

Attention is the mind's way of selecting some information and withdrawing from the rest, and it is needed because processing capacity is limited. It first finishes statistical learning, then defines attention and walks through demonstrations of how selective it is: dichotic listening, change blindness, inattentional blindness and the attentional blink. It then compares classic filter models of selection (early versus late) and resolves the debate with perceptual load theory. It ends with how attention is steered through space: the spotlight metaphor, pop-out versus serial search, and contextual cueing. ([[COGS 101B Lecture 05 Slides.pdf#page=8|S2.8]], [[COGS 101B Lecture 05 Slides.pdf#page=13|S2.13]], [[COGS 101B Lecture 05 Slides.pdf#page=52|S2.52]])

## Finishing statistical learning

Statistical learning is likely a response to all structured input, and it is probably a **domain-general learning mechanism**. ([[COGS 101B Lecture 05 Slides.pdf#page=5|S2.5]])

> [!definition]
> Domain-general learning mechanism: the idea that humans are born with mechanisms in the brain that exist to support and guide learning on a broad level, regardless of the type of information being learned, as opposed to domain-specific. ([[COGS 101B Lecture 05 Slides.pdf#page=5|S2.5]])

Infants show statistical learning in many domains, including vision (Kirkham, 2002). Shapes appear in a sequence where the transition probability is p = 1.0 within a pair and p = .33 across pair boundaries. Infants of 2, 5 and 8 months look longer at novel than at familiar sequences, so they have tracked the probabilities. Overall looking time falls as infants get older. ([[COGS 101B Lecture 05 Slides.pdf#page=4|S2.4]], [[COGS 101B Lecture 05 OneNote Notes.pdf#page=1|S1.1]])

> [!figure] Bar chart: Kirkham (2002) mean looking time by age
> A bar chart with familiar and novel bars at 2, 5 and 8 months; the novel bar is taller at every age, and bars shrink with age. The axis is mean looking time in seconds, and no values are printed on the bars. Beside it, a diagram of shapes in sequence shows p = 1.0 within each pair and p = .33 between pairs. ([[COGS 101B Lecture 05 Slides.pdf#page=4|S2.4]])

Two things are still debated: what types of information are tracked and why, and nature versus nurture (whether we are predisposed to extract some statistical structures and not others). ([[COGS 101B Lecture 05 Slides.pdf#page=5|S2.5]])

> [!warning] Common confusion
> Statistical learning is not pattern recognition. Statistical learning is the mechanism that facilitates detecting structures, patterns and regularities in the world. Pattern recognition is the process of matching information from a stimulus with (statistical) information from memory. ([[COGS 101B Lecture 05 Slides.pdf#page=6|S2.6]])

## What attention is and what it is for

> [!definition]
> Subjectively, attention is, in William James's words, "the taking possession by the mind, in clear and vivid form, of one out of what seem several simultaneously possible objects or trains of thought", and it "implies withdrawal from some things in order to deal effectively with others". Empirically, attention is a wide range of phenomena in which an identical stimulus is processed in different ways. ([[COGS 101B Lecture 05 Slides.pdf#page=8|S2.8]])

Attention serves four jobs ([[COGS 101B Lecture 05 Slides.pdf#page=9|S2.9]]):

1. Selecting relevant perceptual information.
2. Enhancing certain perceptual information.
3. Perceiving a coherent world, through feature binding.
4. Sustaining behavior, by selecting appropriate actions.

## Selecting relevant information

**Selective attention** is directing awareness to relevant stimuli while ignoring irrelevant stimuli. We "pay" attention because capacity is limited: in vision, the optic nerve carries an estimated 10^8 to 10^9 bits per second, far more than the brain can fully process and assimilate into conscious experience (C. Koch, 2004). ([[COGS 101B Lecture 05 Slides.pdf#page=13|S2.13]])

### Cocktail party effect and dichotic listening

The cocktail party effect is the ability to selectively attend to particular auditory input while filtering out other stimuli (Cherry, 1953). ([[COGS 101B Lecture 05 Slides.pdf#page=10|S2.10]])

In **dichotic listening**, participants wear headphones and hear a different input in each ear. They attend to one channel (the attended channel), ignore the other (the unattended channel) and **shadow** (repeat) the attended channel. ([[COGS 101B Lecture 05 Slides.pdf#page=11|S2.11]])

Participants shadow effectively but report remarkably little from the unattended channel, even when it switches to gibberish or Czech (Cherry, 1958). ([[COGS 101B Lecture 05 Slides.pdf#page=12|S2.12]])

What gets through depends on the level of the feature ([[COGS 101B Lecture 05 Slides.pdf#page=43|S2.43]]):

| Unattended ear | Features |
| --- | --- |
| Aware of (low level) | Non-speech sounds (clicks, buzzing); robotic vs. human voice; gender of the speaking voice [[COGS 101B Lecture 05 Slides.pdf#page=43\|S2.43]] |
| Unaware of (high level) | Semantics (meaning of the message); syntax (sentence vs. random words); language (English vs. Czech) [[COGS 101B Lecture 05 Slides.pdf#page=43\|S2.43]] |

### Change blindness

> [!definition]
> Change blindness: the inability to detect changes in a scene that you are looking directly at. Even if information is perceptually available, you need attention to be aware of it. ([[COGS 101B Lecture 05 Slides.pdf#page=21|S2.21]])

It produces the "illusion of memory": we think we perceive more of our world than we actually do (Levin & Simons, 1997). ([[COGS 101B Lecture 05 Slides.pdf#page=24|S2.24]]) Movie continuity errors are the real-world examples: Oceans 11, Aladdin, Ferris Bueller's Day Off and Harry Potter. ([[COGS 101B Lecture 05 Slides.pdf#page=25|S2.25]], [[COGS 101B Lecture 05 Slides.pdf#page=26|S2.26]], [[COGS 101B Lecture 05 Slides.pdf#page=27|S2.27]], [[COGS 101B Lecture 05 Slides.pdf#page=28|S2.28]])

During the demonstration you keep your eyes on the center of the screen, which is called covert attention. ([[COGS 101B Lecture 05 Slides.pdf#page=15|S2.15]])

### Inattentional blindness

> [!definition]
> Inattentional blindness: people fail to see what they are not expecting. ([[COGS 101B Lecture 05 Slides.pdf#page=29|S2.29]])

> [!warning] Common confusion
> Change blindness is missing a change in a scene you are looking at. Inattentional blindness is missing something unexpected because you are not expecting it. ([[COGS 101B Lecture 05 Slides.pdf#page=21|S2.21]], [[COGS 101B Lecture 05 Slides.pdf#page=29|S2.29]])

> [!figure] Photo stills: people passing basketballs with a person in a gorilla suit
> Three stills from a video show two teams of people passing basketballs near elevators, with a person in a dark costume walking through the scene. It illustrates failing to see an unexpected event. ([[COGS 101B Lecture 05 Slides.pdf#page=30|S2.30]])

The plus-sign study: participants judged whether the horizontal or vertical arm of a cross was longer. On the 6th trial the central fixation cross vanished or changed shape. Without warning about 89% failed to notice; with a prior warning failure dropped below 10%. ([[COGS 101B Lecture 05 OneNote Notes.pdf#page=2|S1.2]])

**A real-world case.** In 1995 Boston police officer Kenny Conley ran past a brutal assault while chasing a suspect and claimed he saw nothing. Jurors did not believe him and convicted him of perjury and obstruction of justice. The question posed is whether this was inattentional blindness. ([[COGS 101B Lecture 05 Slides.pdf#page=32|S2.32]])

**Chabris et al. (2011).** Subjects ran behind an experimenter who counted how many times he touched his head. A fight was staged 8 meters off the path, visible for about 15 seconds. The heavier the counting load, the fewer noticed the fight ([[COGS 101B Lecture 05 Slides.pdf#page=33|S2.33]]):

| Condition | Task | Noticed the fight |
| --- | --- | --- |
| Low-load | no counting | 72% |
| Medium-load | counting with either hand | 56% |
| High-load | counting with both hands | 42% |

**Hyman et al. (2010).** Subjects were interviewed after walking through a quad, first with a general question about anything unusual, then asked specifically whether they saw the clown (a unicycling clown). Percent who reported it, by walking condition ([[COGS 101B Lecture 05 Slides.pdf#page=34|S2.34]]):

| Question | Cell phone user (%) | Single (%) | Music player (%) | Pair (%) |
| --- | --- | --- | --- | --- |
| General question | 8.3 | 32.1 | 32.1 | 57.1 |
| Did you see the clown? | 25.0 | 51.3 | 60.7 | 71.4 |

Cell phone users were least likely to see the clown, and pairs most likely. ([[COGS 101B Lecture 05 Slides.pdf#page=34|S2.34]])

### Attentional blink

> [!definition]
> Attentional blink: the second of two targets cannot be detected or identified when it appears close in time to the first. It shows that attention is not selective only spatially, but also across time. ([[COGS 101B Lecture 05 Slides.pdf#page=37|S2.37]], [[COGS 101B Lecture 05 Slides.pdf#page=38|S2.38]])

The task has two parts: remember the identity of the letter in red, and search for the presence of an "X" among the letters shown. ([[COGS 101B Lecture 05 Slides.pdf#page=35|S2.35]]) The blink window is typically about 200 to 500 ms after the first target, in rapid serial visual presentation. ([[COGS 101B Lecture 05 OneNote Notes.pdf#page=2|S1.2]])

> [!figure] Illustration: fishing scene for the attentional blink
> Three panels over time show a fisherman catching a first fish (F1) and a second fish (F2) appearing right after, illustrating a second target being missed when it follows the first closely. ([[COGS 101B Lecture 05 Slides.pdf#page=38|S2.38]])

## Classic models of selective attention

The key question: how do people ignore distracting stimuli when they are trying to focus on a task? ([[COGS 101B Lecture 05 Slides.pdf#page=40|S2.40]]) **Bottleneck models** say we cannot consciously attend to all the sensory information available, so the flow of information is restricted from sensory information to attended information. ([[COGS 101B Lecture 05 Slides.pdf#page=41|S2.41]]) The debate is about *when* irrelevant information is filtered out. ([[COGS 101B Lecture 05 Slides.pdf#page=42|S2.42]])

### Broadbent's filter model

Broadbent's filter lets information through based on physical characteristics such as rate of speaking, pitch and accent. The unattended message is completely blocked at the filter, before higher-level processing. ([[COGS 101B Lecture 05 Slides.pdf#page=44|S2.44]])

```mermaid
flowchart LR
    A[Inputs: Attended Message, Unattended Message] --> B[Sensory Store]
    B --> C[Selective Filter: based on physical properties e.g. pitch, loudness]
    C -->|Bottleneck| D[Higher Level Processing]
    D --> E[Working Memory]
```
([[COGS 101B Lecture 05 Slides.pdf#page=44|S2.44]])

**The problem:** some semantic information gets through. Listeners hear their own name about 1/3 of the time (Moray, 1959), and often report coherent sentences combined from words in both streams (Wederburn, 1960). ([[COGS 101B Lecture 05 Slides.pdf#page=46|S2.46]])

### Treisman's attenuation model

Treisman's model keeps an early filter but makes it an **attenuating filter**: the unattended message is weakened rather than blocked. It then passes through a hierarchy of analyzers, and whether it is processed, and to what degree, depends on each item's threshold. ([[COGS 101B Lecture 05 OneNote Notes.pdf#page=3|S1.3]], [[COGS 101B Lecture 05 Slides.pdf#page=47|S2.47]]) Items with a low threshold, such as your own name or danger signals, activate easily, and so do contextually primed words. ([[COGS 101B Lecture 05 OneNote Notes.pdf#page=3|S1.3]])

> [!figure] Bar chart: signal strength needed to activate
> Three bars compare the signal strength needed for a word to activate: own name is lowest, "Boat" is in the middle and "Rutabaga" is highest. No numbers are printed. It shows why your own name breaks through an attenuated channel. ([[COGS 101B Lecture 05 Slides.pdf#page=47|S2.47]])

Broadbent and Treisman are both **early selection** models: the filter eliminates (or attenuates) before processing for meaning. ([[COGS 101B Lecture 05 Slides.pdf#page=47|S2.47]])

### Late selection and MacKay (1973)

**Late selection** models say all input receives relatively complete analysis and selection occurs afterward, either just before it reaches conscious awareness or after it reaches consciousness but is quickly forgotten. ([[COGS 101B Lecture 05 Slides.pdf#page=50|S2.50]])

The evidence is MacKay (1973). The attended ear hears "They were throwing stones at the bank," while the unattended ear hears either "River, stream, forest, water" or "Money, wealth, financial". The meaning of the ambiguous word is biased toward the unattended channel, so the unattended message was analyzed for meaning. This is a problem for early selection. ([[COGS 101B Lecture 05 Slides.pdf#page=48|S2.48]], [[COGS 101B Lecture 05 Slides.pdf#page=49|S2.49]])

| Model | Unattended information | Challenge |
| --- | --- | --- |
| Broadbent (early selection) | Completely blocked before semantic analysis | Semantic info gets through (own name; Moray, 1959) [[COGS 101B Lecture 05 OneNote Notes.pdf#page=3\|S1.3]] |
| Treisman (early selection) | Attenuated; passes if it exceeds an activation threshold | Explains low-threshold items (own name, danger signals) and primed words [[COGS 101B Lecture 05 OneNote Notes.pdf#page=3\|S1.3]] |
| Late selection (e.g., MacKay, 1973) | Fully analyzed for meaning, then rapidly forgotten or filtered before awareness | Biasing words in the unattended ear shaped interpretation of an ambiguous word without conscious recall [[COGS 101B Lecture 05 OneNote Notes.pdf#page=3\|S1.3]] |

([[COGS 101B Lecture 05 OneNote Notes.pdf#page=3|S1.3]])

The researchers who coined "inattentional blindness" claim that in the "double-dutch" video and the "plus sign study" observers literally fail to perceive anything, even while staring at the event. This view is most consistent with early selection. ([[COGS 101B Lecture 05 Slides.pdf#page=51|S2.51]], [[COGS 101B Lecture 05 OneNote Notes.pdf#page=3|S1.3]])

So which is it? Each hypothesis seems to capture part of the truth, and newer theories inadvertently resolve this, though much is still debated. ([[COGS 101B Lecture 05 Slides.pdf#page=52|S2.52]])

## Perceptual load theory (Lavie & Tsal, 1994)

Perceptual load theory describes flexible allocation of a limited resource. Attentional resources are limited in capacity, and task-relevant stimuli are processed first, then task-irrelevant stimuli, until all resources are used up. ([[COGS 101B Lecture 05 Slides.pdf#page=53|S2.53]], [[COGS 101B Lecture 05 Slides.pdf#page=54|S2.54]])

> [!definition]
> Processing capacity: the amount of information people can process (limited). Perceptual load: low-load tasks are easy and high-load tasks are hard. ([[COGS 101B Lecture 05 Slides.pdf#page=54|S2.54]])

The consequence is the key exam idea ([[COGS 101B Lecture 05 Slides.pdf#page=56|S2.56]]):

- **Easy (low-load) task:** resources are available to process the task-irrelevant stimulus, so it gets processed and slows down responding. ([[COGS 101B Lecture 05 Slides.pdf#page=56|S2.56]])
- **Hard (high-load) task:** no resources remain to process other stimuli, so irrelevant stimuli are not processed and have little effect on task performance. ([[COGS 101B Lecture 05 Slides.pdf#page=56|S2.56]])

In the experiment, participants indicate whether an "X" or "N" is present. Response slows more for easy tasks when an irrelevant distractor is added (Foster & Lavie, 2008). ([[COGS 101B Lecture 05 Slides.pdf#page=55|S2.55]])

> [!figure] Bar charts: response time for easy and hard search with and without a distractor
> Two bar charts plot reaction time (RT, msec) for Easy and Hard letter-search displays. Without a distractor the Hard bar is much higher than the Easy bar. With a distractor image added, the Easy bar rises noticeably, while the Hard bar barely changes. No values are printed on the bars; the RT axis runs 400 to 800 msec. ([[COGS 101B Lecture 05 Slides.pdf#page=55|S2.55]])

> [!figure] Diagram: circles showing perceptual capacity used
> Two circles represent total capacity. In the low-load circle the primary task fills only the bottom part and the rest is labeled remaining perceptual capacity. In the high-load circle the task fills it entirely: no perceptual capacity remains. ([[COGS 101B Lecture 05 Slides.pdf#page=54|S2.54]])

> [!warning] Common confusion
> A distractor hurts more in the easy task, not the hard one. Easy tasks leave spare capacity that spills onto the distractor. ([[COGS 101B Lecture 05 Slides.pdf#page=56|S2.56]])

## Spotlight metaphor, search and contextual cueing

Spatial attention has been compared to a spotlight beam that can "shine" anywhere in the visual field. The question is how we decide where to shine it. ([[COGS 101B Lecture 05 Slides.pdf#page=60|S2.60]], [[COGS 101B Lecture 05 Slides.pdf#page=62|S2.62]])

- **Parallel search (pop out, visual capture):** a unique target among homogeneous distractors (e.g., find the vertical red bar) captures attention in a bottom-up fashion, because everything is analyzed in parallel. ([[COGS 101B Lecture 05 Slides.pdf#page=63|S2.63]])
- **Serial search:** often bottom-up cues are too numerous to be useful, so you shine the beam on one object and then the next until you find what you are looking for. ([[COGS 101B Lecture 05 Slides.pdf#page=65|S2.65]])

**Contextual cueing** is the idea that context constrains where objects are in a scene. We are sensitive to statistical regularities in the environment, which helps us decide where to look implicitly (Chun, 2000). ([[COGS 101B Lecture 05 Slides.pdf#page=67|S2.67]])

> [!figure] Painting and eye-movement trace: context guides eye movements
> A painting of a room is shown with the tangle of eye-movement paths recorded while viewing it; the paths cluster on the faces, regions of likely interest. ([[COGS 101B Lecture 05 Slides.pdf#page=68|S2.68]])

> [!definition]
> Schema: a cognitive framework or concept that helps organize and interpret information (e.g., what items are likely to be in a kitchen or an office). Schemas may help form internal "saliency maps" that guide attention to the right place. ([[COGS 101B Lecture 05 Slides.pdf#page=69|S2.69]])

Kitchen context facilitates identification of an appropriate object compared with a visually similar object (Palmer, 1975), and objects that violate positional constraints (a fire hydrant in an odd location) are harder to detect. ([[COGS 101B Lecture 05 Slides.pdf#page=70|S2.70]], [[COGS 101B Lecture 05 Slides.pdf#page=71|S2.71]])

## Know for the exam

- [ ] Define statistical learning, a domain-general learning mechanism, and pattern recognition, and tell them apart. ([[COGS 101B Lecture 05 Slides.pdf#page=5|S2.5]], [[COGS 101B Lecture 05 Slides.pdf#page=6|S2.6]])
- [ ] Describe the Kirkham (2002) result: longer looking at novel sequences at 2, 5 and 8 months. ([[COGS 101B Lecture 05 Slides.pdf#page=4|S2.4]])
- [ ] Give James's subjective and the empirical definitions of attention, and the four functions of attention. ([[COGS 101B Lecture 05 Slides.pdf#page=8|S2.8]], [[COGS 101B Lecture 05 Slides.pdf#page=9|S2.9]])
- [ ] Explain dichotic listening and shadowing, and which features of the unattended ear are noticed (low level) or missed (high level). ([[COGS 101B Lecture 05 Slides.pdf#page=43|S2.43]])
- [ ] Distinguish change blindness, inattentional blindness and the attentional blink, with examples. ([[COGS 101B Lecture 05 Slides.pdf#page=21|S2.21]], [[COGS 101B Lecture 05 Slides.pdf#page=29|S2.29]], [[COGS 101B Lecture 05 Slides.pdf#page=38|S2.38]])
- [ ] Recall the Chabris (72%, 56%, 42%) and Hyman results. ([[COGS 101B Lecture 05 Slides.pdf#page=33|S2.33]], [[COGS 101B Lecture 05 Slides.pdf#page=34|S2.34]])
- [ ] Compare Broadbent, Treisman and late selection, with the problem each faces and MacKay's evidence. ([[COGS 101B Lecture 05 OneNote Notes.pdf#page=3|S1.3]])
- [ ] Explain perceptual load theory: why a distractor slows an easy task but not a hard one. ([[COGS 101B Lecture 05 Slides.pdf#page=56|S2.56]])
- [ ] Contrast pop-out (parallel) with serial search, and explain contextual cueing and schemas. ([[COGS 101B Lecture 05 Slides.pdf#page=63|S2.63]], [[COGS 101B Lecture 05 Slides.pdf#page=65|S2.65]], [[COGS 101B Lecture 05 Slides.pdf#page=69|S2.69]])
