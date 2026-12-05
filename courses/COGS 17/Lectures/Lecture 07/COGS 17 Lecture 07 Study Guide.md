# COGS 17 Lecture 07: Motor Processes

## What this lecture is about

The order is bottom up. First the muscle itself: how a motor neuron's signal becomes a contraction. Then the spinal reflexes that act without the brain, the two big descending pathways, and the two subcortical structures that shape movement (the cerebellum and the basal ganglia). It ends with the motor areas of the cortex. ([[COGS 17 Lecture 07 Slides.pdf#page=1|S2.1]])

## Three kinds of muscle

| Type | Where | Key properties |
| --- | --- | --- |
| Striate (skeletal) | Attached by tendons to bones (facial muscles too) | Voluntary movements ([[COGS 17 Lecture 07 Slides.pdf#page=2\|S2.2]]; [[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]) |
| Cardiac | Heart | Endogenous rhythm of activity, modified by neurons ([[COGS 17 Lecture 07 Slides.pdf#page=2\|S2.2]]) |
| Smooth | Internal organs | Can sustain contraction; mostly autonomically controlled ([[COGS 17 Lecture 07 Slides.pdf#page=2\|S2.2]]) |

Striate muscle is the focus from here on. It is a band of parallel fibers; each fiber is made of many cells but acts as a unit ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

### Antagonistic pairs

Skeletal muscles come in antagonistic pairs. A **flexor** moves a bone toward the body, and the paired **extensor** moves the same bone away from the body ([[COGS 17 Lecture 07 Slides.pdf#page=3|S2.3]]). This pairing returns in the Golgi reflex below.

## From motor neuron to contraction

The link between nerve and muscle is the **neuro-muscular junction**.

1. A motor neuron (an "alpha motor neuron") leaves the spine through the ventral root and synapses directly onto striate muscle. It releases acetylcholine (ACh), which is always sufficient to trigger a response ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 07 Slides.pdf#page=4|S2.4]]).
2. The muscle fiber responds the way a neuron would: all-or-nothing depolarization, with Na+ gates opening (Na+ enters) and then K+ gates ([[COGS 17 Lecture 07 Slides.pdf#page=4|S2.4]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).
3. The change in polarity opens Ca++ gates, and Ca++ enters the cell ([[COGS 17 Lecture 07 Slides.pdf#page=4|S2.4]]).
4. In a neuron, Ca++ entry would cause neurotransmitter release. In muscle, Ca++ instead activates the sarcomeres and the muscle contracts ([[COGS 17 Lecture 07 Slides.pdf#page=4|S2.4]]).
5. Afterward Ca++ is actively pumped out, and a Na+/K+ pump repolarizes the fiber for the next contraction ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

One axon usually branches to many muscle fibers. The fewer fibers per axon, the more precise the control ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

### The sarcomere

Each fiber contains a string of **sarcomeres**, the contractile units. Two proteins do the work ([[COGS 17 Lecture 07 Slides.pdf#page=5|S2.5]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]):

> [!definition] Myosin and actin
> **Myosin** is the thick filament, with knobby bead-like clusters (cross bridges) along it. **Actin** is the thin filament, a coiled double-strand braid anchored to the muscle at the Z disk. ([[COGS 17 Lecture 07 Slides.pdf#page=6|S2.6]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]])

When Ca++ enters, the cross bridges activate. They "row" into pairs of actin coils, hooking in, bending to tighten the coil, releasing and repeating, which pulls the actin closer together ([[COGS 17 Lecture 07 Slides.pdf#page=6|S2.6]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

> [!figure] Diagram: a sarcomere between two Z disks
> Z disks bound the sarcomere on each side. Actin strands (marked + at the Z disk end, - toward the middle) are attached to the Z disks, and rows of myosin sit in the middle, overlapping the inner ends of the actin. A larger drawing above shows the sarcomere inside a myofibril inside a muscle fiber. ([[COGS 17 Lecture 07 Slides.pdf#page=5|S2.5]])

The only active muscle response is contraction. Stretch is always passive ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

## Spinal reflexes

Most reflexes run through spinal cord circuits, with no brain participation ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

### Stretch reflex

A **muscle spindle**, a proprioceptor in the muscle, detects passive stretch (a doctor's hammer on the knee, or a shift of weight while walking). Its axon goes to the spinal cord and excites a motor neuron back to the same muscle, which contracts and counters the stretch ([[COGS 17 Lecture 07 Slides.pdf#page=8|S2.8]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

```mermaid
flowchart LR
    A["Muscle Spindle (a Proprioceptor) detects passive stretch"] --> B["Motor Neuron in Spinal Cord"]
    B --> C["Same muscle contracts, counters passive stretch"]
```
([[COGS 17 Lecture 07 Slides.pdf#page=8|S2.8]])

This is the only one-synapse (mono-synaptic) reflex ([[COGS 17 Lecture 07 Slides.pdf#page=8|S2.8]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). The Golgi and pain withdrawal reflexes below each pass through an interneuron.

### Golgi reflex

The **Golgi tendon organ**, a proprioceptor in the tendon, detects how hard a muscle is contracting. If the muscle pulls so hard that it threatens to tear, the Golgi tendon organ signals the spinal cord ([[COGS 17 Lecture 07 Slides.pdf#page=9|S2.9]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). Two parallel circuits then reduce the contraction ([[COGS 17 Lecture 07 Slides.pdf#page=10|S2.10]]):

```mermaid
flowchart TD
    G["Golgi Tendon Organ signals Spinal Cord"] --> I1["Inhibitory Inter-Neuron"]
    G --> I2["Excitatory Inter-Neuron"]
    I1 --> M1["inhibits Motor Neuron to original muscle, reducing contraction"]
    I2 --> M2["excites Motor Neuron to Antagonistic muscle, increasing its contraction"]
    M2 --> R["decreases original's contraction"]
```
([[COGS 17 Lecture 07 Slides.pdf#page=10|S2.10]])

The antagonistic pairing explains the second branch: inhibiting a flexor usually also excites its paired extensor, and inhibiting an extensor excites its flexor ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

> [!figure] Anatomical drawing: the Golgi reflex at the knee
> A leg drawing labels the quadriceps (extensor) and hamstrings (flexor), the Golgi tendon organ at the tendon, and the afferent and efferent fibers meeting interneurons in the spinal cord. ([[COGS 17 Lecture 07 Slides.pdf#page=10|S2.10]])

### Pain withdrawal reflex

A **nociceptor** (pain receptor) detects a noxious stimulus and synapses in the spinal cord on an excitatory interneuron. That interneuron excites a motor neuron, which contracts a flexor muscle to pull the body part away, as when you jerk your hand off a hot stove ([[COGS 17 Lecture 07 Slides.pdf#page=11|S2.11]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). Signals along myelinated motor neurons reach the muscle before the pain signal even reaches the brain ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

### Scratch reflex and oscillator circuits

A dog's rhythmic scratch with a hind leg is an **oscillator circuit**, like the human "raspberry" (tongue/lip vibration). Such circuits can be reflexive or controlled, as in clapping ([[COGS 17 Lecture 07 Slides.pdf#page=12|S2.12]]). The rate is relatively fixed and mediated by the spinal cord, and it stays the same even if the cord is severed from the brain ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

Oscillator circuits are produced by central pattern generators in the cord, the cerebellum and elsewhere. In humans they probably underlie many learned motor programs, including dance, speech and writing ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). The scratch reflex is labeled a cerebellar reflex ([[COGS 17 Lecture 07 Slides.pdf#page=12|S2.12]]), though its rate is set in the spinal cord ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

> [!figure] Photo: a dog scratching with a hind leg
> A dog sits scratching at its neck with a raised hind leg, illustrating the rhythmic oscillator circuit. ([[COGS 17 Lecture 07 Slides.pdf#page=12|S2.12]])

### Infant reflexes

| Reflex | Trigger and response | Notes |
| --- | --- | --- |
| Babkin | Press the palms and the fingers grasp and the mouth opens | A vestigial attempt to cling to fur; labeled a cerebellar reflex ([[COGS 17 Lecture 07 Slides.pdf#page=13\|S2.13]]) |
| Rooting | Touch the cheek and the head turns and the infant suckles | Can reappear in very drunk adults, if the cerebellum is suppressed by alcohol ([[COGS 17 Lecture 07 Slides.pdf#page=14\|S2.14]]) |
| Grasping | Touch the hand and it grabs | Can support weight for the first few days of life, then lost; vestigial from furry primate ancestors ([[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]) |

These reflexes can also reappear after brain damage, and they are in part mediated by the cerebellum ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

### Reflex comparison

| Reflex | Sensor | Spinal circuit | Result |
| --- | --- | --- | --- |
| Stretch | Muscle spindle | Directly to motor neuron (one synapse) | Same muscle contracts ([[COGS 17 Lecture 07 Slides.pdf#page=8\|S2.8]]) |
| Golgi | Golgi tendon organ | Inhibitory interneuron and excitatory interneuron | Original muscle inhibited, antagonist excited ([[COGS 17 Lecture 07 Slides.pdf#page=10\|S2.10]]) |
| Pain withdrawal | Nociceptor | Excitatory interneuron | Flexor contracts, body part pulled away ([[COGS 17 Lecture 07 Slides.pdf#page=11\|S2.11]]) |

> [!warning] Common confusion
> Only the stretch reflex is mono-synaptic ([[COGS 17 Lecture 07 Slides.pdf#page=8|S2.8]]). The Golgi reflex is not a second version of the stretch reflex. It does the opposite: the stretch reflex makes the muscle contract more, while the Golgi reflex works on an over-contracting muscle by reducing contraction ([[COGS 17 Lecture 07 Slides.pdf#page=8|S2.8]]; [[COGS 17 Lecture 07 Slides.pdf#page=9|S2.9]]).

## Two descending pathways

There are many complex motor pathways. Two major ones are the cortico-spinal and the ventro-medial tracts ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

| | Cortico-spinal (pyramidal) | Ventro-medial |
| --- | --- | --- |
| Controls | Voluntary motion on the contralateral side, especially precise peripheral movements (hands, fingers, limbs, face) ([[COGS 17 Lecture 07 Slides.pdf#page=15\|S2.15]]; [[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]) | Posture, neck, shoulders and trunk, where one side cannot move separately from the other; includes walking ([[COGS 17 Lecture 07 Slides.pdf#page=16\|S2.16]]) |
| Side | Contralateral: most fibers cross in the medulla ([[COGS 17 Lecture 07 Slides.pdf#page=15\|S2.15]]) | Bilateral and ipsi-lateral ([[COGS 17 Lecture 07 Slides.pdf#page=16\|S2.16]]) |
| Origin and path | Large pyramid cells in Motor Cortex, synapsing in the spinal cord on interneurons or motor neurons ([[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]) | Several sub-paths from sub-cortex, making multiple connections in the Tectum, Vestibular Nucleus and Reticular Formation, then to the cord ([[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]) |

Sources for the table: cortico-spinal ([[COGS 17 Lecture 07 Slides.pdf#page=15\|S2.15]]; [[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]), ventro-medial ([[COGS 17 Lecture 07 Slides.pdf#page=16\|S2.16]]; [[COGS 17 Lecture 07 Notes.pdf#page=1\|S1.1]]).

The cortico-spinal route is fast and myelinated ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). Some fibers synapse first at the red nucleus, where they integrate with vestibular and cerebellar information, but most go straight to the cord ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). The corticobulbar tract carries face movements, crosses over in the pons and reaches the face through the trigeminal nerve ([[COGS 17 Lecture 07 Slides.pdf#page=15|S2.15]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

The ventro-medial tracts are primarily ipsi-lateral, though some collaterals cross over in the brain stem. They work together with sensory activity (for example head and eye movement) and with gross body movement such as walking, and all of these involve both sides at once ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 07 Slides.pdf#page=16|S2.16]]).

> [!figure] Anatomical drawing: the cortico-spinal and corticobulbar paths
> A stack of brain-stem and cord cross-sections runs from cortex down to spinal cord. The arm path (cortico-spinal) descends and crosses to the contralateral spinal cord in the medulla. The face path (corticobulbar) crosses in the pons and ends at the trigeminal nerve. ([[COGS 17 Lecture 07 Slides.pdf#page=15|S2.15]])

> [!warning] Common confusion
> Contralateral control: most cortico-spinal fibers cross in the medulla, and the face path crosses in the pons. The ventro-medial system is the exception: it is bilateral and mainly ipsi-lateral ([[COGS 17 Lecture 07 Slides.pdf#page=15|S2.15]]; [[COGS 17 Lecture 07 Slides.pdf#page=16|S2.16]]).

## The cerebellum

The cerebellum is the "little brain": 13% of brain mass, yet it holds more neurons (about 50 billion) than the rest of the brain combined. Its functions are still being discovered ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 07 Slides.pdf#page=21|S2.21]]). A mnemonic: Sarah the ballerina has a hell of a cerebellum ([[COGS 17 Lecture 07 Slides.pdf#page=18|S2.18]]).

### What it does

The cerebellum handles rapid, well-coordinated, often **ballistic** movements that need precise aiming and timing, the "motor programs" ([[COGS 17 Lecture 07 Slides.pdf#page=19|S2.19]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]). These include:

- **Saccades**, the ballistic jump of the eyes from one focus point to another. Once begun, a saccade cannot be stopped ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 07 Slides.pdf#page=19|S2.19]]).
- Learned, well-practiced behaviors, from clapping to complex athletic or manual skills ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 07 Slides.pdf#page=19|S2.19]]).
- Judging and responding to the speed of moving stimuli, auditory intervals, and the timing of cued attention shifts ([[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]; [[COGS 17 Lecture 07 Slides.pdf#page=19|S2.19]]).

These behaviors often depend on real-time sensori-motor feedback, and are often executed with minimum cognitive intervention ([[COGS 17 Lecture 07 Slides.pdf#page=19|S2.19]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).

### Inputs and outputs

The cerebellum receives proprioception from the spinal cord and sensory information (especially visual and vestibular) through the cranial nerves. It also receives information from the cortex about planned and initiated movements, and it computes the details of the required muscle outputs ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]). It projects to all major motor structures in the brain, including the ventrolateral thalamus (VLN) and on to the cortex. It has no direct projections to motor neurons, so it works by influencing the signals sent down the tracts above ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

### The circuit that codes time

In the cerebellar cortex, parallel fibers run like wires along long rows of "telephone poles", the Purkinje cells ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=22|S2.22]]).

1. Action potentials travel along the parallel fibers and excite the Purkinje cells ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
2. The Purkinje cells send inhibition down to the deep nuclei ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
3. When released from inhibition, the deep nuclei spontaneously command motor nuclei in the brain, ultimately activating antagonistic muscle groups to start and stop each movement ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

```mermaid
flowchart LR
    P["Parallel Fibers (telephone lines)"] -->|excite| PC["Purkinje Cells (telephone poles)"]
    PC -->|inhibition| D["Deep Nuclei"]
    D -->|"send info up motor pathway"| M["motor nuclei"]
```
([[COGS 17 Lecture 07 Slides.pdf#page=22|S2.22]]; [[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]])

The key idea is that this circuit codes TIME as DISTANCE: the timing of the outputs is coded by how far the signals travel along the Purkinje array ([[COGS 17 Lecture 07 Slides.pdf#page=22|S2.22]]; [[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]). Different Purkinje cells correspond to different muscle groups, and activity along the parallel tracts represents the timing of different moves through changes in Purkinje output at different places along the array ([[COGS 17 Lecture 07 Slides.pdf#page=22|S2.22]]).

> [!figure] Diagram: cerebellar circuit
> A three-dimensional drawing of rows of Purkinje cells crossed by parallel fibers, with sensory and motor feedback entering from below and the deep nuclei sending output. The parallel fibers are labeled "telephone lines" and the Purkinje cells "telephone poles". ([[COGS 17 Lecture 07 Slides.pdf#page=22|S2.22]])

### Alcohol and the sobriety test

Cerebellar neurons are particularly sensitive to alcohol ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=23|S2.23]]). Sobriety tests therefore use cerebellar-controlled actions: a smooth ballistic motion of the hand to the face, and walking a straight line, which requires balance and integration of vestibular input ([[COGS 17 Lecture 07 Slides.pdf#page=23|S2.23]]; [[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]). The same suppression explains why the rooting reflex can come back in a very drunk adult ([[COGS 17 Lecture 07 Slides.pdf#page=14|S2.14]]).

## The basal ganglia

The **basal ganglia** (BG) are a complex set of large subcortical structures that organize behavior, especially learned, task-based sequences ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]]).

### Structure

- The caudate nucleus, putamen, globus pallidus and claustrum all exchange information with each other ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
- The caudate nucleus plus the putamen form the **striatum**, the input side. It mainly receives sensori-motor information from the thalamus, tegmentum and cortex ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]]).
- The **globus pallidus** (G.P.) is the output side. It sends output up to the motor cortex via the thalamus, and down via the red nucleus to the cerebellum and cord ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]]).
- The claustrum lies just below the cortex at the insula and connects with the cortex, especially frontal and sensory areas ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

The BG are a **re-entrant** system: information cycles from the cortex to subcortical structures and back again ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]). The system also keeps track of the status of "sub-goals" ([[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]]).

> [!figure] Anatomical drawing: the basal ganglia
> A brain with the basal ganglia highlighted inside it. The caudate nucleus and putamen are bracketed as the striatum (input), and the globus pallidus is bracketed as G.P. (output). The thalamus and amygdala are labeled nearby. ([[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]])

### Motor and more

- BG are involved in the direction and amplitude of slow, smooth-changing voluntary movements, such as posture and walking ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
- They may "automate" complex sequential processes such as driving, and "select" what is appropriate when. That means using stored information to guide use, and producing a habit when conditions are judged to be met ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]]).
- Overactive links with prefrontal cortex lead to obsessive-compulsive disorder (OCD): behavior is repeated with no task satisfaction ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
- Other prefrontal links are implicated in attention deficit disorder (ADD): difficulty staying on task ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
- BG also connect directly with the limbic system, including the amygdala (emotion) and nucleus accumbens (reinforcement) ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

### Parkinson's disease

**Symptoms:** rigidity, tremors, difficulty initiating and stopping movement, and memory and other cognitive deficits ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]). It eventually leads to paralysis and death ([[COGS 17 Lecture 07 Slides.pdf#page=25|S2.25]]).

**Cause, step by step:**

```mermaid
flowchart TD
    A["Dopaminergic axons from Substantia Nigra (Tegmentum) to Striatum degenerate"] --> B["Insufficient DOPAMINE to Striatum"]
    B --> C["Greater inhibition from Globus Pallidus to motor nucleus of Thalamus"]
    C --> D["Less Thalamic excitation of Cortex"]
    D --> E["Tremors, difficulty with smooth execution, cognitive deficits"]
```
([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=25|S2.25]])

**Treatment:** L-dopa, a dopamine precursor that crosses the blood-brain barrier. It reduces symptoms but does not prevent continued neural degeneration, and can have serious side effects ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]). The side effects arise because dopamine is so widespread and multi-functioned in the brain ([[COGS 17 Lecture 07 Slides.pdf#page=26|S2.26]]).

**Causes:** head trauma and environmental toxins can cause it ([[COGS 17 Lecture 07 Slides.pdf#page=26|S2.26]]). Some cases are traced to pesticides: ingested MPTP is converted to MPP+, which accumulates in the substantia nigra ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

> [!figure] Anatomical drawing: brain regions affected by Parkinson's disease
> A cut-away brain with the motor cortex, striatum (caudate nucleus and putamen), substantia nigra, globus pallidus, thalamus, locus ceruleus, raphe nuclei and brainstem labeled. A small inset repeats the basal ganglia drawing. ([[COGS 17 Lecture 07 Slides.pdf#page=25|S2.25]])

> [!warning] Common confusion
> The loss in Parkinson's is of dopamine input to the striatum, from the substantia nigra. The result is more inhibition from the globus pallidus onto the thalamus, so the cortex gets less excitation and movement is harder to start. It is not extra excitation of the cortex ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=25|S2.25]]).

## The motor cortex

### Primary motor cortex

The primary motor cortex sits in the frontal lobe on the precentral gyrus, just anterior to the central sulcus. It contains a topological map of the body and receives from the corresponding map in the nearby somatosensory cortex ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=27|S2.27]]; [[COGS 17 Lecture 07 Slides.pdf#page=28|S2.28]]). It has no direct connection to muscles. It sends commands to motor neurons in the brain stem and spinal cord ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

Motor cortex is the pre-central gyrus; somatosensory cortex is the post-central gyrus ([[COGS 17 Lecture 07 Slides.pdf#page=28|S2.28]]).

> [!figure] Anatomical drawing: topological maps in motor and somatosensory cortex
> Two side-by-side body maps. On the left, the motor cortex (pre-central gyrus) is laid out from toes and ankle at the top to hand, face, lips, tongue and pharynx lower down. On the right, the somatosensory cortex (post-central gyrus) is laid out the same way. A caption says the motor map is aligned with the topological map of body surface in the adjacent somatosensory cortex. ([[COGS 17 Lecture 07 Slides.pdf#page=28|S2.28]])

> [!figure] Sculpture: the motor homunculus
> A model of a small body with a large mouth and tongue and huge hands. The hands are particularly magnified even compared to the somatosensory map. ([[COGS 17 Lecture 07 Slides.pdf#page=29|S2.29]])

### Secondary motor cortex: planning

The secondary motor cortex is involved in planning movement ([[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

| Area | Location | What it does |
| --- | --- | --- |
| Premotor cortex | Frontal lobe, anterior to primary motor cortex | Active during "preparation to move", just before primary motor cortex activity. Includes much of Broca's area, involved in producing grammatical speech (more later) ([[COGS 17 Lecture 07 Notes.pdf#page=2\|S1.2]]; [[COGS 17 Lecture 07 Slides.pdf#page=30\|S2.30]]) |
| Supplementary motor cortex | Frontal lobe, anterior to primary motor and dorsal to premotor cortex | Like premotor, active during preparation, but especially for rapid sequences of movements. Receives from parietal cortex, including somato- (especially proprioceptive) and posterior visio-spatial maps ([[COGS 17 Lecture 07 Notes.pdf#page=2\|S1.2]]) |

> [!figure] Anatomical drawing: Broca's area as "prepare to speak"
> A side view of the brain with Broca's area circled in the frontal lobe and labeled "Prepare to Speak", with Wernicke's area marked farther back. A small inset locates the primary motor, supplementary motor and premotor cortex and posterior parietal cortex. ([[COGS 17 Lecture 07 Slides.pdf#page=30|S2.30]])

### Mirror cell system

The premotor cortex also contains a mirror cell system working with the visio-spatial parietal cortex. Mirror cells respond when you see or feel yourself performing a familiar act, and the same cells respond when you see another person perform that act. This is a simulation of the observed action, integrated with the activity of mirror cells in the parietal lobe ([[COGS 17 Lecture 07 Slides.pdf#page=31|S2.31]]; [[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).

## Know for the exam

- [ ] Name the three muscle types and say which one gets the focus ([[COGS 17 Lecture 07 Slides.pdf#page=2|S2.2]]).
- [ ] Define flexor and extensor and explain antagonistic pairs ([[COGS 17 Lecture 07 Slides.pdf#page=3|S2.3]]).
- [ ] Walk through the neuro-muscular junction: ACh, Na+, Ca++, sarcomere contraction, then the pumps that reset the fiber ([[COGS 17 Lecture 07 Slides.pdf#page=4|S2.4]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).
- [ ] Describe how actin and myosin produce contraction, and state that only contraction is active ([[COGS 17 Lecture 07 Slides.pdf#page=6|S2.6]]; [[COGS 17 Lecture 07 Notes.pdf#page=1|S1.1]]).
- [ ] For the stretch, Golgi and pain withdrawal reflexes, give the sensor, the spinal circuit and the result; say which is the only mono-synaptic reflex ([[COGS 17 Lecture 07 Slides.pdf#page=8|S2.8]]; [[COGS 17 Lecture 07 Slides.pdf#page=10|S2.10]]; [[COGS 17 Lecture 07 Slides.pdf#page=11|S2.11]]).
- [ ] Explain why a Golgi reflex also excites the antagonist ([[COGS 17 Lecture 07 Slides.pdf#page=10|S2.10]]).
- [ ] Compare the cortico-spinal and ventro-medial tracts by function and by side of the body, and say where each crosses ([[COGS 17 Lecture 07 Slides.pdf#page=15|S2.15]]; [[COGS 17 Lecture 07 Slides.pdf#page=16|S2.16]]).
- [ ] List what the cerebellum does and explain how time is coded as distance in the Purkinje and parallel fiber circuit ([[COGS 17 Lecture 07 Slides.pdf#page=19|S2.19]]; [[COGS 17 Lecture 07 Slides.pdf#page=22|S2.22]]).
- [ ] Give the cerebellar sobriety tests and why alcohol affects them ([[COGS 17 Lecture 07 Slides.pdf#page=23|S2.23]]).
- [ ] Describe the basal ganglia's parts (striatum as input, globus pallidus as output), their functions and their pathologies (OCD, ADD, Parkinson's) ([[COGS 17 Lecture 07 Slides.pdf#page=24|S2.24]]; [[COGS 17 Lecture 07 Notes.pdf#page=2|S1.2]]).
- [ ] Explain the dopamine to globus pallidus to thalamus chain in Parkinson's disease, L-dopa and its limits ([[COGS 17 Lecture 07 Slides.pdf#page=25|S2.25]]; [[COGS 17 Lecture 07 Slides.pdf#page=26|S2.26]]).
- [ ] Locate primary, premotor and supplementary motor cortex, and describe the motor map, the premotor role with Broca's area, and mirror cells ([[COGS 17 Lecture 07 Slides.pdf#page=27|S2.27]]; [[COGS 17 Lecture 07 Slides.pdf#page=30|S2.30]]; [[COGS 17 Lecture 07 Slides.pdf#page=31|S2.31]]).
