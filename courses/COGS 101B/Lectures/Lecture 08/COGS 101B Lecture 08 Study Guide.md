# COGS 101B Lecture 08: Short Term Memory & Working Memory

## What this lecture is about

Short term memory is the stage where information is held actively in mind from moment to moment, and it is limited in capacity ([[COGS 101B Lecture 08 Slides.pdf#page=4|S4]]). Today it is thought of as more the storage component of working memory ([[COGS 101B Lecture 08 Slides.pdf#page=4|S4]]). Working memory is the "mental work space" that also manipulates what it holds ([[COGS 101B Lecture 08 Slides.pdf#page=5|S5]]). The first half asks how much short term memory can hold and what the limit is measured in. The second half builds Baddeley's model of working memory and works through the behavioral, brain-imaging and neural evidence for each of its parts.

## Where short term memory sits

Information enters sensory memory through perception, moves into working memory through attention, and passes to long term memory through encoding. Retrieval sends it back the other way ([[COGS 101B Lecture 08 Slides.pdf#page=4|S4]]). Each stage has its own way of losing information: unattended information is lost from sensory memory, "unrehearsed" information is lost from working memory, and information in long term memory can become inaccessible ([[COGS 101B Lecture 08 Slides.pdf#page=4|S4]]).

```mermaid
flowchart LR
    P[Perception] --> SM[Sensory Memory]
    SM -->|Attention| WM[Working Memory]
    WM -->|Encoding| LTM[Long Term Memory]
    LTM -->|Retrieval| WM
    SM -.->|Forgetting: unattended information is lost| X1[ ]
    WM -.->|Forgetting: unrehearsed information is lost| X2[ ]
    LTM -.->|Forgetting: info can become inaccessible| X3[ ]
```
([[COGS 101B Lecture 08 Slides.pdf#page=4|S4]])

> [!definition]
> **Short-term memory:** information that you hold actively in mind on a moment-to-moment basis. The term refers to performance on tasks that involve simple retention of a small amount of information after a short delay. **Working memory system:** a "mental work space" that temporarily stores and manipulates information to allow performance of complex activities ([[COGS 101B Lecture 08 Slides.pdf#page=5|S5]]).

Retention alone is short-term memory; retention plus manipulation is working memory ([[COGS 101B Lecture 08 Slides.pdf#page=5|S5]]).

## How much can short term memory hold?

### Digit span and the magic number

**Digit span** is the maximum number of sequentially presented digits that can be reliably recalled in the correct order ([[COGS 101B Lecture 08 Slides.pdf#page=6|S6]]). The classic answer is "the magic number seven, plus or minus two." A related term, **memory span**, is the maximum number of items you can remember after a single presentation ([[COGS 101B Lecture 08 Slides.pdf#page=7|S7]]).

### Update 1: the limit is chunks, not items

The capacity limit is the number of **chunks**, not the number of items to be recalled ([[COGS 101B Lecture 08 Slides.pdf#page=8|S8]]).

> [!definition]
> **Chunking:** combining small units into meaningful units, which draws on long term memory ([[COGS 101B Lecture 08 Slides.pdf#page=8|S8]]).

Take the string PBSADHDUFONBAMTV. Read as separate letters it is hard to hold. Regrouped as PBS ADHD UFO NBA MTV, it becomes five familiar acronyms ([[COGS 101B Lecture 08 Slides.pdf#page=9|S9]]). Your knowledge of the acronyms comes from long term memory, which is why chunking depends on it.

### Update 2: change detection puts visual capacity near 4

Digit span is not the only way to estimate capacity. Other paradigms, such as **change detection** (Luck & Vogel, 1997), give different estimates ([[COGS 101B Lecture 08 Slides.pdf#page=10|S10]]). In the task, one display flashes, there is a brief delay, a second display flashes, and you say whether the displays were the same or different ([[COGS 101B Lecture 08 Slides.pdf#page=11|S11]]). The displays are arrays of colored squares ([[COGS 101B Lecture 08 Slides.pdf#page=12|S12]]).

> [!figure] Line graph and trial schematic: change detection performance by number of squares
> Top row of the schematic: a display of three colored squares, a blank delay, then a second display with a same-or-different judgment The bottom row repeats the sequence with a larger array. The graph plots percent correct (axis from 50 to 100) against number of squares (0 to 12): near 100% for small arrays, falling steadily to the lowest point at 12 squares. ([[COGS 101B Lecture 08 Slides.pdf#page=12|S12]])

Performance was nearly perfect for arrays of 1-3 items, then declined systematically as the set size increased from 4-12 items. The conclusion is that about 4 items is the capacity limit of visual short term memory ([[COGS 101B Lecture 08 Slides.pdf#page=12|S12]]).

### Update 3: amount of information matters too

Capacity is limited by the amount of information, not just the number of items (Alvarez & Cavanaugh, 2004). The analogy is a flash drive: what it can store depends on the size of the pictures, not only how many there are ([[COGS 101B Lecture 08 Slides.pdf#page=13|S13]]). Using change detection, the number of items held depends on their complexity ([[COGS 101B Lecture 08 Slides.pdf#page=13|S13]]).

> [!figure] Bar chart: capacity for four kinds of stimuli
> Four stimulus types are shown, from simplest to most complex: colored squares, Chinese characters, random polygons and shaded cubes. The bars fall in that order, so capacity is highest for colored squares and lowest for shaded cubes. The bar values are not printed. ([[COGS 101B Lecture 08 Slides.pdf#page=13|S13]])

There is still an upper bound on items: you cannot get beyond about 4 ([[COGS 101B Lecture 08 Slides.pdf#page=14|S14]]).

> [!warning] Common confusion
> "Seven plus or minus two" is the digit-span result. Change detection with visual items gives about 4. The limit is better described in chunks or amount of information than in raw item counts ([[COGS 101B Lecture 08 Slides.pdf#page=8|S8]], [[COGS 101B Lecture 08 Slides.pdf#page=13|S13]]).

## Working memory: holding and manipulating

To multiply 43 x 6 in your head, you carry out a sequence of steps ([[COGS 101B Lecture 08 Slides.pdf#page=17|S17]]):

1. Visualize 43 x 6.
2. Multiply 3 x 6.
3. Hold 8 in memory, while carrying over the 1 to the 4.
4. Multiply 6 x 4 = 24.
5. Add the carried 1 to 24.
6. Place the result 25 next to the 8.
7. Obtain the answer 258.

Step 3 holds 8 in memory while the carry is handled ([[COGS 101B Lecture 08 Slides.pdf#page=17|S17]]). That combination of storing and operating is what the working memory system does ([[COGS 101B Lecture 08 Slides.pdf#page=5|S5]]).

## Baddeley's model of working memory

Baddeley's model integrates a large number of research findings and has evolved since it was first proposed in 1974. The framing: "All models are wrong, some models are useful" ([[COGS 101B Lecture 08 Slides.pdf#page=19|S19]]). In Baddeley (2000), working memory is a limited capacity system that provides temporary storage of information held in multimodal code, and it can bind information from the subsidiary systems and from long term memory into a unitary episodic representation ([[COGS 101B Lecture 08 Slides.pdf#page=20|S20]]).

```mermaid
flowchart TD
    CE["Central Executive: Active Processing & Manipulation"]
    VS["Visuospatial Sketchpad"]
    EB["Episodic Buffer"]
    PL["Phonological Loop"]
    VSem["Visual Semantics"]
    Ev["Events"]
    Lang["Language"]
    CE <--> VS
    CE <--> EB
    CE <--> PL
    VS <--> EB
    EB <--> PL
    VS <--> VSem
    EB <--> Ev
    PL <--> Lang
```
The three storage boxes are labeled Short-Term Storage and, with the Central Executive, make up Working Memory. Visual Semantics, Events and Language are labeled Long-Term Storage, or Long-Term Memory. ([[COGS 101B Lecture 08 Slides.pdf#page=22|S22]])

The three storage systems are called the "slave" systems, or **subsidiary systems** ([[COGS 101B Lecture 08 Slides.pdf#page=21|S21]]):

| Component | Role |
| --- | --- |
| Visuospatial sketchpad | Holds visual and spatial information ([[COGS 101B Lecture 08 Slides.pdf#page=23\|S23]]) |
| Phonological loop | Stores verbal and auditory information; articulatory rehearsal keeps the information from decaying ([[COGS 101B Lecture 08 Slides.pdf#page=23\|S23]]) |
| Episodic buffer | Stores information in a multi-dimensional code; a temporary interface between the other subsidiary systems ([[COGS 101B Lecture 08 Slides.pdf#page=23\|S23]]) |
| Central executive | Sets goals, sequences thoughts and actions, and actively manipulates information held in the subsidiary systems; functionally the same as executive control (task-general attention) ([[COGS 101B Lecture 08 Slides.pdf#page=24\|S24]]) |

## Evidence for the phonological loop

### Phonological similarity effect

> [!definition]
> **Phonological similarity effect (Conrad & Hull, 1964):** confusion of letters or words that sound similar ([[COGS 101B Lecture 08 Slides.pdf#page=27|S27]]).

In the experiment, series of letters were flashed on a screen. When people made errors, they were more likely to report letters that sounded similar (for example F, S, X, or V, P, B), not letters that looked similar. Although the input is visual, the letters seem to be stored phonologically ([[COGS 101B Lecture 08 Slides.pdf#page=27|S27]]). This is the logic behind the license-plate question: if you misremember the "F" in A7UCF8, the likely confusion is with a sound-alike letter such as S, not with a look-alike ([[COGS 101B Lecture 08 Slides.pdf#page=26|S26]], [[COGS 101B Lecture 08 Slides.pdf#page=27|S27]]).

### Word length effect

> [!definition]
> **Word length effect (Baddeley, 1984):** memory for lists of words is better for shorter words than for longer words ([[COGS 101B Lecture 08 Slides.pdf#page=29|S29]]).

The reason is that long words take longer to rehearse and to produce during recall ([[COGS 101B Lecture 08 Slides.pdf#page=29|S29]]). People can recall about as many items as they can pronounce in their heads in about 1.5-2 seconds, so the number of words you can say in that time should be close to your digit span ([[COGS 101B Lecture 08 Slides.pdf#page=29|S29]]). Rehearsal rate is therefore related to span ([[COGS 101B Lecture 08 Slides.pdf#page=30|S30]]).

> [!figure] Line graph: recall and reading speed by word length
> Two lines run against the number of syllables in a word (1 to 5). "Correct recall" (percentage of words recalled correctly, left axis) and "Reading speed" (words per second, right axis) both fall as words get longer, across one to five syllables. ([[COGS 101B Lecture 08 Slides.pdf#page=29|S29]])

### Articulatory suppression

> [!definition]
> **Articulatory suppression (Murray, 1958; Baddeley, 2000):** repeating an irrelevant sound reduces memory because speaking interferes with rehearsal ([[COGS 101B Lecture 08 Slides.pdf#page=32|S32]]).

In the demo, you read a list while repeating "the the the" in your head ([[COGS 101B Lecture 08 Slides.pdf#page=31|S31]]). Suppression also eliminates the word-length effect, and instrumental music interferes with short term memory (Salme & Baddeley, 1989) ([[COGS 101B Lecture 08 Slides.pdf#page=32|S32]]).

### What is the loop for?

Patient PV, an Italian shop owner, could learn meaningful word associations but not foreign vocabulary. Controls using articulatory suppression show a similar effect (Papago, Valentine, & Baddeley, 1991). One proposal is that the phonological loop serves **initial** language acquisition ([[COGS 101B Lecture 08 Slides.pdf#page=33|S33]]).

> [!figure] Line graphs: patient PV versus controls on two learning tasks
> Two panels plot items correct across trials for auditory input. For meaningful words, PV's curve tracks the controls' closely. For foreign vocabulary, controls climb steadily across trials while PV stays at the bottom of the axis. ([[COGS 101B Lecture 08 Slides.pdf#page=33|S33]])

| Effect | What happens | Why it points to a phonological loop |
| --- | --- | --- |
| Phonological similarity | Sound-alike letters or words are confused | Visual input seems to be stored phonologically ([[COGS 101B Lecture 08 Slides.pdf#page=27\|S27]]) |
| Word length | Short words are recalled better than long words | Long words take longer to rehearse ([[COGS 101B Lecture 08 Slides.pdf#page=29\|S29]]) |
| Articulatory suppression | Irrelevant repeated sound reduces memory | Speaking interferes with rehearsal ([[COGS 101B Lecture 08 Slides.pdf#page=32\|S32]]) |

## Evidence for the visuospatial sketchpad

**Visual imagery** is the creation of visual images in the mind without the visual stimulus. Examples include mental rotation and holding a visual stimulus in mind ([[COGS 101B Lecture 08 Slides.pdf#page=35|S35]]).

> [!figure] Diagrams: mental rotation of block shapes and a pattern grid
> Pairs of block-built shapes appear in two panels, (a) and (b), illustrating mental rotation, alongside a black-and-white grid pattern used as the figure to memorize. ([[COGS 101B Lecture 08 Slides.pdf#page=37|S37]])

### An apparent conflict with the limit of 4

Participants could complete patterns consisting, on average, of 9 shaded squares. That is far above Luck and Vogel's demonstration that about 4 items is the limit for non-verbal stimuli ([[COGS 101B Lecture 08 Slides.pdf#page=38|S38]]). Reconciling these two accounts is posed as a discussion question ([[COGS 101B Lecture 08 Slides.pdf#page=38|S38]]).

### Interference between tracing and pointing

Visualize the F shape in your mind. Starting at the upper left corner and moving clockwise around its outline, either point at "out" for an outside corner and "in" for an inside corner (Task 1), or say "out" and "in" aloud (Task 2) ([[COGS 101B Lecture 08 Slides.pdf#page=39|S39]]). Task 1, pointing, interferes more, because both tracing and pointing use the visuospatial sketchpad ([[COGS 101B Lecture 08 Slides.pdf#page=41|S41]]). Saying the words uses a different system, so it interferes less ([[COGS 101B Lecture 08 Slides.pdf#page=40|S40]]).

> [!warning] Common confusion
> Interference depends on which system a task uses. Verbalizing while tracing is easier than pointing while tracing because verbal and visuospatial information are handled by separate systems ([[COGS 101B Lecture 08 Slides.pdf#page=40|S40]], [[COGS 101B Lecture 08 Slides.pdf#page=41|S41]]).

### Neural mind reading

Harrison and Tong (2009) used "neural mind reading" to show that visual information is "held in mind" and represented in the visual cortex ([[COGS 101B Lecture 08 Slides.pdf#page=42|S42]]). The method rests on a decoder. The relationship between orientation and voxel pattern is determined by measuring the brain's response to a number of different orientations, usually with fMRI. That data builds a decoder that uses a voxel pattern to predict what the person is looking at. The decoder predicts the viewed orientation with high accuracy, 75-100% of the time (Kamitani and Tong, 2005) ([[COGS 101B Lecture 08 Slides.pdf#page=43|S43]]).

> [!figure] Diagram: building and testing an orientation decoder
> A person views a striped circle, an fMRI voxel pattern is recorded, and a "Decoder" box learns to map the activation pattern to the orientation seen. In the test, the decoder takes a new activation pattern and outputs a predicted orientation, with the question "Is the decoder right?" ([[COGS 101B Lecture 08 Slides.pdf#page=43|S43]])

Harrison and Tong then measured brain activity during the delay, while participants held an orientation in mind. They predicted the orientation held in mind with 83% accuracy ([[COGS 101B Lecture 08 Slides.pdf#page=44|S44]]).

## Evidence for the central executive

Individual differences in working memory can be measured with the "last word" reading task: read sentences, then recall the last word of each in order (Daneman & Carpenter, 1980) ([[COGS 101B Lecture 08 Slides.pdf#page=46|S46]], [[COGS 101B Lecture 08 Slides.pdf#page=47|S47]]).

ERP (event-related potential) amplitude tracks load: the number of items in working memory determined ERP amplitude, with more items giving a larger ERP and fewer items a smaller one ([[COGS 101B Lecture 08 Slides.pdf#page=48|S48]]).

In the Vogel et al. (2005) high-load task, you remember the items on the cued side of the screen and say whether they have the same or a different orientation than a test display ([[COGS 101B Lecture 08 Slides.pdf#page=49|S49]]). The surprising result is that low capacity individuals had a much higher ERP, which suggests they had more items being stored. The interpretation is that lower working memory capacity is a central executive problem: those individuals are unable to inhibit the storage of irrelevant information ([[COGS 101B Lecture 08 Slides.pdf#page=50|S50]]).

> [!figure] Bar chart: ERP response for high and low capacity individuals
> Two bars, High and Low, show ERP response (axis from 0 to -2 microvolts) for the "Add blue" condition. The Low bar is larger than the High bar. The bar values are not printed. ([[COGS 101B Lecture 08 Slides.pdf#page=50|S50]])

> [!warning] Common confusion
> A larger ERP here means more items stored, and for low capacity individuals that includes irrelevant ones ([[COGS 101B Lecture 08 Slides.pdf#page=50|S50]]).

## Working memory and the prefrontal cortex

The prefrontal cortex (PFC) is important for holding information in mind. Infants lack "object permanence" until about 8 months because their PFC is not developed enough ([[COGS 101B Lecture 08 Slides.pdf#page=51|S51]]).

In a delayed-response task lasting a few seconds, monkeys were trained to move their eyes to the location where a square had been. Some PFC neurons fire only to squares in a certain location, and those neurons keep firing during the delay (Funahashi et al., 1989) ([[COGS 101B Lecture 08 Slides.pdf#page=52|S52]]).

> [!figure] Trial schematic with firing record: delayed-response task
> Three panels: (a) Cue, a square appears; (b) During delay, the square goes off; (c) Monkey moves eyes to where the square had been. Electrical activity is highest at the cue and, in particular, during the delay, then small again when the monkey moves its eyes. ([[COGS 101B Lecture 08 Slides.pdf#page=52|S52]])

## Working memory and drugs

Ritalin and Adderall improve symptoms in individuals with ADHD, who show abnormalities in the catecholamine system (dopamine and norepinephrine). The drugs increase these neurotransmitters in the prefrontal cortex and in areas projecting to it ([[COGS 101B Lecture 08 Slides.pdf#page=53|S53]]).

Do they improve working memory in healthy adults? A meta-analysis (Smith & Farah, 2011) covered 43 executive function studies: 27 working memory studies (for example memory, scanning, digit span) and 16 cognitive control studies (for example the Stroop and flanker tasks) ([[COGS 101B Lecture 08 Slides.pdf#page=53|S53]]). The results were mixed: some positive, many null effects, and one showing impairment. Effects appeared in some individuals but were not robust or reliable enough to find consistently, with more improvement in "less able" participants ([[COGS 101B Lecture 08 Slides.pdf#page=53|S53]]).

## Know for the exam

- [ ] Distinguish short-term memory from the working memory system, and place short term memory in the stages of memory and say how information is lost at each ([[COGS 101B Lecture 08 Slides.pdf#page=4|S4]], [[COGS 101B Lecture 08 Slides.pdf#page=5|S5]]).
- [ ] Define digit span and memory span, and explain why the limit is better described in chunks than in items ([[COGS 101B Lecture 08 Slides.pdf#page=7|S7]], [[COGS 101B Lecture 08 Slides.pdf#page=8|S8]]).
- [ ] Describe change detection (Luck & Vogel, 1997), its result, and the conclusion of about 4 items ([[COGS 101B Lecture 08 Slides.pdf#page=12|S12]]).
- [ ] Explain why capacity depends on the amount of information (Alvarez & Cavanaugh, 2004) and why there is still an upper bound of about 4 ([[COGS 101B Lecture 08 Slides.pdf#page=13|S13]], [[COGS 101B Lecture 08 Slides.pdf#page=14|S14]]).
- [ ] Name the parts of Baddeley's model, and say what each does ([[COGS 101B Lecture 08 Slides.pdf#page=23|S23]], [[COGS 101B Lecture 08 Slides.pdf#page=24|S24]]).
- [ ] Explain the phonological similarity effect, word length effect and articulatory suppression as evidence for the phonological loop, and the proposed purpose of the loop ([[COGS 101B Lecture 08 Slides.pdf#page=30|S30]], [[COGS 101B Lecture 08 Slides.pdf#page=32|S32]], [[COGS 101B Lecture 08 Slides.pdf#page=33|S33]]).
- [ ] Explain why pointing interferes more than speaking with mentally tracing a shape ([[COGS 101B Lecture 08 Slides.pdf#page=41|S41]]).
- [ ] Describe how a decoder works and what Harrison and Tong (2009) found ([[COGS 101B Lecture 08 Slides.pdf#page=43|S43]], [[COGS 101B Lecture 08 Slides.pdf#page=44|S44]]).
- [ ] Explain why low capacity individuals show a higher ERP and what that implies about the central executive ([[COGS 101B Lecture 08 Slides.pdf#page=50|S50]]).
- [ ] Describe the delayed-response finding in the prefrontal cortex (Funahashi et al., 1989) ([[COGS 101B Lecture 08 Slides.pdf#page=52|S52]]).
- [ ] Summarize the evidence on Ritalin and Adderall in healthy adults ([[COGS 101B Lecture 08 Slides.pdf#page=53|S53]]).
