# COGS 101B Lecture 06: Attention 2

## What this lecture is about

Attention does four jobs: it selects relevant perceptual information, enhances it, lets you perceive a coherent world, and sustains behavior by selecting actions ([[COGS 101B Lecture 06 Slides.pdf#page=17|S2.17]]). Here the first three are finished (what attention does to perception, how it binds features, what happens when parietal cortex is damaged) and then turns to the fourth: what limits your ability to do two things at once, and why "multitasking" is really task switching. Attention is not a single mechanism but a set of coordinated processes across distinct neural networks ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=1|S1.1]]).

## Attention guides search and enhances what it selects

### Context guides where you look

Search is not blind. Asked to find a lemon in a market photograph, you check the carts and people's hands, not the rooftops: you use contextual cueing based on your schema of lemons ([[COGS 101B Lecture 06 Slides.pdf#page=2|S2.2]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=1|S1.1]]).

Contextual cueing is learned without awareness. In a task where observers find a target T, some scenes repeat across many trials. Observers use the repeated context to guide search even though they are not aware they had ever seen the scene, so the implicitly learned spatial layout guides attention ([[COGS 101B Lecture 06 Slides.pdf#page=3|S2.3]]). A second version asks observers to find a vertically symmetric shape; in the "old" scenes the shapes co-varied (the same objects were presented together), and that implicitly learned co-variation also guides attention ([[COGS 101B Lecture 06 Slides.pdf#page=4|S2.4]]). The behavioral signature: reaction times drop faster across epochs for repeated ("old") contexts than for new ones ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=1|S1.1]]).

> [!warning] Common confusion
> Contextual cueing is not conscious memorization of where the target was. Observers do not know the scenes repeat; the learning is implicit ([[COGS 101B Lecture 06 Slides.pdf#page=3|S2.3]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=6|S1.6]]).

### Attention improves processing where it is directed

Information processing is more effective at the place where attention is directed. This was first shown by pre-cuing a relevant location (Posner et al., 1978) ([[COGS 101B Lecture 06 Slides.pdf#page=5|S2.5]]). Four classic demonstrations, with their numbers:

| Phenomenon | Researchers | Setup and finding | What it shows |
| --- | --- | --- | --- |
| Location-based pre-cueing | Posner et al. (1978) | Spatial arrow cues direct focus before the target appears. Valid cues give faster RT (~240 ms); invalid cues give slower RT (~305 ms). | Processing is more efficient where attention is pre-allocated. [[COGS 101B Lecture 06 OneNote Notes.pdf#page=2\|S1.2]] |
| Same-object advantage | Egly et al. (1994) | A cue appears at one end of a rectangle. Target at the cued location: 324 ms; same object, non-cued end: 358 ms; different object, equal distance: 374 ms. | The attentional "spotlight" spreads across the whole object. [[COGS 101B Lecture 06 Slides.pdf#page=6\|S2.6]] |
| Fine spatial resolution | Carrasco et al. (2002) | Covert attention via transient cues; detect tiny gaps in circles. Valid cues gave higher accuracy (% correct) at all gap sizes (3-8 arc min). | Attention enhances the quality of the stimulus representation through finer spatial resolution. [[COGS 101B Lecture 06 Slides.pdf#page=8\|S2.8]] |
| Perceived contrast | Carrasco et al. (2004) | To make people pick the cued and uncued items equally (50%), the uncued item needed significantly more contrast. | Attention makes the attended item look higher in contrast, so it stands out from its background. [[COGS 101B Lecture 06 Slides.pdf#page=11\|S2.11]] |

([[COGS 101B Lecture 06 OneNote Notes.pdf#page=2|S1.2]]; [[COGS 101B Lecture 06 Slides.pdf#page=6|S2.6]]; [[COGS 101B Lecture 06 Slides.pdf#page=8|S2.8]]; [[COGS 101B Lecture 06 Slides.pdf#page=11|S2.11]])

The Egly result has a layout worth picturing. Two parallel rectangles stand side by side; the cue marks one end (A) of the right-hand rectangle, so the other end of that rectangle is B, and the left-hand rectangle's ends are C and D. After the cue goes off, the target appears and RT is measured ([[COGS 101B Lecture 06 Slides.pdf#page=6|S2.6]]).

```mermaid
flowchart LR
    A["A: cued end of Rectangle 1: 324 ms"] --- B["B: other end, same rectangle: 358 ms"]
    C["C: different rectangle, same distance as B: 374 ms"]
```

Cited: ([[COGS 101B Lecture 06 Slides.pdf#page=6|S2.6]])

The key comparison is B against C. Both are equally far from the cue in space, yet B is faster because it belongs to the cued object ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=6|S1.6]]). So attention is not only a spotlight that sits at a spot; it extends to the entire object ([[COGS 101B Lecture 06 Slides.pdf#page=6|S2.6]]).

> [!figure] Line graph: accuracy by gap size for valid and invalid cues
> Percent correct rises with gap size (3, 4, 8 arc min) for both cue types, and the valid-cue line sits above the invalid-cue line at every gap size, so the benefit of a valid cue is present even for the smallest gaps. ([[COGS 101B Lecture 06 Slides.pdf#page=8|S2.8]])

Seeing this for yourself: keep your eyes on the center, attend to the spot with the spinning cue, and judge whether the hole in the circle is on the left or right. Attending without moving the eyes is covert attention, and it does more than move the spotlight: it also enhances visual processing of what is in the spotlight ([[COGS 101B Lecture 06 Slides.pdf#page=7|S2.7]]).

> [!figure] Image pair: two Gabor patches, cued and uncued
> A faint striped patch labeled "Cued" sits next to a stripier, higher-contrast patch labeled "Uncued". Observers choose the two equally often even though the uncued patch has clearly more contrast, which is the evidence that attention raises perceived contrast. ([[COGS 101B Lecture 06 Slides.pdf#page=11|S2.11]])

### From contrast to attractiveness

Higher-contrast faces are judged more attractive. So the open question is whether an attentional cue could make a face seem higher in contrast and hence more attractive ([[COGS 101B Lecture 06 Slides.pdf#page=12|S2.12]]; [[COGS 101B Lecture 06 Slides.pdf#page=13|S2.13]]). In the test trials the exact same face appears on both sides, and a brief cue (a dot) precedes one side. The cued face was judged more attractive more than 70% of the time ([[COGS 101B Lecture 06 Slides.pdf#page=15|S2.15]]). Since the two faces are physically identical, the difference comes only from attention.

> [!figure] Trial sequence: cued identical faces
> A trial runs through a fixation screen (1,000-1,500 ms), a dot cue on one side (70 ms), a blank (58 ms), the two identical faces (58 ms), and then a blank. The cued face, not the uncued one, is picked as more attractive. ([[COGS 101B Lecture 06 Slides.pdf#page=15|S2.15]])

Finally, the spotlight metaphor: spatial attention has been compared to a spotlight beam that can shine anywhere in the visual field, and the metaphor can be extended: maybe it is more like a zoom lens ([[COGS 101B Lecture 06 Slides.pdf#page=16|S2.16]]). The zoom lens can expand or contract in spatial scale while adjusting resolution ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=2|S1.2]]).

## Feature binding

Features such as color, form, motion and location are initially processed separately. Feature binding is the process by which they are combined to create the perception of a coherent object, and it requires attention (Treisman, 1999) ([[COGS 101B Lecture 06 Slides.pdf#page=18|S2.18]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=2|S1.2]]).

Feature integration theory (FIT) is a two-stage model that makes attention central to binding ([[COGS 101B Lecture 06 Slides.pdf#page=20|S2.20]]):

```mermaid
flowchart LR
    O["OBJECT"] --> P["Preattentive stage: analyze into features"]
    P --> F["Focused attention stage: combine features via attention"]
    F --> R["PERCEPTION"]
```

Cited: ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=2|S1.2]])

In the preattentive stage an object's features are analyzed separately and are "free floating". In the focused attention stage they are combined to create the percept of whole objects ([[COGS 101B Lecture 06 Slides.pdf#page=20|S2.20]]).

The evidence is illusory conjunctions. When attention is devoted to remembering black numbers, subjects report the correct colors and the correct letters but are at chance at putting them together, producing combinations of features from two different stimuli. The features are "in there"; they just have not been attached ([[COGS 101B Lecture 06 Slides.pdf#page=19|S2.19]]). For example, with the display 43 AGT BSL 51, people can report that green and an S were present yet claim to have seen a green S ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=3|S1.3]]).

> [!figure] Letter display: black numbers flanking colored letters
> Left, a colored letter array sits between the black numbers 43 and 51 (the attention-demanding task). Right, a later response display circles letters such as Z, J and L: the reported colors and letters were correct, but combined wrongly across stimuli. ([[COGS 101B Lecture 06 Slides.pdf#page=19|S2.19]])

> [!warning] Common confusion
> Illusory conjunctions are not errors of feature extraction. Extraction in the preattentive stage is fine; what fails is binding, because focal attention is busy elsewhere ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=6|S1.6]]).

## Attention in the brain and its disorders

Attention depends on coordinated activity of multiple brain regions, but the parietal and frontal lobes are key players ([[COGS 101B Lecture 06 Slides.pdf#page=21|S2.21]]). The brain figure marks three networks:

| Network | Regions | Job |
| --- | --- | --- |
| Alerting | Posterior area, thalamus, frontal area | Maintains readiness and alertness |
| Orienting | Superior parietal lobe, temporoparietal junction, frontal eye field, pulvinar, superior colliculus | Selects spatial locations and sensory inputs [[COGS 101B Lecture 06 OneNote Notes.pdf#page=3\|S1.3]] |
| Executive | Anterior cingulate gyrus, prefrontal area | Resolves conflict, switches rules, sets priorities [[COGS 101B Lecture 06 OneNote Notes.pdf#page=3\|S1.3]] |

Membership follows the color-coded markers in the figure ([[COGS 101B Lecture 06 Slides.pdf#page=21|S2.21]]). The notes list the regions slightly differently: they put the thalamus, pulvinar and superior colliculus under alerting and the frontal area under executive ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=3|S1.3]]).

> [!definition] Contralateral representation
> The hemispheres of the brain represent mainly the opposite side of the body and of visual and auditory space ([[COGS 101B Lecture 06 Slides.pdf#page=22|S2.22]]).

### Unilateral neglect

Unilateral neglect is an attentional disorder in which patients fail to report, respond or orient toward one side of space, often because of damage to the contralateral parietal lobe ([[COGS 101B Lecture 06 Slides.pdf#page=23|S2.23]]). Most commonly it is right parietal damage causing left-sided neglect. Typical behaviors: eating from only one half of a plate, drawing clock numbers all on one side, shaving half the face ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=3|S1.3]]).

Neglect is not purely about space. In the rotating-barbell experiment the patient initially sees a barbell with a red circle on one end and attends to the red target. As the patient watches, the barbell rotates, and the patient continues to see the targets in red ([[COGS 101B Lecture 06 Slides.pdf#page=24|S2.24]]). Even after the red circle has moved into the neglected side of space, attention stays locked onto the object. So attention can be object-based, not only space-based ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=3|S1.3]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=7|S1.7]]).

> [!figure] Diagram: barbell rotating, target stays red
> Three stages: the barbell as first seen (purple circle on the left, red circle on the right), the barbell mid-rotation with curved arrows, and the final state with the red circle now on the left. The patient's targets stay the red circle throughout. ([[COGS 101B Lecture 06 Slides.pdf#page=24|S2.24]])

### Balint's syndrome

Balint's syndrome follows damage to both parietal lobes. Patients are impaired at perceiving multiple objects simultaneously and at evaluating the relationship between multiple objects in a scene; they cannot move the eyes toward a target object or reach for one ([[COGS 101B Lecture 06 Slides.pdf#page=25|S2.25]]). The technical terms are simultanagnosia (perceiving multiple objects at once), optic apraxia (directing eye movements) and optic ataxia (reaching accurately). The Cookie Theft picture is the example of the relationship deficit ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=3|S1.3]]).

| | Unilateral neglect | Balint's syndrome |
| --- | --- | --- |
| Damage | One side: the contralateral parietal lobe (usually right) [[COGS 101B Lecture 06 Slides.pdf#page=23\|S2.23]] | Both parietal lobes [[COGS 101B Lecture 06 Slides.pdf#page=25\|S2.25]] |
| Core symptom | Fails to report, respond or orient to one side of space | Cannot perceive multiple objects at once, evaluate their relationships, direct the eyes or reach [[COGS 101B Lecture 06 Slides.pdf#page=25\|S2.25]] |

([[COGS 101B Lecture 06 Slides.pdf#page=23|S2.23]]; [[COGS 101B Lecture 06 Slides.pdf#page=25|S2.25]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=8|S1.8]])

## Divided attention: when can you do two things at once?

Divided attention is the effort to split your focus between multiple tasks or inputs. You can perform concurrent tasks only if you have the mental resources needed for both. If the two tasks combined require more than you have, divided attention fails. Whether you have the resources depends on the nature of the task and on its novelty ([[COGS 101B Lecture 06 Slides.pdf#page=30|S2.30]]). So dividing attention is sometimes possible, depending on the task.

### Specific resources: similar tasks compete

Similar tasks compete for similar resources, which hurts performance more ([[COGS 101B Lecture 06 Slides.pdf#page=31|S2.31]]). In Allport, Antonis and Reynolds (1972), people shadowed a voice while remembering either spoken words, written words or pictures. Recognition errors were highest for spoken words, moderate for written words and lowest for pictures ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]). Shadowing and remembering spoken words use the same audio-verbal pool.

> [!figure] Bar chart: recognition errors by type of remembered item
> Three bars while shadowing a voice: words heard (tallest, a little under 50 errors), words seen (about 30) and pictures (shortest, under 10). The overlap in modality between the tasks predicts the interference. ([[COGS 101B Lecture 06 Slides.pdf#page=31|S2.31]])

### General resources: dissimilar tasks also compete

Dissimilar tasks can also compete. Some general resources seem to be required across all tasks ([[COGS 101B Lecture 06 Slides.pdf#page=32|S2.32]]). The proof is cell-phone driving (Strayer & Johnson, 2001): while conversing on a phone in a driving simulator, missed red lights rose from about 2.8% to about 7%, reaction times rose by about 50 ms, and success at simple highway navigation fell from about 88% to about 50% ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]).

> [!figure] Three bar charts: driving with and without a cell phone
> Panel A, fraction of lights missed, is higher with a cell phone than without. Panel B, reaction time, is higher with a cell phone. Panel C, success in simple highway navigation, is much higher when talking with a passenger than when conversing via cell phone. ([[COGS 101B Lecture 06 Slides.pdf#page=32|S2.32]])

Real-world data agree: over 2 million miles of driving there were 82 accidents and 771 near accidents; in 80% of crashes the drivers were inattentive and 22% involved a cell phone. There was no difference between hands-held and hands-free phones ([[COGS 101B Lecture 06 Slides.pdf#page=34|S2.34]]). A passenger differs from a phone caller because a passenger shares the driving environment and can adjust the conversation as traffic gets hazardous, while a caller cannot see road conditions ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]).

### Task-general resources: executive control and the response selector

> [!definition] Executive control and response selector
> Executive control is the set of mechanisms that set goals and priorities, choose strategies and control the sequence of cognitive processes. The response selector is the mechanism that seems to be required for selecting and initiating a response, physical or mental (for example, beginning a memory search to make a decision). Both are task-general resources ([[COGS 101B Lecture 06 Slides.pdf#page=35|S2.35]]).

Three tests of executive control:

- **Stroop task (interference inhibition).** Reading words is automatic; we cannot turn it off. When ink color and word conflict we are slower to name the ink color because we first have to inhibit saying the color word ([[COGS 101B Lecture 06 Slides.pdf#page=36|S2.36]]). Column A is nonsense letters in colored ink; column B is color words printed in conflicting inks, which is why B is much harder ([[COGS 101B Lecture 06 Slides.pdf#page=49|S2.49]]).
- **Flanker task.** Arrow rows are incongruent, congruent or neutral ([[COGS 101B Lecture 06 Slides.pdf#page=37|S2.37]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]).
- **Wisconsin Card Sorting Task.** Measures how well you switch between rules (sort by color, shape or number) ([[COGS 101B Lecture 06 Slides.pdf#page=38|S2.38]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]).

| Flanker condition | Display |
| --- | --- |
| Incongruent | → → ← → → |
| Congruent | ← ← ← ← ← |
| Neutral | □ □ ← □ □ |

([[COGS 101B Lecture 06 Slides.pdf#page=37|S2.37]])

Damage to prefrontal cortex (PFC) causes executive control deficits. Patients make more perseveration errors, because their response selector malfunctions and it is hard to switch rules ([[COGS 101B Lecture 06 Slides.pdf#page=38|S2.38]]). They also show goal neglect, trouble with planning ([[COGS 101B Lecture 06 Slides.pdf#page=40|S2.40]]); the notes use disorganized copying of the Rey-Osterrieth figure as the example ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]).

> [!figure] Drawings: copies of a complex geometric figure
> Two hand-drawn house-like figures of triangles and lines, labeled goal neglect: the left copy is relatively organized, and the right copy is distorted and disorganized, illustrating goal neglect in planning. ([[COGS 101B Lecture 06 Slides.pdf#page=40|S2.40]])

### Domain-specific resources inside a phone call

Talking on a phone taps domain-general resources, but could it also tap domain-specific ones ([[COGS 101B Lecture 06 Slides.pdf#page=41|S2.41]])? When people use language with motor or visual content they engage their motor and perceptual systems in ways that reflect what the language is about (Glenberg & Kaschak, 2002). Reading "to open a jar you turn the lid counter clockwise" activates your motor map; reading "the letters on a stop-sign are white" activates visual areas ([[COGS 101B Lecture 06 Slides.pdf#page=42|S2.42]]).

The driving study asks whether what you talk about changes how you drive. Participants follow a pace car, and braking RT and following accuracy are measured in four counterbalanced conditions ([[COGS 101B Lecture 06 Slides.pdf#page=43|S2.43]]):

| Condition | Content |
| --- | --- |
| Motor | "to open a jar you turn the lid counter clockwise" |
| Vision | "the letters on a stop-sign are white" |
| Abstract | "the capital of North Dakota is Bismark" |
| Control | just driving |

Evidence for domain-specific resources would be driving that is worse only with the motor and visual sentences (answer E on the in-class question) ([[COGS 101B Lecture 06 Slides.pdf#page=44|S2.44]]). That is what the following-distance data show. Braking RT is elevated in all three sentence conditions relative to control, which points to domain-general demand. Following distance to the pace car gets worse only in the Motor and Visual conditions and stays normal for Abstract, which points to domain-specific motor and visual resources ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]; [[COGS 101B Lecture 06 Slides.pdf#page=45|S2.45]]).

> [!figure] Two bar charts: braking RT and following distance by condition
> Left, braking RT: the Motor, Visual and Abstract bars are all taller than Control. Right, following distance to the pace car: Motor and Visual are higher, while Abstract and Control (outlined in yellow) are about equal. ([[COGS 101B Lecture 06 Slides.pdf#page=45|S2.45]])

> [!warning] Common confusion
> The two measures answer different questions. Braking RT slows for every sentence type, abstract included, so it reflects general resource competition. Only following distance separates motor and visual content from abstract content, so it is the evidence for domain-specific resources ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=7|S1.7]]).

### Practice and automaticity

Novelty matters because practice diminishes resource demands; executive function is not required for habits ([[COGS 101B Lecture 06 Slides.pdf#page=48|S2.48]]).

> [!definition] Automaticity
> Processing that occurs (1) without intention and (2) at a cost of little or no cognitive resources ([[COGS 101B Lecture 06 Slides.pdf#page=48|S2.48]]).

Schneider and Shiffrin (1977) used two tasks together: hold a target item in memory, and attend to a series of distractor frames to decide whether the target is present ([[COGS 101B Lecture 06 Slides.pdf#page=47|S2.47]]). Automaticity develops through extensive practice on consistent tasks (for example, numbers versus letters); novel or complex tasks with varied mappings (changing targets) need controlled processing ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=5|S1.5]]).

> [!figure] Learning curve and display: Schneider and Shiffrin
> A memory set shows a single item (3) and test frames show letter grids, one of which contains the 3. A line graph of performance over trials climbs from roughly 55-60 at the start to roughly 90 after about 1,500 trials. ([[COGS 101B Lecture 06 Slides.pdf#page=47|S2.47]])

| | Automatic ("mental reflexes") | Controlled |
| --- | --- | --- |
| Attention needed | Little or none | Substantial |
| Intention | Occurs without conscious intent | Deliberate |
| Flexibility | Little; rigid | Flexible |
| Run in | Parallel | Serial |
| Interference | Resistant | Interferable |
| Examples | Driving on an open road, locking your door, reading words | Driving in traffic, taking quizzes [[COGS 101B Lecture 06 Slides.pdf#page=50\|S2.50]] |

([[COGS 101B Lecture 06 Slides.pdf#page=50|S2.50]]; [[COGS 101B Lecture 06 OneNote Notes.pdf#page=5|S1.5]])

> [!figure] Photo: an adult guiding a toddler walking
> An adult walks while holding a toddler's hands; the adult is labeled "Automatic Processing" and the toddler "Controlled Processing". Walking costs the adult almost no attention but demands the toddler's. ([[COGS 101B Lecture 06 Slides.pdf#page=51|S2.51]])

California law: drivers may not use mobile phones for calling or for reading or writing text messages while driving on a public road, but may call or text with a hands-free system installed, and under-18 drivers may not use phones even hands-free ([[COGS 101B Lecture 06 Slides.pdf#page=52|S2.52]]). Because hands-free and hand-held phones showed no difference in impairment ([[COGS 101B Lecture 06 Slides.pdf#page=34|S2.34]]), the hands-free exception does not remove the general-resource cost.

## "Multitasking" is task switching

Many tasks are controlled processes that never become automatic, so we are not really multitasking but rapidly switching between tasks. Switching costs are slower and less accurate performance on a new task after switching from a different one ([[COGS 101B Lecture 06 Slides.pdf#page=53|S2.53]]). Rubinstein, Meyer and Evans (2001) describe two distinct, complementary stages:

1. **Goal shifting:** "I want to do this instead of that." ([[COGS 101B Lecture 06 Slides.pdf#page=53|S2.53]])
2. **Rule activation:** "I am turning off the rules for that and turning on the rules for this." ([[COGS 101B Lecture 06 Slides.pdf#page=53|S2.53]])

([[COGS 101B Lecture 06 Slides.pdf#page=53|S2.53]])

Their successive-task procedure is a modification of the Wisconsin Card Sorting Task. Switching makes each task take longer, and the cost is greater when the tasks are complex (two perceptual dimensions rather than one) ([[COGS 101B Lecture 06 Slides.pdf#page=54|S2.54]]). The cost is also higher when switching from a familiar task to an unfamiliar one ([[COGS 101B Lecture 06 Slides.pdf#page=55|S2.55]]). Even brief mental blocks from shifting can cost as much as 40 percent of someone's productive time ([[COGS 101B Lecture 06 Slides.pdf#page=56|S2.56]]).

| | Low rule complexity | High rule complexity |
| --- | --- | --- |
| **Low familiarity** | Subtraction | Division |
| **High familiarity** | Addition | Multiplication |

([[COGS 101B Lecture 06 Slides.pdf#page=55|S2.55]])

> [!figure] Bar chart: reaction time in alternating vs. repetitive blocks
> Mean reaction time is plotted for low and high rule complexity. Alternating-task blocks are slower than repetitive-task blocks at both levels, and the gap is larger at high complexity. ([[COGS 101B Lecture 06 Slides.pdf#page=54|S2.54]])

> [!figure] Bar chart: switching-time cost by complexity and familiarity
> Switching-time cost is near zero to small for low-complexity rules and much larger for high-complexity rules. At each level, the unfamiliar-from-familiar bar is higher than the familiar-from-unfamiliar bar. ([[COGS 101B Lecture 06 Slides.pdf#page=55|S2.55]])

### Attentional residue

Attentional residue (Leroy, 2009): it is difficult to transition attention away from an unfinished task, and later task performance suffers ([[COGS 101B Lecture 06 Slides.pdf#page=57|S2.57]]). The experiment has three steps:

1. Task A: a word puzzle game.
2. Lexical decision task, with target words related to Task A.
3. Task B: review resumes (memory test).

People who did not finish Task A before switching to Task B were faster at the lexical decision task and performed worse on Task B ([[COGS 101B Lecture 06 Slides.pdf#page=57|S2.57]]). Lingering activation of Task A words is the residue ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=5|S1.5]]).

> [!warning] Common confusion
> Faster responses on the Task A words do not mean better performance overall: the same people did worse on Task B ([[COGS 101B Lecture 06 Slides.pdf#page=57|S2.57]]).

## Know for the exam

- [ ] Name the four functions of attention and say which are covered here ([[COGS 101B Lecture 06 Slides.pdf#page=17|S2.17]]).
- [ ] Explain contextual cueing and why it is implicit ([[COGS 101B Lecture 06 Slides.pdf#page=3|S2.3]]; [[COGS 101B Lecture 06 Slides.pdf#page=4|S2.4]]).
- [ ] Describe the designs and results of Posner (valid vs. invalid cues), Egly (same-object advantage), Carrasco 2002 (finer resolution) and Carrasco 2004 (perceived contrast), and the cued-face attractiveness result ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=2|S1.2]]; [[COGS 101B Lecture 06 Slides.pdf#page=15|S2.15]]).
- [ ] State feature integration theory's two stages and explain how illusory conjunctions support it ([[COGS 101B Lecture 06 Slides.pdf#page=20|S2.20]]; [[COGS 101B Lecture 06 Slides.pdf#page=19|S2.19]]).
- [ ] Contrast unilateral neglect and Balint's syndrome by damage and symptoms, and explain what the rotating-barbell experiment shows ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=8|S1.8]]; [[COGS 101B Lecture 06 Slides.pdf#page=24|S2.24]]).
- [ ] Distinguish specific from general resources with Allport et al. and Strayer & Johnson, and read the driving-study pattern (braking RT vs. following distance) ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=4|S1.4]]).
- [ ] Define executive control, the response selector, perseveration errors and goal neglect, and name the Stroop, Flanker and Wisconsin Card Sorting tests ([[COGS 101B Lecture 06 Slides.pdf#page=36|S2.36]]; [[COGS 101B Lecture 06 Slides.pdf#page=37|S2.37]]; [[COGS 101B Lecture 06 Slides.pdf#page=38|S2.38]]).
- [ ] Compare automatic and controlled processing and say how practice produces automaticity ([[COGS 101B Lecture 06 Slides.pdf#page=50|S2.50]]; [[COGS 101B Lecture 06 Slides.pdf#page=48|S2.48]]).
- [ ] Explain switching costs, the two stages of switching, what raises the cost, and attentional residue ([[COGS 101B Lecture 06 Slides.pdf#page=53|S2.53]]; [[COGS 101B Lecture 06 Slides.pdf#page=54|S2.54]]; [[COGS 101B Lecture 06 Slides.pdf#page=55|S2.55]]; [[COGS 101B Lecture 06 Slides.pdf#page=56|S2.56]]; [[COGS 101B Lecture 06 Slides.pdf#page=57|S2.57]]).
- [ ] Link experimental designs to the constructs they test: Posner, Egly, Carrasco, Strayer, Schneider & Shiffrin, Rubinstein with FIT, domain-specific vs. general resources and executive control ([[COGS 101B Lecture 06 OneNote Notes.pdf#page=8|S1.8]]).
