# COGS 101B — Lecture 05: Attention 1

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide provides an exhaustive, source-grounded active-recall breakdown of COGS 101B Lecture 5 ("Attention 1"). It synthesizes statistical learning mechanisms, foundational definitions of attention from William James, capacity limitations, and selective attention paradigms (Cherry's dichotic listening, change blindness, inattentional blindness, and the attentional blink). Furthermore, it evaluates classic bottleneck models of selective attention (Broadbent's Filter Model, Treisman's Attenuation Model, and Late Selection Models), details Lavie & Tsal's Perceptual Load Theory, and analyzes spatial attention through the spotlight metaphor, visual search dynamics (parallel vs. serial), and contextual cueing via cognitive schemas.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Statistical Learning & Pattern Recognition Review
- **Statistical Learning Definition:** The continuous, domain-general extraction of patterns, structures, and regularities from environmental input.
- **Domain-General Learning Mechanism:** The theoretical construct that humans are born with neural mechanisms designed to support and guide learning broadly across varied information types and modalities (visual, auditory, spatial), rather than relying strictly on domain-specific modules.
- **Infant Visual Statistical Learning (Kirkham et al., 2002):**
  - Demonstrated in 2-, 5-, and 8-month-old infants using continuous visual shape sequences.
  - Shapes appeared in predictable transition pairs ($p = 1.0$ within pairs; $p = 0.33$ across pair boundaries).
  - **Empirical Finding:** Infants across all tested age groups exhibited significantly longer mean looking times for novel sequences compared to familiar sequences, proving infants track visual transitional probabilities.
  - **Developmental Trend:** Overall baseline looking times decrease naturally with age (2-month-olds: ~23–33s; 5-month-olds: ~8–12s; 8-month-olds: ~6–10s).
- **Theoretical Debates:** Ongoing scientific discussions investigate what specific data types are tracked, why they are tracked, and nature vs. nurture predispositions for extracting specific statistical structures.
- **Statistical Learning vs. Pattern Recognition:**
  - *Statistical Learning:* The active learning mechanism facilitating detection of structures, patterns, and regularities in the world.
  - *Pattern Recognition:* The cognitive process of matching incoming sensory stimulus information with stored statistical patterns in memory.

### Defining Attention & Its Core Functions
- **Subjective Definition (William James):** *"Everyone knows what attention is. It is the taking possession by the mind, in clear and vivid form, of one out of what seem several simultaneously possible objects or trains of thought... It implies withdrawal from some things in order to deal effectively with others."*
- **Empirically Driven Definition:** A wide range of cognitive phenomena in which an identical physical stimulus is processed in fundamentally different ways depending on internal state and focus.
- **Primary Functions of Attention:**
  1. *Selecting Relevant Perceptual Information:* Filtering and prioritizing inputs out of overwhelming sensory volume.
  2. *Enhancing Perceptual Information:* Boosting signal clarity for attended items.
  3. *Perceiving a Coherent World:* Facilitating feature binding to combine elemental features into unified objects.
  4. *Sustaining Behavior:* Directing and maintaining appropriate action selection over time.

### Selective Attention & Capacity Limitations
- **Selective Attention Definition:** Directing conscious awareness to relevant stimuli while actively ignoring irrelevant environmental distractors.
- **Capacity Limitations:** Selective attention is structurally necessary because human processing capacity is strictly limited. For example, in the visual system, the optic nerve transmits an estimated $10^8 \sim 10^9$ bits per second—vastly exceeding the brain's capacity for full conscious assimilation (C. Koch, 2004).
- **The Cocktail Party Effect (Cherry, 1953):** The cognitive ability to selectively attend to a single auditory stream in a noisy environment while filtering out competing auditory inputs.
- **Dichotic Listening & Shadowing (Cherry, 1953/1958):**
  - *Methodology:* Participants wear headphones, receiving two distinct auditory streams simultaneously (one per ear). They are instructed to "shadow" (repeat aloud) the attended channel while ignoring the unattended channel.
  - *Processed/Noticed in Unattended Ear (Low-Level Physical Features):* Non-speech sounds (buzzing, clicks), human vs. robotic voice quality, and the gender of the speaker.
  - *Missed in Unattended Ear (High-Level Semantic Features):* Semantic meaning, syntactic structure (sentences vs. random words), and language shifts (e.g., switching from English to Czech or gibberish).
- **Change Blindness (Levin & Simons, 1997):**
  - *Definition:* The inability to detect changes in a visual scene even when looking directly at it.
  - *Mechanism:* Demonstrates the "illusion of memory"—our false belief that we perceive and remember far more of our visual environment than we actually do.
  - *Real-World Domains:* Movie continuity errors (e.g., *Oceans 11*, *Aladdin*, *Ferris Bueller's Day Off*, *Harry Potter*).
- **Inattentional Blindness:**
  - *Definition:* The failure to perceive unexpected objects or events when attention is occupied by a primary task.
  - *Plus Sign / Fixation Target Study:* Participants judged whether horizontal or vertical arms of a cross were longer. On the 6th trial, the central fixation cross vanished or changed shape. Without prior warning, ~89% failed to notice the change; with prior warning, failure dropped below 10%.
  - *Chabris et al. (2011) Real-World Running Study:* Modeled after the 1995 Kenny Conley police case. Subjects ran behind an experimenter counting head touches (High-load: both hands; Medium-load: either hand; Low-load: no counting). A fight was staged 8 meters off the path for 15 seconds. Detection rates: 72% (Low-load), 56% (Medium-load), 42% (High-load).
  - *Hyman et al. (2010) Unicycling Clown Study:* Pedestrians walking across a campus quad were interviewed. When specifically asked if they saw a unicycling clown: 71.4% of pairs saw it, 60.7% of music listeners saw it, 51.3% of single walkers saw it, and only 25.0% of cell phone users saw it.
- **Attentional Blink:** A temporal limitation in selective attention where the second target stimulus ($T_2$) cannot be detected or identified when it appears rapidly in time close after the first target ($T_1$) (typically within 200–500 ms / frames 2–4 in Rapid Serial Visual Presentation). Proves attention is selective across time as well as space.

### Classic Models of Selective Attention
- **Bottleneck Models:** Posit that sensory information flow is restricted so that only a subset reaches conscious awareness.
- **Broadbent's Filter Model (Early Selection):**
  - *Mechanism:* A selective filter blocks unattended input early based solely on physical properties (pitch, loudness, speaker voice). Completely blocks semantic analysis.
  - *Major Challenge / Critique:* Fails to explain why certain semantic information penetrates the filter—such as hearing one's own name (~33% of the time; Moray, 1959) or tracking coherent sentences split across ears (Wedderburn, 1960).
- **Treisman's Attenuation Model (Early Selection):**
  - *Mechanism:* An attenuating filter dampens (rather than completely blocks) the unattended message. Unattended information passes through a hierarchy of analyzers in a weakened state.
  - *Activation Threshold:* Words pass into awareness if their activation exceeds a specific threshold. Items with low thresholds (e.g., one's own name, danger signals) or contextually primed words activate easily despite attenuation.
- **Late Selection Models (e.g., MacKay, 1973):**
  - *Mechanism:* The filter occurs after full sensory and semantic analysis, operating right before working memory and conscious awareness.
  - *Empirical Evidence (MacKay, 1973):* Ambiguous sentences ("They were throwing stones at the bank") were presented in the attended ear, while biasing words ("river", "stream" vs. "money", "wealth") were presented in the unattended ear. Unattended biasing words systematically influenced participants' interpretation of the ambiguous sentence without conscious recall of the biasing words.

### Perceptual Load Theory (Lavie & Tsal, 1994)
- **Core Resolution:** Resolves the early vs. late selection debate by proposing flexible allocation of a fixed, limited perceptual capacity depending on task demands.
- **Processing Capacity:** The total limited amount of perceptual information an individual can process at any given moment.
- **Low-Load Primary Tasks (Easy):** Require minimal perceptual capacity. Spare capacity automatically spills over to process task-irrelevant distractor stimuli, causing significant distraction and slower reaction times (RT) (Foster & Lavie, 2008).
- **High-Load Primary Tasks (Difficult):** Consume 100% of available perceptual capacity, leaving zero spare capacity for distractor processing. Irrelevant distractors are effectively filtered out early, resulting in little to no impact on task RT.

### Visual Search, Spotlight Metaphor & Contextual Cueing
- **The Spotlight Metaphor:** Spatial visual attention acts like a movable beam that shines on specific regions of the visual field to enhance processing. Covert attention involves shifting this spotlight without moving one's eyes.
- **Types of Visual Search:**
  - *Parallel Search ("Pop-Out" Effect / Visual Capture):* Occurs when a target possesses a unique single feature (e.g., a vertical red bar among green horizontal bars). Attention is captured automatically in a bottom-up fashion. Search time is extremely fast and independent of display size.
  - *Serial Search:* Occurs when distractors share features with the target or when items are numerous. Requires shining the attentional spotlight sequentially onto one item after another until the target is located.
- **Contextual Cueing & Schemas (Chun, 2000; Palmer, 1975):**
  - *Schema Definition:* A cognitive framework or organized concept that helps interpret and organize environmental information (e.g., what items belong in a kitchen vs. an office).
  - *Saliency Maps:* Schemas help construct internal saliency maps that guide eye movements implicitly to expected regions of interest (e.g., faces in social scenes).
  - *Object Identification (Palmer, 1975):* Scene context facilitates rapid identification of appropriate objects (e.g., identifying a loaf of bread in a kitchen scene faster than visually similar items like a mailbox or drum).
  - *Positional Violations:* Objects violating spatial constraints (e.g., a fire hydrant mounted on top of a mailbox) are significantly harder to detect.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Statistical Learning** | The continuous, domain-general cognitive mechanism that extracts transitional probabilities, patterns, and structural regularities from environmental input across sensory modalities. |
| **Cocktail Party Effect** | The cognitive ability to selectively attend to a single auditory conversation in a noisy environment while filtering out competing auditory streams (Cherry, 1953). |
| **Dichotic Listening & Shadowing** | An auditory paradigm where participants hear two competing speech streams simultaneously via headphones and must verbally repeat ("shadow") the attended channel while ignoring the unattended channel. |
| **Change Blindness** | The inability to detect large visual changes in a scene when looking directly at it, demonstrating the "illusion of memory" regarding visual retention (Levin & Simons, 1997). |
| **Inattentional Blindness** | The complete failure to perceive an unexpected, fully visible object or event when attention is heavily engaged in a demanding primary task (e.g., Chabris et al., 2011; Hyman et al., 2010). |
| **Attentional Blink** | A temporal bottleneck in selective attention where the second target ($T_2$) cannot be detected or identified when presented rapidly within 200–500 ms of the first target ($T_1$). |
| **Broadbent's Filter Model** | An early-selection bottleneck model proposing that a selective filter blocks unattended information early based exclusively on low-level physical properties before semantic analysis. |
| **Treisman's Attenuation Model** | An early-selection model proposing that unattended sensory input is attenuated (dampened) rather than blocked, passing through word analyzers if its activation exceeds a lowered threshold. |
| **Late Selection Model** | A model proposing that all incoming sensory stimuli receive full perceptual and semantic analysis, with selection occurring right before conscious awareness or working memory storage (MacKay, 1973). |
| **Perceptual Load Theory** | Lavie & Tsal's framework stating that selective attention is determined by processing capacity and task load; low-load tasks allow spillover distractor processing, whereas high-load tasks consume all capacity. |
| **Parallel Search ("Pop-Out")** | A visual search mode where a target defined by a unique single feature captures attention automatically in a bottom-up fashion, independent of display size. |
| **Serial Search** | A visual search mode required when targets share features with distractors, necessitating sequential scanning of items with the attentional spotlight. |
| **Contextual Cueing** | The implicit use of environmental regularities and schemas (stored cognitive frameworks) to guide visual eye movements and facilitate rapid object recognition (Chun, 2000; Palmer, 1975). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Environmental Sensory Input"] --> B["Sensory Memory / Register"]
    B --> C{"Broadbent / Treisman Early Filter?"}
    
    C -->|"Physical Block / Attenuation"| D["Unattended Channel: Low-Level Features Only<br/><i>Gender, Pitch, Clicks</i>"]
    C -->|"Attended Channel Pass-Through"| E["Hierarchy of Perceptual Analyzers"]
    
    E --> F{"Perceptual Load Level<br/><i>Lavie & Tsal, 1994</i>"}
    
    F -->|"Low-Load Task<br/><i>Easy Primary Task</i>"| G["Spare Capacity Spills Over<br/><i>Task-Irrelevant Distractors Processed</i>"]
    F -->|"High-Load Task<br/><i>Difficult Primary Task</i>"| H["1% Capacity Consumed<br/><i>Distractors Filtered Out Early</i>"]
    
    G --> I["Late Selection / Working Memory Bottleneck<br/><i>MacKay Semantic Biasing</i>"]
    H --> I
    I --> J["Conscious Awareness & Action Selection"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 5 focuses primarily on cognitive paradigms, behavioral metrics in these experiments are formally quantified via reaction time and probability distributions.)*

- **Transitional Probability ($p$) in Statistical Learning:**
  $$\text{Probability}(Y \mid X) = \frac{\text{Frequency}(X \text{ followed by } Y)}{\text{Frequency}(X)}$$
  *Empirical Application:* In Kirkham et al. (2002), transition probabilities within predictable pairs were $p = 1.0$, whereas transitional probabilities across shape pair boundaries dropped to $p = 0.33$.

- **Information Rate Exceeding Optic Nerve Capacity:**
  $$\text{Sensory Input Rate} \approx 10^8 \sim 10^9 \text{ bits/sec} \gg \text{Conscious Processing Capacity}$$
  *Empirical Application:* C. Koch (2004) formalization demonstrating why selective attentional filtering mechanisms are mandatory for cognitive survival.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Infant Statistical Learning Paradigms
> In the Kirkham et al. (2002) infant visual statistical learning experiment, 2-, 5-, and 8-month-old infants were shown continuous shape streams with varying transitional probabilities. Which of the following best describes the core empirical result?
> A. Infants looked significantly longer at familiar shape sequences because familiar patterns reinforce secure recognition templates.
> B. Infants across all tested age groups looked significantly longer at novel shape sequences compared to familiar ones.
> C. Looking times for familiar vs. novel sequences were statistically identical across all age cohorts, proving statistical learning emerges only post-infancy.
> D. 2-month-old infants failed to show any looking time differences, while 8-month-olds looked exclusively at familiar sequences.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Kirkham et al. (2002) demonstrated that infants as young as 2 months old track visual transitional probabilities ($p = 1.0$ within pairs vs. $p = 0.33$ across boundaries). Across all age groups, infants exhibited significantly longer mean looking times for *novel* sequences compared to familiar sequences, confirming robust statistical learning capabilities early in life. Option A is incorrect because infants exhibit novelty preferences (longer looking times to novel items). Options C and D contradict the empirical findings.

---

> [!question] Drill 2: Dichotic Listening Unattended Processing
> During a dichotic listening and shadowing experiment, a participant successfully shadows the message presented in their left ear. Which of the following attributes of the unattended message in the right ear is the participant most likely to notice?
> A. The semantic meaning and thematic content of the spoken paragraph.
> B. Whether the spoken language abruptly switches from English to Czech.
> C. The physical gender of the speaker and non-speech sounds like buzzing or clicks.
> D. Syntactic word-order violations embedded in the unattended speech stream.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C**
> > **Explanation:** Cherry's dichotic listening experiments (1953/1958) established that participants perceive only low-level physical features from the unattended channel (e.g., speaker gender, robotic vs. human voice, clicks, buzzing). High-level semantic features, syntactic structure, and language switches (English to Czech) are consistently missed, supporting early-selection bottleneck theories.

---

> [!question] Drill 3: Perceptual Load Theory & Distractor Interference
> According to Lavie & Tsal's (1994) Perceptual Load Theory, why does a task-irrelevant distractor significantly slow down reaction times during an **easy** primary visual search task, but has little to no effect during a **hard** primary task?
> A. Easy tasks automatically trigger late-selection mechanisms, whereas hard tasks force the brain into an auditory-only processing mode.
> B. Easy tasks consume all available perceptual capacity, forcing attention to shift outward to capture distractors via serial search.
> C. Easy tasks leave remaining spare perceptual capacity, which automatically spills over to process task-irrelevant distractors; hard tasks consume 100% of capacity, leaving zero resources for distractors.
> D. Hard tasks utilize parallel pop-out search, which completely eliminates working memory storage.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C**
> > **Explanation:** Perceptual Load Theory posits that processing capacity is limited. In low-load (easy) primary tasks, spare perceptual capacity remains and automatically spills over to process irrelevant distractors, causing interference and slower reaction times (Foster & Lavie, 2008). In high-load (difficult) tasks, all capacity is consumed by the primary task, filtering out distractors early.

---

> [!question] Drill 4: Visual Search Mechanics (Parallel vs. Serial)
> A researcher asks participants to locate a unique vertical red bar hidden among hundreds of horizontal green bars. What type of visual search mechanism is deployed, and what behavioral signature defines it?
> A. Serial search; reaction time increases linearly as the total number of distractor items in the display increases.
> B. Parallel search ("pop-out" effect); attention is captured automatically in a bottom-up fashion, and search time is fast and independent of display size.
> C. Contextual cueing search; participants rely on long-term schemas to predict where the red bar should be located based on kitchen office layouts.
> D. Attentional blink search; search time is delayed by exactly 200 to 500 milliseconds due to temporal bottlenecks.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** A target possessing a unique single feature (color/orientation) among homogenous distractors triggers a parallel search or "pop-out" effect (visual capture). All items are processed simultaneously in a bottom-up fashion, resulting in rapid detection speeds that do not vary with display size.