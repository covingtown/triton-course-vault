# COGS 101B Lecture 07: What is Memory? & Sensory Memory

## What this lecture is about

Memory is not one thing. It is a set of subsystems that handle different kinds of information and hold them for different lengths of time ([[COGS 101B Lecture 07 Slides.pdf#page=8|S2.8]]). This unit maps those subsystems, introduces the Modal Model of how information flows between them, and then zooms in on the first stage, sensory memory, using Sperling's (1960) letter-grid experiments. The punchline: sensory memory has a very large capacity but decays very quickly ([[COGS 101B Lecture 07 Slides.pdf#page=25|S2.25]]), within a second ([[COGS 101B Lecture 07 Slides.pdf#page=17|S2.17]]).

## What memory is, and four useful terms

Memory is "the means by which we retain and draw on our past experiences to use information in the present" (Tulving, 2000) ([[COGS 101B Lecture 07 Slides.pdf#page=4|S2.4]]). The quote is not meant literally. The point is that without memory you would be stuck in the present moment, and it raises the question of whether you would still be "you" if your identity were not defined by your memories ([[COGS 101B Lecture 07 Slides.pdf#page=5|S2.5]]).

Four terms describe what happens to information ([[COGS 101B Lecture 07 Slides.pdf#page=8|S2.8]]):

| Term | Meaning |
| --- | --- |
| Encoding | Representing information in memory (getting it into the system) |
| Storage | Keeping/maintaining information in memory |
| Retrieval | Extracting information from memory |
| Forgetting | When information is no longer accessible (or no longer stored?) |

Forgetting is defined as information that is no longer accessible, with a question mark over whether it is no longer stored ([[COGS 101B Lecture 07 Slides.pdf#page=8|S2.8]]).

## Memory is not a single global system

Different types of information and different durations are handled by different systems ([[COGS 101B Lecture 07 Slides.pdf#page=8|S2.8]]). The long-term memory branch of this picture comes from Squire (1992), and the systems are assumed to underpin the capacity to store information over long periods of time ([[COGS 101B Lecture 07 Slides.pdf#page=9|S2.9]]).

```mermaid
flowchart TD
    LTM["Long-term Memory"] --> EX["Explicit (Declarative)"]
    LTM --> IM["Implicit (Nondeclarative)"]
    EX --> EP["Episodic"]
    EX --> SE["Semantic"]
    IM --> CPP["Conditioning, procedures, Priming"]
```
([[COGS 101B Lecture 07 Slides.pdf#page=9|S2.9]])

Explicit (declarative) memory is expressed through conscious awareness and recall. It has two parts ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2|S1.2]]):

- **Episodic**: personal events and experiences tied to a specific time and place.
- **Semantic**: general world knowledge, facts, concepts and vocabulary, independent of personal context. ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2|S1.2]])

Implicit (nondeclarative) memory is expressed through performance, without conscious recollection ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2|S1.2]]).

### Implicit learning

Five kinds of implicit learning hang off the implicit branch ([[COGS 101B Lecture 07 Slides.pdf#page=10|S2.10]]):

| Kind | What it is (as described) |
| --- | --- |
| Classical conditioning | Learned associations (pictured with a dog) |
| Operant conditioning | Learning through reinforcement and punishment |
| Procedural learning | Motor skills and habits, such as riding a bicycle or mirror drawing ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2\|S1.2]]) |
| Statistical learning | Unconscious extraction of statistical patterns |
| Contextual cueing | Unconscious extraction of layout or context patterns (pictured with a kitchen) ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2\|S1.2]]) |

The descriptions combine the labels and pictures ([[COGS 101B Lecture 07 Slides.pdf#page=10|S2.10]]) with the course notes ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2|S1.2]]).

> [!definition] Priming
> The process whereby the presentation of an item influences the processing of subsequent items, either making it easier to process or harder to process. ([[COGS 101B Lecture 07 Slides.pdf#page=10|S2.10]])

### Implicit learning survives amnesia

Amnesic patients who have no explicit memory (for example H.M.) can still be primed, can still be classically conditioned, and can still learn motor skills ([[COGS 101B Lecture 07 Slides.pdf#page=11|S2.11]]). This is a dissociation: explicit memory can be wiped out while implicit systems keep working. Patients do this despite having no conscious recollection of the training sessions ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2|S1.2]]).

Two images follow: a video still of a man on a couch with a woman, and a handwritten diary page whose entries repeatedly cross out earlier claims of being "awake" ([[COGS 101B Lecture 07 Slides.pdf#page=6|S2.6]], [[COGS 101B Lecture 07 Slides.pdf#page=7|S2.7]]). Neither carries a caption or explanation.

> [!figure] Photo and diary page: two images shown without explanation
> A still of a man in a suit sitting beside a woman, then a handwritten diary page where several entries are struck out and rewritten. No text accompanies either, so their point is not stated in the materials. ([[COGS 101B Lecture 07 Slides.pdf#page=6|S2.6]], [[COGS 101B Lecture 07 Slides.pdf#page=7|S2.7]])

> [!warning] Common confusion
> Amnesia does not mean losing every kind of memory. Patients like H.M. lack explicit memory but keep priming, conditioning and motor-skill learning. A patient like H.M. can improve at a motor task over days while having no conscious memory of practicing it. ([[COGS 101B Lecture 07 Slides.pdf#page=11|S2.11]], [[COGS 101B Lecture 07 OneNote Notes.pdf#page=4|S1.4]])

## The Modal Model

The "Modal Model" (Atkinson & Shiffrin, 1968) is a popular model for conceptualizing how the stages of memory might work. It is a framework that organizes empirical results and motivates new studies, and it was most recently updated in a substantial way in 2000 ([[COGS 101B Lecture 07 Slides.pdf#page=12|S2.12]]).

```mermaid
flowchart LR
    P["Perception"] --> SM["Sensory Memory"]
    SM -->|Attention| WM["Working Memory"]
    WM -->|Encoding| LTM["Long Term Memory"]
    LTM -->|Retrieval| WM
    SM -->|Forgetting| L1["Unattended information is lost"]
    WM -->|Forgetting| L2["Unrehearsed information is lost"]
    LTM -->|Forgetting| L3["Info can become inaccessible (lost?)"]
```
([[COGS 101B Lecture 07 Slides.pdf#page=13|S2.13]])

Reading the diagram from left to right ([[COGS 101B Lecture 07 Slides.pdf#page=13|S2.13]]):

1. Perceptual input enters **sensory memory**. Information that is not attended is lost. ([[COGS 101B Lecture 07 Slides.pdf#page=13|S2.13]])
2. **Attention** moves selected information into **working memory** (also labelled short-term memory), which is information you hold actively in mind on a moment-to-moment basis. A loop is drawn on working memory. Information that is not rehearsed is lost. ([[COGS 101B Lecture 07 Slides.pdf#page=13|S2.13]])
3. **Encoding** sends information from working memory into **long-term memory** (long-term storage). **Retrieval** brings it back. Information in long-term memory can become inaccessible, and whether it is actually lost is left open. ([[COGS 101B Lecture 07 Slides.pdf#page=13|S2.13]])

([[COGS 101B Lecture 07 OneNote Notes.pdf#page=2|S1.2]])

The next question is where this picture comes from: what makes us think memory works this way ([[COGS 101B Lecture 07 Slides.pdf#page=14|S2.14]])? The rest of the unit starts at the first box.

## Sensory memory

Sensory memory is the retention of sensory stimulation for a brief period, less than 1 second ([[COGS 101B Lecture 07 Slides.pdf#page=17|S2.17]]). A glow-stick waved in a dark room poses the puzzle of what you see and how to explain it ([[COGS 101B Lecture 07 Slides.pdf#page=16|S2.16]]). The phenomenon is called persistence of vision (Segner, 1740): a light rotated in a dark room at 10 Hz appears as a closed circle ([[COGS 101B Lecture 07 Slides.pdf#page=17|S2.17]]).

There is one brief store per sense ([[COGS 101B Lecture 07 Slides.pdf#page=18|S2.18]]):

| Store | Information held |
| --- | --- |
| Iconic memory | Visual |
| Echoic memory | Auditory |
| Haptic memory | Touch |

## Sperling (1960): how big is sensory memory, and how long does it last?

### Whole report

A grid of letters appears very briefly and you report as many as you can (the recall method) ([[COGS 101B Lecture 07 Slides.pdf#page=19|S2.19]]). People report only 4 to 5 letters, even though they feel they "saw" them all. Sperling himself could not report more than 4 to 5 letters but noticed he could "see" all the letters after they disappeared ([[COGS 101B Lecture 07 Slides.pdf#page=22|S2.22]], [[COGS 101B Lecture 07 OneNote Notes.pdf#page=3|S1.3]]).

That creates a dilemma with two possible explanations ([[COGS 101B Lecture 07 Slides.pdf#page=22|S2.22]], [[COGS 101B Lecture 07 Slides.pdf#page=23|S2.23]]):

- Did all the letters exist in memory but decay so fast that they could not be reported? (a high-capacity store that fades) ([[COGS 101B Lecture 07 Slides.pdf#page=22|S2.22]])
- Or do only about 4 items ever make it into sensory memory in the first place? (a store with a capacity limit) ([[COGS 101B Lecture 07 Slides.pdf#page=23|S2.23]])

### Partial report

Sperling's trick was to ask for only part of the grid. The grid flashes, and then a sound tells the participant which row to report (the partial report procedure) ([[COGS 101B Lecture 07 Slides.pdf#page=23|S2.23]]). The cue follows immediately after the flash and points to a single random row ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=3|S1.3]]), so performance on the cued row samples what was available for every row.

| Cue sound | Row to report |
| --- | --- |
| Click | Top row: T W F K |
| Laser | Middle row: K E Q M |
| Hammer | Bottom row: O D X Z |

([[COGS 101B Lecture 07 Slides.pdf#page=23|S2.23]]) The slide labels the cues Click, Laser and Hammer; the course notes describe them as high, medium and low tones ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=3|S1.3]]).

With this procedure subjects can report at least 3 items correctly from the cued row. If about 3 letters are available in any row you might be asked about, then about 3 x 3 = 9 letters were actually being stored, very temporarily, and the store just fades very rapidly ([[COGS 101B Lecture 07 Slides.pdf#page=24|S2.24]]). The course notes put it at least 9 to 10 letters ([[COGS 101B Lecture 07 OneNote Notes.pdf#page=3|S1.3]]).

> [!example] Worked example
> The grid has 3 rows of 4 letters, so 12 letters in all. Whole report: about 4 to 5 letters. Partial report: at least 3 correct in whichever row is cued, so 3 letters per row x 3 rows = 9 letters available at the moment of the cue. Nine is well above 4 to 5, so the 4-to-5 limit in whole report comes from fading while reporting, not from a small store. ([[COGS 101B Lecture 07 Slides.pdf#page=24|S2.24]], [[COGS 101B Lecture 07 OneNote Notes.pdf#page=3|S1.3]])

> [!figure] Line graph: letters available against letters in the stimulus
> Two curves for the average of 5 subjects, with the number of letters in the stimulus (0 to 12) on the horizontal axis and letters available (0 to 12) on the vertical axis. the letters-in-memory-report curve (whole report) levels off at the dashed 4.5 letters line, while the total-available-letters curve (partial report) keeps climbing, reaching about 9 for the largest stimulus. Only the 4.5 line and the axis ticks are printed, so the other values are not stated. ([[COGS 101B Lecture 07 Slides.pdf#page=24|S2.24]])

### Sperling's conclusion

Sensory memory is a high-capacity store that decays very quickly ([[COGS 101B Lecture 07 Slides.pdf#page=25|S2.25]]). In the Modal Model this is the first box, where unattended information is lost.

> [!warning] Common confusion
> Being able to report only 4 to 5 letters does not mean sensory memory holds only 4 to 5 letters. Whole report measures what survives long enough to be said aloud. Partial report shows that roughly 9 were available at the moment of the cue. ([[COGS 101B Lecture 07 Slides.pdf#page=24|S2.24]], [[COGS 101B Lecture 07 OneNote Notes.pdf#page=4|S1.4]])

## Know for the exam

- [ ] Define memory (Tulving, 2000) and the four terms encoding, storage, retrieval and forgetting ([[COGS 101B Lecture 07 Slides.pdf#page=8|S2.8]])
- [ ] Draw Squire's (1992) long-term memory taxonomy: explicit (episodic, semantic) and implicit (conditioning, procedures, priming) ([[COGS 101B Lecture 07 Slides.pdf#page=9|S2.9]])
- [ ] Name the kinds of implicit learning and define priming ([[COGS 101B Lecture 07 Slides.pdf#page=10|S2.10]])
- [ ] Explain why amnesic patients such as H.M. can still be primed, classically conditioned and learn motor skills ([[COGS 101B Lecture 07 Slides.pdf#page=11|S2.11]])
- [ ] Sketch the Modal Model and say what is lost at each stage ([[COGS 101B Lecture 07 Slides.pdf#page=13|S2.13]])
- [ ] Name iconic, echoic and haptic memory, and give the duration of sensory memory (under 1 second) ([[COGS 101B Lecture 07 Slides.pdf#page=18|S2.18]])
- [ ] Contrast Sperling's whole report and partial report procedures and show how 3 x 3 = 9 follows ([[COGS 101B Lecture 07 Slides.pdf#page=24|S2.24]])
- [ ] State Sperling's conclusion: high capacity, very fast decay ([[COGS 101B Lecture 07 Slides.pdf#page=25|S2.25]])
