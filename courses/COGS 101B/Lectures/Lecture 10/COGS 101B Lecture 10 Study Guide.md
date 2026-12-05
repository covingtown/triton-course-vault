# COGS 101B Lecture 10: Encoding & Retrieval

## What this lecture is about

How well you remember something depends on what you do when you take it in (encoding) and on how well the moment of recall matches that moment of learning (retrieval). Study-relevant encoding procedures come first, then the principle that retrieval works best when conditions match encoding, and finally consolidation, the process that turns a fragile new memory into a lasting one. ([[COGS 101B Lecture 10 Slides.pdf#page=1|S1]], [[COGS 101B Lecture 10 Slides.pdf#page=20|S20]], [[COGS 101B Lecture 10 Slides.pdf#page=29|S29]], [[COGS 101B Lecture 10 Slides.pdf#page=30|S30]])

Memory itself is "the means by which we retain and draw on our past experiences to use information in the present" (Tulving, 2000). It has four parts: encoding (getting information into the system), storage (keeping it), retrieval (extracting it) and forgetting (information no longer accessible, or perhaps no longer stored). ([[COGS 101B Lecture 10 Slides.pdf#page=29|S29]])

## Levels of processing

Memory depends on the depth of processing an item receives (Craik & Lockhart, 1972). ([[COGS 101B Lecture 10 Slides.pdf#page=3|S3]])

> [!definition]
> **Shallow processing** involves little attention to meaning. **Deep processing** involves attention to meaning and relating the item to something else. ([[COGS 101B Lecture 10 Slides.pdf#page=3|S3]])

Levels of processing was later refined with the idea of encoding specificity, covered below. ([[COGS 101B Lecture 10 Slides.pdf#page=3|S3]])

## Encoding procedures that enhance retrieval

Several procedures have been shown to improve later retrieval. They fall into three families: create connections, active creation, and organization. ([[COGS 101B Lecture 10 Slides.pdf#page=4|S4]])

```mermaid
flowchart TD
    A[FACTORS THAT AID ENCODING] --> B[Create connections]
    A --> C[Active creation]
    A --> D[Organization]
    B --> B1["Imagery (tree-boat)"]
    B --> B2["Link to self (self-reference effect)"]
    C --> C1[Generate information]
    C --> C2[Testing]
    D --> D1["Recall by groups (spontaneous grouping of fruits, etc.)"]
    D --> D2["Present in an organized way ('tree' experiment)"]
    D --> D3["Meaningful framework (balloon experiment)"]
```
([[COGS 101B Lecture 10 Slides.pdf#page=4|S4]])

### Create connections

**Forming visual images.** In paired associate learning, a list of word pairs is presented and the subject must remember which word was paired with a test word. ([[COGS 101B Lecture 10 Slides.pdf#page=5|S5]]) When subjects formed an image linking the two words (the tree-boat example), they recalled more than a group that simply repeated the pair "Boat-tree" (Bower & Winzenz, 1970). ([[COGS 101B Lecture 10 Slides.pdf#page=6|S6]])

> [!figure] Bar chart: percent correct recall, repetition group vs. imagery group
> Two bars, with percent correct recall on the axis: the imagery group's bar is far higher than the repetition group's bar (which repeated "Boat-tree" three times). No values are printed on the bars. The point is that an image connecting the pair beats rote repetition. ([[COGS 101B Lecture 10 Slides.pdf#page=6|S6]])

**Self-reference effect.** Memory is better if you relate the information to yourself (Rogers et al., 1977). People answered one of four questions about a word: whether it was printed in small case (physical characteristics), whether it rhymes with a given word, whether it means the same as a given word, or whether it describes you (self-reference). ([[COGS 101B Lecture 10 Slides.pdf#page=7|S7]]) The proportion of "yes" responses later recalled rose across the four questions, and self-reference was highest. ([[COGS 101B Lecture 10 Slides.pdf#page=7|S7]])

```mermaid
xychart-beta
    title "Proportion yes responses recalled"
    x-axis ["Size", "Rhyme", "Meaning", "Describes you?"]
    y-axis "Proportion yes responses recalled" 0 --> 0.5
    bar [0.05, 0.08, 0.14, 0.30]
```
([[COGS 101B Lecture 10 Slides.pdf#page=7|S7]])

This is levels of processing in action: size is shallow, meaning is deeper, and tying the word to yourself does best. ([[COGS 101B Lecture 10 Slides.pdf#page=3|S3]], [[COGS 101B Lecture 10 Slides.pdf#page=7|S7]])

**Survival processing.** James Nairne (2010) proposes that memory is best understood by its survival function: through evolution, memory was shaped to increase the ability to survive in the wild, so we should remember words related to survival better. ([[COGS 101B Lecture 10 Slides.pdf#page=8|S8]]) Subjects saw a list of words under different conditions. Condition 1 was counting the number of vowels. Condition 2 was judging how useful the word would be if you were stranded in the grasslands of a foreign land without any basic survival materials. ([[COGS 101B Lecture 10 Slides.pdf#page=8|S8]])

The class was asked to find flaws in this design and name an effect already learned that could explain the result, and to say how to improve the study. ([[COGS 101B Lecture 10 Slides.pdf#page=9|S9]]) A third condition adds a modern-world version: stranded in a foreign city, how useful the word would be to defend against an attacker. ([[COGS 101B Lecture 10 Slides.pdf#page=10|S10]])

> [!figure] Bar chart: proportion correct recall, ancestral vs. modern
> Two bars with error bars, "Ancestral" (the grassland scenario) and "Modern" (the foreign-city scenario). Ancestral is higher than Modern. No values are printed on the bars. ([[COGS 101B Lecture 10 Slides.pdf#page=10|S10]])

### Active creation

**Generation effect.** Generating information leads to better memory than reading it, a 28% improvement. Reading "King-crown", "horse-saddle", "Lamp-shade" is worse than completing "King-cr____", "horse-sa____", "Lamp-sh____". ([[COGS 101B Lecture 10 Slides.pdf#page=12|S12]])

**Retrieval practice and the testing effect.** Retrieval practice is practice getting information out of memory. The testing effect is the enhanced performance that results from it (Carrier & Pashler, 1992; Roediger & Karpicke, 2006). ([[COGS 101B Lecture 10 Slides.pdf#page=13|S13]])

The experiment: everyone reads a passage for 7 minutes and then solves math problems for 2 minutes. The testing group then takes a recall test; the rereading group rereads the passage. After a delay of 5 minutes, 2 days or 1 week, both groups take a recall test. ([[COGS 101B Lecture 10 Slides.pdf#page=14|S14]])

```mermaid
flowchart LR
    A["Read passage (7 minutes)"] --> B["Solve math problems (2 minutes)"]
    B --> C["Testing group: Take recall test"]
    B --> D["Rereading group: Reread passage"]
    C --> E["Delay (5 minutes, 2 days, or 1 week)"]
    D --> F["Delay (5 minutes, 2 days, or 1 week)"]
    E --> G["Testing group: Take recall test"]
    F --> H["Rereading group: Take recall test"]
```
([[COGS 101B Lecture 10 Slides.pdf#page=14|S14]])

> [!figure] Bar chart: proportion of idea units recalled by delay, rereading vs. testing
> Grouped bars at 5 minutes, 2 days and 1 week. At 5 minutes rereading is higher than testing, but at 2 days and at 1 week testing is clearly higher. Rereading falls steeply with delay; testing falls less. No values are printed. ([[COGS 101B Lecture 10 Slides.pdf#page=14|S14]])

Rereading looks fine right away, but the benefit of testing shows up after a delay. ([[COGS 101B Lecture 10 Slides.pdf#page=14|S14]])

**Spacing effect.** Memory is better when encoding attempts are broken into shorter sessions. Eight half-hour sessions are best, four one-hour sessions are in the middle, and one 4-hour block is worst. ([[COGS 101B Lecture 10 Slides.pdf#page=15|S15]])

> [!figure] Schematic: three ways to spread the same study time
> Three rows of blocks: eight blocks of 1/2 hour labeled "(Best)", four blocks of 1 hour in the middle, and one 4-hour block labeled "(Worst)". ([[COGS 101B Lecture 10 Slides.pdf#page=15|S15]])

### Organization

**Organized vs. random.** People who studied trees (hierarchies) of minerals organized into categories recalled 73 words, versus 21 words when the same words were studied in random order (Bower et al., 1969). ([[COGS 101B Lecture 10 Slides.pdf#page=17|S17]])

```mermaid
flowchart TD
    M[Minerals] --> Me[Metals]
    M --> St[Stones]
    Me --> R[Rare]
    Me --> Co[Common]
    Me --> Al[Alloys]
    St --> P[Precious]
    St --> Ma[Masonry]
    R --> R1["Platinum, Sliver, Gold"]
    Co --> C1["Aluminum, Copper, Lead, Iron"]
    Al --> A1["Bronze, Steel, Brass"]
    P --> P1["Sapphire, Emerald, Diamond, Ruby"]
    Ma --> M1["Limestone, Granite, Marble, Slate"]
```
([[COGS 101B Lecture 10 Slides.pdf#page=17|S17]])

**Preventing organization.** In the balloon passage (Bransford & Johnson, 1972), the text ("If the balloons popped, the sound wouldn't be able to carry since everything would be too far away from the correct floor...") makes little sense without a framework. ([[COGS 101B Lecture 10 Slides.pdf#page=18|S18]]) Seeing the picture before the passage let people remember twice as much as never seeing it or seeing it after. ([[COGS 101B Lecture 10 Slides.pdf#page=19|S19]])

> [!figure] Drawing: the balloon scene
> A line drawing of a figure with a guitar below a building, with a bundle of balloons carrying a wire up toward a window. It supplies the framework that makes the passage understandable. ([[COGS 101B Lecture 10 Slides.pdf#page=19|S19]])

## Matching encoding and retrieval

Memory performance is best when conditions at retrieval match conditions at encoding. Three versions: transfer-appropriate processing, encoding specificity and state-dependent memory. ([[COGS 101B Lecture 10 Slides.pdf#page=20|S20]])

### Transfer-appropriate processing

Better performance occurs when the type of processing (cognitive task) at encoding matches the processing at retrieval (Morris et al., 1977). ([[COGS 101B Lecture 10 Slides.pdf#page=23|S23]]) At encoding, subjects either filled a sentence blank ("The ________ fell from the sky", meaning) or a rhyme blank ("________ rhymes with pain") for the word "Rain". ([[COGS 101B Lecture 10 Slides.pdf#page=21|S21]], [[COGS 101B Lecture 10 Slides.pdf#page=23|S23]])

| Encoding task | Retrieval task | Result |
| --- | --- | --- |
| meaning | meaning ("Did the word fit in the sentence?") | 33% |
| rhyming | rhyming ("Did the word rhyme with the word shown?") | 49% |

([[COGS 101B Lecture 10 Slides.pdf#page=23\|S23]])

Two arrows run from the rhyming encoding task: one to the meaning retrieval task (33%) and one to the rhyming retrieval task (49%). ([[COGS 101B Lecture 10 Slides.pdf#page=23|S23]])

> [!warning] Common confusion
> Because deep (meaning) processing helps memory, you might expect the meaning condition to do better, and the discussion question on [[COGS 101B Lecture 10 Slides.pdf#page=22|S22]] asks exactly this. Transfer-appropriate processing adds that performance depends on whether the type of processing at retrieval matches the type at encoding. ([[COGS 101B Lecture 10 Slides.pdf#page=3|S3]], [[COGS 101B Lecture 10 Slides.pdf#page=22|S22]], [[COGS 101B Lecture 10 Slides.pdf#page=23|S23]])

### Encoding specificity

We encode information along with its context. Context acts as a **retrieval cue**: anything associated with encoding that later helps us "find" information out of memory. **Encoding specificity**: memory is best when the context at encoding matches the context at retrieval (e.g., Godden & Baddeley, 1974). ([[COGS 101B Lecture 10 Slides.pdf#page=25|S25]])

Grant et al. (1998) tested this with noise and quiet. ([[COGS 101B Lecture 10 Slides.pdf#page=25|S25]])

| Encoded in | Tested in | Score |
| --- | --- | --- |
| Noise | Noise | 6.5 |
| Noise | Quiet | 5.5 |
| Quiet | Noise | 4.8 |
| Quiet | Quiet | 6.8 |

([[COGS 101B Lecture 10 Slides.pdf#page=25\|S25]])

Matching conditions (noise-noise, quiet-quiet) give the highest scores.

### State-dependent memory

Memory performance is better when the internal state at encoding matches the internal state at retrieval (Eich & Metcalfe, 1989; Weingartner et al., 1976). ([[COGS 101B Lecture 10 Slides.pdf#page=26|S26]])

| Encoded in | Tested in | Score |
| --- | --- | --- |
| Sad | Sad | 32 |
| Sad | Happy | 16 |
| Happy | Sad | 16 |
| Happy | Happy | 25 |

([[COGS 101B Lecture 10 Slides.pdf#page=26\|S26]])

The same pattern holds for being drunk or sober: the bolded (best) cells are drunk-drunk and sober-sober. ([[COGS 101B Lecture 10 Slides.pdf#page=26|S26]])

## Putting it together: advice for a struggling student

The class was asked to give at least three study suggestions based on today's research, using the factors-that-aid-encoding tree as a prompt. ([[COGS 101B Lecture 10 Slides.pdf#page=27|S27]], [[COGS 101B Lecture 10 Slides.pdf#page=28|S28]]) Drawing on the tree, one possible set of suggestions (a synthesis, not given on the slides): form images and link material to yourself, generate and test yourself rather than reread, space your study sessions, organize the material, and (from the matching principle) study under conditions like the test. ([[COGS 101B Lecture 10 Slides.pdf#page=4|S4]], [[COGS 101B Lecture 10 Slides.pdf#page=15|S15]], [[COGS 101B Lecture 10 Slides.pdf#page=20|S20]])

## Memory consolidation

New memories are fragile and easily disrupted. **Memory consolidation** is the process that transforms new memories from a fragile state, in which they can be disrupted, to a more permanent state, in which they are resistant to disruption. ([[COGS 101B Lecture 10 Slides.pdf#page=30|S30]])

| Type | What changes | Timescale |
| --- | --- | --- |
| Synaptic consolidation | structural changes at the synaptic level | minutes or hours |
| System consolidation | gradual reorganization of neural circuits | months or years |

([[COGS 101B Lecture 10 Slides.pdf#page=30\|S30]])

### Synaptic consolidation

Donald Hebb (1948) proposed that learning and memory are represented by physiological changes at the synapse. Repeated activity can strengthen the synapse, causing structural changes and increased transmitter release. This results in **long-term potentiation**: increased firing of neurons after repeated stimulus presentation (Bliss & Lomo, 1973). ([[COGS 101B Lecture 10 Slides.pdf#page=31|S31]])

### System consolidation and the hippocampus

The question is what part the hippocampus plays. Two models answer it: the standard model and the multiple trace model. ([[COGS 101B Lecture 10 Slides.pdf#page=32|S32]])

**Standard model.** The hippocampus is strongly activated when memories first form and less involved as memories are consolidated; eventually connections between cortical areas themselves are sufficient. ([[COGS 101B Lecture 10 Slides.pdf#page=36|S36]]) The model is built up in steps. ([[COGS 101B Lecture 10 Slides.pdf#page=33|S33]])

> [!figure] Diagram: standard model of consolidation in three steps
> Step one: three cortex areas (gray boxes with dots) sit above a hippocampus box. Step two: **reactivation**, in which the hippocampus replays the activity associated with a memory, shown as red lines from hippocampal units to the cortical dots. Step three: red lines connect the cortical dots directly, while the hippocampal connections are drawn thin, meaning cortical areas now connect to each other. ([[COGS 101B Lecture 10 Slides.pdf#page=33|S33]], [[COGS 101B Lecture 10 Slides.pdf#page=34|S34]], [[COGS 101B Lecture 10 Slides.pdf#page=35|S35]])

**Multiple trace model.** The hippocampus is involved in retrieval of episodic memories even if they originated long ago (Nadel & Moskovitch, 1977). Photos of people from age 5 activate the hippocampus (Gigoa et al., 2004). The hippocampal response does change over time (Viskontas et al., 2009), but only for stimuli that have lost their episodic character. ([[COGS 101B Lecture 10 Slides.pdf#page=38|S38]])

> [!warning] Common confusion
> Both models answer the system consolidation question about the hippocampus ([[COGS 101B Lecture 10 Slides.pdf#page=32|S32]]). In the standard model the hippocampus is less involved as memories consolidate; in the multiple trace model it stays involved in retrieving episodic memories, even old ones. ([[COGS 101B Lecture 10 Slides.pdf#page=36|S36]], [[COGS 101B Lecture 10 Slides.pdf#page=38|S38]])

## Know for the exam

- [ ] Define levels of processing, shallow vs. deep processing. ([[COGS 101B Lecture 10 Slides.pdf#page=3|S3]])
- [ ] Name the three families of encoding aids (create connections, active creation, organization) and their members (imagery, self-reference, generation, testing, and the organization variants). ([[COGS 101B Lecture 10 Slides.pdf#page=4|S4]])
- [ ] Define paired associate learning and explain the imagery result. ([[COGS 101B Lecture 10 Slides.pdf#page=5|S5]], [[COGS 101B Lecture 10 Slides.pdf#page=6|S6]])
- [ ] Explain the self-reference effect and its ordering (size 0.05, rhyme 0.08, meaning 0.14, describes you 0.30). ([[COGS 101B Lecture 10 Slides.pdf#page=7|S7]])
- [ ] Describe Nairne's survival-processing idea and critique its design. ([[COGS 101B Lecture 10 Slides.pdf#page=8|S8]], [[COGS 101B Lecture 10 Slides.pdf#page=9|S9]], [[COGS 101B Lecture 10 Slides.pdf#page=10|S10]])
- [ ] Define the generation effect, testing effect and spacing effect, with examples. ([[COGS 101B Lecture 10 Slides.pdf#page=12|S12]], [[COGS 101B Lecture 10 Slides.pdf#page=13|S13]], [[COGS 101B Lecture 10 Slides.pdf#page=14|S14]], [[COGS 101B Lecture 10 Slides.pdf#page=15|S15]])
- [ ] Explain organization using the tree experiment (73 vs. 21) and the balloon passage. ([[COGS 101B Lecture 10 Slides.pdf#page=17|S17]], [[COGS 101B Lecture 10 Slides.pdf#page=19|S19]])
- [ ] Define transfer-appropriate processing, encoding specificity, retrieval cue and state-dependent memory, with their data. ([[COGS 101B Lecture 10 Slides.pdf#page=23|S23]], [[COGS 101B Lecture 10 Slides.pdf#page=25|S25]], [[COGS 101B Lecture 10 Slides.pdf#page=26|S26]])
- [ ] Define memory consolidation, synaptic vs. system consolidation, long-term potentiation. ([[COGS 101B Lecture 10 Slides.pdf#page=30|S30]], [[COGS 101B Lecture 10 Slides.pdf#page=31|S31]])
- [ ] Compare the standard model and the multiple trace model, including reactivation. ([[COGS 101B Lecture 10 Slides.pdf#page=34|S34]], [[COGS 101B Lecture 10 Slides.pdf#page=36|S36]], [[COGS 101B Lecture 10 Slides.pdf#page=38|S38]])
