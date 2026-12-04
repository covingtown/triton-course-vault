# COGS 101B — Lecture 08: Short-Term & Working Memory

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide provides a comprehensive, 100% source-grounded analysis of short-term memory (STM) and working memory (WM) systems, synthesizing empirical paradigms, structural architectures, and neurobiological bases. It contrasts passive STM storage with active WM processing, examines capacity limitations through verbal (Miller's $7 \pm 2$, chunking) and visual (Luck & Vogel's change detection, Alvarez & Cavanagh's complexity constraint) frameworks, and details Baddeley's four-component model (Central Executive, Phonological Loop, Visuospatial Sketchpad, and Episodic Buffer). Furthermore, it evaluates diagnostic behavioral phenomena (phonological similarity, word length effect, articulatory suppression, Brooks spatial interference), neurophysiological correlates (dlPFC persistent firing, Vogel et al. ERP filtering mechanisms, Harrison & Tong V1 orientation decoding), and psychopharmacological modulations (Smith & Farah's catecholaminergic meta-analyses).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### A. Architectural Foundations & Memory Stage Taxonomy
*   **Temporal and Structural Organization:** Human memory processing is traditionally structured across temporal and capacity dimensions into distinct stages: Sensory Memory, Short-Term Memory (STM), Working Memory (WM), and Long-Term Memory (LTM).
*   **Sensory Memory:** Holds high-capacity, unselected sensory representations for extremely brief durations (<1 second for iconic/visual; ~2–4 seconds for echoic/auditory). Unattended information decays rapidly unless selected by attention.
*   **Short-Term Memory (STM):** Defined as the passive storage system that holds information actively in mind on a moment-to-moment basis over brief delays without active manipulation. Assessed via simple retention tasks (e.g., standard forward digit span). Subject to decay and interference.
*   **Working Memory (WM):** Defined as an active "mental workspace" that temporarily stores and manipulates information to enable complex cognition and goal-directed behavior (e.g., mental arithmetic like $43 \times 6$). Assessed via complex span tasks (operation span, reading span).
*   **Long-Term Memory (LTM):** Essentially unlimited storage duration spanning minutes to decades, susceptible to retrieval failure, cue-overload, interference, and consolidation failures.

### B. Capacity Limits and Representational Constraints in STM
*   **Miller's Magical Number Seven ($7 \pm 2$):** George Miller (1956) characterized human verbal memory span as strictly bounded to $7 \pm 2$ sequentially presented items or digits in correct order.
*   **The Chunking Concept:** Subsequent updates revealed that capacity limits are constrained by the number of meaningful *units (chunks)* rather than raw individual elements. Small, unorganized items are combined into meaningful configurations by drawing upon semantic LTM structures (e.g., converting 16 unorganized letters *PBSADHDUFONBAMTV* into 5 familiar acronym chunks: *PBS - ADHD - UFO - NBA - MTV*).
*   **Visual STM Capacity & Change Detection (Luck & Vogel, 1997):**
    *   *Paradigm:* Arrays of colored squares flashed briefly (100 ms) $\rightarrow$ brief blank delay (900 ms) $\rightarrow$ test array (2,000 ms). Participants judge whether the test array is identical or different.
    *   *Findings:* Performance is nearly perfect for set sizes of 1–3 items, but drops precipitously as set size increases from 4 to 12 items, establishing an upper bound of visual STM at **~4 items**.
*   **Information Load & Complexity (Alvarez & Cavanagh, 2004):**
    *   Visual STM capacity is constrained not only by an upper bound on object tokens (~4 items) but also by the total amount of feature information or visual complexity per item (analogous to file sizes filling a storage drive).
    *   *Empirical Scaling:* Simple colored squares yield highest item capacity (~4.4 objects), whereas complex stimuli yield fewer items: Chinese characters (~2.8), random polygons (~2.0), and shaded 3D cubes (~1.6 objects).
*   **Pattern Span & Chunking Reconciliation (Della Sala et al., 1999):** Participants successfully recall visual matrix patterns averaging up to 9 shaded squares. This higher capacity is reconciled with Luck & Vogel's 4-item limit because participants chunk adjacent filled cells into recognizable spatial sub-configurations or familiar geometric shapes.

### C. Baddeley's Multicomponent Model of Working Memory
*   **Model Evolution:** Originally proposed by Baddeley and Hitch (1974) and expanded by Baddeley (2000), this quadripartite model replaced the concept of a single unitary short-term buffer with a modular system consisting of an attentional central controller and domain-specific slave subsystems.
*   **Central Executive:** Attentional control system that sets goals, sequences thoughts and actions, coordinates cognitive processes, allocates resources, suppresses irrelevant distractors, and actively manipulates information in subsidiary buffers. Functionally equivalent to executive control (task-general attention).
*   **Phonological Loop:** Maintains verbal and acoustic information. Composed of:
    1.  *Phonological Store:* A passive store subject to rapid temporal decay.
    2.  *Articulatory Rehearsal Mechanism:* An active "inner voice" that refreshes decaying traces via subvocal articulation.
*   **Visuospatial Sketchpad:** Stores and manipulates visual appearance (color, shape) and spatial relationships/movement trajectories (visual imagery and mental rotation).
*   **Episodic Buffer:** A limited-capacity, multidimensional storage interface added by Baddeley (2000) capable of binding information across sensory modalities (phonological, visual, spatial) and integrating long-term semantic representations into coherent, unitary episodic representations.

### D. Diagnostic Behavioral Phenomena & Experimental Paradigms
*   **Phonological Similarity Effect (Conrad & Hull, 1964):** Immediate recall of visually presented letter/word lists is significantly impaired when items sound alike (e.g., *F, S, X* or *V, P, B*) compared to acoustically distinct lists. Errors are acoustic rather than visual (e.g., misremembering 'F' as 'S' or 'X', rather than visually similar 'E'), proving that visual verbal inputs are automatically translated into an acoustic/phonological code.
*   **Word Length Effect (Baddeley, 1984):** Memory span is proportional to spoken rehearsal speed; people reliably recall as many words as they can articulate in approximately **1.5 to 2.0 seconds**. Longer words take longer to articulate, allowing earlier items to decay before being rehearsed.
*   **Articulatory Suppression (Murray, 1958; Baddeley, 2000):** Uttering irrelevant sounds (e.g., chanting "the, the, the") ties up the articulatory loop. This severely reduces memory span, eliminates acoustic encoding of printed text, and abolishes the word length effect. Instrumental music also interferes with STM (Salame & Baddeley, 1989).
*   **Evolutionary Purpose (Papagno, Valentine, & Baddeley, 1991):** Patient PV (left hemisphere perisylvian damage) demonstrated preserved meaningful paired-associate learning, but a total inability to acquire novel foreign vocabulary words. Articulatory suppression in healthy controls produces the exact same deficit, indicating that the primary evolutionary function of the phonological loop is initial native- and second-language phonological acquisition.
*   **Visuospatial Sketchpad Dissociations & Brooks Spatial 'F' Task:** When mentally navigating the perimeter corners of a block letter 'F' (categorizing corners as "inside" vs. "outside"), responding via manual *pointing* to a spatial column produces substantial interference and slower performance compared to responding *vocally*. Because mental navigation and manual pointing both demand visuospatial sketchpad resources, structural interference occurs.
*   **Neural Mind Reading (Harrison & Tong, 2009 / Kamitani & Tong, 2005):** Using fMRI voxel pattern analysis in primary visual cortex (V1/V2), decoders accurately predicted (up to 83% accuracy) which grating orientation participants were silently maintaining in working memory across an un-stimulated delay period.

### E. Neural Bases, Executive Control & Neuropharmacology
*   **Prefrontal Cortex (PFC) & Developmental Milestones:** Human infants under ~8 months fail Piagetian Object Permanence tests because the dorsolateral prefrontal cortex (dlPFC) and its associated circuits are structurally immature.
*   **Delayed-Response Electrophysiology (Funahashi et al., 1989):** Single-unit recordings in non-human primates during spatial delayed-response tasks reveal cue-selective dlPFC neurons that fire persistently throughout the delay interval until the motor response occurs, providing direct neural evidence for active working memory maintenance.
*   **Attentional Filtering & Individual Differences (Vogel et al., 2005):**
    *   *Contralateral Delay Activity (CDA) / ERP:* Event-related potentials scale directly with the number of items held in visual working memory.
    *   *Mechanism of Low Capacity:* When presented with target items plus salient distractors (e.g., remember red bars, ignore blue bars), high-capacity individuals produce an ERP amplitude equivalent to the target count alone, whereas low-capacity individuals show elevated ERPs reflecting unnecessary storage of distractors.
    *   *Core Takeaway:* Working memory capacity is fundamentally limited by attentional filtering efficiency regulated by the Central Executive, rather than raw storage limits alone.
*   **Psychostimulants & Working Memory (Smith & Farah, 2011):**
    *   *Mechanism:* Psychostimulants like methylphenidate (Ritalin) and mixed amphetamine salts (Adderall) elevate extracellular dopamine (DA) and norepinephrine (NE) in the prefrontal cortex by blocking reuptake transporters, counteracting catecholamine dysregulations observed in conditions like ADHD.
    *   *Efficacy in Healthy Adults:* Meta-analyses across 43 executive function studies (27 WM studies, 16 cognitive control studies) reveal mixed results (modest gains, several null effects, and rare impairments from over-arousal). Effects follow the **Yerkes-Dodson inverted-U curve**: individuals with lower baseline performance or lower initial dopamine tone demonstrate greater cognitive gains, while high-baseline individuals show little to no enhancement.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Sensory Memory** | High-capacity, extremely brief (<1 sec for iconic, ~2–4 sec for echoic) pre-categorical storage buffer. Decays rapidly unless selected by attention (demonstrated empirically via Sperling's partial report paradigm). |
| **Short-Term Memory (STM)** | Passive storage system holding information actively in mind on a moment-to-moment basis over brief delays without manipulation. Assessed via simple forward span tasks; capacity bounded by $7 \pm 2$ items or chunks. |
| **Working Memory (WM)** | Active mental workspace that temporarily stores and manipulates information to enable complex cognition and executive control. Assessed via complex span tasks (operation span, reading span) requiring concurrent processing and storage. |
| **Chunking** | The cognitive grouping of individual stimulus elements into larger, meaningful semantic units by drawing upon long-term memory structures (e.g., transforming 16 letters into 5 acronyms), thereby expanding effective STM span. |
| **Change Detection Paradigm** | Visual memory assessment (Luck & Vogel, 1997) where participants view a brief study array (100 ms), experience a blank delay (900 ms), and compare it against a test array to evaluate visual capacity limits (~4 items). |
| **Central Executive** | The task-general attentional control component of Baddeley's model responsible for setting goals, sequencing thoughts/actions, allocating cognitive resources, and filtering out irrelevant distractors. |
| **Phonological Loop** | Baddeley's slave subsystem maintaining verbal and acoustic information via a passive phonological store subject to decay and an active articulatory rehearsal mechanism ("inner voice"). |
| **Phonological Similarity Effect** | Empirical phenomenon (Conrad & Hull, 1964) where immediate serial recall of visually presented similar-sounding items (F, S, X) is significantly worse than distinct items due to obligatory translation into an acoustic code. |
| **Word Length Effect** | Empirical finding (Baddeley, 1984) demonstrating that memory span is inversely proportional to spoken word length, reflecting the temporal limit of articulatory rehearsal (~1.5 to 2.0 seconds of speech output). |
| **Articulatory Suppression** | Experimental procedure (Murray, 1958) requiring participants to continuously utter an irrelevant sound ("the, the, the"), which blocks subvocal rehearsal, eliminates acoustic coding of text, and abolishes the word length effect. |
| **Visuospatial Sketchpad** | Subsidiary working memory buffer dedicated to storing and manipulating visual appearance (color, shape) and spatial/movement trajectories (visual imagery, mental rotation). |
| **Episodic Buffer** | Multidimensional storage interface added by Baddeley (2000) capable of binding information across sensory modalities (phonological, visual, spatial) and integrating semantic LTM into unified episodic representations. |
| **Contralateral Delay Activity (CDA)** | Event-related potential (ERP) metric scaling with the number of items held in visual working memory; elevated in low-capacity individuals due to a failure of attentional filtering of distractors (Vogel et al., 2005). |
| **Delayed-Response Electrophysiology** | Single-unit recording paradigm in non-human primates demonstrating persistent firing of cue-selective dorsolateral prefrontal cortex (dlPFC) neurons across an unfilled delay interval (Funahashi et al., 1989). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Sensory Input"] --> B["Sensory Memory"]
    B -->|"Attention Selection"| C["Working Memory System"]
    
    subgraph Baddeley's["Working Memory Model (2000)"]
        C --> D["Central Executive"]
        D <--> E["Phonological Loop"]
        D <--> F["Visuospatial Sketchpad"]
        D <--> G["Episodic Buffer"]
        E <--> H["Phonological Store & Rehearsal"]
        F <--> I["Visual & Spatial Buffers"]
        G <--> J["Multimodal Binding & LTM Integration"]
    end

    C -->|"Encoding / Rehearsal"| K["Long-Term Memory"]
    K -->|"Retrieval"| C
    
    style D fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#bbf,stroke:#333,stroke-width:1px
    style F fill:#bfb,stroke:#333,stroke-width:1px
    style G fill:#ff9,stroke:#333,stroke-width:1px
```

---

## 4. Quantitative & Statistical Formalism

*No complex mathematical equations or statistical formulas are introduced in the source slide decks or lecture notes for Lecture 08.*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Visual STM Capacity and Complexity Constraints
> In a change detection experiment modeled after Alvarez and Cavanagh (2004), participants are tested on their ability to retain visual stimuli of varying complexity across a brief delay. If participants are tested on simple colored squares versus complex 3D shaded cubes, what pattern of results is expected regarding object item capacity?
> A. Shaded cubes will yield significantly higher item capacity limits (~7 items) than colored squares due to rich depth cues.
> B. Both stimulus types will yield identical capacity limits of exactly 7 items due to Miller's invariant span law.
> C. Simple colored squares will yield a higher item capacity (~4.4 objects) compared to complex shaded cubes (~1.6 objects), demonstrating that visual STM capacity is constrained by total information load per item while maintaining a structural ceiling of ~4 object tokens.
> D. Stimulus complexity eliminates memory decay entirely by engaging long-term semantic memory buffers.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C**
> > **Explanation:** Alvarez and Cavanagh (2004) demonstrated that visual STM capacity is constrained by both an upper bound of object tokens (~4 items) and the total information load/complexity of each item. As visual complexity increases (colored squares $\rightarrow$ polygons $\rightarrow$ shaded cubes), the number of items that can be maintained decreases because detailed visual features consume more storage capacity (analogous to file sizes filling a drive). Option A is incorrect because depth cues increase complexity and lower item capacity. Option B is incorrect because Miller's $7 \pm 2$ law applies to verbal/chunked span, not complex visual arrays.

---

> [!question] Drill 2: Phonological Similarity & Error Mechanics
> A forensic witness observes a getaway car license plate ending in the letter "V" and must report it to police five minutes later. Based on Conrad and Hull's (1964) phonological similarity research, what type of memory confusion error is the witness most likely to make during immediate recall?
> A. Confusing "V" with visually orthographic shapes such as "W" or "U" due to structural overlap.
> B. Confusing "V" with acoustically confusable letters sharing similar phonological loops (such as "B", "P", or "E"), because visually presented verbal items are automatically converted into an acoustic-phonological code.
> C. Forgetting the letter entirely due to complete absence of long-term episodic schemas.
> D. Substituting the letter with a random numerical digit due to Central Executive overload.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Conrad and Hull (1964) established the Phonological Similarity Effect: visually presented verbal items (letters, words) are rapidly translated into an acoustic/phonological code in the phonological store. Consequently, memory confusion errors are driven by acoustic similarity (rhyming sounds like V, B, P, E, T) rather than visual shape overlap (W, U). Therefore, the witness is most likely to make an acoustic confusion error.

---

> [!question] Drill 3: Dual-Task Inter-System Dissociations
> In a modified Brooks spatial navigation task, a participant mentally visualizes the block letter "F" and traverses its perimeter corners clockwise. According to Baddeley's working memory model, why does pointing manually to "IN" or "OUT" on a spatial response grid cause severe performance interference compared to responding verbally?
> A. Vocal responses bypass working memory entirely and are processed automatically via semantic memory without attentional cost.
> B. Pointing and mental spatial imagery both compete for shared domain-specific structural resources within the visuospatial sketchpad, creating structural interference.
> C. Pointing induces continuous articulatory suppression, which blocks the phonological loop from processing spatial boundaries.
> D. The phonological loop has lower processing priority than the visuospatial sketchpad, causing automatic task failure.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Baddeley's model posits domain-specific structural resources. Mentally tracing the spatial layout of an 'F' and physically pointing to spatial response locations both tap into the **visuospatial sketchpad**. This shared resource demand produces structural task interference. In contrast, speaking responses utilize the independent phonological loop, resulting in minimal cross-modal interference.

---

> [!question] Drill 4: Individual Differences in Attentional Filtering (Vogel et al., 2005)
> In the ERP study by Vogel, McCollough, and Machizawa (2005), low-capacity individuals and high-capacity individuals were tested on visual working memory arrays containing target red rectangles and distracting blue rectangles. What did the contralateral delay activity (CDA) ERP waveforms reveal regarding low-capacity individuals?
> A. Their ERP response was completely flat, proving they failed to encode any items from the visual display.
> B. Their ERP response matched the high-capacity group because distractors are automatically filtered at the sensory retina.
> C. Their ERP response was significantly elevated, matching the high-load target-only condition, demonstrating that low capacity stems from a central executive failure to inhibit and filter out irrelevant distractors from entering working memory.
> D. Their phonological loop was activated to verbally label all blue items, confirming cross-modal binding.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C**
> > **Explanation:** Vogel et al. (2005) measured Contralateral Delay Activity (CDA) to evaluate how working memory capacity relates to attentional filtering. Low-capacity individuals exhibited large ERP waveforms even when distractors were present, indicating that they needlessly stored irrelevant blue items in working memory. This proves that individual differences in working memory capacity are fundamentally driven by **central executive filtering efficiency** (the ability to gate out distractors) rather than sheer storage volume alone.