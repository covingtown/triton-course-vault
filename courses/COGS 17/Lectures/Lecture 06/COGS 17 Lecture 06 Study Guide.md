# COGS 17 Lecture 06: Other Sensory Systems

## What this lecture is about

Besides vision and hearing, the brain has two more systems that tell it about the body: the vestibular system (balance and head movement) and the somatosensory system (touch, temperature, pain and body position). Both rely on receptor cells that turn physical deformation into neural signals. Four principles run through both systems: detecting change ([[COGS 17 Lecture 06 Slides.pdf#page=10|S2.10]]), across-fiber coding ([[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]]), topographic maps with magnification ([[COGS 17 Lecture 06 Slides.pdf#page=28|S2.28]]) and the gate control of pain ([[COGS 17 Lecture 06 Slides.pdf#page=29|S2.29]]). ([[COGS 17 Lecture 06 Slides.pdf#page=1|S2.1]]; [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

## The vestibular system

The vestibular system handles balance. Its organ sits in the inner ear next to the cochlea (the hearing organ) and has two structures: the semicircular canals, which detect rotation, and the otolith organs, which detect head tilt. ([[COGS 17 Lecture 06 Slides.pdf#page=3|S2.3]], [[COGS 17 Lecture 06 Slides.pdf#page=5|S2.5]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

### Semicircular canals: rotation

The canals are three looped tubes, each in a different orthogonal plane. ([[COGS 17 Lecture 06 Slides.pdf#page=6|S2.6]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

> [!figure] Diagram: the three canal planes
> The inner ear is drawn with axes labeled X, Y and Z, illustrating that each canal lies in a different plane. ([[COGS 17 Lecture 06 Slides.pdf#page=6|S2.6]])

Each tube is filled with potassium-rich (K+) endolymph. At the base of each canal is a swelling called the ampulla. Inside the ampulla, the hair cells (the vestibular receptor cells) sit in the crista ampullaris, and their cilia are embedded in a gelatinous cap, the cupula. ([[COGS 17 Lecture 06 Slides.pdf#page=7|S2.7]], [[COGS 17 Lecture 06 Slides.pdf#page=8|S2.8]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

The key physical fact is that fluid has inertia:

1. When the head starts to rotate, the fluid in the ampulla lags behind the movement. ([[COGS 17 Lecture 06 Slides.pdf#page=9|S2.9]])
2. When the head stops, the fluid overshoots the movement. ([[COGS 17 Lecture 06 Slides.pdf#page=9|S2.9]])
3. Either way, the moving fluid pushes the cupula and bends the cilia of the hair cells, which changes how much neurotransmitter (NT) they release. ([[COGS 17 Lecture 06 Slides.pdf#page=9|S2.9]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

> [!warning] Common confusion
> The canals do not respond during steady rotation. They react only at the onset and offset of motion (acceleration and deceleration). The system detects change, not speed. ([[COGS 17 Lecture 06 Slides.pdf#page=10|S2.10]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

### How hair cells signal: a base rate that goes up or down

Vestibular hair cells are very similar to auditory hair cells: K+ in the endolymph enters, Ca++ enters, and neurotransmitter is released. The one important difference is that vestibular hair cells fire spontaneously: with no rotation, a hair cell releases a base rate of neurotransmitter. ([[COGS 17 Lecture 06 Slides.pdf#page=11|S2.11]], [[COGS 17 Lecture 06 Slides.pdf#page=12|S2.12]])

That base rate lets one cell carry information in both directions:

| Cilia bent | K+ gates | Membrane | Firing relative to base rate |
| --- | --- | --- | --- |
| Toward the tallest cilia | Open wide, K+ enters | Hypo-polarization | Increase |
| Toward the shortest cilia | Close | Hyper-polarization | Decrease |

([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 06 Slides.pdf#page=12|S2.12]])

Both increases and decreases are informative. When the head is static, or moving at constant velocity, the cell returns to its spontaneous rate. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

### Otolith organs: head tilt

The otolith ("ear stone") organs detect changes in head tilt relative to the body. They are two endolymph-filled chambers, the saccule and the utricle (together the macula, the "vestibular sacs"); the saccule has hair cells on its walls and the utricle on its floor. ([[COGS 17 Lecture 06 Slides.pdf#page=13|S2.13]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

The hair cells are embedded in a gelatinous substance on which sit calcium-carbonate crystals, the otoliths. When the head tilts, gravity makes the crystals shift and weigh down the cilia of some hair cells, whichever way you tilt. As in the canals, bending one way means firing more, bending the other way means firing less, and an upright head gives the base rate. ([[COGS 17 Lecture 06 Slides.pdf#page=14|S2.14]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

The otoliths also signal locomotion: acceleration and deceleration have the same effect as tilting backward and forward, respectively. So the otolith organs detect the start and stop of locomotion as well as head tilt. And again, the vestibular system detects only change. ([[COGS 17 Lecture 06 Slides.pdf#page=15|S2.15]])

| Structure | Detects | Mechanism |
| --- | --- | --- |
| Semicircular canals | Angular acceleration and deceleration (rotation) | Endolymph lags at the start and overshoots at the end, bending cupula and cilia ([[COGS 17 Lecture 06 Notes.pdf#page=1\|S1.1]]) |
| Otolith organs | Head tilt relative to the body (and start/stop of locomotion, [[COGS 17 Lecture 06 Slides.pdf#page=15\|S2.15]]) | Crystals shift under gravity and deform cilia ([[COGS 17 Lecture 06 Notes.pdf#page=1\|S1.1]]) |

([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 06 Slides.pdf#page=15|S2.15]])

### The vestibular pathway

Hair cells feed the vestibular ganglion, whose axons run in the 8th cranial nerve (shared with audition) ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 06 Slides.pdf#page=16|S2.16]]). From there:

```mermaid
flowchart LR
    A[Hair Cells] --> B[Vestibular Ganglion]
    B --> C[8th Cranial Nerve]
    C --> D["Vestibular Nuclei (Medulla)"]
    C --> E[Cerebellum]
    D --> F["Spinal Cord/Brain Stem (Posture)"]
    D --> G["Superior Colliculus (Coordinate w/ visual motion info)"]
    D --> H["Cranial Nerves 3,4,6 (Eye Movements)"]
    G --> I["Temporal Lobe (???)"]
```

([[COGS 17 Lecture 06 Slides.pdf#page=16|S2.16]])

What each target does:

- **Vestibular nuclei of the medulla** are the source of nausea. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Cerebellum** receives feedback for acts that require balance. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Spinal cord and brain-stem nuclei** (including the pons and the midbrain's red nucleus) regulate posture. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Superior colliculus** coordinates with vision, helping determine which movements on the retina come from the head and which from the environment. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Cranial nerves 3, 4 and 6** control eye movement, compensating for head movement so you can keep focus while the head moves. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Temporal lobe:** the higher pathway is little known. ([[COGS 17 Lecture 06 Slides.pdf#page=16|S2.16]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

### Motion sickness

> [!definition]
> Motion sickness occurs when visual and/or motor feedback is inconsistent with vestibular information; the medulla connections then cause nausea. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 06 Slides.pdf#page=17|S2.17]])

Three examples:

- **In a car:** you see the environment stream by, but velocity is constant, so there is no vestibular change and no motor feedback. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **In outer space:** you move your muscles and see the environment change, but there is no gravity and acceleration is rare, so there is no vestibular change. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Spin around, then stop:** the vestibular system still detects change for a while, but the eyes do not. This produces nystagmus: the eyes jump to compensate. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

## The somatosensory system

### Two receptor families

Somatosensory receptors are of two basic types, free nerve endings and encapsulated nerve endings. In both, deformation (or another physical impact on the cell) produces action potentials. ([[COGS 17 Lecture 06 Slides.pdf#page=19|S2.19]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

**Free nerve endings** handle pain and temperature:

- Thermoreceptors respond to temperature change.
- Nociceptors respond to pain, itch and extremes of temperature.
- Many hair follicles have free nerve endings (follicle receptors) coiled around them just under the skin. When the hair moves, the receptor responds, so body hair increases sensitivity to touch. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

([[COGS 17 Lecture 06 Slides.pdf#page=20|S2.20]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

**Encapsulated nerve endings** (mechanoreceptors) respond to touch and to proprioception, which is internal muscle and organ movement. Their layered outer coverings determine which kind of stimulus produces a response. ([[COGS 17 Lecture 06 Slides.pdf#page=21|S2.21]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

### The four mechanoreceptors

Two properties sort them: the size of the receptive field (small gives detail, a 1:1 relationship; large is convergent) and the adaptation rate (fast adapting fires at the onset and offset of a stimulus; slow adapting fires throughout it). These receptors fire action potentials. ([[COGS 17 Lecture 06 Slides.pdf#page=22|S2.22]])

| | Small receptive field (1:1 for details) | Large receptive field (convergent) |
| --- | --- | --- |
| **Fast adapting** | Meissner's corpuscles: slippage | Pacinian corpuscles: bending |
| **Slow adapting** | Merkel's discs: reading Braille | Ruffinni endings: posture |

([[COGS 17 Lecture 06 Slides.pdf#page=22|S2.22]])

The notes give the same logic with different example words: Meissner's respond to rapid change (e.g. slippage), Merkel's serve detail discrimination (e.g. reading Braille), Pacinians respond to large-scale changes (e.g. bend), and Ruffinni's respond to sustained, large-scale events (e.g. sit). ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

> [!figure] Spike-train sketches: fast versus slow adapting
> Beside the table, a fast-adapting receptor shows bursts of spikes only at "on" and "off", while a slow-adapting receptor shows spikes continuing from "on" until "off". ([[COGS 17 Lecture 06 Slides.pdf#page=22|S2.22]])

### Across-fiber coding of temperature

There are two types of temperature receptors, both free nerve endings:

- **Warm-best (WB)** receptors respond best to stimuli warmer than the skin and fire faster as temperature increases. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- **Cool-best (CB)** receptors respond best to stimuli cooler than the skin and fire faster as temperature decreases. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])

The response ranges of the two types overlap. So no single receptor type tells you the temperature; it is coded by the distribution of activity across both types, which is across-fiber coding. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]])

About 89°F (32°C) is "physiological zero": it feels neither cold nor hot, because it produces equal responses from WB and CB receptors. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]])

| Temperature | Code |
| --- | --- |
| 73° | WB < CB |
| 89° | WB = CB |
| 105° | WB > CB |

([[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]])

It is the relative proportion of activity across fibers that codes for a given temperature. ([[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]])

> [!figure] Tuning curves: cool-best and warm-best receptors
> Two overlapping bell-shaped curves plot receptor response against temperature: the CB curve peaks on the cool side and the WB curve on the warm side, crossing near 89°, with dashed lines marked at 73°, 89° and 105°. ([[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]])

> [!example] Worked example: selective adaptation
> Chill your hand in ice water. The CB receptors adapt more than the WB receptors. Then put the hand in tepid 89°F water. The 89°F water now produces the code normally associated with 105°F (WB > CB), so it feels warm. The aftereffect is evidence that temperature is coded across fibers rather than by one receptor type. ([[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 06 Slides.pdf#page=24|S2.24]])

### Two pathways to the cortex

```mermaid
flowchart TB
    subgraph ST["Spinal Thalamic Pathway"]
        direction TB
        A1[Free Nerve Ending] --> A2["Dorsal horn of spinal cord (synapse here)"]
        A2 --> A3["Cross-over in spinal cord"]
        A3 --> A4["VPN of Thalamus"]
    end
    subgraph ML["Medial Lemniscal Pathway"]
        direction TB
        B1[Encapsulated Nerve Ending] --> B2["Dorsal horn of spinal cord (ascends ipsilateral side)"]
        B2 --> B3["Medulla (ipsilateral)"]
        B3 --> B4["Cross-over in medulla"]
        B4 --> B5["VPN of Thalamus"]
    end
    A4 --> S["Cortex S1, then S2"]
    B5 --> S
```

([[COGS 17 Lecture 06 Slides.pdf#page=25|S2.25]], [[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

| | Spinal-Thalamic | Medial Lemniscal |
| --- | --- | --- |
| Receptors | Free nerve endings | Encapsulated receptors |
| First synapse | In the spinal cord (dorsal root); second-order neurons cross over in the cord and ascend on the contralateral side ([[COGS 17 Lecture 06 Notes.pdf#page=2\|S1.2]]) | One collateral synapses in the cord, but the main fiber ascends ipsilaterally and synapses first in the ipsilateral medulla |
| Cross-over | Spinal cord | Brain stem (tract called "Medial Lemniscus") |
| Target | Contralateral VPN (Ventral Posterior Nucleus of the Thalamus) | Contralateral VPN |
| Fibers | Small in diameter, mostly unmyelinated, so relatively SLOW ([[COGS 17 Lecture 06 Notes.pdf#page=2\|S1.2]]) | Large and myelinated, so very FAST ([[COGS 17 Lecture 06 Notes.pdf#page=2\|S1.2]]) |

([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=25|S2.25]])

Details worth knowing:

- The pathway is named for the sites of its first two synapses (spinal cord, thalamus). In both pathways the first major synapse occurs at the place of cross-over. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])
- The synapse in the spinal cord plays a role in some reflexes (covered in the upcoming Motor Processes lecture). ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])
- The longest nerve cells in the body, reaching from the toes to the brain, are in the medial lemniscal pathway. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])
- From the VPN, the message continues on the contralateral side to S1 and then S2, both in parietal cortex. After S1, the corpus callosum exchanges information, so S2 responds to both sides, although it shows dominance for the contralateral side. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=27|S2.27]])
- These are the primary pathways; there are a variety of other collateral paths. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

> [!example] Worked example: Brown-Sequard syndrome
> Damage to only one side of the spinal cord, say the right, causes reduced or lost touch and position sense on the ipsilateral (right) side below the injury, because the medial lemniscal fibers have not yet crossed. It also causes reduced or lost temperature and pain detection on the contralateral (left) side below the injury, because the spinal-thalamic fibers cross over in the spinal cord. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=26|S2.26]])

### Somatosensory cortex and the Penfield map

Somatosensory cortex lies in the post-central gyrus of the parietal lobe, just posterior to the central sulcus, which separates the parietal and frontal lobes. There are multiple parallel maps for touch, proprioception, temperature and pain. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

The body is mapped topologically: feet, legs, body, arms, hands and face are laid out preserving the spatial relationships of the sensory surface. This is the Penfield map ("homunculus", "little man"). ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=28|S2.28]])

> [!definition]
> Magnification factor: any area with small receptive fields and a high density of high-acuity (1:1) receptors takes up a disproportionately large area of the cortical map, like the fovea of the retina. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

That is why the Penfield map looks bizarre, with large hands (object identification, manipulation, gesture) and mouth (speaking, eating, kissing) against a small torso. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=28|S2.28]])

> [!figure] Drawing: the Penfield map
> A cross-section of cortex with the body drawn along it, labeled from toes and genitals at one end through hand, fingers, face, lips, tongue and pharynx at the other. The hands and mouth regions are drawn very large, illustrating magnification (high acuity means detail discrimination). ([[COGS 17 Lecture 06 Slides.pdf#page=28|S2.28]])

### Gate theory of pain control

Gate theory explains endogenous analgesia (pain reduction) through negative feedback from the brain or body. Nociceptors release Substance P in the spinal cord, stimulating "T cells" that send the message up to the brain. T-cell activity can be inhibited by "closing the gate" in three ways. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=29|S2.29]])

```mermaid
flowchart TB
    N["Nociceptor (pain, itch)"] -->|Substance P| T["T cell in spinal cord"]
    T --> V["VPN, then cortex S1"]
    G1["Gate 1: touch receptors near the pain"] --> SG["SG cell (inhibitory inter-neuron)"]
    PAG["Gate 2: PAG (midbrain) releases endorphins"] -->|inhibits inhibitory cells in| R["Raphe (hindbrain)"]
    R --> SG
    SG -.->|inhibits| T
```

([[COGS 17 Lecture 06 Slides.pdf#page=29|S2.29]], [[COGS 17 Lecture 06 Slides.pdf#page=30|S2.30]])

1. **Gate 1: touch.** Touch receptors near the source of pain are stimulated (scratching around a mosquito bite). Collaterals synapse in the spinal cord and stimulate inhibitory inter-neurons (SG cells), which inhibit T cells from reacting to Substance P. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=29|S2.29]])
2. **Gate 2: the periaqueductal grey (PAG).** The PAG in the midbrain releases inhibitory endorphins ("endogenous morphine"). These inhibit the inhibitory cells of the raphe system in the hindbrain, which lets the raphe send an excitatory neurotransmitter to the spinal cord. That stimulates the SG cells, which inhibit the T cells. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=30|S2.30]])
3. **Gate 3: in the brain.** Some brain cells that release Substance P have receptor sites on their terminals that respond to inhibiting endorphins. Through axo-axonal connections, endorphins directly inhibit presynaptic release of Substance P. Activity along pain pathways provokes activity from endorphin cells. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 06 Slides.pdf#page=31|S2.31]])

Examples of gate 3 in action are activation on cue from the hypothalamus when sexual activity begins (anticipatory pain prevention) and during strenuous exercise (the "runner's high"). ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

Acupuncture may work by stimulating PAG endorphin release, by directly stimulating inhibitory inter-neurons in the cord, or both. Naloxone, an endorphin antagonist, blocks the effects of acupuncture. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

> [!warning] Common confusion
> The gate is closed by inhibition of the T cell, not by silencing the nociceptor. The SG cells inhibit the T cells, and endorphins inhibit presynaptic release of Substance P in the brain. ([[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])

## Know for the exam

- [ ] Name the two parts of the vestibular organ and say what each detects (rotation versus head tilt). ([[COGS 17 Lecture 06 Slides.pdf#page=5|S2.5]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- [ ] Explain how the semicircular canals work: three orthogonal planes, endolymph, ampulla, crista, cupula, lag at the start of rotation, overshoot at the end. ([[COGS 17 Lecture 06 Slides.pdf#page=9|S2.9]], [[COGS 17 Lecture 06 Slides.pdf#page=6|S2.6]], [[COGS 17 Lecture 06 Slides.pdf#page=7|S2.7]], [[COGS 17 Lecture 06 Slides.pdf#page=8|S2.8]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- [ ] Explain why the vestibular system detects only change, and how a spontaneous base rate lets hair cells signal both directions of bending. ([[COGS 17 Lecture 06 Slides.pdf#page=12|S2.12]], [[COGS 17 Lecture 06 Slides.pdf#page=15|S2.15]])
- [ ] Describe how otoliths signal tilt and why acceleration resembles tilting backward. ([[COGS 17 Lecture 06 Slides.pdf#page=15|S2.15]])
- [ ] Trace the vestibular pathway and give the function of each target. ([[COGS 17 Lecture 06 Slides.pdf#page=16|S2.16]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- [ ] Explain motion sickness with the car, space and spinning examples. ([[COGS 17 Lecture 06 Slides.pdf#page=17|S2.17]], [[COGS 17 Lecture 06 Notes.pdf#page=1|S1.1]])
- [ ] Sort the four mechanoreceptors by receptive-field size and adaptation rate, with an example of each. ([[COGS 17 Lecture 06 Slides.pdf#page=22|S2.22]])
- [ ] Explain across-fiber coding of temperature and use it to explain the selective-adaptation aftereffect. ([[COGS 17 Lecture 06 Slides.pdf#page=23|S2.23]], [[COGS 17 Lecture 06 Slides.pdf#page=24|S2.24]])
- [ ] Contrast the spinal-thalamic and medial lemniscal pathways: receptors, cross-over site, speed. ([[COGS 17 Lecture 06 Slides.pdf#page=25|S2.25]], [[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])
- [ ] Predict the deficits of Brown-Sequard syndrome on each side. ([[COGS 17 Lecture 06 Slides.pdf#page=26|S2.26]])
- [ ] Explain topological mapping and magnification factor in the Penfield map. ([[COGS 17 Lecture 06 Slides.pdf#page=28|S2.28]])
- [ ] Describe the three gates of gate theory and what role Substance P, SG cells, the PAG, endorphins and naloxone play. ([[COGS 17 Lecture 06 Slides.pdf#page=29|S2.29]], [[COGS 17 Lecture 06 Slides.pdf#page=30|S2.30]], [[COGS 17 Lecture 06 Slides.pdf#page=31|S2.31]], [[COGS 17 Lecture 06 Notes.pdf#page=2|S1.2]])
