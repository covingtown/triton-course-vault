# COGS 101B Lecture 09: Long Term Memory: Episodic & Semantic Memory

## What this lecture is about

Long-term memory (LTM) is the system that stores information for anything from a few minutes to as far back as you can remember ([[COGS 101B Lecture 09 Slides.pdf#page=4|S2.4]]). The material below shows how researchers separate LTM from short-term memory (the serial position effect and patient H.M.), how LTM divides into explicit and implicit memory and into episodic and semantic memory, and why remembering the past is tied to imagining the future. It closes with encoding: why merely seeing something thousands of times does not store it, and why how deeply you process material matters more than your intention to learn it.

## Where LTM sits in the memory system

Information flows from sensory memory to working memory to LTM. Perception feeds sensory memory; attention moves information into working memory; **encoding** moves it into LTM; **retrieval** brings it back to working memory ([[COGS 101B Lecture 09 Slides.pdf#page=4|S2.4]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=1|S1.1]]). Each stage loses information in its own way:

```mermaid
flowchart LR
    P[Perception] --> SM[Sensory Memory]
    SM -- Attention --> WM["Working Memory (Short Term Memory)"]
    WM -- Encoding --> LTM[Long Term Memory]
    LTM -- Retrieval --> WM
    SM -. Forgetting .-> L1["Unattended information is lost"]
    WM -. Forgetting .-> L2["'Unrehearsed' information is lost"]
    LTM -. Forgetting .-> L3["Info can become inaccessible (lost?)"]
```

([[COGS 101B Lecture 09 Slides.pdf#page=4|S2.4]])

Short-term memory is the information you hold actively in mind on a moment-to-moment basis ([[COGS 101B Lecture 09 Slides.pdf#page=4|S2.4]]). Notice the hedge at the LTM stage: information in LTM can become *inaccessible*, which is not the same as being erased ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=1|S1.1]]).

> [!definition]
> **Encoding** is acquiring information and transferring it to LTM. **Retrieval** is transferring a memory from LTM to working memory. ([[COGS 101B Lecture 09 Slides.pdf#page=29|S2.29]])

## The serial position effect: behavioral evidence for STM versus LTM

One of the first pieces of behavioral evidence for a distinction between STM and LTM is the serial position effect (Murdoch, 1962). Words are presented one after another at a steady rate, and then people recall as many as they can (free recall). How likely you are to recall a word depends on where it sat in the list ([[COGS 101B Lecture 09 Slides.pdf#page=5|S2.5]], [[COGS 101B Lecture 09 Slides.pdf#page=6|S2.6]]).

The result is a U-shaped curve with two ends, each with its own explanation:

| Effect | What you see | Explanation |
| --- | --- | --- |
| Primacy | Better recall for words at the beginning of the list | Early words get rehearsed, which lets them transfer to LTM ([[COGS 101B Lecture 09 Slides.pdf#page=9\|S2.9]]) |
| Recency | Better recall for words at the end of the list | The most recently presented words are still in STM ([[COGS 101B Lecture 09 Slides.pdf#page=10\|S2.10]]) |

> [!figure] Line graph: percentage recalled by position in a 12-word list
> Two lines (blue and green) both start at the same high point at position 1, fall to a low in the middle positions, then climb toward the end; the blue line climbs much higher at the end than the green line. A 20-word list (barricade through baseball) sits beside it, with the last four words (airplane, armchair, dresser, baseball) boxed as the recency region. Take-away: the two ends of the curve are high, the middle is low. ([[COGS 101B Lecture 09 Slides.pdf#page=8|S2.8]])

Because primacy depends on LTM transfer and recency depends on STM, you can change each end separately ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=1|S1.1]]):

- **A delay filled with distraction** (for example counting backwards for 30 seconds) dumps the contents of STM. Recency disappears; primacy is left intact.
- **A faster presentation rate** leaves less rehearsal time per word, so fewer early words reach LTM. Primacy is impaired; recency is unaffected.

> [!warning] Common confusion
> Distraction does not wipe out the whole curve. It removes only recency, because only the end-of-list words were still sitting in STM. Items already stored in LTM (primacy) survive. ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=5|S1.5]])

## Patient H.M.: LTM and STM in the brain

H.M. (Henry Molaison) had his hippocampus removed, and studying him showed how different types of memory are represented in the brain, in particular STM versus LTM and explicit versus implicit memory ([[COGS 101B Lecture 09 Slides.pdf#page=11|S2.11]]). The surgery was a bilateral medial temporal lobectomy (hippocampus and adjacent structures) to treat intractable epilepsy ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2|S1.2]]).

> [!figure] Photo: the brain of H.M.
> A photograph of H.M.'s brain, dissected at the UCSD medical center and now stored at Davis. ([[COGS 101B Lecture 09 Slides.pdf#page=13|S2.13]])

### Two kinds of amnesia

H.M. and Clive Wearing both had a primary deficit of **anterograde amnesia** ([[COGS 101B Lecture 09 Slides.pdf#page=14|S2.14]]).

| Type | What is lost |
| --- | --- |
| Retrograde amnesia | Poor memory for events that occurred *before* the brain injury |
| Anterograde amnesia | Poor memory for events occurring *after* the injury (trouble acquiring new memories) |

([[COGS 101B Lecture 09 Slides.pdf#page=14|S2.14]])

### What H.M. could and could not do

Each finding about H.M. maps onto a box in the memory model:

| Domain | What H.M. did | What it shows |
| --- | --- | --- |
| Short-term memory | Remembered a digit as long as 15 minutes if he rehearsed it, but after five minutes of not rehearsing had no idea why he was reciting the number ([[COGS 101B Lecture 09 Slides.pdf#page=16\|S2.16]]). Digit span was normal ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2\|S1.2]]). | The hippocampus is not needed to hold information in STM; new explicit LTMs fail to form ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2\|S1.2]]) |
| Implicit memory | Got better at the star tracing task but never remembered having done it ([[COGS 101B Lecture 09 Slides.pdf#page=17\|S2.17]]) | Implicit (procedural) memory is spared while explicit memory is impaired ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2\|S1.2]]) |
| Serial position curve | Normal recency, absent primacy ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2\|S1.2]]) | Primacy needs LTM transfer; recency relies on STM ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2\|S1.2]]) |

The serial position result is the application of the earlier section: with intact STM, H.M. shows a normal recency effect, but since he cannot form new explicit LTMs, early words never transfer to LTM and primacy is eliminated ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=5|S1.5]]). The question posed in class was exactly this: after studying a list of 20 words and recalling immediately, what would his curve look like? ([[COGS 101B Lecture 09 Slides.pdf#page=18|S2.18]])

> [!example] Worked example
> Which observation shows that explicit and implicit memory are distinct? The star tracing result: H.M. improved on the task across days, which reflects spared implicit (procedural) memory, yet he had no conscious memory of ever doing it, which reflects impaired explicit memory. ([[COGS 101B Lecture 09 Slides.pdf#page=17|S2.17]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=5|S1.5]]) The digit finding, by contrast, separates STM from LTM, not explicit from implicit.

## The taxonomy of long-term memory

LTM splits into two branches (Squire, 1992) ([[COGS 101B Lecture 09 Slides.pdf#page=20|S2.20]]):

```mermaid
flowchart TD
    LTM[Long-term Memory] --> E["Explicit (Declarative)"]
    LTM --> I["Implicit (Nondeclarative)"]
    E --> EP["Episodic: Personal events"]
    E --> SE["Semantic: Facts"]
    I --> IC["Conditioning, procedures, Priming"]
```

([[COGS 101B Lecture 09 Slides.pdf#page=17|S2.17]])

Explicit memory is conscious, intentional recollection of facts and past experiences. Implicit memory is non-conscious and shows up as changes in performance or behavior: procedural skills (mirror star tracing, typing, riding a bicycle), priming (a changed response to a stimulus caused by earlier presentation of the same or a similar stimulus) and classical conditioning ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=2|S1.2]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=3|S1.3]]).

## Episodic versus semantic memory

Tulving divided explicit memory by the subjective experience that goes with each kind ([[COGS 101B Lecture 09 Slides.pdf#page=21|S2.21]]).

- **Episodic memory** involves *mental time travel*: the capacity to re-experience the past (Tulving, 1985). The class example: "We went hiking with Ed and Jill yesterday at our favorite hiking spot. It usually is very crowded, but it was deserted, likely since it was mother's day." ([[COGS 101B Lecture 09 Slides.pdf#page=21|S2.21]])
- **Semantic memory** is accessing knowledge about the world that does not have to be tied to remembering a personal experience ([[COGS 101B Lecture 09 Slides.pdf#page=21|S2.21]]).
- **Autobiographical memory** is people's memory for experiences from their own lives. It has episodic components (re-lived specific events) and semantic components (facts related to those events). Personal semantic memories are facts associated with personal experiences, such as knowing the city where you were born ([[COGS 101B Lecture 09 Slides.pdf#page=21|S2.21]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=3|S1.3]]).

### Telling episodic from semantic: Remember/Know

Remote episodic memories often become "semanticized" ([[COGS 101B Lecture 09 Slides.pdf#page=22|S2.22]]). To tell whether a memory has shifted from episodic to semantic, researchers use recognition memory: a person's ability to correctly decide whether they have encountered a stimulus before in a particular context ([[COGS 101B Lecture 09 Slides.pdf#page=22|S2.22]]). The Remember/Know procedure asks which kind of recognition it is, using the "butcher on the bus" phenomenon ([[COGS 101B Lecture 09 Slides.pdf#page=23|S2.23]]):

| Response | Experience | Example |
| --- | --- | --- |
| Know | Familiar with the event but cannot recollect any personal experience or details (no "source" memory) | "I know I know that person!" (familiarity without context) |
| Remember | The stimulus is familiar and the person remembers the circumstances under which it was originally encountered | "Ah! It's the butcher from the supermarket!" |

([[COGS 101B Lecture 09 Slides.pdf#page=23|S2.23]])

> [!warning] Common confusion
> A strong feeling of familiarity with no recollection of where you know someone from is a **Know** response (semantic familiarity), not a Remember response and not retrograde amnesia. ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=5|S1.5]])

### Semanticization over time

In a study with older adults (mean age 63), events from a 50-year span were presented, and episodic details are lost; the same shift has been shown over shorter durations, such as weeks (Petrican, 2010; Addis et al., 2008) ([[COGS 101B Lecture 09 Slides.pdf#page=24|S2.24]]). In the chart, Remember responses fall for old events while Know responses stay high ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=3|S1.3]]).

> [!figure] Bar chart: Remember, Know and Don't know by event age
> Proportion of events (y-axis, 0 to 0.6) in two groups, events from 10 years or less ago and events from 40 to 50 years ago, with three bars each: Remember (green), Know (blue), Don't know (red). For recent events Know is the tallest bar and Remember is next; for 40 to 50 years ago Remember is much lower and Don't know is much higher, while Know stays the highest bar. No values are printed on the chart. ([[COGS 101B Lecture 09 Slides.pdf#page=24|S2.24]])

## Future imagining

Patients with episodic memory impairment usually also have trouble imagining the future. *Future imagining* means using imagination to describe a personal event that might happen in the future ([[COGS 101B Lecture 09 Slides.pdf#page=26|S2.26]]). Remembering and imagining use similar neural mechanisms: when healthy participants remembered past events or imagined possible future events, all the brain regions active during remembering were also active during imagining the future (Rose et al., 2007) ([[COGS 101B Lecture 09 Slides.pdf#page=26|S2.26]]). H.M. and Clive Wearing, who have episodic amnesia, also cannot imagine detailed personal future experiences ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=3|S1.3]]).

The **constructive episodic simulation hypothesis** (Addis et al., 2007) explains the overlap: episodic memories are extracted and recombined to construct simulations of future events ([[COGS 101B Lecture 09 Slides.pdf#page=27|S2.27]]). So perhaps the main role of episodic memory is not to remember the past but to let people simulate possible future scenarios, anticipate future needs and guide future behavior ([[COGS 101B Lecture 09 Slides.pdf#page=27|S2.27]]).

## Encoding

### Rehearsal types

- **Maintenance rehearsal**: repeating information to refresh it in the STM store, without adding information or connections. It gives poor long-term retention ([[COGS 101B Lecture 09 Slides.pdf#page=29|S2.29]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=4|S1.4]]).
- **Elaborative rehearsal**: developing connections between what you are rehearsing and what you already know ([[COGS 101B Lecture 09 Slides.pdf#page=29|S2.29]]).

### Exposure alone does not encode

Seeing something often does not mean you encoded its details. People are remarkably bad at basic details of a penny; "which way is he facing?" is close to random (Nickerson & Adams, 1979) ([[COGS 101B Lecture 09 Slides.pdf#page=32|S2.32]]). People did poorly on the logo version too (the Apple logo) ([[COGS 101B Lecture 09 Slides.pdf#page=34|S2.34]]). Passive exposure produces gist familiarity, but specific perceptual details (the number of rings in the Target logo, which side the bite is on in the Apple logo) are not encoded without active, goal-directed attention ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=3|S1.3]]). The lesson is the need for active encoding ([[COGS 101B Lecture 09 Slides.pdf#page=32|S2.32]]).

> [!figure] Photo and grid: a real penny and fifteen penny drawings
> A photo of a 2005 penny sits beside a 3-by-5 grid of penny drawings labeled A to O that differ in details such as the direction Lincoln faces and the placement of "LIBERTY". People are close to random on details such as which way he is facing. ([[COGS 101B Lecture 09 Slides.pdf#page=32|S2.32]])

### Intention to learn

**Incidental learning** happens in the absence of any intention to learn (you do not know you will be tested). **Intentional learning** is deliberate, with an expectation that memory will be tested later ([[COGS 101B Lecture 09 Slides.pdf#page=41|S2.41]]). Intention to learn does not add much; what matters is how the material is processed (Hyde & Jenkins, 1969) ([[COGS 101B Lecture 09 Slides.pdf#page=41|S2.41]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=4|S1.4]]). Incidental learners who rated pleasantness performed as well as intentional memorizers ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=4|S1.4]]).

Intention is important only in so far as it increases active encoding; if you are already encoding actively, intention does not seem to matter ([[COGS 101B Lecture 09 Slides.pdf#page=42|S2.42]]).

> [!warning] Common confusion
> The belief that intention to remember is the best predictor of consolidation is wrong. Retention is driven by the depth and type of processing during encoding. ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=6|S1.6]])

### Levels of processing

Levels of processing theory (Craik & Lockhart, 1972): memory depends on the depth of processing an item receives. Shallow processing involves little attention to meaning; deep processing involves attention to meaning and relating the item to something else ([[COGS 101B Lecture 09 Slides.pdf#page=43|S2.43]]).

| Depth | Focus | Example task | Retention |
| --- | --- | --- | --- |
| Shallow | Physical / orthographic / structural features | "Is the word printed in CAPITAL letters?" | Lowest (~15%) |
| Intermediate | Phonological / acoustic features | "Does the word rhyme with TRAIN?" | Moderate (~45%) |
| Deep | Semantic / meaningful associations | "Does the word fit in: 'The ___ sat on the chair'?" / pleasantness | Highest (~80%+) |

([[COGS 101B Lecture 09 OneNote Notes.pdf#page=4|S1.4]])

Levels of processing was later refined with the idea of "encoding specificity", which is deferred to a later lecture. Not explained here. ([[COGS 101B Lecture 09 Slides.pdf#page=43|S2.43]])

## Know for the exam

- [ ] Draw the memory model (sensory memory, working memory, LTM; encoding and retrieval) and say where each type of forgetting happens ([[COGS 101B Lecture 09 Slides.pdf#page=4|S2.4]])
- [ ] Describe the serial position effect and explain primacy (rehearsal and transfer to LTM) and recency (still in STM) ([[COGS 101B Lecture 09 Slides.pdf#page=9|S2.9]], [[COGS 101B Lecture 09 Slides.pdf#page=10|S2.10]])
- [ ] Predict how a distraction delay (recency lost) or a faster presentation rate (primacy impaired) changes the curve ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=1|S1.1]])
- [ ] Predict H.M.'s serial position curve and explain why ([[COGS 101B Lecture 09 OneNote Notes.pdf#page=5|S1.5]])
- [ ] Say which H.M. observations show STM versus LTM and explicit versus implicit memory ([[COGS 101B Lecture 09 Slides.pdf#page=15|S2.15]], [[COGS 101B Lecture 09 Slides.pdf#page=16|S2.16]], [[COGS 101B Lecture 09 Slides.pdf#page=17|S2.17]])
- [ ] Distinguish retrograde from anterograde amnesia ([[COGS 101B Lecture 09 Slides.pdf#page=14|S2.14]])
- [ ] Place episodic, semantic, procedural, priming and conditioning in the Squire (1992) taxonomy ([[COGS 101B Lecture 09 Slides.pdf#page=20|S2.20]])
- [ ] Define episodic, semantic and autobiographical memory, and use Remember versus Know ("butcher on the bus") ([[COGS 101B Lecture 09 Slides.pdf#page=21|S2.21]], [[COGS 101B Lecture 09 Slides.pdf#page=23|S2.23]])
- [ ] Explain semanticization of remote memories ([[COGS 101B Lecture 09 Slides.pdf#page=24|S2.24]])
- [ ] State the constructive episodic simulation hypothesis and the evidence linking remembering and future imagining ([[COGS 101B Lecture 09 Slides.pdf#page=26|S2.26]], [[COGS 101B Lecture 09 Slides.pdf#page=27|S2.27]])
- [ ] Contrast maintenance and elaborative rehearsal, and incidental and intentional learning ([[COGS 101B Lecture 09 Slides.pdf#page=29|S2.29]], [[COGS 101B Lecture 09 Slides.pdf#page=41|S2.41]])
- [ ] Rank encoding tasks by levels of processing and explain why intention matters little ([[COGS 101B Lecture 09 Slides.pdf#page=43|S2.43]], [[COGS 101B Lecture 09 OneNote Notes.pdf#page=4|S1.4]])
