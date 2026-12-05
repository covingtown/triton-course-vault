# COGS 17 Lecture 05: Perception: Audition

## What this lecture is about

Hearing turns pressure waves in air into neural signals, and the brain then reads those signals for two things: what pitch a sound has and where it came from. The explanation follows the sound inward: through the outer and middle ear, into the cochlea where hair cells transduce vibration, then up the auditory pathway to cortex. Along the way you meet three coding tricks (place coding, temporal coding with the volley principle, and timing-difference detectors) that all rest on the idea that a stimulus is coded by the pattern of activity across many cells. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

## Describing a sound wave

A sound is a wave of condensation and rarefaction: molecules of the medium (air) oscillate, bunching up and spreading out. Three properties describe it. ([[COGS 17 Lecture 05 Slides.pdf#page=2|S2.2]], [[COGS 17 Lecture 05 Slides.pdf#page=3|S2.3]])

| Property | Definition | Perceived as |
| --- | --- | --- |
| Frequency | Number of cycles per second (Hz); set by the speed at which the molecules of the medium oscillate | Pitch |
| Phase | Place in the cycle of condensation and rarefaction (peak or trough) | Used for localization |
| Amplitude | Distance a given molecule of the medium travels during its oscillation | Loudness (low amplitude is a soft sound, high amplitude a loud one) |

Sources for the table: frequency ([[COGS 17 Lecture 05 Slides.pdf#page=3|S2.3]], [[COGS 17 Lecture 05 Slides.pdf#page=16|S2.16]]), phase ([[COGS 17 Lecture 05 Slides.pdf#page=5|S2.5]]), amplitude ([[COGS 17 Lecture 05 Slides.pdf#page=6|S2.6]]).

> [!example] Worked example: reading frequency off a wave
> Six cycles in one second is 6 Hz. Six thousand cycles in .001 second is written as 6000 cycles/sec = 6000 Hz = 6 kHz. ([[COGS 17 Lecture 05 Slides.pdf#page=3|S2.3]], [[COGS 17 Lecture 05 Slides.pdf#page=4|S2.4]])

> [!figure] Waveform: a sound wave between a speaker and an ear
> A speaker on the left and an ear on the right, with a band of dots between them: dense bands of molecules are the peaks of the phase and sparse gaps are the troughs. Below the band is a sine wave with six peaks, bracketed as one second, so 6 cycles per second is 6 Hz. ([[COGS 17 Lecture 05 Slides.pdf#page=3|S2.3]], [[COGS 17 Lecture 05 Slides.pdf#page=5|S2.5]])

Humans hear from 20 Hz to 20,000 Hz (20 kHz), but our most detailed discrimination between frequencies is up to about 5 kHz. For scale, a piano keyboard runs from 27.5 Hz at the low end to 4,186 Hz (about 4.2 kHz) at the high end. ([[COGS 17 Lecture 05 Slides.pdf#page=16|S2.16]])

## From the outer ear to the cochlea

Sound travels a chain of structures before any neuron is involved. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 05 Slides.pdf#page=7|S2.7]])

1. **Pinna** (outer ear). Individually distinct from person to person; we learn to use its echoes in localization, and most mammals can orient the pinna toward a sound.
2. **Auditory canal**, an air channel leading to the **tympanic membrane** (eardrum).
3. **Ossicles**: the malleus (hammer), incus (anvil) and stapes (stirrup), the three tiniest bones in the body, jointed into a lever system.
4. **Oval window**, a membrane at the base of the upper chamber of the **cochlea**.

The ossicles solve a mechanical problem. Air molecules are easy to vibrate, but the viscous fluid in the cochlea is much harder to vibrate. This is the **impedance mismatch**, and the ossicles overcome it by converting the large vibrations of the big tympanic membrane into smaller but more powerful vibrations of the oval window. ([[COGS 17 Lecture 05 Slides.pdf#page=9|S2.9]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

> [!definition]
> **Impedance mismatch**: air is easy to vibrate while cochlear fluid is hard to vibrate, so airborne vibration must be made more powerful before it can move the fluid. The ossicles do this. ([[COGS 17 Lecture 05 Slides.pdf#page=9|S2.9]])

The cochlea is a snail-shaped coiled tube with three fluid-filled chambers: the top (scala vestibuli), the middle (scala media) and the bottom (scala tympani). The stapes oscillating against the oval window vibrates the fluid. The vibration travels from the base of the top chamber to the apex (tip), around to the round window at the base of the bottom chamber, and back. This sets up vibration in the scala media, which is where **transduction** (conversion of environmental energy into a neural signal) occurs. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 05 Slides.pdf#page=10|S2.10]])

## Transduction in the organ of Corti

The floor of the middle chamber is the **basilar membrane**, and its ceiling is the **tectorial membrane**. The hair cells, the auditory receptors, stand between them, and together this structure is the **organ of Corti**. ([[COGS 17 Lecture 05 Slides.pdf#page=11|S2.11]], [[COGS 17 Lecture 05 Slides.pdf#page=12|S2.12]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

When sound vibrates the membranes, the basilar membrane moves up and down while the tectorial membrane moves left and right, so the cilia (hairs) of the hair cells, arranged short to long, are bent between them. Bending the cilia as little as 10^-10 m (0.1 nm, the diameter of an atom) can trigger a response. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 05 Slides.pdf#page=12|S2.12]])

The chain of events inside a hair cell:

1. The cochlear fluid (endolymph) is rich in potassium (K+). When the cilia are bent toward the longest cilium, K+ gates are pulled open. ([[COGS 17 Lecture 05 Slides.pdf#page=14|S2.14]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])
2. K+ is at higher concentration outside the cell, so K+ enters. Transduction here is K+-based; Na+ is not involved, unlike in a prototypical neuron. ([[COGS 17 Lecture 05 Slides.pdf#page=14|S2.14]], [[COGS 17 Lecture 05 Slides.pdf#page=15|S2.15]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])
3. The influx of K+ changes the polarity of the cell (from -60 mV), which opens Ca++ gates. A chain reaction involving second messengers lets Ca++ enter, and the cell releases the excitatory neurotransmitter glutamate. ([[COGS 17 Lecture 05 Slides.pdf#page=15|S2.15]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])
4. The farther the cilia are bent, the greater the effect on polarity and the more neurotransmitter is released. So the hair cell's response is **graded**. ([[COGS 17 Lecture 05 Slides.pdf#page=15|S2.15]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])
5. When the cilia bend toward the shortest cilium, K+ leaves the cell and Ca++ is actively pumped out, restoring polarity. Typically the hair cell's potential oscillates, repeatedly releasing at least some neurotransmitter. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

The hair cells then pass their signal to the **spiral ganglions** (also called auditory nerve fibers, ANFs), which may fire action potentials along their axons to the brain. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 05 Slides.pdf#page=24|S2.24]])

> [!warning] Common confusion
> Hair-cell transduction is not like a typical neuron's. It is driven by K+ (not Na+), and the hair cell gives a graded response rather than an action potential. Action potentials come later, in the spiral ganglions. ([[COGS 17 Lecture 05 Slides.pdf#page=14|S2.14]], [[COGS 17 Lecture 05 Slides.pdf#page=24|S2.24]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

## Coding for frequency

The auditory system codes the frequency of a sound in two ways: place coding and temporal (rate) coding. ([[COGS 17 Lecture 05 Slides.pdf#page=17|S2.17]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

### Place coding

The physical structure of the basilar membrane shapes the neural response. The **base** (near the oval window) is narrow and stiff and resonates with high frequencies; the **apex** (far end) is wide and floppy and resonates with low frequencies. Places in between resonate with in-between frequencies. ([[COGS 17 Lecture 05 Slides.pdf#page=19|S2.19]], [[COGS 17 Lecture 05 Slides.pdf#page=20|S2.20]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

> [!figure] Diagram: the unrolled cochlea and the basilar membrane
> The coiled cochlea is drawn unrolling into a straight tube, with the basilar membrane running along it. The base is labeled "Narrow & Stiff" and the apex "Wide & Floppy". ([[COGS 17 Lecture 05 Slides.pdf#page=19|S2.19]])

The more the basilar membrane resonates at a spot, the farther it moves there, the more the cilia of the hair cells at that spot are bent against the tectorial membrane, and the more neurotransmitter those hair cells release. So it is the **distribution** of neurotransmitter release along the basilar membrane that codes for frequency. ([[COGS 17 Lecture 05 Slides.pdf#page=21|S2.21]], [[COGS 17 Lecture 05 Slides.pdf#page=22|S2.22]])

| Sound | Greater response from |
| --- | --- |
| High frequency | Base |
| Mid frequency | Mid-membrane |
| Low frequency | Apex |

Table from ([[COGS 17 Lecture 05 Slides.pdf#page=23|S2.23]]). A given frequency produces a place of maximum displacement (and maximum neurotransmitter release) and adjacent places with less. Stimuli are coded by the relative distribution of activity across many cells, which is **across-fiber coding**. Many sounds have complex frequency profiles, so there can be multiple maxima. The auditory system thus does a Fourier analysis of sound, filtering out multiple simple component frequencies, like the visual system. ([[COGS 17 Lecture 05 Slides.pdf#page=23|S2.23]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

### Temporal (rate) coding

The whole basilar membrane also vibrates at the rate of the input frequency: a 500 Hz sound moves the membrane up and down 500 times per second, a 3000 Hz sound 3000 times per second. The membrane is displaced farther at some places than others, but at the same rate throughout. So the rate of action potentials along the auditory nerve can also code frequency. Temporal coding applies to frequencies below 4 kHz. ([[COGS 17 Lecture 05 Slides.pdf#page=24|S2.24]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

Here is the puzzle. We discriminate frequencies very well up to about 4000 Hz, but a spiral ganglion cannot fire faster than about 1000 times per second because of its refractory period. How can a 3000 Hz tone be coded by rate? ([[COGS 17 Lecture 05 Slides.pdf#page=24|S2.24]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

The answer is the **volley principle**: no single ganglion can, but a group working together can. For a 3000 Hz tone, a volley from one subset of spiral ganglions is followed 1/3000 sec later by a volley from another subset (while the first recovers), then another, and so on, so the auditory nerve as a whole produces volleys at the rate of the input. This is another example of across-fiber coding. ([[COGS 17 Lecture 05 Slides.pdf#page=25|S2.25]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

> [!figure] Spike trains: five spiral ganglions responding to one 3000 Hz tone
> A 3000 Hz sound wave is drawn above five fibers (SGa to SGe), all responding to the same hair cell. Each fiber fires only occasionally, at staggered times, but the summed trace of all five fibers at the bottom shows a spike at every cycle: volleys of activity at the rate of the input (3000/sec). ([[COGS 17 Lecture 05 Slides.pdf#page=25|S2.25]])

The volleys depend on the ganglions being **phase locked**. They do not fire whenever they are ready; they are locked to the phase of the input and only fire near the peak, so the nerve produces volleys at the correct intervals. ([[COGS 17 Lecture 05 Slides.pdf#page=26|S2.26]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

> [!definition]
> **Volley principle**: a population of spiral ganglions, each limited to about 1000 spikes/sec and each phase locked to the peak of the input, fires in alternating subsets so that the group's combined activity follows frequencies above 1000 Hz. ([[COGS 17 Lecture 05 Slides.pdf#page=25|S2.25]], [[COGS 17 Lecture 05 Slides.pdf#page=26|S2.26]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])

> [!warning] Common confusion
> Place coding and temporal coding are both about frequency, and both are forms of across-fiber coding, but they use different information: place coding uses where along the basilar membrane the response is largest; temporal coding uses the rate of the volleys. ([[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]], [[COGS 17 Lecture 05 Slides.pdf#page=17|S2.17]], [[COGS 17 Lecture 05 Slides.pdf#page=23|S2.23]], [[COGS 17 Lecture 05 Slides.pdf#page=25|S2.25]])

## Localizing sound

As in vision, a disparity between the inputs of two receptors (two eyes, two ears) is used to perceive depth and location. Localization can use intensity, phase or timing differences between the two ears. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

| Cue | What differs between the ears | Works best for |
| --- | --- | --- |
| Intensity (amplitude) | The sound is louder at the ear closer to the source, because of **head shadow** | Higher frequencies (short wavelengths), which the head absorbs |
| Phase | Peak versus trough of the wave reaching the two ears | Lower frequencies (longer wavelengths) |
| Timing | Which ear gets the sound first | Detected by a circuit in the superior olive (below) |

Sources: intensity ([[COGS 17 Lecture 05 Slides.pdf#page=27|S2.27]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]]), phase ([[COGS 17 Lecture 05 Slides.pdf#page=29|S2.29]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]]), timing ([[COGS 17 Lecture 05 Slides.pdf#page=30|S2.30]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]]).

- **Head shadow.** The head absorbs some of the sound energy. Low frequencies have long wavelengths and pass around the head, so they are less likely to be absorbed. ([[COGS 17 Lecture 05 Slides.pdf#page=27|S2.27]])
- **Phase.** Small-headed animals do not use phase, since it is often ambiguous. ([[COGS 17 Lecture 05 Slides.pdf#page=29|S2.29]]) For lower frequencies the peak (molecules most condensed) versus trough (most rarefied, widely spread out) can be compared across the ears. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

> [!figure] Photo: a mouse next to a person's head, with a sound wave
> A wave of condensation and rarefaction approaches a human head, with a small mouse pictured beside it, to show that head size matters for whether phase differences are usable. ([[COGS 17 Lecture 05 Slides.pdf#page=28|S2.28]], [[COGS 17 Lecture 05 Slides.pdf#page=29|S2.29]])

### The timing circuit in the superior olive

Interaural time-disparity detectors are found in the superior olive (monkey data; also A1). The logic: ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 05 Slides.pdf#page=30|S2.30]])

1. Each cochlear nucleus axon branches to synapse on one of many cells in an array in the superior olive (in the medulla). ([[COGS 17 Lecture 05 Slides.pdf#page=30|S2.30]])
2. If the sound reaches one ear first, "onset" cells in that side's cochlear nucleus fire before those on the other side. The two onset signals race along the array toward each other. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
3. A superior olive cell only fires when input from both ears converges on it. So the position of the cell that fires tells you which ear got the sound first. ([[COGS 17 Lecture 05 Slides.pdf#page=32|S2.32]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

| If this part of the superior olive fires | The sound reached |
| --- | --- |
| Right side | the left ear first |
| Left side | the right ear first |
| Middle | both ears at the same time |

Table from ([[COGS 17 Lecture 05 Slides.pdf#page=32|S2.32]], [[COGS 17 Lecture 05 Slides.pdf#page=33|S2.33]], [[COGS 17 Lecture 05 Slides.pdf#page=34|S2.34]]). The closer the two signals meet to the center, the smaller the difference in arrival time. This handles the left/right distinction; sound from ahead versus behind is disambiguated by other cues, such as intensity differences. Different detector cells respond to different ranges and directions of disparity in arrival time. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

> [!figure] Circuit diagram: timing differences in the superior olive
> A blue axon from the left cochlear nucleus runs along the top and a red axon from the right runs along the bottom, with a row of green superior olive cells between them. With "Sound came to the LEFT ear first", the left signal has entered at the left end of the array. ([[COGS 17 Lecture 05 Slides.pdf#page=31|S2.31]])

## The auditory pathway

The pathway starts with two types of hair cells in the cochlea. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 05 Slides.pdf#page=35|S2.35]], [[COGS 17 Lecture 05 Slides.pdf#page=36|S2.36]])

| | Inner hair cells (IHC) | Outer hair cells (OHC) |
| --- | --- | --- |
| Number per ear | about 3,500 | about 12,000 |
| Connectivity | Divergent, 1:many (1 IHC to up to 30, average 8, spiral ganglions) | Convergent, many:1 (average about 20 OHC to 1 spiral ganglion) |
| Role | Code frequency with little or no loss of information (a highly redundant system) | Cannot encode detailed frequency information, but can convey some amplitude information |

Table from ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 05 Slides.pdf#page=37|S2.37]]). Inner hair cells are labeled "For Details (e.g. Diff Freqs)" with a 1:8 connection; outer hair cells are labeled "NOT for Details (e.g. Amp)" with a 20:1 connection. ([[COGS 17 Lecture 05 Slides.pdf#page=37|S2.37]])

> [!figure] Diagram: divergent versus convergent hair-cell wiring
> On the left, one inner hair cell fans out to about eight spiral ganglions whose axons make up the auditory nerve, labeled "Divergent" 1:8. On the right, about twenty outer hair cells converge on a single spiral ganglion, labeled "Convergent" 20:1. ([[COGS 17 Lecture 05 Slides.pdf#page=37|S2.37]])

The spiral ganglions' axons form the auditory nerve (part of the 8th cranial nerve). The cochlea has no lateral inhibition, but it can get negative feedback (inhibition) from the downstream superior olive. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

From there the signal climbs through a series of stations:

```mermaid
flowchart TD
  A["Hair Cells (Cochlea)"] --> B["Spiral Ganglions (Auditory Nerve)"]
  B --> C["Cochlear Nucleus (Medulla)"]
  C --> D["Superior Olive (Medulla)"]
  D --> E["Inferior Colliculus (Midbrain)"]
  E --> F["Medial Geniculate Nucleus, MGN (Thalamus)"]
  F --> G["A1 (Primary Auditory Cortex)"]
  G --> H["A2 and higher auditory areas"]
```

Pathway order: ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]], [[COGS 17 Lecture 05 Slides.pdf#page=38|S2.38]], [[COGS 17 Lecture 05 Slides.pdf#page=41|S2.41]], [[COGS 17 Lecture 05 Slides.pdf#page=42|S2.42]], [[COGS 17 Lecture 05 Slides.pdf#page=43|S2.43]], [[COGS 17 Lecture 05 Slides.pdf#page=47|S2.47]]).

### Cochlear nucleus

The cochlear nucleus (in the medulla) is a **monaural** site: each auditory nerve connects only to the ipsilateral side, so the left cochlear nucleus receives only from the left ear. ([[COGS 17 Lecture 05 Slides.pdf#page=38|S2.38]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]]) Each spiral ganglion synapses on multiple cochlear nucleus cells (up to 5 branches), starting sub-pathways for different information. The same spike train from one ganglion is transformed differently by different cell types: ([[COGS 17 Lecture 05 Slides.pdf#page=39|S2.39]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

| Cochlear nucleus cell type | Response to the ganglion's spike train | Possible use |
| --- | --- | --- |
| Primary-like | Faithfully reproduces it | Preserving the tonotopic map |
| Build-up | Continually increasing graded response | Amplitude (marked with a question mark on the notes) |
| Onset | A single onset signal | Localization |
| Phaser | Repeated sawtooth-shaped response; its function is not explained in lecture | Not explained in lecture |

> [!figure] Response plots: one spiral ganglion feeding four cochlear nucleus cell types
> A regular train of spikes from a spiral ganglion (ANF) fans out by red arrows to four plots of cell response over time: Primary-Like (a regular train of spikes), Build-Up (a steadily rising block), Onset (one spike at the start) and Phaser (a series of sawtooth peaks). ([[COGS 17 Lecture 05 Slides.pdf#page=39|S2.39]])

The onset signal from the cochlear nucleus is the input to the superior olive localization circuit. ([[COGS 17 Lecture 05 Slides.pdf#page=40|S2.40]])

### Superior olive

Fibers from the cochlear nucleus go to both the ipsilateral and contralateral superior olives in the medulla. Thus this and all subsequent connections are **binaural**: information from both ears is combined for the first time here, which allows localization. ([[COGS 17 Lecture 05 Slides.pdf#page=41|S2.41]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

> [!definition]
> **Monaural** versus **binaural**: monaural sites receive input from one ear only (the cochlear nucleus); binaural sites combine information from both ears (the superior olive and everything after it). ([[COGS 17 Lecture 05 Slides.pdf#page=38|S2.38]], [[COGS 17 Lecture 05 Slides.pdf#page=41|S2.41]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

### Inferior colliculus and MGN

The superior olives connect to the inferior colliculi in the midbrain (tectum). These communicate with the superior colliculi (visual motion maps) and the tegmentum to direct the eyes to the source of a sound. ([[COGS 17 Lecture 05 Slides.pdf#page=42|S2.42]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]]) From the inferior colliculi the pathway goes to the medial geniculate nucleus (MGN) of the thalamus. ([[COGS 17 Lecture 05 Slides.pdf#page=43|S2.43]])

> [!example] Memory aid: the thalamic nuclei
> L is for Light (visual): LGN. M is for Music (auditory): MGN. VP is for Very Personal (touch): ventral posterior nucleus. DM is for Dog Muzzle (smell): dorsal medial nucleus. VL is for Volitional Locomotion (motor): ventrolateral nucleus. MD is for Memory Doctor (memory): medial dorsal nucleus. ([[COGS 17 Lecture 05 Slides.pdf#page=45|S2.45]])

### Tonotopic maps

The place code is preserved up the pathway. The distribution of activity across the basilar membrane ("place-coded" frequency) is preserved at the spiral ganglion, cochlear nucleus, superior olive, inferior colliculus, MGN and A1, each drawn with a high-frequency end and a low-frequency end. In the auditory system, such topological maps are called **tonotopic maps**: cells that respond to the highest frequencies sit next to cells that respond to medium-high, next to medium, and so on. ([[COGS 17 Lecture 05 Slides.pdf#page=46|S2.46]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

### A1, A2 and higher areas

- **A1** (primary projection area; on the temporal lobe in the lateral fissure) holds a tonotopic frequency map that is also mapped per amplitude. High to low frequency runs posterior to anterior and high to low amplitude runs medial to lateral. All cells in a column (through the 6 layers) have the same preferred stimulus. ([[COGS 17 Lecture 05 Slides.pdf#page=48|S2.48]], [[COGS 17 Lecture 05 Slides.pdf#page=49|S2.49]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]]) Some cells respond best to simple sine-wave tones, others to complex sounds such as sweeps that rise or fall in frequency. Other A1 areas respond according to the location of the sound source. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
- **A2** (secondary auditory cortex): A1 responds best to a single frequency, A2 to changing frequency. ([[COGS 17 Lecture 05 Slides.pdf#page=50|S2.50]]) Most A2 cells respond best to complex sounds (familiar noises, speech sounds). Damage to A2 does not necessarily cause deafness, but can cause **auditory agnosia**, the inability to recognize or identify familiar sounds. ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
- **Higher auditory areas** process complex patterns and integrate auditory input with other perceptual and cognitive activity. **Wernicke's area** is specialized for comprehending speech (especially in the left hemisphere) and interacts with Broca's area in prefrontal cortex for speech production. Music is processed especially in the right hemisphere. ([[COGS 17 Lecture 05 Slides.pdf#page=51|S2.51]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

> [!figure] Brain map: tonotopic and amplitude map in A1
> A close-up of the temporal lobe shows A1 as a band labeled from "Low Freq" to "High Freq" with frequency contours at 500, 1000, 2000, 4000, 8000 and 16000 Hz, and "High Amplitude" along one edge and "Low Amplitude" along the other. Three dots mark example stimuli: 500 Hz low amplitude, 500 Hz high amplitude and 1600 Hz high amplitude. ([[COGS 17 Lecture 05 Slides.pdf#page=49|S2.49]])

The auditory pathway has much more subcortical processing than the visual one; cortex mainly handles complex combinations and sequences. Unlike vision, auditory localization is done by the primitive hindbrain (medulla) for survival, giving the "orienting reflex". ([[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])

## Know for the exam

- [ ] Define frequency, phase and amplitude, and say what each is about a sound wave ([[COGS 17 Lecture 05 Slides.pdf#page=3|S2.3]], [[COGS 17 Lecture 05 Slides.pdf#page=5|S2.5]], [[COGS 17 Lecture 05 Slides.pdf#page=6|S2.6]])
- [ ] State the human hearing range and the range of most detailed discrimination ([[COGS 17 Lecture 05 Slides.pdf#page=16|S2.16]])
- [ ] Trace sound from the pinna through the tympanic membrane, ossicles and oval window into the cochlea, and explain the impedance mismatch ([[COGS 17 Lecture 05 Slides.pdf#page=9|S2.9]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])
- [ ] Describe K+-based transduction in hair cells, including why the response is graded and why Na+ is not involved ([[COGS 17 Lecture 05 Slides.pdf#page=14|S2.14]], [[COGS 17 Lecture 05 Slides.pdf#page=15|S2.15]], [[COGS 17 Lecture 05 Notes.pdf#page=1|S1.1]])
- [ ] Explain place coding (base and apex, narrow/stiff and wide/floppy) and why it is across-fiber coding ([[COGS 17 Lecture 05 Slides.pdf#page=19|S2.19]], [[COGS 17 Lecture 05 Slides.pdf#page=22|S2.22]], [[COGS 17 Lecture 05 Slides.pdf#page=23|S2.23]])
- [ ] Explain temporal coding, the 1000/sec refractory limit and how the volley principle and phase locking get around it ([[COGS 17 Lecture 05 Slides.pdf#page=24|S2.24]], [[COGS 17 Lecture 05 Slides.pdf#page=25|S2.25]], [[COGS 17 Lecture 05 Slides.pdf#page=26|S2.26]])
- [ ] Compare localization by intensity (head shadow), phase and timing, including which frequencies each suits ([[COGS 17 Lecture 05 Slides.pdf#page=27|S2.27]], [[COGS 17 Lecture 05 Slides.pdf#page=29|S2.29]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
- [ ] Read the superior olive timing circuit: which side fires for which ear first ([[COGS 17 Lecture 05 Slides.pdf#page=32|S2.32]], [[COGS 17 Lecture 05 Slides.pdf#page=33|S2.33]], [[COGS 17 Lecture 05 Slides.pdf#page=34|S2.34]])
- [ ] Compare inner and outer hair cells (number, connectivity, role) ([[COGS 17 Lecture 05 Slides.pdf#page=37|S2.37]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
- [ ] Name the stations of the auditory pathway in order and say which are monaural and which binaural ([[COGS 17 Lecture 05 Slides.pdf#page=38|S2.38]], [[COGS 17 Lecture 05 Slides.pdf#page=41|S2.41]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
- [ ] Describe the four cochlear nucleus response types ([[COGS 17 Lecture 05 Slides.pdf#page=39|S2.39]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
- [ ] Define tonotopic map and say where it is preserved ([[COGS 17 Lecture 05 Slides.pdf#page=46|S2.46]])
- [ ] Contrast A1, A2 and higher auditory areas, including auditory agnosia and Wernicke's area ([[COGS 17 Lecture 05 Slides.pdf#page=50|S2.50]], [[COGS 17 Lecture 05 Slides.pdf#page=51|S2.51]], [[COGS 17 Lecture 05 Notes.pdf#page=2|S1.2]])
