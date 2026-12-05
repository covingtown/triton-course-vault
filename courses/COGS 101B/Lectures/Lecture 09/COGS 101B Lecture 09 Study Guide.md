# COGS 101B Lecture 09: Long Term Memory: Episodic & Semantic Memory

## What this lecture is about

Long term memory stores information for periods from a few minutes to as far back as you can remember ([[COGS 101B Lecture 09 Slides.pdf#page=4|S4]]). This lecture asks how we know long term memory is separate from short term memory, how it divides into episodic and semantic memory, and what you have to do at encoding for a memory to last. Patient H.M. supplies the brain evidence, the serial position effect supplies the behavioral evidence, and a run of logo and penny demonstrations makes the case that memory needs active encoding.

## Where long term memory sits

Information flows from sensory memory to working memory (through attention) and from working memory into long term memory (through encoding). Retrieval moves it back from long term memory into working memory. Each store has its own way of losing information ([[COGS 101B Lecture 09 Slides.pdf#page=4|S4]]):

```mermaid
flowchart LR
    SM["Sensory Memory"] -- "Attention" --> WM["Working Memory"]
    WM -- "Encoding" --> LTM["Long Term Memory"]
    LTM -- "Retrieval" --> WM
    SM -. "Forgetting" .-> L1["Unattended information is lost"]
    WM -. "Forgetting" .-> L2["'Unrehearsed' information is lost"]
    LTM -. "Forgetting" .-> L3["Info can become inaccessible (lost?)"]
```

([[COGS 101B Lecture 09 Slides.pdf#page=4|S4]])

Short term memory is the information you hold actively in mind on a moment-to-moment basis ([[COGS 101B Lecture 09 Slides.pdf#page=4|S4]]). Note the different fate of lost information: in sensory and working memory it is gone, while in long term memory it may only have become inaccessible.

## Evidence that STM and LTM are different: the serial position effect

Some of the first behavioral evidence for a distinction between STM and LTM was the serial position effect (Murdoch, 1962). The procedure has two parts: a series of words is presented at a steady rate, then the person does free recall ([[COGS 101B Lecture 09 Slides.pdf#page=5|S5]]). How likely a word is to be recalled depends on its position in the list ([[COGS 101B Lecture 09 Slides.pdf#page=6|S6]]). The curve has two ends that stand out:

| Effect | What happens | Explanation |
| --- | --- | --- |
| Primacy | People are more likely to recall words from the beginning of the sequence ([[COGS 101B Lecture 09 Slides.pdf#page=9\|S9]]) | Rehearsing the early words lets them transfer to LTM ([[COGS 101B Lecture 09 Slides.pdf#page=9\|S9]]) |
| Recency | There is better memory for stimuli presented at the end of the sequence ([[COGS 101B Lecture 09 Slides.pdf#page=10\|S10]]) | The most recently presented words are still in STM ([[COGS 101B Lecture 09 Slides.pdf#page=10\|S10]]) |

> [!figure] Line graph: percentage recalled by position in a 12-item list
> The horizontal axis is position in list (1 to 12) and the vertical axis is percentage recalled (0 to 100). Two lines both start high at position 1 (about 60 on the axis), dip to a minimum around positions 4 and 5, then rise toward the end. One line climbs much higher (near the top of the axis) at position 12, while the other ends lower. No data values are printed, and what the two lines represent is not explained. The U shape is the point: the high left end is primacy and the high right end is recency. ([[COGS 101B Lecture 09 Slides.pdf#page=10|S10]])

The two explanations tie each end of the curve to a different store: primacy reflects the LTM route, recency reflects what is still in STM ([[COGS 101B Lecture 09 Slides.pdf#page=19|S19]]).

## Patient H.M.: LTM and STM in the brain

H.M. (Henry Molaison) had his hippocampus removed. His case helped us discover how different types of memory are represented in the brain, in particular STM versus LTM and explicit versus implicit memory ([[COGS 101B Lecture 09 Slides.pdf#page=11|S11]]). His brain was dissected at the UCSD medical center and is now stored at Davis ([[COGS 101B Lecture 09 Slides.pdf#page=13|S13]]).

### Two kinds of amnesia

> [!definition] Anterograde and retrograde amnesia
> **Anterograde amnesia** is poor memory for events occurring after brain injury (trouble acquiring new memories). **Retrograde amnesia** is poor memory for events that occurred before brain injury. ([[COGS 101B Lecture 09 Slides.pdf#page=14|S14]])

H.M. and Clive Wearing's primary deficit was anterograde amnesia ([[COGS 101B Lecture 09 Slides.pdf#page=14|S14]]). On the timeline, anterograde amnesia keeps the older memories (check mark) but loses the newer ones (cross); retrograde amnesia is the reverse ([[COGS 101B Lecture 09 Slides.pdf#page=14|S14]]).

### What H.M. shows about STM versus LTM

H.M. could remember a digit for as long as 15 minutes if he rehearsed it. After five minutes he had no idea why he was reciting the number ([[COGS 101B Lecture 09 Slides.pdf#page=16|S16]]). A dividing line separates working memory from LTM, with the loss on the LTM side ([[COGS 101B Lecture 09 Slides.pdf#page=16|S16]]).

### What H.M. shows about explicit versus implicit memory

H.M. got better at the star tracing task but never remembered having done it ([[COGS 101B Lecture 09 Slides.pdf#page=17|S17]]). Improvement on the task is implicit (nondeclarative) memory; remembering the episode would be explicit (declarative) memory. The dissociation is the evidence that the two are distinct. The tree:

```mermaid
flowchart TD
    LTM["Long-term Memory"] --> EX["Explicit (Declarative)"]
    LTM --> IM["Implicit (Nondeclarative)"]
    EX --> EP["Episodic: Personal events"]
    EX --> SE["Semantic: Facts"]
    IM --> CP["Conditioning, procedures, Priming"]
```

([[COGS 101B Lecture 09 Slides.pdf#page=17|S17]]; the same overview, credited to Squire, 1992, is on [[COGS 101B Lecture 09 Slides.pdf#page=20|S20]])

> [!warning] Common confusion
> Two different observations about H.M. are easy to blur. The digit result (15 minutes with rehearsal, then nothing after five minutes without it) is about STM versus LTM. The star tracing result (improved performance, no memory of the task) is about implicit versus explicit memory. ([[COGS 101B Lecture 09 Slides.pdf#page=16|S16]], [[COGS 101B Lecture 09 Slides.pdf#page=17|S17]])

### H.M. and the serial position curve

The class was asked what H.M.'s serial position curve would look like after he studies 20 words and immediately recalls what he can ([[COGS 101B Lecture 09 Slides.pdf#page=18|S18]]). Predicting it means working from the pair of explanations: primacy depends on rehearsed words transferring to LTM, and recency depends on the latest words still being in STM ([[COGS 101B Lecture 09 Slides.pdf#page=19|S19]]). Apply them to what you know of H.M.'s memory from the previous two subsections.

## Episodic versus semantic memory

Tulving divided explicit memory based on the subjective experience associated with each ([[COGS 101B Lecture 09 Slides.pdf#page=21|S21]]).

> [!definition] Episodic and semantic memory
> **Episodic memory** is mental time travel: the capacity to re-experience the past (Tulving, 1985). **Semantic memory** involves accessing knowledge about the world that does not have to be tied to remembering a personal experience. ([[COGS 101B Lecture 09 Slides.pdf#page=21|S21]])

An example of an episodic memory: "We went hiking with Ed and Jill yesterday at our favorite hiking spot. It usually is very crowded, but it was deserted, likely since it was mother's day" ([[COGS 101B Lecture 09 Slides.pdf#page=21|S21]]).

### Autobiographical memory sits between the two

Autobiographical memory is people's memories for experiences from their own lives. It has episodic components (re-lived specific events) and semantic components (facts related to these events). Personal semantic memories are facts associated with personal experiences ([[COGS 101B Lecture 09 Slides.pdf#page=21|S21]]).

### Semanticization of remote memories

Remote episodic memories often become "semanticized": episodic details are lost ([[COGS 101B Lecture 09 Slides.pdf#page=24|S24]]), and personal semantic memories are facts associated with personal experiences ([[COGS 101B Lecture 09 Slides.pdf#page=21|S21]]). To tell whether a memory has shifted from episodic to semantic, you can test recognition memory: a person's ability to correctly decide whether they have encountered a stimulus previously in a particular context ([[COGS 101B Lecture 09 Slides.pdf#page=22|S22]]).

The Remember/Know procedure separates the two kinds of recognition. The example is the "butcher on the bus" phenomenon ([[COGS 101B Lecture 09 Slides.pdf#page=23|S23]]):

| Response | Meaning | Example |
| --- | --- | --- |
| Know ([[COGS 101B Lecture 09 Slides.pdf#page=23\|S23]]) | Familiar with the event but couldn't recollect any personal experience or details (no "source" memory) | "I know I know that person!" (familiarity without context) |
| Remember ([[COGS 101B Lecture 09 Slides.pdf#page=23\|S23]]) | Stimulus is familiar and the person remembers the circumstances under which it was originally encountered | "Ah! It's the butcher from the supermarket!" |

([[COGS 101B Lecture 09 Slides.pdf#page=23|S23]])

> [!figure] Bar chart: Remember, Know and Don't know responses for recent versus remote events
> Older adults (mean age 63) were presented with events that occurred over a 50-year period. The chart plots the proportion of events (axis 0 to 0.6) in three bars (Remember, Know, Don't know) for events from 10 years or less ago and from 40 to 50 years ago. For the older events, the Remember bar is shorter, the Don't know bar is taller, and Know stays the largest category in both groups. No values are printed. The lesson is that episodic details are lost with time. The same pattern is shown over shorter durations, such as weeks (e.g., Addis et al., 2008). (Petrician, 2010; [[COGS 101B Lecture 09 Slides.pdf#page=24|S24]])

## Future imagining

Patients with episodic memory impairment also usually have trouble imagining the future ([[COGS 101B Lecture 09 Slides.pdf#page=26|S26]]). Try it yourself: vividly imagine something you plan to do with the rest of your summer break ([[COGS 101B Lecture 09 Slides.pdf#page=25|S25]]).

> [!definition] Future imagining
> Using imagination to describe a personal event that might happen in the future (Tulving, 1985). ([[COGS 101B Lecture 09 Slides.pdf#page=26|S26]])

The two abilities share neural mechanisms. When healthy people were asked to remember past events or imagine events that might happen in the future, all the brain regions active during remembering were also active during imagining the future ([[COGS 101B Lecture 09 Slides.pdf#page=26|S26]]).

> [!figure] Brain scans: activation for past events and future events
> Two side-by-side brain images, labeled "past events" and "future events", show highlighted regions of activity. The two images show a very similar pattern of active regions. (Rose et al., 2007; [[COGS 101B Lecture 09 Slides.pdf#page=26|S26]])

The **constructive episodic simulation hypothesis** (Addis et al., 2007) explains the overlap: episodic memories are extracted and recombined to construct simulations of future events. On this view, perhaps the main role of episodic memory is not to remember the past, but to let people simulate possible future scenarios in order to anticipate future needs and guide future behavior ([[COGS 101B Lecture 09 Slides.pdf#page=27|S27]]).

## Encoding and retrieval

> [!definition] Encoding and retrieval
> **Encoding** is the process of acquiring information and transferring it to LTM. **Retrieval** is the process of transferring memory from LTM to working memory. ([[COGS 101B Lecture 09 Slides.pdf#page=29|S29]])

Two kinds of rehearsal differ in how much they add to a memory ([[COGS 101B Lecture 09 Slides.pdf#page=29|S29]]):

| Type | Definition |
| --- | --- |
| Maintenance rehearsal ([[COGS 101B Lecture 09 Slides.pdf#page=29\|S29]]) | Repeating information to refresh it in the STM store without adding additional info or connections |
| Elaborative rehearsal ([[COGS 101B Lecture 09 Slides.pdf#page=29\|S29]]) | Developing connections between what you're rehearsing and what you already know |

### The need for active encoding

People are remarkably bad at basic details ([[COGS 101B Lecture 09 Slides.pdf#page=32|S32]]). Demonstrations make the point:

- **The penny.** Which drawing most accurately portrays a real US penny ([[COGS 101B Lecture 09 Slides.pdf#page=31|S31]]). People are remarkably bad at basic details: answering "which way is he facing?" is close to random (Nickerson & Adams, 1979; [[COGS 101B Lecture 09 Slides.pdf#page=32|S32]]).
- **The Apple logo.** The class is asked which of several Apple logos is correct ([[COGS 101B Lecture 09 Slides.pdf#page=33|S33]]). People were also really bad at this version ([[COGS 101B Lecture 09 Slides.pdf#page=34|S34]]).
- **Starbucks, Burger King and Target logos.** The class is asked what each current logo looks like and whether they could draw it ([[COGS 101B Lecture 09 Slides.pdf#page=35|S35]], [[COGS 101B Lecture 09 Slides.pdf#page=37|S37]], [[COGS 101B Lecture 09 Slides.pdf#page=39|S39]]). Drawings of each logo from memory follow ([[COGS 101B Lecture 09 Slides.pdf#page=36|S36]], [[COGS 101B Lecture 09 Slides.pdf#page=38|S38]], [[COGS 101B Lecture 09 Slides.pdf#page=40|S40]]).

Percentages from the Apple logo results ([[COGS 101B Lecture 09 Slides.pdf#page=34|S34]]):

| Error in the drawing | Percentage |
| --- | --- |
| Forgot the apple bite | 16% |
| Drew apple bite on wrong side | 22% |
| Forgot the leaf | 25% |
| Drew a stalk | 31% |

> [!figure] Grid of penny drawings (Nickerson & Adams, 1979)
> A photo of a real penny (2005) sits beside fifteen labeled penny drawings, A to O, that differ in small details such as the direction the head faces and the placement of the text. The question is which one is the real penny. ([[COGS 101B Lecture 09 Slides.pdf#page=32|S32]])

> [!figure] Grid of drawn Apple logos
> A large array of hand-drawn Apple logos is arranged along two axes, less accurate to more accurate, next to the real logo. Many drawings are far from the real one. ([[COGS 101B Lecture 09 Slides.pdf#page=34|S34]])

> [!figure] Grid of drawn Starbucks logos
> The same display of hand-drawn logos, arranged from less accurate to more accurate, next to the real Starbucks logo. ([[COGS 101B Lecture 09 Slides.pdf#page=36|S36]])

### Incidental versus intentional learning

> [!definition] Incidental and intention learning
> **Incidental learning** is learning in the absence of any intention to learn (for example, you don't know you are going to be tested). **Intention learning** is learning that is deliberate, with an expectation that memory will be tested later. ([[COGS 101B Lecture 09 Slides.pdf#page=30|S30]])

The class discussion asks how important the intention to remember is to memory performance ([[COGS 101B Lecture 09 Slides.pdf#page=30|S30]]). The answer is that intention to learn doesn't add much; what seems to matter is how the material is processed ([[COGS 101B Lecture 09 Slides.pdf#page=41|S41]]). Intention is important only in so far as it increases active encoding. If you are already doing active encoding, intention doesn't seem to matter ([[COGS 101B Lecture 09 Slides.pdf#page=42|S42]]).

> [!warning] Common confusion
> Intention by itself is not what makes memories last. Active encoding is needed to remember, but intention alone doesn't add much. ([[COGS 101B Lecture 09 Slides.pdf#page=42|S42]])

### Levels of processing

Levels of processing theory (Craik & Lockhard, 1972) says memory depends on the depth of processing an item receives ([[COGS 101B Lecture 09 Slides.pdf#page=43|S43]]).

| Depth | What it involves |
| --- | --- |
| Shallow processing | Little attention to meaning |
| Deep processing ([[COGS 101B Lecture 09 Slides.pdf#page=43\|S43]]) | Attention to meaning, and relating the item to something else |

([[COGS 101B Lecture 09 Slides.pdf#page=43|S43]])

The theory was later refined and improved with the idea of "encoding specificity", which comes in a later lecture ([[COGS 101B Lecture 09 Slides.pdf#page=43|S43]]).

## Know for the exam

- [ ] Define long term memory and place encoding, retrieval and forgetting on the memory-stores diagram ([[COGS 101B Lecture 09 Slides.pdf#page=4|S4]]).
- [ ] Describe the serial position effect procedure and explain primacy and recency with the STM/LTM explanation for each ([[COGS 101B Lecture 09 Slides.pdf#page=9|S9]], [[COGS 101B Lecture 09 Slides.pdf#page=10|S10]], [[COGS 101B Lecture 09 Slides.pdf#page=19|S19]]).
- [ ] Distinguish anterograde from retrograde amnesia, and say which was H.M.'s primary deficit ([[COGS 101B Lecture 09 Slides.pdf#page=14|S14]]).
- [ ] Say which H.M. observations separate STM from LTM (digit rehearsal) and explicit from implicit memory (star tracing) ([[COGS 101B Lecture 09 Slides.pdf#page=16|S16]], [[COGS 101B Lecture 09 Slides.pdf#page=17|S17]]).
- [ ] Draw the LTM taxonomy: explicit (episodic, semantic) and implicit (conditioning, procedures, priming) ([[COGS 101B Lecture 09 Slides.pdf#page=20|S20]]).
- [ ] Define episodic memory (mental time travel), semantic memory and autobiographical memory ([[COGS 101B Lecture 09 Slides.pdf#page=21|S21]]).
- [ ] Explain "semanticization" and how the Remember/Know procedure shows it ([[COGS 101B Lecture 09 Slides.pdf#page=23|S23]], [[COGS 101B Lecture 09 Slides.pdf#page=24|S24]]).
- [ ] Explain future imagining and the constructive episodic simulation hypothesis ([[COGS 101B Lecture 09 Slides.pdf#page=26|S26]], [[COGS 101B Lecture 09 Slides.pdf#page=27|S27]]).
- [ ] Define encoding, retrieval, maintenance rehearsal and elaborative rehearsal ([[COGS 101B Lecture 09 Slides.pdf#page=29|S29]]).
- [ ] Use the penny and logo demonstrations to explain the need for active encoding ([[COGS 101B Lecture 09 Slides.pdf#page=32|S32]], [[COGS 101B Lecture 09 Slides.pdf#page=34|S34]]).
- [ ] Contrast incidental and intention learning and state what matters for memory ([[COGS 101B Lecture 09 Slides.pdf#page=41|S41]]).
- [ ] State levels of processing theory with shallow versus deep processing ([[COGS 101B Lecture 09 Slides.pdf#page=43|S43]]).
