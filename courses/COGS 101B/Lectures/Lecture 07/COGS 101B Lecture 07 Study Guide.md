# COGS 101B Lecture 07: What is Memory? & Sensory Memory

## What this lecture is about

Memory is the means by which we retain and draw on past experience to use information in the present ([[COGS 101B Lecture 07 Slides.pdf#page=4|S4]]). It is not one global system: it has different types of information and different durations ([[COGS 101B Lecture 07 Slides.pdf#page=8|S8]]). The material starts with the vocabulary, the types of long-term memory, and the "modal model" of memory stages. It then zooms in on the first stage, sensory memory, and on Sperling's experiments showing that it holds a lot and fades very fast ([[COGS 101B Lecture 07 Slides.pdf#page=25|S25]]).

## Why memory matters

Memory is defined as "the means by which we retain and draw on our past experiences to use information in the present" (Tulving, 2000) ([[COGS 101B Lecture 07 Slides.pdf#page=4|S4]]). The quote is not meant literally, but taking it literally poses a question: what would your existence be like if you could only experience the present moment, and would you still be "you" or is who you are defined by your memories? ([[COGS 101B Lecture 07 Slides.pdf#page=5|S5]])

> [!figure] Photo: a man and a woman on a sofa
> A video still of a man seated beside a woman, with no caption or text. It comes with the discussion of living only in the present moment. Not explained. ([[COGS 101B Lecture 07 Slides.pdf#page=6|S6]])

> [!figure] Photo: a handwritten diary page dated January 1990
> The page is headed with a large exclamatory line about living and is filled with time-stamped entries that repeatedly record being awake for the first time, with earlier entries crossed out. No explanation is given. ([[COGS 101B Lecture 07 Slides.pdf#page=7|S7]])

## Four terms for what memory does

| Term | Meaning |
| --- | --- |
| Encoding | Representing information in memory (getting it into the system) |
| Storage | Keeping or maintaining information in memory |
| Retrieval | Extracting information from memory |
| Forgetting | when information is no longer accessible (or no longer stored?) |

([[COGS 101B Lecture 07 Slides.pdf#page=8|S8]])

The forgetting definition carries a question mark: "(or no longer stored?)" [[COGS 101B Lecture 07 Slides.pdf#page=8|S8]]. The modal model repeats the hedge with "(lost?)" [[COGS 101B Lecture 07 Slides.pdf#page=13|S13]].

## Memory is not a single system

What we call "memory" divides by type of information and by duration ([[COGS 101B Lecture 07 Slides.pdf#page=8|S8]]). Long-term memory is the set of systems assumed to underpin the capacity to store information over long periods (Squire, 1992) ([[COGS 101B Lecture 07 Slides.pdf#page=9|S9]]). Its branches:

```mermaid
flowchart TD
    A["Long-term Memory"] --> B["Explicit (Declarative)"]
    A --> C["Implicit (Nondeclarative)"]
    B --> D["Episodic"]
    B --> E["Semantic"]
    C --> F["Conditioning, procedures, Priming"]
```

([[COGS 101B Lecture 07 Slides.pdf#page=9|S9]])

Episodic and semantic memory are named but not defined here ([[COGS 101B Lecture 07 Slides.pdf#page=9|S9]]).

### Implicit (nondeclarative) learning

Five kinds of implicit learning are named: classical conditioning, operant conditioning, statistical learning, procedural learning and contextual cueing ([[COGS 101B Lecture 07 Slides.pdf#page=10|S10]]).

> [!definition] Priming
> The process whereby the presentation of an item influences the processing of subsequent items, either making it easier to process or harder to process. ([[COGS 101B Lecture 07 Slides.pdf#page=10|S10]])

Priming can go either way: it can make later processing easier or harder [[COGS 101B Lecture 07 Slides.pdf#page=10|S10]].

Implicit learning survives amnesia. Amnesic patients who have no explicit memory (for example HM) can still be primed, be classically conditioned and learn motor skills ([[COGS 101B Lecture 07 Slides.pdf#page=11|S11]]).

## The modal model of memory

> [!definition] Modal Model
> A popular model used to conceptualize how stages of memory might work (Atkinson & Shiffrin, 1968; most recently updated in a substantial way in 2000). It is a framework that has been used to organize empirical results and motivate new studies. ([[COGS 101B Lecture 07 Slides.pdf#page=12|S12]])

The model has three stores connected by arrows, and each store has its own way of losing information [[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]:

```mermaid
flowchart LR
    P["Perception"] --> SM["Sensory Memory"]
    SM -->|Attention| WM["Working Memory"]
    WM -->|Encoding| LTM["Long Term Memory"]
    LTM -->|Retrieval| WM
    SM -->|Forgetting| F1["Unattended information is lost"]
    WM -->|Forgetting| F2["Unrehearsed information is lost"]
    LTM -->|Forgetting| F3["Info can become inaccessible (lost?)"]
```

([[COGS 101B Lecture 07 Slides.pdf#page=13|S13]])

Reading the diagram:

- Sensory memory receives input from perception. Only what you attend to moves on to working memory; unattended information is lost ([[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]).
- Working memory is also labeled Short Term Memory: information that you hold actively in mind on a moment-to-moment basis. A looping arrow on it represents rehearsal; "unrehearsed" information is lost ([[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]).
- Encoding moves information from working memory into long-term memory (long-term storage), and retrieval brings it back ([[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]).
- Information in long-term memory can become inaccessible, shown with the label "(lost?)" ([[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]).

> [!warning] Common confusion
> Each store loses information for a different reason: lack of attention (sensory), lack of rehearsal (working) and inaccessibility (long-term). Do not collapse them into one kind of forgetting. [[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]

The next question is how we got here: what makes us think this is how memory works? ([[COGS 101B Lecture 07 Slides.pdf#page=14|S14]])

## Sensory memory

Sensory memory is the retention of sensory stimulation for a brief period of time, less than 1 second ([[COGS 101B Lecture 07 Slides.pdf#page=17|S17]]). Waving a glow-stick in a dark room leaves a trail of light; that trail is the starting example ([[COGS 101B Lecture 07 Slides.pdf#page=16|S16]]).

**Persistence of vision** (Segner, 1740): a light rotated in a dark room at a frequency of 10Hz appears as a closed circle ([[COGS 101B Lecture 07 Slides.pdf#page=17|S17]]).

Sensory memory has a version for each sense ([[COGS 101B Lecture 07 Slides.pdf#page=18|S18]]):

| Type | What it briefly stores |
| --- | --- |
| Iconic memory | Visual information |
| Echoic memory | Auditory information |
| Haptic memory | Touch information |

### Sperling (1960): capacity and duration

**Experiment 1, the recall method.** A grid of letters appears really fast, and the subject reports as many letters as they can ([[COGS 101B Lecture 07 Slides.pdf#page=19|S19]]). Sperling himself could not report more than 4-5 letters, but he noticed that he could "see" all the letters after they disappeared. The puzzle: did all the letters exist in memory but decay so fast that he could not report them? ([[COGS 101B Lecture 07 Slides.pdf#page=22|S22]])

**Experiment 2, the partial report procedure.** The question is whether more than 4 items are present in sensory memory for a very brief time after they disappear, or whether only 4 items ever make it in at all ([[COGS 101B Lecture 07 Slides.pdf#page=23|S23]]). The design:

1. A grid of letters appears really fast.
2. A sound plays to indicate which row to report. In the example, the grid is three rows of four letters, and the sounds are Click, Laser and Hammer, one per row ([[COGS 101B Lecture 07 Slides.pdf#page=23|S23]]).
3. The subject reports as many letters as they can in the cued row ([[COGS 101B Lecture 07 Slides.pdf#page=23|S23]]).

> [!example] Worked example: why 3 x 3 = 9
> Subjects using the partial report procedure can report at least 3 items correctly from the cued row. This suggests the number of letters actually being stored (albeit very temporarily) is 3 x 3 = 9. It just fades very rapidly. ([[COGS 101B Lecture 07 Slides.pdf#page=24|S24]])

> [!figure] Line graph: letters available against letters in the stimulus
> The x-axis is the number of letters in the stimulus (0 to 12) and the y-axis is letters available (0 to 12). One curve, labeled letters in memory report (average of 5 subjects), levels off at a dashed line labeled 4-5 letters. The other, labeled total available letters, keeps climbing and reaches about 9 at the largest stimulus size. A dashed diagonal marks perfect performance. No point values are printed, so none are read off here. ([[COGS 101B Lecture 07 Slides.pdf#page=24|S24]])

> [!warning] Common confusion
> The recall method and the partial report procedure measure different things. Recall tops out at about 4-5 letters. Partial report samples one row and suggests that about 9 letters were stored, though they fade very rapidly. [[COGS 101B Lecture 07 Slides.pdf#page=24|S24]]

**Sperling's conclusion:** sensory memory is a high-capacity store that decays very quickly ([[COGS 101B Lecture 07 Slides.pdf#page=25|S25]]).

## Know for the exam

- [ ] Define memory using Tulving (2000), and explain the point of the present-moment discussion ([[COGS 101B Lecture 07 Slides.pdf#page=4|S4]], [[COGS 101B Lecture 07 Slides.pdf#page=5|S5]]).
- [ ] Define encoding, storage, retrieval and forgetting ([[COGS 101B Lecture 07 Slides.pdf#page=8|S8]]).
- [ ] Draw the long-term memory taxonomy (explicit/declarative: episodic, semantic; implicit/nondeclarative: conditioning, procedures, priming) ([[COGS 101B Lecture 07 Slides.pdf#page=9|S9]]).
- [ ] List the five implicit learning types, define priming, and say what amnesic patients like HM can still do ([[COGS 101B Lecture 07 Slides.pdf#page=10|S10]], [[COGS 101B Lecture 07 Slides.pdf#page=11|S11]]).
- [ ] Reproduce the modal model: three stores, the arrows between them and what is lost at each stage ([[COGS 101B Lecture 07 Slides.pdf#page=13|S13]]).
- [ ] Define sensory memory (under 1 second), persistence of vision, and iconic, echoic and haptic memory ([[COGS 101B Lecture 07 Slides.pdf#page=17|S17]], [[COGS 101B Lecture 07 Slides.pdf#page=18|S18]]).
- [ ] Contrast Sperling's recall method with the partial report procedure, explain the 3 x 3 = 9 inference, and state his conclusion ([[COGS 101B Lecture 07 Slides.pdf#page=24|S24]], [[COGS 101B Lecture 07 Slides.pdf#page=25|S25]]).
