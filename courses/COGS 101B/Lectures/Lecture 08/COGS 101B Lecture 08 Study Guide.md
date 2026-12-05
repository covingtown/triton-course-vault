# COGS 101B Lecture 08: Short Term Memory & Working Memory

## What this lecture is about

Short-term memory is the stage after sensory memory where you hold a small amount of information actively in mind ([[COGS 101B Lecture 08 Slides.pdf#page=4|S2.4]]). Today it is treated as the storage side of a larger system, working memory, which also manipulates what it holds ([[COGS 101B Lecture 08 Slides.pdf#page=5|S2.5]]). You learn how big that store is (and why "how big" has no single answer), then Baddeley's model of working memory, with the experiments that justify each of its parts, and finally where working memory lives in the brain and whether stimulant drugs boost it ([[COGS 101B Lecture 08 Slides.pdf#page=51|S2.51]], [[COGS 101B Lecture 08 Slides.pdf#page=53|S2.53]]).

## Where short-term memory sits

Memory is drawn as a pipeline: sensory memory, then working memory, then long-term memory. Perception feeds sensory memory, attention moves information on to working memory, encoding moves it into long-term storage, and retrieval brings it back ([[COGS 101B Lecture 08 Slides.pdf#page=4|S2.4]]).

```mermaid
flowchart LR
    P[Perception] --> SM[Sensory Memory]
    SM -->|Attention| WM[Working Memory / Short Term Memory]
    WM -->|Encoding| LTM[Long Term Memory]
    LTM -->|Retrieval| WM
    SM -.->|Forgetting| F1[Unattended information is lost]
    WM -.->|Forgetting| F2["Unrehearsed" information is lost]
    LTM -.->|Forgetting| F3[Info can become inaccessible]
```

([[COGS 101B Lecture 08 Slides.pdf#page=4|S2.4]])

Each stage loses information in its own way: unattended information drops out of sensory memory, unrehearsed information drops out of working memory, and information in long-term storage can become inaccessible ([[COGS 101B Lecture 08 Slides.pdf#page=4|S2.4]]).

> [!definition]
> **Short-term memory:** information you hold actively in mind on a moment-to-moment basis. The term is used for tasks that involve simple retention of a small amount of information after a short delay. **Working memory:** a "mental work space" that temporarily stores and manipulates information so you can perform complex activities. ([[COGS 101B Lecture 08 Slides.pdf#page=5|S2.5]])

The difference is storing versus storing plus manipulating. A forward digit span only asks you to retain; a complex span task (operation span, reading span, mental arithmetic) forces you to process and store at once ([[COGS 101B Lecture 08 OneNote Notes.pdf#page=1|S1.1]]).

### Working memory in action: 43 × 6 in your head

Doing 43 × 6 mentally shows storage and manipulation together ([[COGS 101B Lecture 08 Slides.pdf#page=17|S2.17]]):

1. Visualize 43 × 6.
2. Multiply 3 × 6.
3. Hold 8 in memory, while carrying over the 1 to the 4.
4. Multiply 6 × 4 = 24.
5. Add the carried 1 to 24.
6. Place the result 25 next to the 8.
7. Obtain the answer 258.

Step 3 holds the 8 in memory while the carry is processed ([[COGS 101B Lecture 08 Slides.pdf#page=17|S2.17]]).

## How much can short-term memory hold?

### Digit span, 7 plus or minus 2, and chunking

Digit span is the maximum number of sequentially presented digits you can reliably recall in the correct order. Memory span generalizes this to the maximum number of items you can remember after a single presentation ([[COGS 101B Lecture 08 Slides.pdf#page=7|S2.7]]). The classic result is "the magic number seven, plus or minus two" ([[COGS 101B Lecture 08 Slides.pdf#page=7|S2.7]]), credited to Miller (1956) ([[COGS 101B Lecture 08 OneNote Notes.pdf#page=2|S1.2]]). (Spelled "Milner" in the deck.)

The later update is that the limit is a number of chunks, not a number of items. Chunking combines small units into meaningful units, drawing on long-term memory ([[COGS 101B Lecture 08 Slides.pdf#page=8|S2.8]]).

> [!example] Worked example
> PBSADHDUFONBAMTV is 16 letters, far past a span of about 7. Grouped as PBS ADHD UFO NBA MTV, it is 5 chunks, which fits. The groups are meaningful because you already know them from long-term memory. ([[COGS 101B Lecture 08 Slides.pdf#page=9|S2.9]])

### Visual short-term memory: change detection (Luck & Vogel, 1997)

Visual paradigms such as change detection give higher capacity estimates ([[COGS 101B Lecture 08 Slides.pdf#page=10|S2.10]]). On each trial a display of coloured squares flashes, a blank delay follows, and a second display appears. You say "same or different" ([[COGS 101B Lecture 08 Slides.pdf#page=12|S2.12]]).

```mermaid
flowchart LR
    A["First display (100 ms)"] --> B["Blank delay (900 ms)"] --> C["Second display (2,000 ms): same or different?"]
```

([[COGS 101B Lecture 08 Slides.pdf#page=12|S2.12]])

> [!figure] Line graph: percent correct against number of squares
> Percent correct (axis from 50 to 100) falls as the number of squares rises from 1 to 12. Performance is nearly perfect for arrays of 1-3 items, then declines systematically as set size increases from 4-12 items. No values are printed, so none are given here. ([[COGS 101B Lecture 08 Slides.pdf#page=12|S2.12]])

Luck and Vogel concluded that about 4 items is the capacity limit of visual short-term memory ([[COGS 101B Lecture 08 Slides.pdf#page=12|S2.12]]).

### Capacity depends on information, not only item count (Alvarez & Cavanagh, 2004)

Capacity is limited by the amount of information, not just the number of items. The analogy is the size of pictures a flash drive can store: a few big files or many small ones. Using change detection, the number of items remembered depends on complexity ([[COGS 101B Lecture 08 Slides.pdf#page=13|S2.13]]). Four stimulus types were tested: coloured squares, Chinese characters, random polygons and shaded cubes ([[COGS 101B Lecture 08 Slides.pdf#page=13|S2.13]]). Printed capacities:

| Stimulus | Capacity (objects) |
| --- | --- |
| Colored squares | 4.4 |
| Chinese characters | 2.8 |
| Random polygons | 2.0 |
| Shaded cubes | 1.6 |

([[COGS 101B Lecture 08 OneNote Notes.pdf#page=2|S1.2]]; the values 4.4, 2.8, 2.0 and 1.6 also label the plot on [[COGS 101B Lecture 08 Slides.pdf#page=14|S2.14]])

> [!figure] Scatterplot: search rate against inverse threshold
> Each stimulus type is a point on a line (y = 568.6x - 71.8). Points are labelled with capacities (1.6 for the cube, 2.0, 2.8, 2.6, 3.7 and 4.4); more complex objects sit higher on the search-rate axis and have lower capacity. ([[COGS 101B Lecture 08 Slides.pdf#page=14|S2.14]])

There is still an upper bound on items: capacity cannot get beyond about 4 ([[COGS 101B Lecture 08 Slides.pdf#page=14|S2.14]]). So visual capacity has two limits at once, a ceiling on the number of items and a limit on total information.

### Reconciling 9 squares with 4 items (pattern span)

Participants in a pattern-completion task could complete patterns averaging 9 shaded squares, well above Luck and Vogel's ~4 for non-verbal stimuli ([[COGS 101B Lecture 08 Slides.pdf#page=38|S2.38]]). The reconciliation: participants chunk adjacent filled cells into recognizable sub-shapes, so 9 squares are fewer chunks ([[COGS 101B Lecture 08 OneNote Notes.pdf#page=2|S1.2]]). This is the same logic as PBS ADHD UFO NBA MTV.

> [!warning] Common confusion
> A span of about 7 and a visual limit of about 4 don't conflict. Capacity is counted in chunks, and capacity also depends on how much information each item carries ([[COGS 101B Lecture 08 Slides.pdf#page=8|S2.8]], [[COGS 101B Lecture 08 Slides.pdf#page=13|S2.13]]).

## Baddeley's model of working memory

Baddeley's model integrates a large number of research findings and has evolved since it was first proposed in 1974. A guiding line: all models are wrong, some are useful ([[COGS 101B Lecture 08 Slides.pdf#page=19|S2.19]]). It replaced a single short-term buffer with a central controller plus specialized subsystems ([[COGS 101B Lecture 08 OneNote Notes.pdf#page=2|S1.2]]).

```mermaid
flowchart TB
    CE((Central Executive))
    VS[Visuospatial Sketchpad]
    EB[Episodic Buffer]
    PL[Phonological Loop]
    CE <--> VS
    CE <--> EB
    CE <--> PL
    VS <--> EB
    EB <--> PL
    VS <--> VSem[Visual Semantics]
    EB <--> Ev[Events]
    PL <--> La[Language]
```

The central executive does active processing and manipulation. The three boxes below it provide short-term storage. Visual semantics, events and language belong to long-term storage ([[COGS 101B Lecture 08 Slides.pdf#page=25|S2.25]]).

| Component | Job |
| --- | --- |
| Central executive | Sets goals, sequences thoughts and actions, actively manipulates information in the subsidiary systems. Functionally the same as executive control (task-general attention). ([[COGS 101B Lecture 08 Slides.pdf#page=24\|S2.24]]) |
| Visuospatial sketchpad | Holds visual and spatial information ([[COGS 101B Lecture 08 Slides.pdf#page=23\|S2.23]]) |
| Phonological loop | Stores verbal and auditory information; articulatory rehearsal keeps it from decaying ([[COGS 101B Lecture 08 Slides.pdf#page=23\|S2.23]]) |
| Episodic buffer | Stores information in a multi-dimensional code; temporary interface between the other subsidiary systems ([[COGS 101B Lecture 08 Slides.pdf#page=23\|S2.23]]) |

The episodic buffer is a limited capacity system that provides temporary storage in a multimodal code and binds information from the subsidiary systems and from long-term memory into a unitary episodic representation ([[COGS 101B Lecture 08 Slides.pdf#page=20|S2.20]]). The subsidiary systems are also called "slave" systems ([[COGS 101B Lecture 08 Slides.pdf#page=21|S2.21]]). The buffer was motivated by explaining cross-modal binding and integration of long-term knowledge, such as sentence span exceeding word span ([[COGS 101B Lecture 08 OneNote Notes.pdf#page=7|S1.7]]).

## Evidence for the phonological loop

### Phonological similarity effect (Conrad & Hull, 1964)

People confuse letters or words that sound similar. Letters flashed on screen were misreported as sound-alikes (for example F, S, X; V, P, B) rather than look-alikes. Even though the input is visual, the letters appear to be stored phonologically ([[COGS 101B Lecture 08 Slides.pdf#page=27|S2.27]]).

> [!example] Worked example
> You see licence plate A7UCF8. Five minutes later you misreport the F. The likely substitute is S, which sounds like F, rather than E. ([[COGS 101B Lecture 08 Slides.pdf#page=26|S2.26]], [[COGS 101B Lecture 08 Slides.pdf#page=27|S2.27]])

### Word length effect (Baddeley, 1984)

Memory for lists is better for short words than long words, because long words take longer to rehearse and to produce at recall. People tend to recall the number of items they can pronounce in their heads in about 1.5-2 seconds. The number of words you can say in that time should be close to your digit span ([[COGS 101B Lecture 08 Slides.pdf#page=29|S2.29]]). Rehearsal rate is therefore related to span ([[COGS 101B Lecture 08 Slides.pdf#page=30|S2.30]]).

### Articulatory suppression (Murray, 1958; Baddeley, 2000)

Repeating an irrelevant sound reduces memory because speaking interferes with rehearsal. It also eliminates the word-length effect. Instrumental music interferes with short-term memory as well ([[COGS 101B Lecture 08 Slides.pdf#page=32|S2.32]]).

### What is the loop for? Patient PV

Patient PV, an Italian shop owner, could learn meaningful word associations but not foreign vocabulary. Control participants given articulatory suppression show a similar effect (Papago, Valentine, & Baddeley, 1991). The suggested purpose of the phonological loop is initial language acquisition ([[COGS 101B Lecture 08 Slides.pdf#page=33|S2.33]]).

> [!figure] Learning curves: Patient PV and controls
> Two panels plot items correct over trials. For meaningful words, PV tracks close to the controls. For foreign vocabulary, controls climb over 10 trials while PV stays flat at the bottom. ([[COGS 101B Lecture 08 Slides.pdf#page=33|S2.33]])

## Evidence for the visuospatial sketchpad

The sketchpad is supported by visual imagery (creating images in the mind without the stimulus), mental rotation, and holding a visual stimulus in mind ([[COGS 101B Lecture 08 Slides.pdf#page=35|S2.35]]).

### Tracing an F: pointing versus speaking

Imagine an F and trace its outline clockwise from the upper left corner. For each corner, either point at "out" (outside corner) or "in" (inside corner), or say "out" or "in" ([[COGS 101B Lecture 08 Slides.pdf#page=39|S2.39]]). Pointing interferes more because both it and the mental tracing use the visuospatial sketchpad ([[COGS 101B Lecture 08 Slides.pdf#page=41|S2.41]]). This is task-specific resources: separate systems for visual-spatial and verbal information, so a verbal response competes less ([[COGS 101B Lecture 08 Slides.pdf#page=40|S2.40]]).

### "Neural mind reading" (Kamitani & Tong, 2005; Harrison & Tong, 2009)

The relationship between grating orientation and voxel pattern is determined by measuring the brain's response to a number of orientations, usually with fMRI. That data builds a "decoder" that predicts what a person is looking at from the activation pattern ([[COGS 101B Lecture 08 Slides.pdf#page=43|S2.43]]).

```mermaid
flowchart LR
    A[Person views grating] --> B[Activation pattern] --> C[Decoder] --> D[Predicted orientation]
```

([[COGS 101B Lecture 08 Slides.pdf#page=43|S2.43]])

Decoders predict what the person is looking at 75-100% of the time (Kamitani & Tong, 2005) ([[COGS 101B Lecture 08 Slides.pdf#page=43|S2.43]]). Harrison and Tong (2009) measured activity during a delay and predicted the orientation held in mind with 83% accuracy, showing that visual information held in mind is represented in visual cortex ([[COGS 101B Lecture 08 Slides.pdf#page=44|S2.44]]).

## Evidence for the central executive

Individual differences in working memory can be measured with a "last word" reading task: read sentences, then recall each sentence's last word in order (Daneman & Carpenter, 1980) ([[COGS 101B Lecture 08 Slides.pdf#page=47|S2.47]], [[COGS 101B Lecture 08 Slides.pdf#page=48|S2.48]]). The number of items held in working memory determines ERP amplitude: more items, larger ERP; fewer, smaller ([[COGS 101B Lecture 08 Slides.pdf#page=48|S2.48]]).

In Vogel, McCollough and Machizawa (2005), participants remember items on the cued side of the screen and say whether they match a test display in orientation ([[COGS 101B Lecture 08 Slides.pdf#page=49|S2.49]]); blue items are added ([[COGS 101B Lecture 08 Slides.pdf#page=50|S2.50]]). Low-capacity individuals had a much higher ERP, which suggests they stored more items. So lower working memory capacity is a central executive issue: failing to inhibit storage of irrelevant information ([[COGS 101B Lecture 08 Slides.pdf#page=50|S2.50]]).

> [!figure] Bar chart: ERP response with blue distractors added, high vs. low capacity
> Two bars on an ERP axis (0 to -2 µV): the low-capacity bar is clearly larger than the high-capacity bar. No numbers are printed. ([[COGS 101B Lecture 08 Slides.pdf#page=50|S2.50]])

## Working memory and the prefrontal cortex

The prefrontal cortex is important for holding information in mind. Infants lack object permanence until about 8 months because their PFC is not developed enough ([[COGS 101B Lecture 08 Slides.pdf#page=51|S2.51]]).

In the delayed-response task (a few seconds), monkeys are trained to move their eyes to where a square had been. Certain prefrontal neurons fire only to squares in a particular location, and those neurons keep firing during the delay (Funahashi et al., 1989) ([[COGS 101B Lecture 08 Slides.pdf#page=52|S2.52]]).

> [!figure] Spike recordings: cue, delay and eye movement phases
> Three panels show the cue, the delay after the square goes off, and the monkey's eye movement, with electrical activity beneath each. Activity is high at the cue, stays elevated during the delay, then shows a small burst at the eye movement. ([[COGS 101B Lecture 08 Slides.pdf#page=52|S2.52]])

## Do Ritalin and Adderall improve working memory?

Ritalin and Adderall improve symptoms in people with ADHD, who show abnormalities in the catecholamine system (dopamine/norepinephrine); the drugs increase these neurotransmitters in prefrontal cortex and areas projecting to it ([[COGS 101B Lecture 08 Slides.pdf#page=53|S2.53]]). The question is whether they help healthy adults. Smith and Farah's (2011) meta-analysis covered 43 executive function studies: 27 on working memory (memory, scanning, digit span) and 16 on cognitive control (Stroop, flanker) ([[COGS 101B Lecture 08 Slides.pdf#page=53|S2.53]]).

| Result | Detail |
| --- | --- |
| Overall | Mixed: some positive, many null effects, one showing impairment |
| Reliability | Some effects in some individuals, not robust or reliable enough to find consistently |
| Who benefits | More improvement in "less able" participants |

([[COGS 101B Lecture 08 Slides.pdf#page=53|S2.53]])

The "less able" result fits the Yerkes-Dodson inverted-U curve ([[COGS 101B Lecture 08 OneNote Notes.pdf#page=5|S1.5]]).

## Know for the exam

- [ ] Distinguish short-term memory (retention) from working memory (storage plus manipulation) and give a task example of each ([[COGS 101B Lecture 08 Slides.pdf#page=5|S2.5]], [[COGS 101B Lecture 08 Slides.pdf#page=17|S2.17]])
- [ ] Explain digit span, 7 plus or minus 2, and why capacity is in chunks (PBS ADHD UFO NBA MTV) ([[COGS 101B Lecture 08 Slides.pdf#page=9|S2.9]])
- [ ] Describe change detection and the ~4-item limit for visual STM ([[COGS 101B Lecture 08 Slides.pdf#page=12|S2.12]])
- [ ] Explain how complexity changes capacity (Alvarez & Cavanagh) while the ~4 ceiling remains ([[COGS 101B Lecture 08 Slides.pdf#page=14|S2.14]])
- [ ] Reconcile pattern span (9 squares) with ~4 items via chunking ([[COGS 101B Lecture 08 Slides.pdf#page=38|S2.38]], [[COGS 101B Lecture 08 OneNote Notes.pdf#page=2|S1.2]])
- [ ] Name and describe the four parts of Baddeley's model ([[COGS 101B Lecture 08 Slides.pdf#page=25|S2.25]])
- [ ] Match each phonological loop finding to what it shows: similarity effect, word length effect, articulatory suppression, Patient PV ([[COGS 101B Lecture 08 Slides.pdf#page=32|S2.32]], [[COGS 101B Lecture 08 Slides.pdf#page=33|S2.33]])
- [ ] Explain why pointing disrupts mental tracing of an F more than speaking ([[COGS 101B Lecture 08 Slides.pdf#page=41|S2.41]])
- [ ] Describe the neural mind reading decoder and the 83% result ([[COGS 101B Lecture 08 Slides.pdf#page=44|S2.44]])
- [ ] Explain the Vogel et al. (2005) ERP result as a central executive issue ([[COGS 101B Lecture 08 Slides.pdf#page=50|S2.50]])
- [ ] Describe the delayed-response result in monkey PFC and the infant object-permanence link ([[COGS 101B Lecture 08 Slides.pdf#page=51|S2.51]], [[COGS 101B Lecture 08 Slides.pdf#page=52|S2.52]])
- [ ] Summarize Smith & Farah (2011): mixed results, more benefit for less able participants ([[COGS 101B Lecture 08 Slides.pdf#page=53|S2.53]])
