# COGS 17 — Lecture 05: Perception: Audition

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture examines the neurobiology of audition, tracing the mechanical, chemical, and neural processing of sound from peripheral mechanical transduction to central cortical interpretation (Slides 1–51; Notes pp. 1–2). Key topics include the outer, middle, and inner ear anatomy; impedance matching via the ossicular lever system; potassium-based mechanoelectrical transduction within the Organ of Corti; dual frequency coding mechanisms (Place Coding and Temporal/Rate Coding via the Volley Principle); binaural sound localization strategies (Intensity/Head Shadow, Phase Differences, and Interaural Time-Disparity Detectors in the Superior Olive); and the ascending auditory pathway terminating in primary (A1) and secondary (A2) auditory cortices.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Peripheral Auditory System & Mechanical Amplification
- **Outer Ear & Tympanic Membrane:** The pinna is individually distinct and assists in sound localization using echoes; most mammals can orient the pinna (Slides 1–2; Notes p. 1). Sound waves travel through the auditory canal to strike the tympanic membrane (eardrum) (Slides 2–7; Notes p. 1).
- **Ossicular Lever System:** The three tiniest bones in the body—the malleus (hammer), incus (anvil), and stapes (stirrup)—form a jointed lever system (Slides 7–9; Notes p. 1). 
- **Impedance Matching:** Air molecules vibrate easily, whereas the viscous endolymph fluid within the cochlea requires much greater force to move (Slides 9; Notes p. 1). The ossicles convert large-amplitude, low-intensity vibrations of the large tympanic membrane into small-amplitude, high-intensity vibrations of the oval window, overcoming this acoustic impedance mismatch (Slides 9; Notes p. 1).

### The Cochlea & Transduction Architecture
- **Cochlear Chambers:** The cochlea is a snail-shaped, coiled tube divided into three fluid-filled chambers: Scala Vestibuli (top), Scala Media (Cochlear Canal, middle), and Scala Tympani (bottom) (Slides 10–11; Notes p. 1). Vibration travels from the base of the scala vestibuli around to the apex, down to the round window at the base of the scala tympani, setting up vibrations in the scala media (Notes p. 1).
- **Organ of Corti & Membranes:** The floor of the scala media is the basilar membrane, and its ceiling is the tectorial membrane (Slides 11–12; Notes p. 1). The chamber is filled with endolymph, a viscous, non-compressible, potassium ($K^+$)-rich fluid (Notes p. 1).
- **Mechanoelectrical Transduction in Hair Cells:** Hair cells sit between the basilar membrane (below) and tectorial membrane (above) (Slides 11–12; Notes p. 1). Cilia of varying lengths are bent by the relative movement of these membranes (Slides 12–14; Notes p. 1). Bending as little as $10^{-10}\text{ m} = 0.1\text{ nm}$ (the diameter of an atom) triggers a neural response (Notes p. 1).
  - *Depolarization Mechanics:* When cilia bend toward the longest cilium, $K^+$ gates are pulled open (Slides 14–15; Notes p. 1). Because $K^+$ concentration is higher outside the cell in the endolymph, $K^+$ enters the cell (Slides 15; Notes p. 1). **Note:** Unlike prototypical neurons, $Na^+$ is not involved in auditory hair cell transduction (Notes p. 1). 
  - *Second Messengers & Neurotransmitter Release:* The influx of $K^+$ decreases polarity from $-60\text{ mV}$, triggering a second-messenger cascade that allows $Ca^{++}$ to enter the cell, which drives the exocytosis of the excitatory neurotransmitter glutamate (Notes p. 1).
  - *Graded Responses:* Hair cells display graded hypopolarization and graded neurotransmitter release depending on how far and often cilia are bent (Notes p. 1). When bent toward the shortest cilium, $K^+$ leaves the cell and $Ca^{++}$ is actively pumped out, restoring polarity (Notes p. 1). Hair cell membrane potential oscillates, releasing neurotransmitter continuously onto spiral ganglion cells (auditory nerve fibers, ANFs), which fire action potentials (Notes p. 1).

### Coding for Frequency (Pitch)
Humans hear frequencies from $20\text{ Hz}$ to $20,000\text{ Hz}$ ($20\text{ kHz}$), with most detailed discrimination up to $\sim 5\text{ kHz}$ (Slides 16; Notes p. 1). Frequency is coded via two complementary mechanisms:
- **Place Coding:** The physical structure of the basilar membrane varies systematically: the **Base** (near the oval window) is narrow and stiff, resonating with and undergoing maximum displacement from **high frequencies** (Slides 19–23; Notes p. 1). The **Apex** (far end) is wide and floppy, resonating with and undergoing maximum displacement from **low frequencies** (Slides 19–23; Notes p. 1). Greater displacement causes greater cilia bending, higher neurotransmitter release, and higher firing rates in corresponding spiral ganglion cells—an example of across-fiber coding (Slides 21–23; Notes p. 1). Complex frequency profiles cause multiple maxima, demonstrating that the cochlea performs a Fourier analysis of sound (Notes p. 1).
- **Temporal (Rate) Coding & The Volley Principle:** For frequencies $< 4\text{ kHz}$, the whole basilar membrane vibrates at the rate of the input frequency (e.g., a $3000\text{ Hz}$ tone causes the membrane to oscillate $3000$ times/sec) (Slides 24; Notes p. 1). However, individual spiral ganglions are limited by their refractory period to a maximum firing rate of $\sim 1000$ spikes/sec (Slides 24; Notes p. 1). To code frequencies above $1000\text{ Hz}$, the **Volley Principle** operates via **phase locking**: subpopulations of spiral ganglion cells fire in coordinated volleys locked to the same phase (e.g., peaks) of the input frequency wave, allowing the aggregate auditory nerve fiber activity to match high input frequencies (Slides 25–26; Notes p. 1).

### Sound Localization Mechanisms
Disparities between inputs to the two ears provide spatial localization cues (Slides 27–34; Notes p. 2):
- **Intensity Differences (Head Shadow):** Sound is louder at the ear closer to the source because the head absorbs and reflects sound energy (Slides 27; Notes p. 2). This works best for **higher frequencies** with short wavelengths, which are readily absorbed by the head (Slides 27; Notes p. 2).
- **Phase Differences:** For **lower frequencies** with long wavelengths, the auditory system detects phase discrepancies (peaks vs. troughs) reaching the two ears (Slides 28–29; Notes p. 2).
- **Timing Differences (Interaural Time-Disparity Detectors):** Mediated by coincidence-detector cells in the **Superior Olive** (Slides 30–34; Notes p. 2). Onset signals race from the left and right cochlear nuclei along an array of superior olive cells with axonal branch delays; a superior olive cell fires only when simultaneous convergent signals from both ears arrive, thereby encoding spatial location based on which specific cell in the array is activated (Slides 30–34; Notes p. 2).

### Ascending Auditory Pathway & Cortical Processing
- **Hair Cell Specializations:** 
  - *Inner Hair Cells (IHCs):* $\sim 3,500$ per ear; divergent connectivity ($1\text{ IHC}$ to $\sim 8$ up to $30$ spiral ganglion cells). Highly redundant; responsible for coding detailed frequency information without loss (Notes p. 2).
  - *Outer Hair Cells (OHCs):* $\sim 12,000$ per ear; convergent connectivity ($\sim 20\text{ OHCs}$ to $1$ spiral ganglion cell). Cannot encode detailed frequency, but convey amplitude information (Notes p. 2).
- **Auditory Nerve to Brainstem Nuclei:** Spiral ganglion axons form the auditory nerve (8th Cranial Nerve) projecting to the **Cochlear Nucleus** in the medulla (Slides 37–38; Notes p. 2). This is a **monaural** site where individual spiral ganglion cells branch to distinct cell types (Primary-Like, Build-Up, Onset, Phaser) that begin sub-pathways for tonotopy, amplitude, and localization (Notes p. 2).
- **Superior Olive & Inferior Colliculus:** Axons project ipsilaterally and contralaterally to the **Superior Olive** in the medulla, the first **binaural** site crucial for localization and descending negative feedback inhibition (Notes p. 2). Pathways ascend to the **Inferior Colliculus** in the midbrain tectum, which integrates auditory maps with visual motion maps in the superior colliculus to drive orienting reflexes (Slides 42; Notes p. 2).
- **Thalamus & Auditory Cortex:** Ascending fibers synapse in the **Medial Geniculate Nucleus (MGN)** of the thalamus (containing a tonotopic map) before projecting to **A1 (Primary Auditory Cortex)** along the lateral sulcus in the temporal cortex (Slides 43–49; Notes p. 2). A1 maintains tonotopic (posterior-to-anterior high-to-low frequency) and amplitude (medial-to-lateral) maps (Notes p. 2). **A2 (Secondary Auditory Cortex)** responds preferentially to complex, changing sounds (frequency sweeps, familiar noises); damage here yields **auditory agnosia** (Notes p. 2). **Higher Auditory Cortex** (including **Wernicke’s Area** in the left hemisphere) processes speech comprehension (Notes p. 2).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Impedance Mismatch** | Acoustic challenge where low-viscosity air molecules are easily vibrated, while high-viscosity cochlear endolymph requires substantially greater force. Overcome mechanically by the ossicular lever system scaling down tympanic membrane area to amplify pressure at the oval window. |
| **Organ of Corti** | The sensory epithelium resting on the basilar membrane within the scala media, bounded above by the tectorial membrane. Houses auditory hair cells whose cilia are mechanically bent by relative membrane vibrations. |
| **Mechanoelectrical Transduction** | The direct conversion of mechanical basilar membrane oscillation into electrical polarization changes in hair cells. Operates strictly via $K^+$ influx through mechanically gated ion channels when cilia bend toward the longest cilium, triggering $Ca^{++}$-mediated glutamate release without $Na^+$ involvement. |
| **Place Coding** | Frequency coding mechanism where the physical gradient of the basilar membrane—narrow and stiff at the base (resonating to high frequencies) versus wide and floppy at the apex (resonating to low frequencies)—determines maximum displacement and spatial distribution of neurotransmitter release across spiral ganglion fibers. |
| **Volley Principle** | Temporal coding mechanism for frequencies between $1000\text{ Hz}$ and $4000\text{ Hz}$. Because individual spiral ganglion refractory periods cap single-neuron firing at $\sim 1000\text{ spikes/sec}$, phase-locked subpopulations of neurons fire in synchronized volleys matching the input wave frequency. |
| **Head Shadow Effect** | Acoustic phenomenon where the head absorbs and reflects high-frequency sound waves, creating an intensity (loudness) disparity between the ear closer to the sound source and the contralateral ear, facilitating spatial localization. |
| **Interaural Time-Disparity Detectors** | Coincidence-detector neural circuits located in the superior olive of the medulla. Axonal delay lines receive monaural onset signals from both cochlear nuclei; convergence and simultaneous arrival are required to trigger action potentials, coding sound azimuth based on which specific superior olive neuron fires. |
| **Tonotopic Map** | Topological neural organization preserved across all levels of the auditory pathway (Cochlea $\rightarrow$ Cochlear Nucleus $\rightarrow$ Superior Olive $\rightarrow$ Inferior Colliculus $\rightarrow$ MGN $\rightarrow$ A1), where neighboring neurons respond systematically to adjacent characteristic sound frequencies. |
| **Auditory Agnosia** | Clinical deficit resulting from damage to the secondary auditory cortex (A2) characterized by intact basic auditory detection (no deafness) but an inability to recognize, identify, or comprehend familiar non-verbal noises or environmental sounds. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Tympanic Membrane (Eardrum)"] -->|"Mechanical Vibration"| B["Ossicles (Malleus, Incus, Stapes)"]
    B -->|"Impedance-Matched Pressure"| C["Oval Window of Cochlea"]
    C -->|"Fluid Wave in Scala Vestibuli & Media"| D["Basilar Membrane & Organ of Corti"]
    D -->|"Cilia Bending & K+ Influx"| E["Inner & Outer Hair Cells"]
    E -->|"Graded Glutamate Release"| F["Spiral Ganglions (Auditory Nerve / ANFs)"]
    F -->|"Monaural Projections"| G["Cochlear Nucleus (Medulla)"]
    G -->|"Binaural Divergence"| H["Superior Olive (Medulla)"]
    H -->|"Binaural Integration"| I["Inferior Colliculus (Midbrain Tectum)"]
    I -->|"Thalamic Relay"| J["Medial Geniculate Nucleus (MGN)"]
    J -->|"Tonotopic Projection"| K["A1 Primary Auditory Cortex"]
    K -->|"Complex Feature Extraction"| L["A2 Secondary Auditory Cortex"]
    L -->|"Speech Comprehension & Integration"| M["Wernicke's Area & Higher Auditory Cortex"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While auditory transduction involves precise mechanical and biophysical parameters as documented in the source text, no formal statistical equations or mathematical matrices were introduced in Lecture 05. Biophysical scaling parameters are summarized below for reference.)*

- **Cilia Displacement Threshold:** 
  $$\Delta x \approx 10^{-10}\text{ m} = 0.1\text{ nm}$$
- **Human Auditory Frequency Range:** 
  $$20\text{ Hz} \le f \le 20,000\text{ Hz}$$
- **Spiral Ganglion Firing Limit:** 
  $$f_{\text{max}} \approx 1000\text{ spikes/sec}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Transduction Ion Mechanics
> During auditory transduction, what is the primary ion responsible for depolarizing the auditory hair cell when its cilia are deflected toward the tallest cilium, and how does this differ from prototypical neuronal action potential generation?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Potassium ($K^+$) is the primary ion responsible for hair cell depolarization. Unlike prototypical neurons where depolarization is driven by an influx of sodium ($Na^+$) down its electrochemical gradient, the endolymph surrounding the cilia is highly concentrated in $K^+$. When cilia bend toward the longest cilium, mechanical $K^+$ gates open, allowing $K^+$ to flow *into* the cell from the endolymph, decreasing polarity from $-60\text{ mV}$ and opening voltage-gated $Ca^{++}$ channels to release neurotransmitter (Slides 14–15; Notes p. 1).

> [!question] Drill 2: Basilar Membrane Mechanics & Place Coding
> A patient is exposed to a pure high-frequency tone ($16,000\text{ Hz}$). According to the place coding theory of audition, which region of the basilar membrane will undergo maximum mechanical displacement, and what structural property accounts for this?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The **Base** of the cochlea (near the oval window) will undergo maximum displacement. Structurally, the base of the basilar membrane is narrow and stiff, which causes it to resonate selectively with and be most displaced by high frequencies. Conversely, the apex is wide and floppy, resonating with low frequencies (Slides 19–23; Notes p. 1).

> [!question] Drill 3: Neural Limits and the Volley Principle
> Why is the Volley Principle required to code a $3,000\text{ Hz}$ tone, and through what neural mechanism do spiral ganglion fibers accomplish this?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Individual spiral ganglion fibers (ANFs) are constrained by their absolute and relative refractory periods, limiting their maximum firing rate to approximately $1,000$ action potentials per second ($1,000\text{ Hz}$). Therefore, no single cell can fire at $3,000\text{ Hz}$. To overcome this, subpopulations of phase-locked spiral ganglion cells work in concert, firing in synchronized volleys locked to the same phase (peak) of the input frequency wave, allowing the aggregate neural response rate to faithfully represent the $3,000\text{ Hz}$ stimulus (Slides 24–26; Notes p. 1).

> [!question] Drill 4: Binaural Localization Circuitry
> In the superior olive localization circuit, if a sound originates directly to an animal's left side, which neurons within the binaural timing-disparity array will fire, and what physiological mechanism determines this activation?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Neurons on the **right** side of the superior olive array will fire. Because the sound reaches the left ear first, onset signals from the left cochlear nucleus travel farther along the delay-line array before meeting the later-arriving signals from the right cochlear nucleus. Because superior olive coincidence-detector cells require simultaneous convergent input from both ears to reach threshold and fire, only the cells positioned where the offset signals meet (toward the right side of the array in this scenario) will be activated (Slides 30–34; Notes p. 2).