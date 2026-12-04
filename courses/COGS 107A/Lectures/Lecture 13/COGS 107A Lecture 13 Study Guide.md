# COGS 107A — Lecture 13: Development: Neurogenesis

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the cellular and molecular mechanisms governing central nervous system (CNS) development, focusing on neurogenesis, cell migration, cell differentiation, and the genesis of axonal connections. The curriculum outlines how the neural tube forms from the ectoderm, how neural progenitor cells (radial glia) divide symmetrically and asymmetrically to generate cellular diversity, and how daughter cells migrate along radial glial scaffolds to establish the canonical "inside-out" cortical lamination. Furthermore, the lecture details the molecular signaling mechanisms—such as transcription factor gradients (Pax6 and Emx2), reelin-mediated cortical assembly, chemoattractants (Netrin), chemorepellents (Slit, Ephrins), and growth cone dynamics (lamellipodia and filopodia)—that guide axon pathfinding, target selection, and address selection (retinotopy).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Central Nervous System (CNS) Embryogenesis & Progenitor Proliferation `(Slides 2–5)`
* **Neural Tube Morphogenesis**: 
  * The CNS originates from a thin sheet of ectoderm that forms the neural groove. The walls of the neural groove (neural folds) fuse together to enclose the neural tube, while the neural crest pinches off to form the future peripheral nervous system (PNS) `(Slide 2)`.
  * *Note*: Somites adjacent to the neural tube contribute to skeletal tissue and muscle `(Slide 2)`.
  * The rostral end of the neural tube differentiates into three primary vesicles that give rise to the entire brain `(Slide 2)`:
    * **Forebrain (Prosencephalon)**: Differentiates into the diencephalon (forming structures such as the thalamus and hypothalamus) and the telencephalon (forming the cerebral hemispheres) `(Slide 3)`.
* **Radial Glia & Cell Proliferation Mechanics**:
  * Radial glia serve as neural progenitors that can continue to divide a limited number of times. They extend a cellular process from the ventricular zone to the pial surface, giving rise to most CNS neurons and providing a physical scaffold for newborn neurons `(Slide 4)`:
    1. *First position*: A cell in the ventricular zone extends a process reaching upward toward the pial surface `(Slide 4)`.
    2. *Second position*: The cell nucleus migrates upward from the ventricular surface toward the pial surface while the cell's DNA is copied `(Slide 4)`.
    3. *Third position*: The nucleus, containing two complete copies of genetic instructions, settles back to the ventricular surface `(Slide 4)`.
    4. *Fourth position*: The cell retracts its arm from the pial surface `(Slide 4)`.
    5. *Fifth position*: The cell divides in two `(Slide 4)`.
  * *Empirical Visualization*: Time-lapse video microscopy using retroviral vectors to infect dividing cells with green fluorescent protein (GFP) demonstrates radial glia division yielding neural precursor cells that migrate along the radial glial process `(Slide 6)`. In humans, newborn neuron production can peak at an astonishing rate of 250,000 per minute `(Slide 7)`.

### Progenitor Division Modes & Cell Fate Determinants `(Slides 7–10)`
* **Symmetrical vs. Asymmetrical Division**:
  * **Symmetrical division**: Gives rise to additional neural progenitor cells, expanding the pool of dividing cells (e.g., generating two radial glia cells that both maintain division capacity) `(Slides 7–8)`.
  * **Asymmetrical division**: Yields a "daughter" cell that migrates to a cortical position where it will never divide again, paired with a radial glial cell that retains progenitor status `(Slides 7–8)`. Terminal asymmetric division occurs when one daughter cell inherits the pial fiber while the other divides to generate a third cell `(Slide 8)`.
* **Plane of Division & Protein Distribution**:
  * Uneven distribution of membrane-bound proteins and transcription factors (such as **Notch-1** and **Numb**) regulates cell fate based on the plane of division `(Slide 9)`:
    * *Vertical plane of division*: Results in daughter cells with a similar distribution of regulatory proteins `(Slide 9)`.
    * *Horizontal plane of division*: Results in daughter cells with an uneven distribution of regulatory proteins, driving divergent cell fates `(Slide 9)`.
* **Lineage Origins**:
  * Migrating daughter cell fate is dictated by precursor age, ventricular zone position, and environmental signals at division `(Slide 10)`:
  * **Cortical pyramidal neurons and astrocytes**: Originate from the ventricular zone of the dorsal telencephalon `(Slide 10)`.
  * **GABAergic interneurons and oligodendrocytes**: Migrate laterally from the ventricular zone of the ventral telencephalon `(Slide 10)`.

### Cell Migration & Cortical Architecture `(Slides 11–13)`
* **Scaffolding & Modes**:
  * Neural precursor cells travel along radial glia processes from the ventricular zone toward the brain surface `(Slide 11)`:
  * *Note*: Approximately $1/3$ of precursors do not use radial glia scaffolding and instead migrate horizontally `(Slide 11)`.
* **Inside-Out Lamination**:
  * The first migrating neural precursors reside in the subplate (which eventually disappears) `(Slide 12)`. Subsequent waves cross the subplate to form the cortical plate in an **"inside-out" fashion**, meaning deep layers form first (Layer VI) and superficial layers form last (Layer I) `(Slide 12)`.
* **Reelin & Cortical Assembly**:
  * **Reelin** is an extracellular protein secreted by **Cajal-Retzius cells** in the marginal zone (situated between the subplate and marginal zone) `(Slide 13)`.
  * Reelin-expressing cells direct the normal growth and organization of radial glia fibers; mutations in the reelin gene disrupt radial glia array and are implicated in genetic causes of **lissencephaly** ("smooth brain") `(Slide 13)`.

### Cell Differentiation: Protomap vs. Protocortex & External Influences `(Slides 15–20)`
* **Hypotheses of Cortical Specialization**:
  * **Protomap hypothesis**: The location and fate of neural precursors are pre-programmed and predestined by an intrinsic system of signaling centers in the embryo `(Slide 15)`. Radial glia exhibit distinct region-specific transcription factor expression profiles that establish this coordinate system `(Slide 15)`.
  * **Protocortex hypothesis**: Neural precursors are initially equivalent and possess the potential for any location or fate, with regionalization entirely determined by external environmental influences `(Slide 15)`.
* **Intrinsic Transcription Factors (Pax6 and Emx2)**:
  * Neural precursors express differing levels of transcription factors like **Pax6** (anterior expression) and **Emx2** (posterior expression), which regulate gene expression and establish guidance cues `(Slide 17)`:
  * *Genetic Evidence*: Mice engineered to produce less Emx2 exhibit an expansion of anterior areas (e.g., motor cortex); mice with reduced Pax6 exhibit an expansion of posterior areas (e.g., visual cortex) `(Slide 17)`.
* **Extrinsic Refinement by Thalamic Inputs**:
  * *Necessity*: Removing thalamic (lateral geniculate nucleus, LGN) inputs to the striate cortex early in fetal development causes a severe reduction in visual cortex size, proving thalamic input is *necessary* for structural arrangement `(Slide 18)`.
  * *Sufficiency*: Transplanting occipital cortex (V1) into the somatosensory cortex region results in the formation of characteristic barrels (cell density clusters representing vibrissae), proving thalamic input is *sufficient* to guide structural arrangement in isolation `(Slides 19–20)`.

### Axon Growth, Guidance, and Connection Genesis `(Slides 22–30)`
* **The Three Steps of Connection Genesis (Optic Chiasm Paradigm)** `(Slides 22–23)`:
  1. **Pathway selection**: Navigating the axon through a series of possible paths, checkpoints, or intermediate targets (e.g., crossing the optic chiasm).
  2. **Target selection**: Choosing a specific brain region to innervate (e.g., choosing to innervate the LGN).
  3. **Address selection**: Integrating with specific cells and additional inputs within the target region in an organized manner (e.g., establishing retinotopy).
* **Growth Cone Morphology & Mechanics**:
  * Neurites (axons and dendrites) extend from differentiating precursors, terminating in a specialized structure called the **growth cone** `(Slide 24)`:
    * **Lamellipodia**: Flat sheets of membrane at the leading edge that undulate in rhythmic waves `(Slide 24)`.
    * **Filopodia**: Thin actin-containing membrane spikes extending from lamellipodia to constantly probe the environment `(Slide 24)`.
  * *Mechanics*: Growth occurs when a filopodium binds to permissive extracellular matrix substrates (e.g., **laminin**) via integrin receptors and pulls the growth cone forward, channeled by neighboring repulsive substrates `(Slides 24–25)`.
* **Fasciculation**:
  * Growing axons stick together via **Cell-Adhesion Molecules (CAMs)** on their surfaces, allowing them to grow in unison (e.g., pioneer axons with integrin receptors pulling follower axons bound via CAMs) `(Slide 25)`.
* **Diffusible Chemoattractants & Chemorepellents**:
  * **Chemoattractant**: A diffusible molecule acting over a distance to attract growing axons (e.g., **Netrin**, secreted in the ventral midline of the spinal cord, attracts dorsal horn neuron axons to cross to the spinothalamic tract) `(Slides 26–27)`.
  * **Chemorepellent**: A diffusible molecule acting over a distance to repel growing axons (e.g., **Slit**, secreted in the ventral midline, repels dorsal horn axons away from the midline; **Ephrin A-2** repels temporal retinal growth cones) `(Slides 26–28)`.
* **Chemoaffinity Hypothesis & Retinotopy**:
  * The **chemoaffinity hypothesis** proposes that chemical markers on growing axons match complementary chemical markers on targets `(Slide 28)`.
  * *Empirical Example*: In frogs, nasal retina projects to posterior tectum, while temporal retina projects to anterior tectum. Proteins secreted from the posterior tectum (**ephrins**) specifically repel neurons from the temporal retina `(Slide 28)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Radial Glia** | Neural progenitors that extend a process from the ventricular zone to the pial surface; they give rise to most CNS neurons and provide a physical migration scaffold. |
| **Symmetrical Division** | Progenitor cell division that yields two identical neural progenitor cells, expanding the pool of dividing cells in the ventricular zone. |
| **Asymmetrical Division** | Progenitor cell division yielding one renewing radial glia cell and one daughter cell that migrates into the cortex and permanently exits the cell cycle. |
| **Notch-1 and Numb** | Membrane-bound proteins distributed unequally during cell division depending on the cleavage plane, regulating binary cell fate decisions. |
| **Inside-Out Lamination** | The developmental assembly of the cortical plate where deep layers (Layer VI) form first from early migrating cells, and superficial layers (Layer I) form last. |
| **Cajal-Retzius Cells** | Specialized cells in the marginal zone that secrete Reelin to direct the proper orientation of radial glia fibers and cortical lamination. |
| **Reelin** | An extracellular signaling protein secreted in the marginal zone; genetic mutations disrupt radial glia organization and cause lissencephaly. |
| **Protomap Hypothesis** | The theory that precursor location and fate are pre-programmed intrinsically by signaling centers and distinct regional transcription factor profiles. |
| **Protocortex Hypothesis** | The theory that neural precursors are initially equipotent, with regional phenotypes and connectivity specified entirely by extrinsic external inputs. |
| **Pax6 and Emx2** | Transcription factors expressed in opposing anterior (Pax6) and posterior (Emx2) gradients that pattern cortical areas. |
| **Growth Cone** | The specialized, motile tip of a growing neurite containing dynamic lamellipodia and filopodia that probe the extracellular environment. |
| **Lamellipodia** | Flat, sheet-like membrane structures at the leading edge of the growth cone that undulate rhythmically. |
| **Filopodia** | Thin, actin-filled membrane spikes projecting from lamellipodia to sample environmental cues and engage extracellular substrates. |
| **Laminin** | A permissive extracellular matrix substrate bound by integrin receptors on growth cones to anchor and pull advancing axons. |
| **Fasciculation** | The process where growing axons adhere to one another via Cell-Adhesion Molecules (CAMs) to navigate in synchronized bundles. |
| **Chemoattractant** | A diffusible extracellular molecule that attracts growing axons over a distance (e.g., Netrin at the spinal cord midline). |
| **Chemorepellent** | A diffusible extracellular molecule that repels growing axons away from specific zones (e.g., Slit at the midline, Ephrins in the tectum). |
| **Chemoaffinity Hypothesis** | The principle that matching chemical markers on growing axons and their targets establish precise topographic maps (e.g., retinotopy). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Neural Tube Ectoderm"] --> B["Forebrain Prosencephalon"]
    B --> C["Diencephalon (Thalamus / Hypothalamus)"]
    B --> D["Telencephalon (Cerebral Hemispheres)"]
    
    D --> E["Ventricular Zone Progenitors (Radial Glia)"]
    E --> F["Symmetrical Division (Expands Progenitor Pool)"]
    E --> G["Asymmetrical Division (Generates Migrating Neurons)"]
    
    G --> H["Migration along Radial Glia Scaffolding"]
    H --> I["Inside-Out Cortical Lamination (Deep Layer VI first, Superficial Layer I last)"]
    
    I --> J["Axon Genesis & Pathfinding"]
    J --> K["Pathway Selection (e.g., Optic Chiasm)"]
    J --> L["Target Selection (e.g., LGN Innervation)"]
    J --> M["Address Selection & Retinotopy (Chemoaffinity & Gradients)"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: No formal mathematical equations, quantitative formulas, or statistical models were introduced in the source slide text for Lecture 13. Neurogenesis and axonal guidance mechanisms were presented via structural anatomy, embryological cell biology, and molecular signaling gradients.)*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Radial Glia Division Modes & Cell Fate
> A researcher uses time-lapse video microscopy combined with retroviral GFP labeling to study neural progenitor dynamics in the embryonic forebrain. She observes a radial glial cell undergoing a horizontal cleavage plane, resulting in two daughter cells with starkly different concentrations of transcription factors and membrane-bound proteins like Notch-1. One daughter cell retains its pial fiber and progenitor status, while the other migrates away and never divides again. What type of division has occurred, and what is the fate of the migrating daughter cell?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This is an **asymmetrical division**. Asymmetrical divisions give rise to one daughter cell that retains progenitor properties (radial glia) and another daughter cell that migrates out of the ventricular zone and undergoes terminal differentiation, meaning it will never divide again. The horizontal plane of division creates an unequal distribution of regulatory proteins (such as transcription factors and Notch-1/Numb) that dictates this divergent cell fate.

> [!question] Drill 2: Cortical Lamination Mechanics
> During histological analysis of embryonic cortex development, a pathologist notes a genetic mutation that abolishes the secretion of Reelin by Cajal-Retzius cells in the marginal zone. Consequently, radial glia fibers are completely disorganized, and the normal "inside-out" layering of the cortex fails to form. Which cortical layer would you expect to have been generated first during normal development, and how does this relate to the migration path?
>
> > [!faq]- Click to reveal solution
> > **Answer:** In normal embryonic development operating via "inside-out" lamination, **deep layer VI** forms first. Neural precursor cells migrate away from the ventricular zone along radial glia processes, cross the early subplate, and settle in the cortical plate such that later-arriving cells migrate past earlier-arriving cells to form more superficial layers (with Layer I forming last). Reelin-secreting Cajal-Retzius cells are essential for maintaining the radial glial scaffold required for this precise migratory ordering.

> [!question] Drill 3: Axon Guidance & Molecular Gradients
> During spinal cord development, dorsal horn neurons must project their axons toward the ventral midline to cross into the spinothalamic tract. Once they reach the midline, they must cross it without getting trapped. Based on Lecture 13 mechanisms, which two opposing diffusible molecules mediate this precise guidance checkpoint at the ventral midline?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The two key diffusible molecules are **Netrin** and **Slit**. **Netrin** acts as a *chemoattractant* secreted by neurons in the ventral midline, drawing the dorsal horn axons toward the midline. **Slit** acts as a *chemorepellent* secreted in the ventral midline, which repels the axons away from the midline once they have crossed, preventing them from becoming trapped.