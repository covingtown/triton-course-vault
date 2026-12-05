# COGS 101B Lecture 06: Attention 2

## What this lecture is about

Attention is for selecting relevant perceptual information, perceiving a coherent world, and sustaining behavior by choosing appropriate actions ([[COGS 101B Lecture 06 Slides.pdf#page=17|S17]]). First, this unit covers how attention guides search and enhances what it selects. Then come feature binding and the brain damage that breaks attention. It ends with divided attention: when you can do two things at once, when you can't, and what "multitasking" really is ([[COGS 101B Lecture 06 Slides.pdf#page=28|S28]], [[COGS 101B Lecture 06 Slides.pdf#page=53|S53]]).

## Using context to guide search

The opening retrieval prompt asks: looking for a lemon in a street photograph, you check the carts and people's hands first, not the rooftops. The blanks (two words, then one word) are not filled in ([[COGS 101B Lecture 06 Slides.pdf#page=2|S2]]).

Contextual cueing is the use of scene properties as context to guide search. Two experiments show it:

- **Spatial layout.** The task is to find the T. Many trials are run and some scenes repeat. Observers use context to guide search even though they are not aware they ever saw the scene before, so the spatial layout is learned implicitly ([[COGS 101B Lecture 06 Slides.pdf#page=3|S3]]).
- **Co-variation of objects.** The task is to find the vertically symmetric shape. In "old" conditions, the same objects are presented together, so shape co-varied. This implicitly learned co-variation also helps guide attention ([[COGS 101B Lecture 06 Slides.pdf#page=4|S4]]).

> [!figure] Line graphs: reaction time across epochs for repeated and new scenes
> Each graph plots reaction time (ms) against epoch (1 to 6) for two curves, one red with circles and one blue with triangles. Both curves fall across epochs and the red curve ends lower. The axes carry values (S3: 700 to 1200 ms; S4: 1400 to 1900 ms) but no point values are printed, and which curve is the repeated condition is not stated. ([[COGS 101B Lecture 06 Slides.pdf#page=3|S3]], [[COGS 101B Lecture 06 Slides.pdf#page=4|S4]])

## Attention enhances relevant information

Information processing is more effective at the place where attention is directed. Pre-cuing a relevant location first showed this (Posner et al., 1978) ([[COGS 101B Lecture 06 Slides.pdf#page=5|S5]]).

> [!figure] Bar chart: valid vs. invalid cue trials
> In a valid trial the cue arrow points to where the target square appears. In an invalid trial it points the other way. The reaction-time bar for invalid trials is clearly taller than for valid trials. The y-axis prints 0 and 200 to 325 ms, but the bars carry no value labels. ([[COGS 101B Lecture 06 Slides.pdf#page=5|S5]])

### The spotlight reaches the whole object

The same object advantage means the "spotlight" of attention extends to the entire object (Egly et al., 1994) ([[COGS 101B Lecture 06 Slides.pdf#page=6|S6]]). A cue is flashed at one end of one of two rectangles, then removed, then a target is presented. The reaction times printed on the figure:

| Target location | Reaction time |
| --- | --- |
| A (the cued end) | 324 ms |
| B (other end of the cued rectangle) | 358 ms |
| C (end of the other rectangle) | 374 ms |

Source: [[COGS 101B Lecture 06 Slides.pdf#page=6|S6]]. D is also in the other rectangle and has no value printed.

### Attention does more than move the spotlight

Attention does not just move the spotlight, it also enhances visual processing of the information inside it ([[COGS 101B Lecture 06 Slides.pdf#page=7|S7]]). The demonstration uses covert attention: keep your eyes in the center but attend to the spot with the spinning cue. The task is to say whether the hole in the circle that appears is on the left or right ([[COGS 101B Lecture 06 Slides.pdf#page=7|S7]]).

**Details.** Transient attention enhanced the quality of the stimulus representation and produced signal enhancement through finer spatial resolution (Carrasco, Williams, & Yeshurun, 2002) ([[COGS 101B Lecture 06 Slides.pdf#page=8|S8]]).

> [!figure] Line graph: % correct by gap size, valid vs. invalid cue
> Gap size (arc min) runs along the bottom from 3 to 8, and the data points sit at 3, 4 and 8. The valid-cue line (red) sits above the invalid-cue line (blue) at every gap size, and both rise as the gap gets larger. No exact values are printed. ([[COGS 101B Lecture 06 Slides.pdf#page=8|S8]])

**Contrast.** Attention also raises perceived contrast, meaning the item stands out more from its background ([[COGS 101B Lecture 06 Slides.pdf#page=9|S9]]). Given two patches, observers are asked which has more contrast ([[COGS 101B Lecture 06 Slides.pdf#page=10|S10]]). To get people to pick the cued and uncued items equally often (50%), the uncued item must have significantly more contrast than the cued one (Carrasco et al., 2004) ([[COGS 101B Lecture 06 Slides.pdf#page=11|S11]]).

> [!figure] Grating patches: two blurry striped patches, cued and uncued
> The uncued patch is drawn with visibly stronger contrast than the cued patch, yet the two are judged equal in 50% of choices. That gap is the boost attention gives the cued item. ([[COGS 101B Lecture 06 Slides.pdf#page=11|S11]])

### A consequence: attractiveness

Higher-contrast faces are judged more attractive ([[COGS 101B Lecture 06 Slides.pdf#page=12|S12]]). So does an attentional cue make a face seem higher contrast and hence more attractive ([[COGS 101B Lecture 06 Slides.pdf#page=13|S13]])? The trial sequence, in time order, is a fixation display, a dot cue (70 ms), a blank (58 ms), the two faces (58 ms), then fixation again. The exact same face appears on both sides ([[COGS 101B Lecture 06 Slides.pdf#page=14|S14]]).

```mermaid
flowchart LR
    A["Fixation display<br/>1,000-1,500 ms"] --> B["Dot cue<br/>70 ms"] --> C["Blank<br/>58 ms"] --> D["Two faces<br/>58 ms"] --> E["Fixation display"]
```

[[COGS 101B Lecture 06 Slides.pdf#page=14|S14]]

The cued face was judged more attractive more than 70% of the time ([[COGS 101B Lecture 06 Slides.pdf#page=15|S15]]).

### Spotlight metaphor

Spatial attention has been compared to a spotlight beam that can "shine" anywhere in the visual field. The metaphor can be extended: attention may be more like a zoom lens ([[COGS 101B Lecture 06 Slides.pdf#page=16|S16]]).

## Perceiving a coherent world: feature binding

Feature binding is the process by which visual features, such as color, form, motion and location, are combined to create the perception of a coherent object. It requires attention (Treisman, 1999) ([[COGS 101B Lecture 06 Slides.pdf#page=18|S18]]).

The evidence is illusory conjunctions. Subjects report the correct colors and the correct letters but are at chance at putting them together. They report combinations of features from two different stimuli. The features are "in there" but were never attached, because attention was devoted to remembering the black numbers ([[COGS 101B Lecture 06 Slides.pdf#page=19|S19]]).

> [!figure] Letter display: colored letters flanked by black numbers
> Colored letters sit between the black numbers 43 and 51. In the reported display, some circled letters carry a color that belonged to a different letter. ([[COGS 101B Lecture 06 Slides.pdf#page=19|S19]])

Feature integration theory is a two-stage model of how attention matters for binding ([[COGS 101B Lecture 06 Slides.pdf#page=20|S20]]):

```mermaid
flowchart LR
    O["Object"] --> A["Analyze into features"] --> B["Combine features"] --> P["Perception"]
```

[[COGS 101B Lecture 06 Slides.pdf#page=20|S20]]

In the pre-attentive stage an object's features are analyzed separately and are "free floating". In the focused attention stage the features are combined to create the percept of whole objects ([[COGS 101B Lecture 06 Slides.pdf#page=20|S20]]).

## Attention in the brain

Many brain regions work together, but the parietal and frontal lobes are key players ([[COGS 101B Lecture 06 Slides.pdf#page=21|S21]]).

> [!figure] Labeled brain diagram: attention regions
> A lateral brain view labels the superior parietal lobe, posterior area, temporoparietal junction, frontal eye field, anterior cingulate gyrus, frontal area, prefrontal area, thalamus, pulvinar and superior colliculus. Symbols mark each region as alerting, orienting or executive. Arrows point to the parietal and frontal cortex as involved in attention. ([[COGS 101B Lecture 06 Slides.pdf#page=21|S21]])

> [!definition]
> **Contralateral representation**: the hemispheres of the brain represent mainly the opposite side of the body, visual space and auditory space. ([[COGS 101B Lecture 06 Slides.pdf#page=22|S22]])

### Unilateral neglect

> [!definition]
> **Unilateral neglect**: an attentional disorder in which patients fail to report, respond or orient toward one side of space. It is often due to damage to the contralateral parietal lobe. ([[COGS 101B Lecture 06 Slides.pdf#page=23|S23]])

Contralateral representation explains the "contralateral" part: damage to one hemisphere's parietal lobe affects the opposite side of space ([[COGS 101B Lecture 06 Slides.pdf#page=22|S22]], [[COGS 101B Lecture 06 Slides.pdf#page=23|S23]]).

The rotating-object demonstration shows the neglect is tied to the patient's side of space and not to the object. A dumbbell has a purple circle on the left and a red circle on the right. The patient sees the red target. As the patient watches, the item rotates and the circles swap sides. The patient continues seeing the red target, which is now on the left ([[COGS 101B Lecture 06 Slides.pdf#page=24|S24]]).

### Balint's syndrome

> [!definition]
> **Balint's syndrome**: impaired perception of multiple objects at once and of the relationships between objects in a scene. Patients can't move their eyes toward a target object or reach for it. It follows damage to both parietal lobes. ([[COGS 101B Lecture 06 Slides.pdf#page=25|S25]])

A video clip follows; the slide gives no description ([[COGS 101B Lecture 06 Slides.pdf#page=26|S26]]).

## Divided attention

So far the focus has been on attending to one thing. The discussion asks whether you can purposefully distribute attention across tasks: always, never, or sometimes depending on the task ([[COGS 101B Lecture 06 Slides.pdf#page=28|S28]]). The prompts ask for times you succeeded or failed at doing two things at once, and hypotheses for when it works ([[COGS 101B Lecture 06 Slides.pdf#page=29|S29]]).

> [!definition]
> **Divided attention**: the effort to split your focus between multiple tasks or multiple inputs. ([[COGS 101B Lecture 06 Slides.pdf#page=30|S30]])

You can perform concurrent tasks only if you have the mental resources needed for both. If the two tasks combined need more than you have, divided attention fails. Whether you have the resources depends on the nature of the task and the novelty of the task ([[COGS 101B Lecture 06 Slides.pdf#page=30|S30]]).

### Nature of the task: specific vs. general resources

**Specificity of resources.** Similar tasks compete for similar resources, so performance drops more ([[COGS 101B Lecture 06 Slides.pdf#page=31|S31]]). Allport, Altoni, and Reynolds (1972) paired shadowing a voice (Task 1) with remembering spoken words, written words or pictures (Task 2). Reading the chart by the printed axis, errors in recognition were highest for words heard, lower for words seen, and lowest for pictures ([[COGS 101B Lecture 06 Slides.pdf#page=31|S31]]).

**General resources.** Dissimilar tasks can also compete and diminish performance. Some general resources seem to be required across all tasks (Strayer & Johnson, 2001) ([[COGS 101B Lecture 06 Slides.pdf#page=32|S32]]).

> [!figure] Three bar charts: cell phone and driving
> Panel A (fraction of lights missed) and panel B (reaction time, ms) each compare no cell phone with cell phone, and the cell-phone bar is taller in both. Panel C (success in simple highway navigation, percentage) compares driving while talking with a passenger against driving while conversing via cell phone, and the passenger bar is much taller. No values are printed on the bars. ([[COGS 101B Lecture 06 Slides.pdf#page=32|S32]])

A discussion asks why people navigate highways better when talking to a passenger than on the phone ([[COGS 101B Lecture 06 Slides.pdf#page=33|S33]]). A driving study covered over 2 million miles of driving, with 82 accidents and 771 near accidents. In 80% of crashes the drivers were inattentive, and 22% involved a cell phone. There was no difference between hands held and hands free ([[COGS 101B Lecture 06 Slides.pdf#page=34|S34]]).

### Task-general resources: executive control

> [!definition]
> **Executive control**: mechanisms that set goals and priorities, choose strategies, and control the sequences of cognitive processes. ([[COGS 101B Lecture 06 Slides.pdf#page=35|S35]])
>
> **Response selector**: a mechanism that seems to be required for selecting and initiating a response, physical or mental (such as beginning a memory search to make a decision). ([[COGS 101B Lecture 06 Slides.pdf#page=35|S35]])

**Stroop task (interference inhibition).** Reading words is an automatic process we can't turn off. Naming ink needs linguistic resources, but so does reading. When ink color and word conflict, you are slower to name the ink color because you first have to inhibit saying the color word ([[COGS 101B Lecture 06 Slides.pdf#page=36|S36]]). In the two-column display, column A shows nonwords in colored ink and column B shows color words in conflicting ink, which makes column B much harder ([[COGS 101B Lecture 06 Slides.pdf#page=49|S49]]).

> [!figure] Stroop display: Column A and Column B
> Column A lists letter strings (ZYP, QLEKF, SUWRG, XCIDB, WOPR, and repeats) in colored ink. Column B lists color words (RED, BLACK, YELLOW, BLUE, GREEN and so on) printed in ink colors that differ from the word. ([[COGS 101B Lecture 06 Slides.pdf#page=49|S49]])

Other tests of executive control are an arrow display (incongruent, congruent and neutral rows) and pictures with a conflicting label (a cow labeled "Cow", a cat labeled "Spider") ([[COGS 101B Lecture 06 Slides.pdf#page=37|S37]]). No further explanation is given.

**Prefrontal damage.** Patients with prefrontal cortex (PFC) damage have executive control deficits. They make more perseveration errors (spelled "preservation" in the materials). Their response selector malfunctions, so it is hard to switch rules. The Wisconsin card sorting task tests how well you switch between rules when sorting cards ([[COGS 101B Lecture 06 Slides.pdf#page=38|S38]]).

**Goal neglect** is trouble with planning seen in those with PFC damage ([[COGS 101B Lecture 06 Slides.pdf#page=40|S40]]). An earlier prompt invites you to copy a drawing ([[COGS 101B Lecture 06 Slides.pdf#page=39|S39]]).

> [!figure] Drawings: copies of a complex figure
> Two hand-drawn copies of a house-like geometric figure are shown. The right-hand copy is visibly more distorted and disorganized than the left. ([[COGS 101B Lecture 06 Slides.pdf#page=40|S40]])

### Task-specific resources: what you talk about matters

Talking on the phone might tap domain-specific resources in addition to the two domain-general ones ([[COGS 101B Lecture 06 Slides.pdf#page=41|S41]]). When people use language with motor or visual content, they engage their motor and perceptual systems in ways that reflect what the language is about (Glenberg & Kaschak, 2002). Reading "to open a jar you turn the lid counter clockwise" activates your motor map, and reading "the letters on a stop-sign are white" activates visual areas ([[COGS 101B Lecture 06 Slides.pdf#page=42|S42]]).

The driving-simulator experiment tests whether the topic of conversation affects driving. Participants follow a pace car, and braking reaction time and following accuracy are measured. The counterbalanced conditions are ([[COGS 101B Lecture 06 Slides.pdf#page=43|S43]]):

| Condition | Sentence |
| --- | --- |
| Motor | "to open a jar you turn the lid counter clockwise" |
| Vision | "the letters on a stop-sign are white" |
| Abstract | "the capital of North Dakota is Bismark" |
| Control | just driving |

The poll asks which result would be evidence that domain-specific resources contribute to poorer driving while talking on the phone ([[COGS 101B Lecture 06 Slides.pdf#page=44|S44]]). No answer is marked on the slide.

> [!figure] Two bar charts: braking RT and following distance to pace car, by condition
> Both charts have four bars: Motor, Visual, Abstract and Control. In the braking RT chart the control bar is the lowest, and the three sentence conditions are higher. In the following-distance chart a yellow box highlights the Abstract and Control bars, which are lower than the Motor and Visual bars. No values are printed on the bars. ([[COGS 101B Lecture 06 Slides.pdf#page=45|S45]])

### Novelty of the task: practice and automaticity

The second factor is novelty, restated from the earlier summary ([[COGS 101B Lecture 06 Slides.pdf#page=46|S46]]). Schneider and Shiffrin (1977) required two tasks: holding a target item in memory and attending to a series of distractors to decide whether the target is present ([[COGS 101B Lecture 06 Slides.pdf#page=47|S47]]).

> [!figure] Line graph: performance across trials
> A memory-set display (target 3) is followed by test frames of letters, one of which contains the target. Performance climbs over more than 1,200 trials, with a marker arrow near trial 600, but no exact values are printed. ([[COGS 101B Lecture 06 Slides.pdf#page=47|S47]])

Practice diminishes resource demands. Executive function isn't required for habits ([[COGS 101B Lecture 06 Slides.pdf#page=48|S48]]).

> [!definition]
> **Automaticity**: processing that occurs (1) without intention and (2) at a cost of little or no cognitive resources. ([[COGS 101B Lecture 06 Slides.pdf#page=48|S48]])

Reading words is automatic, which is why the Stroop column B is harder ([[COGS 101B Lecture 06 Slides.pdf#page=49|S49]]).

| Automatic tasks ("mental reflexes") | Controlled tasks |
| --- | --- |
| Little attention required | Attention required |
| Require little flexibility | Require flexibility |
| Run in parallel | Run in serial |
| Resistant to interference | Interferable |
| Examples: driving on an open road, locking your door, reading words | Examples: driving in traffic, taking quizzes |

Source: [[COGS 101B Lecture 06 Slides.pdf#page=50|S50]]

> [!figure] Photo: an adult walking with a toddler
> Arrows label the toddler's walking as controlled processing and the adult's as automatic processing. ([[COGS 101B Lecture 06 Slides.pdf#page=51|S51]])

A discussion asks whether to change California's driving laws, using the terms task-general resources, task-specific resources, practice, automaticity, automatic processing and controlled processing. The law as stated bans handheld phone calls and reading or writing texts while driving, allows hands-free systems, and prohibits all phone use under age 18 ([[COGS 101B Lecture 06 Slides.pdf#page=52|S52]]).

## "Multitasking" is task switching

Many tasks are controlled processes that never become automatic, so we aren't really multitasking but rapidly switching tasks. Switching costs are slower and less accurate performance on a new task after switching from a different one. Rubinstein, Meyers and Evans (2001) describe two distinct, complementary stages ([[COGS 101B Lecture 06 Slides.pdf#page=53|S53]]):

```mermaid
flowchart LR
    A["Goal shifting:<br/>I want to do this instead of that"] --> B["Rule activation:<br/>turn off the rules for that,<br/>turn on the rules for this"]
```

[[COGS 101B Lecture 06 Slides.pdf#page=53|S53]]

The successive-task procedure is a modification of the Wisconsin Card Sorting Task. The low-complexity task uses one perceptual dimension and the high-complexity task uses two. Switching makes each task take longer, and the switching cost is greater when tasks are complex ([[COGS 101B Lecture 06 Slides.pdf#page=54|S54]]).

> [!figure] Bar chart: reaction time by rule complexity, alternating vs. repetitive blocks
> Mean reaction time (ms) is plotted for low and high rule complexity. Alternating-task blocks are taller than repetitive-task blocks in both groups, and the gap is larger for high complexity. No values are printed. ([[COGS 101B Lecture 06 Slides.pdf#page=54|S54]])

The second study design crosses familiarity with rule complexity, using arithmetic: low familiarity and low complexity is subtraction, low familiarity and high complexity is division, high familiarity and low complexity is addition, and high familiarity and high complexity is multiplication ([[COGS 101B Lecture 06 Slides.pdf#page=55|S55]]). Switching costs are higher when you switch from a familiar to an unfamiliar task ([[COGS 101B Lecture 06 Slides.pdf#page=55|S55]]).

> [!figure] Bar chart: switching-time cost by rule complexity and familiarity
> Switching-time cost (ms) is shown for low and high rule complexity, for "unfamiliar (from familiar)" and "familiar (from unfamiliar)" switches. The unfamiliar (from familiar) bar is taller in both groups, and costs are far larger at high complexity. No values are printed. ([[COGS 101B Lecture 06 Slides.pdf#page=55|S55]])

Switching between tasks reduces efficiency. Even brief mental blocks from shifting between tasks can cost as much as 40 percent of someone's productive time (Rubinstein, Meyers, & Evans, 2001). Switching between complex tasks has greater costs, and going from familiar to unfamiliar has greater costs ([[COGS 101B Lecture 06 Slides.pdf#page=56|S56]]).

**Attentional residue** (Leroy, 2009): it is difficult to transition attention away from an unfinished task, and subsequent performance suffers. The experiment has three steps ([[COGS 101B Lecture 06 Slides.pdf#page=57|S57]]):

```mermaid
flowchart LR
    A["Task A:<br/>word puzzle game"] --> B["Lexical decision task:<br/>target words related to Task A"] --> C["Task B:<br/>review resumes (memory test)"]
```

People who did not finish Task A before switching to Task B were faster at the lexical decision task and performed worse on Task B ([[COGS 101B Lecture 06 Slides.pdf#page=57|S57]]).

> [!warning] Common confusion
> Transitioning attention away from an unfinished task is difficult, and later performance suffers. People who did not finish Task A were faster at the lexical decision task and did worse on Task B. ([[COGS 101B Lecture 06 Slides.pdf#page=57|S57]])

## Know for the exam

- [ ] Say what attention is for: selecting relevant perceptual information, perceiving a coherent world, and sustaining behavior ([[COGS 101B Lecture 06 Slides.pdf#page=58|S58]]).
- [ ] Describe contextual cueing and the two experiments (find the T; find the symmetric shape) ([[COGS 101B Lecture 06 Slides.pdf#page=3|S3]], [[COGS 101B Lecture 06 Slides.pdf#page=4|S4]]).
- [ ] Explain the ways attention enhances processing: valid-cue advantage, same object advantage, finer detail, higher perceived contrast, and the attractiveness effect ([[COGS 101B Lecture 06 Slides.pdf#page=5|S5]], [[COGS 101B Lecture 06 Slides.pdf#page=6|S6]], [[COGS 101B Lecture 06 Slides.pdf#page=8|S8]], [[COGS 101B Lecture 06 Slides.pdf#page=11|S11]], [[COGS 101B Lecture 06 Slides.pdf#page=15|S15]]).
- [ ] Define feature binding, illusory conjunctions and feature integration theory's two stages ([[COGS 101B Lecture 06 Slides.pdf#page=18|S18]], [[COGS 101B Lecture 06 Slides.pdf#page=19|S19]], [[COGS 101B Lecture 06 Slides.pdf#page=20|S20]]).
- [ ] Define contralateral representation, unilateral neglect and Balint's syndrome, with the lesion location for each ([[COGS 101B Lecture 06 Slides.pdf#page=22|S22]], [[COGS 101B Lecture 06 Slides.pdf#page=23|S23]], [[COGS 101B Lecture 06 Slides.pdf#page=25|S25]]).
- [ ] State when divided attention succeeds or fails, and separate specific from general resources with evidence ([[COGS 101B Lecture 06 Slides.pdf#page=30|S30]], [[COGS 101B Lecture 06 Slides.pdf#page=31|S31]], [[COGS 101B Lecture 06 Slides.pdf#page=32|S32]]).
- [ ] Define executive control and response selector, and explain the Stroop task, perseveration errors and goal neglect ([[COGS 101B Lecture 06 Slides.pdf#page=35|S35]], [[COGS 101B Lecture 06 Slides.pdf#page=36|S36]], [[COGS 101B Lecture 06 Slides.pdf#page=38|S38]], [[COGS 101B Lecture 06 Slides.pdf#page=40|S40]]).
- [ ] Explain the motor, vision, abstract and control driving conditions ([[COGS 101B Lecture 06 Slides.pdf#page=43|S43]], [[COGS 101B Lecture 06 Slides.pdf#page=44|S44]]).
- [ ] Define automaticity and contrast automatic with controlled tasks ([[COGS 101B Lecture 06 Slides.pdf#page=48|S48]], [[COGS 101B Lecture 06 Slides.pdf#page=50|S50]]).
- [ ] Explain switching costs, the two stages (goal shifting, rule activation), the effects of complexity and familiarity, and attentional residue ([[COGS 101B Lecture 06 Slides.pdf#page=53|S53]], [[COGS 101B Lecture 06 Slides.pdf#page=54|S54]], [[COGS 101B Lecture 06 Slides.pdf#page=55|S55]], [[COGS 101B Lecture 06 Slides.pdf#page=57|S57]]).
